"""
YouTube long-form explainer engine (8 Nov) for The Banker's Notebook / the
@investmentbankinginterviews channel: 1920x1080, paper ground, brand fonts,
voiced by the day's trial voice (voice_clone.youtube_voice(); Kokoro, Apache 2.0; GEORGE to 10 Nov), sound effects from sfx.py,
and no music in the file since 12 Nov (Pietro adds his own track at upload; the description
carries a credit line for him to fill in). music=True brings back the music.py bed.

An episode is a config (see youtube_ep001.py):

    EP = dict(
        slug="yt-001-...", title="...", thumb=dict(big="...", small="..."),
        chapters=[dict(title="...", beats=[
            dict(say="One or two sentences.", show=dict(kind="statement", text="...", hl=["key words"])),
            dict(say="...", show=dict(kind="number", value=1250, pre="$", label="...")),
            dict(say="...", show=dict(kind="list", items=["...", "..."])),
            dict(say="...", show=dict(kind="compare", left=("Label", "value"), right=("Label", "value"))),
            dict(say="...", show=dict(kind="term", term="...", text="...")),
        ])],
        description="...", tags=[...],
    )

Each beat is spoken in one pass (Kokoro, phoneme-exact), its visual builds
while it is spoken, and captions run under it. Chapters open on a title card.
Outputs in out/<slug>/: <slug>.mp4, thumbnail_a.jpg and thumbnail_b.jpg, <slug>.srt,
metadata.json (title, description with chapter times, tags, AI-disclosure setting),
description.txt, layout.json (drawings fitted, layout problems found while rendering)
and sound.json (voice over music, DNSMOS, loudness).

    python build/youtube_ep001.py
"""

import html as H
import collections
import random
import json
import math
import pathlib
import re
import subprocess

import numpy as np
from playwright.sync_api import sync_playwright

import sfx as S
from motion import A, JS, FONTS, OUT

# 27 Nov (Pietro, YouTube from now on): no subtitles burned into the picture (the drawn beats' caption bar and the
# filmed beats' word-by-word captions); the .srt is still written so CC can be switched on by the viewer. Long videos
# run at most 5 minutes (build stops above MAX_SECONDS; aim for 4:00 to 4:50).
SUBTITLES = False
MAX_SECONDS = 300
from voice import passage, write_wav, SR, MASTER
from voice_clone import make_voice, YOUTUBE_VOICE
import sketch

W, Hh, FPS = 1920, 1080, 24
RED, TEAL, INK = "#D93A12", "#0F766E", "#0A0A0A"

CSS = """
@font-face{font-family:'Serif';src:url('FONTS/serif700.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Serif';src:url('FONTS/serif400i.woff2') format('woff2');font-weight:400;font-style:italic}
@font-face{font-family:'Serif';src:url('FONTS/serif600i.woff2') format('woff2');font-weight:600;font-style:italic}
@font-face{font-family:'Sans';src:url('FONTS/sans400.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Sans';src:url('FONTS/sans500.woff2') format('woff2');font-weight:500}
@font-face{font-family:'Sans';src:url('FONTS/sans600.woff2') format('woff2');font-weight:600}
html,body{margin:0;padding:0;background:#F7F5F2}
.f{width:1920px;height:1080px;position:relative;overflow:hidden;background:#F7F5F2;color:#0A0A0A;font-family:'Sans',sans-serif}
.glow{position:absolute;width:1600px;height:1600px;border-radius:50%;background:radial-gradient(closest-side,rgba(217,58,18,.06),rgba(217,58,18,0))}
.mark{position:absolute;left:96px;top:64px;font-family:'Serif',serif;font-weight:700;font-size:44px;z-index:5}
.chap{position:absolute;right:96px;top:74px;font-size:24px;font-weight:600;letter-spacing:.18em;opacity:.55;z-index:5}
.bar{position:absolute;left:96px;right:96px;bottom:48px;height:6px;border-radius:3px;background:rgba(10,10,10,.1);z-index:5}
.bar i{display:block;height:6px;border-radius:3px;background:#D93A12;width:0}
.scene{position:absolute;inset:0;visibility:hidden}
.safe{position:absolute;left:160px;right:160px;top:150px;bottom:230px;display:flex;flex-direction:column;justify-content:center}
.ghost{position:absolute;right:-60px;top:80px;font-family:'Serif',serif;font-weight:700;font-size:900px;line-height:1;color:#0A0A0A;opacity:0}
.a{will-change:transform,opacity}
.num{font-family:'Serif',serif;font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.it{font-family:'Serif',serif;font-style:italic;font-weight:600}
.lbl{font-size:26px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;opacity:.55}
.cap{position:absolute;left:0;right:0;bottom:-150px;text-align:center;font-size:40px;font-weight:600;line-height:1.3;z-index:6}
.roll,.rl{display:none}
.dots{position:absolute;inset:-60px;background-image:radial-gradient(rgba(10,10,10,.085) 2.4px,transparent 2.6px);background-size:46px 46px}
.ring{position:absolute;border-radius:50%;border:3px solid rgba(217,58,18,.16)}
.ring2{position:absolute;border-radius:50%;border:2px dashed rgba(10,10,10,.12)}
.tabs{position:absolute;left:50%;top:76px;transform:translateX(-50%);display:flex;gap:14px;z-index:5}
.tabs i{display:block;width:90px;height:8px;border-radius:4px;background:rgba(10,10,10,.12)}
.tabs i.on{background:#D93A12}.tabs i.done{background:rgba(10,10,10,.45)}
"""


# Line icons, drawn on screen stroke by stroke (one path each, 100x100 box).
# Ours: drawn for this channel, nothing to license.
ICONS = {
    "tulip": "M50 92 V52 M50 64 C40 57 31 60 27 71 M50 72 C60 65 69 67 73 76 M35 24 C33 40 39 52 50 52 C61 52 67 40 65 24 L57 33 L50 20 L43 33 Z",
    "house": "M16 50 L50 20 L84 50 M25 43 V84 H75 V43 M43 84 V62 H57 V84",
    "coin": "M50 16 A34 34 0 1 1 49.9 16 Z M50 30 V70 M61 38 C57 32 41 32 40 41 C39 50 61 49 61 59 C60 68 43 69 39 62",
    "doc": "M28 14 H62 L76 28 V86 H28 Z M62 14 V28 H76 M37 42 H67 M37 54 H67 M37 66 H57",
    "gavel": "M28 40 L48 20 L66 38 L46 58 Z M57 48 L84 75 M16 88 H58",
    "scales": "M50 18 V82 M30 82 H70 M20 32 H80 M20 32 L10 58 H30 Z M80 32 L70 58 H90 Z",
    "people": "M36 30 A11 11 0 1 1 35.9 30 Z M16 84 C16 60 56 60 56 84 M68 30 A9 9 0 1 1 67.9 30 Z M60 58 C68 52 88 56 88 78",
    "person": "M50 22 A14 14 0 1 1 49.9 22 Z M24 88 C24 58 76 58 76 88",
    "search": "M42 16 A26 26 0 1 1 41.9 16 Z M61 61 L86 86",
    "book": "M50 26 C40 18 24 18 14 22 V80 C24 76 40 76 50 84 C60 76 76 76 86 80 V22 C76 18 60 18 50 26 Z M50 26 V84",
    "down": "M12 86 H88 M16 26 L36 44 L52 36 L82 74 M82 74 L66 73 M82 74 L82 58",
    "up": "M12 86 H88 M16 74 L38 54 L52 62 L82 24 M82 24 L66 25 M82 24 L82 40",
    "bank": "M12 38 L50 16 L88 38 Z M22 44 V74 M40 44 V74 M60 44 V74 M78 44 V74 M12 82 H88",
    "ship": "M12 62 H88 L76 82 H24 Z M50 62 V14 M50 18 L74 52 H50",
    "virus": "M50 30 A20 20 0 1 1 49.9 30 Z M50 30 V16 M50 70 V84 M30 50 H16 M70 50 H84 M36 36 L26 26 M64 64 L74 74 M64 36 L74 26 M36 64 L26 74",
    "cross": "M24 24 L76 76 M76 24 L24 76",
    "check": "M18 52 L40 74 L82 28",
    "question": "M34 34 C34 14 68 14 68 34 C68 48 50 50 50 64 M50 80 V84",
    "calendar": "M16 24 H84 V86 H16 Z M16 40 H84 M34 14 V30 M66 14 V30 M30 54 H40 M46 54 H56 M62 54 H72 M30 68 H40 M46 68 H56",
    "hand": "M20 60 L40 40 L58 44 L82 30 M20 60 L36 76 L52 72 M58 44 L44 58 M52 72 L72 58 M82 30 L88 44",
    "clock": "M50 14 A36 36 0 1 1 49.9 14 Z M50 28 V50 L66 60",
    "pen": "M20 80 L26 62 L66 22 L78 34 L38 74 Z M60 28 L72 40 M20 80 L32 76",
    "globe": "M50 14 A36 36 0 1 1 49.9 14 Z M14 50 H86 M50 14 C34 30 34 70 50 86 M50 14 C66 30 66 70 50 86",
    "lock": "M26 46 H74 V86 H26 Z M36 46 V32 C36 14 64 14 64 32 V46 M50 62 V72",
    "fire": "M50 88 C28 88 22 68 30 52 C34 60 40 62 42 58 C38 42 46 26 58 14 C58 34 76 42 76 62 C76 78 66 88 50 88 Z",
}


def icon(name, size=320, color=INK, at=0.0, d=1.1, width=5):
    return A(f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" style="overflow:visible;display:block">'
             f'<path d="{ICONS[name]}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/></svg>',
             "draw", round(at, 3), d)


def badge(name, size=360, color=INK, ring=RED, at=0.0):
    """An icon inside a soft disc that pops in, then draws."""
    return A(f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:#fff;box-shadow:0 30px 80px rgba(10,10,10,.10);'
             f'display:flex;align-items:center;justify-content:center;border:6px solid {ring}">'
             + icon(name, int(size * .58), color, at + .25) + "</div>", "pop", round(at, 3), .5)


def kara_times(text, dur):
    """When each word of a words_kara line lights up (seconds after its start): [(word, t), ...]."""
    ws = text.split()
    lens = [max(len(re.sub(r"\W", "", w)), 1) + 1 for w in ws]
    out, acc = [], 0
    for w, n in zip(ws, lens):
        out.append((w, round(dur * acc / sum(lens), 3)))
        acc += n
    return out


def words_kara(text, start, dur, hl=(), size=72, serif=True, hide=False, color=INK, mark=None):
    """mark=(word index, at): that word gets a red underline that sweeps out at scene time `at` (statement_react)."""
    ws = text.split()
    lens = [max(len(re.sub(r"\W", "", w)), 1) + 1 for w in ws]
    acc, spans = 0, []
    hlw = {re.sub(r"\W", "", x).lower() for p in hl for x in p.split()}
    for i, (w, n) in enumerate(zip(ws, lens)):
        t = round(dur * acc / sum(lens), 3)
        acc += n
        c = RED if re.sub(r"\W", "", w).lower() in hlw else ""
        if mark and i == mark[0]:
            ul = A("", "growX", round(mark[1], 3), .4, style=f"position:absolute;left:2%;right:6%;bottom:-.06em;height:.09em;border-radius:6px;background:{RED}")
            spans.append(f'<span class="w" data-t="{t}"' + (f' data-c="{c}"' if c else "") + f' style="display:inline-block;position:relative">{H.escape(H.unescape(w))}{ul}</span>')
            continue
        spans.append(f'<span class="w" data-t="{t}"' + (f' data-c="{c}"' if c else "") + f' style="display:inline-block">{H.escape(H.unescape(w))}</span>')
    fam = "font-family:'Serif',serif;font-weight:700;letter-spacing:-.02em" if serif else "font-weight:600"
    return A(" ".join(spans), "kara", round(start, 3), dur, style=f"{fam};font-size:{size}px;line-height:1.12;color:{color}",
             **({"hide": 1} if hide else {}))


# 13 Nov (docs/production/cinematic-standard.md, build step 1): a camera. Each visual can move as a whole (push,
# pull, pan, rise, drift) over its own life, and a sketch beat's drawing and text move by different amounts in
# opposite directions (two-layer parallax), so a held drawing is never a still frame. Moves are small (at most
# 6% scale, 30 px) so nothing leaves the safe area; the layout check runs with the camera on.
CAMS = {
    "push": ((0, 0, 1.0), (0, 0, 1.04)),
    "pull": ((0, 0, 1.04), (0, 0, 1.0)),
    "pan_r": ((-16, 0, 1.02), (16, 0, 1.02)),
    "pan_l": ((16, 0, 1.02), (-16, 0, 1.02)),
    "rise": ((0, 16, 1.01), (0, -10, 1.03)),
    "drift": ((-10, 8, 1.0), (10, -8, 1.03)),
}
# 13 Nov, #7 first render: moves of 28 px at 3% put 11 elements up to 58 px past the safe edge; halved.
CAM_CYCLE = ("push", "pan_r", "drift", "pull", "pan_l", "rise")
CAM_USE = collections.Counter()


def kf_attr(frames):
    return H.escape(json.dumps(frames))


def camera(inner, mode, t0, dur, full=True):
    """Wrap a visual in a keyframed move; mode is a CAMS name, a list of (t_frac, x, y, scale) or None."""
    if not mode:
        return inner
    CAM_USE[mode if isinstance(mode, str) else "custom"] += 1
    if isinstance(mode, str):
        (x0, y0, s0), (x1, y1, s1) = CAMS[mode]
        frames = [[round(t0, 3), x0, y0, s0, 1, 0], [round(t0 + dur, 3), x1, y1, s1, 1, 0]]
    else:
        frames = [[round(t0 + f * dur, 3), x, y, sc, 1, 0] for f, x, y, sc in mode]
    # full=False on a chapter card: width:100% there let the card stretch past the frame (#7, first render)
    return A(inner, "kf", round(t0, 3), round(dur, 3), kf=kf_attr(frames), cam=1,
             style="width:100%;transform-origin:center" if full else "transform-origin:center")


def parallax(inner, t0, dur, dx):
    """One layer of a two-layer parallax: slides dx px across the visual's life (the other layer goes the other way)."""
    frames = [[round(t0, 3), -dx, 0, 1, 1, 0], [round(t0 + dur, 3), dx, 0, 1, 1, 0]]
    return A(inner, "kf", round(t0, 3), round(dur, 3), kf=kf_attr(frames), cam=1)


PACING = []          # (kind, steps, last step at, sentence length): written to pacing.json by make()


def pace(i, n, t0, dur, kind="", span=.55, gap=.9, lead=.1):
    """When step i of n appears (13 Nov). Steps used to be spread over 70 to 75% of the sentence, so on a short
    sentence the last box of a flow landed after its words (#5). Now every step is up by `span` of the sentence
    and no two steps are more than `gap` seconds apart, so the last step lands while it is still being said."""
    step = min(gap, dur * span / max(n - 1, 1)) if n > 1 else 0
    at = t0 + lead + i * step
    if i == n - 1 and kind:
        PACING.append((kind, n, round(at - t0, 2), round(dur, 2), round(lead + (n - 1) * dur * .75 / n, 2)))   # last: the old pacing
    return at


def _snd(*events):
    """16 Nov: an HTML visual's actions for the action-timed sound (same log as the drawings, sketch.SOUND_LOG)."""
    sketch.SOUND_LOG.append(dict(name="html", t0=0, events=[(e[0], round(e[1], 3), None, e[2] if len(e) > 2 else {}) for e in events]))


# 18 Nov (YouTube #12, the 17 Nov next improvement): held life for the HTML text visuals. sketch.held_life (17 Nov)
# keeps finished drawings moving, but the HTML kinds (number, compare, list, flow, timeline, term, icon, icons,
# verdict, split, quote, statement) froze once their entrance ended, and those were the last static seconds of #11.
# Now each card or item, once it has landed, gets its own small idle motion (motion.JS fx "idle": a vertical bob of a
# few px and a fraction of a degree of tilt, eased in over .6 s, each with its own phase and period, so two compare
# cards move out of step and list items breathe in turn). It is a wrapper around the element, so the entrance
# transform is untouched; it is silent. Off with ep["text_life"] = False (an exact re-render of #1 to #11).
TEXT_LIFE = True
IDLE_N = [0]
# Measured on #12's own text spans (held_life_check --text): at the first amplitudes (2 to 4 px, 0.1 to 0.4 degrees)
# the idle layer lifted the quietest seconds (0.15 to 0.36 grey levels) but none crossed the 0.5 still line, so the
# static share did not move (17.9% both ways). IDLE_GAIN scales every amplitude; 2.2 is the setting in use.
IDLE_GAIN = 2.2


def idle(inner, at, amp=3.0, rot=.22, style="", w=None):
    """Wrap a landed HTML element in its held-life layer (see TEXT_LIFE)."""
    if not TEXT_LIFE:
        return f'<div style="{style}">{inner}</div>' if style else inner
    IDLE_N[0] += 1
    n = IDLE_N[0]
    w = w or round(1.7 + .45 * ((n * 7) % 5) / 4, 2)          # periods 2.7 to 3.7 s: neighbours never in step
    amp, rot = round(amp * IDLE_GAIN, 2), round(rot * IDLE_GAIN, 3)
    return A(inner, "idle", round(at, 3), .6, amp=amp, rot=rot if n % 2 else -rot, w=w, ph=round((n * 2.399) % 6.283, 3),
             style=style)


def visual(show, t0, dur):
    k = show.get("kind", "statement")
    n_ = len(show.get("items", ()))
    if k == "number":
        _snd(("hit", t0 + .2 + min(1.6, dur * .6)))
    elif k == "list":
        _snd(*[("softpop", pace(i, n_, t0 + .1, dur) + .25) for i in range(n_)])
    elif k == "compare":
        _snd(("hit", t0 + .45), ("hit", t0 + compare_times(show, dur)[0] + .25, {}))     # the re-acts add their own tocks
    elif k == "term":
        _snd(("hit", t0 + .35))
    elif k == "icon":
        _snd(("softpop", t0 + .25), ("marker", t0 + .25, dict(sec=.8)))
    elif k == "icons":
        _snd(*[("softpop", pace(i, n_, t0 + .05, dur) + .25) for i in range(n_)])
    elif k == "timeline":
        _snd(("marker", t0, dict(sec=min(1.0, dur * .4))), *[("tock", pace(i, n_, t0 + .2, dur) + .35) for i in range(n_)])
    elif k == "flow":
        _snd(*[("softpop", pace(i, n_, t0, dur) + .25) for i in range(n_)])
    elif k == "verdict":
        _snd(("stamp", t0 + dur * .55 + .3))
    elif k == "split":
        _snd(("softpop", t0 + .3), ("hit", t0 + dur * .4 + .2), ("softpop", t0 + dur * .45 + .3))
    if k == "statement":
        if STATEMENT_REACT and show.get("react", True) and show.get("_say") and show.get("hl"):
            return statement_react(show, t0, dur)
        return idle(words_kara(show["text"], t0, dur * .9, show.get("hl", ()), size=show.get("size", 112)), t0 + min(dur * .9, 2.5), amp=2.2, rot=.12)
    if k == "number":
        v = show["value"]
        dec = show.get("dec", 0)
        # 19 Nov (#13): count_d="sentence" counts across the whole sentence instead of 1.6 s (a number that travels,
        # from start to value, keeps the opening minute moving: #13's $483 card held still 3 s in its first cut)
        cd = dur * .9 if show.get("count_d") == "sentence" else min(1.6, dur * .6)
        num = A("0", "count", t0 + .2, cd, cls="num", style=f"font-size:220px;line-height:1;color:{RED}",
                **{"from": show.get("start", 0), "to": v, "dec": dec, "pre": show.get("pre", ""), "suf": show.get("suf", "")})
        lab = A(H.escape(show.get("label", "")), "rise", t0 + .5, .5, style="font-size:48px;font-weight:500;margin-top:24px;opacity:.85")
        if NUMBER_REACT and show.get("react", True) and show.get("_say"):
            return number_react(num, lab, show, t0, dur, t0 + .2 + cd)
        return idle(num, t0 + .2 + cd, amp=3.5, rot=.35) + idle(lab, t0 + 1.0, amp=2.0, rot=.1)
    if k == "list":
        n = len(show["items"])
        out = ""
        for i, it in enumerate(show["items"]):
            at = pace(i, n, t0 + .1, dur, "list")
            out += idle(A(f'<span style="color:{RED};font-family:&quot;Serif&quot;;font-weight:700;margin-right:28px">{i + 1:02d}</span>{H.escape(it)}',
                          "rise", at, .45,
                          style="font-family:'Serif',serif;font-weight:700;font-size:78px;line-height:1.15;margin:16px 0"), at + .5, amp=2.6, rot=.15)
        return (A(H.escape(show.get("title", "")), "fade", t0, .4, cls="lbl", style="margin-bottom:18px") if show.get("title") else "") + out
    if k == "compare":
        (l1, v1), (l2, v2) = show["left"], show["right"]
        r_at, r_react = compare_times(show, dur)
        bar = lambda d: (A("", "growX", t0 + d + .08, .45, style=f"height:9px;width:70%;margin:10px 0 0;border-radius:5px;background:{RED}")
                         if d is not None else "")
        l_react = compare_left_react(r_at)
        col = lambda lab, val, c, d, rd=None: idle(A(f'<div class="lbl">{H.escape(lab)}</div><div class="num" style="font-size:150px;line-height:1.05;color:{c}">{H.escape(val)}</div>'
                                                     + bar(rd),
                                                     "pop", t0 + d, .5, style="background:#fff;border-radius:28px;padding:48px 56px;box-shadow:0 24px 60px rgba(10,10,10,.1)"),
                                                   t0 + d + .55, amp=4.0, rot=.4, style="flex:1")
        right = col(l2, v2, TEAL, r_at, r_react)
        if r_react is not None:                     # 4 Dec (#21): the right value's second movement, on its word
            ta = round(t0 + r_react, 3)
            REACTS.append(ta)
            COMPARE_REACTS.append(ta)
            kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .1, 0, 7, .97, 1, -1.0], [ta + .28, 0, -9, 1.03, 1, .7],
                  [ta + .5, 0, 2, .995, 1, -.25], [ta + .8, 0, 0, 1, 1, 0]]
            sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .08, None, {})]))
            right = (f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="flex:1;transform-origin:50% 80%;display:flex">'
                     f'{right}</div>')
        left = col(l1, v1, INK, .2, l_react)
        if l_react is not None:                     # 4 Dec (#21): the left value re-acts while the right one waits
            ta = round(t0 + l_react, 3)
            REACTS.append(ta)
            COMPARE_REACTS.append(ta)
            kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .1, 0, 7, .97, 1, 1.0], [ta + .28, 0, -9, 1.03, 1, -.7],
                  [ta + .5, 0, 2, .995, 1, .25], [ta + .8, 0, 0, 1, 1, 0]]
            sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .08, None, {})]))
            left = (f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="flex:1;transform-origin:50% 80%;display:flex">'
                    f'{left}</div>')
        return (f'<div style="display:flex;gap:56px">{left}{right}</div>'
                + (A(H.escape(show.get("note", "")), "rise", t0 + max(dur * .6, min(r_at + .6, dur - .6)), .5,
                     style="font-size:52px;font-weight:500;margin-top:40px;opacity:.85")
                   if show.get("note") else ""))
    if k == "term":
        return (idle(A(H.escape(show["term"]), "pop", t0 + .1, .5, cls="num", style=f"font-size:200px;line-height:1;color:{RED}"), t0 + .7, amp=3.5, rot=.35)
                + idle(A(H.escape(show["text"]), "rise", t0 + .7, .6, style="font-size:58px;font-weight:500;line-height:1.3;margin-top:30px;max-width:1450px"), t0 + 1.4, amp=2.0, rot=.08))
    if k == "icon":            # big drawn icon beside a line of text
        side = idle(badge(show["icon"], show.get("isize", 470), at=t0, ring=show.get("ring", RED)), t0 + 1.2, amp=5.0, rot=1.2)
        txt = idle(words_kara(show["text"], t0 + .3, dur * .85, show.get("hl", ()), size=int(show.get("size", 96) * 1.18)), t0 + .3 + min(dur * .85, 2.5), amp=2.0, rot=.1)
        return (f'<div style="display:flex;align-items:center;gap:90px">{side}<div style="flex:1">'
                + (A(H.escape(show["label"]), "fade", t0, .4, cls="lbl", style="margin-bottom:22px") if show.get("label") else "")
                + txt + "</div></div>")
    if k == "icons":           # a row of drawn icons, each with its label, one after another
        n = len(show["items"])
        cells = ""
        for i, (ic, lab) in enumerate(show["items"]):
            at = pace(i, n, t0 + .05, dur, "icons")
            cells += (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:34px">'
                      + idle(badge(ic, 330, at=at, ring=RED if i == show.get("hi", -1) else "rgba(10,10,10,.12)"), at + 1.0, amp=4.5, rot=1.0)
                      + A(H.escape(lab), "rise", at + .3, .45, style="font-family:'Serif',serif;font-weight:700;font-size:66px;text-align:center;line-height:1.1")
                      + "</div>")
        return ((A(H.escape(show["title"]), "fade", t0, .4, cls="lbl", style="margin-bottom:46px;text-align:center") if show.get("title") else "")
                + f'<div style="display:flex;gap:40px;justify-content:center">{cells}</div>')
    if k == "timeline":        # a line that draws, dates that pop on it
        n = len(show["items"])
        line = A("", "growX", t0, min(1.2, dur * .4), style=f"position:absolute;left:0;right:0;top:146px;height:10px;border-radius:4px;background:{INK}")
        pts = ""
        for i, (when, lab) in enumerate(show["items"]):
            x = 4 + 92 * i / max(n - 1, 1)
            at = pace(i, n, t0 + .2, dur, "timeline")
            hot = i == show.get("hi", n - 1)
            pts += (f'<div style="position:absolute;left:{x}%;top:0;transform:translateX(-50%);width:420px;text-align:center">'
                    + idle(A(H.escape(when), "rise", at, .4, cls="num", style=f"font-size:84px;color:{RED if hot else INK};height:120px"), at + .5, amp=3.0, rot=.3)
                    + A("", "pop", at + .1, .4, style=f"width:44px;height:44px;border-radius:50%;margin:0 auto;background:{RED if hot else '#fff'};border:8px solid {RED if hot else INK};box-sizing:border-box")
                    + idle(A(H.escape(lab), "rise", at + .25, .45, style="font-size:50px;font-weight:600;margin-top:34px;line-height:1.2"), at + .8, amp=2.4, rot=.2)
                    + "</div>")
        return ((A(H.escape(show["title"]), "fade", t0, .4, cls="lbl", style="margin-bottom:40px") if show.get("title") else "")
                + f'<div style="position:relative;height:420px;margin:0 140px">{line}{pts}</div>')
    if k == "flow":            # boxes joined by arrows: cause and effect
        n = len(show["items"])
        out = ""
        for i, (ic, lab) in enumerate(show["items"]):
            at = pace(i, n, t0, dur, "flow")
            hot = i == n - 1
            out += idle(A(f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px">{icon(ic, 210, RED if hot else INK, at + .2, .8, 6)}'
                          f'<div style="font-family:Sans;font-size:52px;font-weight:600;text-align:center;line-height:1.15">{H.escape(lab)}</div></div>',
                          "pop", at, .45, style=f"width:410px;background:#fff;border-radius:34px;padding:52px 24px;box-shadow:0 24px 60px rgba(10,10,10,.09);border:4px solid {RED if hot else 'transparent'}"),
                        at + 1.0, amp=4.0, rot=.5)
            if i < n - 1:
                out += A('<svg width="110" height="60" viewBox="0 0 110 60"><path d="M6 30 H96 M76 12 L98 30 L76 48" fill="none" stroke="#D93A12" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
                         "draw", at + .35, .5)
        return ((A(H.escape(show["title"]), "fade", t0, .4, cls="lbl", style="margin-bottom:44px;text-align:center") if show.get("title") else "")
                + f'<div style="display:flex;align-items:center;justify-content:center;gap:26px">{out}</div>')
    if k == "verdict":         # a claim, then a stamp: MYTH, TRUE, LEGEND
        st = show.get("stamp", "MYTH")
        col = TEAL if st in ("TRUE", "FACT") else RED
        return (f'<div style="position:relative;display:inline-block">'
                + (icon(show["icon"], 300, INK, t0, 1.0) if show.get("icon") else "")
                + idle(words_kara(show["text"], t0 + .2, dur * .5, (), size=show.get("size", 104)), t0 + .2 + min(dur * .5, 2.0), amp=2.2, rot=.12)
                + A(st, "stamp", t0 + dur * .55, .35, rot=-9,
                    style=f"position:absolute;right:-30px;bottom:-190px;white-space:nowrap;font-family:'Serif',serif;font-weight:700;font-size:120px;color:{col};"
                          f"border:12px solid {col};border-radius:20px;padding:6px 40px;letter-spacing:.06em;background:rgba(247,245,242,.85)")
                + "</div>")
    if k == "quote":           # a sourced quote, attributed
        # 3 Dec (#20): the quote's line re-acts on its highlighted word like a statement (quote_react)
        qline = None
        if QUOTE_REACT and show.get("react", True) and show.get("_say") and show.get("hl"):
            qline = line_react(show["text"], show["_say"], show.get("hl", ()), t0 + .25, max(min(dur * .7, 1.0), dur * .55),
                               show.get("size", 92), t0, dur, rot=.08, amp=2.0, log=QUOTE_REACTS)
        if qline is None:
            qline = idle(words_kara(show["text"], t0 + .25, dur * .7, show.get("hl", ()), size=show.get("size", 92)), t0 + .25 + min(dur * .7, 2.5), amp=2.0, rot=.08)
        return (idle(A("“", "pop", t0, .4, cls="num", style=f"font-size:340px;line-height:.6;color:{RED};height:150px"), t0 + .5, amp=4.0, rot=1.0)
                + qline
                + A(f'<span style="display:inline-block;width:70px;height:6px;background:{RED};vertical-align:middle;margin-right:24px"></span>'
                    + H.escape(show["who"]), "rise", t0 + dur * .55, .5, style="font-size:46px;font-weight:600;margin-top:44px"))
    if k == "split":           # two sides, each with an icon: before and after, legend and archive
        (i1, l1, s1), (i2, l2, s2) = show["left"], show["right"]
        side = lambda ic, lab, sub, c, at, ring: idle(A(
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:30px;text-align:center">{badge(ic, 360, c, ring, at + .1)}'
            f'<div class="lbl">{H.escape(lab)}</div><div style="font-family:\'Serif\',serif;font-weight:700;font-size:88px;line-height:1.1;color:{c}">{H.escape(sub)}</div></div>',
            "rise", at, .5), at + 1.1, amp=4.0, rot=.4, style="flex:1")
        mid = A(H.escape(show.get("mid", "vs")), "pop", t0 + dur * .4, .4, cls="num", style=f"font-size:90px;color:{RED};align-self:center")
        return f'<div style="display:flex;gap:40px;align-items:flex-start">{side(i1, l1, s1, INK, t0, "rgba(10,10,10,.12)")}{mid}{side(i2, l2, s2, TEAL, t0 + dur * .45, TEAL)}</div>'
    if k == "sketch":          # a hand-drawn scene that draws itself on, beside the line it illustrates
        art = sketch.scene(show["art"], t0 + .1, max(dur * .8, 1.2), seed=hash(show.get("text", "")) % 97, **show.get("opts", {}))
        if SKETCH_REACT and show.get("react", True) and show.get("_say"):      # 4 Dec (#21): re-acts like a scene
            key = show.get("key") or (re.sub(r"[^\w$%' ]", "", show["hl"][0]).strip() if show.get("hl") else None)
            art = scene_react(art, show["_say"], key, t0, dur)
            SKETCH_REACTS.append(REACTS[-1])
        txt = (A(H.escape(show["label"]), "fade", t0, .4, cls="lbl", style="margin-bottom:22px") if show.get("label") else "")
        txt += words_kara(show.get("text", ""), t0 + .25, dur * .8, show.get("hl", ()), size=show.get("size", 92)) if show.get("text") else ""
        if show.get("parallax", True):                  # 13 Nov: the drawing drifts 12 px, the words 4 px the other way
            sgn = -1 if show.get("flip") else 1
            art = parallax(art, t0, max(dur, 1.2) + 1.0, 12 * sgn)
            txt = parallax(txt, t0, max(dur, 1.2) + 1.0, -4 * sgn)
        left, right = (art, txt) if show.get("flip") else (txt, art)
        lw = "820px" if not show.get("flip") else "800px"
        return (f'<div style="display:flex;align-items:center;gap:60px;margin:0 -36px">'
                f'<div style="width:{lw};flex:none">{left}</div><div style="flex:1;display:flex;justify-content:center"><div>{right}</div></div></div>')
    if k == "scene":           # the drawing alone, big, with a heading above
        art = sketch.scene(show["art"], t0 + .1, max(dur * .8, 1.2), **show.get("opts", {}))
        if SCENE_REACT and show.get("react", True) and show.get("_say"):
            keys = show.get("key")
            for key in (keys if isinstance(keys, (list, tuple)) else [keys]):     # a list: one re-act per key word
                art = scene_react(art, show["_say"], key, t0, dur)
        return ((A(H.escape(show["label"]), "fade", t0, .4, cls="lbl", style="margin-bottom:10px;text-align:center") if show.get("label") else "")
                + f'<div style="display:flex;justify-content:center;transform:scale(1.05)">{art}</div>')
    raise ValueError(k)


# 30 Nov (YouTube #17, the 23 Nov next improvement): a drawn scene used to draw itself on and then only boil and sway
# while the narration ran, so the quietest windows of #16 were scenes held under a sentence (0.64 to 0.69). Now a
# scene re-acts on its sentence's key word (show["key"], or the last word with a digit in it, or else the sentence's
# last long word): the drawing jumps, tilts and settles (a 0.85 s keyframed punch), a red ring bursts behind it, and a
# tock is heard on the same frame. Off with SCENE_REACT = False or show["react"] = False.
SCENE_REACT = True
_STOP = set("there their these those which would could about after before every other never think""".split())


def react_key(say, key=None):
    """(word, character position) of the word a scene re-acts on."""
    low = say.lower()
    if key and low.find(key.lower()) >= 0:
        return key, low.find(key.lower())
    toks = [(m.group(0), m.start()) for m in re.finditer(r"[A-Za-z0-9$%',.]+", say)]
    dig = [x for x in toks if re.search(r"[0-9]", x[0])]
    if dig:
        return dig[-1]
    num = ("hundred", "thousand", "million", "billion", "percent")
    spoken = [x for x in toks if any(n in x[0].lower() for n in num)]
    if spoken:
        return spoken[-1]
    long_ = [x for x in toks if len(x[0].strip(".,'")) >= 5 and x[0].lower().strip(".,") not in _STOP]
    return (long_ or toks or [("", 0)])[-1]


def scene_react(art, say, key, t0, dur):
    word, pos = react_key(say, key)
    ta = t0 + dur * (pos / max(len(say), 1))
    ta = round(min(max(ta, t0 + .8), t0 + max(dur - .3, .8)), 3)       # after the first strokes, before the line ends
    REACTS.append(ta)
    # the punch stays inside the drawing's box (scale at most 1.035, lift 8 px) so the layout check stays at 0;
    # most of the movement is the tilt and the settle
    kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .12, 0, -8, 1.035, 1, -2.2], [ta + .32, 0, 3, .975, 1, 1.6],
          [ta + .55, 0, -3, 1.01, 1, -.6], [ta + .85, 0, 0, 1, 1, 0]]
    ring = [[0, 0, 0, .5, 0], [ta, 0, 0, .5, 0], [ta + .06, 0, 0, .62, .55], [ta + .75, 0, 0, 1.45, 0]]
    sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .1, None, {})]))
    return (f'<div style="position:relative">'
            f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(ring)}\' style="position:absolute;left:50%;top:50%;'
            f'width:560px;height:560px;margin:-280px 0 0 -280px;border-radius:50%;border:10px solid {RED};opacity:0"></div>'
            f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="transform-origin:50% 90%">{art}</div></div>')


REACTS = []


# 1 Dec (YouTube #18, the 30 Nov next improvement): #17's quietest window (0.72 at 1:07) was a number card that
# counted to its value in 1.6 s and then only drifted while the narration ran on. Now a number card re-acts on its
# sentence's key word too (show["key"], else react_key's choice; never before the count lands): the figure re-settles
# (a quick drop, squash and spring back), a red underline sweeps out under its label and a tock lands on the frame.
# Off with NUMBER_REACT = False or show["react"] = False.
NUMBER_REACT = True


def number_react(num, lab, show, t0, dur, landed):
    say = show["_say"]
    word, pos = react_key(say, show.get("key"))
    ta = t0 + dur * (pos / max(len(say), 1))
    ta = round(min(max(ta, landed + .35), t0 + max(dur - .3, .8)), 3)      # after the count lands, before the line ends
    if ta - landed < .35:                                                 # a sentence too short for a second movement
        return idle(num, landed, amp=3.5, rot=.35) + idle(lab, t0 + 1.0, amp=2.0, rot=.1)
    REACTS.append(ta)
    kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .1, 0, 6, .965, 1, -1.2], [ta + .28, 0, -7, 1.03, 1, .8],
          [ta + .5, 0, 2, .995, 1, -.3], [ta + .8, 0, 0, 1, 1, 0]]
    bar = A("", "growX", ta + .08, .45, style=f"height:9px;width:62%;margin:14px auto 0;border-radius:5px;background:{RED}")
    sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .08, None, {})]))
    fig = (f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="transform-origin:50% 80%">'
           f'{idle(num, landed, amp=3.5, rot=.35)}</div>')
    return fig + idle(lab + bar, t0 + 1.0, amp=2.0, rot=.1)


# 2 Dec (YouTube #19, the 1 Dec next improvement): #18's quietest windows were statements held under the narration
# (a line of big words that lit up and then only bobbed). Now a statement with a highlighted word re-acts on it: when
# the narration says that word (its place in the sentence; never before the word has lit up on screen), the line
# re-settles (a drop, squash and spring back, 0.8 s keyframes), a red underline sweeps out under the word, and a tock
# lands on the frame. If the sentence never says the word, the re-act comes 0.5 s after the line has finished
# writing, when there is time left for it. Off with STATEMENT_REACT = False or show["react"] = False.
STATEMENT_REACT = True


def statement_react(show, t0, dur):
    text, say, hl = show["text"], show["_say"], show.get("hl", ())
    # the line writes itself over 60% of its sentence (not 90%), so a highlighted last word lights up before it is
    # said and there is room left for the re-act (#19's first render: 0 of 4 statements had room at 90%)
    size, kd = show.get("size", 112), max(min(dur * .9, 1.0), dur * .6)
    times = kara_times(text, kd)
    norm = lambda w: re.sub(r"\W", "", w).lower()
    hlw = [norm(x) for p in hl for x in p.split()]
    idx = next((i for i, (w, _) in enumerate(times) if norm(w) in hlw), None)
    plain = idle(words_kara(text, t0, kd, hl, size=size), t0 + min(kd, 2.5), amp=2.2, rot=.12)
    if idx is None:
        return plain
    lit = t0 + times[idx][1]
    pos = say.lower().find(norm(times[idx][0]))
    ta = t0 + dur * (pos / max(len(say), 1)) if pos >= 0 else t0 + kd + .5
    ta = round(min(max(ta, lit + .45), t0 + max(dur - .3, .8)), 3)      # said, never before it lit, before the line ends
    if ta - lit < .45:                                           # no room left in the line for a second movement
        return plain
    REACTS.append(ta)
    STATEMENT_REACTS.append(ta)
    kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .1, 0, 7, .97, 1, -.9], [ta + .28, 0, -8, 1.025, 1, .6],
          [ta + .5, 0, 2, .995, 1, -.2], [ta + .8, 0, 0, 1, 1, 0]]
    sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .08, None, {})]))
    line = words_kara(text, t0, kd, hl, size=size, mark=(idx, ta + .06))
    return (f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="transform-origin:50% 80%">'
            f'{idle(line, t0 + min(kd, 2.5), amp=2.2, rot=.12)}</div>')


STATEMENT_REACTS = []


# 3 Dec (YouTube #20, the 2 Dec next improvement): #19's quietest window (0.83 at 3:24) was a quote card held under
# its sentence: the quote wrote itself and then only bobbed. line_react is the statement re-act made general (the
# line, where it starts writing, how long it writes, its size): a quote with a highlighted word now re-settles when
# the narration says that word, with the red underline and the tock. Off with QUOTE_REACT = False or
# show["react"] = False. And a chapter card's drawing used to draw itself on and then only push in (#19: 0.97 at
# 2:33): now it re-acts as the title's last word is said, after its strokes (card_react). Off with CARD_REACT = False.
QUOTE_REACT = True
CARD_REACT = True
QUOTE_REACTS, CARD_REACTS = [], []


def line_react(text, say, hl, w0, kd, size, t0, dur, rot=.12, amp=2.2, log=None):
    """A line of words that writes itself from w0 over kd s, then re-acts on its first highlighted word when the
    sentence `say` (spoken from t0 for dur s) reaches it. None when there is no room for a second movement."""
    times = kara_times(text, kd)
    norm = lambda w: re.sub(r"\W", "", w).lower()
    hlw = [norm(x) for p in hl for x in p.split()]
    idx = next((i for i, (w, _) in enumerate(times) if norm(w) in hlw), None)
    if idx is None:
        return None
    lit = w0 + times[idx][1]
    pos = say.lower().find(norm(times[idx][0]))
    ta = t0 + dur * (pos / max(len(say), 1)) if pos >= 0 else w0 + kd + .5
    ta = round(min(max(ta, lit + .45), t0 + max(dur - .3, .8)), 3)
    if ta - lit < .45:
        return None
    REACTS.append(ta)
    if log is not None:
        log.append(ta)
    kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .1, 0, 7, .97, 1, -.9], [ta + .28, 0, -8, 1.025, 1, .6],
          [ta + .5, 0, 2, .995, 1, -.2], [ta + .8, 0, 0, 1, 1, 0]]
    sketch.SOUND_LOG.append(dict(name="react", t0=t0, events=[("tock", ta + .08, None, {})]))
    line = words_kara(text, w0, kd, hl, size=size, mark=(idx, ta + .06))
    return (f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="transform-origin:50% 80%">'
            f'{idle(line, w0 + min(kd, 2.5), amp=amp, rot=rot)}</div>')


def react_at(art, ta):
    """scene_react's punch, ring and tock at a given time (a chapter card's drawing)."""
    REACTS.append(ta)
    CARD_REACTS.append(ta)
    kf = [[0, 0, 0, 1, 1, 0], [ta, 0, 0, 1, 1, 0], [ta + .12, 0, -8, 1.035, 1, -2.2], [ta + .32, 0, 3, .975, 1, 1.6],
          [ta + .55, 0, -3, 1.01, 1, -.6], [ta + .85, 0, 0, 1, 1, 0]]
    ring = [[0, 0, 0, .5, 0], [ta, 0, 0, .5, 0], [ta + .06, 0, 0, .62, .55], [ta + .75, 0, 0, 1.45, 0]]
    sketch.SOUND_LOG.append(dict(name="react", t0=0, events=[("tock", ta + .1, None, {})]))
    return (f'<div style="position:relative">'
            f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(ring)}\' style="position:absolute;left:50%;top:50%;'
            f'width:520px;height:520px;margin:-260px 0 0 -260px;border-radius:50%;border:10px solid {RED};opacity:0"></div>'
            f'<div class="a" data-fx="kf" data-at="0" data-d="1" data-kf=\'{json.dumps(kf)}\' style="transform-origin:50% 90%">{art}</div></div>')


def card_react_time(dur, card_dur):
    """The title's last word is said near the end of its audio (the card's voice starts at .35 s); the drawing draws
    over max(dur, 1.4) s from .3 s. React once both have happened, and leave the 0.85 s movement room on the card."""
    ta = max(.35 + dur * .85, .3 + max(dur, 1.4) * .75)
    return round(min(ta, card_dur - .9), 3)


# 4 Dec (YouTube #21, the 3 Dec next improvement): #20's quietest window (0.94 at 1:49) was the puzzle beat: a sketch
# that drew itself and then only boiled, and a compare card whose right value popped at a fixed 45% of its sentence and
# then only bobbed. Now (COMPARE_REACT) the right value pops when the narration says it (show["key"], else
# react_key's choice: the sentence's last number) and, 0.55 s later, re-settles with a red underline under it and a
# tock; and (SKETCH_REACT) a sketch's drawing re-acts like a scene on its highlighted word (show["key"], else its
# first hl word), with the punch, the red ring and the tock. Off with COMPARE_REACT / SKETCH_REACT = False or
# show["react"] = False.
COMPARE_REACT = True
SKETCH_REACT = True
COMPARE_REACTS, SKETCH_REACTS = [], []


def compare_left_react(r_at):
    """4 Dec (#21's motion check): when the right value waits more than 1.8 s after the left one has landed (0.7 s),
    the left value re-acts halfway, so the card never holds still for that long (#21's first render: 3 static seconds
    at 2:55 on a compare whose right value came on the sentence's last words)."""
    if not COMPARE_REACT or r_at - .7 < 1.8:
        return None
    return round((.7 + r_at) / 2, 3)


def compare_times(show, dur):
    """(when the right value pops, when it re-acts or None), in seconds from the visual's start."""
    if not (COMPARE_REACT and show.get("react", True) and show.get("_say")):
        return dur * .45, None
    say = show["_say"]
    word, pos = react_key(say, show.get("key"))
    tw = dur * (pos / max(len(say), 1))
    r_at = round(min(max(tw - .1, .9), max(dur - 1.0, .9)), 3)      # after the left value, with room to be read
    r_re = r_at + .55
    return r_at, (round(r_re, 3) if dur - r_re >= .45 else None)


# 4 Dec (YouTube #21, the 3 Dec next improvement, second half): #20's opening minute had two static seconds that were
# found only after the full render and cost a patch. opening_check renders the drawn page's first 60 s at 6 frames a
# second on a 160 x 90 grey copy (the films' motion measure) before the full render, and the filmed beats that start
# in it at 6 fps (_cine_motion; added after #21's first render, whose one static second was inside a filmed beat),
# and stops the build on any static second
# (ep["opening_check"] = False or --skip-opening to go on). About 2 minutes instead of a render and a patch.
def _cine_motion(items, work, secs, fps):
    """4 Dec (#21): the filmed beats that start in the opening minute, rendered at 6 fps (seconds, not minutes) and
    measured the same way: {film second: mean motion}. The first version skipped them, and #21's first render had a
    static second at 0:14 inside a filmed beat."""
    import cine
    out = {}
    cdir = work / "cine"
    cdir.mkdir(exist_ok=True)
    for k, it in enumerate(items):
        if it["t"] >= secs:
            continue
        built = it["show"]["shot"](W, Hh, it["dur"], dict(say=it["say"], segs=it["segs"], chapter=it["chapter"]))
        h_, dur = cine.film_html(built["shots"], W, Hh)
        mp4, _ = cine.render(h_, dur, cdir, f"oc{k}", W, Hh, fps=fps)
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", "scale=160:90,format=gray", "-f", "rawvideo", "-"],
                           capture_output=True, check=True)
        f = np.frombuffer(r.stdout, np.uint8).reshape(-1, 90, 160).astype(np.float32)
        d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
        for i in range(len(d)):                                  # frame step i ends at it["t"] + (i + 1) / fps
            s_ = int(it["t"] + (i + 1) / fps - 1e-6)
            out.setdefault(s_, []).append(float(d[i]))
    return {s_: float(np.mean(v)) for s_, v in out.items() if len(v) >= fps // 2}


def opening_check(html, work, cine_spans, secs=60, fps=6, still=.5, cine_items=()):
    import io
    from PIL import Image
    src = work / "opening.html"
    src.write_text(html)
    frames = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": Hh})
        pg.goto(src.resolve().as_uri())
        pg.evaluate("Promise.all([400,500,600].map(w => document.fonts.load(w + ' 40px Sans')).concat([document.fonts.load(\"700 40px 'Serif'\")]))")
        pg.evaluate("fitSketches()")
        for f in range(secs * fps + 1):
            pg.evaluate(f"seek({f / fps})")
            im = Image.open(io.BytesIO(pg.screenshot(type="jpeg", quality=80))).convert("L").resize((160, 90))
            frames.append(np.asarray(im, np.float32))
        b.close()
    d = np.abs(np.diff(np.stack(frames), axis=0)).mean(axis=(1, 2))
    per = [float(d[i:i + fps].mean()) for i in range(0, len(d) - fps + 1, fps)]
    filmed = lambda s: sum(max(0, min(s + 1, b_) - max(s, a_)) for a_, b_ in cine_spans) >= .5
    cm = _cine_motion(cine_items, work, secs, fps) if cine_items else {}
    static = [s for s, v in enumerate(per) if v < still and not filmed(s)]
    # the 6 fps render of a filmed beat reads higher than the final file sampled at 6 fps (frame phase, encoding):
    # #21's static second read 0.55 here and 0.46 in the film, so filmed seconds get a 30% margin (under 0.65)
    static_filmed = [s for s, v in sorted(cm.items()) if s < secs and filmed(s) and v < still * 1.3]
    static = sorted(static + static_filmed)
    drawn = [v for s, v in enumerate(per) if not filmed(s)]
    rep = dict(seconds=len(per), drawn_seconds=len(drawn), static_s=static, filmed_static_s=static_filmed,
               filmed_lowest=round(min(v for s, v in cm.items() if s < secs and filmed(s)), 2) if cm else None,
               lowest=round(min(drawn), 2) if drawn else None,
               lowest_at=next((s for s, v in enumerate(per) if not filmed(s) and v == min(drawn)), None) if drawn else None,
               per_second=[None if filmed(s) else round(v, 2) for s, v in enumerate(per)],
               filmed_per_second={s: round(v, 2) for s, v in sorted(cm.items()) if s < secs})
    json.dump(rep, open(work / "opening_check.json", "w"), indent=1)
    print(f"  opening check (page and filmed beats, before the render): {len(drawn)} drawn seconds in the first {secs} s, "
          f"{len(static)} static {static} (filmed {static_filmed}), lowest drawn {rep['lowest']} at {rep['lowest_at']} s, "
          f"lowest filmed {rep['filmed_lowest']}", flush=True)
    return rep


def synth(ep, voice_name, work=None):
    """11 Nov: every line is cached in work/synth.pkl, keyed on the voice, the speed and the words, so a
    re-render after a visual fix, a timing check before the render, or a one-line script edit only
    synthesises what changed. Visual/sentence counts are checked before any synthesis."""
    import pickle
    from voice import split_sentences
    for ch in ep["chapters"]:
        for beat in ch["beats"]:
            n = len(beat.get("shows") or [1])
            assert n == 1 or n == len(split_sentences(beat["say"])), f"{n} visuals for {len(split_sentences(beat['say']))} sentences: {beat['say'][:50]}"
    cache = work / "synth.pkl" if work else None
    store = pickle.load(open(cache, "rb")) if cache and cache.exists() else {}
    if not isinstance(store, dict):
        store = {}
    v, hits = None, 0
    def say(text, speed):
        nonlocal v, hits
        k = (voice_name, round(speed, 4), text)
        if k in store:
            hits += 1
            return store[k]
        if v is None:
            v = make_voice(voice_name)
        store[k] = passage(v, text, speed)
        return store[k]
    from voice_clone import voices, key as vkey
    vd = voices().get(vkey(voice_name), {})
    scale = vd.get("speed", 1.0) if vd.get("engine") == "kokoro" else 1.0      # = make_voice(...).pace_scale
    out = []
    try:
        for c, ch in enumerate(ep["chapters"]):
            a, segs = say(ch["title"] + ".", scale * .98)
            out.append(("title", c, None, a, segs))
            for b, beat in enumerate(ch["beats"]):
                a, segs = say(beat["say"], scale * (1.0 if b % 2 else .98))
                out.append(("beat", c, b, a, segs))
    finally:                                    # 12 Nov: keep the lines already said even if one fails (a missing word)
        if cache:
            pickle.dump(store, open(cache, "wb"))
    if ep.get("hook_first") and len(out) > 1 and out[1][0] == "beat":
        # 19 Nov (Pietro, 18 Nov: "open on the hook"): the film starts on chapter 1's first beat, the filmed hook, with
        # its number on screen from the first frame; chapter 1's card follows it. YouTube's first chapter stays at 0:00.
        out[0], out[1] = out[1], out[0]
    print(f"  voice: {hits} of {len(out)} lines reused from synth.pkl", flush=True)
    return out


def takes(ep, items, voice_name, work):
    """12 Nov: the long video gets a takes.json like the Shorts. Every line (chapter titles and beats) is
    transcribed once on its own and checked word for word; the result is cached per voice and text in
    work/takes_cache.json, so a re-render only transcribes the lines that changed."""
    from voice_check import transcribe, wer
    cache_p = work / "takes_cache.json"
    cache = json.load(open(cache_p)) if cache_p.exists() else {}
    log, clip = [], work / "_line.wav"
    for kind, c, b, a, segs in items:
        text = ep["chapters"][c]["title"] + "." if kind == "title" else ep["chapters"][c]["beats"][b]["say"]
        k = f"{voice_name}|{text}"
        if k not in cache:
            write_wav(clip, a / max(np.abs(a).max(), 1e-6) * .7)
            heard = transcribe(clip)
            cache[k] = dict(heard=heard)
        heard = cache[k]["heard"]                                   # the score is recomputed, so a better word check applies
        log.append(dict(kind=kind, chapter=c, beat=b, text=text, heard=heard, wer=round(wer(text, heard), 3)))
    clip.unlink(missing_ok=True)
    json.dump(cache, open(cache_p, "w"), indent=0)
    json.dump(log, open(work / "takes.json", "w"), indent=1)
    exact = sum(1 for x in log if x["wer"] == 0)
    print(f"  takes: {exact} of {len(log)} lines heard word for word", flush=True)
    for x in log:
        if x["wer"] > 0:
            print(f"    miss ({x['wer']:.0%}): {x['text'][:70]}\n      heard: {x['heard'][:70]}", flush=True)
    return log


CINE, BEATS = [], []          # 13 Nov (cinematic upgrade): filmed beats to splice in; every beat's time
def title_size(title, size=140, column=940):
    """13 Nov (#7): a chapter title with one long word ("Knickerbocker") is wider than its column at 140 px and
    pushed the card's drawing off the frame. Shrink until the longest word fits (about 0.6 em a character)."""
    longest = max(len(w) for w in title.split())
    return min(size, int(column / (.6 * longest)))


def scenes(ep, items):
    sketch.HELD_LIFE = ep.get("held_life", True)          # 17 Nov: finished drawings boil and sway (sketch.held_life)
    global TEXT_LIFE
    TEXT_LIFE = ep.get("text_life", True)                 # 18 Nov: the HTML text visuals too (idle)
    IDLE_N[0] = 0
    REACTS.clear()
    STATEMENT_REACTS.clear()
    QUOTE_REACTS.clear()
    CARD_REACTS.clear()
    COMPARE_REACTS.clear()
    SKETCH_REACTS.clear()
    sc, t, chapters, sounds = [], 0.0, [], []
    n_ch = len(ep["chapters"])
    for kind, c, b, a, segs in items:
        dur = len(a) / SR
        ch = ep["chapters"][c]
        if kind == "title":
            chapters.append((0.0 if (c == 0 and ep.get("hook_first")) else t, ch["title"]))
            html = (f'<div class="lbl" style="margin-bottom:26px;color:#fff;opacity:.85">Part {c + 1} of {n_ch}</div>'
                    + words_kara(H.escape(ch["title"]), .25, dur, size=title_size(ch["title"]), hide=True, color="#fff"))
            mark = len(sketch.SOUND_LOG)
            _card_events = lambda: [e for d in sketch.SOUND_LOG[mark:] for e in d["events"]]
            if ch.get("art"):
                name, opts = ch["art"]
                card_art = sketch.scene(name, .3, max(dur, 1.4), **opts)
                if CARD_REACT and ch.get("react", True):
                    card_art = react_at(card_art, card_react_time(dur, max(dur + 1.1, ep.get("card_min", 2.8))))
                html = (f'<div style="display:flex;align-items:center;gap:40px"><div style="flex:1">{html}</div>'
                        f'<div style="flex:none;transform:scale(.82);background:#F7F5F2;border-radius:48px;padding:30px 20px;box-shadow:0 40px 90px rgba(0,0,0,.25)">'
                        f'{camera(card_art, "push", 0, dur + 1.1, full=False)}</div></div>')
            # 12 Nov: every chapter card holds at least 2.8 s (a short title like "Germany's bill" flashed by in 2 s on #4)
            sc.append(dict(dur=max(dur + 1.1, ep.get("card_min", 2.8)), push=.03, enter="", ghost=str(c + 1), html=html, voice=(a, .35),
                           ci=c, nc=n_ch, bg=RED))
            if ep.get("fx", "action") == "action":            # 16 Nov: the card's drawing sounds its own actions
                sounds.append(("hitlow", t + .3, .12))
                sounds += [(e[0], t + e[1], e[2], e[3]) for e in _card_events() if e[1] < max(dur + 1.1, ep.get("card_min", 2.8))]
            else:
                sounds.append(("ding", t + .3, .1))
        else:
            beat = ch["beats"][b]
            shows = beat.get("shows") or [beat.get("show", dict(kind="statement", text=beat["say"]))]
            BEATS.append(dict(t=t + .25, dur=dur, say=beat["say"], segs=[(x, t + .25 + s0, t + .25 + s1) for x, s0, s1 in segs], chapter=c, b=b,
                              kinds=[(sh.get("kind", "statement") + (f":{sh.get('art')}" if sh.get("kind") in ("sketch", "scene") else "")) for sh in shows]))
            if len(shows) == 1 and shows[0].get("kind") == "cine":
                # 13 Nov (cinematic upgrade, docs/production/animation-engine.md): a filmed shot from cine.py. The page
                # keeps a dark placeholder; the shot is rendered on its own after the main render and laid over this
                # beat's time (cine_splice), with its own captions, foley and ambience.
                CINE.append(dict(t=t, dur=dur + .75, show=shows[0], say=beat["say"], chapter=ch["title"],
                                 segs=[(x, s0 + .25, s1 + .25) for x, s0, s1 in segs]))
                sc.append(dict(dur=dur + .75, push=0, enter="", html="", chap=ch["title"], voice=(a, .25), ci=c, nc=n_ch, bg="#2A2018"))
                t += sc[-1]["dur"]
                continue
            def cam_for(shw):
                if "cam" in shw:
                    return shw["cam"]
                if ep.get("camera", "auto") != "auto":
                    return None
                k = shw.get("kind", "statement")
                if k in ("statement", "quote", "verdict", "number", "term"):
                    return "push"
                CAM_USE["_n"] += 1
                return CAM_CYCLE[CAM_USE["_n"] % len(CAM_CYCLE)]
            action = ep.get("fx", "action") == "action"
            mark = len(sketch.SOUND_LOG)
            if len(shows) == 1:
                vis = camera(visual(dict(shows[0], _say=beat["say"]), .25, dur), cam_for(shows[0]), 0, dur + .75)
                if action:
                    sounds += [(e[0], t + e[1], e[2], e[3]) for d in sketch.SOUND_LOG[mark:] for e in d["events"] if e[1] < dur + .75]
            else:                                   # one visual per sentence, each replacing the last
                assert len(shows) == len(segs), f"{len(shows)} visuals for {len(segs)} sentences: {beat['say'][:40]}"
                vis = ""
                for j, (shw, (_, s0, s1)) in enumerate(zip(shows, segs)):
                    a0 = (s0 + .25) if j else 0.0
                    end = (segs[j + 1][1] + .25) if j + 1 < len(segs) else dur + 2
                    m0 = len(sketch.SOUND_LOG)
                    inner = camera(visual(dict(shw, _say=segs[j][0]), .25 + s0 if j else .25, max(s1 - s0, .8)), cam_for(shw), round(a0, 3), round(end - a0, 3))
                    if action:                      # only what happens while this visual is on screen
                        sounds += [(e[0], t + e[1], e[2], e[3]) for d in sketch.SOUND_LOG[m0:] for e in d["events"]
                                   if a0 - .05 <= e[1] < min(end, dur + .75)]
                    vis += A(f'<div style="width:100%">{inner}</div>', "life", round(a0, 3),
                             round(end - a0, 3), fi=.3 if j else .01, fo=.3,
                             style="position:absolute;inset:0;display:flex;align-items:center")
                    if j and not action:
                        sounds.append(("pop", t + .25 + s0, .12))
            cap = (f'<div class="cap nochk">{words_kara(H.escape(beat["say"]), .25, dur, size=40, serif=False)}</div>'
                   if SUBTITLES and any(x.get("kind", "statement") not in ("statement", "quote", "verdict") for x in shows) else "")
            sc.append(dict(dur=dur + .75, push=.02, enter="", html=vis + cap,
                           chap=ch["title"], voice=(a, .25), ci=c, nc=n_ch))
            if not action:
                sounds.append(("pop", t + .3, .14))
        t += sc[-1]["dur"]
    return sc, chapters, sounds, t


FIT_JS = r"""
window.fitSvg = function (svg, zmax, zmin) {
  // Zoom the viewBox onto what was actually drawn, so a small drawing fills its box (10 Nov, after
  // "drawings that are small in their box look lost"). Keeps the 800 x 640 shape and the element size.
  if (svg.dataset.fit === 'no' || svg.dataset.fitted) return 0;
  let b; try { b = svg.getBBox(); } catch (e) { return 0; }
  if (!b.width || !b.height) return 0;
  const pad = 30, ar = 800 / 640;
  let x = b.x - pad, y = b.y - pad, w = b.width + 2 * pad, h = b.height + 2 * pad;
  if (w / h > ar) { const nh = w / ar; y -= (nh - h) / 2; h = nh; } else { const nw = h * ar; x -= (nw - w) / 2; w = nw; }
  const lim = (k) => { x -= (w * k - w) / 2; y -= (h * k - h) / 2; w *= k; h *= k; };
  if (w < 800 / zmax) lim(800 / zmax / w);
  if (w > 800 / zmin) lim(800 / zmin / w);
  svg.setAttribute('viewBox', `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`);
  svg.dataset.fitted = (800 / w).toFixed(2);
  return 1;
};
window.fitSketches = function (zmax = 1.5, zmin = .8) {
  // Each scene is measured at its end, when everything in it has been drawn.
  let n = 0;
  window.SCENES.forEach((s, i) => {
    seek(s.start + s.dur - .05);
    document.getElementById('s' + i).querySelectorAll('svg.sk').forEach(svg => { n += fitSvg(svg, zmax, zmin); });
  });
  seek(0);
  return n;
};
window.check16 = function (t) {
  // 16:9 layout check: no visible text or drawing off the frame or under the header, and the main
  // content clear of the caption line. 11 Nov: an element still inside its entry animation (a stamp
  // mid-slam, a slide on its way in) is skipped until data-at + data-d has passed, so a clean render reads 0.
  const bad = [];
  document.querySelectorAll('.scene').forEach((s, si) => {
    if (s.style.visibility !== 'visible') return;
    const local = (t === undefined) ? 1e9 : t - window.SCENES[si].start;
    const moving = n => { for (let q = n; q && q !== s; q = q.parentElement)
      if (q.classList && q.classList.contains('a') && !q.dataset.cam && local < +(q.dataset.at || 0) + +(q.dataset.d || .5) + .05) return true; return false; };
    const cap = s.querySelector('.cap');
    const capTop = cap ? cap.getBoundingClientRect().top : 2000;
    s.querySelectorAll('.safe *').forEach(n => {
      if (n.closest('.cap') || !n.childNodes.length || n.tagName === 'tspan') return;
      for (let q = n; q && q !== s; q = q.parentElement) if (getComputedStyle(q).opacity === '0') return;
      const r = n.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) return;
      if (moving(n)) return;
      const isText = n.tagName === 'text' || [...n.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
      if (!isText && n.tagName !== 'svg') return;
      if (r.left < 30 || r.right > 1890 || r.top < 105 || r.bottom > 1050 || (r.bottom > capTop - 6 && r.top < capTop))
        bad.push(`${s.id} <${n.tagName.toLowerCase()}> "${(n.textContent || '').trim().slice(0, 30)}" ${Math.round(r.left)},${Math.round(r.top)} to ${Math.round(r.right)},${Math.round(r.bottom)}`);
    });
  });
  return bad;
};
"""


def page(sc):
    starts, t = [], 0.0
    for s in sc:
        starts.append({"start": round(t, 3), "dur": s["dur"], "push": s.get("push", 0), "enter": s.get("enter", ""), "exit": s.get("exit", "")})
        t += s["dur"]
    def deco(i, s):
        """Moving background for every scene: a drifting dot grid and slow rings, so no frame is ever still."""
        r = 520 + 140 * (i % 3)
        x, y = [(1500, -180), (-260, 560), (1380, 640), (-200, -220)][i % 4]
        tw = min(90, 380 // max(s["nc"], 1))                      # 10 Nov: narrower tabs for 5+ chapters, clear of the chapter name
        tabs = "".join(f'<i class="{"on" if k == s["ci"] else "done" if k < s["ci"] else ""}" style="width:{tw}px"></i>' for k in range(s["nc"]))
        return (A("", "float", 0, 1, cls="dots", amp=14, w=.35, ph=i)
                + A("", "spin", 0, 1, cls="ring", deg=4 if i % 2 else -4, style=f"left:{x}px;top:{y}px;width:{r}px;height:{r}px")
                + A("", "spin", 0, 1, cls="ring2", deg=-7 if i % 2 else 7, style=f"left:{x + 90}px;top:{y + 90}px;width:{r - 180}px;height:{r - 180}px")
                + f'<div class="tabs">{tabs}</div>')

    body = "".join(f'<div class="scene" id="s{i}">'
                   + (f'<div style="position:absolute;inset:0;background:{s["bg"]}"></div>' if s.get("bg") else "") + deco(i, s) + (f'<div class="ghost">{s["ghost"]}</div>' if s.get("ghost") else "")
                   + (f'<div class="chap">{H.escape(s["chap"]).upper()}</div>' if s.get("chap") else "")
                   + f'<div class="safe">{s["html"]}</div></div>' for i, s in enumerate(sc))
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + CSS.replace("FONTS/", f"{FONTS.resolve()}/") + "</style></head><body>"
            + '<div class="f"><div class="glow"></div><div class="mark">IB<span style="color:#D93A12">.</span></div>'
            + body + '<div class="bar"><i></i></div></div>'
            + f"<script>window.SCENES={json.dumps(starts)};window.TOTAL={t};{JS}{FIT_JS}</script></body></html>"), t


def render(slug, html, total, work):
    src = work / "video.html"
    src.write_text(html)
    mp4 = work / f"{slug}-silent.mp4"
    n = int(round((total + .5) * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)],
                          stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": Hh})
        pg.goto(src.resolve().as_uri())
        pg.evaluate("Promise.all([400,500,600].map(w => document.fonts.load(w + ' 40px Sans')).concat([document.fonts.load(\"700 40px 'Serif'\"),"
                    " document.fonts.load(\"italic 600 40px 'Serif'\")]))")
        fitted = pg.evaluate("fitSketches()")
        zooms = pg.evaluate("[...document.querySelectorAll('svg.sk')].map(s => +(s.dataset.fitted || 1))")  or [1.0]
        print(f"  fitted {fitted} drawings to their boxes (zoom {min(zooms):.2f} to {max(zooms):.2f}, median {sorted(zooms)[len(zooms) // 2]:.2f})", flush=True)
        bad = {}
        for f in range(n):
            pg.evaluate(f"seek({f / FPS})")
            if f % 12 == 6:
                for x in pg.evaluate(f"check16({f / FPS})"):
                    bad.setdefault(x.split(" ")[0] + " " + x.split('"')[1], f"{f / FPS:.1f}s {x}")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        b.close()
    ff.stdin.close()
    ff.wait()
    json.dump(dict(layout_problems=list(bad.values()), drawings_fitted=fitted, zoom=[min(zooms), max(zooms)]), open(work / "layout.json", "w"), indent=1)
    print(f"  layout: {len(bad)} problems" + "".join(f"\n    {v}" for v in list(bad.values())[:20]), flush=True)
    return mp4


# 12 Nov (Pietro: "make sure to provide thumbnails of different colors and styles each day"). Seven looks,
# each a ground, a text colour, a highlight colour (replaces the inline span colours in big/big_a) and a layout.
# Brand red, ink, teal and paper, plus the drawings' mustard. Every day takes two looks: A = look 2d, B = look 2d+1
# (mod 7), d = days since 8 Nov 2026, so neither option repeats either of the day before.
THUMB_LOOKS = [
    dict(name="red-art-right", bg=RED, fg="#fff", hl=INK, layout="right", card=True, strap=(INK, "#fff")),
    dict(name="paper-bar", bg="#F7F5F2", fg=INK, hl=RED, layout="right", card=False, bar=RED, strap=(None, RED)),
    dict(name="ink-gold-left", bg=INK, fg="#fff", hl="#F2C35B", layout="left", card=True, strap=("#F2C35B", INK)),
    dict(name="teal-tilt", bg=TEAL, fg="#fff", hl="#F2C35B", layout="right", card=True, tilt=4, strap=("#fff", TEAL)),
    dict(name="mustard-left", bg="#F2C35B", fg=INK, hl=RED, layout="left", card=False, strap=(INK, "#F2C35B")),
    dict(name="split-red-paper", bg="#F7F5F2", fg="#fff", hl=INK, layout="split", card=False, strap=(INK, "#fff")),
    dict(name="paper-frame-ghost", bg="#F7F5F2", fg=INK, hl=TEAL, layout="frame", card=False, strap=(TEAL, "#fff")),
]


# 27 Nov (Pietro: "Thumbnail with yellow spark color"; asked which look: "Only yellow background"). From 27 Nov both
# options are on a bright spark-yellow ground with black type and a red highlight; A puts the art right, B left, so
# YouTube's Test & compare still has two different thumbnails.
SPARK = "#FFD400"
SPARK_LOOKS = [
    dict(name="spark-yellow", bg=SPARK, fg=INK, hl=RED, layout="right", card=False, bar=INK, strap=(INK, SPARK)),
    dict(name="spark-yellow-left", bg=SPARK, fg=INK, hl=RED, layout="left", card=False, strap=(INK, SPARK)),
]
THUMB_LOOKS += SPARK_LOOKS


def thumb_looks(date=None):
    import datetime
    if (date or datetime.date.today()) >= datetime.date(2026, 11, 27):
        return SPARK_LOOKS[0], SPARK_LOOKS[1]
    d = ((date or datetime.date.today()) - datetime.date(2026, 11, 8)).days
    return THUMB_LOOKS[(2 * d) % 7], THUMB_LOOKS[(2 * d + 1) % 7]     # the seven original looks only


def film_still(spec, work, name):
    """14 Nov: a frame of a filmed shot for a thumbnail, so the thumbnail shows the film rather than a drawing.
    spec = dict(shot=fn, dur=seconds, t=seconds, segs=[(text, start, end), ...] optional, pos="60% 40%" optional).
    The shot is built at 1920x1080 exactly as in the film, without its title and badge overlays or captions."""
    import cine
    dur = spec.get("dur", 8.0)
    segs = spec.get("segs") or [(spec.get("say", ""), .3, dur - .5)]
    built = spec["shot"](1920, 1080, dur, dict(say=spec.get("say", ""), segs=segs, chapter=0))
    shots = [dict(S, over=[]) for S in built["shots"]]
    html, total = cine.film_html(shots, 1920, 1080, mark=False)
    return cine.stills(html, [min(spec.get("t", total * .6), total - .05)], work, name)[0]


def film_panel(look, path, pos="50% 50%", label="Reconstruction"):
    """The filmed frame as a full-height panel on the art side of the layout, faded into the ground on its inner
    edge, with a small honesty label."""
    lay = look["layout"]
    uri = pathlib.Path(path).resolve().as_uri()
    if lay == "left":
        box, fade = "left:0;width:640px", f"linear-gradient(270deg,{look['bg']} 0%,rgba(0,0,0,0) 22%)"
    else:                                            # right, split (the red panel holds the type), frame
        box, fade = "right:0;width:660px", f"linear-gradient(90deg,{look['bg'] if lay != 'split' else RED} 0%,rgba(0,0,0,0) 22%)"
    tag = (f"<div style='position:absolute;bottom:22px;{'left:22px' if lay == 'left' else 'right:22px'};background:rgba(10,10,10,.72);color:#F7F5F2;"
           f"font:600 15px Sans;letter-spacing:.16em;text-transform:uppercase;padding:6px 10px'>{H.escape(label)}</div>")
    return (f"<div style='position:absolute;top:0;bottom:0;{box};background:url({uri}) {pos}/cover no-repeat'>"
            f"<div style='position:absolute;inset:0;background:{fade}'></div>{tag}</div>")


def thumb_html(look, text, size, small, art, ghost="", film=None):
    """One 1280x720 thumbnail in the given look: the big line, a strap, the drawing (or a filmed frame), the IB mark."""
    text = re.sub(r"color:\s*#(?:0A0A0A|D93A12|0F766E|fff|FFFFFF)", f"color:{look['hl']}", text)
    lay = look["layout"]
    art_html = ""
    if film:
        art_html = film_panel(look, *film)
        art = art or ("film", {})
    elif art:
        name, opts = art
        frame = (f"background:#F7F5F2;border-radius:44px;padding:24px 10px;box-shadow:0 30px 80px rgba(0,0,0,.3);" if look.get("card") else "")
        side = "left:30px;transform-origin:left center" if lay == "left" else "right:30px;transform-origin:right center"
        rot = f" rotate({look.get('tilt', 0)}deg)" if look.get("tilt") else ""
        sc = .62 if lay == "frame" else .68
        art_html = (f"<div style='position:absolute;{side};top:50%;transform:translateY(-50%) scale({sc}){rot};{frame}'>"
                    f"{sketch.scene(name, 0, 1, seed=3, **opts)}</div>")
    tx = "left:650px" if lay == "left" else "left:70px"
    width = 570 if (art and lay in ("right", "left", "split")) else (620 if art else 1120)
    ground = f"background:{look['bg']}"
    extra = ""
    if lay == "split":                       # red panel for the type, paper for the drawing
        extra = f"<div style='position:absolute;left:0;top:0;bottom:0;width:640px;background:{RED}'></div>"
    if lay == "frame":
        extra = (f"<div style='position:absolute;inset:26px;border:10px solid {INK};border-radius:8px'></div>"
                 f"<div style='position:absolute;right:-30px;bottom:-130px;font-family:\"Serif\";font-weight:700;font-size:500px;line-height:1;color:{INK};opacity:.06'>{H.escape(ghost)}</div>")
    if look.get("bar"):
        extra += f"<div style='position:absolute;left:0;top:0;bottom:0;width:26px;background:{look['bar']}'></div>"
    mark_bg, mark_fg = ("#fff", RED) if look["bg"] in (RED, TEAL, INK) or lay == "split" else (INK, "#fff")
    mark = (f"<div style='position:absolute;{tx};top:56px;width:60px;height:60px;background:{mark_bg};display:flex;align-items:center;justify-content:center;"
            f"font-family:\"Serif\";font-weight:700;font-size:32px;color:{mark_fg}'>IB<span style='color:{INK if mark_bg == '#fff' else RED}'>.</span></div>")
    big = (f"<div class='big' style='position:absolute;{tx};width:{width}px;top:150px;font-family:\"Serif\";font-weight:700;font-size:{size}px;"
           f"line-height:1.0;letter-spacing:-.02em;color:{look['fg']}'>{text}</div>")
    sb, sf = look["strap"]
    strap = (f"<div class='strap' style='position:absolute;{tx};bottom:60px;white-space:nowrap;{'background:' + sb + ';padding:12px 22px;' if sb else ''}color:{sf};font-size:{34 if lay == 'left' else 38}px;font-weight:600'>"
             f"{H.escape(small)}</div>") if small else ""
    return f"<div class='t' style='{ground}'>{extra}{art_html}{mark}{big}{strap}</div>"


def thumbnail(ep, work, date=None):
    """Two options for YouTube's Test & compare, in two of the seven looks, different every day (12 Nov).
    The look names are saved in metadata (thumb_looks.json) so a run can say which ones it used."""
    t = ep["thumb"]
    css = CSS.replace("FONTS/", f"{FONTS.resolve()}/") + "body{margin:0}.t{width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Sans'}"
    la, lb = (THUMB_LOOKS[[l["name"] for l in THUMB_LOOKS].index(n)] for n in t["looks"]) if t.get("looks") else thumb_looks(date)
    fa, fb = t.get("film_a", t.get("film")), t.get("film_b", t.get("film"))      # 14 Nov: filmed frames
    pa = (film_still(fa, work, "thumb-film-a"), fa.get("pos", "50% 50%"), fa.get("label", "Reconstruction")) if fa else None
    pb = (film_still(fb, work, "thumb-film-b"), fb.get("pos", "50% 50%"), fb.get("label", "Reconstruction")) if fb else None
    a = thumb_html(la, t.get("big_a", t["big"]), t.get("size_a", 100), t.get("small", ""), t.get("art"), t.get("ghost", ""), film=pa)
    b = thumb_html(lb, t["big"], t.get("size", 104), t.get("small", ""), t.get("art_b", t.get("art")), t.get("ghost", ""), film=pb)
    json.dump(dict(a=la["name"], b=lb["name"]), open(work / "thumb_looks.json", "w"))
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1280, "height": 720})
        for name, body in (("thumbnail_a.jpg", a), ("thumbnail_b.jpg", b)):
            (work / "thumb.html").write_text(f"<!doctype html><html><head><style>{css}</style></head><body>{body}</body></html>")
            pg.goto((work / "thumb.html").resolve().as_uri())
            pg.evaluate("Promise.all([document.fonts.load(\"700 40px 'Serif'\"), document.fonts.load('600 40px Sans')])")
            pg.add_script_tag(content=FIT_JS)
            pg.evaluate("document.querySelectorAll('svg.sk').forEach(s => fitSvg(s, 1.5, .8))")
            pg.wait_for_timeout(300)
            # shrink the big line until it clears the strap (or the frame), never below 56 px
            fit = pg.evaluate("(() => { const b = document.querySelector('.big'), s = document.querySelector('.strap');"
                              " const lim = s ? s.getBoundingClientRect().top - 26 : 680; let f = parseFloat(b.style.fontSize);"
                              " while (b.getBoundingClientRect().bottom > lim && f > 56) { f -= 4; b.style.fontSize = f + 'px'; }"
                              " return [f, b.getBoundingClientRect().bottom <= lim, s ? s.getBoundingClientRect().right <= 1260 : true]; })()")
            if not (fit[1] and fit[2]):
                print(f"  thumbnail {name}: text still too long ({fit}), shorten big/big_a or small", flush=True)
            pg.screenshot(path=str(work / name), type="jpeg", quality=92)
        br.close()
    (work / "thumbnail.jpg").write_bytes((work / "thumbnail_a.jpg").read_bytes())
    print(f"  thumbnails: A {la['name']}, B {lb['name']}", flush=True)


def srt(sc, items, path):
    """English captions, one per sentence, from the voice's own timings."""
    stamp = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    out, t, k = [], 0.0, 1
    for s, (_, _, _, a, segs) in zip(sc, items):
        off = t + s["voice"][1]
        for sent, x, y in segs:
            out.append(f"{k}\n{stamp(off + x)} --> {stamp(off + y)}\n{sent}\n")
            k += 1
        t += s["dur"]
    path.write_text("\n".join(out))


MUSIC_CREDIT = "Music: [song title] by [artist], from the YouTube Audio Library"
SCORE_CREDIT = "Music: original score made for this video."
# 13 Nov: YouTube Help (support.google.com/youtube/answer/14328491) asks for disclosure of realistic altered or
# synthetic content (a real person made to say or do something, real events or places altered, realistic scenes
# that did not happen, AI music as the main focus); fully animated and unrealistic content needs none, and
# disclosing "won't limit a video's audience or impact its eligibility to earn money". Our films are drawn
# animation with a synthetic narrator who imitates nobody. The page does not address a synthetic narrator, so
# the recommendation stays Yes on cost-benefit grounds (no downside, removes doubt), stated with its reason.
AI_DISCLOSURE = ("Recommended: Yes. Not clearly required (drawn animation, a synthetic narrator imitating nobody, no real "
                 "person shown saying anything), but YouTube's help page does not cover synthetic narration and says "
                 "disclosure does not limit reach or monetisation, so Yes removes the doubt at no cost.")


# 13 Nov (Pietro's long-form documentary standard, docs/production/audio-standard.md): every long video gets two
# mixes. CLEAN: voice and sound effects, no music. SCORED: the same plus an original instrumental score written
# by build/music.py for this video (synthesised from scratch, nothing sampled, no third-party melody), ducked
# under the voice. The score's character follows the film: ep["score"] is "reflective" (history), "suspense"
# (a crisis, kept controlled) or "light" (a technical explainer); "none" makes the clean mix only.
SCORES = {
    "reflective": dict(bpm=72, mode="minor", drums=False, bell=False, level=.11),
    "suspense": dict(bpm=84, mode="minor", drums=False, bell=True, level=.12),
    "light": dict(bpm=96, mode="major", drums=True, bell=True, level=.10),
}
# The scored mix is recommended only if it passes all three. DNSMOS OVRL/BAK cannot judge it: the model scores any
# music under a voice as background noise (13 Nov, #6 remixed: BAK 4.07 clean, 2.46 scored with the music 24.6 dB
# under the voice). So the gate uses SIG (the speech itself), the voice-over-music margin, and a word check of
# 20 s of the scored mix.
SCORE_GATE = dict(voice_over_music_db=18.0, sig_drop=.3, chunk_wer=.05)


def _mux(work, slug, out, music_wav=None, mv=.2):
    """One master from the stems: voice through the master chain, sound effects, and (optionally) the music
    ducked by the voice; -14 LUFS, then the second loudness stage."""
    ins = ["-i", str(work / f"{slug}-silent.mp4"), "-i", str(work / "voice.wav"), "-i", str(work / "sfx.wav")]
    if music_wav is None:
        graph = (f"[1:a]{MASTER},aresample=48000[v];[2:a]aresample=48000[fx];"
                 f"[v][fx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        ins += ["-i", str(music_wav)]
        graph = (f"[1:a]{MASTER},aresample=48000,asplit=2[v][key];[2:a]aresample=48000[fx];"
                 f"[3:a]volume={mv}[m];[m][key]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=350:makeup=1[md];"
                 f"[v][fx][md]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    trim_loudness(out)
    return out


def pick_music(ep, n_avoid=3):
    """17 Nov: this film's score style, key and tempo (score.pick: never a style or key of the last three scored
    videos; seeded on the slug; ep["score_style"], ["score_key"], ["score_bpm"] override)."""
    import score as SC
    base = SCORES.get(ep.get("score", "reflective"), dict(bpm=76)).get("bpm", 76)
    return SC.pick(ep["slug"], base, style=ep.get("score_style"), key=ep.get("score_key"), bpm=ep.get("score_bpm"), n_avoid=n_avoid)


def mix(ep, work):
    """Writes <slug>-clean.mp4 always and <slug>-scored.mp4 unless ep["score"] is "none"; <slug>.mp4 is the
    recommended one (scored, unless sound_report's gate sends it back to clean). Rerunnable on its own (remix):
    the silent video and the stems stay in out/<slug>/.

    History: 12 Nov (Pietro: "the music is terrible. From now on, I will add the music myself") long videos
    shipped clean only. 13 Nov (Pietro's long-form standard) brings back a scored version next to the clean one,
    restrained and fitted to the film, with the clean file kept for Pietro's own track. ep["music"]=True (old
    episodes) maps to the scored mix with the earlier warm bed."""
    import shutil
    import music
    slug = ep["slug"]
    clean = _mux(work, slug, work / f"{slug}-clean.mp4")
    final = work / f"{slug}.mp4"
    for f in ("music.wav", "music_ducked.wav", "music.json"):
        (work / f).unlink(missing_ok=True)
    mood = ep.get("score", "reflective" if not ep.get("music") else "warm")
    if mood == "none":
        shutil.copyfile(clean, final)
        (work / f"{slug}-scored.mp4").unlink(missing_ok=True)
        return final
    tm = json.load(open(work / "timing.json"))
    seed = ep.get("music_seed", sum(map(ord, slug)))
    cfg = dict(SCORES.get(mood, dict(level=.2)))
    mv = ep.get("music_level", cfg.pop("level", .2))
    engine = ep.get("score_engine", "score" if mood in SCORE_PLANS else "music")
    if engine == "score":
        # 13 Nov (cinematic upgrade): the orchestral engine, build/score.py. Notes are written per chapter in the
        # chapter's mood and played on sampled instruments (GeneralUser GS, free for commercial music), so the cue
        # changes when the film does instead of one loop for eight minutes. music.py stays the fallback.
        try:
            import score as SC
            import master as M
            secs = score_sections(mood, tm["chapters"], tm["total"])
            pick = ep.get("_pick") or pick_music(ep)                # 17 Nov: a different style, key and tempo each film
            stems, sco = SC.compose(secs, key=pick["key"], bpm=pick["bpm"], seed=seed, style=pick["style"])
            M.write_wav(work / "music.wav", SC.master_music(stems, wet=SC.STYLES[pick["style"]].get("wet", .22)))
            info = dict(engine="score.py + GeneralUser GS v2.0.3 (TinySoundFont)", sections=secs, notes=len(sco.events),
                        bpm=round(pick["bpm"] * SC.STYLES[pick["style"]].get("bpm", 1.0)), key=pick["key"], mode="per section",
                        style=pick["style"], style_label=pick["label"], avoided_styles=pick["avoided"])
            # 13 Nov, measured on build/youtube_cine_test.py: level .32 put the score 21 dB under the voice but cost
            # DNSMOS SIG 0.89 (gate fails); .22 sat 24.2 dB under with SIG within 0.03 of clean (passes); .16, 27 dB.
            # 19 Nov (#13): the level is now solved per film for VOM_TARGET dB of voice over the music (see vom_level).
            mv = ep.get("music_level") or vom_level(work, SC.level(pick["style"]), info)
        except Exception as e:                     # never lose a render over the score: fall back to music.py
            print(f"  score.py failed ({e}); falling back to music.py", flush=True)
            engine = "music"
    if engine != "score":
        bed, info = music.track(tm["total"], seed=seed, breaks=tm["chapters"][1:], **cfg)
        music.write(work / "music.wav", bed)
    info.update(score=mood, music_level=mv, engine=info.get("engine", "music.py"))
    if not slug.startswith("test-"):                     # provenance: every original cue is logged (music-library skill)
        try:
            import music_library
            music_library.register_original(f"score-{slug}", f"Original score for {slug}", slug, info["engine"], mood=mood,
                                            bpm=info.get("bpm"), key=info.get("key"), style=info.get("style", "orchestral"))
        except Exception as e:
            print(f"  music library log failed: {e}", flush=True)
    json.dump(info, open(work / "music.json", "w"))
    print(f"  score: original {mood} score ({info['engine']}), style {info.get('style', '-')}, {float(info['bpm']):.0f} BPM, {info['key']} {info['mode']}, level {mv}", flush=True)
    scored = _mux(work, slug, work / f"{slug}-scored.mp4", work / "music.wav", mv)
    # the ducked music on its own, to measure how far the voice sits above it
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(work / "voice.wav"), "-i", str(work / "music.wav"), "-filter_complex",
                    f"[0:a]{MASTER},aresample=48000[key];[1:a]aresample=48000,volume={mv}[m];"
                    f"[m][key]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=350:makeup=1[md]",
                    "-map", "[md]", "-ac", "1", str(work / "music_ducked.wav")], check=True)
    shutil.copyfile(scored, final)
    return final


VOM_TARGET = 24.0


def _vom(work, level):
    """Voice over the ducked music while speaking, in dB, at a music level (the sound_report measure: the same voice
    chain, the same sidechain ducking, the same speech mask). Writes music_ducked.wav."""
    import quality
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(work / "voice.wav"), "-i", str(work / "music.wav"), "-filter_complex",
                    f"[0:a]{MASTER},aresample=48000[key];[1:a]aresample=48000,volume={level}[m];"
                    f"[m][key]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=350:makeup=1[md]",
                    "-map", "[md]", "-ac", "1", str(work / "music_ducked.wav")], check=True)
    v, m = quality.load16(work / "voice.wav"), quality.load16(work / "music_ducked.wav")
    k = min(len(v), len(m))
    v, m = v[:k], m[:k]
    rv = np.sqrt(np.convolve(v ** 2, np.ones(1600) / 1600, "same"))
    on = rv > .25 * np.percentile(rv[rv > 1e-4], 90)
    return float(20 * np.log10(np.sqrt(np.mean(v[on] ** 2)) / max(np.sqrt(np.mean(m[on] ** 2)), 1e-9)))


def vom_level(work, probe=.22, info=None, target=None):
    """19 Nov (#13, the 18 Nov next improvement: "the voice has sat only 18.8 to 19.3 dB over the score"). The music
    level that puts the voice `target` dB over the ducked score, solved on this film's own voice.wav and music.wav.
    Why per film and not per style: build/score_levels.py measured all seven styles on one narration at .22 and found
    them within 0.6 dB of each other (23.4 to 24.4 dB), so the style was not the cause; the voice's own level is. Since
    16 Nov (#10) voice.wav is levelled to RMS .12 but capped at a .89 peak, so one loud sample lowers the whole voice:
    on #13's lines the cap costs 4.5 dB, and it moves from film to film with the loudest sample. The sidechain gain
    depends only on the voice, so the ducked music scales linearly with the level: one probe solves it."""
    target = VOM_TARGET if target is None else target
    d0 = _vom(work, probe)
    lvl = float(np.clip(probe * 10 ** ((d0 - target) / 20), .05, .45))
    if info is not None:
        info.update(vom_probe=dict(level=probe, voice_over_music_db=round(d0, 1)), vom_target_db=target, level_solved=round(lvl, 4))
    print(f"  score level: voice {d0:.1f} dB over the music at {probe}; level {lvl:.4f} for {target:.0f} dB", flush=True)
    return round(lvl, 4)


def lufs_of(path):
    lo = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    tail = lo[lo.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail).group(1))


def trim_loudness(final, target=-14.0, ceiling=-1.5):
    """12 Nov: one-pass loudnorm left #4 at -14.6 and #5 at -15.0 LUFS (the true-peak ceiling holds it back).
    Second stage: measure, apply the missing gain, catch the peaks with a look-ahead limiter, keep the video
    stream as it is, and keep the result only if it lands closer to the target without breaking the ceiling.
    15 Nov (#9): the limiter now runs at 4x the sample rate, so it sees the peaks between samples; at 48 kHz the clean
    mix came out at -0.6 dBTP after AAC and the stage was dropped, leaving the file at -15.1 LUFS."""
    i0, tp0 = lufs_of(final)
    if abs(i0 - target) < .4 and tp0 <= ceiling:            # 15 Nov: on target but over the -1.5 dBTP ceiling still runs
        return i0
    tmp = final.with_name(final.stem + "-trim.mp4")
    for margin in (.4, 1.0, 1.6):                       # 17 Nov: plucked styles (harp) overshoot after AAC; limit lower
        lim = 10 ** ((ceiling - margin) / 20)
        i1, tp1 = _trim_try(final, tmp, target, i0, lim)
        if tp1 <= -1.0:
            break
    if (abs(i1 - target) < abs(i0 - target) or (abs(i1 - target) < .4 and tp1 < tp0)) and tp1 <= -1.0:                  # -1 dBTP is the usual streaming ceiling
        tmp.replace(final)
        print(f"  loudness: {i0} -> {i1} LUFS, {tp0} -> {tp1} dBTP (second stage)", flush=True)
        return i1
    tmp.unlink(missing_ok=True)
    print(f"  loudness: second stage not kept ({i1} LUFS, {tp1} dBTP)", flush=True)
    return i0


def _trim_try(final, tmp, target, i0, lim):
    for extra in (0.0, .3, .6):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(final), "-af",
                        f"aresample=192000,volume={target - i0 + extra:.2f}dB,alimiter=limit={lim:.3f}:attack=2:release=60:level=false,aresample=48000",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(tmp)], check=True)
        i1, tp1 = lufs_of(tmp)
        if i1 >= target - .3 or extra == .6:
            break
    return i1, tp1


def sound_report(work, final):
    """Measured on every render: DNSMOS of the voice, of the clean mix and (when there is one) of the scored mix,
    voice over the ducked music while speaking, loudness and true peak of each. 13 Nov: the scored mix is the
    recommendation only if the voice sits SCORE_GATE dB over the music and its DNSMOS is within SCORE_GATE of the
    clean mix; otherwise <slug>.mp4 becomes the clean mix and the report says why."""
    import quality, shutil
    slug = final.stem
    clean, scored = work / f"{slug}-clean.mp4", work / f"{slug}-scored.mp4"
    rep = dict(dnsmos_voice=quality.score(work / "voice.wav"))
    if clean.exists():
        l, t = lufs_of(clean)
        rep["clean"] = dict(dnsmos=quality.score(clean), lufs=l, true_peak_dbtp=t)
    if scored.exists() and (work / "music_ducked.wav").exists():
        v, m = quality.load16(work / "voice.wav"), quality.load16(work / "music_ducked.wav")
        k = min(len(v), len(m))
        v, m = v[:k], m[:k]
        win = 1600
        rv = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, "same"))
        on = rv > .25 * np.percentile(rv[rv > 1e-4], 90)
        vom = 20 * np.log10(np.sqrt(np.mean(v[on] ** 2)) / max(np.sqrt(np.mean(m[on] ** 2)), 1e-9))
        l, t = lufs_of(scored)
        rep["scored"] = dict(dnsmos=quality.score(scored), lufs=l, true_peak_dbtp=t, voice_over_music_db=round(float(vom), 1))
        why = []
        if vom < SCORE_GATE["voice_over_music_db"]:
            why.append(f"voice only {vom:.1f} dB over the music")
        if "clean" in rep and rep["scored"]["dnsmos"]["sig"] < rep["clean"]["dnsmos"]["sig"] - SCORE_GATE["sig_drop"]:
            why.append("speech quality (DNSMOS SIG) more than %.1f under clean" % SCORE_GATE["sig_drop"])
        try:                                                    # 20 s of the scored mix, heard against the clean mix
            import voice_check as VC
            tot = float(json.load(open(work / "timing.json"))["total"])
            at = round(.4 * tot, 1)
            heard = {}
            for name, src in (("clean", clean), ("scored", scored)):
                wav = work / f"_chunk_{name}.wav"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(at), "-t", "20", "-i", str(src), "-ac", "1", "-ar", "16000",
                                str(wav)], check=True)
                heard[name] = VC.transcribe(str(wav))
                wav.unlink(missing_ok=True)
            w = VC.wer(heard["clean"], heard["scored"])
            rep["scored"]["chunk"] = dict(at_s=at, heard=heard["scored"], wer_vs_clean=round(w, 3))
            if w > SCORE_GATE["chunk_wer"]:
                why.append(f"20 s of the scored mix heard {w:.0%} differently from the clean mix")
        except Exception as e:
            rep["scored"]["chunk"] = f"word check failed: {e}"
        rep["recommended"] = "clean" if why else "scored"
        rep["gate"] = "; ".join(why) or "passed"
        if why:
            shutil.copyfile(clean, final)
    else:
        rep["recommended"] = "clean"
        rep["gate"] = "no score made"
    json.dump(rep, open(work / "sound.json", "w"), indent=1)
    c, sc = rep.get("clean", {}), rep.get("scored")
    print(f"  sound: DNSMOS voice {rep['dnsmos_voice']['ovrl']}; clean {c.get('dnsmos', {}).get('ovrl')} at {c.get('lufs')} LUFS, "
          f"{c.get('true_peak_dbtp')} dBTP" + (f"; scored {sc['dnsmos']['ovrl']} at {sc['lufs']} LUFS, {sc['true_peak_dbtp']} dBTP, "
          f"voice {sc['voice_over_music_db']} dB over the music" if sc else "") + f"; recommended {rep['recommended']} ({rep['gate']})", flush=True)
    return rep


# 13 Nov (cinematic upgrade): which score.py mood each chapter gets; the last chapter resolves.
SCORE_PLANS = {
    "reflective": ["mystery", "explain", "reflect", "explain", "reflect", "resolve"],
    "suspense":   ["mystery", "decide", "explain", "decide", "crash", "resolve"],
    "light":      ["explain", "discover", "explain", "bustle", "explain", "resolve"],
}


def score_sections(kind, chapter_starts, total):
    plan, secs = SCORE_PLANS[kind], []
    for i, a in enumerate(chapter_starts):
        b = chapter_starts[i + 1] if i + 1 < len(chapter_starts) else total
        last = i == len(chapter_starts) - 1
        secs.append((float(a), float(b), plan[-1] if last else plan[min(i, len(plan) - 2)]))
    return secs


def cine_splice(ep, work, silent, total):
    """Render each filmed beat with cine.py (same size and fps as the film, its own captions) and lay it over its
    beat's time. The beats' foley and ambience are added to sfx.wav, so both masters carry them."""
    import cine
    import master as M
    import sfx as FX
    cdir = work / "cine"
    cdir.mkdir(exist_ok=True)
    clips, foley = [], []
    amb = np.zeros((int((total + 2) * FX.FSR), 2), np.float32)
    for k, it in enumerate(CINE):
        built = it["show"]["shot"](W, Hh, it["dur"], dict(say=it["say"], segs=it["segs"], chapter=it["chapter"]))
        caps = cine.captions([(x, a, b + .15, None) for x, a, b in it["segs"]], W, Hh) if SUBTITLES else ""
        html, dur = cine.film_html(built["shots"], W, Hh, caps=caps)
        # 18 Nov (#12): a beat whose page is unchanged since the last render is reused (a foley or sound fix, or a
        # crash late in the splice, no longer re-renders every filmed beat: 9 beats were about 14 minutes)
        old, old_mp4 = cdir / f"beat{k}.html", cdir / f"beat{k}-silent.mp4"
        if old.exists() and old_mp4.exists() and old.read_text() == html:
            mp4, secs = old_mp4, 0.0
        else:
            mp4, secs = cine.render(html, dur, cdir, f"beat{k}", W, Hh, fps=FPS)
        clips.append((mp4, it["t"], it["t"] + dur))
        foley += [(e[0], e[1] + it["t"], *e[2:]) for e in built.get("foley", [])]
        if built.get("amb") is not None:
            i = int(it["t"] * FX.FSR)
            m = max(0, min(len(built["amb"]), len(amb) - i))
            amb[i:i + m] += built["amb"][:m]
        print(f"  cine beat {k}: {dur:.1f} s at {it['t']:.1f} s, rendered in {secs:.0f} s", flush=True)
    out = work / f"{ep['slug']}-silent-cine.mp4"
    args, graph, last = ["ffmpeg", "-y", "-v", "error", "-i", str(silent)], "", "0:v"
    for i, (mp4, a, b) in enumerate(clips):
        args += ["-itsoffset", f"{a:.3f}", "-i", str(mp4)]
        # 15 Nov (#9): a clip has round(dur * fps) frames, so its last frame can end up to one frame before its
        # placeholder does; with eof_action=pass that frame showed the dark placeholder (14 one-frame flashes in #9,
        # found by a brightness scan). The clip's last frame is now held to the end of its slot.
        graph += f"[{last}][{i + 1}:v]overlay=eof_action=repeat:enable='between(t,{a:.3f},{b - .001:.3f})'[v{i}];"
        last = f"v{i}"
    subprocess.run(args + ["-filter_complex", graph.rstrip(";"), "-map", f"[{last}]", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    out.replace(silent)                                         # mix() and remix() read <slug>-silent.mp4
    fol = FX.foley_track(foley, total + 1) if foley else np.zeros_like(amb)
    k = min(len(fol), len(amb))
    extra = (fol[:k] + amb[:k]).mean(1)
    # sfx.wav is at youtube.SR; the cine stems are at 48 kHz
    ratio = SR / FX.FSR
    extra = np.interp(np.arange(int(len(extra) * ratio)) / ratio, np.arange(len(extra)), extra).astype(np.float32)
    fx, _ = M.read_wav(work / "sfx.wav")
    fx = fx.mean(1) if fx.ndim > 1 else fx
    n = len(fx)
    fx[:min(n, len(extra))] += extra[:n] * .5
    write_wav(work / "sfx.wav", fx)
    return silent


def describe(ep, chapters, total, voice_name, work):
    """description.txt and metadata.json. 10 Nov (Pietro: "since my channel is verified, make sure to add
    links to the sources and references"): every source is listed with its link, from ep["sources"], a list
    of (label, url). Hashtags (ep["hashtags"], up to 3, our choice) go at the end of the description; the
    tags (ep["tags"]) are not hashtags: they go in Studio's Tags field (Details, Show more), max 500 characters."""
    stamp = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    chap_lines = "\n".join(f"{stamp(0 if i == 0 else c)} {title}" for i, (c, title) in enumerate(chapters))
    src = ""
    if ep.get("sources"):
        src = "\n\nSources and references\n" + "\n".join(f"- {label}: {url}" for label, url in ep["sources"])
    if ep.get("source_note"):
        src += "\n" + ep["source_note"]
    tags = ep.get("hashtags", [])
    snd = json.load(open(work / "sound.json")) if (work / "sound.json").exists() else {}
    rec = snd.get("recommended", "clean")
    credit = "\n\n" + (SCORE_CREDIT if rec == "scored" else MUSIC_CREDIT)   # 13 Nov: scored file credits our score
    desc = (ep["description"].strip() + src + "\n\nChapters\n" + chap_lines + credit
            + "\n\nNarration: AI-generated voice; script and analysis are our original work. "
              "Educational content, not financial advice. Not affiliated with any company mentioned."
            + ("\n\n" + " ".join("#" + h.lstrip("#") for h in tags) if tags else ""))
    tag_field = ", ".join(ep.get("tags", []))
    assert len(desc) <= 5000, f"description is {len(desc)} characters; YouTube allows 5,000"
    assert len(tag_field) <= 500, f"tags are {len(tag_field)} characters; Studio allows 500"
    meta = dict(title=ep["title"], description=desc, tags=ep.get("tags", []), tags_for_studio=tag_field, hashtags=tags,
                duration_s=round(total, 1), voice=voice_name,
                youtube_altered_or_synthetic=ep.get("ai_disclosure", AI_DISCLOSURE),
                made_for_kids=False,
                recommended_file=f"{ep['slug']}.mp4",            # 17 Nov: the one file delivered, with the score
                delivered="music only (Pietro, 17 Nov): <slug>.mp4 is the scored mix; the clean mix is not delivered",
                music=(f"original {ep.get('score', 'reflective')} score made for this video by "
                       + (("build/score.py (our notes, played on GeneralUser GS SoundFont instruments: free for commercial music; "
                           "class ORIGINAL_GENERATED)") if "score.py" in json.load(open(work / "music.json")).get("engine", "")
                          else "build/music.py (synthesised, nothing sampled, no licence needed)") if rec == "scored"
                       else "none in the file: Pietro adds a track at upload and fills in the credit line"),
                music_credit_line=SCORE_CREDIT if rec == "scored" else MUSIC_CREDIT,
                music_credit_if_clean_with_own_track=MUSIC_CREDIT)
    json.dump(meta, open(work / "metadata.json", "w"), indent=1)
    (work / "description.txt").write_text(desc)
    return meta


def transcript(ep, chapters, work):
    """13 Nov: transcript.txt, the narration as written, under each chapter's real start time."""
    stamp = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    out = [ep["title"], ""]
    for (t, title), ch in zip(chapters, ep["chapters"]):
        out += [f"[{stamp(t)}] {title}", ""] + [b["say"] for b in ch["beats"]] + [""]
    (work / "transcript.txt").write_text("\n".join(out))


def redescribe(ep):
    """Rewrite description.txt and metadata.json after a render, without rendering again."""
    work = OUT / ep["slug"]
    tm = json.load(open(work / "timing.json"))
    chapters = [(c, ch["title"]) for c, ch in zip(tm["chapters"], ep["chapters"])]
    old = json.load(open(work / "metadata.json"))
    return describe(ep, chapters, tm["total"], old.get("voice", YOUTUBE_VOICE), work)


def patch_span(ep, t0, t1, voice_name=YOUTUBE_VOICE):
    """14 Nov: fix a drawn stretch of a finished render without rendering the whole film again (a full render is
    about an hour with its filmed beats and score). Rebuilds the page from the episode as it is now, renders the
    frames from t0 to t1, lays them over <slug>-silent.mp4 (the picture with the filmed beats already spliced in),
    and muxes that picture with the untouched audio of <slug>-clean.mp4 and <slug>-scored.mp4. The span is trimmed
    so it never covers a filmed beat (the drawn page only has a placeholder there; the first use of this put two
    frames of placeholder at each end of a chapter card). Only for changes that keep every timing (a chapter card's
    drawing, a label, a colour): the narration must be unchanged, which the function checks against timing.json."""
    work = OUT / ep["slug"]
    items = synth(ep, voice_name, work)
    PACING.clear(); CINE.clear(); BEATS.clear(); CAM_USE.clear()
    sc, chapters, sounds, total = scenes(ep, items)
    tm = json.load(open(work / "timing.json"))
    assert abs(total - tm["total"]) < .01, f"timings changed ({total:.2f} s vs {tm['total']:.2f} s): render the film again"
    for it in CINE:                                   # keep clear of every filmed beat
        ca, cb = it["t"], it["t"] + it["dur"]
        if ca < t1 and cb > t0:
            if ca <= t0 + 1e-6:
                t0 = cb
            else:
                t1 = min(t1, ca)
    assert t1 - t0 > .2, "nothing left to patch outside the filmed beats"
    html, total = page(sc)
    src = work / "patch.html"
    src.write_text(html)
    f0, f1 = int(math.ceil(t0 * FPS - 1e-6)), int(math.ceil(t1 * FPS - 1e-6))      # every frame shown before t1
    clip = work / "patch.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(clip)], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": Hh})
        pg.goto(src.resolve().as_uri())
        pg.evaluate("Promise.all([400,500,600].map(w => document.fonts.load(w + ' 40px Sans')).concat([document.fonts.load(\"700 40px 'Serif'\"),"
                    " document.fonts.load(\"italic 600 40px 'Serif'\")]))")
        pg.evaluate("fitSketches()")
        for f in range(f0, f1):
            pg.evaluate(f"seek({f / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        b.close()
    ff.stdin.close()
    ff.wait()
    a, z = f0 / FPS, f1 / FPS
    silent, fixed = work / f"{ep['slug']}-silent.mp4", work / "patched-silent.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-itsoffset", f"{a:.4f}", "-i", str(clip), "-filter_complex",
                    f"[0:v][1:v]overlay=eof_action=pass:enable='between(t,{a - .001:.4f},{z - 1 / FPS + .001:.4f})'[v]", "-map", "[v]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(fixed)], check=True)
    for name in (f"{ep['slug']}-clean.mp4", f"{ep['slug']}-scored.mp4"):
        film, tmp = work / name, work / ("patched-" + name)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(fixed), "-i", str(film), "-map", "0:v", "-map", "1:a", "-c", "copy",
                        "-movflags", "+faststart", str(tmp)], check=True)
        tmp.replace(film)
    fixed.replace(silent)
    rec = json.load(open(work / "sound.json")).get("recommended", "clean")
    (work / f"{ep['slug']}.mp4").write_bytes((work / f"{ep['slug']}-{rec}.mp4").read_bytes())
    print(f"  patched {f1 - f0} frames ({a:.3f} to {z:.3f} s) into both masters; {ep['slug']}.mp4 is the {rec} one again", flush=True)


def make(ep, voice_name=YOUTUBE_VOICE):
    work = OUT / ep["slug"]
    work.mkdir(parents=True, exist_ok=True)
    items = synth(ep, voice_name, work)
    try:
        takes(ep, items, voice_name, work)
    except Exception as e:                                          # a word check must never cost the render
        print("  takes failed:", e)
    PACING.clear()
    CINE.clear()
    BEATS.clear()
    CAM_USE.clear()
    sc, chapters, sounds, total = scenes(ep, items)
    if total > MAX_SECONDS and not ep.get("short"):
        raise SystemExit(f"TOO LONG: {total / 60:.1f} min. Long videos are at most {MAX_SECONDS // 60} minutes (Pietro, 27 Nov): "
                         "cut the script, do not speed up the voice")
    moved = sum(v for k, v in CAM_USE.items() if k != "_n")
    print(f"  camera: {moved} visuals and cards on a move ({', '.join(f'{k} {v}' for k, v in CAM_USE.most_common() if k != '_n')})", flush=True)
    late = [p for p in PACING if p[2] > .65 * p[3]]
    json.dump(dict(steps=PACING, late=late), open(work / "pacing.json", "w"))
    print(f"  pacing: {len(PACING)} step visuals, last step at {max((p[2] / p[3] for p in PACING), default=0):.0%} of its sentence at worst, {len(late)} late"
          f" (old pacing: {max((p[4] / p[3] for p in PACING), default=0):.0%} at worst)", flush=True)
    html, total = page(sc)
    print(f"  timing: {total / 60:.2f} min, {len(sc)} scenes, {int((total + .5) * FPS)} frames to render", flush=True)
    n = int((total + 1) * SR)
    voice = np.zeros(n, np.float32)
    t = 0.0
    for s in sc:
        a, off = s["voice"]
        i = int((t + off) * SR)
        voice[i:i + len(a)] += a[: n - i]
        t += s["dur"]
    fx = S.track_fx(sounds, total)               # 16 Nov: per-event seeds and kwargs (track() is the 15 Nov call)
    g = .12 / max(np.sqrt(np.mean(voice[voice != 0] ** 2)), 1e-6)
    # 16 Nov (#10): the voice levelled to RMS .12 peaked over full scale and 61 samples clipped in voice.wav (the
    # audio-standard 1b gate is 0). The stems now keep a peak of .89 at most; the masters are normalised later anyway.
    g = min(g, .89 / max(np.abs(voice).max(), 1e-6))
    write_wav(work / "voice.wav", voice * g)
    write_wav(work / "sfx.wav", fx[:n] * g)
    # 17 Nov (#11): the drawn render is kept as <slug>-drawn.mp4 before the filmed beats go over it, so a crash after
    # it (a filmed document refused a highlight on #11, an hour into the run) costs only the steps after it:
    # ep["reuse_render"] = True (or python3 build/youtube_epNNN.py --reuse) skips the drawn render when that file exists.
    print(f"  re-acts: {len(REACTS)} ({len(STATEMENT_REACTS)} statements, {len(QUOTE_REACTS)} quotes, {len(CARD_REACTS)} cards, "
          f"{len(COMPARE_REACTS)} compares, {len(SKETCH_REACTS)} sketches)", flush=True)
    drawn = work / f"{ep['slug']}-drawn.mp4"
    argv = __import__("sys").argv
    if ep.get("opening_check", True) and "--skip-opening" not in argv and "--reuse" not in argv and not ep.get("reuse_render"):
        oc = opening_check(html, work, [(c["t"], c["t"] + c["dur"]) for c in CINE], cine_items=CINE)
        if oc["static_s"]:
            raise SystemExit(f"OPENING MINUTE: static seconds {oc['static_s']} on the page (opening_check.json). Fix the beats "
                             "there and run again (or --skip-opening)")
    if (ep.get("reuse_render") or "--reuse" in __import__("sys").argv) and drawn.exists():
        silent = work / f"{ep['slug']}-silent.mp4"
        silent.write_bytes(drawn.read_bytes())
        print(f"  reusing the drawn render {drawn.name}", flush=True)
    else:
        silent = render(ep["slug"], html, total, work)
        drawn.write_bytes(silent.read_bytes())
    if CINE:                                                        # 13 Nov: filmed beats over their placeholders
        cine_splice(ep, work, silent, total)
    json.dump(dict(total=total, chapters=[c for c, _ in chapters]), open(work / "timing.json", "w"))
    # 23 Nov (#16, the 22 Nov next improvement): every beat's time, chapter and visuals, so yt_preview --motion can say
    # which beat each of the quietest 6 s windows falls in (motion.json "quietest")
    json.dump([dict(t=round(x["t"], 2), end=round(x["t"] + x["dur"], 2), chapter=x["chapter"] + 1, beat=x.get("b", 0) + 1,
                    kinds=x.get("kinds", []), say=x["say"][:70]) for x in BEATS], open(work / "beats.json", "w"), indent=1)
    final = mix(ep, work)
    try:
        rep = sound_report(work, final)
        # 17 Nov (Pietro: "I just want you to output the one with the music"): one file is delivered, <slug>.mp4, and
        # it always has the score. If the gate fails, the music goes down 3 dB and is mixed again (up to 3 times)
        # instead of falling back to the clean mix; the clean mix stays in out/<slug>/ only as the gate's reference.
        lvl = ep.get("music_level") or json.load(open(work / "music.json")).get("music_level", .22)
        for _ in range(3):
            if rep.get("recommended") == "scored" or ep.get("score") == "none":
                break
            lvl = round(lvl * .708, 4)
            print(f"  score gate failed ({rep.get('gate')}); music down 3 dB to level {lvl} and mixed again", flush=True)
            ep = dict(ep, music_level=lvl, _pick=json.load(open(work / "music.json")))
            final = mix(ep, work)
            rep = sound_report(work, final)
        if ep.get("score") != "none":
            import shutil
            shutil.copyfile(work / f"{ep['slug']}-scored.mp4", final)
    except Exception as e:                                          # a report must never cost the render
        print("  sound report failed:", e)
    thumbnail(ep, work)
    srt(sc, items, work / f"{ep['slug']}.srt")
    meta = describe(ep, chapters, total, voice_name, work)
    transcript(ep, chapters, work)
    print(f"  -> {final.name}  {total / 60:.1f} min  voice {voice_name}")
    return final, meta
