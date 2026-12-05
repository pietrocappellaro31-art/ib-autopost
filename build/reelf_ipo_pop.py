"""
Reel, 30 Nov 2026 (slot B, 18:00 ET): a superday question. A company sells 10 million shares in its IPO at $20; by
the close of the first day they trade at $30. Did the company win? The answer most people give (yes, the stock is up
50%, so the company made money) is struck out: the company only ever receives the IPO price, $200 million; the same
shares were worth $300 million at the close, so $100 million was "left on the table" (the standard term for
first-day underpricing) and went to the first buyers. The first Reel on the new deal room set (reel_film.deal_room,
30 Nov: a glass wall on a night skyline, a big wall screen the numbers are drawn on, a long table).

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). The company, the banker and every amount are
invented (an example, not advice, no real IPO); bank fees are left out (labelled in the caption).

Every number worked (checked in _check()):
    Shares sold in the IPO: 10,000,000 at $20: the company receives 10,000,000 x 20 = $200,000,000 (before fees)
    First-day close: $30, up (30 - 20) / 20 = 50%
    The same shares at the close: 10,000,000 x 30 = $300,000,000
    Left on the table: 300m - 200m = $100,000,000 ($10 a share, to whoever bought at $20)
    Wrong answer: "up 50%, so the company made money" (the company's cash does not change after the IPO)
Close (asked, not answered): priced at $25: 10,000,000 x 25 = $250m, $50m more for the company.
Comment bonus: it closes at $15 instead: the company still has its $200m; the first buyers are down $5 a share,
    $50m on paper.

Hook candidates (30 Nov, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "IPO at $20. Closes at $30. Did the company win?"                clash 5, number 5, you 2, length 5, send 5 = 22
    2. "The stock popped 50% and the company lost $100 million."       gives the answer in 2 s (the standard forbids)
    3. "Superday question: a 50% IPO pop, good or bad?"                 clash 4, number 3, you 2, length 4, send 4 = 17
    4. "Your IPO jumps 50% on day one. Celebrate?"                      clash 4, number 4, you 4, length 5, send 4 = 21
    5. "Who got the $100 million?"                                       clash 3, number 5, you 1, length 5, send 3 = 17
Chosen: 1 on screen, said after "Superday question" (the 27 Nov depreciation Reel opened on a superday question and
broke out; the 29 Nov reading: breakouts open on a dollar amount).

    python3 build/reelf_ipo_pop.py            stills (fast look)
    python3 build/reelf_ipo_pop.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-ipo-pop"
LINES = [
    "Superday question. A company sells ten million shares in its IPO at twenty dollars. "
    "By the close, they trade at thirty. Did the company win?",
    "Most people say yes. The stock is up fifty percent, so the company made money. That's wrong.",
    "The company only gets the IPO price. Ten million times twenty is two hundred million dollars.",
    "But by the close, those same shares were worth thirty dollars each. That's three hundred million.",
    "So the company left one hundred million dollars on the table. It went to the first buyers.",
    "A big jump on day one can mean the shares were priced too low.",
    "Your turn: if it had priced at twenty five, how much more would the company have raised? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {4: .4}

LOOK = "modern_navy"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
BLUE = "#2E5E8C"


def _check():
    n = 10_000_000
    assert n * 20 == 200_000_000 and n * 30 == 300_000_000
    assert n * 30 - n * 20 == 100_000_000 and (30 - 20) / 20 == .5
    assert n * 25 == 250_000_000 and n * 25 - n * 20 == 50_000_000
    assert (20 - 15) * n == 50_000_000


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


def head(text, t=None):
    return (f'<rect x="{MX}" y="{MY}" width="{MW}" height="70" fill="{INK}"/>'
            + T(MX + 34, MY + 48, text, 32, "#F7F5F2", extra='letter-spacing="4"' + (f' {fade(t)}' if t is not None else ""))
            + f'<rect x="{MX + MW - 120}" y="{MY + 22}" width="86" height="26" rx="13" fill="{RED}"/>'
            + T(MX + MW - 77, MY + 42, "LIVE", 18, "#fff", anchor="middle"))


# the price chart: x from IPO open to the close, $15 to $33 on y
CX0, CX1, CY0, CY1 = MX + 90, MX + MW - 60, MY + 410, MY + 120


def py(v):
    return CY0 - (v - 15) / 18 * (CY0 - CY1)


PATH = [(0, 20), (.08, 22.5), (.16, 21.8), (.26, 25.2), (.38, 24.6), (.5, 27.3), (.62, 26.4), (.74, 28.9), (.86, 28.2), (1, 30)]


def chart(t0=None, t1=None, labels=True, gap=None):
    pts = " ".join(f"{CX0 + f * (CX1 - CX0):.0f},{py(v):.0f}" for f, v in PATH)
    anim = C.kv(dash=[[0, 0], [t0, 0], [t1, 1, "lin"]]) if t0 is not None else ""
    s = f'<path d="M{CX0},{CY0} L{CX1},{CY0}" stroke="{INK}" stroke-width="3"/>'
    s += f'<path d="M{CX0},{py(20)} L{CX1},{py(20)}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="10 9" opacity=".5"/>'
    s += f'<polyline points="{pts}" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" {anim}/>'
    if labels:
        s += T(CX0 - 14, py(20) + 12, "$20", 34, INK, anchor="end", family="Serif")
        s += T(CX0, CY0 + 40, "IPO", 26, INK, extra='letter-spacing="2" opacity=".7"')
        s += T(CX1, CY0 + 40, "CLOSE", 26, INK, anchor="end", extra='letter-spacing="2" opacity=".7"')
        lab = T(CX1 - 10, py(30) - 22, "$30", 52, GREEN, anchor="end", family="Serif")
        s += f'<g {fade(t1)}>{lab}</g>' if t1 is not None else lab
    if gap is not None:
        s += (f'<g {fade(gap)}><path d="M{CX1 + 22},{py(20)} L{CX1 + 22},{py(30)}" stroke="{RED}" stroke-width="7"/>'
              f'<path d="M{CX1 + 8},{py(20)} L{CX1 + 36},{py(20)} M{CX1 + 8},{py(30)} L{CX1 + 36},{py(30)}" stroke="{RED}" stroke-width="7"/></g>')
    return s


def set_layers(screen, banker, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + screen), lay(z["floor"], SET["floor"][1]),
            lay(z["chairs"], SET["chairs"][1]), lay(.8, banker["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def banker(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"bk{_N[0]}", LOOK, pos=[[0, HX - 330, 1060]], pose_keys=p, dir=1, walk=False, seed=8, scale=1.0)


def screen_cam(zoom, dx=0, dy=0):
    """30 Nov stills: at .56 the 800 px screen overflowed both sides; at .40 x zoom it fills about 840 screen px, centred
    45 px left of the frame centre so it clears the button column."""
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .40, 3)


def bar(v, t=None, fill=BLUE, y=None, label=None):
    """Money bars on the screen: $100m = 200 px."""
    y = y or MY + 330
    r = _r(MX + 60, y, v * 2, 60, fill, rx=6, sw=3)
    if label:
        r += T(MX + 74 + v * 2, y + 44, label, 40, fill if fill != BLUE else INK, family="Serif")
    if t is None:
        return r
    return f'<g {C.kv(clip=[[0, 0, 100, 0, 0], [t, 0, 100, 0, 0], [t + .5, 0, 0, 0, 0, "out"]])}>{r}</g>'


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_ten = at_word(b, 0, "ten", 0)
    t_twenty = at_word(b, 0, "twenty", 0)
    t_close = at_word(b, 0, "close,", 0)
    t_thirty = at_word(b, 0, "thirty.", 0)
    t_win = at_word(b, 0, "win?", 0)
    bk = banker([[0, st("relaxed", head=-2)], [t_twenty, st("point", head=-6, brow=.5)], [t_thirty + .3, st("cheer", head=-4)],
                 [t_win, st("concern", head=6)], [d, st("concern", head=8)]])
    hook_end = max(2.8, t_ten - .2)
    sc = head("IPO DAY")
    sc += f'<g {fade(hook_end)}>' + T(MX + MW - 40, MY + 130, "10M shares", 34, INK, anchor="end", extra='opacity=".75"') + '</g>'
    sc += chart(max(t_close - .2, hook_end + .2), t_thirty + .2)
    sc += T(CX0 + 30, py(20) - 24, "$20", 40, INK, family="Serif", extra=fade(max(t_twenty, hook_end)))
    # 30 Nov stills: white hook text on the white screen did not read; the screen is on standby (dark) under the hook
    sc += (f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/>'
           + T(MX + MW / 2 - 150, MY + MH - 60, "IPO DAY", 44, "#8C97B8", anchor="middle", extra='letter-spacing="8"') + '</g>')
    layers = set_layers(sc, bk)
    cam = [[0, cam_x(HX - 240, .8), cam_y(760, .8), 1.6], [hook_end - .4, cam_x(HX - 230, .8), cam_y(745, .8), 1.5, "sine"],   # 30 Nov stills: his face below the hook band
           [hook_end + .5, *screen_cam(.9, 0, 40), "inout"], [d, *screen_cam(1.08, 0, 20), "sine"]]   # 5 Dec: the trial's longer first line read static at 8 s
    over = [hook([[("IPO at ", False), ("$20.", True)], [("Closes at ", False), ("$30.", True)], [("Did the company win?", False)]],
                 at=0, d=hook_end, top=230, size=104)]
    fx = [("tap", .15, .3, 0, dict()), ("hit", t_ten, .3, 0, dict(pitch=196)), ("marker", max(t_close - .2, hook_end + .2), .4, 0, dict(sec=1.0)),
          ("clink", t_thirty + .2, .45, 0, dict(glass=False)), ("hit", t_win, .35, 0, dict(pitch=330))]
    return shot(d, layers, [bk], cam, over), fx


def s1(b, d):
    t_yes = at_word(b, 1, "yes.", 1)
    t_fifty = at_word(b, 1, "fifty", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    bk = banker([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_yes, st("shrug", mouth=1, brow=.8)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = HX - 330 + 40, 560
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_yes - .2, 0], [t_yes + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_yes - .2, tx, ty + 20, 0, .42], [t_yes + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "+50%", 70, GREEN, anchor="middle", family="Serif", extra=fade(t_fifty - .1, .2))
               + T(0, 70, "the company won", 44, INK, anchor="middle", family="Serif")
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers(head("IPO DAY") + chart(), bk, thought)
    cam = [[0, cam_x(HX - 300, .8), cam_y(680, .8), 1.5], [d, cam_x(HX - 296, .8), cam_y(672, .8), 1.6, "sine"]]
    fx = [("paper", t_yes, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [bk], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_only = at_word(b, 2, "only", 2)
    t_ten = at_word(b, 2, "ten", 2)
    t_twenty = at_word(b, 2, "twenty", 2)
    t_200 = at_word(b, 2, "hundred", 2)
    bk = banker([[0, st("relaxed", head=-8)], [d, st("relaxed", head=-10)]])
    sc = head("THE COMPANY GETS")
    sc += write("a0", MX + 60, MY + 170, "the IPO price", 50, INK, t_only, t_only + .7)
    sc += write("a1", MX + 60, MY + 260, "10M × $20", 66, INK, t_ten, t_twenty + .4)
    sc += bar(100, t_200 - .2, BLUE, label="$200M")
    # cash slid across the table to the company's side: three bundles
    cash = "".join(f'<g {C.kv(translate=[[0, 560, 0], [t_200 - .3 + k * .12, 560, 0], [t_200 + .2 + k * .12, 0, 0, "out"]])}>'
                   + _r(HX - 120 + k * 70, 872 - k * 6, 120, 30, "#7DBF8A", rx=4, sw=2.6, extra='') + '</g>' for k in range(3))
    layers = set_layers(sc, bk, table_extra=cash)
    cam = [[0, *screen_cam(.9, 0, 30)], [d, *screen_cam(1.12, 10, 10), "lin"]]   # 30 Nov: first render static at 15 and 19 s; a steady push
    fx = [("marker", t_only, .45, 0, dict(sec=.7)), ("marker", t_ten, .45, 0, dict(sec=.9)), ("clink", t_200, .5, 0, dict(glass=False))]
    return shot(d, layers, [bk], cam, [], shake=.15), fx


def s3(b, d):
    t_close = at_word(b, 3, "close,", 3)
    t_thirty = at_word(b, 3, "each.", 3)   # 30 Nov: "worth thirty" was heard "$30" in the master; the line says "thirty dollars each"
    t_three = at_word(b, 3, "three", 3)
    bk = banker([[0, st("relaxed", head=-4)], [t_thirty, st("point", head=-8, brow=.6)], [d, st("point", head=-10, brow=.6)]])
    sc = head("AT THE CLOSE")
    sc += T(MX + 60, MY + 170, "the same shares", 50, INK, family="Serif", extra=fade(t_close - .3))
    sc += write("b1", MX + 60, MY + 260, "10M × $30", 66, INK, t_close, t_thirty + .4)
    sc += bar(100, None, BLUE, y=MY + 330)
    sc += (f'<g {C.kv(clip=[[0, 0, 100, 0, 0], [t_three - .1, 0, 100, 0, 0], [t_three + .6, 0, 0, 0, 0, "out"]])}>'
           + _r(MX + 60, MY + 330, 300, 60, "none", rx=6, sw=0) + _r(MX + 260, MY + 330, 100 * 2, 60, GREEN, rx=6, sw=3) + '</g>')
    sc += T(MX + 474, MY + 374, "$300M", 40, GREEN, family="Serif", extra=fade(t_three + .4))
    layers = set_layers(sc, bk)
    cam = [[0, *screen_cam(1.1, 10, 10)], [d, *screen_cam(.9, 0, 40), "lin"]]   # 30 Nov: static at 24 s; a steady pull back
    fx = [("marker", t_close, .45, 0, dict(sec=.9)), ("hit", t_three, .45, 0, dict(pitch=262))]
    return shot(d, layers, [bk], cam, [], shake=.15), fx


def s4(b, d):
    t_left = at_word(b, 4, "left", 4)
    t_table = at_word(b, 4, "table.", 4)
    t_first = at_word(b, 4, "first", 4)
    bk = banker([[0, st("relaxed", head=-4)], [t_left, st("concern", head=-6, brow=.8)], [t_first, st("reach", head=4)], [d, st("reach", head=6)]])
    sc = head("LEFT ON THE TABLE")
    sc += T(MX + 60, MY + 190, "$300M", 54, GREEN, family="Serif") + T(MX + 250, MY + 190, "-  $200M", 54, BLUE, family="Serif")
    sc += bar(100, None, BLUE, y=MY + 330) + _r(MX + 260, MY + 330, 200, 60, "#E9E4DA", rx=6, sw=3, extra='stroke-dasharray="9 7"')
    sc += f'<g {C.kv(clip=[[0, 0, 100, 0, 0], [t_left, 0, 100, 0, 0], [t_left + .5, 0, 0, 0, 0, "out"]])}>' + _r(MX + 260, MY + 330, 200, 60, RED, rx=6, sw=3) + '</g>'
    sc += T(MX + 360, MY + 374, "$100M", 40, "#fff", anchor="middle", family="Serif", extra=fade(t_left + .4))
    sc += T(MX + 60, MY + 290, "= $10 a share", 44, RED, family="Serif", extra=fade(t_table))
    # bundles left lying on the table, then slid away to the right (the first buyers)
    cash = "".join(f'<g {C.kv(opacity=[[0, 0], [t_left + k * .1, 0], [t_left + .15 + k * .1, 1]], translate=[[0, 0, 0], [t_first, 0, 0], [t_first + .8 + k * .1, 1100, 0, "in"]])}>'
                   + _r(HX - 260 + k * 80, 872 - (k % 2) * 8, 120, 30, "#7DBF8A", rx=4, sw=2.6) + '</g>' for k in range(5))
    layers = set_layers(sc, bk, table_extra=cash)
    cam = [[0, *screen_cam(1.0, 0, 30)], [t_table, *screen_cam(.82, 0, 150), "inout"], [d, *screen_cam(.78, 0, 170), "sine"]]
    fx = [("stamp", t_left, .45, 0), ("clink", t_table, .5, 0, dict(glass=False)), ("paper", t_first, .35, 0, dict(sec=.8, crisp=.5))]
    return shot(d, layers, [bk], cam, [], shake=.15), fx


def s5(b, d):
    t_pop = at_word(b, 5, "jump", 5)   # 30 Nov: "first day pop" was heard "first day part" in the master
    t_low = at_word(b, 5, "low.", 5)
    bk = banker([[0, st("relaxed", head=-2)], [t_pop, st("point", head=-6, brow=.6)], [d, st("relaxed", head=-8, mouth=1, brow=.6)]])
    sc = head("WHAT IT MEANS") + chart(labels=True, gap=t_pop)
    sc += T(CX1 - 70, (py(20) + py(30)) / 2 + 16, "pop", 46, RED, anchor="end", family="Serif", extra=fade(t_pop + .1))
    sc += write("c0", CX0 - 30, MY + 140, "priced too low?", 50, RED, t_low - .7, t_low + .1)
    layers = set_layers(sc, bk)
    cam = [[0, *screen_cam(.84, -20, 40)], [d, *screen_cam(1.1, 20, 10), "lin"]]
    fx = [("hit", t_pop, .4, 0, dict(pitch=196)), ("marker", t_low - .7, .45, 0, dict(sec=.8))]
    return shot(d, layers, [bk], cam, []), fx


def s6(b, d):
    t_priced = at_word(b, 6, "priced", 6)
    t_more = at_word(b, 6, "more", 6)
    bk = banker([[0, st("relaxed", head=0)], [.5, st("point", head=-6, brow=.6)], [t_more, st("point", head=-2, brow=.8)], [d, st("point", head=-8, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 180, "Priced at $25?", 74, INK, .5, max(1.3, t_priced + .6))
    sc += write("q1", MX + 60, MY + 300, "10M shares", 54, INK, max(1.4, t_priced + .7), max(2.0, t_priced + 1.2))
    sc += write("q2", MX + 60, MY + 410, "Raised: + $ ?", 74, RED, t_more - .2, t_more + .5)
    layers = set_layers(sc, bk)
    # the screen held high so the question sits well above the follow ask
    cam = [[0, *screen_cam(.8, -20, 130)], [d, *screen_cam(1.06, 20, 90), "lin"]]   # 30 Nov: static at 41 and 42 s; one steady push to the end
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("paper", .1, .3, .1, dict(sec=.6, crisp=.4)), ("marker", .5, .5, 0, dict(sec=1.0)), ("marker", t_more - .2, .5, 0, dict(sec=.7)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [bk], cam, [follow_ask(t_fol, d)]), fx


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work)
    b = beats(voice, HOLDS)
    shots, events = [], []
    for i, fn in enumerate((s0, s1, s2, s3, s4, s5, s6)):
        s, fx = fn(b, b["durs"][i])
        shots.append(s)
        events += [(e[0], round(e[1] + b["shot_starts"][i], 3), *e[2:]) for e in fx]
    html, total = film(shots, captions(voice, b))
    json.dump(dict(beats=b, voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"total {total:.1f} s; lines wer: {[round(m['wer'], 3) for m in voice]}")
    for m in voice:
        if m["wer"]:
            print("  heard:", m["heard"])
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .8)]
    if "render" not in sys.argv:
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
