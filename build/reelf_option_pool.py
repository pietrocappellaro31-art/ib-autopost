"""
Reel, 11 Dec 2026, slot B (18:00 ET), Superday in 40s #16: an investor values your startup at $80M. Is your stake worth
$80M or $70M? The answer most founders give ($80M, the headline pre-money) is struck out. $20M buys 20%: $100M
post-money. But the term sheet also adds an option pool, 10% of the company after the round, saved for future hires,
and it is created BEFORE the money lands, so it comes out of the founders' side: investor 20%, pool 10%, founders 70%.
70% of $100M = $70M. That is the option pool shuffle.

Set: the factory (reel_film.factory), presenter framing in every board shot, look modern_suit_f2. Today's main-Reel
visual work (11 Dec): rule shots carry a drawn object that MOVES (10 Dec open item 2): five little future-hire figures
walk onto the board into the POOL block, and a three-way pie (you, investor, pool) sweeps round on the payoff.

Narrator: voice_clone.reel_voice("2026-12-11", "B") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The startup, the investor and every amount are invented (an example, not advice). The terms
are this example's: the founders own 100% before the round, one round, the pool sized at 10% of the company after the
round and created before it (so it sits in the pre-money), no other investors or notes.

Every number worked (checked in _check()):
    Post-money        $20M / 20% = $100M
    Headline pre      100 - 20 = $80M
    Pool              10% x 100 = $10M, taken from the founders' side
    Founders          100% - 20% - 10% = 70%; 70% x $100M = $70M     (the "effective pre-money")
    Gap               80 - 70 = $10M
Close (asked, not answered): a 15% pool: 100 - 20 - 15 = 65%, $65M.
Comment bonus: $30M for 20% with a 10% pool: post-money 30 / 20% = $150M, headline pre-money $120M; founders 70% x 150
    = $105M.

Hook candidates (11 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "An investor values your startup at eighty million. Is your stake worth eighty, or seventy?"   clash 5, number 5, you 5, length 4, send 5 = 24
    2. "Your eighty million valuation is really seventy. Here's why."                                 gives the answer in 3 s (the standard forbids)
    3. "What is the option pool shuffle?"                                                              clash 2, number 0, you 1, length 5, send 3 = 11
Chosen: 1 (the two-amount choice in the second person; #7's founder topic drew the most shares of the series, 9). #12,
the last startup Reel, stalled at 125 reach with 7.2 s watch on a 21-word, four-amount hook: this hook is 16 words and
two amounts.

    python3 build/reelf_option_pool.py            stills (fast look)
    python3 build/reelf_option_pool.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, factory,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w8-option-pool"
SERIES = "#16"
VOICE = reel_voice("2026-12-11", "B")
LINES = [
    "An investor values your startup at eighty million. Is your stake worth eighty, or seventy?",
    "Most founders say eighty. It's the headline number. That's wrong.",
    "Twenty million buys twenty percent. That's a hundred million, after the money.",
    "But the deal also adds an option pool: ten percent, saved for future hires.",
    "And the pool comes out of your side, before the money lands. That's the option pool shuffle.",
    "Investor twenty, pool ten, you seventy. Seventy percent of a hundred million is seventy million.",
    "Your turn: same deal, a fifteen percent pool. What's your stake worth? Comment below, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f2"
HX = 1000
SET, ANC = factory(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
PZ = .95
NAVY = "#33406A"
TSX, TSY = 745, 670                               # the hook term sheet, on the z .82 layer right of her
INV, FND, POOL = MUSTARD, TEAL, "#8E5BA8"         # investor, founders, option pool
PXM = 3.4                                         # board px per $1M in the column
COLX, COLW = MX + 120, 170
BASE = MY + 420


def _check():
    post = 20 / .20
    assert abs(post - 100) < 1e-9 and post - 20 == 80
    pool = .10 * post
    fnd = 1 - .20 - .10
    assert abs(pool - 10) < 1e-9 and abs(fnd - .70) < 1e-9 and abs(fnd * post - 70) < 1e-9
    assert abs(80 - fnd * post - 10) < 1e-9
    assert abs((1 - .20 - .15) * post - 65) < 1e-9                                  # the close
    assert abs(30 / .20 - 150) < 1e-9 and 150 - 30 == 120 and abs(.70 * 150 - 105) < 1e-9   # the bonus
    assert BASE - 100 * PXM > MY + 60                                               # the column under the header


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
    return C.actor(f"om{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=21, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"op{_N[0]}", LOOK, PRX, pose, seed=21, steps=steps)


def set_layers(board, wm, thought=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(z["line"], SET["line"][1]), lay(.8, wm["svg"]), lay(.82, thought), lay(z["bench"], SET["bench"][1])]


def pres_layers(board, pres_layer):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(z["line"], SET["line"][1]), lay(z["bench"], SET["bench"][1]), pres_layer]


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)
    dx = max(-60, min(0, dx))
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


# ------------------------------------------------------------------------------------------- the drawings

def term_sheet(t_val, t_stake):
    """The hook board, never blank (10 Dec rule): on the navy panel a TERM SHEET page whose 'Pre-money $80M' line is
    inked on 'eighty', and a YOUR STAKE line with a blinking '?' on 'stake'."""
    x, y, w, h = 0, 0, 470, 230
    out = (f'<rect x="12" y="14" width="{w}" height="{h}" fill="#000" opacity=".25"/>' + _r(x, y, w, h, "#FBF6E8", rx=6, sw=4)
            + T(x + 26, y + 46, "TERM SHEET", 32, INK, family="Serif", extra='letter-spacing="3"')
            + f'<path d="M{x + 26},{y + 62} L{x + w - 26},{y + 62}" stroke="{INK}" stroke-width="3"/>'
            + T(x + 26, y + 120, "Pre-money", 34, INK, weight=600)
            + marker_text("ts0", x + w - 26, y + 120, "$80M", 46, GREEN, t_val, t_val + .4, anchor="end", family="Serif")
            + T(x + 26, y + 190, "Your stake", 34, INK, weight=600, extra=fade(t_stake - .2))
            + T(x + w - 26, y + 194, "?", 56, RED, anchor="end", family="Serif",
                extra=C.kv(opacity=[[0, 0], [t_stake, 0], [t_stake + .1, 1], [t_stake + .5, .2], [t_stake + .8, 1], [t_stake + 1.2, .2], [t_stake + 1.5, 1]])))
    return out


def column(t_f=-5, t_i=-5, t_pool=None, t_shift=None, labels=True):
    """The company after the round as one $100M column: founders at the bottom, the investor's $20M on top. With
    t_pool the founders' block gives up $10M at t_shift: it shrinks from 80 to 70 and a POOL block takes its top."""
    out = f'<path d="M{COLX - 30},{BASE} L{COLX + COLW + 30},{BASE}" stroke="{INK}" stroke-width="4"/>'
    yf_top80, yf_top70 = BASE - 80 * PXM, BASE - 70 * PXM
    if t_shift is None:
        fy = f'y="{yf_top80}" height="{80 * PXM}"'
    else:
        fy = C.kv(y=[[0, yf_top80], [t_shift, yf_top80], [t_shift + .6, yf_top70, "inout"]],
                  height=[[0, 80 * PXM], [t_shift, 80 * PXM], [t_shift + .6, 70 * PXM, "inout"]])
    out += f'<g {fade(t_f - .1, .2)}><rect x="{COLX}" width="{COLW}" fill="{FND}" stroke="{INK}" stroke-width="3" {fy}/></g>'
    if labels:
        if t_shift is None:
            out += T(COLX + COLW / 2, BASE - 40 * PXM + 16, "YOU 80", 34, "#fff", anchor="middle", extra=fade(t_f + .2))
        else:
            out += T(COLX + COLW / 2, BASE - 40 * PXM + 16, "YOU 80", 34, "#fff", anchor="middle", extra=C.kv(opacity=[[0, 1], [t_shift, 1], [t_shift + .2, 0]]))
            out += T(COLX + COLW / 2, BASE - 35 * PXM + 16, "YOU 70", 34, "#fff", anchor="middle", extra=fade(t_shift + .5))
    if t_pool is not None and t_shift is not None:
        out += (f'<rect x="{COLX}" y="{yf_top80}" width="{COLW}" height="{10 * PXM}" fill="{POOL}" stroke="{INK}" stroke-width="3" {fade(t_shift + .3, .3)}/>'
                + T(COLX + COLW / 2, yf_top80 + 26, "POOL 10", 26, "#fff", anchor="middle", extra=fade(t_shift + .5)))
    yi = BASE - 100 * PXM
    out += (f'<g {C.kv(opacity=[[0, 0], [t_i - .1, 0], [t_i, 1]], translate=[[0, 0, -160], [t_i, 0, -160], [t_i + .45, 0, 0, "out"]])}>'
            f'<rect x="{COLX}" y="{yi}" width="{COLW}" height="{20 * PXM}" fill="{INV}" stroke="{INK}" stroke-width="3"/>'
            + T(COLX + COLW / 2, yi + 44, "INVESTOR 20", 26, INK, anchor="middle") + '</g>')
    out += T(COLX + COLW + 36, MY + 150, "$100M", 52, INK, family="Serif", extra=fade(t_i + .4))      # 11 Dec stills: was on the header line
    out += T(COLX + COLW + 36, MY + 186, "AFTER THE MONEY", 22, INK, extra=f'letter-spacing="2" opacity=".7" {fade(t_i + .4)}')
    return out


def hires(t0, x0, y0, n=5):
    """Five little future-hire figures (head, body, a badge) who walk in from the right, one after another, and stop
    in a row by the pool (10 Dec open item 2: a rule shot gets a drawn object that moves)."""
    out = ""
    for k in range(n):
        tk = t0 + k * .18
        ex = x0 + k * 62
        bob = [[0, ex + 520, y0], [tk, ex + 520, y0]] + [[round(tk + j * .12, 3), ex + 520 - (520 * j / 6), y0 - (8 if j % 2 else 0), 0, 1, "lin"] for j in range(1, 7)]
        out += (f'<g {C.kv(opacity=[[0, 0], [tk, 0], [tk + .1, 1]], translate=bob)}>'
                f'<circle cx="0" cy="-70" r="18" fill="#F2E6D8" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M-22,-48 L22,-48 L26,0 L-26,0 Z" fill="{POOL}" stroke="{INK}" stroke-width="3"/>'
                f'<rect x="-8" y="-36" width="16" height="12" fill="#fff" stroke="{INK}" stroke-width="2"/></g>')
    return out


def pie3(cx, cy, r, t):
    """Three-way pie: founders 70 (teal ground), investor 20 and pool 10 sweeping round from 12 o'clock."""
    r2 = r / 2
    ring = f"M{cx},{cy - r2} A{r2},{r2} 0 1 1 {cx - .01},{cy - r2}"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FND}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="{ring}" fill="none" stroke="{POOL}" stroke-width="{r}" {C.kv(dash=[[0, 0], [t, 0], [t + .7, .30, "out"]])}/>'
            f'<path d="{ring}" fill="none" stroke="{INV}" stroke-width="{r}" {C.kv(dash=[[0, 0], [t, 0], [t + .5, .20, "out"]])}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>')


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_values = at_word(b, 0, "values", 0)
    t_80 = at_word(b, 0, "eighty", 0)
    t_stake = at_word(b, 0, "stake", 0)
    t_70 = at_word(b, 0, "seventy?", 0)
    wm = woman([[0, st("hold_up", head=-2, brow=.4)], [t_values, st("point", head=-6, brow=.5)], [t_80, st("hold_up", head=-4, brow=.7)],
                [t_stake, st("reach", head=-2, brow=.9)], [t_70, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "seventy?", 0, end=True) + .3)
    sc = head("THE OFFER")
    sc += T(MX + 60, MY + 150, "PRE-MONEY", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$80M", 96, GREEN, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "YOUR STAKE", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "?", 96, RED, hook_end + .2, hook_end + .4)
    sc += write("h2", MX + 60, MY + 390, "$80M or $70M?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="{NAVY}"/></g>'
    # 11 Dec stills: drawn on the board the term sheet sat under the hook words; it now hangs in the world beside her
    near = f'<g {gone(hook_end - .1, .3)}><g transform="translate({TSX},{TSY}) rotate(3) scale(.6)">' + term_sheet(t_80, t_stake) + '</g></g>'
    layers = set_layers(sc, wm, near)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("Your startup: ", False), ("$80M.", True)], [("Your stake:", False)], [("$80M or $70M?", True)]],
                 at=0, d=hook_end, top=300, size=88, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("paper", t_values, .4, 0, dict(sec=.5, crisp=.7)), ("marker", t_80, .35, 0, dict(sec=.4)),
          ("hit", t_70, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_80 = at_word(b, 1, "eighty.", 1)
    t_head = at_word(b, 1, "headline", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_80 - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "pre-money $80M", 54, GREEN, anchor="middle", family="Serif", extra=fade(t_80 - .3, .2))
               + T(0, 72, "= mine is $80M", 54, INK, anchor="middle", family="Serif", extra=fade(t_head, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_buys = at_word(b, 2, "buys", 2)
    t_pct = at_word(b, 2, "percent.", 2)
    t_100 = at_word(b, 2, "hundred", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_buys, st("point", head=-8, brow=.5)], [t_pct, st("hold_up", head=-6, brow=.8)],
                  [t_100, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("THE ROUND")
    sc += column(t_f=.1, t_i=t_buys)
    sc += write("r0", MX + 330, MY + 320, "$20M / 20%", 48, INK, t_pct - .3, t_pct + .3, family="Sans")
    sc += write("r1", MX + 330, MY + 400, "= $100M", 56, INK, t_100 - .1, t_100 + .4)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.36, -60, 90)], [t_pct, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("clank", t_buys + .45, .45, 0, dict(pitch=140)), ("marker", t_pct - .3, .4, 0, dict(sec=.5)), ("hit", t_100, .4, 0, dict(pitch=196))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_pool = at_word(b, 3, "pool:", 3)
    t_ten = at_word(b, 3, "ten", 3)
    t_hires = at_word(b, 3, "hires.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_pool - .3, st("point", head=-8, brow=.6)], [t_ten, st("hold_up", head=-6, brow=.8)],
                  [t_hires, st("point", head=-8, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = head("THE OPTION POOL")
    sc += column()
    px, py = MX + 330, MY + 210          # 11 Dec stills: the board right of MX + 650 is out of frame
    sc += (f'<g {fade(t_pool - .2)}>' + _r(px, py, 300, 80, POOL, rx=10, sw=4)
           + T(px + 150, py + 54, "POOL 10%", 40, "#fff", anchor="middle", extra='letter-spacing="3"') + '</g>')
    sc += write("fh", px, py + 130, "for future hires", 38, POOL, t_hires - .6, t_hires, family="Sans")
    sc += hires(t_hires - .9, px + 30, py + 250)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_hires, *pcam(.48, -10, 30), "lin"], [d, *pcam(.51, 0, 20), "lin"]]
    fx = [("marker", t_pool - .2, .4, 0, dict(sec=.5)), ("hit", t_ten, .35, 0, dict(pitch=262))] + \
        [("step", t_hires - .3 + k * .12, .2, 0, dict(surface="concrete")) for k in range(0, 12, 2)]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_out = at_word(b, 4, "out", 4)
    t_side = at_word(b, 4, "side,", 4)
    t_lands = at_word(b, 4, "lands.", 4)
    t_shuffle = at_word(b, 4, "shuffle.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_out - .3, st("point", head=-6, brow=.6)], [t_side, st("hold_up", head=-8, brow=1, mouth=1)],
                  [t_shuffle, st("point", head=-8, brow=.9)], [d, st("point", head=-8, brow=.7)]])
    sc = head("WHO GIVES UP THE 10%?")
    sc += column(t_pool=0, t_shift=t_side - .2)
    sc += write("sh0", MX + 330, MY + 320, "-$10M from you", 44, RED, t_side, t_side + .6, family="Sans")
    sc += write("sh1", MX + 330, MY + 400, "POOL SHUFFLE", 44, POOL, t_shuffle - .5, t_shuffle + .1, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -20, 40)], [t_side, *pcam(.47, -30, 50), "inout"], [d, *pcam(.50, -40, 70), "lin"]]
    fx = [("clank", t_side + .2, .4, 0, dict(pitch=120)), ("marker", t_side, .4, 0, dict(sec=.6)), ("hit", t_shuffle - .4, .45, 0, dict(pitch=147)),
          ("marker", t_shuffle - .5, .4, 0, dict(sec=.6))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the three-way pie (you 70, investor 20, pool 10) and $70M; she steps toward the board, the camera holding
    for the first half of the walk (8 Dec)."""
    t_inv = at_word(b, 5, "Investor", 5)
    t_you = at_word(b, 5, "you", 5)
    t_70m = at_word(b, 5, "seventy", 5, nth=3)
    walk = [[t_70m - .1, t_70m + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_inv - .2, st("point", head=-8, brow=.6)], [t_you, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_70m, st("point", head=-10, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    cx, cy, r = MX + 180, MY + 270, 130
    sc = head("WHO OWNS WHAT")
    sc += f'<g {fade(t_inv - .3, .2)}>' + pie3(cx, cy, r, t_inv) + '</g>'
    sc += T(cx + 60, cy - 60, "20", 34, INK, anchor="middle", family="Serif", extra=fade(t_inv + .5))
    sc += T(cx + 92, cy + 30, "10", 30, "#fff", anchor="middle", family="Serif", extra=fade(t_inv + .7))
    sc += T(cx - 50, cy + 50, "70", 48, "#fff", anchor="middle", family="Serif", extra=fade(t_you))
    sc += T(MX + 350, MY + 170, "YOUR STAKE", 30, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_you)}')
    sc += write("p0", MX + 350, MY + 250, "70% x $100M", 44, INK, t_you + .2, t_70m - .2, family="Sans")
    sc += write("p1", MX + 350, MY + 380, "= $70M", 84, RED, t_70m, t_70m + .5)
    layers = pres_layers(sc, pl)
    t_mid = t_70m + .5
    cam = [[0, *pcam(.42, -20, 40)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_70m + 1.4, *pcam(.50, -40, 60), "inout"],
           [d, *board_presenter_cam(ANC["screen"], .62, -10, 70), "inout"]]
    fx = [("paper", t_inv - .3, .35, 0, dict(sec=.4, crisp=.6)), ("marker", t_you + .2, .4, 0, dict(sec=.7)), ("hit", t_70m, .5, 0, dict(pitch=147)),
          ("marker", t_70m, .35, .1, dict(sec=.4))] + presenter_steps(a, d, surface="concrete")
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_fif = at_word(b, 6, "fifteen", 6)
    t_worth = at_word(b, 6, "worth?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_worth, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "$20M for 20%, 15% pool", 56, INK, t_fif - .3, t_fif + .6)
    sc += write("y1", MX + 60, MY + 320, "Your stake: $?", 84, RED, t_worth - .4, t_worth + .4)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_fif - .3, .6, 0, dict(sec=.9)), ("marker", t_worth - .4, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
