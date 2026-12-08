"""
Reel, 8 Dec 2026, slot B (18:00 ET), Superday in 40s #10: a hundred million dollar bond becomes a hundred and sixty
million of stock. Who pays? The answer most people give (the company, in cash) is struck out: it is a convertible bond,
swappable for shares at $50 each, so $100M buys 2M shares; the stock climbs to $80, the 2M shares are worth $160M and
the lenders swap; no cash leaves the company, it issues 2M new shares, and the old owners (10M shares) now own 10 of
12: they paid, with a sixth of the company. The interview classic behind it: convertibles in the diluted share count
(if the stock is above the conversion price, count the new shares and drop the bond from debt).

Set: the vault (reel_film.vault), now with the presenter framing in every board shot (the 7 Dec open item 4: the
vault had only the person behind the counting table). Today's VISUAL improvement: the presenter WALKS
(reel_film.presenter(steps=...): legs on the gait, the shadow following, footsteps on the stone) toward the board as
the payoff lands; plus new drawn diagrams: a share-price line drawn from $50 to $80, and an ownership pie that splits
from one whole into 12 slices with 2 turning to the lenders' colour; a bond certificate on the table that turns into
share certificates.

Narrator: voice_clone.reel_voice("2026-12-08", "B") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The company, the bond and every amount are invented (an example, not advice); interest and
fees are left out.

Every number worked (checked in _check()):
    Conversion     $100M / $50 a share             = 2M shares
    Stock at $80   2M x $80                         = $160M  (more than the $100M back in cash: the lenders swap)
    Owners         10M old shares + 2M new = 12M;   10 / 12 = 5/6 kept, 2 / 12 = 1/6 given up
Close (asked, not answered): stock at $40: 2M x $40 = $80M < $100M, so the lenders take the $100M back and no shares
are issued.
Comment bonus: the share price at which the lenders don't care: $100M / 2M = $50.

Hook candidates (8 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "A hundred million bond becomes a hundred sixty million of stock. Who pays?"  clash 4, number 5, you 1, length 5, send 4 = 19
    2. "Borrow $100M, never pay it back. Legal?"                                      clash 5, number 4, you 1, length 5, send 3 = 18
    3. "Your interviewer: how do convertibles hit the share count?"                    clash 1, number 0, you 4, length 4, send 2 = 11
Chosen: 1 (two amounts and a stakes question in the first line, 13 spoken words; 2 is a little misleading).

    python3 build/reelf_convertible.py            stills (fast look)
    python3 build/reelf_convertible.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, presenter_steps,
                       board_presenter_cam, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-convertible"
SERIES = "#10"
VOICE = reel_voice("2026-12-08", "B")
LINES = [
    "A hundred million bond becomes a hundred sixty million of stock. Who pays?",
    "Most people say the company, in cash. That's wrong.",
    "It's a convertible: swap it for shares at fifty dollars. A hundred million over fifty: two million shares.",
    "The stock hits eighty. Two million times eighty is a hundred sixty million, so the lenders swap.",
    "But no cash leaves. The company prints two million new shares.",
    "The owners had ten million shares. Now they own ten of twelve. They paid, with a sixth of the company.",
    "Your turn: what if the stock fell to forty? Comment below, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f2"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
PCX, PCY, PR = MX + 590, MY + 280, 140          # the ownership pie


def _check():
    bond, conv, price, old = 100, 50, 80, 10
    new = bond / conv
    assert new == 2
    assert new * price == 160 and new * price > bond
    assert abs(old / (old + new) - 5 / 6) < 1e-9 and abs(new / (old + new) - 1 / 6) < 1e-9
    assert new * 40 == 80 and new * 40 < bond                       # the close
    assert bond / new == 50                                         # the bonus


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
    return C.actor(f"cv{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=10, scale=1.0)


def pres(pose, steps=None):
    _N[0] += 1
    return presenter(f"cq{_N[0]}", LOOK, PRX, pose, seed=10, steps=steps)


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


def bond_cert(t_in=None, t_out=None):
    """A bond certificate standing on the counting table: cream paper, a border, BOND $100M."""
    x, y = HX + 60, 740
    c = (_r(x, y, 230, 160, "#F2E6C8", rx=4, sw=3) + f'<rect x="{x + 10}" y="{y + 10}" width="210" height="140" fill="none" stroke="#B8923E" stroke-width="3"/>'
         + T(x + 115, y + 62, "BOND", 34, INK, anchor="middle", family="Serif") + T(x + 115, y + 118, "$100M", 44, RED, anchor="middle", family="Serif"))
    keys = [[0, 1]]
    if t_in is not None:
        keys = [[0, 0], [t_in, 0], [t_in + .3, 1]]
    if t_out is not None:
        keys = keys + [[t_out, 1], [t_out + .35, 0]]
    return f'<g {C.kv(opacity=keys)}>{c}</g>'


def share_certs(t=None):
    """Two stacks of share certificates (2M new shares) counted onto the table."""
    x0 = HX + 40
    out = ""
    for s in range(2):
        for k in range(6):
            x, y = x0 + s * 150, 905 - 16 * (k + 1)
            p = _r(x, y, 130, 14, "#CFE3E8", rx=2, sw=2) + f'<path d="M{x + 10},{y + 7} L{x + 120},{y + 7}" stroke="{TEAL}" stroke-width="2"/>'
            n = s * 6 + k
            out += p if t is None else f'<g {C.kv(opacity=[[0, 0], [t + n * .06, 0], [t + n * .06 + .05, 1]], translate=[[0, 0, -30], [t + n * .06, 0, -30], [t + n * .06 + .1, 0, 0, "out"]])}>{p}</g>'
    out += T(x0 + 140, 975, "2M NEW SHARES", 28, "#F2E6C8", anchor="middle", extra=f'letter-spacing="1" {fade(t if t is not None else -5)}')
    return out


def price_chart(t_line, t_lab):
    """A share-price line drawn from $50 to $80 (y = MY + 400 - (p - 20) * 4.5)."""
    y = lambda p: MY + 400 - (p - 20) * 4.5
    x0, x1 = MX + 120, MX + 400          # 8 Dec stills: at MX + 70 the "$50" label hung off the board
    pts = [(x0, y(50)), (x0 + 60, y(54)), (x0 + 110, y(51)), (x0 + 170, y(62)), (x0 + 220, y(59)), (x0 + 280, y(72)), (x1, y(80))]
    d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
    out = (f'<path d="M{x0 - 20},{MY + 110} L{x0 - 20},{MY + 410} L{x1 + 30},{MY + 410}" stroke="{INK}" stroke-width="4" fill="none" {fade(t_line - .3)}/>'
           + f'<path d="M{x0 - 20},{y(50):.0f} L{x1 + 30},{y(50):.0f}" stroke="{INK}" stroke-width="2" stroke-dasharray="10 10" opacity=".5" {fade(t_line - .3)}/>'
           + f'<g {fade(t_line - .3)}>' + T(x0 - 28, y(50) + 10, "$50", 30, INK, anchor="end") + '</g>'
           + f'<path d="{d}" stroke="{GREEN}" stroke-width="8" fill="none" stroke-linejoin="round" {C.kv(dash=[[0, 0], [t_line, 0], [t_line + .9, 1, "out"]])}/>'
           + f'<g {fade(t_lab)}><circle cx="{x1}" cy="{y(80):.0f}" r="12" fill="{GREEN}"/>' + T(x1 - 10, y(80) - 24, "$80", 44, GREEN, anchor="middle", family="Serif") + '</g>')
    return out


def pie(t_split=None, t_ring=None):
    """The owners' pie: one whole (10M shares) that splits into 12 slices, 2 of them the lenders' (mustard)."""
    import math
    whole = f'<circle cx="{PCX}" cy="{PCY}" r="{PR}" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>' + T(PCX, PCY + 14, "10M", 44, "#fff", anchor="middle", family="Serif")
    sl = ""
    for k in range(12):
        a0, a1 = math.radians(-90 + k * 30), math.radians(-90 + (k + 1) * 30)
        p0 = (PCX + PR * math.cos(a0), PCY + PR * math.sin(a0))
        p1 = (PCX + PR * math.cos(a1), PCY + PR * math.sin(a1))
        col = MUSTARD if k < 2 else TEAL
        sl += f'<path d="M{PCX},{PCY} L{p0[0]:.1f},{p0[1]:.1f} A{PR},{PR} 0 0 1 {p1[0]:.1f},{p1[1]:.1f} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
    if t_split is None:
        return whole
    am = math.radians(-60)
    lab = T(PCX + (PR + 20) * math.cos(am) + 10, PCY + (PR + 20) * math.sin(am) - 6, "+2M", 34, "#8A6A1E", family="Serif")
    out = f'<g {gone(t_split, .3)}>{whole}</g><g {fade(t_split, .3)}>{sl}{lab}</g>'
    if t_ring is not None:
        a0, a1 = math.radians(-90), math.radians(-30)
        r = PR + 14
        out += (f'<path d="M{PCX + r * math.cos(a0):.1f},{PCY + r * math.sin(a0):.1f} A{r},{r} 0 0 1 {PCX + r * math.cos(a1):.1f},{PCY + r * math.sin(a1):.1f}" '
                f'fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_ring, 0], [t_ring + .4, 1]])}/>')
    return out


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_bond = at_word(b, 0, "bond", 0)
    t_sixty = at_word(b, 0, "sixty", 0)
    t_pays = at_word(b, 0, "pays?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [.15, st("point", head=-6, brow=.5)], [t_bond, st("hold_up", head=-4, brow=.7)],
                [t_sixty, st("reach", head=-4, brow=.9)], [t_pays, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_pays + .45)
    sc = head("THE BOND")
    sc += T(MX + 60, MY + 150, "LENT", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$100M", 96, RED, hook_end, hook_end + .4)
    sc += T(MX + 430, MY + 150, "GETS BACK", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 430, MY + 250, "$160M", 96, GREEN, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Who pays?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#3E454F"/></g>'
    layers = set_layers(sc, wm, table_extra=bond_cert())
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$100M", True), (" bond", False)], [("becomes ", False), ("$160M", True)], [("of stock. ", False), ("Who pays?", True)]],
                 at=0, d=hook_end, top=300, size=92, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_bond, .3, 0, dict(pitch=196)), ("hit", t_sixty, .3, 0, dict(pitch=262)),
          ("hit", t_pays, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_comp = at_word(b, 1, "company,", 1)
    t_cash = at_word(b, 1, "cash.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_comp, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_comp - .4, 0], [t_comp - .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_comp - .4, tx, ty + 20, 0, .42], [t_comp, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "The company", 56, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "pays in cash", 48, INK, anchor="middle", family="Serif", extra=fade(t_cash - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought, table_extra=bond_cert())
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.62, "sine"]]
    fx = [("paper", t_comp, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_conv = at_word(b, 2, "convertible:", 2)
    t_fifty = at_word(b, 2, "fifty", 2)
    t_over = at_word(b, 2, "over", 2)
    t_two = at_word(b, 2, "two", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_conv, st("point", head=-8, brow=.5)], [t_fifty, st("hold_up", head=-6, brow=.7)],
                  [t_two, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("A CONVERTIBLE BOND")
    sc += write("c0", MX + 60, MY + 150, "swap at $50 a share", 44, INK, t_fifty - .4, t_fifty + .4, family="Sans")
    sc += write("c1", MX + 60, MY + 270, "$100M ÷ $50", 72, INK, t_over - .3, t_over + .5)
    sc += write("c2", MX + 60, MY + 400, "= 2M shares", 80, GREEN, t_two - .1, t_two + .5)
    layers = pres_layers(sc, pl, table_extra=bond_cert())
    cam = [[0, *pcam(.38, -50, 60)], [t_over, *pcam(.45, -30, 30), "inout"], [d, *pcam(.50, -10, 20), "lin"]]
    fx = [("marker", t_conv, .4, 0, dict(sec=.5)), ("marker", t_fifty - .4, .45, 0, dict(sec=.8)), ("marker", t_over - .3, .45, 0, dict(sec=.8)),
          ("hit", t_two, .4, 0, dict(pitch=196))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_80 = at_word(b, 3, "eighty.", 3)
    t_times = at_word(b, 3, "times", 3)
    t_sixty = at_word(b, 3, "sixty", 3)
    t_swap = at_word(b, 3, "swap.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [.2, st("point", head=-8, brow=.6)], [t_80, st("hold_up", head=-6, brow=.9, mouth=1)],
                  [t_sixty, st("point", head=-8, brow=.8)], [t_swap, st("cheer", head=-4, brow=.7, mouth=1)], [d, st("cheer", head=-4, brow=.6)]])
    sc = head("THE STOCK HITS $80")
    sc += price_chart(.1, t_80 - .1)
    sc += write("p0", MX + 460, MY + 200, "2M × $80", 50, INK, t_times - .3, t_times + .4)
    sc += write("p1", MX + 460, MY + 300, "= $160M", 66, GREEN, t_sixty - .2, t_sixty + .4)
    sc += write("p2", MX + 460, MY + 390, "> $100M: swap", 38, RED, t_swap - .3, t_swap + .3, family="Sans")
    layers = pres_layers(sc, pl, table_extra=bond_cert())
    cam = [[0, *pcam(.40, -40, 40)], [t_sixty, *pcam(.47, -10, 30), "inout"], [d, *pcam(.51, 0, 20), "lin"]]
    fx = [("marker", .1, .35, 0, dict(sec=.9)), ("tick", t_80 - .1, .35, 0, dict()), ("marker", t_times - .3, .4, 0, dict(sec=.6)),
          ("hit", t_sixty, .4, 0, dict(pitch=262)), ("marker", t_swap - .3, .35, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_cash = at_word(b, 4, "cash", 4)
    t_prints = at_word(b, 4, "prints", 4)
    t_new = at_word(b, 4, "new", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_cash, st("concern", head=-4, brow=.6)], [t_prints, st("point", head=-8, brow=.8)], [d, st("hold_up", head=-8, brow=.7)]])
    sc = head("NO CASH LEAVES")
    sc += T(MX + 60, MY + 150, "CASH OUT", 34, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_cash - .4)}')
    sc += write("n0", MX + 60, MY + 260, "$0", 110, RED, t_cash - .1, t_cash + .3)
    sc += T(MX + 400, MY + 150, "NEW SHARES", 34, INK, extra=f'letter-spacing="3" opacity=".7" {fade(t_prints - .3)}')
    sc += write("n1", MX + 400, MY + 260, "+2M", 110, TEAL, t_new - .3, t_new + .2)
    table = bond_cert(t_out=t_prints - .2) + share_certs(t_prints)
    layers = pres_layers(sc, pl, table_extra=table)
    cam = [[0, *pcam(.40, -20, 40)], [t_prints, *pcam(.46, -40, 80), "inout"], [d, *pcam(.50, -50, 100), "lin"]]
    fx = [("hit", t_cash, .35, 0, dict(pitch=131)), ("paper", t_prints - .2, .45, 0, dict(sec=.5, crisp=.7)), ("paper", t_prints + .3, .35, .2, dict(sec=.6, crisp=.8)),
          ("marker", t_new - .3, .4, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the pie splits into 12, the 2 new slices ringed, and she STEPS toward the board (8 Dec)."""
    t_had = at_word(b, 5, "had", 5)
    t_12 = at_word(b, 5, "twelve.", 5)
    t_paid = at_word(b, 5, "paid,", 5)
    t_sixth = at_word(b, 5, "sixth", 5)
    walk = [[t_paid - .2, t_paid + 1.0, PRX + 150]]
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_had, st("point", head=-8, brow=.6)], [t_12, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_sixth, st("point", head=-10, brow=.9, mouth=1)], [d, st("point", head=-8, brow=.7)]], steps=walk)
    sc = head("WHO PAYS")
    sc += pie(t_split=t_12 - .3, t_ring=t_sixth - .1)
    sc += T(MX + 60, MY + 150, "OLD OWNERS", 30, INK, extra=f'letter-spacing="2" opacity=".7" {fade(t_had - .3)}')
    sc += write("o0", MX + 60, MY + 230, "10M shares", 56, TEAL, t_had, t_had + .5)
    sc += write("o1", MX + 60, MY + 320, "now 10 / 12", 56, INK, t_12 - .5, t_12 + .1)
    sc += write("o2", MX + 60, MY + 420, "gave up 1/6", 60, RED, t_sixth - .2, t_sixth + .4)
    table = share_certs()
    layers = pres_layers(sc, pl, table_extra=table)
    cam = [[0, *pcam(.42, -20, 40)], [t_12, *pcam(.47, 0, 30), "lin"], [d, *board_presenter_cam(ANC["screen"], .62, 30, 60), "inout"]]
    fx = [("marker", t_had, .4, 0, dict(sec=.5)), ("flap", t_12 - .3, .4, 0, dict()), ("marker", t_12 - .5, .35, 0, dict(sec=.5)),
          ("hit", t_sixth, .5, 0, dict(pitch=147))] + presenter_steps(a, d)
    return shot(d, layers, [a], cam, []), fx   # 8 Dec contact sheet: a "THE OWNERS" stamp sat on her face at the push-in


def s6(b, d):
    t_fell = at_word(b, 6, "fell", 6)
    t_40 = at_word(b, 6, "forty?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_40, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "Stock falls to $40:", 64, INK, t_fell - .3, t_fell + .6)
    sc += write("y1", MX + 60, MY + 320, "Swap or cash?", 84, RED, t_40 - .1, t_40 + .6)
    layers = pres_layers(sc, pl, table_extra=bond_cert())
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_fell - .3, .6, 0, dict(sec=.9)), ("marker", t_40 - .1, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
