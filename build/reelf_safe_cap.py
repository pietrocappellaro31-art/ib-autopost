"""
Reel, 12 Dec 2026, slot B (18:00 ET), Superday in 40s #18: an angel puts $1M into a startup on a SAFE with a $10M
valuation cap. The next round prices the startup at $20M (pre-money). Does she own 5%, or 10%? The answer most people
give (1 out of 20 = 5%) is struck out. A SAFE is cash now for shares later, at the next priced round; the cap is the
highest valuation it converts at, so here $10M, not $20M. On the standard post-money SAFE (Y Combinator's) her stake is the amount over
the post-money cap: $1M / $10M = 10% (measured just before the new round's money comes in). Her shares cost about half
what the new investors pay ($10M against $20M on about the same share count): the reward for going first.

Source (opened in the run, 12 Dec): Y Combinator, "The SAFE" (https://www.ycombinator.com/safe/): "Say you're
targeting a $1M raise and 15% ownership sold. Your post-money valuation cap is $1M / 15% = ~$6.7M", i.e. ownership =
amount / post-money cap. The startup, the angel and every amount are invented; not investment advice.

Set: the deal room (reel_film.deal_room), presenter framing in every board shot. Today's VISUAL improvement (shared with
Reel A, whose new prop is the gauge): the SAFE as a sealed ENVELOPE that tears open on 'shares later' and lets out share
certificates that fan across the board, and two PRICE TAGS on strings (SAFE $10M cap vs ROUND $20M) that swing as they
are hung; the hook's envelope and cap tag sit on the table beside her, not on the board behind the hook words.

Narrator: voice_clone.reel_voice("2026-12-12", "B") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown.

Every number worked (checked in _check()):
    Wrong answer          $1M / $20M                                = 5%
    Post-money SAFE       $1M / $10M cap                            = 10% (before the new round's money)
    Price per share       cap / round valuation = 10 / 20           = 0.5 (about half, same share count)
Close (asked, not answered): the round adds $5M at $20M pre-money: post $25M, new investors 5 / 25 = 20%; everyone
else keeps 80%: 10% x 0.8 = 8%.
Comment bonus: with a $40M cap, above the round's $20M, the cap does nothing: she converts at the round's price, about
$1M / $20M = 5%.

Hook candidates (12 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "A million in a SAFE, ten million cap. The next round says twenty million. Five percent, or ten?"   clash 5, number 5, you 1, length 4, send 5 = 20
    2. "Your friend put a million into a startup on a SAFE. How much does she own?"                          clash 3, number 3, you 3, length 4, send 4 = 17
Chosen: 1 (two amounts and a choice, the shape of #14, 21.4 s average watch; 18 spoken words; the founder and
investor family that drew #7's 9 shares).

    python3 build/reelf_safe_cap.py            stills (fast look)
    python3 build/reelf_safe_cap.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w8-safe-cap"
SERIES = "#18"
VOICE = reel_voice("2026-12-12", "B")
LINES = [
    "A million in a SAFE, ten million cap. The next round says twenty million. Five percent, or ten?",
    "Most people say five. One million out of twenty. That's wrong.",
    "A SAFE is cash now, for shares later, when the startup raises a priced round.",
    "The cap is the highest valuation it converts at. Here, ten million, not twenty.",
    "On the standard post-money SAFE, she owns one million over ten million. Ten percent.",
    "Her shares cost about half what the new investors pay. That's the reward for going first.",
    "Your turn: the round adds five million at twenty million pre-money. What does she own after? Comment below, and follow for a new interview question every day.",
]
HOLDS = {3: .2, 4: .3}

LOOK = "modern_suit_f"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
NAVY = "#33406A"


def _check():
    amt, cap, rnd = 1, 10, 20
    assert round(amt / rnd, 3) == .05 and round(amt / cap, 3) == .10
    assert cap / rnd == .5
    new, pre = 5, 20
    assert round(new / (pre + new), 3) == .2 and round(.10 * (1 - new / (pre + new)), 3) == .08    # the close
    assert round(amt / 20, 3) == .05                                                                 # the bonus
    assert len(LINES[0].split()) <= 18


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


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def man(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"sf{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=27, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"sq{_N[0]}", LOOK, PRX, pose, seed=27, steps=steps)


TABLE_LIGHT = f'<rect x="{HX - 880}" y="939" width="1860" height="420" fill="#8A6A50" opacity=".38"/>'


def set_layers(board, wm, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(.8, wm["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


def pres_layers(board, pres_layer, table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(z["table"], SET["table"][1] + TABLE_LIGHT + table_extra), pres_layer]


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)
    dx = max(-60, min(0, dx))
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


def grow_up(t, d=.45):
    return C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + d, 0, 0, 0, 0, "out"]])


def grow_down(t, d=.45):
    return C.kv(clip=[[0, 0, 0, 100, 0], [t, 0, 0, 100, 0], [t + d, 0, 0, 0, 0, "out"]])


# ------------------------------------------------------------------------------------------- the drawings

def envelope(t_open=None, label=True):
    """The SAFE: a sealed envelope ($1M) whose flap tears open at t_open."""
    w, h = 260, 160
    g = _r(0, 0, w, h, "#F3E6C4", rx=6, sw=4)
    g += f'<path d="M0,{h} L{w / 2},{h * .45} L{w},{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
    if label:
        g += T(w / 2, 118, "SAFE", 40, INK, anchor="middle", extra='letter-spacing="4"') + T(w / 2, 150, "$1M", 28, RED, anchor="middle", family="Serif")
    flap = f'<path d="M0,0 L{w / 2},{h * .5} L{w},0 Z" fill="#E8D6A8" stroke="{INK}" stroke-width="4"/>'
    if t_open is not None:
        flap = (f'<g {C.kv(translate=[[0, 0, 0, 0, 1], [t_open, 0, 0, 0, 1], [t_open + .35, 0, -36, -14, 1, "out"]], opacity=[[0, 1], [t_open + .2, 1], [t_open + .5, .0]])}>'
                + flap + '</g>')
    return g + flap


def cert(k):
    return (_r(0, 0, 120, 78, "#FBF6E8", rx=4, sw=3) + f'<rect x="7" y="7" width="106" height="64" fill="none" stroke="{MUSTARD}" stroke-width="3" rx="3"/>'
            + T(60, 46, "SHARES", 20, INK, anchor="middle", extra='letter-spacing="2"') + f'<circle cx="60" cy="60" r="7" fill="{RED}"/>')


def tag(x, y, text, val, color, t_in, sc=1.0):
    """A price tag on a string that drops in and swings to rest (rotation keyed)."""
    g = (f'<path d="M0,-60 L0,0" stroke="{INK}" stroke-width="3"/>' + f'<path d="M-90,0 L70,0 L100,45 L70,90 L-90,90 Z" fill="#FBF6E8" stroke="{INK}" stroke-width="4"/>'
         + f'<circle cx="74" cy="45" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
         + T(-8, 36, text, 26, INK, anchor="middle", extra='letter-spacing="2"') + T(-8, 78, val, 38, color, anchor="middle", family="Serif"))
    tr = [[0, x, y - 120, 0, sc], [t_in, x, y - 120, 0, sc], [t_in + .3, x, y, 14, sc, "out"], [t_in + .7, x, y, -8, sc, "inout"],
          [t_in + 1.1, x, y, 4, sc, "inout"], [t_in + 1.5, x, y, 0, sc, "inout"]]
    return f'<g {C.kv(translate=tr, opacity=[[0, 0], [t_in, 0], [t_in + .1, 1]])}>{g}</g>'


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_safe = at_word(b, 0, "SAFE,", 0)
    t_cap = at_word(b, 0, "cap.", 0)
    t_next = at_word(b, 0, "next", 0)
    t_five = at_word(b, 0, "Five", 0)
    t_ten = at_word(b, 0, "ten?", 0)
    wm = man([[0, st("hold_up", head=-2, brow=.4)], [t_safe, st("point", head=-6, brow=.5)], [t_cap, st("reach", head=-4, brow=.7)],
              [t_next, st("hold_up", head=-2, brow=.9)], [t_five, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "ten?", 0, end=True) + .3)
    sc = head("THE SAFE")
    sc += T(MX + 60, MY + 150, "SHE PUT IN", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 240, "$1M", 90, NAVY, hook_end, hook_end + .4)
    sc += T(MX + 360, MY + 150, "CAP / NEXT ROUND", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 360, MY + 240, "$10M / $20M", 72, NAVY, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "She owns 5% or 10%?", 68, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<rect x="{MX - 6}" y="{MY - 6}" width="{MW + 12}" height="{MH + 12}" fill="{NAVY}" {gone(hook_end - .1, .4)}/>'
    env = f'<g {C.kv(translate=[[0, HX - 560, 770, 0, .8], [t_safe - .25, HX - 560, 770, 0, .8], [t_safe + .2, HX - 300, 770, 0, .8, "out"]], opacity=[[0, 0], [t_safe - .25, 0], [t_safe, 1]])}>' + envelope() + '</g>'
    capt = tag(HX - 120, 640, "CAP", "$10M", RED, t_cap - .2)   # 12 Dec stills: was off the right of the hook frame
    table = f'<g {gone(hook_end + .2, .4)}>' + env + capt + '</g>'
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, cam_x(PX_ + 190, .8), cam_y(720, .8), 1.08], [hook_end - .3, cam_x(PX_ + 170, .8), cam_y(706, .8), 1.18, "lin"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$1M", True), (" in a SAFE,", False)], [("$10M", True), (" cap.", False)], [("Next round: ", False), ("$20M", True)],
                  [("She owns ", False), ("5% or 10%?", True)]], at=0, d=hook_end, top=300, size=84, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("paper", t_safe - .2, .45, 0, dict(sec=.5, crisp=.7)), ("flap", t_cap, .35, .2, dict()),
          ("hit", t_next, .3, 0, dict(pitch=262)), ("hit", t_ten, .35, 0, dict(pitch=330))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_five = at_word(b, 1, "five.", 1)
    t_out = at_word(b, 1, "twenty.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_five - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "$1M / $20M", 56, TEAL, anchor="middle", family="Serif", extra=fade(t_five - .3, .2))
               + T(0, 72, "= 5%", 64, INK, anchor="middle", family="Serif", extra=fade(t_out - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .12, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    """The envelope on the board: CASH NOW; it tears open on 'shares' and three certificates fan out: SHARES LATER."""
    t_cash = at_word(b, 2, "cash", 2)
    t_sh = at_word(b, 2, "shares", 2)
    t_pr = at_word(b, 2, "priced", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_cash - .3, st("point", head=-8, brow=.5)], [t_sh, st("hold_up", head=-6, brow=.8)],
                  [t_pr, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("WHAT A SAFE IS")
    ex, ey = MX + 60, MY + 150
    sc += f'<g {C.kv(translate=[[0, ex, ey], [d, ex, ey]], opacity=[[0, 0], [.1, 0], [.35, 1]])}>' + envelope(t_open=t_sh - .2) + '</g>'
    sc += write("c0", MX + 60, MY + 370, "Cash now", 44, INK, t_cash - .1, t_cash + .4, family="Sans")
    for k in range(3):
        tk = t_sh + k * .15
        x1, y1 = MX + 370 + k * 70, MY + 140 + k * 70
        sc += (f'<g {C.kv(opacity=[[0, 0], [tk, 0], [tk + .1, 1]], translate=[[0, ex + 70, ey + 40, 0, .6], [tk, ex + 70, ey + 40, 0, .6], [tk + .45, x1, y1, -6 + k * 6, 1, "out"]])}>'
               + cert(k) + '</g>')
    sc += write("c1", MX + 370, MY + 420, "Shares later", 44, GREEN, t_sh + .3, t_sh + .8, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.38, -60, 80)], [t_sh, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("paper", .2, .3, 0, dict(sec=.4, crisp=.6)), ("marker", t_cash - .1, .35, 0, dict(sec=.5)), ("paper", t_sh - .2, .5, 0, dict(sec=.6, crisp=.9)),
          ("flap", t_sh + .1, .35, .2, dict()), ("marker", t_sh + .3, .35, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    """Two price tags drop and swing: CAP $10M and ROUND $20M; the cap wins (ringed)."""
    t_cap = at_word(b, 3, "cap", 3)
    t_hi = at_word(b, 3, "highest", 3)
    t_ten = at_word(b, 3, "ten", 3)
    t_tw = at_word(b, 3, "twenty.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_cap, st("point", head=-8, brow=.6)], [t_ten, st("hold_up", head=-6, brow=.9, mouth=1)],
                  [d, st("point", head=-8, brow=.7)]])
    sc = head("WHICH PRICE?")
    sc += f'<path d="M{MX + 40},{MY + 120} L{MX + 640},{MY + 120}" stroke="{INK}" stroke-width="4" {fade(t_cap - .3)}/>'
    sc += tag(MX + 170, MY + 190, "ROUND", "$20M", INK, t_cap - .2, sc=1.4)
    sc += tag(MX + 480, MY + 190, "CAP", "$10M", RED, t_hi - .1, sc=1.4)   # 12 Dec stills: tags 1.4x, too small at phone size
    sc += write("w0", MX + 60, MY + 400, "Converts at the lower:", 34, INK, t_hi + .1, t_hi + .7, family="Sans")
    sc += write("w1", MX + 430, MY + 405, "$10M", 60, RED, t_ten - .1, t_ten + .3)
    sc += f'<ellipse cx="{MX + 466}" cy="{MY + 253}" rx="175" ry="92" fill="none" stroke="{GREEN}" stroke-width="7" {C.kv(dash=[[0, 0], [t_ten, 0], [t_ten + .4, 1]])}/>'
    sc += f'<path d="M{MX + 50},{MY + 225} L{MX + 300},{MY + 300}" stroke="{RED}" stroke-width="10" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_tw, 0], [t_tw + .3, 1]])}/>'
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_ten, *pcam(.46, 0, 30), "lin"], [d, *pcam(.48, 0, 20), "lin"]]
    fx = [("flap", t_cap - .2, .3, .2, dict()), ("flap", t_hi - .1, .3, .2, dict()), ("marker", t_hi + .1, .4, 0, dict(sec=.6)),
          ("hit", t_ten, .35, 0, dict(pitch=220)), ("quill", t_tw, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    """The answer: $1M / $10M = 10%, a pie with a 10% slice cut out and pulled forward; YC source in small print."""
    t_yc = at_word(b, 4, "standard", 4)
    t_over = at_word(b, 4, "over", 4)
    t_ten = at_word(b, 4, "Ten", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_yc, st("point", head=-6, brow=.6)], [t_ten, st("hold_up", head=-8, brow=1, mouth=1)],
                  [d, st("point", head=-8, brow=.7)]])
    sc = head("HER STAKE")
    sc += T(MX + 60, MY + 130, "Post-money SAFE (Y Combinator)", 28, INK, extra=f'opacity=".8" {fade(t_yc - .2)}')
    sc += write("a0", MX + 60, MY + 230, "$1M / $10M", 54, INK, t_over - .4, t_over + .3)
    sc += write("a1", MX + 60, MY + 350, "= 10%", 104, RED, t_ten - .1, t_ten + .5)
    import math
    cx, cy, r = MX + 545, MY + 260, 100   # 12 Dec stills: the pie touched "$10M"
    a36 = math.radians(36)
    x2, y2 = cx + r * math.sin(a36), cy - r * math.cos(a36)
    sc += f'<g {fade(t_over - .2, .3)}><circle cx="{cx}" cy="{cy}" r="{r}" fill="{TEAL}" stroke="{INK}" stroke-width="4"/></g>'
    sc += (f'<g {C.kv(translate=[[0, 0, 0], [t_ten, 0, 0], [t_ten + .45, 26, -26, 0, 1, "out"]], opacity=[[0, 0], [t_over - .2, 0], [t_over + .1, 1]])}>'
           f'<path d="M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f} Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="4"/></g>')
    sc += T(cx, cy + r + 44, "10% hers", 30, INK, anchor="middle", extra=fade(t_ten + .3))
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_ten, *pcam(.46, 0, 40), "inout"], [d, *pcam(.48, 0, 60), "lin"]]
    fx = [("marker", t_over - .4, .4, 0, dict(sec=.6)), ("hit", t_ten, .45, 0, dict(pitch=196)), ("paper", t_ten + .1, .3, .1, dict(sec=.3, crisp=.6))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """Price per share: two bars, SAFE half the ROUND's; then FIRST IN, the reward."""
    t_half = at_word(b, 5, "half", 5)
    t_new = at_word(b, 5, "new", 5)
    t_rew = at_word(b, 5, "reward", 5)
    t_first = at_word(b, 5, "first.", 5)
    walk = [[t_half - .1, t_half + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_half - .2, st("point", head=-8, brow=.6)], [t_new, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_rew, st("point", head=-10, brow=.9)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("PRICE PER SHARE")
    base = MY + 400
    sc += f'<path d="M{MX + 40},{base} L{MX + 460},{base}" stroke="{INK}" stroke-width="4"/>'
    sc += f'<g {grow_up(t_new, .5)}>' + _r(MX + 260, base - 240, 140, 240, NAVY, rx=3, sw=3) + '</g>'
    sc += f'<g {grow_up(t_half, .5)}>' + _r(MX + 80, base - 120, 140, 120, MUSTARD, rx=3, sw=3) + '</g>'
    sc += T(MX + 150, base - 136, "HERS", 28, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_half + .3)}')
    sc += T(MX + 330, base - 256, "NEW", 28, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_new + .3)}')
    sc += T(MX + 150, base + 40, "~half", 30, INK, anchor="middle", extra=fade(t_half + .4))
    sc += write("r0", MX + 470, MY + 220, "First in:", 44, INK, t_rew - .2, t_rew + .3, family="Sans")
    sc += write("r1", MX + 470, MY + 300, "the reward", 44, GREEN, t_first - .3, t_first + .2, family="Sans")
    layers = pres_layers(sc, pl)
    t_mid = t_half + .5
    cam = [[0, *pcam(.40, -30, 50)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_half + 1.4, *pcam(.48, -10, 60), "lin"],
           [d, *board_presenter_cam(ANC["screen"], .58, 0, 70), "lin"]]
    fx = ([("pump", t_half, .25, 0, dict(sec=.5)), ("pump", t_new, .25, 0, dict(sec=.5)), ("marker", t_rew - .2, .35, 0, dict(sec=.5)),
           ("hit", t_first, .4, 0, dict(pitch=262))] + presenter_steps(a, d, surface="carpet"))
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_adds = at_word(b, 6, "adds", 6)
    t_pre = at_word(b, 6, "pre-money.", 6)
    t_after = at_word(b, 6, "after?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_after, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 170, "Round adds $5M", 58, INK, t_adds - .2, t_adds + .6)
    sc += write("y1", MX + 60, MY + 260, "at $20M pre-money", 50, INK, t_pre - .5, t_pre + .2)
    sc += write("y2", MX + 60, MY + 380, "Her 10% becomes?", 70, RED, t_after - .3, t_after + .5)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_adds - .2, .6, 0, dict(sec=.9)), ("marker", t_pre - .5, .4, 0, dict(sec=.7)), ("marker", t_after - .3, .5, 0, dict(sec=.8)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [a], cam, [follow_ask(t_fol, d)]), fx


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
    build.b = b
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"voice {VOICE}; total {total:.1f} s; words {sum(len(l.split()) for l in LINES)}; lines wer: {[round(m['wer'], 3) for m in voice]}")
    for m in voice:
        if m["wer"]:
            print("  heard:", m["heard"])
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .5, .8)]
    if "render" not in sys.argv:
        for p in work.glob("still-*.png"):
            p.unlink()
        pngs = C.stills(html, [0.0, 1.5, 3.0] + mids, work, "still", W, H)
        print(json.dumps([x for x in full_frame_check(pngs) if not x["ok"]], indent=0))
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
