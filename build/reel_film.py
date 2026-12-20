"""
Full-frame animated Reels (26 Nov 2026, Pietro).

Pietro, 26 Nov: Reels are underperforming; "we're going to try to animate the whole video a lot, so there will not
be an image in an image. It will just be the whole video completely animated"; "I also don't like the blurred
background"; "we need to have better storytelling"; the music comes from Instagram's trending library.

What this module changes against the 16 to 26 Nov Reels (build/story.py: a drawing on a paper card floating on a
dark, glowing ground, under a block of heading text):

  * The whole 1080 x 1920 frame is one filmed world (build/cine.py: depth layers, a moving camera, rigged people,
    props that act). No card, no panel, no frame inside the frame, no slide headings.
  * Nothing is blurred: depth of field is 0 on every shot and every layer is marked noblur (check_shots refuses a
    shot with dof). The vignette is light.
  * Numbers live in the world (a whiteboard written as the narrator says them, a sheet on the table, coins) or as
    one big kinetic number over the picture at the payoff, never on a card.
  * Story first: a person with something at stake (an interview, a deal, a bill), the wrong answer most people give,
    the turn, the payoff with one number, a loop or a question back to the viewer. The hook is SAID and SHOWN in the
    first two seconds (hook()).
  * No subtitles (Pietro, 27 Nov: "we don't need subtitles. We don't want subtitles in the videos."). captions()
    returns only the screen-text CSS unless SUBTITLES is set back to True.
  * Every Reel ends on the follow ask, SAID and SHOWN (Pietro, 27 Nov: "include an invitation to follow, and make sure
    that invitation is not just visual but also verbal"): narration() refuses a script whose last line does not ask
    for the follow, and film() refuses a last shot without follow_ask() (the handle and a + FOLLOW button that is
    tapped and turns to FOLLOWING, in the band the subtitles used to have).
  * The narrator is voice_clone.narrator(): EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro), else HEART.
  * Sound: voice and action-timed effects only. The music is a trending licensed track that Instagram attaches at
    posting (publish.py, Audio API), so the MP4 never carries music.

Shots are timed from the narration itself (beats()): one beat per narrated line, the shot running from the line's
start to the next line's start, so picture and voice cannot drift.

    from reel_film import *          (see build/reelf_depreciation.py, the first Reel made with it)
"""

import json
import pathlib
import subprocess
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C            # noqa: E402
import cine_lib as L        # noqa: E402

W, H = 1080, 1920
BIG, LX, LY = 10000, -3200, -1400
GAP = .22                     # seconds of air between narrated lines
LEAD = 0.0                    # 4 Dec: the hook is SAID from frame 0 (was .35 s; Kokoro starts sounding about 0.04 s into a line)
INK, RED, TEAL, PAPER, MUSTARD = C.INK, C.RED, C.TEAL, C.PAPER, C.MUSTARD
GREEN = "#2F8F4E"

# Instagram covers the bottom ~380 px (caption, audio line) and a ~140 px column on the right (buttons).
SAFE = dict(top=220, bottom=380, right=150, left=60)
ACTION_BOTTOM = 1390          # keep numbers and faces above this screen y: the caption band starts there
CAP_BOTTOM = 380              # the band just above the covered one (screen y about 1400 to 1540): the follow ask
SUBTITLES = False             # 27 Nov (Pietro): no subtitles in the videos
FOLLOW_TAIL = 1.7             # seconds the last shot runs after the last line ends (the tap and FOLLOWING read)
FOLLOW_LINE = "Follow for a new interview question every day."
HANDLE = "@investmentbankinginterviews"


def lay(z, inner):
    """A depth layer that is never blurred."""
    return C.layer(z, inner, x=LX, y=LY, w=BIG, h=4000, noblur=True)


def cam_x(x, z):
    """The camera x (depth-1 plane) that puts world x on layer z in the middle of the frame."""
    return 960 + (x - 960) / z


def cam_y(y, z):
    return 540 + (y - 540) / z


def shot(dur, layers, actors=(), cam=None, over=(), grade="none", tin=("cut", 0), shake=.25, vig=.35):
    return dict(dur=dur, layers=list(layers), actors=list(actors), cam=cam, over=list(over), dof=0, focus=None,
                grade=grade, tin=tin, shake=shake, vig=vig)


def check_shots(shots):
    """The 26 Nov rules, enforced: no depth of field, nothing marked for blur, no card or panel classes."""
    problems = []
    for i, s in enumerate(shots):
        if s.get("dof", 0):
            problems.append(f"shot {i}: dof {s['dof']} (no blur in Reels)")
        for layer in s["layers"]:
            if 'data-noblur="1"' not in layer:
                problems.append(f"shot {i}: a layer that can be blurred")
                break
        html = "".join(s["layers"]) + "".join(s.get("over", []))
        for bad in ("class=\"panel", "paper panel", "backdrop-filter", "filter:blur", "blur("):
            if bad in html:
                problems.append(f"shot {i}: {bad}")
    return problems


# ------------------------------------------------------------------------------------------------ screen text

CSS = """<style>
.cap span.line{background:none!important;font-family:'Sans',sans-serif;font-weight:600;color:#fff;
 -webkit-text-stroke:0;text-shadow:0 0 2px #000,0 0 6px rgba(0,0,0,.95),0 3px 14px rgba(0,0,0,.7);letter-spacing:.005em}
.cap .w{opacity:.55}
.hk{position:absolute;left:60px;right:150px;text-align:left;font-family:'Serif',serif;font-weight:700;color:#fff;
 line-height:1.02;letter-spacing:-.02em;text-shadow:0 0 3px #000,0 2px 10px rgba(0,0,0,.9),0 8px 30px rgba(0,0,0,.6);z-index:8}
.hk .y{color:#F2C35B}
.bn{position:absolute;left:0;right:0;text-align:center;font-family:'Serif',serif;font-weight:700;color:#fff;z-index:8;
 text-shadow:0 0 4px #000,0 4px 16px rgba(0,0,0,.9),0 10px 40px rgba(0,0,0,.6)}
</style>"""


def hook(lines, at=0.0, d=2.8, top=300, size=104, kicker=""):
    """The promise, on screen from frame 0: lines is a list of (text, yellow?) pieces per line, each line pops in
    on its own. It sits in the top band, clear of the captions and of the action.
    3 Dec (hook trials): build/recut_hook.py sets IB_HOOK_SCREEN (JSON, same shape) to test another hook.
    4 Dec (series, Pietro 3 Dec): kicker="#7" puts a small series tag ("SUPERDAY IN 40s  #7") just above the first
    line, on screen from frame 0 with the hook (a red tag, white type)."""
    from motion import A
    import os
    if os.environ.get("IB_HOOK_SCREEN"):
        lines = json.loads(os.environ["IB_HOOK_SCREEN"])
    out = ""
    for i, line in enumerate(lines):
        html = "".join(f'<span class="y">{t}</span>' if yel else t for t, yel in line)
        # 4 Dec: the first line has finished popping by frame 0 (the hook is readable in the first frame, never
        # faded in); the next lines follow .18 s apart
        out += A(A(html, "pop", round(at - .35 + i * .18, 3), .35), "life", round(at - .1, 3), d + .1, style=f"position:absolute;left:0;top:{i * size * 1.04:.0f}px",
                 fi=.01, fo=.3)
    if kicker:
        tag = (f'<span style="display:inline-block;background:{RED};color:#fff;font-family:\'Sans\',sans-serif;font-weight:800;'
               f'font-size:40px;letter-spacing:.08em;padding:6px 18px 4px;border-radius:10px;text-shadow:none">'
               f'SUPERDAY IN 40s&#160;&#160;{kicker}</span>')
        out += A(tag, "life", round(at - .1, 3), d + .1, style="position:absolute;left:0;top:-86px", fi=.01, fo=.3)
    return f'<div class="hk" style="top:{top}px;font-size:{size}px">{out}</div>'


def big_number(text, at, d, top=620, size=230, color="#fff", count=None):
    """One number over the picture at the payoff (no card). count=(from, to, decimals, prefix, suffix) counts up."""
    from motion import A
    if count:
        f0, f1, dec, pre, suf = count
        inner = (f'<span class="a" data-fx="count" data-at="{at:.3f}" data-d=".8" data-from="{f0}" data-to="{f1}" data-dec="{dec}" '
                 f'data-pre="{pre}" data-suf="{suf}">{pre}{f0}{suf}</span>')
    else:
        inner = text
    return A(A(inner, "pop", at, .4), "life", 0, at + d, cls="bn", style=f"top:{top}px;font-size:{size}px;color:{color}", fi=.01, fo=.3)


# ------------------------------------------------------------------------------------------------ the voice

def asks_follow(text):
    return "follow" in text.lower()


def narration(lines, work, voice_name=None):
    """Say each line once with the narrator of the day (cached per line and voice), then find its word times.
    The last line must ask for the follow (27 Nov)."""
    from voice import write_wav, SR
    from voice_clone import make_voice, narrator
    from voice_check import transcribe, wer
    import wave
    # 18 Dec (Pietro, studio standard v4 §17): the close is ONE ask, a share ask or a follow ask, not both
    import re
    import os
    no_ask = os.environ.get("REEL_NO_ASK") == "1"          # 20 Dec: Pietro's V2 brief asks for a controlled no-CTA variant
    if not no_ask and not (asks_follow(lines[-1]) or re.search(r"\b(send|share) this\b", lines[-1].lower())):
        raise SystemExit(f"REEL RULES: the last spoken line must end on one ask (share or follow); it is {lines[-1]!r}")
    import os
    if os.environ.get("IB_HOOK_LINE"):            # 3 Dec hook trials (build/recut_hook.py): the first line replaced
        lines = [os.environ["IB_HOOK_LINE"]] + list(lines[1:])
    name = os.environ.get("IB_VOICE") or voice_name or narrator()
    cache = pathlib.Path(work) / "lines"
    cache.mkdir(parents=True, exist_ok=True)
    v, out = None, []
    for i, text in enumerate(lines):
        key, wav = cache / f"{i:02d}.json", cache / f"{i:02d}.wav"
        meta = json.load(open(key)) if key.exists() else {}
        if meta.get("text") != text or meta.get("voice") != name or not wav.exists():
            v = v or make_voice(name)
            write_wav(wav, v.say(text))
            heard, words = transcribe(str(wav), with_words=True)
            meta = dict(text=text, voice=name, heard=heard, wer=float(wer(text, heard)), words=words)
            json.dump(meta, open(key, "w"), indent=1)
        with wave.open(str(wav)) as wf:
            meta["dur"] = wf.getnframes() / SR
        meta["wav"] = str(wav)
        out.append(meta)
    return out


def _script_words(text, heard_words, start, dur):
    ws = text.split()
    if heard_words and len(heard_words) == len(ws):
        return [(w, start + a, start + b) for w, (_, a, b) in zip(ws, heard_words)]
    a0, a1 = (heard_words[0][1], heard_words[-1][2]) if heard_words else (.05, dur - .05)
    lens = np.cumsum([0] + [len(w) + 1 for w in ws])
    return [(w, start + a0 + (a1 - a0) * lens[i] / lens[-1], start + a0 + (a1 - a0) * lens[i + 1] / lens[-1]) for i, w in enumerate(ws)]


def beats(voice, holds=None):
    """Line start times, shot lengths and per-line word times. holds: {line index: extra seconds after it}."""
    holds = holds or {}
    t, starts = LEAD, []
    for i, m in enumerate(voice):
        starts.append(round(t, 3))
        t += m["dur"] + GAP + holds.get(i, 0)
    ends = starts[1:] + [round(t - GAP + FOLLOW_TAIL, 3)]
    shot_starts = [0.0] + starts[1:]
    durs = [round(e - s, 3) for s, e in zip(shot_starts, ends)]
    words = [_script_words(m["text"], m["words"], s, m["dur"]) for m, s in zip(voice, starts)]
    return dict(starts=starts, shot_starts=shot_starts, durs=durs, words=words, total=round(sum(durs), 3))


def at_word(b, line, token, shot=None, end=False, nth=1):
    """When a word is said (its nth occurrence in the line): film seconds, or shot seconds if shot is given."""
    k = 0
    for w, a, z in b["words"][line]:
        if w.strip(".,?!:;").lower() == token.strip(".,?!:;").lower():
            k += 1
            if k < nth:
                continue
            t = z if end else a
            return round(t - (b["shot_starts"][shot] if shot is not None else 0), 3)
    import os
    if line == 0 and os.environ.get("IB_HOOK_LINE") and b["words"][0]:
        # 3 Dec hook trials: the original's anchor word may not be in the new first line; land the beat at the same
        # relative place in the new line (the original line's word order is not known here, so the middle)
        ws = b["words"][0]
        w, a, z = ws[len(ws) // 2]
        return round((z if end else a) - (b["shot_starts"][shot] if shot is not None else 0), 3)
    raise KeyError(f"{token!r} not in line {line}")


def captions(voice, b):
    """Sentence by sentence, word by word, big, outlined, no box. Off since 27 Nov (SUBTITLES): only the CSS."""
    if not SUBTITLES:
        return CSS
    out = []
    for m, wd in zip(voice, b["words"]):
        cur = []
        for x in wd:
            cur.append(x)
            if x[0].endswith((".", "?", "!", ":")) and len(cur) > 2:
                out.append((" ".join(y[0] for y in cur), cur[0][1], cur[-1][2] + .12, cur))
                cur = []
        if cur:
            if out and len(cur) <= 2 and out[-1][3][-1][1] >= wd[0][1]:
                prev = out.pop()
                cur = prev[3] + cur
            out.append((" ".join(y[0] for y in cur), cur[0][1], cur[-1][2] + .12, cur))
    for i in range(len(out) - 1):
        if out[i][2] > out[i + 1][1] - .08:
            out[i] = (out[i][0], out[i][1], out[i + 1][1] - .08, out[i][3])
    return CSS + C.captions(out, W, H, size=58, bottom=CAP_BOTTOM, maxw=840)


# ------------------------------------------------------------------------------------------------ the sets

def _r(x, y, w, h, fill, rx=0, sw=3.2, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def interview_room(seed=4):
    """A bank's interview room at dusk, laid out for a vertical frame: a wall with a tall window on an invented
    skyline (lights flicker on), a small table, two chairs facing each other 400 px apart so a two-shot fits 9:16.
    The episode adds its own whiteboard (layer z .55, above the heads). Returns (layers by name: (z, svg), anchors):
    candidate x 760 and interviewer x 1160 (actor layer z .8, ground 1060), table top y 925 (z .86)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="duskR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B3250"/>'
                       '<stop offset=".7" stop-color="#C9825A"/></linearGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="#CFC6B8"/>'
    wall += '<rect x="-2600" y="-1600" width="7200" height="300" fill="#BDB3A5"/>'
    wx, wy, ww, wh = -260, 120, 820, 860
    sky = f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#duskR)"/>'
    x = wx - 10
    while x < wx + ww:
        bw, bh = rng.uniform(70, 160), rng.uniform(260, 700)
        sky += f'<rect x="{x:.0f}" y="{wy + wh - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{rng.choice(["#283048", "#323A55", "#3B4360"])}"/>'
        for r in range(int(bh // 36)):
            for c in range(int(bw // 28)):
                if rng.random() < .3:
                    op = rng.uniform(.5, .95)
                    sky += (f'<rect x="{x + 8 + c * 28:.0f}" y="{wy + wh - bh + 14 + r * 36:.0f}" width="12" height="16" fill="{MUSTARD}" '
                            f'opacity="{op:.2f}" data-flick=\'[{op:.2f},0.06,{rng.randint(0, 9)}]\'/>')
        x += bw + rng.uniform(4, 16)
    wall += (sky + f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#3F444F" stroke-width="24"/>'
             + f'<path d="M{wx + ww / 2},{wy} L{wx + ww / 2},{wy + wh}" stroke="#3F444F" stroke-width="14"/>'
             + f'<path d="M{wx},{wy + wh * .45} L{wx + ww},{wy + wh * .45}" stroke="#3F444F" stroke-width="10"/>')
    # a framed print and a wall clock, right of the board
    wall += _r(1420, 330, 200, 260, "#E8E1D4", sw=4) + _r(1436, 346, 168, 228, TEAL, sw=2) + \
        f'<path d="M1446,540 L1500,460 L1540,500 L1596,400" fill="none" stroke="{MUSTARD}" stroke-width="10" stroke-linecap="round"/>'
    wall += f'<circle cx="1520" cy="200" r="54" fill="#F7F5F2" stroke="{INK}" stroke-width="5"/><path d="M1520,200 L1520,162 M1520,200 L1548,212" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    floor = ('<rect x="-2600" y="1060" width="7200" height="1600" fill="#7E766C"/>'
             + "".join(f'<path d="M{-2600 + k * 220},1060 L{-2600 + k * 220 - 300},2660" stroke="#6E675E" stroke-width="3"/>' for k in range(34)))
    # 26 Nov, measured on a still: a seated figure (scale 1, ground 1060) has its head at y 760 to 790 and its hips
    # at about 990, so seats are at 985 and the table top at 925 (below the chest)
    chairs = (_r(640, 985, 170, 22, "#2B2F3A", rx=8) + _r(626, 790, 30, 215, "#2B2F3A", rx=12)
              + _r(1110, 985, 170, 22, "#2B2F3A", rx=8) + _r(1264, 790, 30, 215, "#2B2F3A", rx=12)
              + _r(717, 1007, 16, 50, "#5A5F6A", sw=2.4) + _r(1187, 1007, 16, 50, "#5A5F6A", sw=2.4)
              + f'<path d="M660,1058 L790,1058 M1130,1058 L1260,1058" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    table = (_r(845, 925, 230, 24, "#E8E1D4", rx=6, sw=4) + _r(868, 949, 20, 112, "#5A5F6A", sw=3) + _r(1032, 949, 20, 112, "#5A5F6A", sw=3)
             + f'<g transform="translate(1035,925) scale(.8)">{L.cup()}</g>')
    near = ""
    layers = dict(wall=(.35, wall), floor=(.6, floor), chairs=(.72, chairs), table=(.86, table))
    return layers, dict(cand_x=760, int_x=1160, ground=1060, table_y=925, near=near)


TICKERS = ["ALDR +1.2%", "BKRN -0.8%", "CVLT +0.4%", "DMSN -2.1%", "ERGO +3.0%", "FNWK -0.5%", "GLTR +0.9%",
           "HSPN -1.4%", "IVRY +0.2%", "JNTO -0.3%"]      # invented tickers for set dressing, no real company


def trading_floor(seed=7, hero_x=800, t_scroll=40.0, board=None):
    """A bank's trading floor at night (28 Nov), laid out for a vertical frame like interview_room. Back wall (z .3):
    a dark wall with a long LED ticker band (invented tickers scrolling left) and three wall screens with drifting
    lines. Middle (z .5): a row of trading desks with banks of glowing monitors that flicker. Floor (z .6). Hero desk
    (z .86): a desk in front of the trader with one big monitor whose screen the episode draws on (anchors["screen"]:
    x, y, w, h on the z .86 layer). The trader sits at hero_x on the actor layer (z .8, ground 1060), facing right
    (dir=1) toward the monitor; a chair is drawn for her (z .72). Returns (layers by name: (z, svg), anchors)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="tfWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26304A"/>'
                       '<stop offset="1" stop-color="#3C4862"/></linearGradient>'
                       '<radialGradient id="tfGlow"><stop offset="0" stop-color="#7FD6C2" stop-opacity=".55"/>'
                       '<stop offset="1" stop-color="#7FD6C2" stop-opacity="0"/></radialGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#tfWall)"/>'
    # the LED ticker band: two copies of the tape so the scroll never shows a gap
    tape = "".join(f'<tspan fill="{"#7BE08F" if "+" in t else "#FF7A6B"}">{t}</tspan><tspan fill="#5A6478">  ●  </tspan>'
                   for t in TICKERS * 3)
    band_y = 130
    wall += f'<rect x="-2600" y="{band_y - 60}" width="7200" height="96" fill="#0E1118" stroke="#3A4256" stroke-width="4"/>'
    wall += (f'<g {C.kv(translate=[[0, 0, 0], [t_scroll, -2400, 0, "lin"]])}>'
             + "".join(f'<text x="{x0}" y="{band_y + 6}" font-family="\'Sans\',sans-serif" font-weight="700" font-size="46" letter-spacing="2">{tape}</text>'
                       for x0 in (-2600,)) + '</g>')
    # three wall screens with lines that drift
    for k, sx in enumerate((-300, 560, 1420)):
        sw_, sh_ = 700, 380
        wall += _r(sx, 250, sw_, sh_, "#121722", rx=10, sw=5)
        pts, v = [], rng.uniform(.4, .6)
        for i in range(15):
            v = min(.9, max(.1, v + rng.uniform(-.12, .12)))
            pts.append(f"{sx + 30 + i * (sw_ - 60) / 14:.0f},{250 + 40 + (1 - v) * (sh_ - 80):.0f}")
        col = ["#7BE08F", "#F2C35B", "#7FB8E8"][k]
        wall += (f'<g {C.kv(translate=[[0, 0, 0], [t_scroll, 0, rng.choice([-30, 30]), "lin"]])}>'
                 f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" opacity=".85"/></g>')
        for r in range(1, 4):
            wall += f'<path d="M{sx + 20},{250 + r * sh_ / 4:.0f} L{sx + sw_ - 20},{250 + r * sh_ / 4:.0f}" stroke="#2A3244" stroke-width="2"/>'
    # pillars between the screens
    for px in (-420, 440, 1300, 2160):
        wall += f'<rect x="{px}" y="220" width="60" height="900" fill="#252D3D"/>'
    # the row of desks behind her, each with a bank of monitors (z .5)
    row = ""
    for dx in range(-1400, 3400, 330):
        row += _r(dx, 820, 300, 26, "#3A4152", rx=4, sw=3)
        for m in range(3):
            mx = dx + 14 + m * 94
            op = rng.uniform(.55, .9)
            row += (_r(mx, 700, 86, 64, "#10141C", rx=5, sw=2.4)
                    + f'<rect x="{mx + 6}" y="706" width="74" height="52" rx="3" fill="{rng.choice(["#1F4D47", "#24395A", "#3A2F4F"])}" opacity="{op:.2f}" '
                      f'data-flick=\'[{op:.2f},0.08,{rng.randint(0, 9)}]\'/>'
                    + f'<path d="M{mx + 10},{740 - rng.randint(0, 18)} L{mx + 30},{730 - rng.randint(0, 18)} L{mx + 52},{738 - rng.randint(0, 18)} L{mx + 76},{724 - rng.randint(0, 18)}" '
                      f'fill="none" stroke="{rng.choice(["#7BE08F", "#F2C35B", "#FF7A6B"])}" stroke-width="3"/>'
                    + _r(mx + 38, 764, 10, 56, "#2A2F3A", sw=1.6))
        row += f'<rect x="{dx}" y="846" width="300" height="200" fill="#2A303D" stroke="{INK}" stroke-width="3"/>'
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#4A5062"/>'
             + "".join(f'<path d="M{-2600 + k * 240},1040 L{-2600 + k * 240 - 340},2660" stroke="#343947" stroke-width="3"/>' for k in range(32)))
    chair, desk, anc = hero_desk(hero_x)
    layers = dict(wall=(.3, wall), row=(.5, row), floor=(.6, floor), chair=(.72, chair), desk=(.86, desk))
    if board:
        # 9 Dec (daily visual improvement; quality log 7 and 8 Dec open item: the trading floor had no presenter framing).
        # board=(x, y, w, h): a big market wall screen hung over the desk row on the z .5 layer, in a dark bezel with a
        # live price strip along its top edge, two hanging rods and a cool glow on the floor under it, so an episode
        # can use presenter() and board_presenter_cam() here as on deal_room, vault and factory (anchors["screen"]
        # becomes the board; anchors["desk_screen"] keeps the hero desk's monitor).
        sx, sy, sw_, sh_ = board
        bsvg = (f'<path d="M{sx + 120},-400 L{sx + 120},{sy - 26} M{sx + sw_ - 120},-400 L{sx + sw_ - 120},{sy - 26}" stroke="#141822" stroke-width="10"/>'
                + _r(sx - 26, sy - 70, sw_ + 52, sh_ + 96, "#0C0F16", rx=14, sw=4)
                + ticker_strip(sx - 10, sy - 62, sw_ + 20, seed=seed + 1, h=36, speed=-60)
                + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>'
                + f'<circle cx="{sx + sw_ - 22}" cy="{sy + sh_ + 12}" r="6" fill="{GREEN}" data-flick=\'[0.9,0.5,4]\'/>')
        glow = (f'<ellipse cx="{sx + sw_ / 2}" cy="{sy + sh_ / 2}" rx="{sw_ * .75:.0f}" ry="{sh_ * .8:.0f}" fill="url(#tfGlow)" opacity=".45"/>')
        layers["row"] = (.5, row)
        layers["board"] = (.5, glow + bsvg)
        anc = dict(anc, desk_screen=anc["screen"], screen=board)
    return layers, anc


def hero_desk(hx, top="#4A5163", leg="#2A2F3A", chair_col="#1E222B", glow="tfGlow", prop=None):
    """28 Nov: the seat and desk both desk sets share. A chair for a seated figure at hx (actor layer z .8, ground
    1060, facing right), a desk top at y 925 and one big monitor whose screen (380 x 340, anchors["screen"]) the
    episode draws on, on the z .86 layer. Returns (chair svg for z .72, desk svg for z .86, anchors)."""
    chair = (_r(hx - 120, 985, 170, 22, chair_col, rx=8) + _r(hx - 134, 790, 30, 215, chair_col, rx=12)
             + _r(hx - 43, 1007, 16, 50, "#5A5F6A", sw=2.4)
             + f'<path d="M{hx - 100},1058 L{hx + 30},1058" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    sx, sy, sw_, sh_ = hx + 100, 540, 380, 340
    desk = (f'<ellipse cx="{sx + sw_ / 2}" cy="{sy + sh_ / 2}" rx="{sw_ * .9:.0f}" ry="{sh_ * .9:.0f}" fill="url(#{glow})" opacity=".5"/>'
            + _r(hx + 70, 925, 560, 26, top, rx=6, sw=4) + _r(hx + 100, 951, 22, 110, leg, sw=3)
            + _r(hx + 580, 951, 22, 110, leg, sw=3)
            + _r(sx + sw_ / 2 - 16, sy + sh_, 32, 925 - sy - sh_, leg, sw=2.6) + _r(sx + sw_ / 2 - 80, 912, 160, 14, leg, rx=5, sw=2.6)
            + _r(sx - 16, sy - 16, sw_ + 32, sh_ + 32, "#10141C", rx=14, sw=4)
            + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>'
            + _r(hx + 110, 905, 200, 18, leg, rx=5, sw=2.4)          # keyboard
            + (prop if prop is not None else f'<g transform="translate({hx + 590},925) scale(.8)">{L.cup()}</g>'))
    return chair, desk, dict(hero_x=hx, ground=1060, screen=(sx, sy, sw_, sh_), desk_y=925)


def home_desk(seed=11, hero_x=800):
    """A home desk at night (28 Nov), the same seat, desk and monitor as trading_floor (hero_desk) in a flat: a warm
    wall, a tall window on a night street of invented buildings whose windows flicker on and a moon, a bookshelf,
    a framed print, a floor lamp with a warm pool of light, a plant that sways, a rug. Returns (layers, anchors)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="hdSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B33"/>'
                       '<stop offset="1" stop-color="#3A3F66"/></linearGradient>'
                       '<radialGradient id="hdGlow"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".6"/>'
                       '<stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="#B9876A"/>'
    wall += "".join(f'<rect x="{-2600 + k * 120}" y="-1600" width="60" height="4200" fill="#B07E62" opacity=".6"/>' for k in range(60))
    wx, wy, ww, wh = 300, 120, 520, 640
    sky = f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#hdSky)"/>'
    sky += f'<circle cx="{wx + 400}" cy="{wy + 110}" r="46" fill="#F4EBD0" opacity=".95"/>'
    x = wx - 10
    while x < wx + ww:
        bw, bh = rng.uniform(70, 140), rng.uniform(180, 420)
        sky += f'<rect x="{x:.0f}" y="{wy + wh - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{rng.choice(["#1E2340", "#262B4A", "#2D3354"])}"/>'
        for r in range(int(bh // 34)):
            for c in range(int(bw // 26)):
                if rng.random() < .28:
                    op = rng.uniform(.5, .95)
                    sky += (f'<rect x="{x + 8 + c * 26:.0f}" y="{wy + wh - bh + 12 + r * 34:.0f}" width="11" height="15" fill="{MUSTARD}" '
                            f'opacity="{op:.2f}" data-flick=\'[{op:.2f},0.06,{rng.randint(0, 9)}]\'/>')
        x += bw + rng.uniform(4, 16)
    wall += (sky + f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#F1E6CF" stroke-width="22"/>'
             + f'<path d="M{wx + ww / 2},{wy} L{wx + ww / 2},{wy + wh}" stroke="#F1E6CF" stroke-width="12"/>'
             + f'<rect x="{wx - 30}" y="{wy + wh}" width="{ww + 60}" height="24" fill="#E8DCC6" stroke="{INK}" stroke-width="3"/>')
    # a bookshelf, right
    sh = _r(1260, 200, 440, 760, "#6B4A32", rx=4, sw=3.2)
    for row in range(4):
        y = 220 + row * 185
        sh += _r(1276, y + 160, 408, 14, "#553A27", sw=2.4)
        bx = 1290
        while bx < 1660:
            bw_ = rng.uniform(22, 44)
            hgt = rng.uniform(110, 150)
            sh += f'<rect x="{bx:.0f}" y="{y + 160 - hgt:.0f}" width="{bw_:.0f}" height="{hgt:.0f}" rx="3" fill="{rng.choice([TEAL, RED, MUSTARD, "#2E4A5A", "#E8E1D4", "#3B3B3B"])}" stroke="{INK}" stroke-width="2"/>'
            bx += bw_ + rng.uniform(2, 5)
    wall += sh
    # a framed print, left of the window
    wall += _r(-60, 300, 220, 280, "#E8E1D4", sw=4) + _r(-44, 316, 188, 248, "#2E4A5A", sw=2) + \
        f'<circle cx="50" cy="420" r="50" fill="{MUSTARD}"/><path d="M-30,540 L40,470 L90,510 L140,450" fill="none" stroke="#F7F5F2" stroke-width="8"/>'
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#7A5236"/>'
             + "".join(f'<path d="M-2600,{1040 + k * 46} L4600,{1040 + k * 46}" stroke="#5E3D27" stroke-width="3"/>' for k in range(30))
             + f'<ellipse cx="{hero_x + 200}" cy="1110" rx="620" ry="70" fill="{RED}" opacity=".55"/>')
    # a floor lamp and a plant behind the chair (z .62)
    lamp = (f'<ellipse cx="{hero_x - 260}" cy="520" rx="320" ry="300" fill="url(#hdGlow)"/>'
            + f'<path d="M{hero_x - 260},1040 L{hero_x - 260},470" stroke="{INK}" stroke-width="10"/>'
            + f'<path d="M{hero_x - 330},480 L{hero_x - 190},480 L{hero_x - 220},400 L{hero_x - 300},400 Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="3.2"/>'
            + _r(hero_x - 300, 1030, 80, 14, INK, rx=6, sw=0)
            + f'<g transform="translate({hero_x + 700},1040)">' + _r(-56, -120, 112, 120, "#C4704A", rx=10)
            + "".join(f'<g data-swing=\'[{1.4 + k * .3:.1f},{2.0 + k * .2:.1f},{k},0,-110]\'><path d="M0,-110 C{-80 + k * 40},{-220 - k * 20} {-40 + k * 30},{-300} {-10 + k * 25},{-330 + k * 10} '
                      f'C{20 + k * 10},{-260} {10},{-180} 0,-110 Z" fill="{TEAL if k % 2 else "#3F7A5A"}" stroke="{INK}" stroke-width="3"/></g>' for k in range(4))
            + "</g>")
    chair, desk, anc = hero_desk(hero_x, top="#C9A27E", leg="#6B4A32", chair_col="#2B2F3A", glow="hdGlow")
    layers = dict(wall=(.3, wall), row=(.5, lamp), floor=(.6, floor), chair=(.72, chair), desk=(.86, desk))
    return layers, anc


def cafe(seed=13, hero_x=960, menu=(600, 170, 720, 440)):
    """A coffee shop by day (29 Nov), laid out for a vertical frame like the other sets. Wall (z .3): warm tiles, a
    tall window on an invented street with people passing, a shelf of mugs. Board (z .5): a chalkboard menu in a wood
    frame (anchors["menu"]: x, y, w, h on the z .5 layer) the episode writes on in chalk, and two pendant lamps that
    swing. Back counter (z .55): an espresso machine that steams, a grinder, bags of beans. Floor (z .6). The owner
    stands behind the front counter at hero_x (actor layer z .8, ground 1060; the counter top at y 905 hides her legs).
    Front counter (z .86): wood panels, a till with a small screen (anchors["till"]: x, y, w, h), a pastry dome, a
    stack of cups. Returns (layers by name: (z, svg), anchors)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="cfSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC9E0"/>'
                       '<stop offset="1" stop-color="#DCEBF0"/></linearGradient>'
                       '<radialGradient id="cfGlow"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".7"/>'
                       '<stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="#E9DCC4"/>'
    tiles = ""
    for r in range(-4, 24):
        for c in range(-10, 30):
            x = c * 96 + (48 if r % 2 else 0)
            tiles += f'<rect x="{x}" y="{r * 48}" width="92" height="44" rx="6" fill="#F2E8D6" stroke="#D8C8AC" stroke-width="2"/>'
    wall += f'<g opacity=".9">{tiles}</g>'
    # the window, left: a street of invented shopfronts, people passing (z .3 drift)
    wx, wy, ww, wh = -420, 160, 720, 760
    street = f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#cfSky)"/>'
    x = wx - 20
    while x < wx + ww:
        bw = rng.uniform(140, 220)
        bh = rng.uniform(380, 620)
        col = rng.choice(["#C9825A", "#8FA9A0", "#D9B36A", "#B56B5A"])
        street += f'<rect x="{x:.0f}" y="{wy + wh - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
        for r_ in range(int((bh - 140) // 90)):
            for c_ in range(int(bw // 70)):
                street += f'<rect x="{x + 18 + c_ * 70:.0f}" y="{wy + wh - bh + 24 + r_ * 90:.0f}" width="40" height="56" fill="#F4EFE6" stroke="{INK}" stroke-width="1.6" opacity=".85"/>'
        x += bw + rng.uniform(6, 14)
    street += f'<rect x="{wx}" y="{wy + wh - 70}" width="{ww}" height="70" fill="#9A958C"/>'
    walkers = ""
    for k in range(3):
        col = [TEAL, RED, "#2E4A5A"][k]
        walkers += (f'<g data-drift=\'[{[60, -45, 75][k]},0,{ww + 200}]\'><g transform="translate({wx + ww / 2 + [-200, 50, 240][k]},{wy + wh - 70})">'
                    f'<rect x="-14" y="-110" width="28" height="70" rx="10" fill="{col}" stroke="{INK}" stroke-width="2.4"/>'
                    f'<circle cx="0" cy="-126" r="15" fill="#E5B391" stroke="{INK}" stroke-width="2.4"/>'
                    f'<path d="M-6,-40 L-8,0 M6,-40 L8,0" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></g></g>')
    street += f'<g clip-path="url(#cfClip)">{walkers}</g>'
    wall += (f'<defs><clipPath id="cfClip"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath></defs>' + street
             + f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#2E4A3E" stroke-width="22"/>'
             + f'<path d="M{wx + ww / 2},{wy} L{wx + ww / 2},{wy + wh}" stroke="#2E4A3E" stroke-width="12"/>'
             + f'<text x="{wx + ww / 2}" y="{wy + 120}" font-family="\'Serif\',serif" font-weight="700" font-size="64" text-anchor="middle" fill="#F7F5F2" opacity=".55">CORNER CUP</text>')
    # a shelf of mugs, right of the board
    shelf = _r(1400, 560, 420, 18, "#8A6446", sw=3)
    for k in range(6):
        mx = 1430 + k * 64
        shelf += (_r(mx, 506, 44, 54, rng.choice([TEAL, RED, MUSTARD, "#F7F5F2"]), rx=8, sw=2.6)
                  + f'<path d="M{mx + 44},{518} C{mx + 60},{518} {mx + 60},{546} {mx + 44},{546}" fill="none" stroke="{INK}" stroke-width="3"/>')
    wall += shelf
    # the chalkboard menu and the pendant lamps (z .5)
    mx, my, mw, mh = menu
    board = (_r(mx - 22, my - 22, mw + 44, mh + 44, "#7A5236", rx=10, sw=4)
             + f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="#243A31"/>'
             + "".join(f'<path d="M{mx + rng.uniform(20, mw - 120):.0f},{my + rng.uniform(20, mh - 20):.0f} l{rng.uniform(40, 110):.0f},{rng.uniform(-8, 8):.0f}" '
                       f'stroke="#F7F5F2" stroke-width="3" opacity=".06"/>' for _ in range(26)))
    lamps = ""
    for k, lx in enumerate((mx - 260, mx + mw + 250)):
        lamps += (f'<g data-swing=\'[{1.8 + k * .5:.1f},{1.1 + k * .3:.1f},{k * 1.7:.1f},{lx},-200]\'>'
                  f'<path d="M{lx},-200 L{lx},{90}" stroke="{INK}" stroke-width="5"/>'
                  f'<ellipse cx="{lx}" cy="{175}" rx="180" ry="120" fill="url(#cfGlow)"/>'
                  f'<path d="M{lx - 70},{150} L{lx + 70},{150} L{lx + 34},{90} L{lx - 34},{90} Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="3.2"/>'
                  f'<ellipse cx="{lx}" cy="{152}" rx="26" ry="9" fill="#FFF4D0"/></g>')
    # the back counter: espresso machine with steam, grinder, bean bags (z .55)
    back = (_r(-600, 760, 3000, 30, "#6B4A32", sw=3) + _r(-600, 790, 3000, 300, "#5A3E2A", sw=3)
            + _r(1340, 600, 300, 160, "#B9BEC6", rx=16, sw=4) + _r(1360, 620, 260, 40, "#8E949E", rx=8, sw=2.6)
            + _r(1400, 700, 30, 40, INK, rx=4, sw=0) + _r(1550, 700, 30, 40, INK, rx=4, sw=0)
            + f'<g transform="translate(1490,600)" data-steam="1">'
            + "".join(f'<path d="M{-30 + 20 * i},0 C{-40 + 20 * i},-30 {-10 + 20 * i},-50 {-24 + 20 * i},-80" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>' for i in range(4))
            + '</g>'
            + _r(1680, 640, 70, 120, INK, rx=10, sw=3) + f'<path d="M1690,640 L1715,580 L1740,640 Z" fill="#8A6446" stroke="{INK}" stroke-width="3"/>'
            + "".join(_r(260 + k * 90, 680, 74, 80, rng.choice(["#C9A27E", "#B88A5E"]), rx=6, sw=2.6)
                      + f'<text x="{297 + k * 90}" y="728" font-family="\'Sans\',sans-serif" font-weight="700" font-size="18" text-anchor="middle" fill="{INK}">BEANS</text>' for k in range(3)))
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#B88A5E"/>'
             + "".join(f'<rect x="{-1400 + (k % 40) * 120 + (60 if (k // 40) % 2 else 0)}" y="{1040 + (k // 40) * 60}" width="120" height="60" '
                       f'fill="{"#C99A6A" if (k + k // 40) % 2 else "#A87B50"}"/>' for k in range(40 * 14)))
    # the front counter (z .86)
    hx = hero_x
    tx, ty, tw, th = hx + 210, 760, 240, 120
    front = (_r(hx - 700, 905, 1600, 30, "#E8E1D4", rx=6, sw=4)
             + _r(hx - 690, 935, 1580, 400, "#8A6446", sw=4)
             + "".join(f'<path d="M{hx - 690 + k * 79},{935} L{hx - 690 + k * 79},{1335}" stroke="#6B4A32" stroke-width="5"/>' for k in range(1, 20))
             # the till: body, screen the episode writes on, cash drawer
             + _r(tx - 20, ty + th, tw + 40, 905 - ty - th, "#3A4152", rx=10, sw=4)
             + _r(tx - 16, ty - 16, tw + 32, th + 32, "#1E222B", rx=12, sw=4)
             + f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="6" fill="#16302A"/>'
             # a pastry dome and a stack of cups, left of her
             + f'<g transform="translate({hx - 420},905)"><ellipse cx="0" cy="0" rx="120" ry="16" fill="#E8E1D4" stroke="{INK}" stroke-width="3"/>'
             + "".join(f'<ellipse cx="{-60 + k * 40}" cy="-22" rx="24" ry="16" fill="{MUSTARD if k % 2 else "#C9825A"}" stroke="{INK}" stroke-width="2.4"/>' for k in range(4))
             + f'<path d="M-110,-4 C-110,-150 110,-150 110,-4" fill="#FFFFFF" fill-opacity=".25" stroke="{INK}" stroke-width="3"/></g>'
             + "".join(f'<g transform="translate({hx - 210},{905 - k * 26})">{L.cup()}</g>' for k in range(1)))
    layers = dict(wall=(.3, wall), board=(.5, board + lamps), back=(.55, back), floor=(.6, floor), counter=(.86, front))
    return layers, dict(hero_x=hx, ground=1060, menu=menu, till=(tx, ty, tw, th), counter_y=905)


def ticker_strip(x, y, w, seed=0, h=44, speed=-70):
    """6 Dec: a dark strip with invented market tickers scrolling left forever (data-drift, seamless), clipped to the
    strip; for the deal room screen and any wall."""
    import random
    rng = random.Random(seed)
    items = TICKERS[:]
    rng.shuffle(items)
    row, cx = "", 0
    for it in items * 2:
        col = GREEN if "+" in it else RED
        row += (f'<text x="{cx}" y="{h * .7:.0f}" font-family="\'Sans\',sans-serif" font-weight="700" font-size="{h * .55:.0f}" '
                f'fill="{"#8FE3A4" if col == GREEN else "#FF9A8A"}">{it}</text>')
        cx += len(it) * h * .36 + 50
    span = cx / 2
    cid = f"tk{seed}{int(x)}{int(y)}"
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0C0F16" stroke="{INK}" stroke-width="3"/>'
            f'<g clip-path="url(#{cid})"><g transform="translate({x},{y})"><g data-drift="[{speed}, 0, {span:.0f}]">'
            f'<g transform="translate({-span / 2:.0f},0)">{row}</g></g></g></g>')


def deal_room(seed=17, hero_x=1000, screen=(560, 170, 800, 470)):
    """A bank's deal room at night (30 Nov), laid out for a vertical frame like the other sets. Back wall (z .3): floor
    to ceiling glass on an invented skyline whose windows flicker, a crane light blinking, mullions. Wall screen (z .5):
    a big presentation screen in a dark bezel (anchors["screen"]: x, y, w, h on the z .5 layer) the episode draws on,
    a warm glow over the table. Chairs (z .62): the backs of three empty chairs along the far side.
    Floor (z .6). The banker stands behind the table at hero_x (actor layer z .8, ground 1060; the table top at y 905
    hides the legs). Table (z .86): a long dark table with laptops, a stack of bound books ("pitch books", no names),
    water glasses, a phone that lights up. Returns (layers by name: (z, svg), anchors)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="drSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F1530"/>'
                       '<stop offset="1" stop-color="#34345A"/></linearGradient>'
                       '<radialGradient id="drGlow"><stop offset="0" stop-color="#FFE9B8" stop-opacity=".55"/>'
                       '<stop offset="1" stop-color="#FFE9B8" stop-opacity="0"/></radialGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#drSky)"/>'
    x = -2600
    while x < 4600:
        bw, bh = rng.uniform(110, 260), rng.uniform(380, 1000)
        top = 1040 - bh
        wall += f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{rng.choice(["#1B2140", "#232A4C", "#2A3156"])}"/>'
        for r in range(int(bh // 40)):
            for c in range(int(bw // 30)):
                if rng.random() < .22:
                    op = rng.uniform(.45, .9)
                    wall += (f'<rect x="{x + 10 + c * 30:.0f}" y="{top + 16 + r * 40:.0f}" width="12" height="18" fill="{MUSTARD}" '
                             f'opacity="{op:.2f}" data-flick=\'[{op:.2f},0.06,{rng.randint(0, 9)}]\'/>')
        x += bw + rng.uniform(10, 40)
    # a crane on the skyline with a blinking light
    wall += (f'<path d="M-160,240 L-160,700 M-160,260 L260,260 M-160,300 L-60,260" stroke="#D9B36A" stroke-width="8" fill="none"/>'
             f'<circle cx="260" cy="256" r="12" fill="{RED}" data-flick=\'[0.9,0.5,3]\'/>')
    # the glass: mullions and a faint reflection band
    wall += "".join(f'<rect x="{-2600 + k * 380}" y="-1600" width="22" height="4200" fill="#141826"/>' for k in range(20))
    wall += '<rect x="-2600" y="-1600" width="7200" height="40" fill="#141826" transform="translate(0,1660)"/>'
    wall += '<path d="M-2600,980 L4600,420" stroke="#FFFFFF" stroke-width="120" opacity=".035"/>'
    sx, sy, sw_, sh_ = screen
    board = (_r(sx - 26, sy - 26, sw_ + 52, sh_ + 52, "#0C0F16", rx=14, sw=4)
             + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>'
             + _r(sx + sw_ / 2 - 14, sy + sh_ + 26, 28, 120, "#2A2F3A", sw=2.4))
    light = f'<ellipse cx="{hero_x}" cy="860" rx="760" ry="160" fill="url(#drGlow)"/>'
    # 6 Dec (daily visual improvement, quality log 5 Dec item 4: the deal room hook shots read static): ambient motion
    # that never stops. A market ticker scrolling under the wall screen, a plane's lights crossing the night sky, dust
    # drifting in the warm light over the table.
    board += ticker_strip(sx - 26, sy + sh_ + 30, sw_ + 52, seed=seed)
    wall += (f'<g data-drift="[55, -4, 3600]"><g transform="translate(0,150)"><path d="M-30,0 L30,0 M-6,-10 L6,10" stroke="#C9CED6" '
             f'stroke-width="4"/><circle cx="30" cy="0" r="6" fill="{RED}" data-flick=\'[0.5,0.5,2]\'/>'
             f'<circle cx="-30" cy="0" r="5" fill="#FFFFFF" data-flick=\'[0.6,0.4,5]\'/></g></g>')
    light += C.motes(hero_x - 700, 620, 1400, 300, n=36, op=.55, spd=9, seed=seed)
    chairs = "".join(_r(hero_x - 700 + k * 520, 760, 150, 180, "#1E222B", rx=26, sw=3) for k in range(4) if abs(hero_x - 700 + k * 520 + 75 - hero_x) > 200)
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#3B3F4C"/>'
             + "".join(f'<path d="M{-2600 + k * 260},1040 L{-2600 + k * 260 - 360},2660" stroke="#2E323D" stroke-width="3"/>' for k in range(30)))
    hx = hero_x
    table = (_r(hx - 900, 905, 1900, 34, "#3A2A22", rx=8, sw=4) + _r(hx - 880, 939, 1860, 420, "#2C201A", sw=4)
             # a laptop facing her, left; a stack of bound books and two glasses, right; a phone that lights up
             + f'<path d="M{hx - 520},905 L{hx - 500},820 L{hx - 330},820 L{hx - 350},905 Z" fill="#9AA1AD" stroke="{INK}" stroke-width="3"/>'
             + _r(hx - 560, 898, 260, 10, "#B9BEC6", rx=4, sw=2.4)
             + "".join(_r(hx + 260 + k * 6, 905 - 24 * (k + 1), 190, 22, [TEAL, "#E8E1D4", RED][k], rx=3, sw=2.4) for k in range(3))
             + "".join(f'<path d="M{hx + 520 + k * 70},905 L{hx + 514 + k * 70},845 L{hx + 556 + k * 70},845 L{hx + 550 + k * 70},905 Z" '
                       f'fill="#DDEFF2" fill-opacity=".7" stroke="{INK}" stroke-width="2.4"/>' for k in range(2))
             + _r(hx - 230, 893, 90, 12, INK, rx=4, sw=0)
             + f'<rect x="{hx - 226}" y="895" width="82" height="8" rx="3" fill="#7FD6C2" data-flick=\'[0.9,0.4,6]\'/>')
    layers = dict(wall=(.3, wall), board=(.5, board + light), chairs=(.62, chairs), floor=(.6, floor), table=(.86, table))
    return layers, dict(hero_x=hx, ground=1060, screen=screen, table_y=905)


def vault(seed=19, hero_x=1000, screen=(560, 170, 800, 470)):
    """A bank vault (1 Dec), laid out for a vertical frame like deal_room (same anchors, so an episode can swap sets).
    Back wall (z .3): brushed steel lined with rows of safe deposit boxes (brass keyholes, a few glinting), and the huge
    round vault door standing open on the left (bolts, a spoked wheel, the lit inside behind it). Ledger board (z .5):
    a cream board in a brass frame on the wall (anchors["screen"]: x, y, w, h on the z .5 layer) the episode writes on,
    two brass lamps glowing over it. Floor (z .6): polished stone tiles. The person stands behind the counting table
    at hero_x - 330 (actor layer z .8, ground 1060; the table top at y 905 hides the legs). Table (z .86): a steel
    counting table with a note counter whose display flickers, a stack of bound cash and a brass desk lamp; the episode
    adds its own money on the table top (anchors["table_y"]). Returns (layers by name: (z, svg), anchors)."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="vtWall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5D6673"/>'
                       '<stop offset=".5" stop-color="#77808C"/><stop offset="1" stop-color="#535B67"/></linearGradient>'
                       '<radialGradient id="vtGlow"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".6"/>'
                       '<stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>'
                       '<radialGradient id="vtIn"><stop offset="0" stop-color="#FFE9B8"/><stop offset="1" stop-color="#B98A3E"/></radialGradient></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#vtWall)"/>'
    # safe deposit boxes: a grid over the whole wall, a few glinting
    for r in range(-2, 9):
        for c in range(-14, 26):
            x, y = c * 150, r * 110
            wall += f'<rect x="{x + 4}" y="{y + 4}" width="142" height="102" rx="4" fill="#6B7480" stroke="#3E454F" stroke-width="3"/>'
            wall += f'<circle cx="{x + 120}" cy="{y + 55}" r="7" fill="#C9A24E" stroke="#3E454F" stroke-width="2"/>'
            if rng.random() < .05:
                wall += (f'<rect x="{x + 14}" y="{y + 12}" width="40" height="8" rx="4" fill="#FFFFFF" opacity=".5" '
                         f'data-flick=\'[0.5,0.35,{rng.randint(0, 9)}]\'/>')
    # the round vault door, open on the left: the lit inside, the thick door edge, bolts and a wheel
    dx, dy, R = -40, 560, 420
    wall += f'<circle cx="{dx + 60}" cy="{dy}" r="{R - 30}" fill="url(#vtIn)" stroke="{INK}" stroke-width="6"/>'
    wall += "".join(f'<rect x="{dx + 60 - 200 + k * 90}" y="{dy - 220 + j * 120}" width="70" height="90" rx="4" fill="#B6914A" stroke="#6A5122" stroke-width="3"/>'
                    for k in range(5) for j in range(4))
    wall += (f'<ellipse cx="{dx - 300}" cy="{dy}" rx="150" ry="{R}" fill="#8E97A3" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="{dx - 290}" cy="{dy}" rx="110" ry="{R - 60}" fill="#A9B1BC" stroke="#4A515C" stroke-width="4"/>')
    wall += "".join(f'<rect x="{dx - 190}" y="{dy - 330 + k * 66}" width="90" height="26" rx="12" fill="#C9CED6" stroke="{INK}" stroke-width="3"/>' for k in range(11))
    wall += (f'<g><circle cx="{dx - 300}" cy="{dy}" r="70" fill="none" stroke="#C9A24E" stroke-width="12"/>'
             + "".join(f'<path d="M{dx - 300},{dy} L{dx - 300 + 70 * np.cos(a):.0f},{dy + 70 * np.sin(a):.0f}" stroke="#C9A24E" stroke-width="10"/>'
                       for a in np.linspace(0, 2 * np.pi, 6, endpoint=False)) + '</g>')
    sx, sy, sw_, sh_ = screen
    board = (_r(sx - 30, sy - 30, sw_ + 60, sh_ + 60, "#B8923E", rx=10, sw=5)
             + _r(sx - 14, sy - 14, sw_ + 28, sh_ + 28, "#8A6A2A", rx=6, sw=3)
             + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>')
    for lx in (sx + 120, sx + sw_ - 120):
        board += (f'<ellipse cx="{lx}" cy="{sy + 60}" rx="220" ry="140" fill="url(#vtGlow)" data-flick=\'[0.9,0.06,{rng.randint(0, 9)}]\'/>'
                  f'<path d="M{lx},{sy - 30} L{lx},{sy - 70} M{lx - 50},{sy - 70} L{lx + 50},{sy - 70}" stroke="#8A6A2A" stroke-width="10" stroke-linecap="round"/>'
                  f'<path d="M{lx - 46},{sy - 70} L{lx - 30},{sy - 40} L{lx + 30},{sy - 40} L{lx + 46},{sy - 70} Z" fill="#C9A24E" stroke="{INK}" stroke-width="3"/>')
    # 6 Dec (daily visual improvement, quality log 5 Dec item 4: the vault hook read static): dust turning in the two
    # lamps' light, and a security camera high on the wall that pans slowly, its red light blinking
    board += C.motes(sx - 40, sy - 120, sw_ + 80, 420, n=40, op=.6, spd=8, color="#FFF1C8", seed=seed)
    cxm, cym = sx + sw_ + 150, sy - 40
    wall += (f'<path d="M{cxm},{cym - 60} L{cxm},{cym}" stroke="#3E454F" stroke-width="10"/>'
             f'<g data-swing="[18, 0.45, 0.6, {cxm}, {cym}]"><rect x="{cxm - 95}" y="{cym - 4}" width="110" height="46" rx="8" fill="#D6DAE0" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{cxm - 115}" y="{cym + 6}" width="24" height="26" rx="4" fill="#2F343C"/>'
             f'<circle cx="{cxm - 20}" cy="{cym + 19}" r="6" fill="{RED}" data-flick=\'[0.5,0.5,8]\'/></g>')
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#8B8478"/>'
             + "".join(f'<path d="M{-2600 + k * 240},1040 L{-2600 + k * 240 - 340},2660" stroke="#6F695F" stroke-width="3"/>' for k in range(32))
             + "".join(f'<path d="M-2600,{1040 + k * 90 + k * k * 6} L4600,{1040 + k * 90 + k * k * 6}" stroke="#6F695F" stroke-width="3"/>' for k in range(10))
             + '<path d="M-2600,1150 L4600,1060" stroke="#FFFFFF" stroke-width="60" opacity=".05"/>')
    hx = hero_x
    table = (_r(hx - 900, 905, 1900, 30, "#9AA3AE", rx=6, sw=4) + _r(hx - 880, 935, 1860, 420, "#6E7782", sw=4)
             + "".join(f'<path d="M{hx - 880 + k * 310},935 L{hx - 880 + k * 310},1355" stroke="#5A626C" stroke-width="3"/>' for k in range(7))
             # a note counter with a flickering display, right
             + _r(hx + 300, 800, 220, 105, "#2F343C", rx=12, sw=3) + _r(hx + 330, 770, 160, 40, "#454B55", rx=8, sw=3)
             + _r(hx + 320, 818, 110, 40, "#10141C", rx=4, sw=2)
             + f'<text x="{hx + 375}" y="848" font-family="\'Sans\',sans-serif" font-weight="700" font-size="28" text-anchor="middle" fill="#7BE08F" '
               f'data-flick=\'[0.95,0.15,4]\'>0100</text>'
             # a brass desk lamp, far right
             + f'<path d="M{hx + 640},905 L{hx + 640},800 L{hx + 700},760" stroke="#8A6A2A" stroke-width="10" fill="none" stroke-linecap="round"/>'
             + f'<path d="M{hx + 670},740 L{hx + 760},760 L{hx + 720},800 Z" fill="#C9A24E" stroke="{INK}" stroke-width="3"/>'
             + _r(hx + 600, 895, 90, 14, "#8A6A2A", rx=5, sw=2.4))
    layers = dict(wall=(.3, wall), board=(.5, board), floor=(.6, floor), table=(.86, table))
    return layers, dict(hero_x=hx, ground=1060, screen=screen, table_y=905, door=(dx - 300, dy))


def factory(seed=23, hero_x=1000, screen=(560, 170, 800, 470)):
    """A factory floor (5 Dec, the daily visual improvement: the first set where the background WORKS while the story
    is told), laid out for a vertical frame like deal_room and vault (same anchors, so an episode can swap sets).
    Back wall (z .3): corrugated steel under a row of high windows, roof trusses, warm light shafts falling through
    the dust (motes), a big flywheel turning on the wall. Ops board (z .5): a cream whiteboard on a steel frame with a
    hazard-striped header (anchors["screen"]), and a gantry crane beam across the top whose hook sways (an episode
    can hang its own load on it with factory_load()). Line (z .58): a press with blinking status lights on the left,
    a robot arm that swings on the right, and a conveyor belt across the whole set whose boxes travel all the time
    (data-drift, seamless) on turning rollers. Floor (z .6): concrete with yellow and black safety lines. Bench (z .86):
    a steel workbench (top at y 905) with a yellow hard hat, a clipboard and a wrench. The person stands behind it at
    hero_x - 330 (actor layer z .8, ground 1060). Returns (layers by name: (z, svg), anchors); layer order for an
    episode: wall, board, floor, line, actor, bench."""
    import random
    rng = random.Random(seed)
    wall = C.defs() + ('<defs><linearGradient id="fcWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A4250"/>'
                       '<stop offset="1" stop-color="#596372"/></linearGradient>'
                       '<linearGradient id="fcWin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9B8"/>'
                       '<stop offset="1" stop-color="#F2B866"/></linearGradient>'
                       '<pattern id="fcHaz" width="56" height="56" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                       f'<rect width="56" height="56" fill="{MUSTARD}"/><rect width="28" height="56" fill="#1E222B"/></pattern></defs>')
    wall += '<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#fcWall)"/>'
    wall += "".join(f'<path d="M{-2600 + k * 46},-300 L{-2600 + k * 46},1040" stroke="#2F3641" stroke-width="5" opacity=".55"/>' for k in range(160))
    # high windows, lit, and the trusses above them
    for k in range(-6, 14):
        x = k * 300
        wall += (_r(x + 20, -200, 240, 230, "url(#fcWin)", sw=5)
                 + f'<path d="M{x + 140},-200 L{x + 140},30 M{x + 20},-85 L{x + 260},-85" stroke="#2A2F3A" stroke-width="8"/>')
    wall += '<rect x="-2600" y="-330" width="7200" height="40" fill="#22272F"/>'
    wall += "".join(f'<path d="M{-2600 + k * 150},-290 L{-2525 + k * 150},-420 L{-2450 + k * 150},-290" stroke="#22272F" stroke-width="10" fill="none"/>' for k in range(48))
    # light shafts through the windows, with dust in them
    for x in (-340, 260, 1460, 2060):
        wall += C.shaft(x, 30, 260, 1100, angle=-18, op=.22)
    wall += C.motes(-400, 0, 2900, 1000, n=70, op=.55, spd=8, seed=seed)
    # a big flywheel on the wall, right of the board, turning
    fx_, fy_ = 1580, 520
    wall += (f'<circle cx="{fx_}" cy="{fy_}" r="150" fill="#3B424D" stroke="{INK}" stroke-width="6"/>'
             f'<g transform="translate({fx_},{fy_})"><g data-spin="[0.12]">'
             f'<circle r="120" fill="none" stroke="#8A929E" stroke-width="22"/>'
             + "".join(f'<path d="M0,0 L{120 * np.cos(a):.0f},{120 * np.sin(a):.0f}" stroke="#8A929E" stroke-width="14"/>'
                       for a in np.linspace(0, 2 * np.pi, 6, endpoint=False))
             + f'<circle r="26" fill="{MUSTARD}" stroke="{INK}" stroke-width="4"/></g></g>')
    sx, sy, sw_, sh_ = screen
    board = (_r(sx - 28, sy - 92, sw_ + 56, sh_ + 120, "#5E6672", rx=8, sw=5)
             + f'<rect x="{sx - 28}" y="{sy - 92}" width="{sw_ + 56}" height="52" fill="url(#fcHaz)" stroke="{INK}" stroke-width="4"/>'
             + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>'
             + _r(sx + 60, sy + sh_ + 28, 26, 260, "#4A515C", sw=3) + _r(sx + sw_ - 86, sy + sh_ + 28, 26, 260, "#4A515C", sw=3))
    # the gantry crane: a yellow I-beam across the top, a trolley, a swaying hook
    crane = (_r(-1600, -40, 4800, 54, MUSTARD, sw=4) + f'<path d="M-1600,-13 L3200,-13" stroke="#B88A2A" stroke-width="6"/>'
             + _r(250, 14, 120, 44, "#2A2F3A", rx=6, sw=3)
             + f'<g data-swing="[2.2, 0.9, 0.4, 310, 58]"><path d="M310,58 L310,250" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M310,250 C330,250 334,290 310,296 C292,300 284,284 290,276" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/></g>')
    # the production line: a press, a robot arm, the conveyor with travelling boxes
    line = (_r(-260, 520, 360, 520, "#4F5866", rx=10, sw=5) + _r(-220, 560, 280, 160, "#2A2F3A", rx=6, sw=3)
            + _r(-200, 760, 240, 60, "#8A929E", sw=3)
            + "".join(f'<circle cx="{-180 + k * 50}" cy="600" r="13" fill="{c}" stroke="{INK}" stroke-width="2.4" data-flick=\'[0.75,0.25,{k + 2}]\'/>'
                      for k, c in enumerate(("#7BE08F", MUSTARD, RED, "#7BE08F", "#7BE08F")))
            + f'<rect x="-206" y="640" width="250" height="40" fill="#10141C"/>'
            + f'<text x="-80" y="670" font-family="\'Sans\',sans-serif" font-weight="700" font-size="26" text-anchor="middle" fill="#7BE08F" data-flick=\'[0.95,0.1,7]\'>RUN 98%</text>')
    ax, ay = 1700, 1040
    line += (_r(ax - 70, ay - 70, 140, 70, "#2A2F3A", rx=8, sw=3)
             + f'<g data-swing="[14, 0.8, 1.3, {ax}, {ay - 70}]">'
             + f'<path d="M{ax},{ay - 70} L{ax - 40},{ay - 330}" stroke="{MUSTARD}" stroke-width="46" stroke-linecap="round"/>'
             + f'<path d="M{ax},{ay - 70} L{ax - 40},{ay - 330}" stroke="{INK}" stroke-width="4" fill="none" opacity=".5"/>'
             + f'<circle cx="{ax}" cy="{ay - 70}" r="30" fill="#2A2F3A" stroke="{INK}" stroke-width="4"/>'
             + f'<g data-swing="[22, 1.1, 0.2, {ax - 40}, {ay - 330}]"><path d="M{ax - 40},{ay - 330} L{ax - 260},{ay - 380}" stroke="{MUSTARD}" stroke-width="36" stroke-linecap="round"/>'
             + f'<circle cx="{ax - 40}" cy="{ay - 330}" r="24" fill="#2A2F3A" stroke="{INK}" stroke-width="4"/>'
             + f'<path d="M{ax - 260},{ay - 400} L{ax - 300},{ay - 420} M{ax - 260},{ay - 360} L{ax - 300},{ay - 340}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g></g>')
    cy_ = 830
    line += (_r(-2600, cy_, 7200, 26, "#2A2F3A", sw=3) + _r(-2600, cy_ + 26, 7200, 14, "#14171D", sw=0)
             + "".join(f'<g transform="translate({-2600 + k * 90},{cy_ + 13})"><g data-spin="[0.9]"><circle r="11" fill="#8A929E" stroke="{INK}" stroke-width="2"/>'
                       f'<path d="M-9,0 L9,0" stroke="{INK}" stroke-width="2"/></g></g>' for k in range(80))
             + _r(-2600, cy_ + 40, 7200, 200, "#3A414C", sw=3))
    boxes = "".join(_r(-1800 + k * 300, cy_ - 70 - (k % 3) * 8, 110 + (k % 2) * 20, 70 + (k % 3) * 8, rng.choice(["#C9A27A", "#B98E62", "#D7B48A"]), rx=3, sw=3)
                    + f'<path d="M{-1800 + k * 300 + 18},{cy_ - 40 - (k % 3) * 8} l40,0" stroke="{INK}" stroke-width="3" opacity=".5"/>'
                    for k in range(16))
    line += f'<g data-drift="[60, 0, 300]">{boxes}</g>'
    floor = ('<rect x="-2600" y="1040" width="7200" height="1600" fill="#77736C"/>'
             + "".join(f'<path d="M{-2600 + k * 260},1040 L{-2600 + k * 260 - 380},2660" stroke="#66625C" stroke-width="3"/>' for k in range(30))
             + '<rect x="-2600" y="1068" width="7200" height="22" fill="url(#fcHaz)"/>'
             + '<path d="M-2600,1180 L4600,1110" stroke="#FFFFFF" stroke-width="70" opacity=".05"/>')
    hx = hero_x
    bench = (_r(hx - 900, 905, 1900, 30, "#9AA3AE", rx=4, sw=4)
             + f'<rect x="{hx - 900}" y="935" width="1900" height="18" fill="url(#fcHaz)" stroke="{INK}" stroke-width="3"/>'
             + _r(hx - 880, 953, 1860, 420, "#4F5866", sw=4)
             + "".join(_r(hx - 840 + k * 310, 985, 270, 90, "#5E6672", rx=4, sw=3) + _r(hx - 735 + k * 310, 1022, 60, 14, "#8A929E", rx=6, sw=2)
                       for k in range(6))
             # a yellow hard hat, a clipboard, a wrench
             + f'<path d="M{hx + 300},905 C{hx + 300},835 {hx + 440},835 {hx + 440},905 Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="4"/>'
             + f'<path d="M{hx + 285},905 L{hx + 460},905" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
             + f'<path d="M{hx + 370},842 L{hx + 370},905" stroke="#B88A2A" stroke-width="6"/>'
             + f'<g transform="rotate(-6 {hx + 560} 890)">' + _r(hx + 500, 878, 150, 24, "#C9A27A", rx=3, sw=3)
             + _r(hx + 540, 870, 60, 14, "#8A929E", rx=4, sw=2) + '</g>'
             + f'<path d="M{hx + 700},898 L{hx + 820},884" stroke="#8A929E" stroke-width="14" stroke-linecap="round"/>'
             + f'<circle cx="{hx + 828}" cy="883" r="16" fill="none" stroke="#8A929E" stroke-width="10"/>')
    layers = dict(wall=(.3, wall), board=(.5, board + crane), floor=(.6, floor), line=(.58, line), bench=(.86, bench))
    return layers, dict(hero_x=hx, ground=1060, screen=screen, table_y=905, hook=(310, 296), conveyor_y=cy_)


def factory_load(t_drop, t_land, svg, x=310, y_top=-300, y_land=760):
    """Something the crane brings in (5 Dec): svg drawn with its top-centre at (0, 0) hangs from the hook on a cable,
    comes down from y_top between t_drop and t_land (shot seconds) and lands at y_land; for the board layer (z .5)."""
    mv = C.kv(translate=[[0, x, y_top], [t_drop, x, y_top], [t_land, x, y_land, "out"]],
              opacity=[[0, 0], [t_drop - .05, 0], [t_drop, 1]])
    return (f'<g {mv}><path d="M0,{-y_land - 40} L0,0" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-40,0 L0,-46 L40,0" fill="none" stroke="{INK}" stroke-width="5"/>{svg}</g>')


PRESENTER_Z = .95             # 7 Dec: the presenter layer in board shots, in front of the table


def presenter(aid, look, x, pose_keys, seed=8, scale=1.5, ground=1420, d=None, steps=None):
    """7 Dec (daily visual improvement; quality log 5 and 6 Dec: people in board shots were under a fifth of the frame
    and the table hid them below the chest). In board shots the person stands IN FRONT of the table on its own layer
    (PRESENTER_Z), full figure, 1.5 times the set scale, like a presenter beside the screen: about 500 px tall on
    screen with board_presenter_cam(), the face just under the board, the feet on the floor below the table.
    Returns (actor, layer svg): put the layer last in the shot's layers (after the table) and the actor in actors.

    8 Dec (daily visual improvement; quality log 7 Dec item 3: the payoff hold had the lowest motion, 0.94): steps =
    [[t0, t1, x_to], ...] makes the presenter WALK (legs on the gait, shadow following) from where she stands to
    x_to between shot seconds t0 and t1, e.g. a step toward the board as the payoff number lands. Footstep sounds:
    presenter_steps(actor, shot_dur) gives the foot-landing times for the shot's fx list."""
    pos = [[0, x, ground]]
    for t0, t1, x2 in (steps or []):
        pos += [[t0, pos[-1][1], ground], [t1, x2, ground, "inout"]]
    a = C.actor(aid, look, pos=pos, pose_keys=pose_keys, dir=1, walk=bool(steps), seed=seed, scale=scale)
    sh_keys = [[k[0], k[1] - x, 0] + ([k[3]] if len(k) > 3 else []) for k in pos]
    shadow = (f'<g {C.kv(translate=sh_keys)}><ellipse cx="{x}" cy="{ground + 4}" rx="{70 * scale:.0f}" ry="{12 * scale:.0f}" '
              f'fill="#000" opacity=".28"/></g>')
    return a, lay(PRESENTER_Z, shadow + a["svg"])


def presenter_steps(a, dur, surface="stone", gain=.35):
    """8 Dec: footstep fx events (shot seconds) for a presenter() that walks; [] if she stands still."""
    return [("step", t, gain, 0, dict(surface=surface)) for t in C.footsteps(a, dur)]


def board_presenter_cam(screen, zoom=.45, dx=0, dy=0):
    """The board shot for presenter(): the board across the top two thirds, the presenter below its left half."""
    mx, my, mw, mh = screen
    return cam_x(mx + mw / 2 - 10 + dx, .5), cam_y(my + mh / 2 + 200 + dy, .5), round(zoom, 3)   # 7 Dec: -10 (was +20) keeps the board header in frame


def marker_text(tid, x, y, text, size, color, t0, t1, anchor="start", weight=700, family="Sans"):
    """Text written onto a board or a sheet as if by a marker: inked left to right between t0 and t1 (shot s)."""
    n = len(text)
    return (f'<text id="{tid}" x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{color}" data-type=\'[[0,0],[{t0:.3f},0],[{t1:.3f},{n}]]\'>{text}</text>')


def waterfall(x0, base, px, steps, bar_w=84, gap=26, size=34, ref=None, ref_label_at=None):
    """4 Dec (the daily visual improvement): a drawn waterfall chart, the bridge every banker draws from one number to
    another, built bar by bar as the narrator says each step. Every bar grows in the direction the money moves (a total
    rises from the base line, a deduction drops down from the running level, a gain climbs up from it), a dashed
    connector carries the level to the next bar, and the bar's value is inked on it as it lands.
    steps: [(label, value, kind, t)] in shot seconds, kind "total" | "down" | "up"; value in the chart's units, px
    screen units per unit, base the y of the zero line. ref=(value, label, t): a dashed reference level (for example
    EBITDA) drawn across the chart at t, so a later bar is seen to end above or below it; ref_label_at=(x, y) puts
    its label as a legend there (right-aligned, a dashed swatch before it) instead of at the line's end. Returns svg."""
    out, level = "", 0.0
    colours = dict(total=TEAL, down=RED, up=MUSTARD)
    xs = []
    for i, (label, v, kind, t) in enumerate(steps):
        x = x0 + i * (bar_w + gap)
        xs.append(x)
        if kind == "total":
            lo, hi, level, d = 0, v, v, "up"
        elif kind == "down":
            lo, hi, level, d = level - v, level, level - v, "down"
        else:
            lo, hi, level, d = level, level + v, level + v, "up"
        y, h = base - hi * px, max(4, (hi - lo) * px)
        clip0 = [0, 100, 0, 0, 0] if d == "up" else [0, 0, 0, 100, 0]
        bar = _r(x, y, bar_w, h, colours[kind], rx=4, sw=3)
        out += (f'<g {C.kv(clip=[[0, *clip0[1:]], [t, *clip0[1:]], [t + .45, 0, 0, 0, 0, "out"]])}>{bar}</g>')
        sign = "" if kind == "total" else ("-" if kind == "down" else "+")
        vy = y - 14 if kind != "down" else y + h + size + 4
        out += (f'<text x="{x + bar_w / 2}" y="{vy}" font-family="\'Serif\',serif" font-weight="700" font-size="{size}" '
                f'text-anchor="middle" fill="{colours[kind] if kind != "up" else INK}" {C.kv(opacity=[[0, 0], [t + .3, 0], [t + .5, 1]])}>{sign}{v:g}</text>')
        out += (f'<text x="{x + bar_w / 2}" y="{base + 40}" font-family="\'Sans\',sans-serif" font-weight="700" font-size="22" '
                f'text-anchor="middle" fill="{INK}" letter-spacing="1" {C.kv(opacity=[[0, 0], [t, 0], [t + .25, 1]])}>{label}</text>')
        if i + 1 < len(steps):
            nt = steps[i + 1][3]
            out += (f'<path d="M{x + bar_w},{base - level * px} L{x + bar_w + gap},{base - level * px}" stroke="{INK}" stroke-width="3" '
                    f'stroke-dasharray="6 5" {C.kv(opacity=[[0, 0], [nt - .1, 0], [nt + .1, 1]])}/>')
    out = f'<path d="M{x0 - 16},{base} L{xs[-1] + bar_w + 16},{base}" stroke="{INK}" stroke-width="4"/>' + out
    if ref:
        rv, rl, rt = ref
        out += (f'<g {C.kv(opacity=[[0, 0], [rt, 0], [rt + .3, 1]])}><path d="M{x0 - 16},{base - rv * px} L{xs[-1] + bar_w + 16},{base - rv * px}" '
                f'stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 9"/>'
                + (f'<text x="{xs[-1] + bar_w + 14}" y="{base - rv * px - 12}" font-family="\'Sans\',sans-serif" font-weight="700" '
                   f'font-size="24" text-anchor="end" fill="{TEAL}" letter-spacing="1">{rl}</text>' if not ref_label_at else
                   f'<text x="{ref_label_at[0]}" y="{ref_label_at[1]}" font-family="\'Sans\',sans-serif" font-weight="700" '
                   f'font-size="28" text-anchor="end" fill="{TEAL}" letter-spacing="1">{rl}</text>'
                   f'<path d="M{ref_label_at[0] - 14 - 17 * len(rl)},{ref_label_at[1] - 10} l-60,0" stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 9"/>')
                + '</g>')
    return out


# ------------------------------------------------------------------------------------------------ film and checks

def follow_ask(at, d, top=1388):
    """The follow ask on screen (27 Nov), from shot second `at` (when "follow" is said) to the shot's end d: a round
    IB avatar, the handle and a + FOLLOW button that a tap ring presses 0.9 s later and that turns to FOLLOWING.
    It sits in the band above Instagram's own caption (screen y 1402 to about 1530), left of the button column, over
    the world with no box behind it."""
    from motion import A
    t_tap = round(at + .9, 3)
    btn = ("position:absolute;left:0;top:0;display:inline-block;font-family:'Sans',sans-serif;font-size:44px;font-weight:700;"
           "letter-spacing:.05em;color:#fff;padding:12px 40px;border-radius:16px;white-space:nowrap")
    button = ('<div style="position:relative;height:76px;margin-top:10px">'
              + A(f'<span style="{btn};background:{RED}">+ FOLLOW</span>', "life", 0, t_tap + .05, fi=.01, fo=.05)
              + A(f'<span style="{btn};background:#2A2E35;border:3px solid #fff">FOLLOWING</span>', "life", t_tap, 99, fi=.05, fo=.01,
                  style="position:absolute;left:0;top:0")
              + A('<span style="display:block;width:110px;height:110px;border-radius:50%;border:8px solid #fff"></span>', "ripple",
                  round(t_tap - .2, 3), .6, style="position:absolute;left:62px;top:-22px")
              + '</div>')
    avatar = (f'<div style="width:132px;height:132px;border-radius:50%;background:{INK};border:6px solid #fff;flex:none;'
              f'display:flex;align-items:center;justify-content:center;font-family:\'Serif\',serif;font-weight:700;font-size:60px;color:#fff">'
              f'IB<span style="color:{RED}">.</span></div>')
    handle = (f'<div style="font-family:\'Sans\',sans-serif;font-weight:700;font-size:42px;color:#fff;white-space:nowrap;'
              f'text-shadow:0 0 3px #000,0 2px 10px rgba(0,0,0,.95),0 6px 24px rgba(0,0,0,.7)">{HANDLE}</div>')
    row = f'<div style="display:flex;align-items:center;gap:22px">{avatar}<div>{handle}{button}</div></div>'
    return A(A(row, "pop", round(at, 3), .4), "life", 0, d, cls="fol",
             style=f"position:absolute;left:60px;top:{top}px;z-index:9", fi=.01, fo=.01)


def film(shots, caps, badge=""):
    if 'class="a fol' not in "".join(shots[-1].get("over", [])):
        raise SystemExit("REEL RULES: the last shot has no follow_ask() on screen (27 Nov: said and shown)")
    probs = check_shots(shots)
    if probs:
        raise SystemExit("REEL RULES: " + "; ".join(probs))
    return C.film_html(shots, W, H, caps=caps, mark=True, badge=badge)


def full_frame_check(pngs):
    """26 Nov: the whole frame is the picture. The 16 to 26 Nov format put a card on a dark, even ground, so its
    side strips (80 px each side, the middle of the frame) were dark and nearly uniform. A still fails if those
    strips are mostly dark (the ground) or more than 25% of the frame is near-black. Calibrated on both formats:
    every still of the 26 Nov 'points vs percent' Reel fails, every still of the first full-frame Reel passes
    (a whiteboard filling the frame is the world, not a card)."""
    from PIL import Image
    out = []
    for p in pngs:
        a = np.asarray(Image.open(p).convert("RGB")).astype(int)
        h, w = a.shape[:2]
        dark = float((a.max(axis=2) < 28).mean())
        strips = np.concatenate([a[int(h * .25):int(h * .75), :int(w * .074)], a[int(h * .25):int(h * .75), -int(w * .074):]], axis=1)
        side_dark = float((strips.max(axis=2) < 45).mean())
        out.append(dict(still=pathlib.Path(p).name, dark=round(dark, 3), side_dark=round(side_dark, 3), ok=dark < .25 and side_dark < .5))
    return out


def sound(work, slug, voice, b, events, room=True, lufs=-16.0):
    """Voice, a quiet room tone and the action-timed effects; one clean master at the Reel target. No music:
    Instagram adds the trending track at posting."""
    import sfx
    from master import Stems, dual
    from voice import MASTER
    st = Stems(b["total"])
    for m, s in zip(voice, b["starts"]):
        st.voice_at(m["wav"], s)
    if room:
        r = sfx.office_ambience(b["total"] + .6, seed=5, busy=.35, phones=0)
        st.add("amb", r * .55)
    st.add("foley", sfx.foley_track(events, b["total"]))
    script = " ".join(m["text"] for m in voice)
    return dual(st, work / f"{slug}-silent.mp4", work, slug, lufs=lufs, tp=-1.5, script=script, chain=MASTER,
                scored=False, foley_level_db=-20.0)


def cover_art(shots, t, work, drop=0, dx=0):
    """3 Dec (Pietro): engaging covers from the animation itself. A clean 1080 x 1920 frame of the film at time t (the
    most dramatic moment: the character's face and the set), with no captions and no overlays (words, numbers, follow
    ask), written to work/cover_art.png, where reel_cover.make() puts it under the hook."""
    import copy
    import shutil
    bare = []
    for s in shots:
        s2 = copy.copy(s)
        s2["over"] = []
        bare.append(s2)
    html, _ = C.film_html(bare, W, H, caps="", mark=False)
    png = C.stills(html, [round(t, 2)], work, "coverart", W, H)[0]
    shutil.copy(png, pathlib.Path(work) / "cover_art.png")
    if drop:
        # 8 Dec (cover improvement): reel_cover puts the title in the top panel, which covered the thought bubble
        # (the most engaging thing in the frame). drop=px moves the picture down so the bubble sits under the title;
        # the gap above is the frame's own top rows stretched (it sits under the cover's dark shade).
        from PIL import Image
        im = Image.open(pathlib.Path(work) / "cover_art.png").convert("RGB")
        # 11 Dec (cover improvement): stretching the top 8 rows streaked whatever ran across them (a ticker, a board
        # edge) into vertical bars under the title; the gap is now one smooth band in the frame's own mean top colour,
        # shading into the picture's first row over its last 120 px
        row = np.asarray(im.crop((0, 0, W, 8))).reshape(-1, 3).mean(axis=0)
        first = np.asarray(im.crop((0, 0, W, 1)).resize((W, 1))).astype(float)[0]
        band = np.tile(row, (drop, W, 1))
        k = min(120, drop)
        for i in range(k):
            a = i / max(k - 1, 1)
            band[drop - k + i] = row * (1 - a) + first * a
        top = Image.fromarray(band.astype("uint8"))
        out = Image.new("RGB", (W, H))
        out.paste(top, (0, 0))
        out.paste(im.crop((0, 0, W, H - drop)), (0, drop))
        out.save(pathlib.Path(work) / "cover_art.png")
    if dx:
        # 9 Dec (cover improvement): in a close-up the face can sit on the tile's left edge (cut by the 3:4 crop and
        # the rounded grid corner). dx=px moves the picture right (or left, negative) so the face and the thought
        # bubble both sit inside the tile; the uncovered strip is the frame's own edge column stretched.
        from PIL import Image
        im = Image.open(pathlib.Path(work) / "cover_art.png").convert("RGB")
        out = Image.new("RGB", (W, H))
        if dx > 0:
            out.paste(im.crop((0, 0, 6, H)).resize((dx, H)), (0, 0))
            out.paste(im.crop((0, 0, W - dx, H)), (dx, 0))
        else:
            out.paste(im.crop((-dx, 0, W, H)), (0, 0))
            out.paste(im.crop((W - 6, 0, W, H)).resize((-dx, H)), (W + dx, 0))
        out.save(pathlib.Path(work) / "cover_art.png")
    return pathlib.Path(work) / "cover_art.png"
