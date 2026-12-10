"""
Reel, 10 Dec 2026, slot B (18:00 ET), Superday in 40s #14: a company lost $100M last year and made $100M this year.
Is the tax zero, or $21M? The answer most people give (the loss cancels the profit, so $0) is struck out, and so is
the other one: last year's loss is a net operating loss (NOL) carried forward, but under US federal rules a loss from
2018 or later can only cut 80% of a year's taxable income. 80% of $100M = $80M; $20M is still taxed; at 21%, $4.2M of
tax; and $20M of the loss rolls on to next year. Neither of the two hook answers is right: a third-answer reveal.

Rule source (opened in the run, 10 Dec): IRS, Instructions for Form 172 (12/2024): "Only NOLs arising after 2017 and
carried forward to a year after 2020 are subject to the 80%-of-taxable-income limit"
(https://www.irs.gov/instructions/i172). 21% is the US federal corporate income tax rate; the example leaves out state
taxes and every other deduction.

Set: the deal room (reel_film.deal_room), presenter framing in every board shot. Today's VISUAL improvements (shared
with Reel A): the hook board is never blank (two drawn bars, LAST YEAR -$100M down in red and THIS YEAR +$100M up in
green, grow on the words under the hook, on the navy panel that used to be empty), and a drawn TAX SHIELD: a hatched
block that rises over the profit column and stops at a red 80% CAP line, leaving the top $20M bare and taxed, then a
LOSS LEFT card that slides off to NEXT YEAR.

Narrator: voice_clone.reel_voice("2026-12-10", "B") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The company and every amount are invented (an example, not tax advice).

Every number worked (checked in _check()):
    Wrong answer 1  loss cancels profit: -100 + 100                     = $0 of tax
    Wrong answer 2  no loss used: 21% x $100M                           = $21M of tax
    Cap             80% x $100M of taxable income                       = $80M of loss usable this year
    Taxed           $100M - $80M                                        = $20M
    Tax             21% x $20M                                          = $4.2M
    Loss left       $100M - $80M                                        = $20M carried to next year
Close (asked, not answered): next year, another $100M: cap $80M, only $20M of loss left, so $20M used; taxable $80M;
21% x 80 = $16.8M.
Comment bonus: with no 80% cap the tax this year would be $0 and next year $21M: the total over two years is the same
$21M ($4.2M + $16.8M = $21M); the cap only moves tax earlier.

Hook candidates (10 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Lost a hundred million last year. Made a hundred million this year. Is the tax zero, or twenty one million?"  clash 5, number 5, you 1, length 3, send 4 = 18
    2. "A hundred million loss, then a hundred million profit, and the tax bill isn't zero. Why?"                  clash 4, number 4, you 1, length 3, send 3 = 15
    3. "Your interviewer: what is an NOL?"                                                                       clash 1, number 0, you 4, length 5, send 2 = 12
Chosen: 1 (two amounts and a choice; the answer is neither, a third-answer reveal tested for the first time).

    python3 build/reelf_nol_tax.py            stills (fast look)
    python3 build/reelf_nol_tax.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-nol-tax"
SERIES = "#14"
VOICE = reel_voice("2026-12-10", "B")
LINES = [
    "Lost a hundred million last year. Made a hundred million this year. Tax: zero, or twenty one million?",
    "Most people say zero. The loss cancels the profit. That's wrong.",
    "The old loss is a tax asset: a net operating loss, carried forward to cut future taxable profit.",
    "But under American tax rules, it can only cut eighty percent of a year's taxable profit.",
    "Eighty percent of a hundred is eighty. So twenty million is still taxed.",
    "At twenty one percent, that's four point two million of tax. And twenty million of loss rolls on to next year.",
    "Your turn: what's the tax next year, on another hundred million? Comment below, and follow for a new interview question every day.",
]
HOLDS = {4: .1, 5: .2}

LOOK = "modern_grey"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
NAVY = "#33406A"
PXM = 2.9                         # board px per $1M
BASE = MY + 430
CX, CWD = MX + 90, 200            # the profit column
CAP = 80


def _check():
    loss, profit, rate, cap = 100, 100, .21, .80
    assert -loss + profit == 0
    assert round(rate * profit, 2) == 21
    use = min(loss, cap * profit)
    assert use == 80 and profit - use == 20 and round(rate * (profit - use), 2) == 4.2 and loss - use == 20
    left = loss - use
    use2 = min(left, cap * profit)
    assert use2 == 20 and round(rate * (profit - use2), 2) == 16.8                      # the close
    assert round(rate * (profit - use) + rate * (profit - use2), 2) == 21                 # the bonus
    assert BASE - profit * PXM > MY + 100                                                 # the column under the header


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
    return C.actor(f"nl{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=15, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"nq{_N[0]}", LOOK, PRX, pose, seed=15, steps=steps)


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

def hook_bars(t_lost, t_made):
    """10 Dec (visual improvement): the hook board, never blank. On the navy panel the hook's words need, two drawn bars
    along the bottom: LAST YEAR -$100M grows down in red on 'Lost', THIS YEAR +$100M grows up in green on 'Made'."""
    out = f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="{NAVY}"/>'
    zy = MY + 380
    out += f'<path d="M{MX + 24},{zy} L{MX + 520},{zy}" stroke="#fff" stroke-width="4" opacity=".8"/>'
    bw = 150
    x1, x2 = MX + 60, MX + 300
    out += f'<g {grow_down(t_lost, .5)}>' + _r(x1, zy, bw, 80, RED, rx=3, sw=3) + '</g>'
    out += f'<g {grow_up(t_made, .5)}>' + _r(x2, zy - 80, bw, 80, GREEN, rx=3, sw=3) + '</g>'
    out += T(x1 + bw / 2, zy + 56, "-$100M", 40, "#fff", anchor="middle", family="Serif", extra=fade(t_lost + .3))
    out += T(x2 + bw / 2, zy - 26, "+$100M", 40, "#fff", anchor="middle", family="Serif", extra=fade(t_made + .3))
    return out


def column(t_col=-1, t_cap=None, t_shield=None, t_taxed=None):
    """The profit column $100M; the red 80% CAP line; the hatched loss shield rising to the cap; the bare top $20M."""
    out = f'<defs><pattern id="nolHatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' \
          f'<rect width="18" height="18" fill="#C9CED6"/><path d="M0,0 L0,18" stroke="#8A93A0" stroke-width="8"/></pattern></defs>'
    out += f'<path d="M{MX + 40},{BASE} L{MX + 360},{BASE}" stroke="{INK}" stroke-width="4" {fade(t_col)}/>'
    top = BASE - 100 * PXM
    out += f'<g {grow_up(t_col)}>' + _r(CX, top, CWD, 100 * PXM, GREEN, rx=3, sw=3) + '</g>'
    out += T(CX + CWD / 2, top - 14, "PROFIT $100M", 30, INK, anchor="middle", extra=f'letter-spacing="1" {fade(t_col + .3)}')
    y_cap = BASE - CAP * PXM
    if t_cap is not None:
        out += (f'<path d="M{CX - 30},{y_cap} L{CX + CWD + 30},{y_cap}" stroke="{RED}" stroke-width="7" stroke-dasharray="18 10" '
                f'{C.kv(dash=[[0, 0], [t_cap, 0], [t_cap + .45, 1]])}/>')
        # 10 Dec stills: beside the column the label ran into the board's text; it sits inside the column now
        out += T(CX + CWD / 2, y_cap - 14, "80% CAP", 32, "#fff", anchor="middle", extra=f'letter-spacing="2" {fade(t_cap + .3)}')
    if t_shield is not None:
        out += (f'<g {grow_up(t_shield, .8)}>' + f'<rect x="{CX}" y="{y_cap}" width="{CWD}" height="{CAP * PXM}" fill="url(#nolHatch)" stroke="{INK}" stroke-width="3"/>'
                + T(CX + CWD / 2, y_cap + 120, "LOSS", 40, INK, anchor="middle", extra='letter-spacing="3"')
                + T(CX + CWD / 2, y_cap + 168, "USED $80M", 30, INK, anchor="middle", extra='letter-spacing="1"') + '</g>')
    if t_taxed is not None:
        bx = CX + CWD + 12
        out += (f'<path d="M{bx},{top} L{bx + 22},{top} L{bx + 22},{y_cap} L{bx},{y_cap}" fill="none" stroke="{INK}" stroke-width="5" '
                f'{C.kv(dash=[[0, 0], [t_taxed, 0], [t_taxed + .3, 1]])}/>')
        out += write(f"tx{int(t_taxed * 100)}", bx + 36, top + 42, "TAXED: $20M", 34, INK, t_taxed + .1, t_taxed + .5, family="Sans")
    return out


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_lost = at_word(b, 0, "Lost", 0)
    t_made = at_word(b, 0, "Made", 0)
    t_tax = at_word(b, 0, "tax", 0)
    t_21 = at_word(b, 0, "million?", 0, nth=3)   # the third "million" of the line
    wm = man([[0, st("hold_up", head=-2, brow=.4)], [t_lost, st("concern", head=-4)], [t_made, st("point", head=-6, brow=.6)],
              [t_tax, st("reach", head=-2, brow=.9)], [t_21, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "million?", 0, end=True, nth=3) + .3)
    sc = head("THE TAX BILL")
    sc += T(MX + 60, MY + 150, "LAST YEAR", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "-$100M", 96, RED, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "THIS YEAR", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "+$100M", 96, GREEN, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Tax: $0 or $21M?", 76, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}>' + hook_bars(t_lost, t_made) + '</g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(700, .8), 1.12], [hook_end - .3, cam_x(PX_ + 130, .8), cam_y(690, .8), 1.22, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("Lost ", False), ("$100M", True), (" last year.", False)], [("Made ", False), ("$100M", True), (" this year.", False)],
                  [("Tax: ", False), ("$0 or $21M?", True)]], at=0, d=hook_end, top=300, size=84, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("clank", t_lost + .1, .35, 0, dict(pitch=120)), ("hit", t_made, .3, 0, dict(pitch=262)),
          ("hit", t_21, .35, 0, dict(pitch=330))]   # 10 Dec: the board marker after the hook ran into "Most people say zero" (lost in the master's word check)
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_zero = at_word(b, 1, "zero.", 1)
    t_canc = at_word(b, 1, "cancels", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_zero - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "-100 + 100 = 0", 56, TEAL, anchor="middle", family="Serif", extra=fade(t_canc - .3, .2))
               + T(0, 72, "tax $0", 60, INK, anchor="middle", family="Serif", extra=fade(t_zero - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .12, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    """The old loss as a card: TAX ASSET, NET OPERATING LOSS $100M, sliding along a CARRIED FORWARD arrow to THIS YEAR."""
    t_asset = at_word(b, 2, "asset:", 2)
    t_net = at_word(b, 2, "net", 2)
    t_carr = at_word(b, 2, "carried", 2)
    t_cut = at_word(b, 2, "cut", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_asset - .3, st("point", head=-8, brow=.5)], [t_net, st("hold_up", head=-6, brow=.8)],
                  [t_carr, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("NOL: NET OPERATING LOSS")
    sc += T(MX + 60, MY + 130, "LAST YEAR", 28, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_asset - .5)}')
    sc += T(MX + 540, MY + 130, "THIS YEAR", 28, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_carr)}')
    sc += (f'<path d="M{MX + 300},{MY + 380} L{MX + 520},{MY + 380}" stroke="{INK}" stroke-width="6" {C.kv(dash=[[0, 0], [t_carr, 0], [t_carr + .5, 1]])}/>'
           f'<path d="M{MX + 500},{MY + 362} L{MX + 524},{MY + 380} L{MX + 500},{MY + 398}" fill="none" stroke="{INK}" stroke-width="6" {fade(t_carr + .4, .1)}/>'
           + T(MX + 410, MY + 425, "CARRIED FORWARD", 24, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_carr + .2)}'))
    cw, ch = 300, 220
    card = (_r(0, 0, cw, ch, "#FBF6E8", rx=8, sw=4) + _r(0, 0, cw, 54, MUSTARD, rx=8, sw=4)
            + T(cw / 2, 38, "TAX ASSET", 30, INK, anchor="middle", extra='letter-spacing="3"')
            + T(cw / 2, 106, "LOSS", 34, INK, anchor="middle", extra='letter-spacing="3" opacity=".7"')
            + T(cw / 2, 178, "$100M", 66, RED, anchor="middle", family="Serif"))
    x0, x1, y = MX + 40, MX + 420, MY + 160
    sc += (f'<g {C.kv(opacity=[[0, 0], [t_asset - .4, 0], [t_asset - .1, 1]], translate=[[0, x0, y], [t_carr, x0, y], [t_cut, x1, y, "inout"]])}>' + card + '</g>')
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.38, -60, 80)], [t_carr, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("paper", t_asset - .4, .45, 0, dict(sec=.5, crisp=.7)), ("marker", t_carr, .4, 0, dict(sec=.6)), ("flap", t_carr + .2, .35, .2, dict())]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_us = at_word(b, 3, "American", 3)   # 10 Dec: "US" was heard as "us" in the first master
    t_80 = at_word(b, 3, "eighty", 3)
    t_tp = at_word(b, 3, "taxable", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_us, st("point", head=-8, brow=.6)], [t_80, st("hold_up", head=-6, brow=.9, mouth=1)],
                  [d, st("point", head=-8, brow=.7)]])
    sc = head("THIS YEAR")
    sc += column(t_col=.1, t_cap=t_80)
    sc += write("us0", MX + 360, MY + 150, "US rule:", 40, INK, t_us - .1, t_us + .4, family="Sans")
    sc += write("us1", MX + 360, MY + 210, "a loss can cut", 32, INK, t_80 - .4, t_80, family="Sans")
    sc += write("us2", MX + 360, MY + 260, "80% of taxable", 32, RED, t_80, t_80 + .5, family="Sans")
    sc += write("us3", MX + 360, MY + 310, "profit, at most", 32, INK, t_tp, t_tp + .5, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_80, *pcam(.46, 0, 30), "lin"], [d, *pcam(.48, 0, 20), "lin"]]
    fx = [("clank", .2, .25, 0, dict(pitch=200)), ("marker", t_us - .1, .35, 0, dict(sec=.5)), ("marker", t_80 - .4, .4, 0, dict(sec=.9)),
          ("hit", t_80, .35, 0, dict(pitch=220))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_of = at_word(b, 4, "hundred", 4)
    t_eighty = at_word(b, 4, "eighty.", 4)
    t_tw = at_word(b, 4, "twenty", 4)
    t_taxed = at_word(b, 4, "taxed.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_of, st("point", head=-6, brow=.6)], [t_tw, st("hold_up", head=-8, brow=1, mouth=1)],
                  [d, st("point", head=-8, brow=.7)]])
    sc = head("THIS YEAR")
    sc += column(t_cap=-1, t_shield=t_eighty - .6, t_taxed=t_taxed - .3)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_tw, *pcam(.46, 0, 40), "inout"], [d, *pcam(.48, 0, 60), "lin"]]
    fx = [("pump", t_eighty - .6, .25, 0, dict(sec=.8)), ("clank", t_eighty + .2, .4, 0, dict(pitch=160)), ("marker", t_taxed - .2, .4, 0, dict(sec=.6))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: 21% x $20M = $4.2M, and the LOSS LEFT $20M card sliding off to NEXT YEAR; he steps toward the board."""
    t_21 = at_word(b, 5, "twenty", 5)
    t_four = at_word(b, 5, "four", 5)
    t_rolls = at_word(b, 5, "rolls", 5)
    t_next = at_word(b, 5, "next", 5)
    walk = [[t_four - .1, t_four + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_21 - .2, st("point", head=-8, brow=.6)], [t_four, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_rolls, st("point", head=-10, brow=.9)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("THE TAX")
    sc += column(t_cap=-1, t_shield=-1, t_taxed=-1)
    sc += write("t0", MX + 400, MY + 272, "21% x $20M", 48, INK, t_21 - .2, t_21 + .5)
    sc += write("t1", MX + 400, MY + 362, "= $4.2M", 76, RED, t_four - .1, t_four + .5)
    cw, ch = 230, 80
    card = (_r(0, 0, cw, ch, "#FBF6E8", rx=8, sw=4) + T(cw / 2, 32, "LOSS LEFT", 24, INK, anchor="middle", extra='letter-spacing="2"')
            + T(cw / 2, 70, "$20M", 36, RED, anchor="middle", family="Serif"))
    y = MY + 384
    sc += (f'<g {C.kv(opacity=[[0, 0], [t_rolls - .3, 0], [t_rolls, 1]], translate=[[0, MX + 430, y], [t_rolls, MX + 400, y], [t_next + .3, MX + 520, y, "inout"]])}>' + card + '</g>')
    sc += T(MX + MW - 40, MY + 372, "NEXT YEAR", 26, INK, anchor="end", extra=f'letter-spacing="2" {fade(t_next)}')
    layers = pres_layers(sc, pl)
    t_mid = t_four + .5
    cam = [[0, *pcam(.40, -30, 50)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_four + 1.4, *pcam(.48, -10, 60), "lin"],
           [d, *board_presenter_cam(ANC["screen"], .58, 0, 70), "lin"]]   # 10 Dec: 31 s read static (eased camera after the walk)
    fx = ([("marker", t_21 - .2, .35, 0, dict(sec=.6)), ("hit", t_four, .5, 0, dict(pitch=147)), ("paper", t_rolls - .3, .35, .2, dict(sec=.5, crisp=.6)),
           ("flap", t_next, .3, .3, dict())] + presenter_steps(a, d, surface="carpet"))
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_next = at_word(b, 6, "next", 6)
    t_hund = at_word(b, 6, "million?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_hund, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "Next year: $100M again", 58, INK, t_next - .2, t_next + .7)
    sc += write("y1", MX + 60, MY + 320, "Loss left $20M. Tax?", 70, RED, t_hund - .3, t_hund + .5)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_next - .2, .6, 0, dict(sec=.9)), ("marker", t_hund - .3, .5, 0, dict(sec=.8)), ("tap", t_fol + .9, .45, .2, dict())]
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
