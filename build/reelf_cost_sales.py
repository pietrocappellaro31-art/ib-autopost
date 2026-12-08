"""
Reel, 8 Dec 2026, slot A (12:30 ET), Superday in 40s #9: ten million more sales, or ten million less costs. Which is
worth more? The answer most people give (the same ten million, the same value) is struck out: new sales come with
costs, so at a 20% margin $10M of sales leaves $2M of profit, while a $10M cost cut is $10M of profit; buyers pay a
multiple of profit, so at 10x the sales are worth $20M and the cost cut $100M, five times more. The M&A classic behind
it: "why do buyers trust cost synergies more than revenue synergies?"

Set: the deal room (reel_film.deal_room), presenter framing in every board shot. Today's VISUAL improvement: the
presenter WALKS (reel_film.presenter(steps=...): legs on the gait, the shadow following, footsteps on the track) toward
the board as the payoff lands, the 7 Dec open item for the payoff hold (lowest motion 0.94 on #8); plus a new drawn
diagram: two profit bars where the sales bar's costs peel off and fall away, leaving $2M against the cost cut's $10M,
and bundles of cash counted onto the table (2 against 10).

Narrator: voice_clone.reel_voice("2026-12-08", "A") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said in
the last line and shown. The company and every amount are invented (an example, not advice): the 20% margin is this
example's, the new sales are assumed to earn the same margin, and 10x is the example's multiple, not a market figure.

Every number worked (checked in _check()):
    New sales     $10M x 20% margin              = $2M of profit (EBITDA); costs $8M
    Cost cut      $10M less costs                = $10M of profit
    Value at 10x  $2M x 10 = $20M;  $10M x 10    = $100M;  100 / 20 = 5 times more
Close (asked, not answered): new sales to match the cost cut: 10 / 20% = $50M.
Comment bonus: at a 40% margin? $4M of profit, worth $40M.

Hook candidates (8 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Ten million more sales, or ten million less costs. Which is worth more?"  clash 4, number 5, you 2, length 5, send 4 = 20
    2. "Your interviewer: revenue synergies or cost synergies?"                    clash 2, number 0, you 4, length 5, send 3 = 14
    3. "A cost cut worth five times the same sales. How?"                         clash 4, number 3, you 1, length 5, send 3 = 16
Chosen: 1 (a two-amount choice, the shape of the best average watch so far, the perpetuity's 18.4 s; 13 spoken words).

    python3 build/reelf_cost_sales.py            stills (fast look)
    python3 build/reelf_cost_sales.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-cost-sales"
SERIES = "#9"
VOICE = reel_voice("2026-12-08", "A")
LINES = [
    "Ten million more sales, or ten million less costs. Which is worth more?",
    "Most people say it's the same. That's wrong.",
    "Sales come with costs. At a twenty percent margin, ten million of sales leaves two million of profit.",
    "A cost cut has no costs. All ten million is profit.",
    "But buyers pay a multiple of profit. At ten times, two million is worth twenty.",
    "Ten million is worth a hundred. Five times more. That's why bankers trust cost cuts.",
    "Your turn: how much new sales would match it? Comment below, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where she stands behind the table (hook and close-ups)
PRX = 620                         # where she stands as the presenter, in front of the table (board shots)
PXM = 24                          # board px per $1M of profit: $10M = 240
BASE = MY + 410
LX, RX, CW = MX + 110, MX + 470, 180


def _check():
    sales, margin, cut, mult = 10, .20, 10, 10
    p_sales = sales * margin
    assert abs(p_sales - 2) < 1e-9 and abs(sales - p_sales - 8) < 1e-9
    p_cut = cut
    v_sales, v_cut = p_sales * mult, p_cut * mult
    assert abs(v_sales - 20) < 1e-9 and v_cut == 100 and abs(v_cut / v_sales - 5) < 1e-9
    assert abs(cut / margin - 50) < 1e-9                           # the close
    assert abs(sales * .40 - 4) < 1e-9 and abs(sales * .40 * mult - 40) < 1e-9   # the bonus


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


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def woman(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"cs{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=9, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"cp{_N[0]}", LOOK, PRX, pose, seed=9, steps=steps)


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


def bar(x, lo, hi, col, label, t, lab_col="#fff", size=34):
    y, h = BASE - hi * PXM, (hi - lo) * PXM
    grow = C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + .45, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(x, y, CW, h, col, rx=3, sw=3)
            + (T(x + CW / 2, y + h / 2 + size * .36, label, size, lab_col, anchor="middle", family="Serif") if label else "") + '</g>')


def fall(inner, t):
    """The costs block drops off the bar and fades (they eat the sales)."""
    return f'<g {C.kv(translate=[[0, 0, 0], [t, 0, 0], [t + .6, -30, 180, "in"]], opacity=[[0, 1], [t + .3, 1], [t + .6, 0]])}>{inner}</g>'


def axis(t):
    return f'<path d="M{MX + 50},{BASE} L{MX + 740},{BASE}" stroke="{INK}" stroke-width="4" {fade(t)}/>'


def sales_col(t_base, t_grow=None, t_peel=None, show_profit=False):
    """NEW SALES: a $10M bar, the bottom $8M is costs (red) that peel off at t_peel, leaving $2M of profit (green)."""
    out = T(LX + CW / 2, BASE + 40, "NEW SALES", 28, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_base)}')
    if t_grow is not None:
        costs = bar(LX, 2, 10, RED, "costs $8M", t_grow, size=30)
        out += fall(costs, t_peel) if t_peel is not None else costs
        out += bar(LX, 0, 2, GREEN, "", t_grow)
    if show_profit:
        out += f'<g {fade(t_peel + .5 if t_peel and t_peel > 0 else -5)}>' + T(LX + CW + 16, BASE - 12, "$2M", 40, GREEN, family="Serif") + '</g>'
    return out


def cut_col(t_base, t_grow=None):
    out = T(RX + CW / 2, BASE + 40, "COST CUT", 28, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_base)}')
    if t_grow is not None:
        out += bar(RX, 0, 10, GREEN, "$10M", t_grow, size=44)
    return out


def bundles(n, t=None, x=None, label=""):
    """n bundles of cash on the table top, counted on one by one from t (shot s)."""
    x = HX + 200 if x is None else x
    out = ""
    for k in range(n):
        b = (_r(x, 905 - 22 * (k + 1), 150, 20, "#7DBF8A", rx=3, sw=2.4)
             + f'<rect x="{x + 60}" y="{905 - 22 * (k + 1)}" width="28" height="20" fill="#F2E6C8" stroke="{INK}" stroke-width="2"/>')
        out += b if t is None else f'<g {C.kv(opacity=[[0, 0], [t + k * .09, 0], [t + k * .09 + .06, 1]], translate=[[0, 0, -40], [t + k * .09, 0, -40], [t + k * .09 + .12, 0, 0, "out"]])}>{b}</g>'
    if label:
        out += T(x + 75, 975, label, 30, "#F2E6C8", anchor="middle", family="Serif", extra=fade(t if t is not None else -5))
    return out


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_sales = at_word(b, 0, "sales,", 0)
    t_costs = at_word(b, 0, "costs.", 0)
    t_more = at_word(b, 0, "more?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [.2, st("point", head=-6, brow=.5)], [t_sales, st("hold_up", head=-4, brow=.7)],
                [t_costs, st("reach", head=-2, brow=.9)], [t_more, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_more + .45)
    sc = head("TWO WAYS TO ADD $10M")
    sc += T(MX + 60, MY + 150, "SALES", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "+$10M", 96, GREEN, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "COSTS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "-$10M", 96, TEAL, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Worth more = ?", 74, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$10M", True), (" more sales,", False)], [("or ", False), ("$10M", True), (" less costs?", False)], [("Which is ", False), ("worth more?", True)]],
                 at=0, d=hook_end, top=300, size=84, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_sales, .3, 0, dict(pitch=196)), ("hit", t_costs, .3, 0, dict(pitch=262)),
          ("hit", t_more, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_same = at_word(b, 1, "same.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_same - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "$10M = $10M", 58, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "same value", 48, INK, anchor="middle", family="Serif", extra=fade(t_same - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.62, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_costs = at_word(b, 2, "costs.", 2)
    t_twenty = at_word(b, 2, "twenty", 2)
    t_ten = at_word(b, 2, "ten", 2)
    t_two = at_word(b, 2, "two", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_costs, st("point", head=-8, brow=.5)], [t_twenty, st("hold_up", head=-6, brow=.7)],
                  [t_two, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("NEW SALES")
    sc += write("m0", MX + 60, MY + 130, "margin 20%", 40, INK, t_twenty - .1, t_twenty + .5, family="Sans")
    sc += axis(t_ten - .6) + sales_col(t_ten - .6, t_grow=t_ten - .2, t_peel=t_two - .5, show_profit=True)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -60, 90)], [t_two, *pcam(.47, -30, 30), "lin"], [d, *pcam(.51, -10, 20), "lin"]]   # 8 Dec yt_preview: seconds 7, then 8, static on eased keys; one linear push
    fx = [("marker", t_twenty - .1, .5, 0, dict(sec=.6)), ("hit", t_ten - .2, .35, 0, dict(pitch=196)), ("paper", t_two - .5, .45, 0, dict(sec=.5, crisp=.7)),
          ("clank", t_two - .05, .3, 0, dict(pitch=180))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_cut = at_word(b, 3, "cut", 3)
    t_all = at_word(b, 3, "all", 3)
    t_profit = at_word(b, 3, "profit.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_cut, st("point", head=-8, brow=.6)], [t_all, st("hold_up", head=-6, brow=.9, mouth=1)], [d, st("hold_up", head=-6, brow=.7)]])
    sc = head("COST CUT")
    sc += axis(-5) + sales_col(-5, t_grow=-5, t_peel=-5, show_profit=True)
    sc += cut_col(t_cut - .2, t_grow=t_all - .1)
    sc += write("c0", RX + CW / 2, BASE - 10 * PXM - 22, "no costs", 34, RED, t_profit - .2, t_profit + .3, anchor="middle", family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_profit, *pcam(.48, -10, 30), "inout"], [d, *pcam(.51, 0, 20), "lin"]]
    fx = [("marker", t_cut - .2, .4, 0, dict(sec=.5)), ("hit", t_all, .45, 0, dict(pitch=262)), ("marker", t_profit - .2, .35, 0, dict(sec=.4))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_mult = at_word(b, 4, "multiple", 4)
    t_times = at_word(b, 4, "times,", 4)
    t_20 = at_word(b, 4, "twenty.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_mult, st("point", head=-6, brow=.6)], [t_times, st("hold_up", head=-8, brow=.9)], [d, st("point", head=-8, brow=.7)]])
    sc = head("BUYERS PAY 10x PROFIT")
    sc += axis(-5) + sales_col(-5, t_grow=-5, t_peel=-5, show_profit=True) + cut_col(-5, t_grow=-5)
    sc += write("x10", MX + 250, MY + 150, "x10", 60, RED, t_times - .3, t_times + .2, anchor="middle")   # 8 Dec stills: at the right edge it was cut by the pan
    sc += write("v20", LX + CW / 2, BASE - 2 * PXM - 30, "$20M", 64, GREEN, t_20 - .3, t_20 + .2, anchor="middle")
    layers = pres_layers(sc, pl, table_extra=bundles(2, t_20 - .2, x=HX + 120, label="$20M"))
    cam = [[0, *pcam(.40, -20, 40)], [t_times, *pcam(.46, -40, 60), "inout"], [d, *pcam(.50, -50, 90), "lin"]]
    fx = [("marker", t_mult, .4, 0, dict(sec=.5)), ("marker", t_times - .3, .4, 0, dict(sec=.4)), ("clink", t_20 - .2, .4, 0, dict(glass=False)),
          ("hit", t_20, .35, 0, dict(pitch=196))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the cost cut's $100M, ten bundles counted onto the table, and she STEPS toward the board (8 Dec)."""
    t_hund = at_word(b, 5, "hundred.", 5)
    t_five = at_word(b, 5, "five", 5)
    t_trust = at_word(b, 5, "trust", 5)
    walk = [[t_five - .1, t_five + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_hund - .3, st("point", head=-8, brow=.6)], [t_five, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_trust, st("point", head=-10, brow=.8, mouth=1)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("5 TIMES MORE")
    sc += axis(-5) + sales_col(-5, t_grow=-5, t_peel=-5, show_profit=True) + cut_col(-5, t_grow=-5)
    sc += T(MX + 250, MY + 150, "x10", 60, RED, anchor="middle", family="Serif")   # 8 Dec stills: at MX + 380 it ran into the $100M ring
    sc += write("five", MX + 380, MY + 300, "5x", 96, GREEN, t_five, t_five + .3, anchor="middle")   # on the board: the stamp sat on her face at the push-in
    sc += T(LX + CW / 2, BASE - 2 * PXM - 30, "$20M", 64, GREEN, anchor="middle", family="Serif")
    sc += write("v100", RX + CW / 2, BASE - 10 * PXM - 26, "$100M", 64, GREEN, t_hund - .4, t_hund + .1, anchor="middle")
    sc += (f'<ellipse cx="{RX + CW / 2}" cy="{BASE - 10 * PXM - 46}" rx="150" ry="56" fill="none" stroke="{RED}" stroke-width="7" '
           f'{C.kv(dash=[[0, 0], [t_five, 0], [t_five + .5, 1]])}/>')
    table = bundles(2, x=HX + 120, label="$20M") + bundles(10, t_hund - .4, x=HX + 330, label="$100M")
    layers = pres_layers(sc, pl, table_extra=table)
    cam = [[0, *pcam(.42, -20, 40)], [t_five, *pcam(.47, 0, 30), "lin"], [d, *board_presenter_cam(ANC["screen"], .62, 30, 60), "inout"]]   # 8 Dec stills: .70 / -120 cut the $100M off the right
    fx = [("clink", t_hund - .4, .4, 0, dict(glass=False)), ("clink", t_hund, .3, .2, dict(glass=False)), ("hit", t_five, .5, 0, dict(pitch=147)),
          ("marker", t_five, .4, 0, dict(sec=.5))] + presenter_steps(a, d)
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_much = at_word(b, 6, "much", 6)
    t_match = at_word(b, 6, "match", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_match, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "Match $10M cut:", 66, INK, t_much - .3, t_much + .6)
    sc += write("y1", MX + 60, MY + 320, "New sales = ?", 80, RED, t_match - .2, t_match + .5)
    layers = pres_layers(sc, pl, table_extra=bundles(2, x=HX + 120) + bundles(10, x=HX + 330))
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_much - .3, .6, 0, dict(sec=.9)), ("marker", t_match - .2, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
        pngs = C.stills(html, [0.0] + mids, work, "still", W, H)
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
