"""
Reel, 9 Dec 2026, slot A (12:30 ET), Superday in 40s #11: a company owes $350M and sells for $300M. Who takes the
loss? The answer most people give (everyone loses the same, about 14%: 300 / 350 = 86 cents on the dollar each) is
struck out: debt is paid in order of priority, top to bottom, like a waterfall. The senior loan ($200M) is paid first
and in full; $100M is left for the bonds, owed $150M: 67 cents on the dollar; the shareholders are paid last and get
$0. The restructuring classic behind it: "walk me through the payment waterfall" / "what is absolute priority?"

Set: the trading floor (reel_film.trading_floor), for the first time with a presenter board. Today's VISUAL
improvement: trading_floor(board=...) hangs a big market wall screen over the desk row (bezel, live price strip,
hanging rods, glow), so the trading floor gets the presenter framing the other three sets have (the open item from
7 and 8 Dec); plus a NEW drawn diagram: the cash pot draining down a waterfall of claims, row by row (senior fills,
bonds fill two thirds with the unpaid third hatched red, shares stay empty), with drops falling from the pot as each
row fills; and the camera HOLDS for the first half of the presenter's walk so the step reads (8 Dec open item 4).

Narrator: voice_clone.reel_voice("2026-12-09", "A") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The company and every amount are invented (an example, not advice); simplified: two layers
of debt, no fees or costs of the sale, strict priority (real cases can be negotiated).

Every number worked (checked in _check()):
    Owed          senior loan $200M + bonds $150M  = $350M;  sale $300M;  shortfall $50M
    Wrong answer  300 / 350 = 0.857: everyone 86 cents, a 14% loss each
    Senior        min(300, 200)                    = $200M (paid in full)
    Bonds         300 - 200 = $100M of $150M       = 0.667: 67 cents on the dollar; $50M unpaid
    Shareholders  300 - 200 - 100                  = $0
Close (asked, not answered): a sale at $180M: senior $180M (90 cents), bonds $0, shareholders $0.
Comment bonus: a sale at $400M: senior 200, bonds 150, shareholders $50M.

Hook candidates (9 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "It owes three hundred fifty million. It sells for three hundred. Who takes the loss?"  clash 4, number 5, you 1, length 4, send 4 = 18
    2. "Your interviewer: walk me through a payment waterfall."                                  clash 1, number 0, you 4, length 5, send 2 = 12
    3. "Two lenders, one buyer, $50M missing. Who eats it?"                                     clash 3, number 4, you 1, length 5, send 3 = 16
Chosen: 1 (two amounts and a question in the first line, the shape of every breakout; 15 spoken words).

    python3 build/reelf_who_gets_paid.py            stills (fast look)
    python3 build/reelf_who_gets_paid.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, trading_floor,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-who-gets-paid"
SERIES = "#11"
VOICE = reel_voice("2026-12-09", "A")
LINES = [
    "It owes three hundred and fifty million. It sells for three hundred. Who takes the loss?",
    "Most people say everyone loses the same, about fourteen percent. That's wrong.",
    "Debt is paid in order. The senior loan, two hundred million, is paid first, in full.",
    "That leaves one hundred million for the bonds. They are owed one hundred and fifty.",
    "So the bondholders get sixty-seven cents on the dollar.",
    "And the shareholders? Zero. They are paid last, and nothing is left. That's the waterfall.",
    "Your turn: if it sells for one hundred and eighty, who gets what? Comment below, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
SET, ANC = trading_floor(hero_x=1900, board=(560, 170, 800, 470))
MX, MY, MW, MH = ANC["screen"]
PRX = 620
PZ = .95
PXM = 2.1                          # board px per $1M: $300M = 630
BX = MX + 100                      # left edge of every bar
ROWS = dict(pot=MY + 104, senior=MY + 206, bonds=MY + 304, shares=MY + 402)
BH = 54


def _check():
    senior, bonds, sale = 200, 150, 300
    owed = senior + bonds
    assert owed == 350 and owed - sale == 50
    each = sale / owed
    assert round(each, 2) == .86 and round((1 - each) * 100) == 14
    s_paid = min(sale, senior)
    b_paid = min(sale - s_paid, bonds)
    eq = sale - s_paid - b_paid
    assert s_paid == 200 and b_paid == 100 and eq == 0
    assert round(b_paid / bonds * 100) == 67 and bonds - b_paid == 50
    assert min(180, senior) == 180 and round(180 / senior, 2) == .90 and max(0, 180 - senior) == 0      # the close
    assert 400 - senior - bonds == 50                                                                 # the bonus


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


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"wp{_N[0]}", LOOK, PRX, pose, seed=5, steps=steps)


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


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ------------------------------------------------------------------------------------------- the waterfall

HATCH = ('<defs><pattern id="wgHatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="18" height="18" fill="#F7D9D4"/><rect width="7" height="18" fill="{RED}"/></pattern></defs>')


def claim(row, amount, label, t, col=INK):
    """The dashed outline of what a row is owed, with its label above the left end."""
    y = ROWS[row]
    w = amount * PXM
    return (f'<g {fade(t, .3)}>' + T(BX, y - 8, label, 24, col, extra='letter-spacing="2"')
            + f'<rect x="{BX}" y="{y}" width="{max(w, 4)}" height="{BH}" rx="4" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="12 8"/></g>')


def fill(row, amount, col, t, d=.6, text=""):
    """Cash fills a row from the left between t and t + d."""
    y = ROWS[row]
    w = amount * PXM
    grow = C.kv(clip=[[0, 0, 100, 0, 0], [t, 0, 100, 0, 0], [t + d, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(BX, y, w, BH, col, rx=4, sw=3)
            + (T(BX + w / 2, y + 40, text, 34, "#fff", anchor="middle", family="Serif") if text else "") + '</g>')


def pot(t_show, drains):
    """The cash pot: $300M at the top, shrinking from the left as each row is paid. drains: [(t, amount_left), ...]."""
    y = ROWS["pot"]
    clip, left_now = [[0, 0, 0, 0, 0]], 0
    for t, left in drains:
        clip += [[t, 0, 0, 0, left_now], [t + .6, 0, 0, 0, round((300 - left) / 300 * 100, 2), "out"]]
        left_now = round((300 - left) / 300 * 100, 2)
    return (f'<g {fade(t_show, .3)}>' + T(BX, y - 8, "CASH FROM THE SALE", 24, GREEN, extra='letter-spacing="2"')
            + f'<rect x="{BX}" y="{y}" width="{300 * PXM}" height="{BH}" rx="4" fill="none" stroke="{INK}" stroke-width="2" opacity=".35"/>'
            + f'<g {C.kv(clip=clip)}>' + _r(BX, y, 300 * PXM, BH, "#7DBF8A", rx=4, sw=3)
            + T(BX + 300 * PXM - 20, y + 40, "$300M", 36, INK, anchor="end", family="Serif") + '</g></g>')


def drops(row, t, x_from, x_to=None, n=7):
    """Drops of cash falling from the pot into a row as it fills (the waterfall, drawn)."""
    y0, y1 = ROWS["pot"] + BH, ROWS[row] + 6
    x_to = x_from if x_to is None else x_to
    out = ""
    for k in range(n):
        tk = t + k * .08
        x = x_from + (x_to - x_from) * k / max(1, n - 1)
        out += (f'<g {C.kv(translate=[[0, 0, 0], [tk, 0, 0], [tk + .35, 0, y1 - y0, "in"]], opacity=[[0, 0], [tk, 0], [tk + .03, 1], [tk + .3, 1], [tk + .36, 0]])}>'
                f'<ellipse cx="{x}" cy="{y0}" rx="9" ry="13" fill="#4FA36A" stroke="{INK}" stroke-width="2"/></g>')
    return out


def board_base(t_pot=-5, drains=(), t_sen=None, t_sen_fill=None, t_bon=None, t_bon_fill=None, t_unpaid=None, t_sh=None):
    sc = HATCH + head("WHO GETS PAID")
    sc += pot(t_pot, drains)
    if t_sen is not None:
        sc += claim("senior", 200, "1. SENIOR LOAN  $200M", t_sen)
    if t_sen_fill is not None:
        sc += fill("senior", 200, GREEN, t_sen_fill, text="$200M") + (drops("senior", t_sen_fill - .2, BX + 40, BX + 380) if t_sen_fill > 0 else "")
    if t_bon is not None:
        sc += claim("bonds", 150, "2. BONDS  owed $150M", t_bon)
    if t_bon_fill is not None:
        sc += fill("bonds", 100, TEAL, t_bon_fill, text="$100M") + (drops("bonds", t_bon_fill - .2, BX + 470, BX + 600, n=5) if t_bon_fill > 0 else "")
    if t_unpaid is not None:
        sc += (f'<g {fade(t_unpaid, .3)}><rect x="{BX + 100 * PXM}" y="{ROWS["bonds"]}" width="{50 * PXM}" height="{BH}" fill="url(#wgHatch)" stroke="{RED}" stroke-width="3"/>'
               + T(BX + 125 * PXM, ROWS["bonds"] + 38, "-$50M", 30, RED, anchor="middle", family="Serif", extra='stroke="#fff" stroke-width="5" paint-order="stroke"') + '</g>')
    if t_sh is not None:
        sc += claim("shares", 0, "3. SHAREHOLDERS", t_sh)
    return sc


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_owes = at_word(b, 0, "owes", 0)
    t_sells = at_word(b, 0, "sells", 0)
    t_loss = at_word(b, 0, "loss?", 0)
    a, pl = pres([[0, st("hold_up", head=-4, brow=.6)], [t_owes, st("point", head=-6, brow=.5)], [t_sells, st("hold_up", head=-4, brow=.8)],
                  [t_loss, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_loss + .45)
    sc = head("THE SALE")
    sc += T(MX + 60, MY + 150, "IT OWES", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$350M", 96, RED, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "SOLD FOR", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "$300M", 96, GREEN, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Who loses?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = layers_with(sc, pl)
    cam = [[0, cam_x(PRX + 120, PZ), cam_y(1000, PZ), 1.0], [hook_end - .3, cam_x(PRX + 90, PZ), cam_y(960, PZ), 1.16, "inout"],
           [hook_end + .5, *pcam(.36, -40, 60)[:3], "inout"], [d, *pcam(.42, -30, 40)[:3], "sine"]]
    over = [hook([[("Owes ", False), ("$350M.", True)], [("Sells for ", False), ("$300M.", True)], [("Who takes ", False), ("the loss?", True)]],
                 at=0, d=hook_end, top=300, size=92, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_owes, .3, 0, dict(pitch=196)), ("hit", t_sells, .3, 0, dict(pitch=262)),
          ("hit", t_loss, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [a], cam, over), fx


def s1(b, d):
    t_same = at_word(b, 1, "same,", 1)
    t_four = at_word(b, 1, "fourteen", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    a, pl = pres([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_same - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PRX + 200, 640                # 9 Dec stills: at +330 the bubble ran off the right edge
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-120" cy="175" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-90" cy="135" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "everyone -14%", 58, TEAL, anchor="middle", family="Serif", extra=fade(t_four - .3, .2))
               + T(0, 70, "the same loss", 48, INK, anchor="middle", family="Serif", extra=fade(t_same - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = layers_with(board_base(t_pot=-5), pl, thought)
    cam = [[0, cam_x(PRX + 210, PZ), cam_y(860, PZ), 1.08], [d, cam_x(PRX + 214, PZ), cam_y(850, PZ), 1.16, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [a], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_order = at_word(b, 2, "order.", 2)
    t_senior = at_word(b, 2, "senior", 2)
    t_first = at_word(b, 2, "first,", 2)
    t_full = at_word(b, 2, "full.", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_order, st("point", head=-8, brow=.5)], [t_senior, st("hold_up", head=-6, brow=.7)],
                  [t_first, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = board_base(t_pot=.1, drains=[(t_first - .1, 100)], t_sen=t_senior - .1, t_sen_fill=t_first - .1)
    sc += write("full", BX + 200 * PXM + 20, ROWS["senior"] + 42, "paid", 38, GREEN, t_full - .1, t_full + .3, family="Sans")
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.36, -60, 90)], [t_first, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("marker", t_order, .4, 0, dict(sec=.5)), ("hit", t_senior, .3, 0, dict(pitch=196)), ("clink", t_first - .1, .4, 0, dict(glass=False)),
          ("clink", t_first + .2, .3, .2, dict(glass=False)), ("marker", t_full - .1, .35, 0, dict(sec=.4))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_leaves = at_word(b, 3, "leaves", 3)
    t_bonds = at_word(b, 3, "bonds.", 3)
    t_owed = at_word(b, 3, "owed", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_leaves, st("point", head=-8, brow=.6)], [t_bonds, st("hold_up", head=-6, brow=.8)],
                  [t_owed, st("point", head=-8, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = board_base(t_pot=-5, drains=[(-5, 100), (t_bonds - .2, 0)], t_sen=-5, t_sen_fill=-5, t_bon=t_leaves, t_bon_fill=t_bonds - .2)
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_owed, *pcam(.48, -10, 30), "lin"], [d, *pcam(.51, 0, 20), "lin"]]
    fx = [("marker", t_leaves, .4, 0, dict(sec=.5)), ("clink", t_bonds - .2, .4, 0, dict(glass=False)), ("hit", t_owed, .4, 0, dict(pitch=262))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_bh = at_word(b, 4, "bondholders", 4)
    t_67 = at_word(b, 4, "sixty-seven", 4)
    t_dollar = at_word(b, 4, "dollar.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_bh, st("point", head=-6, brow=.6)], [t_67, st("hold_up", head=-8, brow=1, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = board_base(t_pot=-5, drains=[(-5, 100), (-5, 0)], t_sen=-5, t_sen_fill=-5, t_bon=-5, t_bon_fill=-5, t_unpaid=t_bh)
    sc += write("c67", BX + 150 * PXM + 24, ROWS["bonds"] + 48, "67¢", 64, RED, t_67 - .1, t_67 + .3)   # 9 Dec stills: at the right edge the pan cut it
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.42, -20, 40)], [t_67, *pcam(.47, -30, 50), "inout"], [d, *pcam(.50, -40, 70), "lin"]]
    fx = [("paper", t_bh, .4, 0, dict(sec=.4, crisp=.7)), ("hit", t_67, .45, 0, dict(pitch=147)), ("marker", t_67 - .1, .35, 0, dict(sec=.4))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the shareholders' row stays empty, $0 stamped and circled, and she STEPS toward the board; the camera
    holds for the first half of the walk so the step itself reads (8 Dec open item 4)."""
    t_share = at_word(b, 5, "shareholders?", 5)
    t_zero = at_word(b, 5, "zero.", 5)
    t_last = at_word(b, 5, "last,", 5)
    t_wf = at_word(b, 5, "waterfall.", 5)
    walk = [[t_zero - .1, t_zero + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_share - .2, st("point", head=-8, brow=.7)], [t_zero, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_last, st("concern", head=-4)], [t_wf, st("point", head=-10, brow=.8, mouth=1)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = board_base(t_pot=-5, drains=[(-5, 100), (-5, 0)], t_sen=-5, t_sen_fill=-5, t_bon=-5, t_bon_fill=-5, t_unpaid=-5, t_sh=t_share - .3)
    sc += T(BX + 150 * PXM + 24, ROWS["bonds"] + 48, "67¢", 64, RED, family="Serif")
    sc += write("z0", BX + 270, ROWS["shares"] + 40, "$0", 64, RED, t_zero, t_zero + .25)   # 9 Dec stills: under the label it overprinted "3."
    sc += (f'<ellipse cx="{BX + 312}" cy="{ROWS["shares"] + 20}" rx="80" ry="44" fill="none" stroke="{RED}" stroke-width="7" '
           f'{C.kv(dash=[[0, 0], [t_zero + .3, 0], [t_zero + .8, 1]])}/>')
    # the waterfall arrow down the left of the rows, drawn as she says "waterfall"
    sc += (f'<path d="M{BX - 40},{ROWS["pot"] + 20} L{BX - 40},{ROWS["shares"] + 30} M{BX - 58},{ROWS["shares"] + 8} L{BX - 40},{ROWS["shares"] + 34} L{BX - 22},{ROWS["shares"] + 8}" '
           f'fill="none" stroke="{TEAL}" stroke-width="8" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wf - .2, 0], [t_wf + .5, 1]])}/>')
    layers = layers_with(sc, pl)
    t_mid = t_zero + .5                               # 9 Dec: hold until halfway through the walk, then follow
    cam = [[0, *pcam(.42, -20, 40)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_zero + 1.4, *pcam(.50, -40, 60), "inout"],
           [d, *board_presenter_cam(ANC["screen"], .62, -40, 80), "inout"]]
    fx = [("hit", t_zero, .5, 0, dict(pitch=110)), ("stamp", t_zero + .05, .45, 0), ("marker", t_zero + .3, .4, 0, dict(sec=.5)),
          ("marker", t_wf - .2, .45, 0, dict(sec=.6))] + presenter_steps(a, d)
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_sells = at_word(b, 6, "sells", 6)
    t_what = at_word(b, 6, "what?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_what, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 170, "Sold for $180M:", 66, INK, t_sells - .1, t_sells + .7)
    sc += write("y1", MX + 60, MY + 270, "Senior  ?", 60, GREEN, t_what - .4, t_what)
    sc += write("y2", MX + 60, MY + 350, "Bonds  ?", 60, TEAL, t_what - .2, t_what + .2)
    sc += write("y3", MX + 60, MY + 430, "Shares  ?", 60, RED, t_what, t_what + .4)
    layers = layers_with(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_sells - .1, .6, 0, dict(sec=.9)), ("marker", t_what - .4, .6, 0, dict(sec=.9)), ("tap", t_fol + .9, .45, .2, dict())]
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
