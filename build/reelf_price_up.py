"""
Reel, 29 Nov 2026 (slot B, 18:00 ET): a coffee shop raises its price 10% and loses 10% of its customers. Did it
lose money? The answer most people give (it cancels out) is struck out; sales do fall ($5 a day), but profit RISES
($15 a day), because every cup that is still sold keeps 50 cents more. The first Reel on the new cafe set
(reel_film.cafe, 29 Nov: a chalkboard menu the numbers are written on, a street outside, a till, an espresso machine).

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). The shop, its owner and the amounts are invented;
the cost per cup is the example's assumption (all other costs unchanged), not a real shop's figure.

Every number worked (checked in _check()):
    Before: 100 cups a day at $5.00: sales 100 x 5.00 = $500
    Price up 10%: 5.00 x 1.10 = $5.50; customers down 10%: 100 x 0.90 = 90 cups
    After: sales 90 x 5.50 = $495, $5 a day less (-1%)
    Each cup costs $2 to make: kept per cup 5.00 - 2 = $3.00 before, 5.50 - 2 = $3.50 after
    Profit on the cups: before 100 x 3.00 = $300; after 90 x 3.50 = $315: +$15 a day (+5%)
    Wrong answer: "+10% and -10% cancel out" (nothing changes)
Close (asked, not answered): she loses 20% instead: 80 x 3.50 = $280, down $20 from $300.
Comment bonus: how many of the 100 can she lose before profit falls? 300 / 3.50 = 85.7 cups: at 86 cups $301, at
    85 cups $297.50, so she can lose up to 14.

Hook candidates (scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Price up 10%. Customers down 10%. Did she lose?"               clash 5, number 5, you 2, length 4, send 5 = 21
    2. "She sold fewer coffees and made more money."                  gives the answer in 2 s (the standard forbids)
    3. "Raise prices 10%, lose 10% of customers: even?"               clash 4, number 5, you 3, length 4, send 4 = 20
Chosen: 1, said in full in the first line with the shop and the $5 coffee.

    python3 build/reelf_price_up.py            stills (fast look)
    python3 build/reelf_price_up.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, cafe,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-price-up"
LINES = [
    "Her shop sells a hundred coffees a day at five dollars. She raises the price ten percent, "
    "and loses ten percent of her customers. Did she lose money?",
    "Most people say it cancels out. That's wrong.",
    "Sales first: ninety coffees at five fifty is four hundred ninety-five dollars. Five dollars less.",
    "But every coffee costs two dollars to make. So she kept three dollars a cup. Now she keeps fifty cents more.",
    "Three hundred a day before. Ninety times three fifty is three hundred fifteen. Profit is up fifteen dollars a day.",
    "Fewer cups, more money. Send this to a friend with an interview this week.",
    "Your turn: she loses twenty percent instead. Up or down? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {}  # 29 Nov: 48.8 s first cut, trimmed to the 45 s ceiling

C.LOOKS["owner_f"] = dict(coat="#3F7A5A", coat2="#2F6048", vest="#F7F5F2", legs="#2B2F3A", stock="#2B2F3A", shoe=INK,
                          skin="#D9A27E", hair="#7A3A22", hat="", style="suit", cuff="#F7F5F2", tie="", cut="bob", blouse="#F2E6D8")
LOOK = "owner_f"
HX = 960
SET, ANC = cafe(hero_x=HX)
MX, MY, MW, MH = ANC["menu"]
CHALK = "#F4F1E8"
CHALK_Y = "#F2C35B"
CHALK_R = "#FF8A7A"
CHALK_G = "#9BE3A8"


def _check():
    assert 100 * 5.00 == 500 and round(5.00 * 1.10, 2) == 5.50 and round(100 * .9) == 90
    assert round(90 * 5.50, 2) == 495 and 500 - 495 == 5
    assert 5.00 - 2 == 3.00 and 5.50 - 2 == 3.50
    assert 100 * 3.00 == 300 and 90 * 3.50 == 315 and 315 - 300 == 15
    assert 80 * 3.50 == 280 and 300 - 280 == 20
    assert 86 * 3.50 == 301 and 85 * 3.50 == 297.5 and round(300 / 3.5, 1) == 85.7


_check()


def T(x, y, text, size, fill=CHALK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def chalk(tid, x, y, text, size, color, t0, t1, anchor="start", family="Sans", weight=700):
    if t0 is None:
        return T(x, y, text, size, color, anchor, weight, family)
    return marker_text(tid, x, y, text, size, color, t0, t1, anchor=anchor, weight=weight, family=family)


def strike(x0, y0, x1, y1, t, color=CHALK_R, w=8):
    return f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" {C.kv(dash=[[0, 0], [t, 0], [t + .3, 1]])}/>'


def wipe(t=.05, d=.5):
    """The board wiped clean at the start of a shot (the earlier writing under a sweep of board colour)."""
    return (f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#243A31" '
            f'{C.kv(clip=[[0, 0, 100, 0, 0], [t, 0, 100, 0, 0], [t + d, 0, 0, 0, 0, "inout"]])}/>')


def cup_icon(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-16,-30 L16,-30 L12,8 L-12,8 Z" fill="none" stroke="{CHALK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M16,-22 C28,-22 28,-4 14,-4" fill="none" stroke="{CHALK}" stroke-width="4"/></g>')


def menu_svg(t_price=None, t_new=None, t_cups=None, t_loss=None):
    """The opening menu: COFFEE $5.00 (struck, $5.50 written over), 100 a day as ten cups, one crossed out (-10%)."""
    s = chalk("m0", MX + 40, MY + 90, "COFFEE", 58, CHALK, *(t_price, (t_price or 0) + .5))
    s += chalk("m1", MX + MW - 40, MY + 92, "$5.00", 70, CHALK_Y, *(t_price, (t_price or 0) + .6), anchor="end", family="Serif")
    if t_new is not None:
        s += strike(MX + MW - 230, MY + 76, MX + MW - 30, MY + 50, t_new)
        s += chalk("m2", MX + MW - 40, MY + 178, "$5.50", 70, CHALK_G, t_new + .3, t_new + .9, anchor="end", family="Serif")
        s += T(MX + 40, MY + 170, "+10%", 46, CHALK_G, extra=fade(t_new + .3))
    if t_cups is not None:
        s += T(MX + 40, MY + 262, "CUPS A DAY", 34, CHALK, extra=f'letter-spacing="3" {fade(t_cups)}')
        for k in range(10):
            x = MX + 70 + k * 64
            s += f'<g {fade(t_cups + k * .05, .15)}>{cup_icon(x, MY + 350)}</g>'
        s += T(MX + MW - 40, MY + 262, "100", 44, CHALK_Y, anchor="end", family="Serif", extra=fade(t_cups))
    if t_loss is not None:
        x = MX + 70 + 9 * 64
        s += f'<path d="M{x - 26},{MY + 300} L{x + 26},{MY + 368} M{x + 26},{MY + 300} L{x - 26},{MY + 368}" stroke="{CHALK_R}" stroke-width="8" stroke-linecap="round" {C.kv(opacity=[[0, 0], [t_loss, 0], [t_loss + .15, 1]])}/>'
        s += T(MX + 40, MY + 420, "-10%", 46, CHALK_R, extra=fade(t_loss + .2))
        s += f'<g {fade(t_loss + .3)}>' + strike(MX + MW - 130, MY + 258, MX + MW - 36, MY + 238, t_loss + .3, w=6) + '</g>'
        s += T(MX + MW - 40, MY + 420, "90", 50, CHALK_R, anchor="end", family="Serif", extra=fade(t_loss + .5))
    return s


def set_layers(board, owner, thought="", extra=""):
    z = {k: v[0] for k, v in SET.items()}
    layers = [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["back"], SET["back"][1]),
              lay(z["floor"], SET["floor"][1]), lay(.8, owner["svg"]), lay(.82, thought), lay(z["counter"], SET["counter"][1] + extra)]
    return layers


_N = [0]


def owner(pose=None):
    _N[0] += 1
    p = pose or [[0, C.pose("relaxed", head=-2)]]
    return C.actor(f"ow{_N[0]}", LOOK, pos=[[0, HX, 1060]], pose_keys=p, dir=1, walk=False, seed=4, scale=1.0)


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def board_cam(zoom, dx=0, dy=0):
    """29 Nov, first stills: at zoom 1 the board overflowed the frame; .68 x zoom puts its 720 px at about 840 screen
    px, and 40 px right keeps it clear of Instagram's button column."""
    return cam_x(MX + MW / 2 + dx + 30, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .6, 3)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_five = at_word(b, 0, "five", 0)
    t_hund = at_word(b, 0, "hundred", 0)
    t_raise = at_word(b, 0, "raises", 0)
    t_loses = at_word(b, 0, "loses", 0)
    t_q = at_word(b, 0, "money?", 0)
    ow = owner([[0, st("relaxed", head=-2)], [t_raise, st("point", head=-6, brow=.5)], [t_loses + .6, st("relaxed", head=4)],
                [t_q, st("concern", head=6)], [d, st("concern", head=8)]])
    hook_end = max(2.6, t_five - .5)
    # 29 Nov, contact sheet: the cups drawn under the hook text; nothing is written on the board until the hook is gone
    board = menu_svg(t_price=max(t_five - .2, hook_end + .1), t_new=t_raise + .5, t_cups=max(t_hund - .2, hook_end + .3), t_loss=t_loses + .5)
    layers = set_layers(board, ow)
    cam = [[0, cam_x(HX + 30, .8), cam_y(700, .8), 1.7], [max(1.2, t_five - .6), cam_x(HX + 20, .8), cam_y(690, .8), 1.55, "sine"],
           [t_five + .3, *board_cam(.82, 0, 120), "inout"], [t_loses, *board_cam(.92, 0, 80), "sine"], [d, *board_cam(.86, 0, 140), "sine"]]
    over = [hook([[("Price ", False), ("up 10%.", True)], [("Customers", False)], [("down 10%.", True)]], at=0, d=max(2.6, t_five - .5), top=230, size=112)]
    fx = [("marker", t_five - .2, .45, 0, dict(sec=.8)), ("marker", t_hund - .2, .4, 0, dict(sec=.6)), ("marker", t_raise + .5, .5, 0, dict(sec=.8)),
          ("stamp", t_loses + .5, .35, 0), ("hit", t_q, .3, 0, dict(pitch=262))]
    return shot(d, layers, [ow], cam, over, tin=("cut", 0)), fx


def s1(b, d):
    t_can = at_word(b, 1, "cancels", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    ow = owner([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_can, st("shrug", mouth=1, brow=.8)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = HX + 60, 540
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_can - .2, 0], [t_can + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_can - .2, tx, ty + 20, 0, .42], [t_can + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-230" y="-90" width="460" height="200" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               f'<text x="0" y="-10" font-family="\'Serif\',serif" font-weight="700" font-size="50" text-anchor="middle" fill="{INK}">+10% -10%</text>'
               f'<text x="0" y="82" font-family="\'Serif\',serif" font-weight="700" font-size="92" text-anchor="middle" fill="{INK}">= 0</text>'
               f'<path d="M-180,44 L180,4" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers(menu_svg(-1, -1, -1, -1), ow, thought)
    cam = [[0, cam_x(HX + 40, .8), cam_y(690, .8), 1.5], [d, cam_x(HX + 44, .8), cam_y(682, .8), 1.6, "sine"]]
    from motion import A
    over = [A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:150px;color:{RED};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">WRONG</div>',
                "stamp", t_wrong, .35, rot=-8), "life", 0, d, style="position:absolute;left:0;right:150px;top:1060px;text-align:center", fi=.01, fo=.2)]
    fx = [("paper", t_can, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [ow], cam, over, tin=("cut", 0)), fx


def s2(b, d):
    t_sales = at_word(b, 2, "sales", 2)
    t_ninety = at_word(b, 2, "ninety", 2)
    t_495 = at_word(b, 2, "ninety-five", 2)
    t_less = at_word(b, 2, "less.", 2)
    ow = owner([[0, st("relaxed", head=-8)], [d, st("relaxed", head=-10)]])
    bd = wipe()
    bd += T(MX + 40, MY + 80, "SALES A DAY", 40, CHALK, extra=f'letter-spacing="4" {fade(t_sales - .2)}')
    bd += chalk("a0", MX + 40, MY + 180, "100 × $5.00", 60, CHALK, t_sales, t_sales + .6, family="Serif")
    bd += chalk("a1", MX + MW - 40, MY + 180, "$500", 64, CHALK_Y, t_sales + .4, t_sales + .9, anchor="end", family="Serif")
    bd += chalk("a2", MX + 40, MY + 290, "90 × $5.50", 60, CHALK, t_ninety, t_ninety + .9, family="Serif")
    bd += chalk("a3", MX + MW - 40, MY + 290, "$495", 64, CHALK_Y, t_495 - .5, t_495 + .3, anchor="end", family="Serif")
    bd += chalk("a4", MX + MW - 40, MY + 400, "-$5", 74, CHALK_R, t_less - .7, t_less, anchor="end", family="Serif")
    layers = set_layers(bd, ow)
    cam = [[0, *board_cam(1.0, -10, 10)], [d, *board_cam(1.08, 0, 20), "sine"]]
    fx = [("paper", .05, .25, 0, dict(sec=.5, crisp=.4)), ("marker", t_sales, .45, 0, dict(sec=.9)), ("marker", t_ninety, .45, 0, dict(sec=.9)),
          ("marker", t_495 - .5, .45, 0, dict(sec=.6)), ("tap", t_less - .3, .35, 0, dict())]
    return shot(d, layers, [ow], cam, [], tin=("cut", 0), shake=.15), fx


def s3(b, d):
    t_costs = at_word(b, 3, "costs", 3)
    t_two = at_word(b, 3, "two", 3)
    t_used = at_word(b, 3, "kept", 3)
    t_now = at_word(b, 3, "now", 3)
    ow = owner([[0, st("reach", head=6)], [t_two + .4, st("relaxed", head=-4)], [t_now, st("point", head=-8, brow=.6)], [d, st("point", head=-10, brow=.6)]])
    # a cup set down on the counter with its cost on a chalk tag
    cx = HX - 170
    cup = (f'<g {C.kv(translate=[[0, cx, 700, 0, 1.4], [t_costs - .4, cx, 700, 0, 1.4], [t_costs, cx, 905, 0, 1.4, "out"]])}>'
           f'<path d="M-30,-70 L30,-70 L24,0 L-24,0 Z" fill="#F7F5F2" stroke="{INK}" stroke-width="3.2"/>'
           f'<rect x="-27" y="-52" width="52" height="26" fill="#C9A27E" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M30,-56 C48,-56 48,-24 28,-24" fill="none" stroke="{INK}" stroke-width="3.2"/></g>'
           f'<g {fade(t_two)}><g transform="translate({cx},{720}) rotate(-6)">{_r(-80, -44, 160, 70, "#243A31", rx=8, sw=3)}'
           f'<text x="0" y="6" font-family="\'Serif\',serif" font-weight="700" font-size="40" text-anchor="middle" fill="{CHALK_R}">$2</text>'
           f'<text x="0" y="-52" font-family="\'Sans\',sans-serif" font-weight="700" font-size="22" text-anchor="middle" fill="{INK}" letter-spacing="2">TO MAKE</text></g></g>')
    bd = wipe()
    bd += T(MX + 40, MY + 80, "KEPT A CUP", 40, CHALK, extra=f'letter-spacing="4" {fade(.4)}')
    bd += chalk("k0", MX + 40, MY + 190, "$5.00 - $2", 60, CHALK, t_used, t_used + .7, family="Serif")
    bd += chalk("k1", MX + MW - 40, MY + 190, "$3.00", 64, CHALK_Y, t_used + .6, t_used + 1.2, anchor="end", family="Serif")
    bd += chalk("k2", MX + 40, MY + 320, "$5.50 - $2", 60, CHALK, t_now, t_now + .6, family="Serif")
    bd += chalk("k3", MX + MW - 40, MY + 320, "$3.50", 64, CHALK_G, t_now + .5, t_now + 1.1, anchor="end", family="Serif")
    layers = set_layers(bd, ow, extra=cup)
    # open on the counter as the cup lands, tilt up to the board as she says what she keeps
    cam = [[0, cam_x(HX - 220, .86), cam_y(800, .86), 1.15], [t_two + .3, cam_x(HX - 210, .86), cam_y(790, .86), 1.22, "sine"],
           [t_used, *board_cam(.98, 0, 30), "inout"], [d, *board_cam(1.04, 10, 30), "sine"]]
    fx = [("clink", t_costs, .5, .3, dict(glass=False)), ("paper", t_two, .3, .3, dict(sec=.3, crisp=.5)),
          ("marker", t_used, .45, 0, dict(sec=1.0)), ("marker", t_now, .45, 0, dict(sec=.9))]
    return shot(d, layers, [ow], cam, [], tin=("cut", 0), shake=.15), fx


def s4(b, d):
    t_300 = at_word(b, 4, "three", 4)
    t_90 = at_word(b, 4, "ninety", 4)
    t_315 = at_word(b, 4, "fifteen.", 4)
    t_up = at_word(b, 4, "up", 4)
    ow = owner([[0, st("relaxed", head=-6)], [t_up, st("cheer", head=-8)], [d, st("cheer", head=-10)]])
    bd = wipe()
    bd += T(MX + 40, MY + 80, "PROFIT A DAY", 40, CHALK, extra=f'letter-spacing="4" {fade(.3)}')
    bd += chalk("p0", MX + 40, MY + 180, "100 × $3", 58, CHALK, t_300 - .1, t_300 + .5, family="Serif")
    bd += chalk("p1", MX + MW - 40, MY + 180, "$300", 64, CHALK_Y, t_300 + .2, t_300 + .7, anchor="end", family="Serif")
    bd += chalk("p2", MX + 40, MY + 290, "90 × $3.50", 58, CHALK, t_90, t_90 + .8, family="Serif")
    bd += chalk("p3", MX + MW - 40, MY + 290, "$315", 64, CHALK_G, t_315 - .6, t_315, anchor="end", family="Serif")
    big = (f'<g {C.kv(opacity=[[0, 0], [t_up, 0], [t_up + .15, 1]], translate=[[0, MX + MW / 2, MY + 400, -4, .5], [t_up, MX + MW / 2, MY + 400, -4, .5], [t_up + .35, MX + MW / 2, MY + 400, -4, 1, "out"]])}>'
           f'<text x="0" y="16" font-family="\'Serif\',serif" font-weight="700" font-size="96" text-anchor="middle" fill="{CHALK_G}">+$15 a day</text></g>')
    bd += big
    layers = set_layers(bd, ow)
    cam = [[0, *board_cam(1.0, 0, 10)], [t_up, *board_cam(.95, 0, 60), "inout"], [d, *board_cam(.9, 0, 80), "sine"]]
    fx = [("marker", t_300 - .1, .45, 0, dict(sec=.7)), ("marker", t_90, .45, 0, dict(sec=.9)), ("hit", t_up, .55, 0, dict(pitch=196)),
          ("clink", t_up + .3, .5, 0, dict(glass=False))]
    return shot(d, layers, [ow], cam, [], tin=("cut", 0), shake=.15), fx


def s5(b, d):
    t_few = at_word(b, 5, "fewer", 5)
    t_more = at_word(b, 5, "more", 5)
    ow = owner([[0, st("relaxed", head=-2)], [t_few, st("reach", head=4)], [t_more, st("relaxed", head=-8, mouth=1, brow=.6)], [d, st("relaxed", head=-10, mouth=1, brow=.6)]])
    bd = wipe(-1, .1) + T(MX + 40, MY + 80, "PROFIT A DAY", 40, CHALK, extra='letter-spacing="4"')
    bd += T(MX + MW / 2, MY + 300, "+$15 a day", 96, CHALK_G, anchor="middle", family="Serif", extra='transform="rotate(-4 960 470)"')
    till = ANC["till"]
    tl = (f'<text x="{till[0] + till[2] / 2}" y="{till[1] + 82}" font-family="\'Serif\',serif" font-weight="700" font-size="58" text-anchor="middle" '
          f'fill="{CHALK_G}" data-pre="$" data-dec="0" {C.kv(count=[[0, 300], [t_more - .3, 300], [t_more + .5, 315, "lin"]])}>$300</text>')
    layers = set_layers(bd, ow, extra=tl)
    cam = [[0, *board_cam(.92, 0, 230)], [d, *board_cam(1.0, 0, 220), "sine"]]
    fx = [("clink", t_few + .2, .4, .2, dict(glass=False)), ("tick", t_more, .35, .2, dict())]
    return shot(d, layers, [ow], cam, [], tin=("cut", 0)), fx


def s6(b, d):
    t_twenty = at_word(b, 6, "twenty", 6)
    t_up = at_word(b, 6, "up", 6)
    ow = owner([[0, st("relaxed", head=0)], [.5, st("point", head=-6, brow=.6)], [t_twenty, st("point", head=-2, brow=.8)], [d, st("point", head=-8, brow=.6)]])
    bd = wipe()
    bd += chalk("q0", MX + 40, MY + 120, "LOSE 20%?", 72, CHALK_R, .55, max(1.4, t_twenty + .5), family="Serif")   # 29 Nov: no empty board
    bd += chalk("q1", MX + 40, MY + 260, "PROFIT:", 52, CHALK, t_up - .3, t_up + .2)
    bd += chalk("q2", MX + 40, MY + 370, "UP OR DOWN?", 72, CHALK_Y, t_up, t_up + .7, family="Serif")
    layers = set_layers(bd, ow)
    cam = [[0, *board_cam(.8, 0, 150)], [d * .6, *board_cam(1.0, 0, 100), "lin"], [d, *board_cam(1.06, 0, 90), "sine"]]   # 29 Nov: a steady push (an eased one read as still)
    t_fol = at_word(b, 6, "follow", 6)
    over = [follow_ask(t_fol, d)]
    fx = [("paper", .1, .3, .1, dict(sec=.6, crisp=.4)), ("marker", .55, .5, 0, dict(sec=1.2)), ("marker", t_up, .5, 0, dict(sec=.7)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [ow], cam, over, tin=("cut", 0)), fx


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
