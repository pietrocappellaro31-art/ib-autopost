"""
Reel, 11 Dec 2026, slot A (12:30 ET), Superday in 40s #15: a company pays its staff $10M in stock. No cash leaves. Does
it cost $0 or $10M? The answer most people give ($0: no cash out, and the cash flow statement adds stock pay back) is
struck out. The stock is new: at $20 a share, $10M is 500,000 new shares. That is the same as paying $10M in cash and
then selling those 500,000 shares at $20 to raise the $10M back: either way the cash ends where it started and there
are 500,000 more shares. So the owners pay the $10M, in a smaller slice (20M of 20.5M shares, 97.6%, was 100%).

Set: the trading floor with the presenter board (reel_film.trading_floor(board=...)), presenter framing in every board
shot, look modern_grey. Today's main-Reel visual work (11 Dec): rule shots carry a drawn object that MOVES (10 Dec open
item 2): a share press whose roller turns and prints certificates that slide out and stack (500,000), and two drawn
paths that run side by side to the same end (stock path, cash path).

Narrator: voice_clone.reel_voice("2026-12-11", "A") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The company and every amount are invented (an example, not advice): 20M shares at $20
before, $10M of stock pay at that price, the shares sold at the same $20 in the cash comparison, no tax.

Every number worked (checked in _check()):
    New shares       $10M / $20 = 500,000
    Cash route       pay $10M cash out, sell 500,000 shares x $20 = $10M back: cash change 0, shares +500,000
    Stock route      cash change 0, shares +500,000                          (the same end)
    Cash flow board  net income $50M (an invented line for the drawn statement, no sum made from it); stock pay +$10M added back
    Owners' slice    20M / 20.5M = 97.56%, about 97.6% (was 100%)
    Owners' value    company worth $400M before; the staff's 500,000 shares are worth $10M at $20, all of it given
                     up by the owners (the cash route makes it plain: $10M of the owners' cash went out)
Close (asked, not answered): the stock at $40: 10M / 40 = 250,000 new shares.
Comment bonus: $10M of stock pay at $25 a share: 400,000 new shares.

Hook candidates (11 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "A company pays its staff ten million in stock. No cash leaves. Does it cost zero, or ten million?"   clash 5, number 5, you 2, length 3, send 4 = 19
    2. "Stock pay is free. Right?"                                                                          clash 4, number 0, you 3, length 5, send 3 = 15
    3. "Your interviewer: is stock-based compensation a real expense?"                                      clash 2, number 0, you 4, length 4, send 3 = 13
Chosen: 1 (the two-amount choice: #7, #9, the perpetuity, and the 9 Dec trial that tied its original within 1%).

    python3 build/reelf_stock_pay.py            stills (fast look)
    python3 build/reelf_stock_pay.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, trading_floor,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w8-stock-pay"
SERIES = "#15"
VOICE = reel_voice("2026-12-11", "A")
LINES = [
    "A company pays its staff ten million dollars in stock. No cash leaves. Does it cost zero, or ten million?",
    "Most people say zero. The cash flow statement even adds it back. That's wrong.",
    "The stock is new. At twenty dollars a share, that's five hundred thousand new shares.",
    "It's the same as paying ten million in cash, then selling those shares to raise it back.",
    "Either way, the same cash, and five hundred thousand more shares. So the owners pay the ten million.",
    "Their slice of the company just got smaller. Stock pay is a real cost.",
    "Your turn: the stock is at forty dollars. How many new shares? Comment below, and follow for a new interview question every day.",
]
HOLDS = {4: .35}

LOOK = "modern_grey"
SET, ANC = trading_floor(hero_x=1900, board=(560, 170, 800, 470))
MX, MY, MW, MH = ANC["screen"]
PRX = 620
PZ = .95
NAVY = "#33406A"
HKX, HKY, HKK = 790, 985, .7          # the hook drawing on the front layer, right of the presenter
OLD, NEW = 20_000_000, 500_000


def _check():
    assert 10_000_000 / 20 == NEW
    cash_route = -10_000_000 + NEW * 20
    assert cash_route == 0
    assert round(OLD / (OLD + NEW) * 100, 2) == 97.56 and round(OLD / (OLD + NEW) * 100, 1) == 97.6
    assert OLD * 20 == 400_000_000 and NEW * 20 == 10_000_000
    assert 10_000_000 / 40 == 250_000                                   # the close
    assert 10_000_000 / 25 == 400_000                                   # the bonus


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


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"sp{_N[0]}", LOOK, PRX, pose, seed=9, steps=steps)


def layers_with(board, pres_layer, extra=None):
    z = {k: v[0] for k, v in SET.items()}
    out = [lay(z["wall"], SET["wall"][1]), lay(z["floor"], SET["floor"][1]), lay(z["row"], SET["row"][1]),
           lay(z["board"], SET["board"][1] + board), lay(z["chair"], SET["chair"][1]), lay(z["desk"], SET["desk"][1]), pres_layer]
    if extra:
        out.append(lay(PZ, extra))
    return out


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)
    dx = max(-60, min(0, dx))
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


# ------------------------------------------------------------------------------------------- the drawings

def cert(x, y, w=150, h=96, label="SHARE", col=MUSTARD):
    """A small share certificate (a cream sheet with a gold border and a seal)."""
    return (_r(x, y, w, h, "#FBF6E8", rx=4, sw=3)
            + f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" fill="none" stroke="{col}" stroke-width="3" rx="2"/>'
            + T(x + w / 2, y + 38, label, 22, INK, anchor="middle", family="Serif", extra='letter-spacing="2"')
            + f'<path d="M{x + 24},{y + 58} L{x + w - 50},{y + 58} M{x + 24},{y + 72} L{x + w - 60},{y + 72}" stroke="#C9C2B0" stroke-width="3"/>'
            + f'<circle cx="{x + w - 30}" cy="{y + h - 26}" r="12" fill="{col}" stroke="{INK}" stroke-width="2"/>')


def pay_envelope(t_in, t_cash, x=0, y=0, k=1.0):
    """The hook, never on a blank panel (10 Dec rule; 11 Dec stills: drawn on the board it sat under the hook words, so
    it now stands in the world beside him, on the front layer): a pay envelope into which a share certificate drops on
    'stock', and a CASH OUT meter whose needle twitches and settles on 0 at 'leaves'."""
    ex, ey, ew, eh = 0, 0, 300, 190
    out = (f'<g {C.kv(opacity=[[0, 0], [t_in - .2, 0], [t_in, 1]], translate=[[0, 0, -260], [t_in, 0, -260], [t_in + .5, 0, 0, "out"]])}>'
           + cert(ex + 75, ey - 40, 150, 96) + '</g>')
    out += (_r(ex, ey, ew, eh, "#E9DDC2", rx=6, sw=4)
            + f'<path d="M{ex},{ey} L{ex + ew / 2},{ey + 90} L{ex + ew},{ey}" fill="none" stroke="{INK}" stroke-width="4"/>'
            + T(ex + ew / 2, ey + eh - 26, "PAY", 40, INK, anchor="middle", extra='letter-spacing="6"'))
    cx, cy, r = 150, 420, 120
    out += (f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy} Z" fill="#FBF6E8" stroke="{INK}" stroke-width="4"/>'
            + T(cx, cy + 50, "CASH OUT", 34, "#F7F5F2", anchor="middle", extra=f'letter-spacing="3" stroke="{INK}" stroke-width="3" paint-order="stroke"')
            + T(cx - r + 30, cy - 14, "$0", 30, GREEN, family="Serif") + T(cx + r - 20, cy - 14, "$10M", 26, RED, anchor="end", family="Serif"))
    nk = [[0, cx, cy, -80], [t_cash - .6, cx, cy, -80], [t_cash - .3, cx, cy, -50, 1, "out"], [t_cash, cx, cy, -78, 1, "inout"],
          [t_cash + .2, cx, cy, -70, 1, "sine"], [t_cash + .45, cx, cy, -80, 1, "out"]]
    out += (f'<g {C.kv(translate=nk)}><path d="M0,0 L0,{-r + 22}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/></g>'
            + f'<circle cx="{cx}" cy="{cy}" r="12" fill="{INK}"/>')
    return f'<g transform="translate({x},{y}) scale({k})">{out}</g>'


def press(x, y, t0, t1, n=5):
    """A share press: a frame with a roller that turns while it prints, and n certificates that slide out of it one by
    one between t0 and t1 and land on a stack beside it (the moving object of the rule shot, 10 Dec open item 2)."""
    out = (_r(x, y, 210, 170, "#5A6478", rx=10, sw=4) + _r(x + 20, y + 20, 170, 60, "#2B2F3A", rx=6, sw=3)
           + T(x + 105, y + 60, "PRINT", 28, "#F7F5F2", anchor="middle", extra='letter-spacing="4"'))
    turns = max(1, int((t1 - t0) / .25))
    rot = [[0, x + 105, y + 125, 0], [t0, x + 105, y + 125, 0]] + [[round(t0 + (k + 1) * (t1 - t0) / turns, 3), x + 105, y + 125, (k + 1) * 90, 1, "lin"] for k in range(turns)]
    out += (f'<g {C.kv(translate=rot)}><circle r="34" fill="#9AA0A8" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-34,0 L34,0 M0,-34 L0,34" stroke="{INK}" stroke-width="4"/></g>')
    step = (t1 - t0) / n
    for k in range(n):
        tk = t0 + k * step
        sx, sy = x + 30, y + 150
        ex, ey = x + 250, y + 40 - k * 16
        out += (f'<g {C.kv(opacity=[[0, 0], [tk, 0], [tk + .05, 1]], translate=[[0, sx, sy], [tk, sx, sy], [tk + .4, ex, ey, 0, 1, "out"]])}>'
                + cert(0, 0, 150, 96) + '</g>')
    return out


def two_paths(t_stock, t_cash, t_sell, t_same):
    """Two drawn routes, one above the other, filling the board. STOCK: a certificate straight to the staff. CASH: $10M
    out to the staff, then the same certificates sold and $10M back. Both end on one box: SAME CASH, +500,000 SHARES."""
    ly, cy = MY + 120, MY + 270
    out = T(MX + 40, ly - 8, "PAY IN STOCK", 30, MUSTARD, extra=f'letter-spacing="3" {fade(t_stock - .2)}')
    out += f'<g {fade(t_stock - .1)}>' + cert(MX + 40, ly + 10, 150, 96) + '</g>'
    out += (f'<path d="M{MX + 205},{ly + 58} L{MX + 480},{ly + 58}" stroke="{MUSTARD}" stroke-width="9" stroke-linecap="round" '
            f'{C.kv(dash=[[0, 0], [t_stock, 0], [t_stock + .6, 1]])}/>')
    out += T(MX + 40, cy - 8, "PAY CASH, SELL SHARES", 30, GREEN, extra=f'letter-spacing="3" {fade(t_cash - .2)}')
    out += (f'<g {fade(t_cash - .1)}><circle cx="{MX + 90}" cy="{cy + 60}" r="46" fill="{GREEN}" stroke="{INK}" stroke-width="4"/>'
            + T(MX + 90, cy + 78, "$", 52, "#fff", anchor="middle", family="Serif") + '</g>')
    out += (f'<path d="M{MX + 146},{cy + 60} L{MX + 230},{cy + 60}" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" '
            f'{C.kv(dash=[[0, 0], [t_cash, 0], [t_cash + .4, 1]])}/>')
    out += T(MX + 90, cy + 136, "-$10M", 36, RED, anchor="middle", family="Serif", extra=fade(t_cash + .2))
    out += f'<g {fade(t_sell - .1)}>' + cert(MX + 240, cy + 12, 150, 96) + '</g>'
    out += (f'<path d="M{MX + 400},{cy + 60} L{MX + 480},{cy + 60}" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" '
            f'{C.kv(dash=[[0, 0], [t_sell, 0], [t_sell + .3, 1]])}/>')
    out += T(MX + 315, cy + 136, "+$10M", 36, GREEN, anchor="middle", family="Serif", extra=fade(t_sell + .2))
    bx, by = MX + 495, MY + 100
    out += (f'<g {fade(t_same)}>' + _r(bx, by, 260, 300, "#FBF6E8", rx=10, sw=5)
            + T(bx + 130, by + 60, "SAME", 40, INK, anchor="middle", extra='letter-spacing="3"')
            + T(bx + 130, by + 104, "CASH", 40, INK, anchor="middle", extra='letter-spacing="3"')
            + f'<path d="M{bx + 30},{by + 134} L{bx + 230},{by + 134}" stroke="{INK}" stroke-width="3"/>'
            + T(bx + 130, by + 200, "+500,000", 50, RED, anchor="middle", family="Serif")
            + T(bx + 130, by + 248, "SHARES", 34, RED, anchor="middle", extra='letter-spacing="3"') + '</g>')
    return out


def slice_pie(cx, cy, r, t, d=.7):
    """Owners' pie: 20M of 20.5M shares (97.6%); the staff's 2.4% sliver sweeps in red."""
    frac = NEW / (OLD + NEW)
    r2 = r / 2
    ring = f"M{cx},{cy - r2} A{r2},{r2} 0 1 1 {cx - .01},{cy - r2}"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="{ring}" fill="none" stroke="{RED}" stroke-width="{r}" {C.kv(dash=[[0, 0], [t, 0], [t + d, frac, "out"]])}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>')


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_stock = at_word(b, 0, "stock.", 0)
    t_leaves = at_word(b, 0, "leaves.", 0)
    t_cost = at_word(b, 0, "cost", 0)
    t_ten = at_word(b, 0, "million?", 0, nth=2)
    a, pl = pres([[0, st("hold_up", head=-4, brow=.6)], [t_stock, st("point", head=-6, brow=.5)], [t_leaves, st("hold_up", head=-4, brow=.8)],
                  [t_cost, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "million?", 0, end=True, nth=2) + .3)
    sc = head("STAFF PAID IN STOCK")
    sc += T(MX + 60, MY + 150, "STOCK PAY", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$10M", 96, MUSTARD, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "CASH OUT", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "$0", 96, GREEN, hook_end + .2, hook_end + .5)
    sc += write("h2", MX + 60, MY + 390, "Cost: $0 or $10M?", 72, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="{NAVY}"/></g>'
    near = f'<g {gone(hook_end - .1, .3)}>' + pay_envelope(t_stock - .3, t_leaves, x=HKX, y=HKY, k=HKK) + '</g>'
    layers = layers_with(sc, pl, near)
    cam = [[0, cam_x(PRX + 120, PZ), cam_y(1000, PZ), 1.0], [hook_end - .3, cam_x(PRX + 90, PZ), cam_y(960, PZ), 1.16, "lin"],   # 11 Dec yt_preview: "inout" left second 6 static
           [hook_end + .5, *pcam(.36, -40, 60)[:3], "inout"], [d, *pcam(.42, -30, 40)[:3], "sine"]]
    over = [hook([[("Paid ", False), ("$10M", True), (" in stock.", False)], [("No cash leaves.", False)], [("Cost: ", False), ("$0 or $10M?", True)]],
                 at=0, d=hook_end, top=300, size=88, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("paper", t_stock - .3, .45, 0, dict(sec=.5, crisp=.7)), ("tick", t_leaves, .35, 0, dict()),
          ("hit", t_ten, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [a], cam, over), fx


def s1(b, d):
    t_zero = at_word(b, 1, "zero.", 1)
    t_adds = at_word(b, 1, "adds", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    a, pl = pres([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_zero - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PRX + 200, 700               # 11 Dec stills: at 640 the bubble hid the board's second line
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-120" cy="175" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-90" cy="135" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "no cash out", 56, TEAL, anchor="middle", family="Serif", extra=fade(t_zero - .4, .2))
               + T(0, 72, "= costs $0", 60, INK, anchor="middle", family="Serif", extra=fade(t_zero, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    sc = (T(MX + 110, MY + 54, "CASH FLOW STATEMENT", 32, INK, extra='letter-spacing="4"')
          + f'<path d="M{MX + 110},{MY + 74} L{MX + MW - 34},{MY + 74}" stroke="{INK}" stroke-width="3"/>')
    sc += T(MX + 110, MY + 150, "Net income", 44, INK, weight=600) + T(MX + 560, MY + 150, "$50M", 48, INK, anchor="end", family="Serif")
    sc += write("cf1", MX + 110, MY + 225, "+ Stock pay", 44, MUSTARD, t_adds - .2, t_adds + .3, family="Sans")
    sc += write("cf2", MX + 560, MY + 225, "+$10M", 48, MUSTARD, t_adds + .1, t_adds + .5, anchor="end")
    layers = layers_with(sc, pl, thought)
    cam = [[0, cam_x(PRX + 210, PZ), cam_y(860, PZ), 1.08], [d, cam_x(PRX + 214, PZ), cam_y(850, PZ), 1.16, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("marker", t_adds - .2, .4, 0, dict(sec=.5)), ("stamp", t_wrong, .55, 0),
          ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [a], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_new = at_word(b, 2, "new.", 2)
    t_20 = at_word(b, 2, "twenty", 2)
    t_500 = at_word(b, 2, "five", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_new - .2, st("point", head=-8, brow=.5)], [t_20, st("hold_up", head=-6, brow=.8)],
                  [t_500, st("point", head=-10, brow=.9)], [d, st("point", head=-8, brow=.7)]])
    sc = head("NEW SHARES")
    sc += f'<g {fade(t_new - .4)}>' + press(MX + 60, MY + 120, t_new, t_500 + .9) + '</g>'
    sc += write("n0", MX + 60, MY + 400, "$10M / $20 =", 56, INK, t_20 - .1, t_20 + .6, family="Sans")
    sc += write("n1", MX + 440, MY + 400, "500,000", 72, RED, t_500, t_500 + .6)
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.36, -60, 90)], [t_20, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("clank", t_new, .4, 0, dict(pitch=140)), ("paper", t_new + .3, .35, 0, dict(sec=.4, crisp=.7)), ("paper", t_new + 1.0, .35, 0, dict(sec=.4, crisp=.7)),
          ("marker", t_20 - .1, .4, 0, dict(sec=.6)), ("hit", t_500, .4, 0, dict(pitch=262))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_paying = at_word(b, 3, "paying", 3)
    t_cash = at_word(b, 3, "cash,", 3)
    t_sell = at_word(b, 3, "selling", 3)
    t_back = at_word(b, 3, "back.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_paying, st("point", head=-8, brow=.6)], [t_sell, st("hold_up", head=-6, brow=.8)],
                  [t_back, st("point", head=-8, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = head("TWO WAYS TO PAY")
    sc += two_paths(.2, t_cash - .2, t_sell, 99)
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_back, *pcam(.48, -20, 30), "lin"], [d, *pcam(.51, -10, 20), "lin"]]
    fx = [("paper", .2, .3, 0, dict(sec=.4, crisp=.6)), ("clink", t_cash - .2, .4, 0, dict(glass=False)), ("paper", t_sell, .35, 0, dict(sec=.4, crisp=.7)),
          ("clink", t_back, .4, 0, dict(glass=False))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_way = at_word(b, 4, "way,", 4)
    t_more = at_word(b, 4, "more", 4)
    t_owners = at_word(b, 4, "owners", 4)
    t_ten = at_word(b, 4, "ten", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_way, st("point", head=-6, brow=.7)], [t_more, st("hold_up", head=-8, brow=1, mouth=1)],
                  [t_owners, st("point", head=-8, brow=.9)], [d, st("point", head=-8, brow=.7)]], steps=[[t_owners - .3, t_owners + .9, PRX + 150]])
    sc = head("TWO WAYS TO PAY")
    sc += two_paths(-5, -5, -5, t_way)
    sc += write("own", MX + 40, MY + 462, "So the owners pay $10M", 38, RED, t_ten - .2, t_ten + .5, family="Sans")
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.38, 0, 70)], [t_more, *pcam(.45, 0, 40), "lin"], [t_owners + 1.2, *pcam(.48, 0, 60), "lin"], [d, *pcam(.51, 0, 70), "lin"]]
    fx = ([("hit", t_way, .4, 0, dict(pitch=196)), ("stamp", t_more + .2, .35, 0), ("marker", t_ten - .2, .45, 0, dict(sec=.6))]
          + presenter_steps(a, d, surface="stone"))
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the owners' pie, 20M of 20.5M shares; the staff's sliver sweeps in, 100% to 97.6%."""
    t_slice = at_word(b, 5, "slice", 5)
    t_small = at_word(b, 5, "smaller.", 5)
    t_real = at_word(b, 5, "real", 5)
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_slice - .2, st("point", head=-8, brow=.8)], [t_small, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_real, st("point", head=-10, brow=.9)], [d, st("point", head=-8, brow=.7)]])
    cx, cy = MX + 230, MY + 270
    sc = head("THE OWNERS' SLICE")
    sc += slice_pie(cx, cy, 140, t_slice)
    sc += T(cx + 210, MY + 170, "BEFORE", 30, INK, extra='letter-spacing="3" opacity=".7"')
    sc += T(cx + 210, MY + 240, "100%", 64, TEAL, family="Serif")
    sc += T(cx + 210, MY + 310, "AFTER", 30, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_small - .3)}')
    sc += write("af", cx + 210, MY + 380, "97.6%", 64, RED, t_small - .2, t_small + .3)
    sc += write("rc", cx + 400, MY + 380, "REAL COST", 34, RED, t_real, t_real + .4, family="Sans")
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.44, 0, 50)], [t_small, *pcam(.47, 0, 40), "lin"], [d, *board_presenter_cam(ANC["screen"], .58, 10, 70), "inout"]]
    fx = [("marker", t_slice - .1, .3, 0, dict(sec=.5)), ("hit", t_small - .2, .5, 0, dict(pitch=147)), ("stamp", t_real, .35, 0)]
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_forty = at_word(b, 6, "forty", 6)
    t_many = at_word(b, 6, "shares?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_many, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "$10M of stock at $40", 62, INK, t_forty - .2, t_forty + .6)
    sc += write("y1", MX + 60, MY + 320, "= ? new shares", 76, RED, t_many - .4, t_many + .4)
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_forty - .2, .6, 0, dict(sec=.8)), ("marker", t_many - .4, .5, 0, dict(sec=.8)), ("tap", t_fol + .9, .45, .2, dict())]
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
    if "hook" in sys.argv:
        pngs = C.stills(html, [0.0, 1.0, 2.0, 3.0, 4.5, 6.0], work, "hk", W, H)
    elif "render" not in sys.argv:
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
