"""
Reel, 10 Dec 2026, slot A (12:30 ET), Superday in 40s #13: a $100M loan at 10%, nothing paid for five years. Do you
owe $150M or $161M? The answer most people give ($10M a year x 5 = $50M, so $150M) is struck out: it is a PIK loan
(payment in kind), so each year's interest is not paid in cash but added to the loan, and the next year's 10% is
charged on the bigger balance. Year by year: 110, 121, 133.1, 146.41, 161.05: about $161M, $11M more than the simple
answer. That $11M is interest on interest.

Set: the vault (reel_film.vault), presenter framing in every board shot. Today's VISUAL improvements:
  1. the hook board is never blank: during the spoken hook the board shows a drawn IOU for $100M with a calendar whose
     pages flip YEAR 1 to YEAR 5 and a NO CASH stamp (until 9 Dec a flat blue panel covered the board for the whole
     hook, about 4 s; quality log 9 Dec open item 3);
  2. a drawn COMPOUNDING STACK: six bars (today, years 1 to 5) that grow on the words, each split into the $100M
     borrowed (navy), the simple $10M a year (mustard) and the interest on interest (red), so the red sliver is seen
     growing; a dashed $150M line and a bracket on the red at the payoff.

Narrator: voice_clone.reel_voice("2026-12-10", "A") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The borrower and every amount are invented (an example, not advice); the terms are this
example's: 10% a year, compounded once a year, all interest paid in kind, nothing repaid for five years, no fees.

Every number worked (checked in _check()):
    Wrong answer  $100M x 10% = $10M a year; x 5 = $50M; 100 + 50       = $150M
    PIK           year 1: 100 x 1.1 = 110
                  year 2: 110 x 1.1 = 121 (10% of 110 = 11)
                  year 3: 121 x 1.1 = 133.1
                  year 4: 133.1 x 1.1 = 146.41
                  year 5: 146.41 x 1.1 = 161.051                        = about $161M
    Gap           161.05 - 150 = 11.05                                  = about $11M of interest on interest
Close (asked, not answered): at 10% the debt doubles in about 7 years (rule of 72: 72 / 10 = 7.2; exactly
ln 2 / ln 1.1 = 7.27 years).
Comment bonus: the same loan at 12% for five years: 100 x 1.12^5 = 176.23, about $176M.

Hook candidates (10 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "A hundred million loan. Ten percent. No payments for five years. Do you owe one fifty, or one sixty one?"  clash 5, number 5, you 3, length 3, send 4 = 20
    2. "Nothing paid for five years, and the debt grew sixty one million. How?"                                 clash 4, number 3, you 1, length 4, send 3 = 15
    3. "Your interviewer: what is a PIK loan?"                                                                  clash 1, number 0, you 4, length 5, send 2 = 12
Chosen: 1 (the two-amount choice: #7 and the perpetuity, the most shared and the best average watch).

    python3 build/reelf_pik_note.py            stills (fast look)
    python3 build/reelf_pik_note.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-pik-note"
SERIES = "#13"
VOICE = reel_voice("2026-12-10", "A")
LINES = [
    "A hundred million loan. Ten percent. No payments for five years. Do you owe one fifty, or one sixty one?",
    "Most people say one fifty. Ten million a year, times five. That's wrong.",
    "It's payment in kind. The interest isn't paid in cash. It's added to the loan.",
    "Year one, you owe a hundred and ten. Year two, ten percent of a hundred and ten: a hundred and twenty one.",
    "You're paying interest on the interest. By year five, you owe a hundred and sixty one million.",
    "That's eleven million more than most people say, and not a dollar of it was ever paid in cash.",
    "Your turn: at ten percent, roughly when does the debt double? Comment below, and follow for a new interview question every day.",
]
HOLDS = {4: .3, 5: .4}

LOOK = "modern_suit_f2"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
NAVY = "#33406A"

# the compounding stack: today and years 1 to 5
BAL = [100 * 1.1 ** k for k in range(6)]
PXM = 1.75                      # px per $1M
BASE = MY + 410
BW, GAP = 92, 30
BX0 = MX + 60


def _check():
    assert [round(x, 2) for x in BAL] == [100, 110, 121, 133.1, 146.41, 161.05]
    assert 100 * .10 * 5 + 100 == 150
    assert round(BAL[5] - 150, 2) == 11.05 and round(BAL[5]) == 161
    assert round(.10 * 110) == 11
    assert abs(72 / 10 - 7.2) < 1e-9                                            # the close, rule of 72
    import math
    assert round(math.log(2) / math.log(1.1), 2) == 7.27
    assert round(100 * 1.12 ** 5, 2) == 176.23                                  # the bonus
    assert BASE - BAL[5] * PXM > MY + 100                                       # the tallest bar under the header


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


def woman(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"pk{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=14, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"pq{_N[0]}", LOOK, PRX, pose, seed=14, steps=steps)


def set_layers(board, wm, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(.8, wm["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


def pres_layers(board, pres_layer, table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(z["table"], SET["table"][1] + table_extra), pres_layer]


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)
    dx = max(-60, min(0, dx))
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


# ------------------------------------------------------------------------------------------- the drawings

def iou_calendar(t_flip0, t_flip1, t_stamp):
    """10 Dec (visual improvement 1): the hook board, never blank. Until 9 Dec a flat navy panel covered the board for
    the whole spoken hook (about 4 s). Now the navy panel (kept: the hook's white words need it) carries a strip of five
    calendar pages along its bottom, Y1 to Y5, each crossed out in red as the years pass with nothing paid
    (t_flip0 to t_flip1), then a NO CASH stamp lands on them at t_stamp."""
    out = f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="{NAVY}"/>'
    n, pw, gap = 5, 88, 14            # 10 Dec stills: the strip must sit in the part of the board the hook camera sees
    x0, y0, ph = MX + 24, MY + 300, 108
    step = (t_flip1 - t_flip0) / n
    for k in range(n):
        x = x0 + k * (pw + gap)
        tk = t_flip0 + k * step
        out += (_r(x, y0, pw, ph, "#FBF6E8", rx=8, sw=4) + _r(x, y0, pw, 42, RED, rx=8, sw=4)
                + f'<circle cx="{x + 34}" cy="{y0}" r="8" fill="{INK}"/><circle cx="{x + pw - 34}" cy="{y0}" r="8" fill="{INK}"/>'
                + T(x + pw / 2, y0 + 30, f"Y{k + 1}", 26, "#fff", anchor="middle", extra='letter-spacing="1"')
                + T(x + pw / 2, y0 + 92, "$0", 42, INK, anchor="middle", family="Serif", extra=fade(tk, .15))
                + f'<path d="M{x + 14},{y0 + 54} L{x + pw - 14},{y0 + ph - 10}" stroke="{RED}" stroke-width="9" stroke-linecap="round" {C.kv(dash=[[0, 0], [tk + .1, 0], [tk + .3, 1]])}/>')
    sx, sy = x0 + (n * pw + (n - 1) * gap) / 2, y0 + ph / 2 + 10
    out += (f'<g {C.kv(opacity=[[0, 0], [t_stamp, 0], [t_stamp + .05, 1]], translate=[[0, sx, sy, -6, 1.8], [t_stamp, sx, sy, -6, 1.8], [t_stamp + .25, sx, sy, -6, 1, "out"]])}>'
            f'<rect x="-160" y="-44" width="320" height="88" rx="10" fill="#FBF6E8" fill-opacity=".85" stroke="{RED}" stroke-width="8"/>'
            + T(0, 22, "NO CASH", 60, RED, anchor="middle", family="Serif", extra='letter-spacing="4"') + '</g>')
    return out


def bar(k, t_grow, d=.5, show_label=True, t_label=None, t_hide=None):
    """Bar k of the compounding stack: navy $100M, mustard simple interest (10 x k), red interest on interest. It grows
    from the previous bar's height to its own between t_grow and t_grow + d."""
    x = BX0 + k * (BW + GAP)
    parts = [(100, NAVY), (10 * k, MUSTARD), (BAL[k] - 100 - 10 * k, RED)]
    prev = BAL[k - 1] if k else BAL[0]
    out = ""
    y_cur = BASE
    acc = 0
    for v, col in parts:
        if v <= 1e-9:
            continue
        lo, hi = acc, acc + v
        acc = hi
        # each part is drawn from its bottom (lo) to its top (hi); while growing, the top follows the bar's top
        y_lo = BASE - lo * PXM
        y_hi = BASE - hi * PXM
        y_prev = BASE - min(max(prev, lo), hi) * PXM
        out += (f'<rect x="{x}" width="{BW}" fill="{col}" stroke="{INK}" stroke-width="3" '
                f'{C.kv(y=[[0, y_prev], [t_grow, y_prev], [t_grow + d, y_hi, "out"]], height=[[0, y_lo - y_prev], [t_grow, y_lo - y_prev], [t_grow + d, y_lo - y_hi, "out"]])}/>')
    yr = "TODAY" if k == 0 else f"Y{k}"
    out += T(x + BW / 2, BASE + 42, yr, 28, INK, anchor="middle", extra='letter-spacing="1" opacity=".75"')
    if show_label:
        tl = t_grow + d if t_label is None else t_label
        lab = f"{BAL[k]:.0f}" if k != 3 and k != 4 else f"{BAL[k]:.0f}"
        op = [[0, 0], [tl, 0], [tl + .2, 1]] + ([[t_hide, 1], [t_hide + .3, 0]] if t_hide is not None else [])
        out += T(x + BW / 2, BASE - BAL[k] * PXM - 14, lab, 40, INK, anchor="middle", family="Serif", extra=C.kv(opacity=op))
    return out


def stack(times, upto, labels=True, d=.5, t_hide=None):
    """The first upto + 1 bars; bars past the visible set stay hidden. times[k] = grow time of bar k."""
    out = head("YOU OWE ($M)")
    out += f'<path d="M{MX + 40},{BASE} L{MX + MW - 40},{BASE}" stroke="{INK}" stroke-width="4"/>'
    for k in range(upto + 1):
        out += f'<g {fade(times[k] - .05, .1)}>' + bar(k, times[k], d, labels, t_hide=(t_hide if t_hide is not None and k <= 4 else None)) + '</g>'
    return out


def legend(t):
    """One key in the header row, right: the red part is the interest on interest (stills 10 Dec: a three-line key
    under the header ran into the bar labels)."""
    x, y = MX + MW - 34, MY + 54
    return (f'<g {fade(t, .3)}>' + f'<rect x="{x - 372}" y="{y - 22}" width="24" height="24" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
            + T(x, y, "INTEREST ON INTEREST", 26, RED, anchor="end", extra='letter-spacing="1"') + '</g>')


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_loan = at_word(b, 0, "loan.", 0)
    t_ten = at_word(b, 0, "Ten", 0)
    t_no = at_word(b, 0, "No", 0)
    t_five = at_word(b, 0, "years.", 0)
    t_owe = at_word(b, 0, "owe", 0)
    t_61 = at_word(b, 0, "one?", 0, nth=3)   # 10 Dec: "one?" is the third "one" of the line
    wm = woman([[0, st("hold_up", head=-2, brow=.4)], [t_loan, st("point", head=-6, brow=.5)], [t_no, st("hold_up", head=-4, brow=.7)],
                [t_owe, st("reach", head=-2, brow=.9)], [t_61, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "one?", 0, end=True, nth=3) + .3)
    sc = head("THE LOAN")
    sc += T(MX + 60, MY + 150, "BORROWED AT 10%", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$100M", 96, NAVY, hook_end, hook_end + .4)
    sc += T(MX + 470, MY + 150, "PAID IN 5 YEARS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 470, MY + 250, "$0", 96, RED, hook_end + .2, hook_end + .5)
    sc += write("h2", MX + 60, MY + 390, "Owe $150M or $161M?", 66, RED, hook_end + .5, hook_end + 1.2)
    # 10 Dec: the hook board shows the IOU and the flipping calendar (was a blank blue panel)
    sc += f'<g {gone(hook_end - .1, .4)}>' + iou_calendar(t_no, t_five + .2, t_five + .7) + '</g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(700, .8), 1.12], [hook_end - .3, cam_x(PX_ + 130, .8), cam_y(690, .8), 1.22, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$100M", True), (" loan, 10%.", False)], [("Nothing paid", False)], [("for 5 years.", False)], [("Owe ", False), ("$150M or $161M?", True)]],
                 at=0, d=hook_end, top=300, size=84, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_loan, .3, 0, dict(pitch=196)), ("paper", t_no, .5, 0, dict(sec=.8, crisp=.7)),
          ("stamp", t_five + .7, .45, 0), ("hit", t_61, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_ten = at_word(b, 1, "Ten", 1)
    t_five = at_word(b, 1, "five.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_ten - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "$10M x 5 = $50M", 52, MUSTARD, anchor="middle", family="Serif", extra=fade(t_ten - .2, .2))
               + T(0, 72, "owe $150M", 60, INK, anchor="middle", family="Serif", extra=fade(t_five, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_kind = at_word(b, 2, "kind.", 2)
    t_cash = at_word(b, 2, "cash.", 2)
    t_added = at_word(b, 2, "added", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_kind - .3, st("point", head=-8, brow=.5)], [t_cash, st("hold_up", head=-6, brow=.8)],
                  [t_added, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("PIK: PAYMENT IN KIND")
    # the $10M of interest: a coin that would go out as cash (crossed), then a block that drops onto the loan
    sc += write("pk0", MX + 60, MY + 160, "Interest $10M", 50, MUSTARD, t_kind - .2, t_kind + .5, family="Sans")
    cx, cy = MX + 150, MY + 270
    sc += (f'<g {fade(t_cash - .5)}><circle cx="{cx}" cy="{cy}" r="56" fill="{MUSTARD}" stroke="{INK}" stroke-width="4"/>'
           + T(cx, cy + 18, "$", 56, INK, anchor="middle", family="Serif")
           + f'<path d="M{cx + 70},{cy} L{cx + 210},{cy}" stroke="{INK}" stroke-width="6" marker-end="none"/>'
           + f'<path d="M{cx + 190},{cy - 18} L{cx + 214},{cy} L{cx + 190},{cy + 18}" fill="none" stroke="{INK}" stroke-width="6"/>'
           + T(cx + 290, cy + 14, "CASH", 40, INK, anchor="middle", extra='letter-spacing="3"') + '</g>')
    sc += f'<path d="M{cx + 220},{cy - 50} L{cx + 360},{cy + 40}" stroke="{RED}" stroke-width="12" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_cash, 0], [t_cash + .3, 1]])}/>'
    # the loan bar, with the $10M block dropping on top
    lx, lw = MX + 560, 150
    lh = 100 * 2.2
    sc += f'<rect x="{lx}" y="{MY + 430 - lh}" width="{lw}" height="{lh}" fill="{NAVY}" stroke="{INK}" stroke-width="3"/>'
    sc += T(lx + lw / 2, MY + 430 - lh / 2 + 14, "$100M", 40, "#fff", anchor="middle", family="Serif")
    sc += T(lx + lw / 2, MY + 465, "THE LOAN", 26, INK, anchor="middle", extra='letter-spacing="2" opacity=".75"')
    bh = 10 * 2.2
    y_land = MY + 430 - lh - bh
    sc += (f'<g {C.kv(opacity=[[0, 0], [t_added - .1, 0], [t_added, 1]], translate=[[0, 0, -200], [t_added, 0, -200], [t_added + .45, 0, 0, "out"]])}>'
           f'<rect x="{lx}" y="{y_land}" width="{lw}" height="{bh}" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/>'
           + T(lx - 14, y_land + 20, "+$10M", 40, MUSTARD, anchor="end", family="Serif") + '</g>')
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.36, -60, 90)], [t_cash, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("marker", t_kind - .2, .45, 0, dict(sec=.6)), ("clink", t_cash - .5, .4, 0, dict(glass=False)), ("quill", t_cash, .3, 0, dict(sec=.3, rate=4)),
          ("clank", t_added + .45, .45, 0, dict(pitch=140))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_y1 = at_word(b, 3, "one,", 3)
    t_110 = at_word(b, 3, "ten.", 3)
    t_y2 = at_word(b, 3, "two,", 3)
    t_pct = at_word(b, 3, "percent", 3)
    t_121 = at_word(b, 3, "one.", 3, nth=2)   # 10 Dec stills: "one." matched "Year one," first
    a, pl = pres([[0, st("relaxed", head=-6)], [t_y1, st("point", head=-8, brow=.6)], [t_y2, st("hold_up", head=-6, brow=.8)],
                  [t_121, st("point", head=-8, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = stack([-1, t_110 - .3, t_121 - .3], 2)
    sc += write("p11", BX0 + 2 * (BW + GAP) + BW + 18, MY + 200, "+11", 44, RED, t_121 + .3, t_121 + .7, family="Serif")
    sc += legend(t_y2)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_121, *pcam(.48, -20, 30), "lin"], [d, *pcam(.51, -10, 20), "lin"]]
    fx = [("tick", t_110 - .3, .35, 0, dict()), ("marker", t_121 + .3, .4, 0, dict(sec=.5)), ("tick", t_121 - .3, .4, 0, dict(tock=True))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_int = at_word(b, 4, "interest.", 4)
    t_five = at_word(b, 4, "five,", 4)
    t_161 = at_word(b, 4, "sixty", 4)
    g = t_int - .9
    times = [-1, -1, -1, g, g + .55, t_161 - .5]
    a, pl = pres([[0, st("relaxed", head=-4)], [t_int - .4, st("point", head=-6, brow=.7)], [t_five, st("hold_up", head=-8, brow=1, mouth=1)],
                  [t_161, st("point", head=-8, brow=.9)], [d, st("point", head=-8, brow=.7)]], steps=[[t_161 - .3, t_161 + .9, PRX + 150]])
    sc = stack(times, 5)
    sc += legend(-1)
    x5 = BX0 + 5 * (BW + GAP)
    sc += (f'<ellipse cx="{x5 + BW / 2}" cy="{BASE - BAL[5] * PXM - 26}" rx="70" ry="38" fill="none" stroke="{GREEN}" stroke-width="7" '
           f'{C.kv(dash=[[0, 0], [t_161 + .3, 0], [t_161 + .75, 1]])}/>')
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.38, 0, 70)], [t_161, *pcam(.45, 0, 40), "lin"], [t_161 + 1.2, *pcam(.48, 0, 60), "lin"], [d, *pcam(.51, 0, 70), "lin"]]   # 10 Dec: 23 to 24 s read static (the camera barely moved before the payoff)
    fx = ([("tick", g, .3, 0, dict()), ("tick", g + .55, .3, 0, dict(tock=True)), ("hit", t_161 - .5, .45, 0, dict(pitch=147)),
           ("marker", t_161 + .3, .4, 0, dict(sec=.5))] + presenter_steps(a, d, surface="stone"))
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the dashed $150M line across the stack, the red interest on interest bracketed: +$11M."""
    t_el = at_word(b, 5, "eleven", 5)
    t_most = at_word(b, 5, "most", 5)
    t_cash = at_word(b, 5, "cash.", 5)
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_el - .2, st("point", head=-8, brow=.8)], [t_most, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_cash, st("point", head=-10, brow=.9)], [d, st("point", head=-8, brow=.7)]])
    sc = stack([-1] * 6, 5, t_hide=t_el - .8)
    sc += legend(-1)
    y150 = BASE - 150 * PXM
    # 10 Dec stills: labels of bars 1 to 4 fade so the 150 line, its label and the +$11M have room
    sc += (f'<path d="M{MX + 40},{y150} L{MX + MW - 40},{y150}" stroke="{TEAL}" stroke-width="5" stroke-dasharray="16 12" {fade(t_el - .6, .3)}/>'
           + T(MX + 50, y150 - 14, "SIMPLE ANSWER: 150", 30, TEAL, extra=f'letter-spacing="2" {fade(t_el - .6, .3)}'))
    x5 = BX0 + 5 * (BW + GAP) + BW + 8
    y_top = BASE - BAL[5] * PXM
    sc += (f'<path d="M{x5},{y_top} L{x5 + 20},{y_top} L{x5 + 20},{y150} L{x5},{y150}" fill="none" stroke="{RED}" stroke-width="5" {C.kv(dash=[[0, 0], [t_el, 0], [t_el + .35, 1]])}/>')
    sc += write("p11m", MX + 60, y150 + 64, "+$11M", 60, RED, t_el + .1, t_el + .5)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.44, 0, 50)], [t_el, *pcam(.47, 0, 40), "lin"], [d, *board_presenter_cam(ANC["screen"], .58, 10, 70), "inout"]]
    fx = [("marker", t_el - .6, .3, 0, dict(sec=.5)), ("hit", t_el + .1, .5, 0, dict(pitch=147))]
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_ten = at_word(b, 6, "ten", 6)
    t_dbl = at_word(b, 6, "double?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_dbl, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "$100M at 10%", 66, INK, t_ten - .2, t_ten + .6)
    sc += write("y1", MX + 60, MY + 320, "owes $200M in ? years", 64, RED, t_dbl - .4, t_dbl + .5)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_ten - .2, .6, 0, dict(sec=.8)), ("marker", t_dbl - .4, .5, 0, dict(sec=.9)), ("tap", t_fol + .9, .45, .2, dict())]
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
