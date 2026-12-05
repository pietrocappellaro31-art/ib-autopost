"""
Reel, 5 Dec 2026 (slot A, 12:30 ET), Superday in 40s #3: two companies make the same $100 million of EBITDA; one is
worth $1 billion and the other $500 million. Why? The answer most people give (same EBITDA, same value) is struck out:
EBITDA is counted before the cash a company must spend on machines (capex). Company A spends $10 million a year and
keeps $90 million; company B's machines wear out, it spends $55 million and keeps $45 million. Half the cash, so at
the same risk and growth, half the value. A valuation question of the kind JPMorgan's investment banking internship
trains for (its programme page, opened in the run, 5 Dec 2026: "This nine-week program starts with five days of
orientation" and classroom training on "accounting fundamentals, financial modeling, valuation, and Excel"; in the
caption, linked, not in the film).

The first Reel on the NEW factory set (reel_film.factory, 5 Dec, the daily visual improvement): a working production
line behind the person (boxes travelling on a conveyor, a robot arm swinging, a flywheel turning, dust in the light
shafts) and a gantry crane that lowers B's new machine onto the floor as capex is said (reel_film.factory_load).

Narrator: voice_clone.reel_voice("2026-12-05", "A") = HEART (the EMMA vs HEART test, 4 Dec to 3 Jan). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py). Both companies and every amount are invented (an example, not advice).
Simplified as labelled in the caption: cash = EBITDA - capex (before tax and working capital); both valued at the same
multiple of that cash (same risk and growth).

Every number worked (checked in _check()):
    EBITDA, both                     $100M
    A: capex $10M                    100 - 10 = $90M of cash
    B: capex $55M                    100 - 55 = $45M of cash = half of A's (45 / 90 = 0.5)
    A worth $1B (10x EBITDA)         1,000 / 90 = 11.1x its cash
    B at the same multiple of cash   45 x 1,000 / 90 = $500M (5x EBITDA)
Close (asked, not answered): B spends $30M: cash 70, worth 70 x 1,000 / 90 = $777.8M (about $778M).
Comment bonus: B's EV / EBITDA multiple: 500 / 100 = 5x (A's 10x).

Hook candidates (5 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Same $100M EBITDA. One is worth $1B, the other $500M. Why?"       clash 5, number 5, you 2, length 4, send 5 = 21
    2. "Why would you pay twice as much for the same EBITDA?"             clash 4, number 1, you 4, length 5, send 4 = 18
    3. "Two factories, same EBITDA. One is a trap."                      clash 4, number 0, you 1, length 5, send 3 = 13
Chosen: 1 (performance.md, 4 Dec 23:05 UTC: the Reels that broke out all open on dollar amounts and an interview
question; plain percentage puzzles stalled).

    python3 build/reelf_capex_value.py            stills (fast look)
    python3 build/reelf_capex_value.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, factory, factory_load,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w6-capex-value"
SERIES = "#3"
VOICE = reel_voice("2026-12-05", "A")
LINES = [
    "Same EBITDA: a hundred million dollars. One company is worth a billion, the other five hundred million. Why?",
    "Most people say they're worth the same. That's wrong.",
    "EBITDA comes before the cash spent on machines. That's capex.",
    "Company one spends ten million. Ninety million of cash is left.",
    "Company two wears out its machines. It spends fifty five million. Forty five is left.",
    "Half the cash, so at the same risk and growth, half the value.",
    "Your turn: if company two spent thirty million, what's it worth? Comment below, and follow for a new interview question "
    "every day.",
]
HOLDS = {5: .4}

LOOK = "modern_grey"
HX = 1000
SET, ANC = factory(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where he stands
PXM = 2.3                         # board units per $1M: $100M = 230 (5 Dec stills: the worth labels hit the header at 2.8)
BASE = MY + 400
AX, BX, BW = MX + 150, MX + 480, 170


def _check():
    ebitda, ca, cb, va = 100, 10, 55, 1000
    a, b_ = ebitda - ca, ebitda - cb
    assert (a, b_) == (90, 45) and b_ / a == .5
    vb = b_ * va / a
    assert vb == 500 and va / ebitda == 10 and vb / ebitda == 5
    assert abs(va / a - 11.11) < .01
    assert abs((ebitda - 30) * va / a - 777.78) < .01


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


def set_layers(board, man, thought="", bench_extra="", board_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board + board_extra), lay(z["floor"], SET["floor"][1]),
            lay(z["line"], SET["line"][1]), lay(.8, man["svg"]), lay(.82, thought), lay(z["bench"], SET["bench"][1] + bench_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def man(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"fm{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=9, scale=1.0)


def board_cam(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .40, 3)


def two_shot(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx, .5), cam_y(MY + MH / 2 + 170 + dy, .5), round(zoom * .52, 3)


def machine():
    """B's new machine on the crane: a steel crate with a gauge and a NEW MACHINE stencil, top-centre at (0, 0)."""
    return (_r(-120, 0, 240, 170, "#6E7782", rx=6, sw=4) + _r(-100, 20, 90, 60, "#2A2F3A", rx=4, sw=3)
            + f'<circle cx="60" cy="50" r="28" fill="#F4EFE6" stroke="{INK}" stroke-width="4"/>'
            + f'<path d="M60,50 L76,36" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
            + T(0, 140, "NEW MACHINE", 26, MUSTARD, anchor="middle", extra='letter-spacing="2"'))


def bars(show, cut_a=None, cut_b=None, vals_at=None, worth_at=None):
    """The two companies side by side on the ops board: each a $100M EBITDA bar; at cut_a / cut_b the capex slice
    turns red and is lifted off the top (it flies to the side), leaving the cash bar; vals_at writes the cash left,
    worth_at the value over each bar. Times in shot seconds (negative: already done)."""
    out = f'<path d="M{MX + 70},{BASE} L{MX + MW - 70},{BASE}" stroke="{INK}" stroke-width="4"/>'
    for x, name, capex, cut in ((AX, "CO. 1", 10, cut_a), (BX, "CO. 2", 55, cut_b)):
        keep = 100 - capex
        ytop, ycut = BASE - 100 * PXM, BASE - keep * PXM
        grow = C.kv(clip=[[0, 100, 0, 0, 0], [show, 100, 0, 0, 0], [show + .5, 0, 0, 0, 0, "out"]])
        out += f'<g {grow}>' + _r(x, ycut, BW, keep * PXM, TEAL, rx=3, sw=3)
        if cut is None:
            out += _r(x, ytop, BW, capex * PXM, TEAL, rx=3, sw=3) + '</g>'
        else:
            out += '</g>'
            fly = C.kv(translate=[[0, 0, 0], [cut + .35, 0, 0], [cut + .95, 230, -60, 6, "inout"]],
                       opacity=[[0, 1], [cut + .9, 1], [cut + 1.3, 0]])
            red = C.kv(opacity=[[0, 0], [cut, 0], [cut + .15, 1]])
            out += (f'<g {grow}><g {fly}>' + _r(x, ytop, BW, capex * PXM, TEAL, rx=3, sw=3)
                    + f'<g {red}>' + _r(x, ytop, BW, capex * PXM, RED, rx=3, sw=3)
                    + T(x + BW / 2, ytop + capex * PXM / 2 + 14, f"-{capex}", 40, "#fff", anchor="middle", family="Serif") + '</g></g></g>')
            out += f'<path d="M{x - 14},{ycut} L{x + BW + 14},{ycut}" stroke="{RED}" stroke-width="4" stroke-dasharray="10 7" {fade(cut + .2)}/>'
        out += T(x + BW / 2, BASE + 40, name, 30, INK, anchor="middle", extra=f'letter-spacing="3" {fade(show)}')
        out += T(x + BW + 16, ytop + 30, "100", 30, INK, extra=f'opacity=".6" {fade(show + .3)}' if cut is None else f'{C.kv(opacity=[[0, 0], [show + .3, 0], [show + .5, .6], [cut, .6], [cut + .3, 0]])}')
        if vals_at is not None and cut is not None:
            out += T(x + BW / 2, ycut + 64, f"${keep}M", 54, "#fff", anchor="middle", family="Serif", extra=fade(cut + 1.0))
    if worth_at is not None:
        for x, worth, col in ((AX, "$1B", GREEN), (BX, "$500M", RED)):
            out += write(f"w{x}", x + BW / 2, BASE - 100 * PXM - 26, worth, 64, col, worth_at, worth_at + .5, anchor="middle")
    return out


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_100 = at_word(b, 0, "hundred", 0)
    t_one = at_word(b, 0, "billion,", 0)
    t_500 = at_word(b, 0, "five", 0)
    t_why = at_word(b, 0, "why?", 0)
    mn = man([[0, st("relaxed", head=-2)], [t_100, st("point", head=-6, brow=.5)], [t_one, st("hold_up", head=-4, brow=.8)],
              [t_why, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_one - .3)
    sc = head("SAME EBITDA")
    sc += T(AX + BW / 2, MY + 150, "CO. 1", 38, INK, anchor="middle", extra='letter-spacing="3"')
    sc += T(BX + BW / 2, MY + 150, "CO. 2", 38, INK, anchor="middle", extra='letter-spacing="3"')
    sc += T(AX + BW / 2, MY + 230, "EBITDA $100M", 34, TEAL, anchor="middle", extra=fade(hook_end))
    sc += T(BX + BW / 2, MY + 230, "EBITDA $100M", 34, TEAL, anchor="middle", extra=fade(hook_end + .1))
    sc += write("h0", AX + BW / 2, MY + 350, "$1B", 110, GREEN, max(t_one, hook_end), max(t_one, hook_end) + .5, anchor="middle")
    sc += write("h1", BX + BW / 2, MY + 350, "$500M", 110, RED, max(t_500, hook_end + .2), max(t_500, hook_end + .2) + .5, anchor="middle")
    sc += T(MX + MW / 2, MY + 440, "why?", 56, INK, anchor="middle", family="Serif", extra=fade(max(t_why, hook_end + .5)))
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, mn)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.15], [hook_end - .3, cam_x(PX_ + 160, .8), cam_y(790, .8), 1.1, "sine"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.0, 0, 40), "sine"]]
    over = [hook([[("Same EBITDA.", False)], [("One: ", False), ("$1B.", True)],
                  [("One: ", False), ("$500M.", True)], [("Why?", True)]], at=0, d=hook_end, top=300, size=92, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_100, .3, 0, dict(pitch=196)), ("hit", t_one, .3, 0, dict(pitch=262)),
          ("hit", t_why, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [mn], cam, over), fx


def s1(b, d):
    t_same = at_word(b, 1, "worth", 1)
    t_value = at_word(b, 1, "same.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    mn = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_same, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_same - .2, 0], [t_same + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_same - .2, tx, ty + 20, 0, .42], [t_same + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-270" y="-110" width="540" height="220" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -20, "same EBITDA", 52, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "= same value", 56, INK, anchor="middle", family="Serif", extra=fade(t_value - .4, .2))
               + f'<path d="M-220,44 L220,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", mn, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_same, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [mn], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    """The crane lowers a new machine as 'machines' is said: capex, seen."""
    t_before = at_word(b, 2, "before", 2)
    t_mach = at_word(b, 2, "machines.", 2)
    t_capex = at_word(b, 2, "capex.", 2)
    mn = man([[0, st("relaxed", head=-6)], [t_before, st("point", head=-6, brow=.4)], [t_mach, st("reach", head=-10, brow=.7)],
              [t_capex, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.6)]])
    sc = head("EBITDA LEAVES OUT")
    sc += write("c0", MX + 60, MY + 190, "EBITDA", 80, TEAL, .1, .6)
    sc += write("c1", MX + 60, MY + 300, "= before machines", 60, INK, t_before, t_before + .8)
    sc += write("c2", MX + 60, MY + 420, "capex", 96, RED, t_capex - .1, t_capex + .5)
    load = factory_load(t_mach - .9, t_mach + .4, machine(), x=360, y_top=-260, y_land=620)
    layers = set_layers(sc, mn, board_extra=load)
    # the camera starts on the crane bringing the machine down, then settles on the board as capex is written
    cam = [[0, cam_x(520, .5), cam_y(470, .5), .5], [t_mach + .3, cam_x(560, .5), cam_y(520, .5), .52, "inout"],
           [t_capex, *board_cam(.92, -20, 40), "inout"], [d, *board_cam(.98, -10, 30), "sine"]]
    fx = [("marker", .1, .4, 0, dict(sec=.5)), ("marker", t_before, .4, 0, dict(sec=.8)), ("clink", t_mach + .35, .5, 0, dict(glass=False)),
          ("hit", t_mach + .4, .4, 0, dict(pitch=98)), ("marker", t_capex - .1, .45, 0, dict(sec=.6))]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s3(b, d):
    t_ten = at_word(b, 3, "ten", 3)
    t_90 = at_word(b, 3, "ninety", 3)
    mn = man([[0, st("relaxed", head=-4)], [t_ten, st("point", head=-6, brow=.5)], [t_90, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.6)]])
    sc = head("CASH LEFT AFTER CAPEX") + bars(.05, cut_a=t_ten, vals_at=True)
    layers = set_layers(sc, mn)
    cam = [[0, *two_shot(.92, 40, -40)], [d, *two_shot(1.02, 60, -50), "lin"]]
    fx = [("marker", .05, .4, 0, dict(sec=.5)), ("hit", t_ten + .1, .35, 0, dict(pitch=147)), ("paper", t_ten + .4, .4, 0, dict(sec=.5, crisp=.6)),
          ("clink", t_90 + .1, .45, 0, dict(glass=False))]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s4(b, d):
    t_wear = at_word(b, 4, "wears", 4)
    t_55 = at_word(b, 4, "fifty", 4)
    t_45 = at_word(b, 4, "forty", 4)
    mn = man([[0, st("relaxed", head=-4)], [t_wear, st("concern", head=6, brow=.8)], [t_55, st("point", head=-6, brow=.6)], [t_45, st("shrug", head=-2, brow=.9)],
              [d, st("shrug", head=-4, brow=.8)]])
    sc = head("CASH LEFT AFTER CAPEX") + bars(-5, cut_a=-5, cut_b=t_55, vals_at=True)
    layers = set_layers(sc, mn)
    cam = [[0, *board_cam(1.0, 40, 20)], [d, *board_cam(1.12, 120, 10), "lin"]]
    fx = [("hit", t_55 + .1, .4, 0, dict(pitch=131)), ("paper", t_55 + .4, .4, 0, dict(sec=.5, crisp=.6)), ("tap", t_45 + .2, .35, 0, dict())]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on his face under the board: half the cash, half the value; $1B over A, $500M over B."""
    t_half = at_word(b, 5, "half", 5)
    t_value = at_word(b, 5, "value.", 5)
    mn = man([[0, st("relaxed", head=-6, brow=.4)], [t_half, st("point", head=-6, brow=.6)], [t_value - .2, st("hold_up", head=-6, brow=1, mouth=1)],
              [d, st("cheer", head=-4, brow=.8, mouth=1)]])
    sc = head("HALF THE CASH, HALF THE VALUE") + bars(-5, cut_a=-5, cut_b=-5, vals_at=True, worth_at=t_value - .3)
    layers = set_layers(sc, mn)
    cam = [[0, *two_shot(.98, 0, -30)], [t_value, *two_shot(1.04, 30, -20), "inout"],
           [d, cam_x(PX_ + 255, .8), cam_y(645, .8), .9, "inout"]]
    fx = [("marker", t_half, .4, 0, dict(sec=.5)), ("hit", t_value, .55, 0, dict(pitch=196)), ("stamp", t_value + .3, .35, 0)]
    return shot(d, layers, [mn], cam, []), fx


def s6(b, d):
    t_thirty = at_word(b, 6, "thirty", 6)
    t_worth = at_word(b, 6, "worth?", 6)
    mn = man([[0, st("relaxed", head=0)], [.4, st("point", head=-6, brow=.6)], [t_worth, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 190, "Co. 2 capex: $30M", 68, INK, t_thirty - .3, t_thirty + .6)
    sc += write("q1", MX + 60, MY + 300, "Co. 1 = $1B", 60, GREEN, t_thirty + .7, t_thirty + 1.2)
    sc += write("q2", MX + 60, MY + 410, "Co. 2 worth = ?", 76, RED, t_worth - .3, t_worth + .4)
    layers = set_layers(sc, mn)
    cam = [[0, *board_cam(.8, -20, 130)], [d, *board_cam(1.0, 20, 100), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_thirty - .3, .5, 0, dict(sec=.8)), ("marker", t_worth - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .5, .8)]
    if "render" not in sys.argv:
        for p in work.glob("still-*.png"):
            p.unlink()
        pngs = C.stills(html, [0.0] + mids, work, "still", W, H)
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
