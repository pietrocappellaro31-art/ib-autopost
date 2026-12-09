"""
Reel, 9 Dec 2026, slot B (18:00 ET), Superday in 40s #12: $20M bought 20% of a startup. The company sells for $30M.
Does the investor get $6M or $20M? The answer most people give (20% of $30M = $6M) is struck out: startup investors
buy preferred shares with a 1x liquidation preference, so in a sale the investor takes the greater of her money back
($20M) or her 20% share ($6M): $20M. The founders, with 80%, get the $10M left: two thirds of the money goes to a fifth
of the company. A sequel to #7 (w7-pre-post: $20M buys 20%, post-money $100M), the most shared Reel of the series.

Set: the factory (reel_film.factory), presenter framing in every board shot. Today's VISUAL improvements (the main one
is on Reel A, the trading floor's presenter board): a NEW character look in this series (modern_navy, the man in the
navy suit, after four Reels with the same woman), a drawn PREFERRED share certificate with a "1x" stamp, and two drawn
PIES side by side, OWNS (20 / 80) against GETS (two thirds / one third), whose slices sweep round as they are said;
the camera holds for the first half of the presenter's walk so the step reads.

Narrator: voice_clone.reel_voice("2026-12-09", "B") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The startup, the investor and every amount are invented (an example, not advice); the
terms are this example's: a standard 1x non-participating liquidation preference, one round of preferred, the rest
of the shares held by the founders, no fees or debt.

Every number worked (checked in _check()):
    Wrong answer  20% x $30M                         = $6M
    Preference    greater of $20M back or $6M        = $20M to the investor
    Founders      $30M - $20M                        = $10M for 80% of the company
    Split         20 / 30 = two thirds of the money to 20% (a fifth) of the company
Close (asked, not answered): she takes her 20% when 20% of the price beats $20M: above 20 / 20% = $100M.
Comment bonus: a sale at $200M: 20% = $40M, more than $20M, so she converts and gets $40M; founders $160M.

Hook candidates (9 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Twenty million bought twenty percent. It sells for thirty. Six million to the investor, or twenty?"  clash 5, number 5, you 1, length 4, send 4 = 19
    2. "She owns twenty percent and takes two thirds of the money. How?"                                  clash 5, number 4, you 1, length 5, send 3 = 18
    3. "Your interviewer: what is a liquidation preference?"                                             clash 1, number 0, you 4, length 5, send 2 = 12
Chosen: 1 (a two-amount choice like #7, the most shared, and the perpetuity, the best average watch).

    python3 build/reelf_liq_pref.py            stills (fast look)
    python3 build/reelf_liq_pref.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, factory,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-liq-pref"
SERIES = "#12"
VOICE = reel_voice("2026-12-09", "B")
LINES = [
    "Twenty million bought twenty percent. The company sells for thirty. Six million to the investor, or twenty?",
    "Most people say six. Twenty percent of thirty. That's wrong.",
    "Startup investors buy preferred shares, with a one times liquidation preference.",
    "In a sale, she gets her twenty million back first, or her twenty percent, whichever is more.",
    "Twenty percent of thirty is only six. So she takes twenty.",
    "The founders own eighty percent, and get ten million. Two thirds of the money goes to a fifth of the company.",
    "Your turn: above what price would she rather take her twenty percent? Comment below, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_navy"
HX = 1000
SET, ANC = factory(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
PZ = .95
PIE_R = 120
P1 = (MX + 230, MY + 290)
P2 = (MX + 580, MY + 290)
INV, FND = MUSTARD, TEAL           # investor and founders colours


def _check():
    paid, stake, sale = 20, .20, 30
    pro_rata = stake * sale
    assert abs(pro_rata - 6) < 1e-9
    inv = max(paid, pro_rata)
    assert inv == 20 and sale - inv == 10
    assert abs(inv / sale - 2 / 3) < 1e-9 and abs(stake - 1 / 5) < 1e-9
    assert abs(paid / stake - 100) < 1e-9                                       # the close
    assert abs(stake * 200 - 40) < 1e-9 and max(paid, stake * 200) == 40 and 200 - 40 == 160   # the bonus
    assert abs(paid / stake - 100) < 1e-9                                       # #7's post-money, the sequel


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
    return C.actor(f"lm{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=12, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"lp{_N[0]}", LOOK, PRX, pose, seed=12, steps=steps)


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

def certificate(t, t_stamp=None):
    """A drawn PREFERRED share certificate on the board's left, with a red '1x' stamp landing at t_stamp."""
    x, y, w, h = MX + 60, MY + 110, 380, 250
    out = (f'<g {fade(t, .3)}>' + _r(x, y, w, h, "#FBF6E8", rx=6, sw=4)
           + f'<rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" fill="none" stroke="{MUSTARD}" stroke-width="5" rx="4"/>'
           + T(x + w / 2, y + 72, "PREFERRED", 44, INK, anchor="middle", family="Serif", extra='letter-spacing="3"')
           + T(x + w / 2, y + 112, "SHARES", 28, INK, anchor="middle", extra='letter-spacing="6" opacity=".7"')
           + "".join(f'<path d="M{x + 60},{y + 150 + k * 22} L{x + w - 60},{y + 150 + k * 22}" stroke="#C9C2B0" stroke-width="4"/>' for k in range(3))
           + f'<circle cx="{x + w - 70}" cy="{y + h - 50}" r="26" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/></g>')
    if t_stamp is not None:
        sx, sy = x + w - 80, y + h - 56          # 9 Dec stills: at the top right it covered PREFERRED and the words beside it
        out += (f'<g {C.kv(opacity=[[0, 0], [t_stamp, 0], [t_stamp + .05, 1]], translate=[[0, sx, sy, -12, 1.8], [t_stamp, sx, sy, -12, 1.8], [t_stamp + .25, sx, sy, -12, 1, "out"]])}>'
                f'<rect x="-90" y="-50" width="180" height="100" rx="10" fill="#FBF6E8" fill-opacity=".6" stroke="{RED}" stroke-width="8"/>'
                + T(0, 28, "1x", 76, RED, anchor="middle", family="Serif") + '</g>')
    return out


def pie(cx, cy, frac, col, base, t, d=.6):
    """A pie: the base colour whole, and a slice of `frac` sweeping round clockwise from 12 o'clock between t and t + d."""
    r2 = PIE_R / 2
    ring = f"M{cx},{cy - r2} A{r2},{r2} 0 1 1 {cx - .01},{cy - r2}"
    return (f'<circle cx="{cx}" cy="{cy}" r="{PIE_R}" fill="{base}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="{ring}" fill="none" stroke="{col}" stroke-width="{PIE_R}" {C.kv(dash=[[0, 0], [t, 0], [t + d, frac, "out"]])}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{PIE_R}" fill="none" stroke="{INK}" stroke-width="4"/>')


def pies(t_owns, t_gets, t_lab=None):
    out = T(P1[0], P1[1] - PIE_R - 22, "OWNS", 34, INK, anchor="middle", extra=f'letter-spacing="4" {fade(t_owns - .2)}')
    out += f'<g {fade(t_owns - .2, .2)}>' + pie(*P1, .2, INV, FND, t_owns) + '</g>'
    out += T(P1[0] + 52, P1[1] - 34, "20%", 34, INK, anchor="middle", family="Serif", extra=fade(t_owns + .5))
    out += T(P1[0] - 20, P1[1] + 60, "80%", 40, "#fff", anchor="middle", family="Serif", extra=fade(t_owns + .5))
    out += T(P2[0], P2[1] - PIE_R - 22, "GETS", 34, INK, anchor="middle", extra=f'letter-spacing="4" {fade(t_gets - .2)}')
    out += f'<g {fade(t_gets - .2, .2)}>' + pie(*P2, 2 / 3, INV, FND, t_gets) + '</g>'
    out += T(P2[0] + 50, P2[1] + 30, "$20M", 40, INK, anchor="middle", family="Serif", extra=fade(t_gets + .5))
    out += T(P2[0] - 62, P2[1] - 30, "$10M", 34, "#fff", anchor="middle", family="Serif", extra=fade(t_gets + .5))
    if t_lab is not None:
        out += T(MX + MW / 2, MY + MH - 22, "investor", 28, MUSTARD, anchor="end", extra=f'letter-spacing="2" {fade(t_lab)}')
        out += T(MX + MW / 2 + 24, MY + MH - 22, "founders", 28, TEAL, extra=f'letter-spacing="2" {fade(t_lab)}')
    return out


def options(t_a, t_b, t_more=None, t_six=None, t_pick=None, t_strike=None):
    """The two choices: A money back $20M, B 20% of the sale; 'whichever is more'."""
    xa, xb, y = MX + 60, MX + 430, MY + 150
    out = (f'<g {fade(t_a)}>' + T(xa, y, "MONEY BACK", 30, INK, extra='letter-spacing="2" opacity=".7"')
           + T(xa, y + 96, "$20M", 92, MUSTARD, family="Serif") + '</g>')
    out += (f'<g {fade(t_b)}>' + T(xb, y, "HER 20%", 30, INK, extra='letter-spacing="2" opacity=".7"')
            + T(xb, y + 96, "20% x 30", 64, TEAL, family="Serif") + '</g>')
    if t_more is not None:
        out += write("more", MX + 60, MY + 390, "whichever is more", 50, RED, t_more, t_more + .6, family="Sans")
    if t_six is not None:
        out += write("six", xb, y + 196, "= $6M", 76, TEAL, t_six, t_six + .35)
    if t_strike is not None:
        out += f'<path d="M{xb - 10},{y + 170} L{xb + 230},{y + 156}" stroke="{RED}" stroke-width="10" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_strike, 0], [t_strike + .3, 1]])}/>'
    if t_pick is not None:
        out += (f'<ellipse cx="{xa + 120}" cy="{y + 70}" rx="148" ry="54" fill="none" stroke="{GREEN}" stroke-width="8" '
                f'{C.kv(dash=[[0, 0], [t_pick, 0], [t_pick + .45, 1]])}/>')
    return out


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_bought = at_word(b, 0, "bought", 0)
    t_sells = at_word(b, 0, "sells", 0)
    t_inv = at_word(b, 0, "investor,", 0)
    t_20 = at_word(b, 0, "twenty?", 0)
    wm = man([[0, st("hold_up", head=-2, brow=.4)], [t_bought, st("point", head=-6, brow=.5)], [t_sells, st("hold_up", head=-4, brow=.7)],
              [t_inv, st("reach", head=-2, brow=.9)], [t_20, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, at_word(b, 0, "twenty?", 0, end=True) + .3)
    sc = head("THE STARTUP IS SOLD")
    sc += T(MX + 60, MY + 150, "PAID FOR 20%", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$20M", 96, MUSTARD, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "SOLD FOR", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "$30M", 96, GREEN, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "$6M or $20M?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$20M", True), (" bought 20%.", False)], [("Sold for ", False), ("$30M.", True)], [("Investor gets", False)], [("$6M or $20M?", True)]],
                 at=0, d=hook_end, top=300, size=88, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_bought, .3, 0, dict(pitch=196)), ("hit", t_sells, .3, 0, dict(pitch=262)),
          ("hit", t_20, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_six = at_word(b, 1, "six.", 1)
    t_of = at_word(b, 1, "thirty.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_six - .2, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [.05, 0], [.3, 1]], translate=[[0, tx, ty + 20, 0, .42], [.05, tx, ty + 20, 0, .42], [.4, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "20% of $30M", 56, TEAL, anchor="middle", family="Serif", extra=fade(t_of - .5, .2))
               + T(0, 72, "= $6M", 60, INK, anchor="middle", family="Serif", extra=fade(t_six - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", .2, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_pref = at_word(b, 2, "preferred", 2)
    t_one = at_word(b, 2, "one", 2)
    t_liq = at_word(b, 2, "liquidation", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_pref, st("point", head=-8, brow=.5)], [t_one, st("hold_up", head=-6, brow=.8)],
                  [t_liq, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("WHAT SHE BOUGHT")
    sc += certificate(t_pref - .3, t_stamp=t_one)
    sc += write("lp0", MX + 470, MY + 170, "liquidation", 46, INK, t_liq - .1, t_liq + .5, family="Sans")
    sc += write("lp1", MX + 470, MY + 230, "preference", 46, INK, t_liq + .3, t_liq + .9, family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.36, -60, 90)], [t_one, *pcam(.46, -30, 40), "lin"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("paper", t_pref - .3, .45, 0, dict(sec=.5, crisp=.7)), ("stamp", t_one, .55, 0), ("marker", t_liq - .1, .5, 0, dict(sec=.9))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_back = at_word(b, 3, "back", 3)
    t_her = at_word(b, 3, "her", 3, nth=2)
    t_more = at_word(b, 3, "whichever", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_back - .3, st("point", head=-8, brow=.6)], [t_her, st("hold_up", head=-6, brow=.8)],
                  [t_more, st("shrug", head=-4, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = head("IN A SALE, SHE TAKES")
    sc += options(t_back - .4, t_her, t_more=t_more)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -40, 40)], [t_more, *pcam(.48, -10, 30), "lin"], [d, *pcam(.51, 0, 20), "lin"]]
    fx = [("marker", t_back - .4, .4, 0, dict(sec=.5)), ("marker", t_her, .4, 0, dict(sec=.5)), ("hit", t_more, .4, 0, dict(pitch=262)),
          ("marker", t_more, .45, .2, dict(sec=.6))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_six = at_word(b, 4, "six.", 4)
    t_takes = at_word(b, 4, "takes", 4)
    t_tw = at_word(b, 4, "twenty.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_six - .3, st("point", head=-6, brow=.6)], [t_takes, st("hold_up", head=-8, brow=1, mouth=1)], [d, st("point", head=-8, brow=.7)]])
    sc = head("IN A SALE, SHE TAKES")
    sc += options(-5, -5, t_six=t_six - .2, t_strike=t_takes - .1, t_pick=t_tw - .1)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -20, 40)], [t_takes, *pcam(.47, -30, 50), "inout"], [d, *pcam(.50, -40, 70), "lin"]]
    fx = [("marker", t_six - .2, .4, 0, dict(sec=.4)), ("quill", t_takes - .1, .3, 0, dict(sec=.3, rate=4)), ("hit", t_tw, .45, 0, dict(pitch=147)),
          ("marker", t_tw - .1, .4, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: two pies, OWNS 20 / 80 and GETS two thirds / one third, and he STEPS toward the board; the camera holds
    for the first half of the walk so the step reads (8 Dec open item 4)."""
    t_found = at_word(b, 5, "founders", 5)
    t_ten = at_word(b, 5, "ten", 5)
    t_two = at_word(b, 5, "two", 5)
    t_fifth = at_word(b, 5, "fifth", 5)
    walk = [[t_two - .1, t_two + 1.1, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_found - .2, st("point", head=-8, brow=.6)], [t_two, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_fifth, st("point", head=-10, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("OWNS A FIFTH, GETS TWO THIRDS")
    sc += pies(t_found, t_ten - .1, t_lab=t_two)
    layers = pres_layers(sc, pl)
    t_mid = t_two + .5
    cam = [[0, *pcam(.42, -20, 40)], [t_mid, *pcam(.44, -20, 40), "lin"], [t_two + 1.4, *pcam(.50, -40, 60), "inout"],
           [d, *board_presenter_cam(ANC["screen"], .62, -10, 70), "inout"]]
    fx = [("paper", t_found - .2, .35, 0, dict(sec=.4, crisp=.6)), ("clink", t_ten - .1, .4, 0, dict(glass=False)), ("hit", t_two, .5, 0, dict(pitch=147)),
          ("marker", t_fifth, .35, 0, dict(sec=.4))] + presenter_steps(a, d, surface="concrete")
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_above = at_word(b, 6, "above", 6)
    t_pct = at_word(b, 6, "percent?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_pct, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "She takes her 20%", 62, INK, t_above - .1, t_above + .8)
    sc += write("y1", MX + 60, MY + 320, "above $? sale", 84, RED, t_pct - .3, t_pct + .4)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_above - .1, .6, 0, dict(sec=.9)), ("marker", t_pct - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
