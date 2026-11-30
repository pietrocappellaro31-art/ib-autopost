"""
Reel, 30 Nov 2026 (slot A, 12:30 ET, Cyber Monday): a $200 coat is 50% off, with an extra 20% off at checkout. What
does she pay? The answer most people give (add them: 70% off, $60) is struck out; the extra 20% comes off the $100
that is left, not the $200, so she pays $80: 60% off, not 70%. On the home desk set (reel_film.home_desk, 28 Nov):
her monitor shows the checkout, the price bar halves and then loses a fifth of what is left as it is said.

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). The shopper, the coat and the prices are invented
(an example, not advice); no shop or brand is named.

Every number worked (checked in _check()):
    Start: $200
    50% off: 200 x 0.50 = $100 left
    Extra 20% off what is left: 100 x 0.20 = $20 off; she pays 100 - 20 = $80
    Total discount: 200 - 80 = $120 = 60% of $200 (1 - 0.5 x 0.8 = 0.6)
    Wrong answer: 50% + 20% = 70% off: 200 x 0.30 = $60 (she pays $20 more than that)
    The ghost the picture shows: 20% of the original $200 would be $40; of $100 it is $20
    Why it is always less than the sum (two discounts a and b): 1 - (1 - a)(1 - b) = a + b - a x b
Close (asked, not answered): 30% off, then another 30% off: 0.7 x 0.7 = 0.49 of the price, 51% off, not 60%.
Comment bonus: the extra 20% first, then half off: 200 x 0.8 = 160, x 0.5 = $80, the same (the order does not matter).

Hook candidates (30 Nov, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "$200 coat. 50% off. Extra 20% at checkout. What do you pay?"   clash 4, number 5, you 4, length 4, send 5 = 22
    2. "50% off plus 20% off is not 70% off."                          gives the answer in 2 s (the standard forbids)
    3. "Half off, then 20% more. Is that $60?"                         clash 4, number 4, you 2, length 5, send 4 = 19
    4. "Cyber Monday math: 50% + 20% = ?"                              clash 3, number 3, you 2, length 5, send 4 = 17
    5. "Stacked discounts trick everyone. Do they trick you?"          clash 3, number 1, you 4, length 4, send 3 = 15
Chosen: 1 (on screen); spoken with the dollar amount first, after the 29 Nov reading (breakouts open on a dollar
amount and the viewer's own money; the 28 Nov down/up hook on two bare percentages stalled at 127).

    python3 build/reelf_stacked_discount.py            stills (fast look)
    python3 build/reelf_stacked_discount.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, home_desk,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-stacked-discount"
LINES = [
    "A two hundred dollar coat is half off for Cyber Monday, plus an extra twenty percent off at checkout. "
    "What does she pay?",
    "Most people add them up. Seventy percent off, so sixty dollars. That's wrong.",
    "Half off comes first. Two hundred becomes one hundred.",
    "The extra twenty percent comes off what's left, not the two hundred. That's only twenty dollars.",
    "So she pays eighty dollars. Sixty percent off, not seventy.",
    "Each discount takes a cut of what's left, so two of them always add up to less.",
    "Your turn: thirty percent off, then another thirty. Is that sixty percent off? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {3: .3, 4: .4}

LOOK = "modern_suit_f2"
HX = 800
FLOOR, ANC = home_desk(hero_x=HX)
SX, SY, SW, SH = ANC["screen"]
BX, BY, BH = SX + 30, SY + 236, 46          # the price bar: $200 = 320 px
PX = 1.6


def _check():
    assert 200 * .5 == 100 and 100 * .2 == 20 and 100 - 20 == 80
    assert 200 - 80 == 120 and 120 / 200 == .6 and round(1 - .5 * .8, 10) == .6
    assert round(200 * (1 - .7), 6) == 60 and 80 - 60 == 20 and 200 * .2 == 40
    assert round(.7 * .7, 10) == .49 and round(1 - .49, 10) == .51
    assert 200 * .8 * .5 == 80
    a, b = .5, .2
    assert round(1 - (1 - a) * (1 - b), 10) == round(a + b - a * b, 10) < a + b


_check()


def floor_layers(screen_svg, shopper, thought=""):
    z = {k: v[0] for k, v in FLOOR.items()}
    return [lay(z["wall"], FLOOR["wall"][1]), lay(z["row"], FLOOR["row"][1]), lay(z["floor"], FLOOR["floor"][1]),
            lay(z["chair"], FLOOR["chair"][1]), lay(.8, shopper["svg"]), lay(.82, thought),
            lay(z["desk"], FLOOR["desk"][1] + screen_svg)]


_N = [0]


def seat(name, **o):
    return C.pose("seated", **{**C.POSES.get(name, {}), **o})


def shopper(pose=None):
    """A new id per shot (the runtime animates the first element with an id)."""
    _N[0] += 1
    p = pose or [[0, seat("relaxed", head=-4)]]
    return C.actor(f"sh{_N[0]}", LOOK, pos=[[0, HX, 1060]], pose_keys=p, dir=1, walk=False, seed=6, scale=1.0)


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def gone(t, d=.25):
    return C.kv(opacity=[[0, 1], [t, 1], [t + d, 0]])


def header(text="CHECKOUT"):
    return (f'<rect x="{SX}" y="{SY}" width="{SW}" height="58" fill="{INK}"/>'
            + T(SX + 22, SY + 39, text, 24, "#F7F5F2", extra='letter-spacing="3"')
            + f'<circle cx="{SX + SW - 34}" cy="{SY + 29}" r="12" fill="{RED}"/>')


def coat(x, y, s=1.0):
    """An invented coat on the product page (no brand)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-34,-60 L-12,-66 L0,-50 L12,-66 L34,-60 L52,40 L30,44 L28,-10 L26,60 L-26,60 L-28,-10 L-30,44 L-52,40 Z" '
            f'fill="{MUSTARD}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M0,-50 L0,60" stroke="{INK}" stroke-width="2.4"/>'
            + "".join(f'<circle cx="6" cy="{-24 + k * 24}" r="3.5" fill="{INK}"/>' for k in range(3))
            + '</g>')


def product(price_extra=""):
    return coat(SX + 70, SY + 140) + T(SX + 132, SY + 112, "WOOL COAT", 24, INK, extra='letter-spacing="2" opacity=".75"') + \
        T(SX + 132, SY + 172, "$200", 58, INK, family="Serif", extra=price_extra)


def bar_full(op=1.0, fill="#B9B3A8"):
    return _r(BX, BY, 200 * PX, BH, fill, rx=6, sw=2.6, extra=f'opacity="{op}"')


def bar_part(v0, v1, fill, extra=""):
    return _r(BX + v0 * PX, BY, (v1 - v0) * PX, BH, fill, rx=4, sw=2.6, extra=extra)


def clip_in(t, d=.4):
    return C.kv(clip=[[0, 0, 100, 0, 0], [t, 0, 100, 0, 0], [t + d, 0, 0, 0, 0, "out"]])


def cam_screen(zoom, dx=0, dy=0):
    return cam_x(SX + SW / 2 + dx, .86), cam_y(SY + SH / 2 + dy, .86), zoom


def stamp_over(text, t, d, top, color=RED, size=150):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=-8), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_coat = at_word(b, 0, "coat", 0)
    t_half = at_word(b, 0, "half", 0)
    t_extra = at_word(b, 0, "extra", 0)
    t_pay = at_word(b, 0, "pay?", 0)
    sh = shopper([[0, seat("relaxed", head=-2)], [t_half, seat("relaxed", head=-6, brow=.6, mouth=1)], [t_extra, seat("point", lean=8, head=-6, brow=.7)],
                  [t_pay, seat("concern", head=4, lean=6)], [d, seat("concern", head=6, lean=6)]])
    s = header() + f'<g {fade(max(.2, t_coat - .3))}>' + product() + '</g>'
    s += (f'<g {fade(t_half)}>' + _r(SX + 132, SY + 186, 150, 34, RED, rx=17, sw=0)
          + T(SX + 207, SY + 211, "50% OFF", 22, "#fff", anchor="middle") + '</g>')
    s += (f'<g {fade(t_extra)}>' + _r(BX, BY - 2, 320, 52, "#F2C35B", rx=10, sw=2.4)
          + T(BX + 160, BY + 33, "+ EXTRA 20% AT CHECKOUT", 21, INK, anchor="middle") + '</g>')
    s += T(SX + SW - 30, SY + 320, "TOTAL: $ ?", 30, INK, anchor="end", family="Serif", extra=fade(t_pay))
    layers = floor_layers(s, sh)
    cam = [[0, cam_x(HX + 225, .8), cam_y(690, .8), .92], [max(1.0, t_half - .4), cam_x(HX + 235, .8), cam_y(680, .8), 1.0, "sine"],
           [t_extra, *cam_screen(1.35, -40, 20), "inout"], [d, *cam_screen(1.5, -30, 30), "sine"]]
    over = [hook([[("$200", True), (" coat.", False)], [("50% off.", True)], [("Extra ", False), ("20%", True), (" off.", False)]],
                 at=0, d=max(2.6, t_extra - .2), top=230, size=112)]
    fx = [("tap", .15, .3, 0, dict()), ("hit", t_coat, .3, 0, dict(pitch=196)), ("stamp", t_half, .3, 0),
          ("tap", t_extra, .35, 0, dict()), ("hit", t_pay, .35, 0, dict(pitch=330))]
    return shot(d, layers, [sh], cam, over), fx


def s1(b, d):
    t_add = at_word(b, 1, "add", 1)
    t_sixty = at_word(b, 1, "sixty", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    sh = shopper([[0, seat("relaxed", head=0, mouth=1, brow=.5)], [t_add, seat("shrug", mouth=1, brow=.8)],
                  [t_wrong, seat("concern")], [d, seat("concern", head=8)]])
    tx, ty = HX - 10, 590
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_add - .1, 0], [t_add + .2, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_add - .1, tx, ty + 20, 0, .42], [t_add + .35, tx, ty, 0, .55, "out"]])}>'
               f'<circle cx="-40" cy="190" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="150" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-220" y="-110" width="440" height="230" rx="96" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -34, "50% + 20% = 70%", 40, INK, anchor="middle", family="Serif")
               + T(0, 64, "$60", 96, INK, anchor="middle", family="Serif", extra=fade(t_sixty - .1, .2))
               + f'<path d="M-170,46 L170,6" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    s = header() + product() + bar_full()
    layers = floor_layers(s, sh, thought)
    cam = [[0, cam_x(HX + 45, .8), cam_y(720, .8), 1.85], [d, cam_x(HX + 50, .8), cam_y(712, .8), 1.97, "sine"]]
    over = [stamp_over("WRONG", t_wrong, d, 1000)]
    fx = [("paper", t_add, .25, -.3, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [sh], cam, over), fx


def s2(b, d):
    t_half = at_word(b, 2, "half", 2)
    t_two = at_word(b, 2, "two", 2)
    t_one = at_word(b, 2, "one", 2)
    sh = shopper()
    # 30 Nov stills: $100 written beside $200 ran into it; the struck $200 now fades and $100 takes its place
    s = header() + product(price_extra=gone(t_one + .35))
    s += (f'<g {gone(t_one + .35)}><path d="M{SX + 128},{SY + 152} L{SX + 262},{SY + 140}" stroke="{RED}" stroke-width="6" stroke-linecap="round" '
          f'{C.kv(dash=[[0, 0], [t_one, 0], [t_one + .3, 1]])}/></g>')
    s += T(SX + 132, SY + 172, "$100", 58, GREEN, family="Serif", extra=fade(t_one + .45))
    # the bar: the full $200, then its right half drops away red as "half off" is said
    s += bar_part(0, 100, TEAL)
    s += (f'<g {C.kv(opacity=[[0, 1], [t_one + .5, 1], [t_one + 1.1, .25]], translate=[[0, 0, 0], [t_one, 0, 0], [t_one + 1.1, 0, 60, "in"]])}>'
          + bar_part(100, 200, f"{RED}", extra=f'{C.kv(opacity=[[0, 1], [t_half, 1], [t_half + .01, 1]])}') + '</g>')
    s += f'<g {fade(t_half)}>' + T(BX + 240, BY - 14, "-50%", 28, RED, anchor="middle") + '</g>'
    s += T(BX, BY + BH + 34, "$0", 20, INK, extra='opacity=".6"') + T(BX + 320, BY + BH + 34, "$200", 20, INK, anchor="end", extra=gone(t_one + .3))
    s += T(BX + 160, BY + BH + 34, "$100", 22, TEAL, anchor="middle", extra=fade(t_one))
    layers = floor_layers(s, sh)
    cam = [[0, *cam_screen(1.42, 40, 20)], [d, *cam_screen(1.6, 30, 30), "sine"]]   # 30 Nov: at 1.55 the bezel and night window filled the side strips; 40 px right keeps the window out of the left strip
    fx = [("tap", t_half, .35, 0, dict()), ("stamp", t_one, .35, 0), ("paper", t_one + .4, .3, 0, dict(sec=.5, crisp=.4))]
    return shot(d, layers, [sh], cam, [], shake=.15, vig=.3), fx


def s3(b, d):
    t_extra = at_word(b, 3, "extra", 3)
    t_that = at_word(b, 3, "left,", 3)
    t_not = at_word(b, 3, "not", 3)
    t_only = at_word(b, 3, "only", 3)
    sh = shopper([[0, seat("relaxed", head=-4)], [t_not, seat("point", lean=8, head=-6, brow=.6)], [d, seat("point", lean=8, head=-8, brow=.6)]])
    s = header() + coat(SX + 70, SY + 140) + T(SX + 132, SY + 112, "AFTER 50% OFF", 22, INK, extra='letter-spacing="2" opacity=".75"')
    s += T(SX + 132, SY + 172, "$100", 58, INK, family="Serif")
    s += bar_part(0, 100, TEAL)
    # 20% of the $100 that is left: the last fifth of the teal bar turns red
    s += f'<g {clip_in(t_that, .5)}>' + bar_part(80, 100, RED) + '</g>'
    s += T(BX + 144, BY - 14, "20% of $100", 24, RED, anchor="middle", extra=fade(t_that))
    # the ghost: 20% of $200 would be twice as wide, dashed and struck
    gx0, gx1 = BX + 60 * PX, BX + 100 * PX
    s += (f'<g {C.kv(opacity=[[0, 0], [t_not, 0], [t_not + .2, 1], [t_only - .1, 1], [t_only + .3, .35]])}>'
          f'<rect x="{gx0}" y="{BY + BH + 14}" width="{gx1 - gx0}" height="26" rx="4" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 6"/>'
          + T(gx1 + 12, BY + BH + 36, "not $40", 22, INK) + '</g>')
    s += T(BX + 176, BY + 37, "-$20", 40, RED, family="Serif", extra=fade(t_only))   # 30 Nov stills: beside the bar, clear of $100
    layers = floor_layers(s, sh)
    cam = [[0, *cam_screen(1.6, 0, 30)], [t_not, *cam_screen(1.72, 10, 50), "inout"], [d, *cam_screen(1.78, 10, 50), "sine"]]
    fx = [("tap", t_extra, .3, 0, dict()), ("clink", t_that + .2, .45, 0, dict(glass=False)), ("paper", t_not, .3, 0, dict(sec=.3, crisp=.5)),
          ("hit", t_only, .35, 0, dict(pitch=262))]
    return shot(d, layers, [sh], cam, [], shake=.15, vig=.3), fx


def s4(b, d):
    t_eighty = at_word(b, 4, "eighty", 4)
    t_sixty = at_word(b, 4, "sixty", 4)
    t_not = at_word(b, 4, "not", 4)
    sh = shopper([[0, seat("relaxed", head=-4)], [t_eighty, seat("relaxed", head=-8, brow=.8, mouth=1)], [d, seat("cheer", head=-10)]])
    s = header("ORDER TOTAL") + coat(SX + 70, SY + 140)
    s += T(SX + 132, SY + 112, "YOU PAY", 22, INK, extra='letter-spacing="2" opacity=".75"')
    s += (f'<text x="{SX + 132}" y="{SY + 180}" font-family="\'Serif\',serif" font-weight="700" font-size="72" fill="{INK}" '
          f'data-pre="$" data-dec="0" {C.kv(count=[[0, 100], [t_eighty - .3, 100], [t_eighty + .3, 80, "lin"]])}>$100</text>')
    s += bar_part(0, 80, TEAL) + bar_part(80, 200, "#E9E4DA", extra='stroke-dasharray="7 6"')
    s += T(BX + 64, BY + 32, "$80", 24, "#fff", anchor="middle", extra=fade(t_eighty))
    s += T(BX + 200, BY + 32, "$120 off", 24, INK, anchor="middle", extra=fade(t_sixty))
    s += (f'<g {fade(t_not)}>' + T(BX + 300, BY + BH + 36, "70%", 26, RED, anchor="end")
          + f'<path d="M{BX + 250},{BY + BH + 28} L{BX + 304},{BY + BH + 16}" stroke="{RED}" stroke-width="4"/></g>')
    layers = floor_layers(s, sh)
    cam = [[0, *cam_screen(1.5, 0, 0)], [t_eighty, *cam_screen(1.68, -10, 10), "inout"], [d, *cam_screen(1.74, -10, 14), "sine"]]
    from motion import A
    over = [A(A('<div style="font-family:Serif,serif;font-weight:700;font-size:110px;color:#F2C35B;text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.8)">60% OFF</div>',
                "stamp", t_sixty, .35, rot=-6), "life", 0, d, style="position:absolute;left:0;right:150px;top:236px;text-align:center", fi=.01, fo=.2)]   # 30 Nov stills: above the monitor, not over the bar
    fx = [("hit", t_eighty, .55, 0, dict(pitch=196)), ("clink", t_eighty + .3, .5, 0, dict(glass=False)), ("stamp", t_sixty, .45, 0)]
    return shot(d, layers, [sh], cam, over, shake=.15, vig=.3), fx


def s5(b, d):
    t_each = at_word(b, 5, "each", 5)
    t_left = at_word(b, 5, "left,", 5)
    t_less = at_word(b, 5, "less.", 5)
    sh = shopper([[0, seat("relaxed", head=0, brow=.5)], [t_each, seat("point", lean=8, head=-4, brow=.6)], [d, seat("relaxed", head=-8, brow=.6, mouth=1)]])
    s = header("THE RULE")
    s += marker_text("r0", SX + 26, SY + 116, "50% + 20%", 46, INK, t_each, t_each + .6, family="Serif")
    s += marker_text("r1", SX + 26, SY + 182, "= 60% off", 44, TEAL, t_left - .3, t_left + .3, family="Serif")
    s += marker_text("r2", SX + 26, SY + 252, "less than", 40, RED, t_less - .6, t_less - .2, family="Serif")
    s += marker_text("r3", SX + 26, SY + 306, "the sum", 40, RED, t_less - .3, t_less + .2, family="Serif")
    # the shrinking cuts: three steps, each a smaller bite of what is left
    for k, (v, t) in enumerate(((100, t_each + .2), (80, t_left - .2), (60, t_left + .3))):
        s += f'<g {fade(t)}>' + _r(SX + 276 + k * 32, SY + 300 - v * 1.6, 24, v * 1.6, [TEAL, MUSTARD, RED][k], rx=3, sw=2) + '</g>'
    layers = floor_layers(s, sh)
    cam = [[0, cam_x(HX + 215, .84), cam_y(700, .84), .96], [d, cam_x(HX + 245, .84), cam_y(672, .84), 1.12, "lin"]]
    fx = [("marker", t_each, .45, 0, dict(sec=.6)), ("marker", t_left - .3, .45, 0, dict(sec=.6)), ("marker", t_less - .6, .45, 0, dict(sec=.8))]
    return shot(d, layers, [sh], cam, []), fx


def s6(b, d):
    t_thirty = at_word(b, 6, "thirty", 6)
    t_sixty = at_word(b, 6, "sixty", 6)
    sh = shopper([[0, seat("relaxed", head=-4)], [t_sixty, seat("relaxed", head=-10, brow=.7, mouth=1)], [d, seat("relaxed", head=-12, brow=.7, mouth=1)]])
    s = header("YOUR TURN")
    s += marker_text("q0", SX + 26, SY + 130, "30% off,", 56, INK, max(.4, t_thirty - .1), t_thirty + .5, family="Serif")
    s += marker_text("q1", SX + 26, SY + 200, "then 30% off", 48, INK, t_thirty + .7, t_thirty + 1.3, family="Serif")
    s += marker_text("q2", SX + 26, SY + 290, "60% off?", 64, RED, t_sixty - .2, t_sixty + .4, family="Serif")
    layers = floor_layers(s, sh)
    # 30 Nov stills: the question sat just above the follow ask; framed 80 px higher
    cam = [[0, cam_x(HX + 230, .84), cam_y(740, .84), .96], [d * .6, cam_x(HX + 255, .84), cam_y(720, .84), 1.1, "lin"],
           [d, cam_x(HX + 275, .84), cam_y(705, .84), 1.2, "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    over = [follow_ask(t_fol, d)]
    fx = [("marker", t_thirty, .45, .1, dict(sec=.6)), ("marker", t_thirty + .7, .45, .1, dict(sec=.6)), ("marker", t_sixty - .2, .45, .1, dict(sec=.6)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [sh], cam, over), fx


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
