"""
Filmed beats for YouTube #18 (1 Dec 2026): John Law and the Mississippi Bubble, Paris 1716 to 1720. Shots for
build/cine.py, used by build/youtube_ep018.py as kind="cine" beats. Sets from the Newton proof of concept
(cine_lib.street_1720, study_1720, parchment, price_line), dressed for Paris: the street is "RUE QUINCAMPOIX" (where the
company sold its shares and trading spilled into the street: HNOC), with a tall price board on a post; the study is a
banker's room (nobody is a likeness: the banker is our illustration, never Law's portrait, and never speaks).

Shots (fn(w, h, dur, ctx) -> dict(shots, foley, amb)):
  hook_10000  frame 0: the street's price board fills the frame and ONE SHARE counts 250 to 10,000 LIVRES by 1.4 s
              (1718 about 250L, January 1720 10,000L: Velde p.44); 40 TIMES lands on 'Forty'; on the question the
              camera pulls back to the crowded street
  bank_notes  the banker's study: a paper note (MAY 1716), a share certificate (AUGUST 1717, 500 LIVRES) and an old
              government bond that slides into the certificate on 'face value' (Velde p.14, p.17)
  quincampoix the street by day: crowds, a man waving a certificate, the board counts 3,600 (26 Aug 1719) then 5,350
              (9 Sep 1719) (Velde p.20)
  chart_rise  parchment: the sourced prints only, approximate, drawn up to the peak (about 10,000, January 1720)
  printing    the study at dusk: notes stack up on the desk; an easel counts BANKNOTES OUT to 2,359 MILLION LIVRES
              (30 June 1720, Velde Table 4) and x2.6 lands (Velde p.27)
  street_fall the street at dusk, thinner and quieter: the board counts down 10,000 to 2,000 (SEPT 1720) and 1,000
              (DEC 1720) (Mississippi History Now); people slump
  chart_fall  parchment: the line from the peak down through 9,000 (fixed, 5 Mar 1720), 2,000 and 1,000; ABOUT -90%
Every price on screen is a sourced print (two sources, labelled approximate); straight lines between prints are not
prices and are labelled so. Badged "Reconstruction" (period scenes) or "Our illustration".

    python3 build/cine_1720.py      stills of every shot (build/out/cine-1720/)
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C            # noqa: E402
import cine_lib as L        # noqa: E402
from cine_1907 import lay, badge                                    # noqa: E402
from cine_1920 import title                                         # noqa: E402
from cine_1971 import kt                                            # noqa: E402
from cine_2023 import find_t                                        # noqa: E402
from cine_1995 import easel                                         # noqa: E402

INK, RED, TEAL, MUSTARD = C.INK, C.RED, C.TEAL, C.MUSTARD
_r, _t = L._r, L._t
PAPER = "#F4ECDD"
LS = 'letter-spacing="2"'


def _ktf(svg, at, d=.35):
    return svg if at <= 0 else kt(svg, None, at, d)


def _count(x, y, keys, size, fill, suf="", anchor="middle", sep=True):
    sp = ' data-sep="1"' if sep else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="\'Serif\',serif" font-weight="700" font-size="{size}" fill="{fill}" '
            f'{C.kv(count=keys)} data-dec="0" data-pre="" data-suf="{suf}"{sp}>{keys[0][1]:.0f}{suf}</text>')


# the price board on a post, standing in the street (z .8 layer, world coordinates); its centre is BX, BY
BX, BY, BW, BH = 1000, 560, 560, 380


def board(content, x=BX, y=BY, w=BW, h=BH):
    x0, y0 = x - w / 2, y - h / 2
    return (f'<rect x="{x - 14}" y="{y0 + h}" width="28" height="{1010 - y0 - h}" fill="#4E3322" stroke="{INK}" stroke-width="3"/>'
            + _r(x0 - 16, y0 - 16, w + 32, h + 32, "#5A3D29", rx=6, sw=4)
            + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{PAPER}"/>'
            + f'<rect x="{x0 + 10}" y="{y0 + 10}" width="{w - 20}" height="{h - 20}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
            + f'<g transform="translate({x0},{y0})">{content}</g>')


def _street(dur, bcontent, seed=4, n_back=9, n_main=4, talkers=2, dusk=False):
    lay_, anc = L.street_1720(sign_a=("CAFÉ", "DU COMMERCE"), sign_b=("COMPAGNIE", "DES INDES"), alley="RUE QUINCAMPOIX",
                              seed=seed, board_x=2300)
    back_svg, back = L.crowd(n_back, (-300, 2800), anc["ground_back"], .6, z_seed=seed + 2, dur=dur + 1, talkers=talkers, prefix="b")
    main_svg, main = L.crowd(n_main, (100, 2400), anc["ground_main"], .8, z_seed=seed + 5, dur=dur + 1, talkers=1, prefix="m",
                             dirs=(1, 1, -1))
    layers = [lay(z, s, noblur=(k == "sky")) for k, (z, s) in lay_.items() if k != "street"]
    layers.append(lay(.62, back_svg))
    return layers, lay_, anc, back, main, main_svg


def _zx(x, z=.8):
    return 960 + (x - 960) / z


def _zy(y, z=.8):
    return 540 + (y - 540) / z


def _street_amb(dur, seed, crowd=1.0):
    import sfx
    return sfx.street_ambience(dur + .5, seed=seed, crowd=crowd) * .7


# ------------------------------------------------------------------------------------------------ shots

def shot_hook_10000(w, h, dur, ctx):
    t_40 = max(2.4, find_t(ctx, "Forty") - .2)
    t_q = max(t_40 + 1.2, find_t(ctx, "So how") - .2)
    bc = (_t(BW / 2, 58, "ONE SHARE · PARIS", 30, family="Sans", weight=700, extra='letter-spacing="4"')
          + _t(BW / 2, 92, "1718: ABOUT 250 LIVRES · JANUARY 1720", 18, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(BW / 2, 214, [[0, 250], [.05, 250], [1.4, 10000, "out"]], 118, RED, suf="")
          + _t(BW / 2, 262, "LIVRES", 30, family="Sans", weight=700, extra='letter-spacing="6"')
          + _ktf(_r(BW / 2 - 150, 284, 300, 66, INK, rx=33, sw=0) + _t(BW / 2, 330, "40 TIMES", 38, fill=PAPER, family="Sans", weight=700, extra=LS), t_40, .35))
    layers, lay_, anc, back, main, main_svg = _street(dur, bc, seed=4)
    waver = C.actor("waver", "gent_mus", pos=[[0, 700, anc["ground_main"] + 6]], scale=.82, seed=9, dir=1, walk=False,
                    holdF=f'<g transform="scale(.45)">{L.certificate("COMPAGNIE DES INDES")}</g>', upright=True,
                    pose_keys=[[0, C.pose("hold_up", mouth=1, brow=.6)], [.7, C.pose("cheer", shB=-10, elB=10)],
                               [1.4, C.pose("hold_up", mouth=1)], [2.1, C.pose("cheer", shB=-10, elB=10)], [2.8, C.pose("hold_up", mouth=1)],
                               [dur, C.pose("hold_up", mouth=1)]])
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + waver["svg"]))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300)))
    cam = [[0, _zx(BX), _zy(BY + 10), 2.3], [1.4, _zx(BX), _zy(BY + 14), 2.34, "sine"], [t_40 + .6, _zx(BX), _zy(BY + 30), 2.4, "sine"],
           [t_q + 1.8, 980, 560, 1.0, "inout"], [dur, 1010, 560, .98, "sine"]]
    over = [badge("Reconstruction · prices from Velde (2003)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + [waver], cam=cam, focus=[[0, .8], [dur, .8]], dof=8, shake=.35, over=over, grade="warm")
    foley = [("paper", .1, .25, 0), ("hit", 1.45, .35, 0, dict(pitch=150)), ("hit", t_40 + .2, .3, 0, dict(pitch=170))]
    foley += [("step", t, .05, -.2) for a in main[:3] for t in C.footsteps(a, dur) if t > t_q][:12]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 181, .9))


def _study(dur, desk_props, banker_keys, wall_extra="", dusk=False):
    lay_, anc = L.study_1720()
    desk_top = anc["desk_y"]
    props = (f'<g transform="translate(640,{desk_top})"><ellipse cx="0" cy="-6" rx="26" ry="8" fill="{INK}"/>'
             f'<rect x="-18" y="-30" width="36" height="26" rx="6" fill="#2A2522" stroke="{INK}" stroke-width="3"/></g>'
             f'<g transform="translate(652,{desk_top - 26}) rotate(18)">{L.quill(120)}</g>'
             f'<g transform="translate(1280,{desk_top})">{L.candle(lit=dusk)}</g>')
    banker = C.actor("banker", "gent_ink", pos=[[0, 330, 990]], scale=1.0, seed=3, dir=1, walk=False, upright=True, pose_keys=banker_keys)
    layers = [lay(z, s, noblur=(k == "floor")) for k, (z, s) in lay_.items() if k not in ("desk",)]
    if wall_extra:
        layers.insert(1, lay(.36, wall_extra))
    layers.append(lay(.8, banker["svg"]))
    layers.append(lay(.85, lay_["desk"][1] + props + desk_props))
    if dusk:
        layers.append(lay(1.0, f'<rect x="-3000" y="-2000" width="9000" height="6000" fill="#1A1020" opacity=".28"/>', noblur=True))
    return layers, banker, anc


def _note(label="BILLET DE BANQUE", sub="10 LIVRES", w=230, h=120, fill="#EFE6CF"):
    return (_r(-w / 2, -h / 2, w, h, fill, rx=4) + _r(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16, "none", rx=3, sw=1.4)
            + _t(0, -h / 2 + 40, label, 17, family="Serif") + _t(0, -h / 2 + 76, sub, 20, family="Sans", weight=700)
            + f'<circle cx="{w / 2 - 30}" cy="{h / 2 - 28}" r="14" fill="none" stroke="{RED}" stroke-width="3"/>')


def shot_bank_notes(w, h, dur, ctx):
    t_n = max(.6, find_t(ctx, "paper notes") - .4)
    t_c = max(t_n + 1.2, find_t(ctx, "trading company") - .2)
    t_500 = max(t_c + 1.0, find_t(ctx, "five hundred") - .2)
    t_b = max(t_500 + .8, find_t(ctx, "government bonds") - .3)
    t_fv = max(t_b + 1.0, find_t(ctx, "face value") - .1)
    dy = 860
    note = (f'<g {C.kv(opacity=[[0, 0], [t_n, 0], [t_n + .3, 1]], translate=[[0, 760, dy - 300, -8, .3], [t_n, 760, dy - 300, -8, .3], [t_n + .6, 760, dy - 150, -4, 1.0, "out"]])}>'
            f'{_note("BANQUE GÉNÉRALE", "PAPER NOTE · MAY 1716")}</g>')
    cert = (f'<g {C.kv(opacity=[[0, 0], [t_c, 0], [t_c + .3, 1]], translate=[[0, 1090, dy - 360, 6, .3], [t_c, 1090, dy - 360, 6, .3], [t_c + .6, 1090, dy - 190, 3, 1.25, "out"]])}>'
            + L.certificate("COMPAGNIE D'OCCIDENT") + "</g>"
            + _ktf(_r(1010, dy - 108, 160, 44, RED, rx=22, sw=0) + _t(1090, dy - 77, "500 LIVRES", 22, fill="#fff", family="Sans", weight=700), t_500, .3)
            + _ktf(_t(1090, dy - 330, "AUGUST 1717 · LOUISIANA", 20, family="Sans", weight=700, extra=LS), t_c + .5, .3))
    bond = (f'<g {C.kv(opacity=[[0, 0], [t_b, 0], [t_b + .3, 1], [t_fv + .7, 1], [t_fv + .9, 0]], translate=[[0, 1420, dy - 120, 8], [t_b, 1420, dy - 120, 8], [t_fv, 1420, dy - 130, 8, "sine"], [t_fv + .8, 1110, dy - 200, -2, .4, "in"]])}>'
            + _note("BILLET D'ÉTAT", "OLD GOVERNMENT BOND", 250, 120, "#E6DCC6") + "</g>"
            + _ktf(_r(1300, dy - 252, 240, 46, PAPER, rx=6, sw=2) + _t(1420, dy - 220, "AT FACE VALUE", 22, fill=RED, family="Sans", weight=700, extra=LS), t_fv, .3))
    keys = [[0, C.pose("sit_read", head=6)], [t_n, C.pose("sit_write", shF=50, elF=40, head=10)], [t_c, C.pose("sit_read", head=2, brow=.4)],
            [t_fv, C.pose("sit_read", head=-4, brow=.8, mouth=1)], [dur, C.pose("sit_read", head=-2, brow=.4)]]
    layers, banker, anc = _study(dur, note + cert + bond, keys)
    cam = [[0, 820, 640, 1.22], [t_c, 880, 620, 1.3, "inout"], [t_fv + .4, 930, 600, 1.36, "sine"], [dur, 910, 610, 1.33, "sine"]]
    over = [title("Paris", "1716 to 1717", w, h, d=min(3.0, t_c)), badge("Reconstruction · the banker is our illustration", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[banker], cam=cam, focus=[[0, .85]], dof=5, shake=.3, over=over, grade="warm", tin=("dissolve", .4))
    import sfx
    foley = [("paper", t_n + .2, .3, -.2), ("paper", t_c + .2, .3, .1), ("paper", t_b + .2, .3, .3), ("hit", t_fv + .8, .25, .1, dict(pitch=180))]
    return dict(shots=[shot], foley=foley, amb=sfx.room_tone(dur + .5, seed=182, clock=True, street=.35) * .8)


def shot_quincampoix(w, h, dur, ctx):
    t_a = max(.9, find_t(ctx, "three thousand") - .2)
    t_b = max(t_a + 1.4, find_t(ctx, "five thousand") - .2)
    bc = (_t(BW / 2, 58, "COMPAGNIE DES INDES", 28, family="Sans", weight=700, extra='letter-spacing="3"')
          + _t(BW / 2, 90, "PRICE OF ONE SHARE, LIVRES", 17, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _ktf(_count(BW / 2, 210, [[0, 500], [t_a, 500], [t_a + .9, 3600, "out"], [t_b, 3600], [t_b + .9, 5350, "out"]], 110, RED), t_a, .25)
          + _ktf(_t(BW / 2, 270, "26 AUGUST 1719", 26, family="Sans", weight=700, extra=LS), t_a, .3)
          + _ktf(_r(70, 290, BW - 140, 54, INK, rx=27, sw=0) + _t(BW / 2, 327, "9 SEPTEMBER 1719", 26, fill=PAPER, family="Sans", weight=700, extra=LS), t_b, .3))
    layers, lay_, anc, back, main, main_svg = _street(dur, bc, seed=7, n_back=11, n_main=5, talkers=3)
    cheer = C.actor("ch", "gent_red", pos=[[0, 1320, anc["ground_main"] + 4]], scale=.82, seed=19, dir=-1, walk=False,
                    holdF=f'<g transform="scale(.45)">{L.certificate("COMPAGNIE DES INDES")}</g>', upright=True,
                    pose_keys=[[0, C.pose("hold_up", mouth=1)], [t_a + .8, C.pose("cheer", mouth=2)], [t_a + 1.6, C.pose("hold_up", mouth=1)],
                               [t_b + .8, C.pose("cheer", mouth=2, brow=1)], [t_b + 1.6, C.pose("hold_up", mouth=1)], [dur, C.pose("hold_up")]])
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + cheer["svg"]))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300, seed=13)))
    cam = [[0, 700, 600, 1.0], [t_a - .4, _zx(BX), _zy(BY + 20), 1.7, "inout"], [t_b + 1.2, _zx(BX + 40), _zy(BY + 30), 1.82, "sine"],
           [dur, _zx(BX + 120), _zy(BY + 60), 1.5, "inout"]]
    over = [title("Rue Quincampoix, Paris", "1719", w, h, d=min(3.0, t_a + .4)), badge("Reconstruction · prices from Velde (2003)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + [cheer], cam=cam, focus=[[0, .8]], dof=8, shake=.35, over=over, grade="warm",
                tin=("dissolve", .4))
    foley = [("hit", t_a + .95, .3, 0, dict(pitch=160)), ("hit", t_b + .95, .32, 0, dict(pitch=180))]
    foley += [("step", t, .05, -.2) for a in main[:4] for t in C.footsteps(a, dur)][:16]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 183, 1.3))


# sourced prints, x in months from January 1718 (0); approximate; two sources
PRINTS = [("1718", 250, 6), ("JAN 1719", 500, 12), ("26 AUG", 3600, 19.85), ("9 SEP", 5350, 20.3), ("JAN 1720", 10000, 24.5),
          ("5 MAR", 9000, 26.15), ("SEP 1720", 2000, 32.5), ("DEC 1720", 1000, 35.5)]
TICKS = [(0, "JAN 1718"), (12, "JAN 1719"), (24, "JAN 1720"), (36, "JAN 1721")]
CX0, CY0, CW, CH, VMAX, XSPAN = 380, 300, 1300, 560, 11000, (-1, 37)


def _px(x, v):
    return CX0 + CW * (x - XSPAN[0]) / (XSPAN[1] - XSPAN[0]), CY0 + CH - CH * v / VMAX


def _chart_head(sub):
    one, two = sub.split(". ", 1) if ". " in sub else (sub, "")
    return (f'<text x="{CX0}" y="150" font-family="\'Sans\',sans-serif" font-weight="600" font-size="30" letter-spacing="4" fill="{INK}">'
            f'ONE SHARE OF THE COMPANY, LIVRES</text>'
            f'<text x="{CX0}" y="188" font-family="\'Sans\',sans-serif" font-weight="400" font-size="22" fill="{INK}" opacity=".75">{one}.</text>'
            f'<text x="{CX0}" y="218" font-family="\'Sans\',sans-serif" font-weight="400" font-size="22" fill="{INK}" opacity=".75">{two}</text>')


def shot_chart_rise(w, h, dur, ctx):
    t_pk = max(1.2, find_t(ctx, "ten thousand") - .1)
    t_min = max(t_pk + 1.0, find_t(ctx, "minister") - .2)
    chart = L.price_line(PRINTS, CX0, CY0, CW, CH, VMAX, upto=4, draw=(.1, t_pk + .2), xspan=XSPAN, ticks=TICKS, money="",
                         flags=[(4, "PEAK, ABOUT 10,000", RED, t_pk + .25)], label_size=28)
    px, py = _px(24.5, 10000)
    minister = _ktf(_r(px - 470, py + 60, 300, 52, INK, rx=26, sw=0)
                    + _t(px - 320, py + 95, "LAW: MINISTER", 24, fill=PAPER, family="Sans", weight=700, extra=LS), t_min, .35)
    head = _chart_head("Approximate: sourced prices only (Velde 2003; Mississippi History Now). The lines between them are not prices.")
    # 1 Dec: the first cut held still for 4 s after the peak (lowest 6 s window 0.48): now a x40 arrow climbs from the
    # 1718 print to the peak after it lands, the peak pulses, and the camera keeps travelling to the end
    x0, y0 = _px(6, 250)
    ta = t_pk + .5
    arrow = (f'<path d="M{px + 70},{y0} L{px + 70},{py + 14}" stroke="{INK}" stroke-width="6" stroke-linecap="round" '
             f'{C.kv(dash=[[0, 0], [ta, 0], [ta + 1.1, 1, "inout"]])}/>'
             f'<g {C.kv(opacity=[[0, 0], [ta + 1.0, 0], [ta + 1.2, 1]])}><path d="M{px + 52},{py + 34} L{px + 70},{py + 10} L{px + 88},{py + 34}" fill="none" '
             f'stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>'
             f'<path d="M{x0},{y0} L{px + 70},{y0}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 10" {C.kv(opacity=[[0, 0], [ta, 0], [ta + .4, .6]])}/>'
             + _ktf(_r(px + 96, (y0 + py) / 2 - 40, 150, 80, RED, rx=40, sw=0) + _t(px + 171, (y0 + py) / 2 + 14, "×40", 40, fill="#fff", family="Sans", weight=700), ta + 1.0, .35))
    pulse = "".join(f'<circle cx="{px}" cy="{py}" r="18" fill="none" stroke="{RED}" stroke-width="5" '
                    f'{C.kv(opacity=[[0, 0], [t_pk + .4 + k * 1.1, 0], [t_pk + .5 + k * 1.1, .9], [t_pk + 1.4 + k * 1.1, 0]], scale=[[0, 1], [t_pk + .4 + k * 1.1, 1], [t_pk + 1.4 + k * 1.1, 3.2, "out"]])} '
                    f'style="transform-origin:{px}px {py}px;transform-box:view-box"/>' for k in range(int(max(dur - t_pk, 1) / 1.1)))
    layers = [lay(.2, L.parchment(), noblur=True), lay(1.0, head + chart + arrow + pulse + minister)]
    cam = [[0, 960, 580, 1.0], [t_pk + .3, 1040, 520, 1.08, "inout"], [ta + 1.4, 1110, 470, 1.18, "inout"], [dur, 1060, 540, 1.1, "sine"]]
    return dict(shots=[dict(dur=dur, layers=layers, actors=[], cam=cam, focus=[[0, 1]], dof=3, shake=.2, grade="none", vig=.7,
                            over=[], tin=("dissolve", .45))],
                foley=[("marker", .2, .25, 0, dict(sec=min(1.5, t_pk))), ("hit", t_pk + .3, .3, 0, dict(pitch=170)), ("paper", t_min + .1, .2, 0)],
                amb=None)


def shot_chart_fall(w, h, dur, ctx):
    t_90 = max(1.6, find_t(ctx, "ninety") - .2)
    up = L.price_line(PRINTS[:5], CX0, CY0, CW, CH, VMAX, draw=(0, .01), xspan=XSPAN, ticks=TICKS, money="", label_size=28)
    down = L.price_line(PRINTS[4:], CX0, CY0, CW, CH, VMAX, draw=(.2, min(t_90, dur - 1.0)), xspan=XSPAN, ticks=TICKS, money="", label_size=28,
                        flags=[(1, "FIXED, 9,000", TEAL, .5), (3, "ABOUT 1,000", RED, min(t_90, dur - 1.0))])
    px, py = _px(35.5, 1000)
    pct = _ktf(_r(px - 240, py - 260, 230, 80, RED, rx=40, sw=0) + _t(px - 125, py - 208, "ABOUT -90%", 34, fill="#fff", family="Sans", weight=700), t_90, .35)
    head = _chart_head("Approximate: sourced prices only (Velde 2003; Mississippi History Now). The lines between them are not prices.")
    layers = [lay(.2, L.parchment(), noblur=True), lay(1.0, head + up + down + pct)]
    cam = [[0, 1060, 515, 1.09], [t_90 + .4, 1090, 560, 1.1, "inout"], [dur, 1080, 565, 1.09, "sine"]]
    return dict(shots=[dict(dur=dur, layers=layers, actors=[], cam=cam, focus=[[0, 1]], dof=3, shake=.2, grade="none", vig=.75,
                            over=[], tin=("dissolve", .45))],
                foley=[("marker", .3, .25, 0, dict(sec=1.2)), ("hit", t_90 + .2, .32, 0, dict(pitch=120))], amb=None)


def shot_printing(w, h, dur, ctx):
    t_pk = max(1.0, find_t(ctx, "two thousand") - .2)
    t_26 = max(t_pk + 1.8, find_t(ctx, "two point six") - .2)
    ex = (_t(450, 70, "BANKNOTES OUT", 40, family="Sans", weight=700, extra='letter-spacing="4"')
          + _t(450, 112, "MILLIONS OF LIVRES · VELDE (2003)", 20, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(450, 290, [[0, 0], [.3, 0], [t_pk + 1.2, 2359, "out"]], 150, RED)
          + _ktf(_t(450, 360, "PEAK: 30 JUNE 1720", 30, family="Sans", weight=700, extra=LS), t_pk + 1.0, .3)
          + _ktf(_r(200, 410, 500, 90, INK, rx=45, sw=0) + _t(450, 470, "MONEY STOCK ×2.6", 38, fill=PAPER, family="Sans", weight=700, extra=LS), t_26, .35))
    wall = easel(1420, 230, ex, 900, 560)
    stacks = ""
    for i in range(4):
        x = 760 + i * 120
        t0 = .4 + i * (t_pk + .8) / 4
        stacks += (f'<g transform="translate({x},860)"><g {C.kv(scaleY=[[0, .05], [t0, .05], [t0 + 1.2, 1, "out"]])} style="transform-origin:0 0">'
                   + "".join(f'<rect x="-50" y="{-12 - 12 * k}" width="100" height="11" fill="{"#EFE6CF" if k % 2 else "#E2D7BC"}" stroke="{INK}" stroke-width="1.5"/>'
                             for k in range(10 + 4 * (i % 2))) + "</g></g>")
    keys = [[0, C.pose("sit_write", shF=50, elF=40, head=10)], [t_pk, C.pose("sit_write", shF=54, elF=36, head=8)],
            [t_pk + 1.3, C.pose("sit_read", head=-8, brow=.8)], [t_26 + .3, C.pose("sit_read", head=-12, brow=1, mouth=1)], [dur, C.pose("sit_read", head=-10, brow=.6)]]
    layers, banker, anc = _study(dur, stacks, keys, wall_extra="", dusk=True)
    layers.insert(-2, lay(.7, wall))
    cam = [[0, 1000, 660, 1.2], [t_pk - .2, 1500, 520, 1.42, "inout"], [t_26 + .8, 1520, 560, 1.48, "sine"], [dur, 1400, 600, 1.32, "inout"]]
    over = [title("Paris", "1720", w, h, d=min(2.6, t_pk)), badge("Reconstruction · figures from Velde (2003)", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[banker], cam=cam, focus=[[0, .7], [t_pk, .7], [dur, .8]], dof=5, shake=.3, over=over,
                grade="warm", tin=("dissolve", .4))
    import sfx
    foley = [("paper", .5 + .5 * k, .14, .1) for k in range(int(min(t_pk + 1, dur) / .5))] + [("hit", t_pk + 1.25, .3, .2, dict(pitch=170)),
                                                                                              ("hit", t_26 + .15, .3, .2, dict(pitch=190))]
    return dict(shots=[shot], foley=foley, amb=sfx.room_tone(dur + .5, seed=185, clock=True, street=.2) * .8)


def shot_street_fall(w, h, dur, ctx):
    t_a = max(.9, find_t(ctx, "two thousand") - .2)
    t_b = max(t_a + 1.4, find_t(ctx, "one thousand") - .2)
    bc = (_t(BW / 2, 58, "COMPAGNIE DES INDES", 28, family="Sans", weight=700, extra='letter-spacing="3"')
          + _t(BW / 2, 90, "PRICE OF ONE SHARE, ABOUT, LIVRES", 17, fill="#6F655A", family="Sans", weight=600, extra=LS)
          + _count(BW / 2, 210, [[0, 10000], [t_a - .01, 10000], [t_a + 1.0, 2000, "out"], [t_b, 2000], [t_b + .9, 1000, "out"]], 110, RED)
          + _ktf(_t(BW / 2, 270, "SEPTEMBER 1720", 26, family="Sans", weight=700, extra=LS), t_a, .3)
          + _ktf(_r(70, 290, BW - 140, 54, INK, rx=27, sw=0) + _t(BW / 2, 327, "DECEMBER 1720", 26, fill=PAPER, family="Sans", weight=700, extra=LS), t_b, .3))
    layers, lay_, anc, back, main, main_svg = _street(dur, bc, seed=11, n_back=4, n_main=2, talkers=1)
    slump = [C.actor(f"sl{i}", look, pos=[[0, x, anc["ground_main"] + 4]], scale=.82, seed=31 + i, dir=d, walk=False,
                     pose_keys=[[0, C.pose("relaxed", head=-4)], [t_a + .6, C.pose("concern", head=8)], [t_b + .7, C.pose("concern", head=14, brow=-1)],
                                [dur, C.pose("concern", head=16, brow=-1)]])
             for i, (look, x, d) in enumerate((("gent_brown", 620, 1), ("lady_blue", 1340, -1), ("gent_teal", 1520, -1)))]
    layers.append(lay(.8, lay_["street"][1] + board(bc) + main_svg + "".join(a["svg"] for a in slump)))
    layers.append(lay(1.3, L.foreground_1720(x0=-2300, seed=17)))
    layers.append(lay(1.0, f'<rect x="-3000" y="-2000" width="9000" height="6000" fill="#20142A" opacity=".3"/>', noblur=True))
    cam = [[0, _zx(BX), _zy(BY + 20), 1.75], [t_b + 1.2, _zx(BX + 20), _zy(BY + 40), 1.85, "sine"], [dur, 960, 580, 1.05, "inout"]]
    over = [title("Rue Quincampoix, Paris", "Late 1720", w, h, d=min(2.6, t_a + .3)), badge("Reconstruction · prices from Mississippi History Now", w, h)]
    shot = dict(dur=dur, layers=layers, actors=back + main + slump, cam=cam, focus=[[0, .8]], dof=8, shake=.3, over=over, grade="cool",
                tin=("dissolve", .4))
    foley = [("hit", t_a + 1.05, .3, 0, dict(pitch=120)), ("hit", t_b + .95, .32, 0, dict(pitch=100))]
    return dict(shots=[shot], foley=foley, amb=_street_amb(dur, 187, .35))


SHOTS = dict(hook_10000=shot_hook_10000, bank_notes=shot_bank_notes, quincampoix=shot_quincampoix, chart_rise=shot_chart_rise,
             printing=shot_printing, street_fall=shot_street_fall, chart_fall=shot_chart_fall)


if __name__ == "__main__":
    import os
    work = pathlib.Path(__file__).parent / "out" / "cine-1720"
    work.mkdir(parents=True, exist_ok=True)
    fake = dict(hook_10000="In 1718, one share cost about two hundred and fifty livres. By January 1720, it sold for ten thousand. Forty times more, in under two years. So how did it happen?",
                bank_notes="He opened a bank that issued paper notes. Then a trading company. Its shares cost five hundred livres, paid with old government bonds, at face value.",
                quincampoix="Buyers crowded in. A share fetched three thousand six hundred livres in late August, and five thousand three hundred and fifty in early September.",
                chart_rise="It peaked at about ten thousand in January. That month, Law became minister of finance.",
                printing="Banknotes peaked at about two thousand three hundred and fifty nine million livres. The money stock grew about two point six times.",
                street_fall="The share slid to about two thousand livres by September, and about one thousand by December.",
                chart_fall="From its peak, that's a fall of about ninety percent in under a year.")
    only = sys.argv[1:] or list(SHOTS)
    for name in only:
        dur = 11.0
        text = fake[name]
        segs = [(text, .3, dur - .6)]
        b = SHOTS[name](1920, 1080, dur, dict(segs=segs))
        html, _ = C.film_html(b["shots"], 1920, 1080, mark=False)
        ps = C.stills(html, [.05, 1.5, dur * .5, dur - .5], work, name)
        print(name, [p.name for p in ps])
