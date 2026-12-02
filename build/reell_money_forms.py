"""
Reel, Wed 2 Dec 2026, 18:00 ET: the first LAUNCH-FILM Reel (docs/production/launch-film-standard.md, Pietro 1 Dec).
"Every finance interview starts with one idea": money changed shape (shells, gold, paper, cheques, plastic, phones),
one rule never did: a dollar today is worth more than a dollar tomorrow (the time value of money), the root of every
DCF, bond price and valuation question. Pietro, 1 Dec: "Make sure the content is relevant to the investment Banking and
finance Preparation."

Voice ONYX (Kokoro am_onyx, 0.92; Pietro: "Voice onyx - this is the final voice"). Small yellow captions plus one huge
word per montage picture. Pictures: Pietro's batch of 1 Dec (free stock sites, his answer), cropped to 9:16 in
build/pictures/2026-12-02/ (not in git). Music: a library track mixed in by yt_short_from_reel.py (28 Nov rule).

Numbers (worked): $100 at 5% for one year: 100 x 1.05 = 105. Discounting back: 105 / 1.05 = 100. Nothing else is
claimed as a figure. The order of money's forms is illustrative (shells, metal coins, paper notes, cheques, cards,
phone payments), not a dated history.

    python3 build/reell_money_forms.py           stills
    python3 build/reell_money_forms.py render    the Reel
"""

import base64
import json
import pathlib
import sys

import cine as C
from motion import A
from reel_film import W, H, lay, narration, beats, at_word, sound, follow_ask, INK, RED, MUSTARD

SLUG = "w4-money-forms"
PIC = pathlib.Path(__file__).parent / "pictures" / "2026-12-02"
NAVY = "#0B1B2E"
YELLOW = "#F2C35B"
LINES = [
    "Every finance interview starts with one idea.",
    "Money has never stopped changing shape.",
    "Shells. Gold. Paper. Cheques. Plastic. Phones.",
    "But one rule never changed.",
    "A dollar today is worth more than a dollar tomorrow.",
    "Put a hundred dollars away at five percent, and in a year it's a hundred and five.",
    "So a hundred and five next year is worth a hundred today. That's discounting.",
    "It's behind every DCF, every bond price, every valuation question you'll get.",
    "Every form of money ends up in a museum. This rule never will.",
    "Follow for one interview idea a day.",
]
HOLDS = {2: .3, 3: .35, 7: .2}
MONTAGE = [("Shells", "shells"), ("Gold", "gold_hoard"), ("Paper", "bills"), ("Cheques", "cheque"),
           ("Plastic", "card_green"), ("Phones", "phone_pay")]

CSS = f"""<style>
.cap span.line{{background:none!important;font-family:'Sans',sans-serif;font-weight:500;color:{YELLOW};font-size:40px!important;
 text-shadow:0 0 3px #000,0 2px 10px rgba(0,0,0,.9)}}
.cap .w{{opacity:1!important}}
.bw{{position:absolute;left:0;right:0;text-align:center;font-family:'Sans',sans-serif;font-weight:700;color:#fff;letter-spacing:-.03em;
 text-shadow:0 4px 30px rgba(0,0,0,.55),0 0 2px rgba(0,0,0,.6)}}
.st{{position:absolute;left:90px;right:90px;text-align:center;font-family:'Sans',sans-serif;font-weight:600;color:#fff;line-height:1.08}}
</style>"""


def img(name):
    return "data:image/jpeg;base64," + base64.b64encode((PIC / f"{name}.jpg").read_bytes()).decode()


def black():
    return lay(1.0, '<rect x="-3000" y="-2000" width="9000" height="6000" fill="#000"/>')


def photo(name, d, push=(1.0, 1.09), drift=(-18, -30), dim=0.0):
    """A full-bleed picture with a slow push-in and drift (1242 x 2208 crop, so the frame never shows an edge)."""
    kf = json.dumps([[0, 0, 0, push[0], 1], [d, drift[0], drift[1], push[1], 1]])
    shade = f'<div style="position:absolute;inset:0;background:#000;opacity:{dim}"></div>' if dim else ""
    return A(f'<img src="{img(name)}" style="position:absolute;left:-81px;top:-144px;width:1242px;height:2208px"/>{shade}',
             "kf", 0, d, kf=kf, style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden")


def big_word(word, at, d, size=200, top=820):
    return A(A(word, "pop", at, .3), "life", 0, d, cls="bw", style=f"top:{top}px;font-size:{size}px", fi=.01, fo=.12)


def statement(lines, at, d, size=76, top=760, color="#fff"):
    html = "".join(A(t, "rise", round(at + i * .35, 3), .5, style="display:block") for i, t in enumerate(lines))
    return A(html, "life", 0, d, cls="st", style=f"top:{top}px;font-size:{size}px;color:{color}", fi=.01, fo=.25)


def glow_ground(color=NAVY):
    return lay(1.0, f'<defs><radialGradient id="gw" cx=".5" cy=".46" r=".55"><stop offset="0" stop-color="#2E5B8F" stop-opacity=".85"/>'
                    f'<stop offset=".55" stop-color="{color}" stop-opacity="1"/><stop offset="1" stop-color="#050B14"/></radialGradient></defs>'
                    f'<rect x="-3000" y="-2000" width="9000" height="6000" fill="{color}"/>'
                    f'<ellipse cx="960" cy="520" rx="700" ry="700" fill="url(#gw)" opacity=".9" '
                    f'{C.kv(opacity=[[0, .55], [3, .95], [6, .7]])}/>')


def museum(d, follow_at=None, plaque=""):
    """The close: a gallery at night, the montage's objects framed on pedestals under spot lights, the rule on the
    last plinth. Built in HTML (no picture of a real museum)."""
    def exhibit(name, x, y, w, h, label):
        return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">'
                f'<div style="width:{w}px;height:{h}px;background:#111 url({img(name)}) center/cover;border:10px solid #1b1b1b;'
                f'box-shadow:0 20px 50px rgba(0,0,0,.7)"></div>'
                f'<div style="width:{w + 40}px;margin-left:-20px;height:{int(h * .9)}px;background:linear-gradient(#e9e6df,#bdb8ae);margin-top:26px"></div>'
                f'<div style="font-family:Sans,sans-serif;font-size:22px;letter-spacing:4px;color:#cfcac1;text-align:center;margin-top:12px">{label}</div></div>')
    room = ('<div style="position:absolute;inset:0;background:linear-gradient(#232325 0%,#34332f 52%,#45423c 53%,#24221f 100%)"></div>'
            '<div style="position:absolute;left:120px;right:120px;top:0;height:110px;background:linear-gradient(#f4f1ea,rgba(244,241,234,0))"></div>'
            + "".join(f'<div style="position:absolute;left:{cx - 150}px;top:120px;width:300px;height:1300px;'
                      f'background:radial-gradient(ellipse at 50% 0%,rgba(255,248,230,.22),rgba(255,248,230,0) 70%)"></div>'
                      for cx in (150, 410, 670, 930))
            + exhibit("shells", 60, 360, 180, 230, "SHELLS")
            + exhibit("gold_coin", 320, 360, 180, 230, "GOLD")
            + exhibit("bills", 580, 360, 180, 230, "PAPER")
            + exhibit("card_green", 840, 360, 180, 230, "PLASTIC"))
    plinth = (f'<div style="position:absolute;left:160px;top:900px;width:760px;text-align:center">'
              f'<div style="height:180px;border-radius:10px;background:{NAVY};border:2px solid #3d6aa0;box-shadow:0 0 90px rgba(80,150,230,.5);'
              f'display:flex;align-items:center;justify-content:center;font-family:Serif,serif;font-weight:700;font-size:76px;color:#fff;white-space:nowrap">'
              f'PV = FV ÷ (1 + r)</div>'
              f'<div style="height:150px;width:800px;margin-left:-20px;background:linear-gradient(#efece5,#bdb8ae);margin-top:22px;'
              f'display:flex;align-items:center;justify-content:center;font-family:Serif,serif;font-size:40px;letter-spacing:6px;color:#3a362f">{plaque}</div></div>')
    scene = room + A(plinth, "rise", .4, .8)
    kf = json.dumps([[0, 0, 30, 1.0, 1], [d, 0, -30, 1.07, 1]])
    out = [A(scene, "kf", 0, d, kf=kf, style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;transform-origin:50% 45%")]
    if follow_at is not None:
        out.append(follow_ask(follow_at, d, top=1255))
    return out


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name="ONYX")
    b = beats(voice, HOLDS)
    s0 = b["starts"]
    # montage cuts on each spoken word of line 2
    words = [w.strip(".") for w, _, _ in b["words"][2]]
    cut = [at_word(b, 2, w) - .08 for w, _ in MONTAGE]
    marks = sorted(set([0.0, s0[1] - .1] + cut + [s0[3] - .1, s0[4] - .05, s0[5] - .05, s0[6] - .05, s0[7] - .05, s0[8] - .05]))
    marks.append(b["total"])
    shots, events = [], []

    def add(start, end, layers, over, fx=()):
        d = round(end - start, 3)
        shots.append(dict(dur=d, layers=layers, actors=[], cam=None, over=[CSS] + over, dof=0, focus=None, grade="none",
                          tin=("cut", 0), shake=0, vig=.25))
        events.extend((e[0], round(e[1] + start, 3), *e[2:]) for e in fx)

    T = lambda i: marks[i]
    # 0: the big idea on black
    i = 0
    add(T(0), T(1), [black()], [statement(["Every finance", "interview starts", "with one idea."], .35, T(1) - T(0), size=78, top=720)],
        [("hit", .35, .25, 0, dict(pitch=110))])
    # 1: money changes shape: the hoard, dim, slow
    add(T(1), T(2), [black()], [photo("gold_coin", T(2) - T(1), push=(1.0, 1.06), dim=.35)])
    # 2-7: montage, one picture and one huge word each
    for k, (word, pic) in enumerate(MONTAGE):
        a, z = T(2 + k), T(3 + k)
        add(a, z, [black()], [photo(pic, z - a, push=(1.02, 1.12), drift=((-1) ** k * 24, -36)), big_word(word, .02, z - a)],
            [("hit", .02, .45, 0, dict(pitch=98 + 6 * k))])
    j = 2 + len(MONTAGE)
    # the turn, on black
    add(T(j), T(j + 1), [black()], [statement(["But one rule", "never changed."], .15, T(j + 1) - T(j), size=92, top=760)])
    # the reveal
    a, z = T(j + 1), T(j + 2)
    t_tom = at_word(b, 4, "tomorrow") - a
    rev = (A(A('$1 <span style="font-weight:400;opacity:.8">today</span>', "pop", .1, .35), "life", 0, z - a, cls="bw",
             style="top:640px;font-size:150px", fi=.01, fo=.2)
           + A(A('&gt;', "pop", max(.5, t_tom - .9), .3), "life", 0, z - a, cls="bw", style=f"top:820px;font-size:130px;color:{YELLOW}", fi=.01, fo=.2)
           + A(A('$1 <span style="font-weight:400;opacity:.8">tomorrow</span>', "pop", t_tom - .1, .35), "life", 0, z - a, cls="bw",
               style="top:990px;font-size:150px", fi=.01, fo=.2))
    add(a, z, [glow_ground()], [rev], [("hit", .1, .4, 0, dict(pitch=147)), ("hit", t_tom - .1, .45, 0, dict(pitch=196))])
    # three beats: $100, x 1.05, $105
    a, z = T(j + 2), T(j + 3)
    t_hun = at_word(b, 5, "hundred") - a
    t_five = at_word(b, 5, "five", nth=1) - a
    t_105 = at_word(b, 5, "five", nth=2) - a
    beats3 = (A(A("$100", "pop", t_hun - .1, .3), "life", 0, z - a, cls="bw", style="top:560px;font-size:190px", fi=.01, fo=.2)
              + A(A("× 1.05", "pop", t_five - .05, .3), "life", 0, z - a, cls="bw", style=f"top:800px;font-size:120px;color:{YELLOW}", fi=.01, fo=.2)
              + A(f'<span class="a" data-fx="count" data-at="{t_105 - .4:.3f}" data-d=".7" data-from="100" data-to="105" data-pre="$" '
                  f'data-dec="0">$100</span>', "life", t_105 - .45, z - a - t_105 + .45, cls="bw", style="top:990px;font-size:220px", fi=.05, fo=.2))
    add(a, z, [glow_ground()], [beats3], [("hit", t_hun - .1, .35, 0, dict(pitch=131)), ("hit", t_five, .35, 0, dict(pitch=165)),
                                         ("hit", t_105, .5, 0, dict(pitch=196))])
    # discounting
    a, z = T(j + 3), T(j + 4)
    t_dis = at_word(b, 6, "discounting.") - a
    disc = (A(A('$105 <span style="font-weight:400;opacity:.8">next year</span>', "pop", .1, .35), "life", 0, z - a, cls="bw",
              style="top:600px;font-size:118px", fi=.01, fo=.2)
            + A(A("=", "pop", 1.2, .3), "life", 0, z - a, cls="bw", style=f"top:760px;font-size:110px;color:{YELLOW}", fi=.01, fo=.2)
            + A(A('$100 <span style="font-weight:400;opacity:.8">today</span>', "pop", 1.6, .35), "life", 0, z - a, cls="bw",
                style="top:900px;font-size:118px", fi=.01, fo=.2)
            + A(A("DISCOUNTING", "pop", t_dis - .05, .35), "life", 0, z - a, cls="bw",
                style=f"top:1130px;font-size:96px;letter-spacing:.06em;color:{YELLOW}", fi=.01, fo=.2))
    add(a, z, [glow_ground()], [disc], [("hit", t_dis, .5, 0, dict(pitch=220))])
    # where it shows up: DCF, bonds, valuation
    a, z = T(j + 4), T(j + 5)
    tw = [at_word(b, 7, w) - a for w in ("DCF,", "bond", "valuation")]
    three = "".join(A(A(word, "pop", t - .05, .3), "life", 0, z - a, cls="bw", style=f"top:{560 + 230 * k}px;font-size:150px", fi=.01, fo=.2)
                    for k, (word, t) in enumerate(zip(("DCF.", "Bonds.", "Valuation."), tw)))
    add(a, z, [glow_ground()], [three], [("hit", t - .05, .35, 0, dict(pitch=147 + 30 * k)) for k, t in enumerate(tw)])
    # the museum close and the follow ask
    a, z = T(j + 5), T(j + 6)
    t_follow = at_word(b, 9, "follow") - a
    add(a, z, [black()], museum(z - a, follow_at=t_follow), [("hit", .2, .3, 0, dict(pitch=98))])

    from cine import captions as cap
    lines = []
    for wd in b["words"]:
        lines.append((" ".join(w for w, _, _ in wd), wd[0][1], wd[-1][2] + .15, wd))
    caps = cap(lines, W, H, size=40, bottom=400, maxw=900)
    html, total = C.film_html(shots, W, H, caps=caps, mark=True)
    json.dump(dict(beats=b, marks=marks, voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, b, events, marks


if __name__ == "__main__":
    html, total, work, voice, b, events, marks = build()
    print(f"total {total:.1f} s, shots {len(marks) - 1}; lines wer {[round(m['wer'], 3) for m in voice]}")
    mids = [round((marks[i] + marks[i + 1]) / 2, 2) for i in range(len(marks) - 1)]
    if "render" not in sys.argv:
        print(C.stills(html, mids, work, "still", W, H)[:2])
    else:
        mp4, secs = C.render(html, total, work, SLUG, W, H, fps=30, workers=4)
        rep = sound(work, SLUG, voice, b, events, room=False)
        json.dump(rep, open(work / "report.json", "w"), indent=1, default=str)
        m = rep["masters"]["clean"]
        print({k: m.get(k) for k in ("file", "lufs", "true_peak", "clipped_samples", "dnsmos", "wer_of_master")})
