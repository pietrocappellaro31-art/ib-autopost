"""
Reel, 5 Dec 2026 (slot B, 18:00 ET), Superday in 40s #4: a buyout fund can sell a company for $600 million in five
years and wants three times its money. What can it pay today? The answer most people give (600 / 3 = $200 million)
is struck out: the fund borrows $300 million of the price, the company's own cash pays half of that back over the five
years, so $150 million of debt is left at the sale and the fund keeps $450 million. Three times its money means the
fund puts in $150 million; add the $300 million it borrowed: it can pay $450 million, more than twice the naive answer.
The reason buyout funds use debt, and the "paper LBO" every private equity and banking candidate is asked.

Set: the vault (reel_film.vault), a stacked-bar drawing on the ledger board (today: debt + fund; year 5: debt left +
the fund's share), the loan as cash bundles on the counting table, half of them carried back as it is repaid.

Narrator: voice_clone.reel_voice("2026-12-05", "B") = EMMA (the EMMA vs HEART test, 4 Dec to 3 Jan). No subtitles. The
follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py). The fund, the company and every amount are invented (an example, not
advice); simplified as labelled in the caption: no fees, no interest shown separately (the $150M repaid is the cash
left after interest), no dividends before the sale.

Every number worked (checked in _check()):
    Sale in 5 years                  $600M
    Debt today                       $300M; repaid from the company's cash: half, $150M; left at the sale $150M
    Fund's share at the sale         600 - 150 = $450M
    3x its money                     450 / 3 = $150M put in today
    Price today                      150 + 300 = $450M (wrong answer 600 / 3 = $200M; 450 / 200 = 2.25x as much)
Close (asked, not answered): 2x its money: 450 / 2 = 225 + 300 = $525M.
Comment bonus: no debt at all: 600 / 3 = $200M (the wrong answer is the all-equity answer).

Hook candidates (5 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Sell for $600M in 5 years. Want 3x. What can you pay today?"     clash 4, number 5, you 4, length 4, send 5 = 22
    2. "A buyout fund wants 3x. Why does it pay $450M, not $200M?"       gives the answer in 2 s
    3. "The paper LBO every PE interview asks."                          clash 2, number 0, you 2, length 5, send 4 = 13
Chosen: 1, said as the fund's question (performance.md 4 Dec: breakouts open on dollar amounts and an interview question).

    python3 build/reelf_lbo_price.py            stills (fast look)
    python3 build/reelf_lbo_price.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w6-lbo-price"
SERIES = "#4"
VOICE = reel_voice("2026-12-05", "B")
LINES = [
    "A buyout fund can sell this company for six hundred million in five years. It wants three times its money. "
    "What can it pay today?",
    "Most people say six hundred over three: two hundred million. That's wrong.",
    "The fund borrows three hundred million. The company's cash pays back half.",
    "So at the sale, a hundred and fifty million of debt is left. The fund keeps four hundred and fifty.",
    "Three times its money: it puts in just a hundred and fifty.",
    "Plus the three hundred it borrowed. It can pay four hundred and fifty million.",
    "Your turn: if it wants two times its money, what can it pay? Comment below, and follow for a new interview question "
    "every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where she stands
PXM = .52                         # board units per $1M: $600M = 312
BASE = MY + 410
TX, YX, CW = MX + 110, MX + 470, 200      # the TODAY and YEAR 5 columns


def _check():
    sale, debt0, repaid, mult = 600, 300, 150, 3
    assert repaid == debt0 / 2
    debt5 = debt0 - repaid
    fund5 = sale - debt5
    assert (debt5, fund5) == (150, 450)
    fund0 = fund5 / mult
    assert fund0 == 150 and fund0 + debt0 == 450
    assert sale / mult == 200 and 450 / 200 == 2.25
    assert fund5 / 2 + debt0 == 525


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
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .40, 3)


def two_shot(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx, .5), cam_y(MY + MH / 2 + 170 + dy, .5), round(zoom * .52, 3)


def seg(x, lo, hi, col, label, t, lab_col="#fff", size=40):
    """One block of a stacked bar from $lo to $hi (millions), rising from the bottom at shot second t."""
    y, h = BASE - hi * PXM, (hi - lo) * PXM
    grow = C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + .45, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(x, y, CW, h, col, rx=3, sw=3)
            + T(x + CW / 2, y + h / 2 + size * .36, label, size, lab_col, anchor="middle", family="Serif") + '</g>')


def chart(t_axes, debt0=None, repaid=None, fund5=None, fund0=None, total0=None, ghost=None):
    """The two columns on the ledger board; each argument is the shot second its piece lands (None: not yet,
    negative: already there)."""
    out = f'<path d="M{MX + 60},{BASE} L{MX + MW - 60},{BASE}" stroke="{INK}" stroke-width="4" {fade(t_axes)}/>'
    out += T(TX + CW / 2, BASE + 38, "TODAY", 28, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t_axes)}')
    out += T(YX + CW / 2, BASE + 38, "YEAR 5", 28, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t_axes)}')
    if ghost is not None:      # the sale, as a dashed outline of $600M in year 5
        out += (f'<g {fade(ghost)}><rect x="{YX}" y="{BASE - 600 * PXM}" width="{CW}" height="{600 * PXM}" fill="none" stroke="{INK}" '
                f'stroke-width="4" stroke-dasharray="14 9"/>' + T(YX + CW + 14, BASE - 600 * PXM + 30, "$600M", 34, INK, family="Serif") + '</g>')
    if debt0 is not None:
        out += seg(TX, 0, 300, RED, "debt 300", debt0, size=36)
    if repaid is not None:
        out += seg(YX, 0, 150, RED, "debt 150", repaid, size=32)
        out += (f'<g {fade(repaid + .4)}><path d="M{TX + CW + 10},{BASE - 300 * PXM} L{YX - 10},{BASE - 150 * PXM}" stroke="{RED}" '
                f'stroke-width="4" stroke-dasharray="10 7"/>' + T((TX + CW + YX) / 2, BASE - 250 * PXM - 6, "half repaid", 26, RED, anchor="middle") + '</g>')
    if fund5 is not None:
        out += seg(YX, 150, 600, TEAL, "fund 450", fund5, size=40)
    if fund0 is not None:
        out += seg(TX, 300, 450, TEAL, "150", fund0, size=40)
        out += (f'<g {fade(fund0 + .2)}><path d="M{YX - 10},{BASE - 380 * PXM} L{TX + CW + 10},{BASE - 375 * PXM}" stroke="{TEAL}" '
                f'stroke-width="5" marker-end=""/>' + T((TX + CW + YX) / 2, BASE - 390 * PXM - 12, "÷ 3", 40, TEAL, anchor="middle", family="Serif") + '</g>')
    if total0 is not None:
        out += write("tot", TX + CW / 2, BASE - 450 * PXM - 24, "$450M", 76, GREEN, total0, total0 + .5, anchor="middle")
    return out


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


LOAN_X = HX - 120


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_600 = at_word(b, 0, "six", 0)
    t_five = at_word(b, 0, "five", 0)
    t_three = at_word(b, 0, "three", 0)
    t_today = at_word(b, 0, "today?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [t_600, st("point", head=-6, brow=.5)], [t_three, st("hold_up", head=-4, brow=.8)],
                [t_today, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_five)
    sc = head("THE BUYOUT")
    sc += T(MX + 60, MY + 150, "SELL IN 5 YEARS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$600M", 96, GREEN, max(t_600, hook_end), max(t_600, hook_end) + .5)
    sc += T(MX + 470, MY + 150, "FUND WANTS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 470, MY + 250, "3x", 96, TEAL, max(t_three, hook_end + .2), max(t_three, hook_end + .2) + .4)
    sc += write("h2", MX + 60, MY + 390, "Pay today = ?", 80, RED, max(t_today - .3, hook_end + .5), max(t_today - .3, hook_end + .5) + .6)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, wm)
    # 5 Dec (yt_preview --clip): second 2 read static (the vault has little ambient motion under the hook), so the
    # camera pushes in on her through the hook instead of holding
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.06, 0, 30), "sine"]]
    over = [hook([[("Sell for ", False), ("$600M", True)], [("in 5 years. Want ", False), ("3x.", True)], [("Pay today?", True)]],
                 at=0, d=hook_end, top=300, size=96, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_600, .3, 0, dict(pitch=196)), ("hit", t_three, .3, 0, dict(pitch=262)),
          ("hit", t_today, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_six = at_word(b, 1, "six", 1)
    t_two = at_word(b, 1, "two", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_six, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_six - .2, 0], [t_six + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_six - .2, tx, ty + 20, 0, .42], [t_six + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "$600M ÷ 3", 56, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "= $200M", 60, INK, anchor="middle", family="Serif", extra=fade(t_two - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_six, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_borrow = at_word(b, 2, "borrows", 2)
    t_cash = at_word(b, 2, "cash", 2)
    t_half = at_word(b, 2, "half.", 2)
    wm = woman([[0, st("relaxed", head=-6)], [t_borrow, st("reach", head=2)], [t_cash, st("point", head=-6, brow=.5)], [d, st("point", head=-8, brow=.5)]])
    sc = head("WHERE THE MONEY COMES FROM") + chart(.05, debt0=t_borrow + .2, repaid=t_half, ghost=.2)
    table = stack(LOAN_X, 6, "#C98A7A", "", t=t_borrow, away=t_half, keep=3)
    table += f'<g {fade(t_borrow)}>' + T(LOAN_X + 85, 905 - 26 * 6 - 16, "LOAN", 32, RED, anchor="middle", extra='letter-spacing="3"') + '</g>'
    layers = set_layers(sc, wm, table_extra=table)
    # the camera starts on the loan landing on the table, then rises to the board
    cam = [[0, *two_shot(.95, 60, 40)], [t_cash, *two_shot(.95, 50, 0), "inout"], [d, *board_cam(.96, 0, 60), "inout"]]
    fx = [("marker", .05, .4, 0, dict(sec=.5)), ("clink", t_borrow + .1, .45, 0, dict(glass=False)), ("hit", t_borrow + .3, .35, 0, dict(pitch=131)),
          ("paper", t_half, .5, 0, dict(sec=.6, crisp=.6)), ("marker", t_half + .4, .4, 0, dict(sec=.5))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s3(b, d):
    t_sale = at_word(b, 3, "sale,", 3)
    t_left = at_word(b, 3, "left.", 3)
    t_keeps = at_word(b, 3, "keeps", 3)
    wm = woman([[0, st("relaxed", head=-4)], [t_sale, st("point", head=-6, brow=.5)], [t_keeps, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.6)]])
    sc = head("THE SALE, YEAR 5") + chart(-5, debt0=-5, repaid=-5, ghost=-5, fund5=t_keeps + .1)
    layers = set_layers(sc, wm, table_extra=stack(LOAN_X, 3, "#C98A7A", "LOAN"))
    cam = [[0, *board_cam(1.0, 60, 20)], [d, *board_cam(1.1, 120, 10), "lin"]]
    fx = [("tap", t_sale, .3, 0, dict()), ("tap", t_left, .3, 0, dict()), ("hit", t_keeps + .1, .45, 0, dict(pitch=196))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s4(b, d):
    t_three = at_word(b, 4, "three", 4)
    t_just = at_word(b, 4, "just", 4)
    wm = woman([[0, st("relaxed", head=-4)], [t_three, st("hold_up", head=-4, brow=.6)], [t_just, st("point", head=-6, brow=.8)], [d, st("point", head=-8, brow=.6)]])
    sc = head("THE FUND PUTS IN") + chart(-5, debt0=-5, repaid=-5, ghost=-5, fund5=-5, fund0=t_just)
    fund = stack(LOAN_X - 230, 3, "#7DBF8A", "FUND", t=t_just)
    layers = set_layers(sc, wm, table_extra=stack(LOAN_X, 3, "#C98A7A", "LOAN") + fund)
    cam = [[0, *board_cam(1.1, 60, 10)], [d, *board_cam(1.0, -20, 40), "lin"]]
    fx = [("marker", t_three + .5, .45, 0, dict(sec=.6)),   # 7 Dec trial: the marker on "three" masked it (master heard "Things")
           ("hit", t_just + .1, .4, 0, dict(pitch=262)), ("clink", t_just + .3, .45, 0, dict(glass=False))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on her face under the board: the TODAY column adds up to $450M."""
    t_plus = at_word(b, 5, "plus", 5)
    t_pay = at_word(b, 5, "pay", 5)
    t_450 = at_word(b, 5, "four", 5)
    wm = woman([[0, st("relaxed", head=-6, brow=.4)], [t_plus, st("point", head=-6, brow=.6)], [t_450 - .2, st("hold_up", head=-6, brow=1, mouth=1)],
                [d, st("cheer", head=-4, brow=.8, mouth=1)]])
    sc = head("WHAT IT CAN PAY TODAY") + chart(-5, debt0=-5, repaid=-5, ghost=-5, fund5=-5, fund0=-5, total0=t_450 - .1)
    sc += (f'<g {fade(t_plus)}><path d="M{TX - 20},{BASE} L{TX - 34},{BASE} L{TX - 34},{BASE - 450 * PXM} L{TX - 20},{BASE - 450 * PXM}" '
           f'fill="none" stroke="{GREEN}" stroke-width="6"/></g>')
    table = stack(LOAN_X, 3, "#C98A7A", "LOAN") + stack(LOAN_X - 230, 3, "#7DBF8A", "FUND")
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, *two_shot(.98, 0, -30)], [t_450 + .2, *two_shot(1.04, 30, -20), "inout"],
           [d, cam_x(PX_ + 255, .8), cam_y(645, .8), .9, "inout"]]
    fx = [("marker", t_plus, .4, 0, dict(sec=.5)), ("hit", t_450, .55, 0, dict(pitch=196)), ("stamp", t_450 + .5, .35, 0)]
    return shot(d, layers, [wm], cam, []), fx


def s6(b, d):
    t_two = at_word(b, 6, "two", 6)
    t_pay = at_word(b, 6, "pay?", 6)
    wm = woman([[0, st("relaxed", head=0)], [.4, st("point", head=-6, brow=.6)], [t_pay, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 190, "Fund wants 2x", 72, INK, t_two - .3, t_two + .5)
    sc += write("q1", MX + 60, MY + 300, "same $600M sale", 56, TEAL, t_two + .6, t_two + 1.2)
    sc += write("q2", MX + 60, MY + 410, "Pay today = ?", 76, RED, t_pay - .3, t_pay + .4)
    table = stack(LOAN_X, 3, "#C98A7A", "LOAN") + stack(LOAN_X - 230, 3, "#7DBF8A", "FUND")
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, *board_cam(.8, -20, 130)], [d, *board_cam(1.0, 20, 100), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_two - .3, .5, 0, dict(sec=.8)), ("marker", t_pay - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
