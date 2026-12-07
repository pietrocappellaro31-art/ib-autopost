"""
Reel, 6 Dec 2026 (posted overnight into 7 Dec, Pietro live 6 Dec 23:17 ET: "We are late. Post one today and two tonight"),
Superday in 40s #6: a company raises $100 million of new stock. How much does its enterprise value go up? The answer
most people give (by $100 million, to $600 million) is struck out: the money raised sits on the balance sheet as cash,
and enterprise value subtracts cash, so the equity added and the cash added cancel. Enterprise value stays $500
million until the money is spent on something that earns more. A classic technical every banking candidate is asked
("what happens to enterprise value when a company issues shares?").

Set: the vault (reel_film.vault), with today's visual improvement: dust turning in the lamps' light and a security
camera panning on the wall (ambient motion through the hook). The board draws the enterprise value bridge as two stacked
columns (BEFORE, AFTER): equity value and debt stack up, cash is cut off the top (hatched), and a dashed line marks
enterprise value at $500M across both. The new shares' cash lands on the counting table as bundles.

Narrator: voice_clone.reel_voice("2026-12-06", "B") = HEART (the EMMA vs HEART test; this is 6 Dec's slot B Reel,
posted late). No subtitles. The follow ask said in the last line and shown. The company and every amount are invented
(an example, not advice); new shares sold at the market price, no fees (said in the caption).

Every number worked (checked in _check()):
    Before   equity value $400M + debt $150M - cash $50M        = EV $500M
    Raise    new shares sold for $100M: equity value 400 + 100   = $500M; cash 50 + 100 = $150M
    After    equity value $500M + debt $150M - cash $150M       = EV $500M (wrong answer: $600M)
Close (asked, not answered): the $100M repays debt instead: equity 500 + debt 50 - cash 50 = EV $500M (still).
Comment bonus: the same company buys back $40M of its shares with cash: equity 360 + 150 - 10 = $500M.

Hook candidates (6 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "A company raises $100M. Enterprise value goes up zero. Why?"    clash 5, number 5, you 2, length 5, send 4 = 21
    2. "Issue $100M of stock: what happens to enterprise value?"        clash 2, number 5, you 2, length 5, send 3 = 17
    3. "Your interviewer: shares issued, does EV change?"               clash 3, number 0, you 4, length 5, send 3 = 15
Chosen: 1 (performance.md 6 Dec: every breakout opens on a dollar amount and a question; the best watch, #2's 16.4 s,
had an 11-word hook, #4's 22-word hook held 10.5 s: today's other improvement keeps the hook at 12 words or fewer).

    python3 build/reelf_ev_raise.py            stills (fast look)
    python3 build/reelf_ev_raise.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w6-ev-raise"
SERIES = "#6"
VOICE = reel_voice("2026-12-06", "B")
LINES = [
    "A company raises a hundred million. Enterprise value goes up zero. Why?",
    "Most people say it's now worth a hundred million more. That's wrong.",
    "Before: shares worth four hundred million, plus a hundred and fifty of debt, minus fifty of cash. "
    "Enterprise value: five hundred.",
    "Now it sells new shares for a hundred million. Equity value goes up by a hundred.",
    "But that money sits in the bank as cash, and enterprise value subtracts cash.",
    "Five hundred, plus a hundred and fifty, minus a hundred and fifty. Still five hundred million.",
    "Your turn: if it used the money to pay off debt, what's enterprise value? Comment below, and follow for a new "
    "interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where she stands
PXM = .46                         # board units per $1M: $650M = 299
BASE = MY + 400
BX, AX, CW = MX + 120, MX + 470, 190      # the BEFORE and AFTER columns
EVY = BASE - 500 * PXM


def _check():
    eq0, debt, cash0, raise_ = 400, 150, 50, 100
    ev0 = eq0 + debt - cash0
    assert ev0 == 500
    eq1, cash1 = eq0 + raise_, cash0 + raise_
    assert (eq1, cash1) == (500, 150)
    ev1 = eq1 + debt - cash1
    assert ev1 == 500 and ev0 + raise_ == 600
    assert eq1 + (debt - raise_) - (cash1 - raise_) == 500       # the close: repay debt
    assert (eq0 - 40) + debt - (cash0 - 40) == 500                # the bonus: a $40M buyback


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


def set_layers(board, woman, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(.8, woman["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def woman(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"lw{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=7, scale=1.0)


def board_cam(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .37, 3)   # 6 Dec: .40 cut the cash labels at the board's edges


def two_shot(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx, .5), cam_y(MY + MH / 2 + 170 + dy, .5), round(zoom * .52, 3)


def seg(x, lo, hi, col, label, t, lab_col="#fff", size=40):
    """One block of a stacked bar from $lo to $hi (millions), rising from the bottom at shot second t."""
    y, h = BASE - hi * PXM, (hi - lo) * PXM
    grow = C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + .45, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(x, y, CW, h, col, rx=3, sw=3)
            + T(x + CW / 2, y + h / 2 + size * .36, label, size, lab_col, anchor="middle", family="Serif") + '</g>')


def stack(x, n, col, label, t=None, away=None, keep=0):
    """n cash bundles on the counting table (z .86); at `away` the top n - keep bundles slide off to the right and
    fade (paid back)."""
    s = ""
    for k in range(n):
        b = _r(x, 905 - 26 * (k + 1), 170, 24, col, rx=3, sw=2.6) + f'<rect x="{x + 70}" y="{905 - 26 * (k + 1)}" width="30" height="24" fill="#F2E6C8" stroke="{INK}" stroke-width="2"/>'
        if away is not None and k >= keep:
            ta = away + (k - keep) * .08
            b = f'<g {C.kv(translate=[[0, 0, 0], [ta, 0, 0], [ta + .6, 420, -30, "inout"]], opacity=[[0, 1], [ta + .4, 1], [ta + .7, 0]])}>{b}</g>'
        s += b
    s += T(x + 85, 905 - 26 * (keep if away is not None else n) - 16, label, 32, INK, anchor="middle", family="Serif") if away is None else ""
    return s if t is None else f'<g {fade(t)}>{s}</g>'


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


def cut(x, lo, hi, t, amount, label_x, label_anchor="start"):
    """Cash taken off the top of a column: a pale dashed cover from $lo to $hi with a two-line '- cash / amount' label
    beside it (6 Dec stills: one-line labels between the columns collided)."""
    y, h = BASE - hi * PXM, (hi - lo) * PXM
    yc = y + h / 2
    return (f'<g {fade(t, .3)}><rect x="{x - 6}" y="{y}" width="{CW + 12}" height="{h}" fill="#F4EFE6" fill-opacity=".72" '
            f'stroke="{GREEN}" stroke-width="5" stroke-dasharray="12 8"/>'
            + T(label_x, yc - 4, "- cash", 30, GREEN, anchor=label_anchor, family="Serif")
            + T(label_x, yc + 30, amount, 30, GREEN, anchor=label_anchor, family="Serif") + '</g>')


def chart(t_axes, b_eq=None, b_debt=None, b_cash=None, b_ev=None, a_old=None, a_new=None, a_cash=None, a_ev=None, total=None):
    """The enterprise value bridge on the ledger board: BEFORE and AFTER columns; each argument is the shot second its
    piece lands (None: not yet, negative: already there)."""
    out = f'<path d="M{MX + 60},{BASE} L{MX + MW - 60},{BASE}" stroke="{INK}" stroke-width="4" {fade(t_axes)}/>'
    out += T(BX + CW / 2, BASE + 38, "BEFORE", 28, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t_axes)}')
    out += T(AX + CW / 2, BASE + 38, "AFTER", 28, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t_axes)}')
    if b_eq is not None:
        out += seg(BX, 0, 400, TEAL, "equity 400", b_eq, size=34)
    if b_debt is not None:
        out += seg(BX, 400, 550, RED, "debt 150", b_debt, size=30)
    if b_cash is not None:
        out += cut(BX, 500, 550, b_cash, "50", BX - 14, label_anchor="end")
    if b_ev is not None:
        out += (f'<g {fade(b_ev)}><path d="M{MX + 40},{EVY} L{MX + MW - 40},{EVY}" stroke="{GREEN}" stroke-width="5" stroke-dasharray="16 10"/>'
                + T((BX + CW + AX) / 2, EVY + 40, "EV 500", 32, GREEN, anchor="middle", family="Serif") + '</g>')
    if a_old is not None:
        out += seg(AX, 0, 400, TEAL, "equity 400", a_old, size=34) + seg(AX, 400, 550, RED, "debt 150", a_old + .15, size=30)
    if a_new is not None:
        out += seg(AX, 550, 650, MUSTARD, "+100 new", a_new, lab_col=INK, size=30)
    if a_cash is not None:
        out += cut(AX, 500, 650, a_cash, "150", AX + CW + 14)
    if total is not None:
        out += write("tot", AX + CW / 2, BASE - 650 * PXM - 18, "$500M", 64, GREEN, total, total + .5, anchor="middle")
    return out


CASH_X = HX - 120


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_100 = at_word(b, 0, "hundred", 0)
    t_zero = at_word(b, 0, "zero.", 0)
    t_why = at_word(b, 0, "why?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [t_100, st("point", head=-6, brow=.5)], [t_zero, st("hold_up", head=-4, brow=.9)],
                [t_why, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_why + .45)
    sc = head("THE RAISE")
    sc += T(MX + 60, MY + 150, "NEW SHARES SOLD", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "+$100M", 96, GREEN, max(t_100, hook_end), max(t_100, hook_end) + .5)
    sc += T(MX + 470, MY + 150, "ENTERPRISE VALUE", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 470, MY + 250, "+$0?", 96, RED, max(t_zero, hook_end + .2), max(t_zero, hook_end + .2) + .4)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.06, 0, 30), "sine"]]
    over = [hook([[("Raises ", False), ("$100M.", True)], [("Enterprise value", False)], [("goes up ", False), ("$0?", True)]],
                 at=0, d=hook_end, top=300, size=96, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_100, .3, 0, dict(pitch=196)), ("hit", t_zero, .3, 0, dict(pitch=262)),
          ("hit", t_why, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_100 = at_word(b, 1, "hundred", 1)
    t_more = at_word(b, 1, "more.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_100, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_100 - .4, 0], [t_100 - .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_100 - .4, tx, ty + 20, 0, .42], [t_100, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "EV + $100M", 56, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "= $600M", 60, INK, anchor="middle", family="Serif", extra=fade(t_more - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_100, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_four = at_word(b, 2, "four", 2)
    t_debt = at_word(b, 2, "debt,", 2)
    t_cash = at_word(b, 2, "cash.", 2)
    t_five = at_word(b, 2, "five", 2)
    wm = woman([[0, st("relaxed", head=-6)], [t_four, st("point", head=-6, brow=.5)], [t_cash, st("reach", head=2)], [t_five, st("hold_up", head=-6, brow=.6)],
                [d, st("hold_up", head=-8, brow=.5)]])
    sc = head("ENTERPRISE VALUE") + chart(.05, b_eq=t_four - .1, b_debt=t_debt - .4, b_cash=t_cash - .2, b_ev=t_five - .1)
    layers = set_layers(sc, wm)
    cam = [[0, *two_shot(.95, 40, 20)], [t_debt, *board_cam(1.0, -100, 40), "inout"], [d, *board_cam(1.08, -60, 30), "sine"]]
    fx = [("marker", .05, .4, 0, dict(sec=.5)), ("hit", t_four, .3, 0, dict(pitch=131)), ("tap", t_debt - .3, .3, 0, dict()),
          ("paper", t_cash - .2, .4, 0, dict(sec=.4, crisp=.6)), ("hit", t_five, .4, 0, dict(pitch=196))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s3(b, d):
    t_sells = at_word(b, 3, "sells", 3)
    t_eq = at_word(b, 3, "equity", 3)
    t_up = at_word(b, 3, "up", 3)
    wm = woman([[0, st("relaxed", head=-4)], [t_sells, st("reach", head=2)], [t_eq, st("point", head=-6, brow=.5)], [d, st("point", head=-8, brow=.6)]])
    sc = head("NEW SHARES: +$100M") + chart(-5, b_eq=-5, b_debt=-5, b_cash=-5, b_ev=-5, a_old=.1, a_new=t_up)
    layers = set_layers(sc, wm, table_extra=stack(CASH_X, 4, "#7DBF8A", "NEW CASH", t=t_sells + .2))
    cam = [[0, *two_shot(.95, 20, 40)], [t_eq, *board_cam(1.0, 0, 30), "inout"], [d, *board_cam(1.08, 20, 20), "lin"]]
    fx = [("clink", t_sells + .2, .45, 0, dict(glass=False)), ("marker", .1, .4, 0, dict(sec=.5)), ("hit", t_up + .1, .45, 0, dict(pitch=262))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s4(b, d):
    t_bank = at_word(b, 4, "bank", 4)
    t_cash = at_word(b, 4, "cash,", 4)
    t_sub = at_word(b, 4, "subtracts", 4)
    wm = woman([[0, st("relaxed", head=-4)], [t_bank, st("reach", head=2)], [t_sub, st("point", head=-6, brow=.8)], [d, st("point", head=-8, brow=.6)]])
    sc = head("BUT IT SITS AS CASH") + chart(-5, b_eq=-5, b_debt=-5, b_cash=-5, b_ev=-5, a_old=-5, a_new=-5, a_cash=t_sub)
    table = stack(CASH_X, 4, "#7DBF8A", "NEW CASH")
    table += f'<g {fade(t_cash, .3)}>' + T(CASH_X + 85, 905 - 26 * 4 - 56, "IN THE BANK", 26, GREEN, anchor="middle", extra='letter-spacing="2"') + '</g>'
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, *two_shot(.98, 80, 30)], [t_cash, *board_cam(1.04, 10, 20), "inout"], [d, *board_cam(1.1, 30, 10), "lin"]]
    fx = [("clink", t_bank, .35, 0, dict(glass=False)), ("paper", t_sub, .5, 0, dict(sec=.6, crisp=.6)), ("marker", t_sub + .2, .4, 0, dict(sec=.5))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on her face under the board: the AFTER column ends on the same $500M line."""
    t_minus = at_word(b, 5, "minus", 5)
    t_still = at_word(b, 5, "still", 5)
    t_500 = at_word(b, 5, "five", 5, nth=2)
    wm = woman([[0, st("relaxed", head=-6, brow=.4)], [t_minus, st("point", head=-6, brow=.6)], [t_still - .2, st("hold_up", head=-6, brow=1, mouth=1)],
                [d, st("cheer", head=-4, brow=.8, mouth=1)]])
    sc = head("AFTER THE RAISE") + chart(-5, b_eq=-5, b_debt=-5, b_cash=-5, b_ev=-5, a_old=-5, a_new=-5, a_cash=-5, total=t_500 - .1)
    layers = set_layers(sc, wm, table_extra=stack(CASH_X, 4, "#7DBF8A", "NEW CASH"))
    # 6 Dec (yt_preview --clip, first render): second 32 read static (the camera eased into the hold); now it travels
    # all through the payoff
    cam = [[0, *two_shot(.92, -30, -40)], [t_500 + .2, *two_shot(1.08, -10, -10), "lin"],
           [d, cam_x(PX_ + 255, .8), cam_y(645, .8), .9, "inout"]]
    fx = [("marker", t_minus, .4, 0, dict(sec=.5)), ("hit", t_500, .55, 0, dict(pitch=196)), ("stamp", t_500 + .5, .35, 0)]
    return shot(d, layers, [wm], cam, []), fx


def s6(b, d):
    t_debt = at_word(b, 6, "debt,", 6)
    t_val = at_word(b, 6, "value?", 6)
    wm = woman([[0, st("relaxed", head=0)], [.4, st("point", head=-6, brow=.6)], [t_val, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 190, "$100M repays debt", 66, INK, t_debt - .5, t_debt + .3)
    sc += write("q1", MX + 60, MY + 300, "instead of cash", 56, TEAL, t_debt + .4, t_debt + 1.0)
    sc += write("q2", MX + 60, MY + 410, "EV = ?", 80, RED, t_val - .3, t_val + .4)
    layers = set_layers(sc, wm, table_extra=stack(CASH_X, 4, "#7DBF8A", "NEW CASH"))
    cam = [[0, *board_cam(.78, -40, 140)], [d, *board_cam(1.1, 30, 90), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_debt - .5, .5, 0, dict(sec=.8)), ("marker", t_val - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [wm], cam, [follow_ask(t_fol, d)]), fx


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
