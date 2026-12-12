"""
Reel, 12 Dec 2026, slot A (12:30 ET), Superday in 40s #17: buy a company's shares, or its assets, for the same $100M.
Which one saves $15M of tax? The answer most people give (same company, same price, no difference) is struck out. The
company's assets carry a tax value (tax basis) of $40M: what is left to deduct from future profit. Buy the shares and
the company keeps that $40M. Buy the assets and the buyer's tax value is what it paid, $100M: $60M more to deduct over
the years; at an example 25% tax rate, $15M of tax saved (before discounting, spread over the years). So buyers ask for
assets, and sellers often push back (an asset sale can cost the seller more tax).

Rule source (opened in the run, 12 Dec): IRS, Instructions for Form 8594 (Asset Acquisition Statement Under Section
1060): "the purchaser's basis in the assets is determined only by the amount paid for the assets"
(https://www.irs.gov/instructions/i8594). The 25% rate is this example's assumption (said on screen as an example), the
company and every amount are invented; not tax advice.

Set: the vault (reel_film.vault), presenter framing in every board shot. Today's VISUAL improvement: the first moving
GAUGE in our Reels: a drawn TAX VALUE dial on the board whose needle swings to the amount as it is said ($40M, then
$100M on 'paid'), plus the hook's two choices as objects in the world on the table beside her (a SHARES certificate
and an ASSETS crate that slide in on their words), not on the board behind the hook text.

Narrator: voice_clone.reel_voice("2026-12-12", "A") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said in
the last line and shown.

Every number worked (checked in _check()):
    Price                                   $100M either way
    Tax value kept (shares)                 $40M
    Tax value (assets) = amount paid        $100M
    Extra to deduct                         $100M - $40M          = $60M
    Tax saved at 25%                        25% x $60M            = $15M (over the years, before discounting)
Close (asked, not answered): tax value $80M: 100 - 80 = $20M; 25% x 20 = $5M.
Comment bonus: at the 21% US federal corporate rate, 21% x $60M = $12.6M.

Hook candidates (12 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Buy a company's shares, or its assets. Same hundred million. Which one saves fifteen million of tax?"  clash 4, number 5, you 2, length 4, send 4 = 19
    2. "Same company, same price, and one deal saves fifteen million of tax. Why?"                            clash 4, number 4, you 1, length 4, send 3 = 16
    3. "Your interviewer: asset deal or stock deal?"                                                         clash 2, number 0, you 4, length 5, send 2 = 13
Chosen: 1 (a two-way choice with one amount: the shape of #14, our best average watch at 21.4 s; 17 spoken words).

    python3 build/reelf_asset_deal.py            stills (fast look)
    python3 build/reelf_asset_deal.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w8-asset-deal"
SERIES = "#17"
VOICE = reel_voice("2026-12-12", "A")
LINES = [
    "Buy a company's shares, or its assets. Same hundred million. Which one saves fifteen million of tax?",
    "Most people say it makes no difference. Same company, same price. That's wrong.",
    "The assets carry a tax value of forty million: what's left to deduct from future profit.",
    "Buy the shares, and that forty stays. Buy the assets, and your tax value is what you paid: a hundred million.",
    "That gives you sixty million more to deduct, over the years.",
    "At a twenty five percent tax rate, that's fifteen million of tax saved. So buyers ask for assets, and sellers often push back.",
    "Your turn: what if the tax value was eighty million? Comment below, and follow for a new interview question every day.",
]
HOLDS = {3: .4, 4: .2, 5: .3}

LOOK = "modern_suit_f2"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
NAVY = "#33406A"
GX, GY, GR = MX + 200, MY + 360, 150      # the gauge: centre and radius on the board


def _check():
    price, kept, rate = 100, 40, .25
    extra = price - kept
    assert extra == 60 and round(rate * extra, 2) == 15
    assert round(rate * (price - 80), 2) == 5                     # the close
    assert round(.21 * extra, 2) == 12.6                           # the bonus
    assert GY - GR > MY + 90 and GX - GR > MX + 20                 # the dial under the header, inside the board
    assert len(LINES[0].split()) <= 17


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
    return C.actor(f"ad{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=21, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"aq{_N[0]}", LOOK, PRX, pose, seed=21, steps=steps)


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

def ang(v):
    """Needle angle for a tax value v ($M) on a 0 to 100 dial: -90 (left) to +90 (right)."""
    return round(-90 + 180 * v / 100, 1)


def gauge(keys, label_at=-1, red_from=None):
    """12 Dec (visual improvement): the TAX VALUE dial. keys: [[t, value], ...]; the needle swings between them."""
    out = ''
    out += f'<path d="M{GX - GR},{GY} A{GR},{GR} 0 0 1 {GX + GR},{GY}" fill="#FBF6E8" stroke="{INK}" stroke-width="5"/>'
    if red_from is not None:
        a0 = ang(red_from[1])
        import math
        x0 = GX + GR * math.sin(math.radians(a0))
        y0 = GY - GR * math.cos(math.radians(a0))
        out += (f'<path d="M{GX},{GY} L{x0:.1f},{y0:.1f} A{GR},{GR} 0 0 1 {GX + GR},{GY} Z" fill="{GREEN}" opacity=".55" '
                f'{fade(red_from[0], .4)}/>')
    for k in range(0, 101, 20):
        import math
        a = math.radians(ang(k))
        x1, y1 = GX + (GR - 6) * math.sin(a), GY - (GR - 6) * math.cos(a)
        x2, y2 = GX + (GR - 30) * math.sin(a), GY - (GR - 30) * math.cos(a)
        out += f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{INK}" stroke-width="4"/>'
    out += T(GX - GR + 6, GY + 34, "0", 26, INK, anchor="middle")
    out += T(GX + GR - 6, GY + 34, "$100M", 26, INK, anchor="middle")
    out += T(GX, GY + 40, "TAX VALUE", 26, INK, anchor="middle", extra=f'letter-spacing="2" {fade(label_at)}')
    # ease each swing: hold at the old value until the key time, swing in .6 s with a small overshoot
    tr = [[0, GX, GY, ang(keys[0][1])]]
    for i in range(1, len(keys)):
        t, v = keys[i]
        prev = ang(keys[i - 1][1])
        tr += [[t, GX, GY, prev], [t + .45, GX, GY, ang(v) + 4, 1, "out"], [t + .7, GX, GY, ang(v), 1, "inout"]]
    out += (f'<g {C.kv(translate=tr)}><path d="M-9,0 L0,{-GR + 24} L9,0 Z" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
            f'<circle r="16" fill="{INK}"/></g>')
    return out


def certificate(x, y, t_in):
    """A SHARES certificate on the table, sliding in from the left on its word."""
    g = (_r(0, 0, 200, 130, "#FBF6E8", rx=6, sw=4) + f'<rect x="10" y="10" width="180" height="110" fill="none" stroke="{MUSTARD}" stroke-width="4" rx="4"/>'
         + T(100, 56, "SHARES", 34, INK, anchor="middle", extra='letter-spacing="3"')
         + f'<circle cx="100" cy="92" r="18" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
    return f'<g {C.kv(translate=[[0, x - 260, y, 0, .8], [t_in - .2, x - 260, y, 0, .8], [t_in + .3, x, y, 0, .8, "out"]], opacity=[[0, 0], [t_in - .2, 0], [t_in, 1]])}>{g}</g>'


def crate(x, y, t_in):
    """An ASSETS crate on the table (a machine, a truck and a building drawn on its side), dropping in on its word."""
    g = (_r(0, 0, 220, 150, "#B9874F", rx=4, sw=4) + "".join(f'<path d="M0,{k} L220,{k}" stroke="{INK}" stroke-width="3"/>' for k in (50, 100))
         + T(110, 36, "ASSETS", 30, INK, anchor="middle", extra='letter-spacing="3"')
         + _r(26, 64, 44, 28, TEAL, rx=3, sw=2.4) + _r(92, 58, 36, 34, "#E8E1D4", rx=2, sw=2.4) + _r(150, 66, 46, 26, MUSTARD, rx=3, sw=2.4)
         + f'<circle cx="160" cy="96" r="7" fill="{INK}"/><circle cx="186" cy="96" r="7" fill="{INK}"/>')
    return f'<g {C.kv(translate=[[0, x, y - 300, 0, .7], [t_in - .3, x, y - 300, 0, .7], [t_in + .1, x, y, 0, .7, "in"], [t_in + .25, x, y - 14, 0, .7], [t_in + .4, x, y, 0, .7, "out"]], opacity=[[0, 0], [t_in - .3, 0], [t_in - .2, 1]])}>{g}</g>'


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_sh = at_word(b, 0, "shares,", 0)
    t_as = at_word(b, 0, "assets.", 0)
    t_same = at_word(b, 0, "Same", 0)
    t_saves = at_word(b, 0, "saves", 0)
    t_tax = at_word(b, 0, "tax?", 0)
    wm = woman([[0, st("hold_up", head=-2, brow=.4)], [t_sh, st("point", head=-6, brow=.5)], [t_as, st("reach", head=-4, brow=.7)],
                [t_saves, st("hold_up", head=-2, brow=.9)], [t_tax, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "tax?", 0, end=True) + .3)
    sc = head("THE DEAL")
    sc += T(MX + 60, MY + 150, "BUY THE SHARES", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 240, "$100M", 90, NAVY, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "BUY THE ASSETS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 240, "$100M", 90, NAVY, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Which saves $15M?", 72, RED, hook_end + .5, hook_end + 1.1)
    # 12 Dec stills: the vault's board is cream, so the hook words sat on the board's own writing: a navy panel
    # covers it while the hook is on screen (as the deal room's hook board), gone as the camera swings to the board
    sc += f'<rect x="{MX - 6}" y="{MY - 6}" width="{MW + 12}" height="{MH + 12}" fill="{NAVY}" {gone(hook_end - .1, .4)}/>'
    # 12 Dec stills: the crate ran into Instagram's right-hand column: both objects smaller and closer to her
    table = f'<g {gone(hook_end + .2, .4)}>' + certificate(HX - 265, 778, t_sh) + crate(HX - 85, 770, t_as) + '</g>'
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, cam_x(PX_ + 190, .8), cam_y(720, .8), 1.08], [hook_end - .3, cam_x(PX_ + 170, .8), cam_y(706, .8), 1.18, "lin"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("Shares", True), (" or ", False), ("assets?", True)], [("Same ", False), ("$100M", True), (".", False)],
                  [("Which saves ", False), ("$15M", True)], [("of tax?", False)]], at=0, d=hook_end, top=300, size=84, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("paper", t_sh - .1, .4, 0, dict(sec=.4, crisp=.7)), ("clank", t_as + .1, .45, 0, dict(pitch=110)),
          ("hit", t_saves, .3, 0, dict(pitch=262)), ("hit", t_tax, .35, 0, dict(pitch=330))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_no = at_word(b, 1, "difference.", 1)
    t_same = at_word(b, 1, "price.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_no - .3, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "same $100M", 56, TEAL, anchor="middle", family="Serif", extra=fade(t_no - .4, .2))
               + T(0, 72, "same tax", 60, INK, anchor="middle", family="Serif", extra=fade(t_same - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .12, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    """The dial appears and swings to $40M on 'forty'; beside it, what a tax value is."""
    t_tv = at_word(b, 2, "tax", 2)
    t_40 = at_word(b, 2, "forty", 2)
    t_ded = at_word(b, 2, "deduct", 2)
    t_fut = at_word(b, 2, "future", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_tv - .2, st("point", head=-8, brow=.5)], [t_40, st("hold_up", head=-6, brow=.8)],
                  [t_ded, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("THE COMPANY'S ASSETS")
    sc += f'<g {fade(t_tv - .3, .3)}>' + gauge([[0, 0], [t_40, 40]], label_at=t_tv) + '</g>'
    sc += write("g40", GX, GY - GR - 14, "$40M", 44, RED, t_40 + .3, t_40 + .7, anchor="middle")
    sc += write("d0", MX + 420, MY + 200, "Left to deduct", 38, INK, t_ded - .2, t_ded + .4, family="Sans")
    sc += write("d1", MX + 420, MY + 256, "from future", 38, INK, t_fut - .2, t_fut + .3, family="Sans")
    sc += write("d2", MX + 420, MY + 312, "profit", 38, INK, t_fut + .2, t_fut + .5, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.38, -60, 80)], [t_40, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("clank", t_tv - .2, .3, 0, dict(pitch=180)), ("flap", t_40, .35, .2, dict()), ("hit", t_40 + .4, .3, 0, dict(pitch=220)),
          ("marker", t_ded - .2, .4, 0, dict(sec=.9))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    """SHARES: the needle stays at $40M. ASSETS: it swings to $100M on 'paid'. The IRS rule in small print."""
    t_sh = at_word(b, 3, "shares,", 3)
    t_st = at_word(b, 3, "stays.", 3)
    t_as = at_word(b, 3, "assets,", 3)
    t_paid = at_word(b, 3, "paid:", 3)
    t_hun = at_word(b, 3, "hundred", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_sh, st("point", head=-8, brow=.6)], [t_as, st("hold_up", head=-6, brow=.9, mouth=1)],
                  [t_paid, st("point", head=-10, brow=1)], [d, st("point", head=-8, brow=.7)]])
    sc = head("SHARES OR ASSETS?")
    sc += gauge([[0, 40], [t_paid, 100]], label_at=-1, red_from=(t_hun, 40))
    sc += write("s0", MX + 420, MY + 170, "Shares: $40M stays", 36, INK, t_sh, t_st + .2, family="Sans")
    sc += write("s1", MX + 420, MY + 250, "Assets: = price", 36, INK, t_as, t_paid, family="Sans")
    sc += write("s2", MX + 420, MY + 330, "$100M", 76, GREEN, t_hun - .1, t_hun + .4)
    sc += T(MX + 420, MY + 400, "IRS: basis = amount paid", 24, INK, extra=f'opacity=".75" {fade(t_hun + .3)}')
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_paid, *pcam(.46, 0, 30), "lin"], [d, *pcam(.48, 0, 20), "lin"]]
    fx = [("marker", t_sh, .35, 0, dict(sec=.8)), ("marker", t_as, .35, 0, dict(sec=.6)), ("flap", t_paid, .35, .2, dict()),
          ("hit", t_hun, .4, 0, dict(pitch=262))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    """The gap $100M - $40M = $60M bracketed on the dial; five year pages turn ('over the years')."""
    t_60 = at_word(b, 4, "sixty", 4)
    t_ded = at_word(b, 4, "deduct,", 4)
    t_yrs = at_word(b, 4, "years.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_60, st("hold_up", head=-8, brow=1, mouth=1)], [t_yrs, st("point", head=-6, brow=.7)],
                  [d, st("point", head=-8, brow=.7)]])
    sc = head("THE EXTRA")
    sc += gauge([[0, 100]], red_from=(-1, 40))
    sc += write("e0", MX + 420, MY + 190, "100 - 40", 54, INK, t_60 - .4, t_60)
    sc += write("e1", MX + 420, MY + 290, "= $60M", 80, GREEN, t_60, t_60 + .5)
    sc += write("e2", MX + 420, MY + 350, "more to deduct", 32, INK, t_ded - .1, t_ded + .4, family="Sans")
    # calendar pages turning over the years, small, bottom right
    for k in range(5):
        tk = t_yrs - .3 + k * .14
        sc += (f'<g {C.kv(opacity=[[0, 0], [tk, 0], [tk + .1, 1]], translate=[[0, MX + 420 + k * 44, MY + 375], [tk, MX + 420 + k * 44, MY + 365], [tk + .2, MX + 420 + k * 44, MY + 375, 0, 1, "out"]])}>'
               + _r(0, 0, 38, 44, "#FBF6E8", rx=3, sw=2.4) + _r(0, 0, 38, 12, RED, rx=3, sw=2.4)
               + T(19, 38, f"Y{k + 1}", 18, INK, anchor="middle") + '</g>')
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, 0, 40)], [t_60, *pcam(.46, 0, 40), "lin"], [d, *pcam(.48, 0, 60), "lin"]]
    fx = [("marker", t_60 - .4, .4, 0, dict(sec=.5)), ("hit", t_60, .4, 0, dict(pitch=196)), ("paper", t_yrs - .3, .35, 0, dict(sec=.7, crisp=.8))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: 25% x $60M = $15M TAX SAVED, coins stacking; then BUYERS: ASSETS / SELLERS: PUSH BACK."""
    t_25 = at_word(b, 5, "twenty", 5)
    t_15 = at_word(b, 5, "fifteen", 5)
    t_buy = at_word(b, 5, "buyers", 5)
    t_sell = at_word(b, 5, "sellers", 5)
    walk = [[t_15 - .1, t_15 + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_25 - .2, st("point", head=-8, brow=.6)], [t_15, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_buy, st("point", head=-10, brow=.9)], [t_sell, st("shrug", head=-4, brow=.8)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("TAX SAVED")
    sc += write("p0", MX + 60, MY + 170, "25% x $60M", 56, INK, t_25 - .2, t_25 + .6)
    sc += write("p1", MX + 60, MY + 290, "= $15M", 100, RED, t_15 - .1, t_15 + .5)
    sc += T(MX + 60, MY + 334, "example rate, over years", 30, INK, extra=f'opacity=".75" {fade(t_15 + .4)}')
    for k in range(6):
        tk = t_15 + .1 + k * .1
        sc += (f'<g {C.kv(opacity=[[0, 0], [tk, 0], [tk + .05, 1]], translate=[[0, MX + 520, MY + 160], [tk, MX + 520, MY + 160], [tk + .25, MX + 520, MY + 330 - k * 22, 0, 1, "in"]])}>'
               f'<ellipse cx="0" cy="0" rx="58" ry="16" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/></g>')
    sc += write("p2", MX + 60, MY + 400, "Buyers: assets.", 34, GREEN, t_buy - .1, t_buy + .4, family="Sans")
    sc += write("p3", MX + 360, MY + 400, "Sellers: push back.", 34, RED, t_sell - .1, t_sell + .5, family="Sans")
    layers = pres_layers(sc, pl)
    t_mid = t_15 + .5
    cam = [[0, *pcam(.40, -30, 50)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_15 + 1.4, *pcam(.48, -10, 60), "lin"],
           [d, *board_presenter_cam(ANC["screen"], .58, 0, 70), "lin"]]
    fx = ([("marker", t_25 - .2, .35, 0, dict(sec=.7)), ("hit", t_15, .5, 0, dict(pitch=147)), ("clink", t_15 + .15, .4, .1, dict(glass=False)),
           ("marker", t_buy - .1, .3, 0, dict(sec=.4)), ("marker", t_sell - .1, .3, 0, dict(sec=.5))] + presenter_steps(a, d, surface="stone"))
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_tv = at_word(b, 6, "tax", 6)
    t_80 = at_word(b, 6, "million?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_80, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += gauge([[0, 100], [t_80 - .2, 80]], red_from=(-1, 80))
    sc += write("y0", MX + 420, MY + 200, "Tax value", 46, INK, t_tv - .2, t_tv + .4, family="Sans")
    sc += write("y1", MX + 420, MY + 300, "$80M?", 84, RED, t_80 - .3, t_80 + .4)
    sc += write("y2", MX + 420, MY + 370, "Tax saved?", 40, INK, t_80 + .3, t_80 + .8, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_tv - .2, .5, 0, dict(sec=.7)), ("flap", t_80 - .2, .3, .2, dict()), ("marker", t_80 - .3, .5, 0, dict(sec=.8)),
          ("tap", t_fol + .9, .45, .2, dict())]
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
