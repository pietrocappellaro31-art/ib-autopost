"""
Reel, 4 Dec 2026 (slot B, 18:00 ET), Superday in 40s #2: can net income be bigger than EBITDA? EBITDA is $50 million
and net income is $60 million: how? The answer most people give (impossible: net income is what is left after
depreciation, interest and tax, so it is always smaller) is struck out: a one-off gain, here an old building sold at a
$50 million gain, is left out of EBITDA (bankers strip one-offs out of it) but still counts in net income, so net
income can end above EBITDA. Built on the deal room set as a drawn waterfall (reel_film.waterfall, new on 4 Dec, the
daily visual improvement): every bar of the bridge from EBITDA to net income grows the way the money moves, and the
last bar ends above the dashed EBITDA line. A new prop: a model of the old building on the table that takes a SOLD tag.

Narrator: voice_clone.reel_voice("2026-12-04", "B") = HEART (the EMMA vs HEART test, 4 Dec to 3 Jan). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py). The company, the banker and every amount are invented (an example,
not advice); one 25% tax rate on everything, the gain taxed like the rest (said in the caption).

Every number worked (checked in _check()):
    EBITDA                                     $50M
    less depreciation $10M and interest $10M   50 - 10 - 10 = $30M (profit before tax without the sale)
    plus the one-off gain on the building      30 + 50 = $80M profit before tax
    tax at 25%                                 80 x 0.25 = $20M
    net income                                 80 - 20 = $60M, which is 60 - 50 = $10M more than EBITDA
    EBITDA leaves the gain out                 still $50M
Close (asked, not answered): without the building sale, net income = 30 x (1 - 0.25) = $22.5M.
Comment bonus: how big must the gain be for net income to equal EBITDA? (30 + g) x 0.75 = 50: g = 50 / 0.75 - 30 =
    $36.67M (about $36.7M).

Hook candidates (4 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "EBITDA: $50M. Net income: $60M. How?"                           clash 5, number 5, you 2, length 5, send 5 = 22
    2. "Can net income be bigger than EBITDA?"                          clash 4, number 1, you 2, length 5, send 4 = 16
    3. "Your interviewer says net income beat EBITDA. Do you argue?"    clash 4, number 1, you 5, length 3, send 4 = 17
    4. "A $50M building sale broke this income statement."              gives the mechanism away in 2 s
Chosen: 1 (the 1 Dec reading, still true at 3 Dec 23:06 UTC in performance.md: the Reels that broke out open on a dollar
amount and an IB question; the stalls were plain percentage puzzles).

    python3 build/reelf_ni_ebitda.py            stills (fast look)
    python3 build/reelf_ni_ebitda.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room, waterfall,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w5-ni-ebitda"
SERIES = "#2"
VOICE = reel_voice("2026-12-04", "B")
LINES = [
    "EBITDA is fifty million dollars. Net income is sixty million. How?",
    "Most people say that's impossible. Net income always comes out smaller. That's wrong.",
    "Start at fifty. Take off ten million of depreciation and ten million of interest. Thirty is left.",
    "But this year the company sold an old building, at a fifty million dollar gain.",
    "A one-off gain is left out of EBITDA, but it still counts in net income.",
    "Profit before tax: eighty million. Tax at twenty five percent: twenty. Net income: sixty million.",
    "Your turn: with no building sale, what's net income? Tell me in the comments, and follow for a new interview "
    "question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_navy"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where he stands
PXM = 3.4                         # screen units per $1M on the waterfall: $80M = 272
BASE = MY + 400


def _check():
    ebitda, da, interest, gain, tax = 50, 10, 10, 50, .25
    pre_ops = ebitda - da - interest
    assert pre_ops == 30
    pbt = pre_ops + gain
    assert pbt == 80 and pbt * tax == 20
    ni = pbt - pbt * tax
    assert ni == 60 and ni - ebitda == 10 and ni > ebitda
    assert pre_ops * (1 - tax) == 22.5
    g = ebitda / (1 - tax) - pre_ops
    assert abs(g - 36.67) < .01


_check()


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def gone(t, d=.25):
    return C.kv(opacity=[[0, 1], [t, 1], [t + d, 0]])


def write(tid, x, y, text, size, color, t0, t1, anchor="start", family="Serif"):
    return marker_text(tid, x, y, text, size, color, t0, t1, anchor=anchor, family=family)


def head(text):
    return (T(MX + 34, MY + 54, text, 32, INK, extra='letter-spacing="4"')
            + f'<path d="M{MX + 34},{MY + 74} L{MX + MW - 34},{MY + 74}" stroke="{INK}" stroke-width="3"/>')


def building(t_sold=None, x=HX + 60):
    """New prop (4 Dec): a desk model of the company's old building (brick, rows of windows, a flag), on the table
    left of the pitch books; at t_sold a red SOLD tag swings down on a string from its roof."""
    y = 905
    s = (_r(x - 6, y - 14, 152, 14, "#6B5A4A", rx=3, sw=2.4)
         + _r(x, y - 176, 140, 162, "#B5654A", rx=2, sw=3)
         + _r(x + 18, y - 206, 104, 30, "#9C5440", rx=2, sw=3)
         + "".join(f'<rect x="{x + 16 + c * 30}" y="{y - 160 + r * 34}" width="18" height="22" fill="#F6E3A8" stroke="{INK}" stroke-width="2"'
                   f' data-flick=\'[0.95,0.05,{(r * 4 + c) % 9}]\'/>' for r in range(4) for c in range(4))
         + f'<path d="M{x + 70},{y - 206} L{x + 70},{y - 250}" stroke="{INK}" stroke-width="3"/>'
         + f'<path d="M{x + 70},{y - 250} L{x + 104},{y - 240} L{x + 70},{y - 230} Z" fill="{TEAL}" stroke="{INK}" stroke-width="2"/>')
    if t_sold is not None:
        s += (f'<g {C.kv(opacity=[[0, 0], [t_sold - .05, 0], [t_sold, 1]], translate=[[0, 0, -80], [t_sold, 0, -80], [t_sold + .45, 0, 0, "out"]])}>'
              f'<path d="M{x + 120},{y - 176} L{x + 150},{y - 120}" stroke="{INK}" stroke-width="3"/>'
              f'<g transform="rotate(-10 {x + 160} {y - 96})">' + _r(x + 110, y - 124, 120, 56, RED, rx=8, sw=3)
              + T(x + 170, y - 84, "SOLD", 34, "#fff", anchor="middle") + '</g></g>')
    return s


def set_layers(board, man, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(.8, man["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def man(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"nb{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=8, scale=1.0)


def board_cam(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .40, 3)


def two_shot(zoom, dx=0, dy=0):
    """The 1 Dec next improvement (3): the default board framing is a closer two-shot, the board's chart and his head
    and shoulders together, instead of a small figure in the lower third over an empty table front."""
    return cam_x(MX + MW / 2 + dx, .5), cam_y(MY + MH / 2 + 170 + dy, .5), round(zoom * .52, 3)


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


def wf(times, ref_t=None, upto=7):
    """The bridge from EBITDA to net income on the wall screen; times are when each bar lands (shot seconds),
    bars after `upto` are left out."""
    steps = [("EBITDA", 50, "total"), ("D&amp;A", 10, "down"), ("INTEREST", 10, "down"), ("GAIN", 50, "up"), ("TAX", 20, "down"),
             ("NET INC.", 60, "total")]
    st_ = [(l, v, k, t) for (l, v, k), t in zip(steps[:upto], times)]
    return waterfall(MX + 60, BASE, PXM, st_, bar_w=86, gap=30, size=34, ref=(50, "EBITDA $50M", ref_t) if ref_t is not None else None,
                     ref_label_at=(MX + MW - 34, MY + 112))


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_50 = at_word(b, 0, "fifty", 0)
    t_ni = at_word(b, 0, "net", 0)
    t_60 = at_word(b, 0, "sixty", 0)
    t_how = at_word(b, 0, "how?", 0)
    mn = man([[0, st("relaxed", head=-2)], [t_50, st("point", head=-6, brow=.5)], [t_60, st("hold_up", head=-4, brow=.9)],
              [t_how, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_how + .5)
    sc = head("THIS YEAR")
    sc += T(MX + 60, MY + 170, "EBITDA", 40, INK, extra='letter-spacing="3" opacity=".75"')
    sc += write("h0", MX + 60, MY + 290, "$50M", 110, TEAL, max(t_50, hook_end), max(t_50, hook_end) + .5)
    sc += T(MX + 440, MY + 170, "NET INCOME", 40, INK, extra='letter-spacing="3" opacity=".75"')
    sc += write("h1", MX + 440, MY + 290, "$60M", 110, RED, max(t_60, hook_end + .2), max(t_60, hook_end + .2) + .5)
    sc += T(MX + MW / 2, MY + 410, "?", 80, INK, anchor="middle", family="Serif", extra=fade(hook_end + .4))
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, mn, table_extra=building())
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.15], [hook_end - .3, cam_x(PX_ + 160, .8), cam_y(790, .8), 1.1, "sine"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.0, 0, 40), "sine"]]
    over = [hook([[("EBITDA: ", False), ("$50M.", True)], [("Net income: ", False), ("$60M.", True)], [("How?", True)]],
                 at=0, d=hook_end, top=310, size=100, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_50, .3, 0, dict(pitch=196)), ("hit", t_60, .3, 0, dict(pitch=262)),
          ("hit", t_how, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [mn], cam, over), fx


def s1(b, d):
    t_imp = at_word(b, 1, "impossible.", 1)
    t_small = at_word(b, 1, "smaller.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    mn = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_imp, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_imp - .2, 0], [t_imp + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_imp - .2, tx, ty + 20, 0, .42], [t_imp + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-270" y="-110" width="540" height="220" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -20, "net income", 52, RED, anchor="middle", family="Serif")
               + T(0, 70, "&lt; EBITDA", 64, TEAL, anchor="middle", family="Serif", extra=fade(t_small - .4, .2))
               + f'<path d="M-220,44 L220,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", mn, thought, table_extra=building())
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_imp, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [mn], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_start = at_word(b, 2, "start", 2)
    t_dep = at_word(b, 2, "depreciation", 2)
    t_int = at_word(b, 2, "interest.", 2)
    t_30 = at_word(b, 2, "thirty", 2)
    mn = man([[0, st("relaxed", head=-6)], [t_start, st("point", head=-6, brow=.4)], [t_int, st("reach", head=-2)], [t_30, st("point", head=-8, brow=.6)],
              [d, st("point", head=-8, brow=.6)]])
    sc = head("EBITDA TO NET INCOME") + wf([t_start + .1, t_dep, t_int, 99, 99, 99], upto=3)
    sc += write("r0", MX + MW - 60, MY + 140, "= $30M", 56, INK, t_30 - .1, t_30 + .5, anchor="end")
    layers = set_layers(sc, mn, table_extra=building())
    cam = [[0, *two_shot(.92, 40, -40)], [d, *two_shot(1.02, 60, -50), "lin"]]
    fx = [("marker", t_start + .1, .45, 0, dict(sec=.5)), ("hit", t_dep + .1, .35, 0, dict(pitch=147)), ("hit", t_int + .1, .35, 0, dict(pitch=131)),
          ("marker", t_30 - .1, .45, 0, dict(sec=.6))]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s3(b, d):
    t_sold = at_word(b, 3, "sold", 3)
    t_build = at_word(b, 3, "building,", 3)
    t_gain = at_word(b, 3, "gain.", 3)
    mn = man([[0, st("relaxed", head=4)], [t_sold, st("reach", head=10, brow=.6)], [t_gain, st("cheer", head=-4)], [d, st("cheer", head=-6)]])
    sc = head("EBITDA TO NET INCOME") + wf([-5, -5, -5, t_gain - .1, 99, 99], upto=4)
    layers = set_layers(sc, mn, table_extra=building(t_sold + .1))
    # the camera finds the model on the table as it is sold, then rises to the gain bar landing on the screen
    cam = [[0, cam_x(HX + 120, .86), cam_y(880, .86), 1.4], [t_build, cam_x(HX + 140, .86), cam_y(870, .86), 1.46, "sine"],
           [t_gain - .2, *two_shot(.96, 60, -40), "inout"], [d, *two_shot(1.0, 70, -46), "sine"]]
    fx = [("paper", t_sold + .1, .35, 0, dict(sec=.4, crisp=.6)), ("clink", t_sold + .5, .45, 0, dict(glass=False)), ("hit", t_gain, .45, 0, dict(pitch=262))]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s4(b, d):
    t_left = at_word(b, 4, "left", 4)
    t_out = at_word(b, 4, "EBITDA,", 4)
    t_counts = at_word(b, 4, "counts", 4)
    mn = man([[0, st("relaxed", head=-4)], [t_left, st("point", head=-6, brow=.5)], [t_counts, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.6)]])
    sc = head("EBITDA TO NET INCOME") + wf([-5, -5, -5, -5, 99, 99], upto=4)
    # a bracket over the gain bar: OUT of EBITDA (struck), IN net income (ticked)
    gx = MX + 60 + 3 * (86 + 30) + 86 + 30
    sc += (f'<g {fade(t_left)}>' + T(gx, MY + 200, "in EBITDA", 36, TEAL) + '</g>'
           + f'<path d="M{gx - 6},{MY + 190} L{gx + 170},{MY + 180}" stroke="{RED}" stroke-width="7" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_out, 0], [t_out + .3, 1]])}/>')
    sc += f'<g {fade(t_counts)}>' + T(gx, MY + 270, "in net income ✓", 36, GREEN) + '</g>'
    layers = set_layers(sc, mn, table_extra=building(-5))
    cam = [[0, *board_cam(1.02, 0, 10)], [d, *board_cam(1.12, 20, 0), "lin"]]
    fx = [("marker", t_left, .4, 0, dict(sec=.5)), ("quill", t_out, .3, 0, dict(sec=.3, rate=4)), ("tap", t_counts + .2, .35, 0, dict())]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on his face beside the chart: the tax bar drops, the net income bar rises past the EBITDA line."""
    t_80 = at_word(b, 5, "eighty", 5)
    t_tax = at_word(b, 5, "twenty", 5, nth=2)
    t_ni = at_word(b, 5, "sixty", 5)
    mn = man([[0, st("relaxed", head=-6, brow=.4)], [t_80, st("point", head=-6, brow=.6)], [t_ni - .2, st("hold_up", head=-6, brow=1, mouth=1)],
              [d, st("cheer", head=-4, brow=.8, mouth=1)]])
    sc = head("EBITDA TO NET INCOME") + wf([-5, -5, -5, -5, t_tax - .1, t_ni - .1], ref_t=t_ni + .3, upto=6)
    sc += write("p0", MX + 60, MY + 140, "Before tax: $80M", 40, INK, t_80 - .1, t_80 + .6)
    layers = set_layers(sc, mn, table_extra=building(-5))
    # 4 Dec stills: in the wide two-shot he was small at the payoff; after the number lands the camera pushes in on
    # his face with the net income bar and the dashed EBITDA line above him
    cam = [[0, *two_shot(.98, 0, -30)], [t_ni + .2, *two_shot(1.04, 30, -20), "inout"],
           [d, cam_x(PX_ + 255, .8), cam_y(645, .8), .9, "inout"]]
    fx = [("marker", t_80 - .1, .45, 0, dict(sec=.6)), ("hit", t_tax, .35, 0, dict(pitch=131)), ("hit", t_ni + .1, .55, 0, dict(pitch=196)),
          ("stamp", t_ni + .4, .35, 0)]
    return shot(d, layers, [mn], cam, []), fx


def s6(b, d):
    t_without = at_word(b, 6, "building", 6)
    t_ni = at_word(b, 6, "net", 6)
    mn = man([[0, st("relaxed", head=0)], [.4, st("point", head=-6, brow=.6)], [t_ni, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 190, "No building sale:", 64, INK, t_without - .2, t_without + .6)
    sc += write("q1", MX + 60, MY + 300, "$30M before tax", 60, TEAL, t_without + .7, t_without + 1.3)
    sc += write("q2", MX + 60, MY + 410, "Net income = ?", 76, RED, t_ni - .2, t_ni + .5)
    layers = set_layers(sc, mn, table_extra=building(-5))
    cam = [[0, *board_cam(.8, -20, 130)], [d, *board_cam(1.0, 20, 100), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_without - .2, .5, 0, dict(sec=.8)), ("marker", t_ni - .2, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [mn], cam, [follow_ask(t_fol, d)]), fx


SHOTS = (s0, s1, s2, s3, s4, s5, s6)


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name=VOICE)
    b = beats(voice, HOLDS)
    shots, events = [], []
    for i, fn in enumerate(SHOTS):
        s, fx = fn(b, b["durs"][i])
        shots.append(s)
        events += [(e[0], round(e[1] + b["shot_starts"][i], 3), *e[2:]) for e in fx]
    html, total = film(shots, captions(voice, b))
    json.dump(dict(beats=b, voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    build.shots = shots
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"voice {VOICE}; total {total:.1f} s; lines wer: {[round(m['wer'], 3) for m in voice]}")
    for m in voice:
        if m["wer"]:
            print("  heard:", m["heard"])
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .8)]
    if "render" not in sys.argv:
        for p in work.glob("still-*.png"):
            p.unlink()
        pngs = C.stills(html, mids, work, "still", W, H)
        print(json.dumps(full_frame_check(pngs), indent=0))
    else:
        mp4, secs = C.render(html, total, work, SLUG, W, H, fps=30, workers=4)
        rep = sound(work, SLUG, voice, b, events)
        pngs = C.stills(html, mids, work, "still", W, H)
        rep["full_frame"] = full_frame_check(pngs)
        rep["render_seconds"] = round(secs, 1)
        json.dump(rep, open(work / "report.json", "w"), indent=1, default=str)
        m = rep["masters"]["clean"]
        print({k: m.get(k) for k in ("file", "lufs", "true_peak", "clipped_samples", "dnsmos", "wer_of_master")})
        print("full frame:", all(x["ok"] for x in rep["full_frame"]))
