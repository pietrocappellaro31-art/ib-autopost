"""
Filmed beats for YouTube #20 (3 Dec 2026), the documentary: the Dutch East India Company (VOC), 1602 to 1612, the
first public share and the promise to hand the money back after ten years. Shots for build/cine.py, used by
build/youtube_ep020.py as kind="cine" beats. Sets from the 1720 films (cine_lib.street_1720, study_1720, parchment),
dressed for Amsterdam (no St Paul's dome: street_1720(dome=False); signs and notices in Dutch). Nobody is a likeness:
the people are our illustration and never speak. Every figure on screen is from the sources in youtube_ep020.py's
docstring; illustrations are badged.

Shots (fn(w, h, dur, ctx) -> dict(shots, foley, amb)):
  hook_1143  frame 0: the street's notice board fills the frame and SUBSCRIBERS counts 0 to 1,143 by 1.4 s
             (Amsterdam, 1602: Euronews; Ekama p.184); MONEY BACK IN 10 YEARS lands on 'ten years'; on 'didn't' a red
             1612: NO stamp; then the camera pulls back to the street
  ledger     the study: the chamber's capital book, open; a line SELLER f3,000 is struck through by the bookkeeper and
             BUYER f3,000 written under it on 'moved'; NO SHARE PAPERS lands on 'no share certificates' (Ekama p.190;
             the charter on transfer through the bookkeeper, Euronews). The amount is our example.
  receipt    parchment: our drawing of a receipt like the Enkhuizen one (Westfries Archief): ENKHUIZEN CHAMBER, PIETER
             HARMENSZ, f150, PAID IN FULL 9 SEPT 1606; it turns over on 'On the back' to DIVIDENDS NOTED ... TO 1650;
             HE NEVER SOLD lands last. Badged: our illustration, not the document
  price      the street by day: the board, PERCENT OF FACE VALUE, shows about 140 (1605) and counts down to about 80
             (1606) on 'eighty' (Gelderblom, de Jong and Jonker 2010, p.30)
  mace       the study: sacks of mace land on the desk; the board counts the first dividend 75% (30 AUG 1610) and
             MOSTLY REFUSED lands (Gelderblom, de Jong and Jonker 2012, p.14, fn 13)
  y1612      the street at dusk: the board reads CHARTER 1602: WOUND UP AFTER 10 YEARS; on 'ignore' a red line strikes
             it and JULY 1612: NOT WOUND UP lands; on 'for good' THE CAPITAL STAYS (Gelderblom et al. 2012, p.17)
  today      an office of today: the wall screen draws NEW SHARES (IPO): INVESTORS -> COMPANY, then AFTER THAT:
             INVESTOR -> INVESTOR, and THE COMPANY ISN'T PAID AGAIN (investor.gov; SEC)

    python3 build/cine_1602.py      stills of every shot (build/out/cine-1602/)
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C            # noqa: E402
import cine_lib as L        # noqa: E402
from cine_1907 import lay, badge                                    # noqa: E402
from cine_1920 import title                                         # noqa: E402
from cine_2023 import find_t, bank_office_today, _alive             # noqa: E402
from cine_1995 import easel                                         # noqa: E402
from cine_1720 import _ktf, _count, board, BX, BY, BW, BH, _zx, _zy, _street_amb   # noqa: E402

INK, RED, TEAL, MUSTARD = C.INK, C.RED, C.TEAL, C.MUSTARD
_r, _t = L._r, L._t
PAPER = "#F4ECDD"
LS = 'letter-spacing="2"'
LIGHT, DIM = "#F4F1EA", "#8FA3A8"


def _street(dur, seed=4, n_back=9, n_main=4, talkers=2, bcontent=""):
    lay_, anc = L.street_1720(sign_a=("HERBERG", "DE KEIZER"), sign_b=("OOST-INDISCHE", "COMPAGNIE"), alley="NIEUWE BRUG",
                              seed=seed, board_x=2300, dome=False, notices="VOC")
    back_svg, back = L.crowd(n_back, (-300, 2800), anc["ground_back"], .6, z_seed=seed + 2, dur=dur + 1, talkers=talkers, prefix="b")
    main_svg, main = L.crowd(n_main, (100, 2400), anc["ground_main"], .8, z_seed=seed + 5, dur=dur + 1, talkers=1, prefix="m",
                             dirs=(1, 1, -1))
    layers = [lay(z, s, noblur=(k == "sky")) for k, (z, s) in lay_.items() if k != "street"]
    layers.append(lay(.62, back_svg))
    return layers, lay_, anc, back, main, main_svg


def _pill(x, y, w, text, fill=INK, col=PAPER, size=26, h=54):
    return _r(x - w / 2, y, w, h, fill, rx=h / 2, sw=0) + _t(x, y + h * .68, text, size, fill=col, family="Sans", weight=700, extra=LS)


def _stamp(x, y, text, at, size=52, col=RED, rot=-8):
    w = size * .64 * len(text) + 60
    return (f'<g {C.kv(opacity=[[0, 0], [at - .01, 0], [at + .08, 1]], scale=[[0, 1.6], [at, 1.6], [at + .22, 1, "out"]])} '
            f'style="transform-origin:{x}px {y}px;transform-box:view-box"><g transform="rotate({rot} {x} {y})">'
            f'<rect x="{x - w / 2}" y="{y - size * .9}" width="{w}" height="{size * 1.45}" rx="10" fill="{PAPER}" fill-opacity=".85" stroke="{col}" stroke-width="7"/>'
            + _t(x, y + size * .3, text, size, fill=col, family="Serif", weight=700, extra='letter-spacing="3"') + "</g></g>")


# ------------------------------------------------------------------------------------------------ shots

def shot_hook_1143(w, h, dur, ctx):
    t_10 = max(2.0, find_t(ctx, "ten years") - .2)
    t_no = max(t_10 + 1.2, find_t(ctx, "didn't") - .1)
    bc = (_t(BW / 2, 58, "VOC · AMSTERDAM 1602", 30, family="Sans", weight=700, extra='letter-spacing="4"')
          + _t(BW / 2, 92, "PEOPLE WHO BOUGHT IN", 18, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(BW / 2, 204, [[0, 0], [.05, 0], [1.4, 1143, "out"]], 124, RED)
          + _ktf(_pill(BW / 2, 226, 470, "MONEY BACK IN 10 YEARS", size=30, h=60), t_10, .35)
          + _stamp(BW / 2, 330, "1612: NO", t_no, size=34, rot=-4))
    layers, lay_, anc, back, main, main_svg = _street(dur, seed=4)
    holder = C.actor("hold", "gent_mus", pos=[[0, 480, anc["ground_main"] + 6]], scale=.82, seed=9, dir=1, walk=False, upright=True,
                     pose_keys=[[0, C.pose("relaxed", head=-6)], [t_10, C.pose("point", head=-8, mouth=1)], [t_no, C.pose("concern", head=4)],
                                [t_no + 1.2, C.pose("shrug", brow=1)], [dur, C.pose("concern", head=6)]])
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + holder["svg"]))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300)))
    cam = [[0, _zx(BX), _zy(BY + 10), 2.3], [1.4, _zx(BX), _zy(BY + 14), 2.34, "sine"], [t_no + .6, _zx(BX + 30), _zy(BY + 20), 2.42, "sine"],
           [t_no + 2.2, 980, 560, 1.0, "inout"], [dur, 1010, 560, .98, "sine"]]
    over = [badge("Reconstruction · our illustration", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + [holder], cam=cam, focus=[[0, .8]], dof=8, shake=.35, over=over, grade="warm")
    foley = [("paper", .1, .25, 0), ("hit", 1.45, .35, 0, dict(pitch=150)), ("hit", t_10 + .2, .3, 0, dict(pitch=170)),
             ("stamp", t_no + .05, .4, 0)]
    foley += [("step", t, .05, -.2) for a in main[:3] for t in C.footsteps(a, dur) if t > t_no][:12]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 201, .9))


def _study(dur, desk_props, banker_keys, wall_extra="", dusk=False):
    lay_, anc = L.study_1720()
    desk_top = anc["desk_y"]
    props = (f'<g transform="translate(560,{desk_top})"><ellipse cx="0" cy="-6" rx="26" ry="8" fill="{INK}"/>'
             f'<rect x="-18" y="-30" width="36" height="26" rx="6" fill="#2A2522" stroke="{INK}" stroke-width="3"/></g>'
             f'<g transform="translate(1340,{desk_top})">{L.candle(lit=dusk)}</g>')
    banker = C.actor("clerk", "gent_ink", pos=[[0, 330, 990]], scale=1.0, seed=3, dir=1, walk=False, upright=True, pose_keys=banker_keys)
    layers = [lay(z, s, noblur=(k == "floor")) for k, (z, s) in lay_.items() if k not in ("desk",)]
    if wall_extra:
        layers.insert(1, lay(.36, wall_extra))
    layers.append(lay(.8, banker["svg"]))
    layers.append(lay(.85, lay_["desk"][1] + props + desk_props))
    if dusk:
        layers.append(lay(1.0, f'<rect x="-3000" y="-2000" width="9000" height="6000" fill="#1A1020" opacity=".28"/>', noblur=True))
    return layers, banker, anc


def _book(x, y, t_strike, t_new, t_tag):
    """An open account book propped on the desk, centre x, bottom y. Our drawing; the amounts are our example."""
    bw, bh = 400, 300
    pg = lambda x0: (_r(x0, y - bh, bw, bh, "#F3EAD3", rx=4, sw=3)
                     + "".join(f'<path d="M{x0 + 24},{y - bh + 64 + 26 * k} L{x0 + bw - 24},{y - bh + 64 + 26 * k}" stroke="#B9AE9A" stroke-width="1.6"/>'
                               for k in range(8)))
    left = pg(x - bw) + _t(x - bw / 2, y - bh + 46, "CAPITAL BOOK", 30, family="Serif", weight=700, extra=LS)
    left += "".join(_r(x - bw + 30, y - bh + 74 + 26 * k, 150 - 20 * (k % 3), 8, "#6F655A", rx=3, sw=0) for k in range(6))
    right = pg(x) + _t(x + bw / 2, y - bh + 46, "AMSTERDAM CHAMBER", 22, family="Sans", weight=700, extra=LS)
    right += _t(x + 30, y - bh + 120, "SELLER", 38, anchor="start", family="Serif") + _t(x + bw - 30, y - bh + 120, "ƒ3,000", 38, anchor="end", family="Serif")
    right += (f'<path d="M{x + 22},{y - bh + 107} L{x + bw - 22},{y - bh + 107}" stroke="{RED}" stroke-width="6" stroke-linecap="round" '
              f'{C.kv(dash=[[0, 0], [t_strike, 0], [t_strike + .5, 1, "inout"]])}/>')
    right += _ktf(_t(x + 30, y - bh + 190, "BUYER", 38, anchor="start", family="Serif", fill=TEAL)
                  + _t(x + bw - 30, y - bh + 190, "ƒ3,000", 38, anchor="end", family="Serif", fill=TEAL), t_new, .4)
    right += _t(x + bw / 2, y - 22, "OUR EXAMPLE", 16, fill="#8A7D68", family="Sans", weight=600, extra=LS)
    spine = f'<path d="M{x},{y - bh} L{x},{y}" stroke="{INK}" stroke-width="4"/>'
    stand = _r(x - bw - 20, y - 6, 2 * bw + 40, 22, "#5A3D29", rx=4, sw=3)
    tag = _ktf(_pill(x, y - bh - 80, 460, "NO SHARE PAPERS", fill=RED, size=30, h=60), t_tag, .35)
    return stand + left + right + spine + tag


def shot_ledger(w, h, dur, ctx):
    t_tag = max(.8, find_t(ctx, "no share") - .1)
    t_book = max(t_tag + 1.0, find_t(ctx, "only proof") - .2)
    t_sell = max(t_book + 1.0, find_t(ctx, "bookkeeper") - .2)
    t_new = max(t_sell + .9, find_t(ctx, "buyer") - .2)
    book = _book(960, 850, t_sell + .3, t_new, t_tag)
    keys = [[0, C.pose("sit_read", head=6)], [t_sell, C.pose("sit_write", shF=50, elF=40, head=10)],
            [t_new + .6, C.pose("sit_read", head=-4, brow=.6)], [dur, C.pose("sit_read", head=-2, brow=.4)]]
    layers, clerk, anc = _study(dur, book, keys)
    cam = [[0, 820, 640, 1.15], [t_tag + .6, 930, 640, 1.4, "inout"], [t_sell, 1040, 680, 1.75, "inout"], [t_new + .8, 1060, 690, 1.82, "sine"],
           [dur, 1000, 670, 1.6, "sine"]]
    over = [title("Amsterdam", "From 1602", w, h, d=min(3.0, t_book)), badge("Reconstruction · the bookkeeper is our illustration", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[clerk], cam=cam, focus=[[0, .85]], dof=5, shake=.3, over=over, grade="warm", tin=("dissolve", .4))
    import sfx
    foley = [("paper", .3, .2, 0), ("hit", t_tag + .15, .25, 0, dict(pitch=170)), ("paper", t_book + .1, .25, .1),
             ("marker", t_sell + .3, .25, .1, dict(sec=.5)), ("marker", t_new, .22, .1, dict(sec=.6))]
    return dict(shots=[shot], foley=foley, amb=sfx.room_tone(dur + .5, seed=202, clock=True, street=.3) * .8)


def shot_receipt(w, h, dur, ctx):
    t_150 = max(1.0, find_t(ctx, "hundred and fifty") - .2)
    t_paid = max(t_150 + 1.0, find_t(ctx, "ninth") - .2)
    t_back = max(t_paid + 1.2, find_t(ctx, "On the back") - .1)
    t_1650 = max(t_back + .9, find_t(ctx, "sixteen fifty") - .2)
    t_never = max(t_1650 + .8, find_t(ctx, "never sold") - .2)
    cx, cy, rw, rh = 960, 600, 1180, 700
    flip = [[0, 1], [t_back, 1], [t_back + .25, 0, "in"], [t_back + .5, 1, "out"]]

    def side(body, on, off):
        return f'<g {C.kv(opacity=[[0, on], [t_back + .24, on], [t_back + .26, off]])}>{body}</g>'
    paper = _r(cx - rw / 2, cy - rh / 2, rw, rh, "#EFE3C6", rx=6, sw=3) + _r(cx - rw / 2 + 14, cy - rh / 2 + 14, rw - 28, rh - 28, "none", rx=4, sw=1.4)
    front = (_t(cx, cy - 230, "V O C", 70, family="Serif", weight=700, extra='letter-spacing="10"')
             + _t(cx, cy - 165, "ENKHUIZEN CHAMBER", 34, family="Sans", weight=700, extra='letter-spacing="4"')
             + _t(cx, cy - 60, "Pieter Harmensz", 66, family="Serif", weight=400, extra='font-style="italic"')
             + _t(cx, cy - 8, "CITY MESSENGER", 26, fill="#6F655A", family="Sans", weight=600, extra=LS)
             + _ktf(_t(cx, cy + 110, "ƒ150", 120, fill=RED, family="Serif"), t_150, .35)
             + _ktf(_pill(cx, cy + 170, 720, "PAID IN FULL · 9 SEPT 1606", size=34, h=70), t_paid, .35))
    back_ = (_t(cx, cy - 230, "THE BACK", 36, family="Sans", weight=700, extra='letter-spacing="6"')
             + "".join(_r(cx - 420, cy - 170 + 50 * k, 560 - 60 * (k % 3), 12, "#8A7D68", rx=4, sw=0) for k in range(6))
             + _ktf(_t(cx, cy + 190, "DIVIDENDS NOTED UNTIL 1650", 48, fill=INK, family="Sans", weight=700, extra=LS), t_1650, .35))
    card = (f'<g {C.kv(scaleX=flip)} style="transform-origin:{cx}px {cy}px;transform-box:view-box">'
            + paper + side(front, 1, 0) + side(back_, 0, 1) + "</g>")
    never = _stamp(cx + 330, cy + 300, "HE NEVER SOLD", t_never, size=50, col=TEAL, rot=-6)
    head = _t(cx, 205, "THE OLDEST KNOWN VOC SHARE DOCUMENT: A RECEIPT", 26, family="Sans", weight=700, extra='letter-spacing="3"')
    layers = [lay(.2, L.parchment(), noblur=True), lay(1.0, head + card + never)]
    cam = [[0, 960, 560, .98], [t_150, 990, 640, 1.08, "inout"], [t_back, 960, 580, 1.0, "inout"], [t_never + .4, 1030, 640, 1.08, "inout"],
           [dur, 1000, 610, 1.04, "sine"]]
    over = [badge("Our illustration, not the document", w, h)]
    return dict(shots=[dict(dur=dur, layers=layers, actors=[], cam=cam, focus=[[0, 1]], dof=3, shake=.2, grade="none", vig=.7,
                            over=over, tin=("dissolve", .45))],
                foley=[("paper", .2, .25, 0), ("hit", t_150 + .2, .28, 0, dict(pitch=170)), ("stamp", t_paid + .1, .3, 0),
                       ("paper", t_back + .1, .35, 0), ("hit", t_1650 + .2, .25, 0, dict(pitch=150)), ("stamp", t_never + .05, .35, .1)],
                amb=None)


def shot_price(w, h, dur, ctx):
    t_a = max(.9, find_t(ctx, "hundred and forty") - .2)
    t_b = max(t_a + 1.4, find_t(ctx, "eighty") - .2)
    bc = (_t(BW / 2, 58, "VOC · ONE SHARE", 30, family="Sans", weight=700, extra='letter-spacing="3"')
          + _t(BW / 2, 90, "ABOUT, IN PERCENT OF FACE VALUE", 17, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(BW / 2, 214, [[0, 100], [t_a, 100], [t_a + .8, 140, "out"], [t_b, 140], [t_b + .9, 80, "out"]], 120, RED, suf="%")
          + f'<g {C.kv(opacity=[[0, 1], [t_a - .05, 1], [t_a + .2, 0]])}>' + _t(BW / 2, 274, "FACE VALUE", 30, family="Sans", weight=700, extra=LS) + "</g>"
          + f'<g {C.kv(opacity=[[0, 0], [t_a, 0], [t_a + .3, 1], [t_b - .05, 1], [t_b + .2, 0]])}>' + _t(BW / 2, 274, "1605", 30, family="Sans", weight=700, extra=LS) + "</g>"
          + _ktf(_pill(BW / 2, 296, BW - 140, "1606", size=28), t_b, .3))
    layers, lay_, anc, back, main, main_svg = _street(dur, seed=7, n_back=11, n_main=5, talkers=3)
    a1 = C.actor("pa", "gent_red", pos=[[0, 760, anc["ground_main"] + 4]], scale=.82, seed=19, dir=1, walk=False, upright=True,
                 pose_keys=[[0, C.pose("relaxed", head=-6)], [t_a + .6, C.pose("point", head=-8, mouth=1)], [t_b + .8, C.pose("concern", head=6, brow=-1)],
                            [dur, C.pose("concern", head=8)]])
    a2 = C.actor("pb", "lady_blue", pos=[[0, 1330, anc["ground_main"] + 4]], scale=.82, seed=23, dir=-1, walk=False,
                 pose_keys=[[0, C.pose("relaxed")], [t_a + .9, C.pose("relaxed", head=-8, brow=.6)], [t_b + .9, C.pose("shrug", brow=1)],
                            [dur, C.pose("shrug")]])
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + a1["svg"] + a2["svg"]))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300, seed=13)))
    cam = [[0, 700, 600, 1.0], [t_a - .4, _zx(BX), _zy(BY + 20), 1.7, "inout"], [t_b + 1.2, _zx(BX + 40), _zy(BY + 30), 1.82, "sine"],
           [dur, _zx(BX + 120), _zy(BY + 60), 1.5, "inout"]]
    over = [title("Amsterdam", "1605 to 1606", w, h, d=min(3.0, t_a + .4)), badge("Reconstruction · prices from Gelderblom, de Jong and Jonker (2010)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + [a1, a2], cam=cam, focus=[[0, .8]], dof=8, shake=.35, over=over, grade="warm",
                tin=("dissolve", .4))
    foley = [("hit", t_a + .3, .3, 0, dict(pitch=170)), ("hit", t_b + .95, .32, 0, dict(pitch=110))]
    foley += [("step", t, .05, -.2) for a in main[:4] for t in C.footsteps(a, dur)][:16]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 203, 1.2))


def _sack(label="MACE", s=1.0):
    return (f'<g transform="scale({s})"><path d="M-70,0 C-84,-60 -70,-120 -40,-150 L-52,-170 L52,-170 L40,-150 C70,-120 84,-60 70,0 Z" '
            f'fill="#C9A66B" stroke="{INK}" stroke-width="3.5"/><path d="M-46,-160 L46,-160" stroke="{INK}" stroke-width="5"/>'
            + _t(0, -62, label, 22, family="Sans", weight=700, extra=LS) + "</g>")


def shot_mace(w, h, dur, ctx):
    t_75 = max(1.0, find_t(ctx, "seventy five") - .2)
    t_mace = max(t_75 + .8, find_t(ctx, "mace") - .2)
    t_ref = max(t_mace + 1.0, find_t(ctx, "refused") - .2)
    ex = (_t(450, 70, "FIRST DIVIDEND", 40, family="Sans", weight=700, extra='letter-spacing="4"')
          + _t(450, 112, "PERCENT OF CAPITAL · 30 AUGUST 1610", 20, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(450, 290, [[0, 0], [t_75 - .3, 0], [t_75 + .8, 75, "out"]], 170, RED, suf="%")
          + _ktf(_t(450, 360, "IT COULD BE TAKEN IN MACE", 28, family="Sans", weight=700, extra=LS), t_mace, .3)
          + _ktf(_pill(450, 400, 500, "MOSTLY REFUSED", fill=INK, size=34, h=80), t_ref, .35))
    wall = easel(1420, 230, ex, 900, 560)
    sacks = ""
    for i in range(3):
        x, t0 = 740 + i * 150, t_mace + .15 * i
        sacks += (f'<g {C.kv(opacity=[[0, 0], [t0, 0], [t0 + .1, 1]], translate=[[0, x, 560], [t0, x, 560], [t0 + .45, x, 860, "in"], [t0 + .6, x, 852, "out"], [t0 + .75, x, 860]])}>'
                  + _sack(s=.9 - .1 * (i % 2)) + "</g>")
    keys = [[0, C.pose("sit_read", head=6)], [t_75, C.pose("sit_read", head=-8, brow=.6)], [t_mace + .5, C.pose("sit_read", head=2, brow=.8, mouth=1)],
            [t_ref + .3, C.pose("sit_read", head=-10, brow=-.6)], [dur, C.pose("sit_read", head=-8)]]
    layers, clerk, anc = _study(dur, sacks, keys, dusk=False)
    layers.insert(-2, lay(.7, wall))
    cam = [[0, 1000, 660, 1.15], [t_75 - .4, 1480, 520, 1.42, "inout"], [t_mace + .2, 1100, 700, 1.3, "inout"], [t_ref - .2, 1500, 540, 1.45, "inout"],
           [dur, 1400, 600, 1.32, "sine"]]
    over = [title("Amsterdam", "1610", w, h, d=min(2.6, t_75)), badge("Reconstruction · figures from Gelderblom, de Jong and Jonker (2012)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[clerk], cam=cam, focus=[[0, .7], [t_mace, .85], [t_ref, .7]], dof=5, shake=.3, over=over,
                grade="warm", tin=("dissolve", .4))
    import sfx
    foley = [("hit", t_75 + .85, .3, .2, dict(pitch=170))] + [("hit", t_mace + .15 * i + .45, .3, -.1, dict(pitch=70)) for i in range(3)] + \
            [("hit", t_ref + .1, .3, .2, dict(pitch=120))]
    return dict(shots=[shot], foley=foley, amb=sfx.room_tone(dur + .5, seed=204, clock=True, street=.2) * .8)


def shot_y1612(w, h, dur, ctx):
    t_ig = max(1.2, find_t(ctx, "ignore") - .2)
    t_good = max(t_ig + 1.2, find_t(ctx, "for good") - .2)
    bc = (_t(BW / 2, 58, "THE CHARTER, 1602", 28, family="Sans", weight=700, extra='letter-spacing="3"')
          + _t(BW / 2, 136, "WOUND UP AFTER", 40, family="Serif", weight=700)
          + _t(BW / 2, 196, "TEN YEARS: 1612", 50, family="Serif", weight=700)
          + f'<path d="M50,150 L{BW - 50},180" stroke="{RED}" stroke-width="9" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_ig, 0], [t_ig + .45, 1, "inout"]])}/>'
          + _ktf(_pill(BW / 2, 236, BW - 110, "JULY 1612: NOT WOUND UP", fill=RED, size=28, h=58), t_ig + .4, .35)
          + _ktf(_pill(BW / 2, 304, BW - 170, "THE CAPITAL STAYS", fill=INK, size=28, h=58), t_good, .35))
    layers, lay_, anc, back, main, main_svg = _street(dur, seed=11, n_back=5, n_main=2, talkers=1)
    look = [C.actor(f"y{i}", lk, pos=[[0, x, anc["ground_main"] + 4]], scale=.82, seed=41 + i, dir=d, walk=False,
                    pose_keys=[[0, C.pose("relaxed", head=-6)], [t_ig + .6, C.pose("concern", head=8)], [t_good + .5, C.pose("shrug", brow=1)],
                               [dur, C.pose("concern", head=12, brow=-1)]])
            for i, (lk, x, d) in enumerate((("gent_brown", 640, 1), ("gent_teal", 1360, -1)))]
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + "".join(a["svg"] for a in look)))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300, seed=17)))
    layers.append(lay(1.0, f'<rect x="-3000" y="-2000" width="9000" height="6000" fill="#20142A" opacity=".3"/>', noblur=True))
    cam = [[0, 960, 580, 1.05], [t_ig - .5, _zx(BX), _zy(BY + 20), 1.75, "inout"], [t_good + 1.0, _zx(BX + 20), _zy(BY + 50), 1.85, "sine"],
           [dur, _zx(BX), _zy(BY + 30), 1.6, "inout"]]
    over = [title("Amsterdam", "1612", w, h, d=min(2.6, t_ig)), badge("Reconstruction · facts from Gelderblom, de Jong and Jonker (2012)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + look, cam=cam, focus=[[0, .8]], dof=8, shake=.3, over=over, grade="cool",
                tin=("dissolve", .4))
    foley = [("marker", t_ig + .05, .3, 0, dict(sec=.5)), ("hit", t_ig + .5, .3, 0, dict(pitch=110)), ("hit", t_good + .1, .32, 0, dict(pitch=140))]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 205, .35))


def _head(x, y, a, b, size=26):
    return (_t(x, y, a, size, fill="#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS)
            + _t(x, y + 28, b, 16, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS))


def _box(x, y, w, text, fill):
    return _r(x, y, w, 80, fill, rx=14, sw=0) + _t(x + w / 2, y + 52, text, 28, fill=LIGHT, family="Sans", weight=700, extra=LS)


def _arrow(x0, x1, y, at):
    return (f'<path d="M{x0},{y} L{x1},{y}" stroke="{MUSTARD}" stroke-width="7" stroke-linecap="round" {C.kv(dash=[[0, 0], [at, 0], [at + .5, 1, "inout"]])}/>'
            + _ktf(f'<path d="M{x1 - 22},{y - 16} L{x1},{y} L{x1 - 22},{y + 16}" fill="none" stroke="{MUSTARD}" stroke-width="7" stroke-linecap="round"/>', at + .45, .15))


def shot_today(w, h, dur, ctx):
    t_new = max(.8, find_t(ctx, "new shares") - .2)
    t_after = max(t_new + 1.4, find_t(ctx, "After that") - .1)
    t_not = max(t_after + 1.4, find_t(ctx, "isn't paid") - .2)
    scr = (_head(50, 56, "HOW A SHARE IS BOUGHT TODAY", "INVESTOR.GOV · SEC")
           + _ktf(_t(50, 150, "NEW SHARES (AN IPO): ONCE", 24, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS), t_new, .3)
           + _ktf(_box(50, 170, 300, "INVESTORS", "#5E7378"), t_new, .3) + _arrow(370, 560, 210, t_new + .3)
           + _ktf(_box(580, 170, 300, "COMPANY", TEAL), t_new + .7, .3)
           + _ktf(_t(50, 320, "AFTER THAT: EXISTING SHARES", 24, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS), t_after, .3)
           + _ktf(_box(50, 340, 300, "SELLER", "#5E7378"), t_after, .3) + _arrow(560, 370, 380, t_after + .3)
           + _ktf(_box(580, 340, 300, "BUYER", "#5E7378"), t_after + .2, .3)
           + _ktf(_r(50, 440, 830, 50, RED, rx=25, sw=0) + _t(465, 474, "THE COMPANY ISN'T PAID AGAIN", 26, fill=LIGHT, family="Sans", weight=700, extra=LS), t_not, .35))
    layers_, anc = bank_office_today(screen=scr, seed=99, front_monitor=False, dusk=False)
    feet = anc["feet"]
    walker = C.actor("td_w", "office_2023", pos=[[0, -500, feet], [.3, -500, feet], [t_after, 400, feet], [dur + 1, 430, feet, "lin"]], scale=.95, seed=351, dir=1, amp=20)
    sit = C.actor("td_s", "office_2023b", pos=[[0, 1420, 1000]], scale=.92, seed=352, dir=-1, walk=False,
                  pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_not, C.pose("seated", head=10, eyeY=1)],
                                    [t_not + .4, C.pose("seated", head=-14, lean=-4, brow=.8)], [dur, C.pose("seated", head=-10)]], dur, t0=.6))
    layers = [lay(z, s) for k, (z, s) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, walker["svg"] + sit["svg"]))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 880, 600, .95], [.9, 960, 480, 1.16, "inout"], [t_after, 1000, 470, 1.2, "sine"], [t_not + .3, 1010, 500, 1.24, "sine"], [dur, 990, 520, 1.1, "inout"]]
    over = [title("Today", "The same deal", w, h, d=min(2.4, t_new + .6)), badge("Our illustration", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[walker, sit], cam=cam, focus=[[0, .55]], dof=3, shake=.2, over=over, grade="warm", vig=1.05,
                tin=("dissolve", .35))
    import sfx
    foley = [("flap", t_new + .1, .3, 0), ("tick", t_new + .8, .3, 0), ("flap", t_after + .1, .3, 0), ("tick", t_after + .8, .3, 0),
             ("hit", t_not + .1, .3, .1, dict(pitch=150))]
    foley += [("step", t, .05, -.2) for t in C.footsteps(walker, dur)][:12]
    return dict(shots=[shot], foley=foley, amb=sfx.room_tone(dur + .5, seed=991, clock=False, street=.15) * .8)


SHOTS = dict(hook_1143=shot_hook_1143, ledger=shot_ledger, receipt=shot_receipt, price=shot_price, mace=shot_mace, y1612=shot_y1612,
             today=shot_today)


if __name__ == "__main__":
    work = pathlib.Path(__file__).parent / "out" / "cine-1602"
    work.mkdir(parents=True, exist_ok=True)
    fake = dict(hook_1143="In sixteen oh two, one thousand one hundred and forty three people in Amsterdam bought into one new company. The deal: in ten years, it would close its books and hand their money back. Ten years later, it didn't.",
                ledger="There were no share certificates. Your share was a line in the company's account book, and the book was the only proof you owned it. To sell, you went to the bookkeeper, who moved the amount from your name to the buyer's.",
                receipt="Pieter Harmensz bought a stake of one hundred and fifty guilders and made his last payment on the ninth of September, sixteen oh six. On the back, his dividends are noted until sixteen fifty. He never sold.",
                price="It was quoted in percent of face value. In sixteen oh five, around one hundred and forty percent. A year later, around eighty.",
                mace="The first came in August sixteen ten: seventy five percent, which could be taken in mace, a spice. Most shareholders refused payment in kind.",
                y1612="In July, the States General formally allowed it to ignore the liquidation. The capital stayed in the company, for good.",
                today="A company raises money when it sells new shares, as in an IPO. After that, buying a share means buying an existing share from another investor. The company isn't paid again.")
    only = sys.argv[1:] or list(SHOTS)
    for name in only:
        dur = 12.0
        text = fake[name]
        segs = [(text, .3, dur - .6)]
        b = SHOTS[name](1920, 1080, dur, dict(segs=segs))
        html, _ = C.film_html(b["shots"], 1920, 1080, mark=False)
        ps = C.stills(html, [.05, 1.5, dur * .5, dur - .5], work, name)
        print(name, [p.name for p in ps])
