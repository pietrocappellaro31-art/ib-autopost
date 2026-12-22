"""LBO V3 (22 Dec 2026): studio-lbo-double-v3.mp4. The medallion, the workshop and the bank.

MODEL (hypothetical, simplified; locked): EV 100 constant; year 0 debt 50 / equity 50; the business generates 10 a
year of cash available for principal (after operating needs, tax, interest, capex, working capital), all of it repays
debt; debt(n) = 50 - 10 n; equity(n) = 100 - debt(n); exit after year 5: equity 100, gross exit MOIC 2.0x.
Intermediate multiples are labelled IMPLIED (equity value / 50), never realized returns.

Kept from V2 (locked): the 100-unit medallion ($1M of EV each), the gold owners' band and burgundy lenders' band and
enamel covers, the EV hub, the readout, the cash coins, the 2.0x close, the Superday ask.
New in V3: units are neutral pewter until an owners' claim covers them (so the full ring at the start reads as total
EV, not all-equity); an engraved workshop (sawtooth north-light roof, chimney with steam, lit windows, a belt carrying
cash out of its door) and a neoclassical bank (columns, pediment, an OWED ledger banner) standing on a marble floor;
each year runs: cash made -> cash travels -> bank receives (ledger falls) -> covers retract into the bank -> owners'
band extends and units turn gold -> readout updates; years speed up, the fifth is slower and bigger; the close splits
the medallion into ENTRY (year 0) and EXIT (year 5) at the same scale with 2.0x between them.

    python3 build/studio/lbo3.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from fig35 import rgba, surface, to_sprite, paste, tsprite
from fig100 import engraved_ground, blob
from lbo1 import coin_art, mips, pick
import lbo2
from lbo2 import R0, R1, RB0, RB1, NU, hub, paste_wedge

F, E = C.F, C.E
CTA = "Send this to a friend with a Superday coming up."
IVORY_T, GOLD_T, BURG_T, GREY_T = (246, 238, 220), (232, 192, 110), (232, 138, 140), (214, 214, 226)
GOLD, GOLD_D, CHAMP, BURG, COPPER = (214, 170, 92), (128, 86, 22), (236, 204, 140), (128, 36, 46), (184, 108, 64)
MODEL = dict(ev=100, debt0=50, cash=10, years=5)
MC = (540, 948)
FLOOR = 1600
BIZ, BANK = (205, FLOOR), (880, FLOOR)
SC = .95            # base centres of the two buildings
BOX = RB1 + 14                                    # half size of the medallion crop


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def unit_ang(i):
    return math.radians(-90 - (i + .5) * 360 / NU)


def state(n):
    d = MODEL["debt0"] - MODEL["cash"] * n
    return dict(ev=MODEL["ev"], debt=d, eq=MODEL["ev"] - d, mult=(MODEL["ev"] - d) / (MODEL["ev"] - MODEL["debt0"]))


# ---------------------------------------------------------------- artwork, drawn once
def unit_sprite(kind):
    """A unit as an annular sector at angle 0 (2x), with a bevel on its lit edge. kind: pewter | gold | cover."""
    a = math.radians(360 / NU / 2 - .42)
    r0, r1 = (R0, R1) if kind != "cover" else (R0 + 4, R1 - 4)
    sw, sh = int((r1 + 6) * 2), int(2 * r1 * math.sin(a) * 2 + 16)
    s, c = surface(sw * 2, sh * 2)
    c.scale(2, 2); c.translate(0, sh / 2)
    pal = {"pewter": ((96, 98, 108), (190, 190, 196), (150, 150, 160), (84, 86, 98)),
           "gold": ((170, 124, 50), (246, 212, 136), (214, 170, 92), (140, 96, 32)),
           "cover": ((84, 18, 30), (166, 52, 68), (130, 34, 50), (90, 20, 32))}[kind]
    c.new_path(); c.arc(0, 0, r1, -a, a); c.arc_negative(0, 0, r0, a, -a); c.close_path()
    g = cairo.RadialGradient(0, 0, r0, 0, 0, r1)
    for k, col in zip((0, .32, .68, 1), pal):
        g.add_color_stop_rgba(k, *rgba(col))
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*rgba((40, 30, 20) if kind != "cover" else (210, 130, 90), .85)); c.set_line_width(.7); c.stroke()
    c.arc(0, 0, r1 - 1.2, -a * .9, a * .9); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(1.1); c.stroke()   # bevel
    for rr in np.linspace(r0 + 14, r1 - 14, 7 if kind != "cover" else 3):
        c.arc(0, 0, rr, -a * .78, a * .78)
        c.set_source_rgba(*rgba((60, 40, 20) if kind != "cover" else (230, 160, 120), .28)); c.set_line_width(.55); c.stroke()
    if kind != "cover":                                             # a tiny engraved pip on each unit
        c.arc((r0 + r1) / 2, 0, 2.2, 0, 2 * math.pi); c.set_source_rgba(*rgba((60, 40, 20), .45)); c.fill()
    img = to_sprite(s)
    n = cv2.GaussianBlur(np.random.default_rng(len(kind)).normal(0, 1, img.shape[:2]).astype(np.float32), (0, 0), .9)
    img[..., :3] = np.clip(img[..., :3] * (1 + .045 * n[..., None]), 0, 255).astype(np.uint8)
    return img, sw, sh


def angle_frac():
    """Per pixel of the medallion crop: fraction of a turn from the top, counter-clockwise (matches unit order)."""
    yy, xx = np.mgrid[-BOX:BOX, -BOX:BOX].astype(np.float32)
    a = np.degrees(np.arctan2(yy, xx))                               # screen angle, clockwise positive
    f = ((-90 - a) % 360) / 360
    r = np.hypot(xx, yy)
    return f, r


def environment():
    img = engraved_ground()
    s, c = surface()
    for ins, lw, a in ((26, 2, .5), (36, .8, .3)):
        c.rectangle(ins, ins, W - 2 * ins, H - 2 * ins); c.set_source_rgba(*rgba(GOLD, a)); c.set_line_width(lw); c.stroke()
    for k in range(96):                                              # engraved sunburst behind the medallion
        a = k / 96 * 2 * math.pi
        r0, r1 = (380, 470) if k % 2 else (380, 500)
        c.move_to(MC[0] + r0 * math.cos(a), MC[1] + r0 * math.sin(a)); c.line_to(MC[0] + r1 * math.cos(a), MC[1] + r1 * math.sin(a))
        c.set_source_rgba(*rgba(GOLD, .1 if k % 2 else .17)); c.set_line_width(1.1); c.stroke()
    for rr, a in ((372, .3), (506, .16), (522, .08)):
        c.arc(*MC, rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, a)); c.set_line_width(1); c.stroke()
    # the marble floor: a lit band with perspective joints
    g = cairo.LinearGradient(0, FLOOR - 10, 0, H)
    g.add_color_stop_rgba(0, *rgba((54, 62, 92))); g.add_color_stop_rgba(.25, *rgba((30, 36, 62))); g.add_color_stop_rgba(1, *rgba((12, 16, 30)))
    c.rectangle(36, FLOOR, W - 72, H - FLOOR - 36); c.set_source(g); c.fill()
    c.move_to(36, FLOOR); c.line_to(W - 36, FLOOR); c.set_source_rgba(*rgba(CHAMP, .6)); c.set_line_width(1.5); c.stroke()
    for k in range(-8, 9):
        c.move_to(540 + k * 70, FLOOR); c.line_to(540 + k * 260, H); c.set_source_rgba(*rgba(GOLD, .08)); c.set_line_width(1); c.stroke()
    for y in (FLOOR + 40, FLOOR + 100, FLOOR + 190):
        c.move_to(36, y); c.line_to(W - 36, y); c.set_source_rgba(*rgba(GOLD, .07)); c.stroke()
    buf = to_sprite(s); a = buf[..., 3:4].astype(np.float32) / 255
    img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
    return img


def light_over():
    s, c = surface(2 * BOX, 2 * BOX)
    c.translate(BOX, BOX)
    g = cairo.LinearGradient(-BOX, -BOX, BOX, BOX)
    g.add_color_stop_rgba(0, 1, 1, .92, .2); g.add_color_stop_rgba(.45, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, .04, .3)
    c.arc(0, 0, RB1 + 2, 0, 2 * math.pi); c.set_source(g); c.fill()
    return to_sprite(s)


def workshop():
    """An engraved workshop: brick hall, sawtooth north-light roof, chimney, arched windows, loading door (2x BGRA)."""
    w, h = 380, 330
    s, c = surface(w * 2, h * 2)
    c.scale(2, 2)
    base = h - 6
    hx0, hx1, htop = 40, 330, 170                                      # the hall
    g = cairo.LinearGradient(hx0, 0, hx1, 0); g.add_color_stop_rgba(0, *rgba((70, 82, 118))); g.add_color_stop_rgba(1, *rgba((30, 38, 66)))
    c.rectangle(hx0, htop, hx1 - hx0, base - htop); c.set_source(g); c.fill()
    c.set_line_width(.5)
    for k, y in enumerate(np.arange(htop + 6, base, 9)):               # brick courses
        c.move_to(hx0, y); c.line_to(hx1, y); c.set_source_rgba(*rgba((150, 160, 190), .22)); c.stroke()
        for x in np.arange(hx0 + (k % 2) * 11, hx1, 22):
            c.move_to(x, y - 9); c.line_to(x, y); c.stroke()
    for k in range(4):                                                  # sawtooth roof with north lights
        x0 = hx0 + k * (hx1 - hx0) / 4; x1 = x0 + (hx1 - hx0) / 4
        c.new_path(); c.move_to(x0, htop); c.line_to(x1 - 12, htop - 52); c.line_to(x1, htop - 52); c.line_to(x1, htop); c.close_path()
        g = cairo.LinearGradient(x0, htop, x1, htop - 52); g.add_color_stop_rgba(0, *rgba((60, 70, 104))); g.add_color_stop_rgba(1, *rgba((110, 120, 156)))
        c.set_source(g); c.fill()
        c.rectangle(x1 - 12, htop - 50, 11, 50); c.set_source_rgba(*rgba((252, 214, 140), .9)); c.fill()      # the glazing, lit
        c.move_to(x0, htop); c.line_to(x1 - 12, htop - 52); c.set_source_rgba(*rgba(CHAMP, .8)); c.set_line_width(1.2); c.stroke()
    c.rectangle(hx0 - 6, htop - 4, hx1 - hx0 + 12, 8); c.set_source_rgba(*rgba(GOLD)); c.fill()            # cornice
    c.rectangle(hx0 - 6, htop - 4, hx1 - hx0 + 12, 8); c.set_source_rgba(*rgba((90, 60, 14))); c.set_line_width(.8); c.stroke()
    cx0, cx1 = 62, 92                                                   # chimney
    g = cairo.LinearGradient(cx0, 0, cx1, 0); g.add_color_stop_rgba(0, *rgba((96, 70, 60))); g.add_color_stop_rgba(1, *rgba((52, 36, 34)))
    c.rectangle(cx0, 40, cx1 - cx0, htop - 40); c.set_source(g); c.fill()
    for y in np.arange(46, htop, 8):
        c.move_to(cx0, y); c.line_to(cx1, y); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(.5); c.stroke()
    for y in (40, 70):
        c.rectangle(cx0 - 4, y, cx1 - cx0 + 8, 6); c.set_source_rgba(*rgba(GOLD)); c.fill()
    for k in range(4):                                                  # arched windows
        x = 70 + k * 52
        c.new_path(); c.move_to(x, base - 30); c.line_to(x, htop + 50); c.arc(x + 15, htop + 50, 15, math.pi, 0); c.line_to(x + 30, base - 30); c.close_path()
        c.set_source_rgba(*rgba((24, 22, 30))); c.fill_preserve(); c.set_source_rgba(*rgba(CHAMP, .8)); c.set_line_width(1.2); c.stroke()
        c.move_to(x + 15, htop + 36); c.line_to(x + 15, base - 30); c.move_to(x, htop + 80); c.line_to(x + 30, htop + 80)
        c.set_source_rgba(*rgba(CHAMP, .5)); c.set_line_width(.8); c.stroke()
    dx = 280                                                            # loading door, arched, gold trim
    c.new_path(); c.move_to(dx - 26, base); c.line_to(dx - 26, base - 70); c.arc(dx, base - 70, 26, math.pi, 0); c.line_to(dx + 26, base); c.close_path()
    c.set_source_rgba(*rgba((20, 16, 20))); c.fill_preserve(); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(2.2); c.stroke()
    c.rectangle(hx0 - 10, base - 6, hx1 - hx0 + 20, 8); c.set_source_rgba(*rgba((44, 50, 78))); c.fill()     # plinth
    c.rectangle(110, htop + 14, 150, 24); c.set_source_rgba(*rgba((16, 24, 48))); c.fill()                     # sign
    c.rectangle(110, htop + 14, 150, 24); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(1); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("THE BUSINESS", "headline", 28, CHAMP, 6), 185 * 2, (htop + 26) * 2)
    return img, (w, h), dict(win=[(70 + k * 52 + 15, (htop + 50 + base - 30) / 2) for k in range(4)], door=(dx, base - 40),
                             chim=((cx0 + cx1) / 2, 40), htop=htop)


def windows_glow(size, wins):
    w, h = size
    s, c = surface(w * 2, h * 2); c.scale(2, 2)
    for (x, y) in wins:
        g = cairo.RadialGradient(x, y, 2, x, y, 40); g.add_color_stop_rgba(0, 1, .84, .5, .85); g.add_color_stop_rgba(1, 1, .7, .3, 0)
        c.rectangle(x - 15, y - 58, 30, 110); c.set_source(g); c.fill()
    return to_sprite(s)


def bank():
    """A neoclassical bank: steps, four fluted columns, entablature LENDERS, burgundy tympanum (2x BGRA)."""
    w, h = 380, 340
    s, c = surface(w * 2, h * 2)
    c.scale(2, 2)
    base = h - 6
    for k in range(3):                                                  # steps
        c.rectangle(20 + k * 12, base - 12 * (k + 1), w - 40 - 24 * k, 12)
        g = cairo.LinearGradient(0, base - 12 * (k + 1), 0, base - 12 * k); g.add_color_stop_rgba(0, *rgba((214, 206, 190))); g.add_color_stop_rgba(1, *rgba((150, 140, 124)))
        c.set_source(g); c.fill()
    top_col, bot_col = 140, base - 36
    c.rectangle(64, top_col, w - 128, bot_col - top_col); c.set_source_rgba(*rgba((42, 20, 30))); c.fill()   # the hall behind
    dx = w / 2                                                          # bronze door
    c.new_path(); c.move_to(dx - 30, bot_col); c.line_to(dx - 30, top_col + 70); c.arc(dx, top_col + 70, 30, math.pi, 0); c.line_to(dx + 30, bot_col); c.close_path()
    c.set_source_rgba(*rgba((96, 30, 42))); c.fill_preserve(); c.set_source_rgba(*rgba(COPPER)); c.set_line_width(2); c.stroke()
    for k in range(4):                                                  # fluted columns
        x = 70 + k * ((w - 140 - 34) / 3)
        g = cairo.LinearGradient(x, 0, x + 34, 0)
        g.add_color_stop_rgba(0, *rgba((170, 162, 146))); g.add_color_stop_rgba(.35, *rgba((246, 240, 226))); g.add_color_stop_rgba(1, *rgba((128, 118, 104)))
        c.rectangle(x, top_col, 34, bot_col - top_col); c.set_source(g); c.fill()
        for f in range(1, 6):
            c.move_to(x + f * 34 / 6, top_col + 4); c.line_to(x + f * 34 / 6, bot_col - 4); c.set_source_rgba(0, 0, 0, .16); c.set_line_width(.7); c.stroke()
        for y, hh in ((top_col - 8, 8), (bot_col, 8)):
            c.rectangle(x - 5, y, 44, hh); c.set_source_rgba(*rgba((226, 218, 200))); c.fill()
    c.rectangle(40, top_col - 40, w - 80, 32)                           # entablature
    g = cairo.LinearGradient(0, top_col - 40, 0, top_col - 8); g.add_color_stop_rgba(0, *rgba((236, 230, 214))); g.add_color_stop_rgba(1, *rgba((168, 158, 140)))
    c.set_source(g); c.fill()
    c.new_path(); c.move_to(30, top_col - 40); c.line_to(w / 2, top_col - 112); c.line_to(w - 30, top_col - 40); c.close_path()   # pediment
    c.set_source_rgba(*rgba((226, 218, 200))); c.fill()
    c.new_path(); c.move_to(56, top_col - 46); c.line_to(w / 2, top_col - 100); c.line_to(w - 56, top_col - 46); c.close_path()
    c.set_source_rgba(*rgba((112, 30, 44))); c.fill()
    c.arc(w / 2, top_col - 66, 13, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD)); c.fill()
    c.arc(w / 2, top_col - 66, 7, 0, 2 * math.pi); c.set_source_rgba(*rgba((112, 30, 44))); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("LENDERS", "display", 40, (70, 26, 34), 10), w, (top_col - 24) * 2)
    return img, (w, h), dict(door=(dx, top_col + 100), ped=(w / 2, top_col - 66), banner=(dx, top_col + 26))


# ---------------------------------------------------------------- the film
def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["lbo3"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(paid=w("L1", "paid"), money=w("L1", "money", end=True), half=w("L1", "half"), debt=w("L1", "debt"), each=w("L2", "each"),
             cash=w("L2", "cash"), repays=w("L2", "repays"), same=w("L3", "same"), zero=w("L3", "zero"), eqd=w("L3", "equity"),
             doubled=w("L3", "doubled"))
    T["count"] = .7
    T["eq_band"], T["covers"] = 1.95, 2.35
    T["coherent"] = T["covers"] + .7
    T["build"] = T["covers"] + .55                               # the workshop and the bank rise from the floor
    DUR = [1.2, 1.05, .95, .95, 1.6]                              # the years quicken, the last one lands
    T["y0"] = T["each"] - .75
    T["years"] = [T["y0"] + sum(DUR[:k]) for k in range(5)]
    T["fin"] = T["eqd"] - .15
    T["cta"] = T["doubled"] + 1.0

    def ph(k):
        """Phases of year k (absolute times): make, arrive, covers, band, done."""
        ty, d = T["years"][k], DUR[k]
        q = d / 1.05 if k < 4 else 1.25
        mk = ty
        arrive = ty + .48 * q
        cov = arrive + .08
        cov_end = cov + (.3 * q if k < 4 else .55)
        band0 = cov_end - .06
        band1 = band0 + (.22 if k < 4 else .45)
        done = band1 + .04
        return dict(make=mk, arrive=arrive, cov=cov, cov_end=cov_end, band0=band0, band1=band1, done=done)

    PH = [ph(k) for k in range(5)]

    def year_of(t):
        return sum(1 for p in PH if t >= p["done"])

    def bank_year(t):
        return sum(1 for p in PH if t >= p["cov_end"])

    def band_frac(t):
        f = .5 * eio(prog(t, T["eq_band"], .45))
        for p in PH:
            f += .1 * eio(prog(t, p["band0"], p["band1"] - p["band0"]))
        return f

    BG = environment()
    UP, UW, UH = unit_sprite("pewter"); UG, _, _ = unit_sprite("gold"); UC, CW_, CH_ = unit_sprite("cover")
    HUB, LIGHT = hub(), light_over()
    AFR, ARR = angle_frac()
    DISC = np.clip((RB1 + 4 - ARR) / 2.0, 0, 1).astype(np.float32)          # soft circular mask for the crop
    WS, WSZ, WSP = workshop(); WG = windows_glow(WSZ, WSP["win"])
    BK, BSZ, BKP = bank()
    CASHC = mips(coin_art("cash", 160))
    SHC = blob(26, 8, 140, 4)
    HUBL = dict(ev=tsprite("ENTERPRISE VALUE", "headline", 44, CHAMP, 4), v=tsprite("$100M", "display", 136, IVORY_T, 0),
                total=tsprite("TOTAL, BEFORE FINANCING", "headline", 30, GREY_T, 3), same=tsprite("UNCHANGED", "headline", 44, CHAMP, 6),
                years=[tsprite(f"YEAR {k}", "headline", 50, GOLD_T, 5) for k in range(6)])
    TAG = tsprite("$10M CASH", "headline", 44, (250, 214, 170), 4)
    LAYERS = {}

    def build_layer(t):
        """The units (pewter or gold by the owners' band) as a full layer, two cached variants blended by angle."""
        if "p" not in LAYERS:
            for key, sp in (("p", UP), ("g", UG)):
                lay = np.zeros((H, W, 4), np.uint8)
                for i in range(NU):
                    paste_wedge(lay, sp, UW, UH, MC[0], MC[1], unit_ang(i), 1.0, 1.0)
                LAYERS[key] = lay[MC[1] - BOX:MC[1] + BOX, MC[0] - BOX:MC[0] + BOX].copy()
        bf = band_frac(t)
        m = (AFR < bf - 1e-4)[..., None]
        return np.where(m, LAYERS["g"], LAYERS["p"])

    def medallion(img, t, crop_only=False):
        """Draw the medallion (units, covers, bands, light, hub text) onto img (full frame)."""
        x0, y0 = MC[0] - BOX, MC[1] - BOX
        if t < 1.0:                                                   # assembly: units fly in
            for i in range(NU):
                st = .02 + i / 100 * .5
                k = eio(prog(t, st, .4))
                if k <= 0:
                    continue
                paste_wedge(img, UP, UW, UH, MC[0], MC[1], unit_ang(i) + (1 - k) * .5, 1.0, min(1, k * 1.6), out=(1 - k) * 240)
        else:
            lay = build_layer(t)
            a = lay[..., 3:4].astype(np.float32) / 255
            roi = img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX]
            img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX] = (roi * (1 - a) + lay[..., :3] * a).astype(np.uint8)
        # covers on the lenders' units; each year's ten retract into the bank
        for i in range(50, NU):
            k = eio(prog(t, T["covers"] + (i - 50) * .01, .26))
            if k <= 0:
                continue
            yk = (i - 50) // 10; p = PH[yk]
            ct = p["cov"] + ((i - 50) % 10) * (.018 if yk < 4 else .035)
            if t < ct:
                paste_wedge(img, UC, CW_, CH_, MC[0], MC[1], unit_ang(i), 1.0, k, out=(1 - k) * 80)
            else:
                u = eio(prog(t, ct, p["cov_end"] - ct))
                if u >= 1:
                    continue
                pr = (MC[0] + (R0 + R1) / 2 * math.cos(unit_ang(i)), MC[1] + (R0 + R1) / 2 * math.sin(unit_ang(i)))
                q = bank_xy(BKP["ped"])
                x = lerp(pr[0], q[0], u); y = lerp(pr[1], q[1], u) - 60 * math.sin(u * math.pi)
                paste(img, UC, x, y, unit_ang(i) * (1 - u), .5 * (1 - .75 * u), 1 - .2 * u)
        # bands
        bf = band_frac(t)
        s, c = surface()
        ba = ease_out(prog(t, T["eq_band"] - .1, .3))
        if ba > 0:
            top = -math.pi / 2
            for (a0, a1, col) in ((top - 2 * math.pi * bf, top, GOLD), (top - 2 * math.pi, top - 2 * math.pi * bf, BURG)):
                if a1 - a0 < 1e-3 or (col == BURG and t < T["covers"]):
                    continue
                c.new_path(); c.arc(*MC, RB1, a0, a1); c.arc_negative(*MC, RB0, a1, a0); c.close_path()
                g = cairo.RadialGradient(*MC, RB0, *MC, RB1)
                lo, mid = ((150, 104, 36), (250, 220, 150)) if col == GOLD else ((80, 18, 30), (176, 60, 78))
                g.add_color_stop_rgba(0, *rgba(lo, ba)); g.add_color_stop_rgba(.5, *rgba(mid, ba)); g.add_color_stop_rgba(1, *rgba(lo, ba))
                c.set_source(g); c.fill()
            c.arc(*MC, RB1 + 3, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .85 * ba)); c.set_line_width(2.2); c.stroke()
            c.arc(*MC, RB0 - 3, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .5 * ba)); c.set_line_width(1); c.stroke()
            p5 = PH[4]                                                  # the last year: a light runs right round
            g2 = prog(t, p5["band1"], 1.0)
            if 0 < g2 < 1:
                aa = -math.pi / 2 - g2 * 2 * math.pi
                c.arc(*MC, (RB0 + RB1) / 2, aa - .9, aa); c.set_source_rgba(1, .97, .86, .95 * math.sin(g2 * math.pi)); c.set_line_width(RB1 - RB0 + 10); c.stroke()
        buf = to_sprite(s)
        sub = buf[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX]
        a = sub[..., 3:4].astype(np.float32) / 255
        roi = img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX]
        roi = roi * (1 - a) + sub[..., :3] * a
        la = LIGHT[..., 3:4].astype(np.float32) / 255 * eio(prog(t, .3, .6))
        roi = np.clip(roi * (1 - la) + LIGHT[..., :3] * la, 0, 255)
        img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX] = roi.astype(np.uint8)
        cu = prog(t, .9, 1.0)                                         # one light counts round the 100 units
        if 0 < cu < 1:
            ov = np.zeros((2 * BOX, 2 * BOX, 3), np.uint8)
            aa = -90 - 360 * eio(cu)
            cv2.ellipse(ov, (BOX, BOX), ((R0 + R1) // 2, (R0 + R1) // 2), 0, aa, aa + 20, (90, 170, 235), (R1 - R0) - 10, cv2.LINE_AA)
            ov = cv2.GaussianBlur(ov, (0, 0), 6)
            roi = img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX]
            img[y0:y0 + 2 * BOX, x0:x0 + 2 * BOX] = cv2.add(roi, (ov * .55).astype(np.uint8))
        hk = ease_out(prog(t, .45, .3))
        paste(img, HUB, MC[0], MC[1], 0, .5 * (1 + .12 * (1 - hk)), hk)
        if 0 < cu < 1.15 and t < T["eq_band"] + .2:
            text(img, f"{int(round(100 * eio(min(1, cu))))} \u00d7 $1M", "headline", 26, GOLD_T, MC[0], MC[1] + 104, min(1, cu * 5) * (1 - prog(t, T["eq_band"], .2)), anchor="c", tracking=2)
        bump = 1 + .07 * math.exp(-((t - T["same"] - .3) / .25) ** 2)
        paste(img, HUBL["ev"], MC[0], MC[1] - 62, 0, .5, hk)
        paste(img, HUBL["v"], MC[0], MC[1] + 8, 0, .5 * bump, hk)
        ta = hk * (1 - prog(t, T["eq_band"], .3))
        if ta > 0:
            paste(img, HUBL["total"], MC[0], MC[1] + 74, 0, .5, ta)
        yk = year_of(t)
        if T["y0"] - .2 <= t < T["fin"]:
            paste(img, HUBL["years"][yk], MC[0], MC[1] + 74, 0, .5, ease_out(prog(t, T["y0"] - .2, .2)))
        if t >= T["same"]:
            paste(img, HUBL["same"], MC[0], MC[1] + (74 if t >= T["fin"] else 114), 0, .5, ease_out(prog(t, T["same"], .25)))

    def bank_xy(p, scale=SC):
        return BANK[0] + (p[0] - BSZ[0] / 2) * scale, BANK[1] + (p[1] - BSZ[1]) * scale

    def biz_xy(p, scale=SC):
        return BIZ[0] + (p[0] - WSZ[0] / 2) * scale, BIZ[1] + (p[1] - WSZ[1]) * scale

    def world(img, t):
        """The workshop and the bank on the floor, steam, belt, cash, ledger."""
        ra = eio(prog(t, T["build"], .5)) * (1 - prog(t, T["fin"] - .1, .4))
        if ra <= 0:
            return
        rise = (1 - eio(prog(t, T["build"], .55))) * 60
        sc = SC
        for (sp, sz, xy) in ((WS, WSZ, BIZ), (BK, BSZ, BANK)):         # contact shadows and reflections
            paste(img, blob(sz[0] * sc / 2, 14, 170, 8), xy[0] + 10, xy[1] + 4, 0, 1, ra)
            refl = sp[::-1].copy(); refl[..., 3] = (refl[..., 3] * .16).astype(np.uint8)
            paste(img, refl, xy[0], xy[1] + sz[1] * sc / 2 + rise, 0, sc / 2, ra)
            paste(img, sp, xy[0], xy[1] - sz[1] * sc / 2 + rise, 0, sc / 2, ra)
        # the windows breathe with the work; a pulse each time cash is made
        pulse = max([math.exp(-((t - p["make"] - .1) / .18) ** 2) for p in PH] + [0])
        wg = .45 + .2 * math.sin(t * 7) * .3 + .55 * pulse
        paste(img, WG, BIZ[0], BIZ[1] - WSZ[1] * sc / 2 + rise, 0, sc / 2, ra * wg)
        # steam from the chimney, soft and rising
        cx, cy = biz_xy(WSP["chim"])
        for k in range(7):
            ph_ = (t * .55 + k / 7) % 1.0
            r = 8 + 26 * ph_
            ov = np.zeros((int(r * 3), int(r * 3), 4), np.uint8)
            cv2.circle(ov, (ov.shape[1] // 2, ov.shape[0] // 2), int(r), (210, 214, 226, int(120 * (1 - ph_) * (.6 + .6 * pulse))), -1, cv2.LINE_AA)
            ov = cv2.GaussianBlur(ov, (0, 0), r * .4 + 1)
            paste(img, ov, cx + 18 * math.sin(ph_ * 3 + k) + 30 * ph_, cy - 10 - 120 * ph_ + rise, 0, 1, ra)
        # the bank's ledger: what it is still owed (falls when the cash arrives)
        by = bank_year(t)
        owed = MODEL["debt0"] - MODEL["cash"] * by if t >= T["covers"] else MODEL["debt0"]
        bx, byy = BANK[0], BANK[1] - BSZ[1] * SC - 30
        s_ = "PAID IN FULL" if owed == 0 else f"OWED ${owed}M"
        la_ = ra * ease_out(prog(t, T["covers"], .3))
        if la_ > 0:
            cv2.rectangle(img, (int(bx - 118), int(byy - 28 + rise)), (int(bx + 118), int(byy + 24 + rise)), (40, 18, 70), -1, cv2.LINE_AA)
            cv2.rectangle(img, (int(bx - 118), int(byy - 28 + rise)), (int(bx + 118), int(byy + 24 + rise)), (100, 160, 210), 1, cv2.LINE_AA)
        text(img, s_, "headline", 34, (250, 206, 180) if owed else GOLD_T, bx, byy - 22 + rise, ra * ease_out(prog(t, T["covers"], .3)), anchor="c", tracking=3, shadow="dark")
        # receipt: the bank door glows as the cash goes in
        for p in PH:
            k = prog(t, p["arrive"] - .05, .45)
            if 0 < k < 1:
                dx_, dy_ = bank_xy(BKP["door"])
                ov = np.zeros((220, 160, 4), np.uint8); cv2.ellipse(ov, (80, 120), (34, 70), 0, 0, 360, (120, 200, 255, 200), -1, cv2.LINE_AA)
                ov = cv2.GaussianBlur(ov, (0, 0), 16)
                paste(img, ov, dx_, dy_ + rise, 0, 1, ra * math.sin(k * math.pi))
        # cash: ten copper coins, one formation per year, from the workshop door along a low arc into the bank door
        for k, p in enumerate(PH):
            ox, oy = biz_xy(WSP["door"]); tx, ty = bank_xy(BKP["door"])
            span = p["arrive"] - p["make"]
            for j in range(MODEL["cash"]):
                t0 = p["make"] + j * .02
                u = prog(t, t0, span - .02 * 9)
                if not 0 < u < 1:
                    continue
                v = eio(u)
                x = lerp(ox + 10, tx, v) - (j - 4.5) * 9 * (1 - v)
                y = lerp(oy, ty, v) - (150 + 40 * (k == 4)) * math.sin(v * math.pi) - (j % 3) * 8 * math.sin(v * math.pi)
                d = 50 * (1 + .35 * math.sin(v * math.pi))
                sp = pick(CASHC, d)
                paste(img, SHC, x + 6, lerp(oy, ty, v) + 34, 0, 1 + .5 * math.sin(v * math.pi), .5 * (1 - math.sin(v * math.pi)))
                paste(img, sp, x, y, (u * 9 + j) % (2 * math.pi), d / sp.shape[0])
            ku = prog(t, p["make"], span)
            if 0 < ku < 1:                                               # the tag rides with the cash
                v = eio(ku)
                x = lerp(ox + 10, tx, v); y = lerp(oy, ty, v) - (150 + 40 * (k == 4)) * math.sin(v * math.pi) - 66
                paste(img, TAG, x, y, 0, .5, min(1, ku * 5, (1 - ku) * 5))

    def readout(img, t):
        ka = ease_out(prog(t, T["coherent"], .3)) * (1 - prog(t, T["fin"], .3))
        if ka <= 0:
            return
        yk = year_of(t); st = state(yk)
        parts = [("EV", f"${st['ev']}M", IVORY_T, 160), ("=", None, None, 298), ("EQUITY", f"${st['eq']}M", GOLD_T, 445), ("+", None, None, 590),
                 ("DEBT", f"${st['debt']}M", BURG_T, 740)]
        for lb, val, col, x in parts:
            if val is None:
                text(img, lb, "display", 58, CHAMP, x, 438, ka, anchor="c", shadow="dark")
            else:
                text(img, lb, "headline", 30, CHAMP, x, 404, ka, anchor="c", tracking=4, shadow="dark")
                text(img, val, "display", 58, col, x, 444, ka, anchor="c", shadow="dark")
        text(img, "IMPLIED", "headline", 30, CHAMP, 948, 404, ka, anchor="c", tracking=4, shadow="dark")
        text(img, f"{st['mult']:.1f}\u00d7", "display", 58, GOLD_T, 948, 444, ka, anchor="c", shadow="dark")
        for k in range(5):                                                # five year pips
            done = t >= PH[k]["done"]
            x = 540 + (k - 2) * 46
            col = (110, 196, 236) if done else (90, 80, 70)
            cv2.circle(img, (x, 534), 9 if done else 6, col, -1 if done else 2, cv2.LINE_AA)

    CACHE = {}

    def med_crop(t):
        canvas = np.zeros((H, W, 3), np.uint8); canvas[:] = BG[MC[1], MC[0]]
        canvas[:] = BG
        medallion(canvas, t)
        crop = canvas[MC[1] - BOX:MC[1] + BOX, MC[0] - BOX:MC[0] + BOX].copy()
        return np.dstack([crop, (DISC * 255).astype(np.uint8)])

    def frame_at(t):
        img = BG.copy()
        if t < T["fin"]:
            medallion(img, t)
        else:                                                             # the close: ENTRY and EXIT at the same scale
            if "entry" not in CACHE:
                CACHE["entry"] = med_crop(T["coherent"] + .4)
                CACHE["exit"] = med_crop(PH[4]["done"] + 1.2)
            k = eio(prog(t, T["fin"], .7))
            sc = lerp(1.0, .56, k)
            ex = (lerp(MC[0], 800, k), lerp(MC[1], 760, k)); en = (lerp(MC[0], 280, k), lerp(MC[1], 760, k))
            paste(img, blob(BOX * sc * .95, BOX * sc * .95, 150, 20), en[0] + 12, en[1] + 20, 0, 1, k)
            paste(img, CACHE["entry"], en[0], en[1], 0, sc, min(1, k * 1.4))
            paste(img, blob(BOX * sc * .95, BOX * sc * .95, 150, 20), ex[0] + 12, ex[1] + 20, 0, 1, 1)
            ex_img = CACHE["exit"]
            g2 = ((t - T["doubled"] + .1) / 1.4) % 1.0 if t > T["doubled"] - .1 else -1   # a light keeps passing over the exit medallion
            if 0 < g2 < 1:
                ex_img = ex_img.copy()
                xs = int(lerp(-200, 2 * BOX + 200, g2))
                band = np.zeros(ex_img.shape[:2], np.float32)
                cv2.line(band, (xs, 0), (xs - 260, 2 * BOX), 1.0, 90, cv2.LINE_AA)
                band = cv2.GaussianBlur(band, (0, 0), 30)[..., None]
                ex_img[..., :3] = np.clip(ex_img[..., :3] * (1 + .45 * band), 0, 255).astype(np.uint8)
            paste(img, ex_img, ex[0], ex[1], 0, sc)
            la = ease_out(prog(t, T["fin"] + .45, .3))
            for (cx, lbl, val) in ((280, "ENTRY", "$50M equity"), (800, "EXIT", "$100M equity")):
                text(img, lbl, "headline", 36, CHAMP, cx, 994, la, anchor="c", tracking=8, shadow="dark")
                text(img, val, "display", 56, GOLD_T, cx, 1040, la, anchor="c", shadow="dark")
                text(img, "EV $100M  \u00b7  debt " + ("$50M" if lbl == "ENTRY" else "$0"), "headline", 32, GREY_T, cx, 1114, la, anchor="c", shadow="dark")
            km = prog(t, T["doubled"], .3)
            if km > 0:
                text(img, "2.0\u00d7", "display", int(176 * (1 + .2 * (1 - ease_out(km)))), GOLD_T, 540, 1190, min(1, km * 1.6), anchor="c", shadow="dark")
                text(img, "GROSS EXIT MOIC", "headline", 38, CHAMP, 540, 1400, min(1, km * 1.6), anchor="c", tracking=6, shadow="dark")
        world(img, t)
        readout(img, t)
        img[:390] = (img[:390].astype(np.float32) * SCRIM).astype(np.uint8)
        captions(img, t)
        return img

    SCRIM = np.linspace(.5, 1, 390, dtype=np.float32)[:, None, None]

    def captions(img, t):
        if t < T["money"] + .1:
            a = 1 - prog(t, T["money"] - .1, .2)
            text(img, "Bought at $100M.", "display", 80, IVORY_T, 88, 96, a, shadow="dark")
            text(img, "Sold at $100M.", "display", 80, IVORY_T, 88, 184, a * ease_out(prog(t, .05, .12)), shadow="dark")
            text(img, "Investors doubled their money.", "display", fit("Investors doubled their money.", "display", 78, 910), GOLD_T, 88, 272, a * ease_out(prog(t, .18, .15)), shadow="dark")
            text(img, "Hypothetical.  $100M = enterprise value.", "headline", 32, GREY_T, 92, 360, a * ease_out(prog(t, .5, .25)), shadow="dark")
        elif t < T["y0"] - .1:
            a = ease_out(prog(t, T["money"] + .1, .2)) * (1 - prog(t, T["y0"] - .3, .2))
            text(img, "$50M equity.", "display", 80, GOLD_T, 88, 100, a, shadow="dark")
            text(img, "$50M debt.", "display", 80, BURG_T, 88, 188, a * ease_out(prog(t, T["half"] + .5, .2)), shadow="dark")
            text(img, "Equity = what's left after debt.", "headline", 34, GREY_T, 92, 290, a * ease_out(prog(t, T["debt"], .3)), shadow="dark")
        elif t < T["same"] - .1:
            a = ease_out(prog(t, T["y0"] - .1, .2)) * (1 - prog(t, T["same"] - .3, .2))
            text(img, "Each year: $10M of cash.", "display", 72, IVORY_T, 88, 100, a, shadow="dark")
            text(img, "All of it repays debt.", "display", 72, GOLD_T, 88, 184, a * ease_out(prog(t, T["repays"] - .4, .2)), shadow="dark")
            text(img, "After costs, tax, interest, capex. EV held flat.", "headline", 32, GREY_T, 92, 282, a * ease_out(prog(t, T["cash"], .3)), shadow="dark")
        elif t < T["fin"] - .05:
            a = ease_out(prog(t, T["same"] - .1, .2)) * (1 - prog(t, T["fin"] - .25, .2))
            text(img, "Same enterprise value.", "display", 78, IVORY_T, 88, 100, a, shadow="dark")
            text(img, "Zero remaining debt.", "display", 78, BURG_T, 88, 192, a * ease_out(prog(t, T["zero"] - .1, .2)), shadow="dark")
        else:
            a = ease_out(prog(t, T["fin"] - .05, .2))
            text(img, "$50M of equity became $100M.", "display", fit("$50M of equity became $100M.", "display", 78, 910), GOLD_T, 88, 96, a, shadow="dark")
            q = ease_out(prog(t, T["doubled"] + .25, .3))
            text(img, "Hypothetical. Leverage adds risk. Gross,", "headline", 34, GREY_T, 92, 196, q, shadow="dark")
            text(img, "before fees and costs. Not guaranteed.", "headline", 34, GREY_T, 92, 240, q, shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            text(img, CTA, "headline", fit(CTA, "headline", 44, 900), IVORY_T, 92, 312, ac, shadow="dark")

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v3_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if not isinstance(v, list)},
                    phases=[{k: round(v, 2) for k, v in p.items()} for p in PH])

    events = [(0.0, "slide", .5), (.55, "settle", .5), (.7, "rewind", .25), (T["eq_band"], "glow", .5), (T["covers"], "slide", .3),
              (T["covers"] + .3, "lock", .3), (T["build"], "settle", .45)]
    for k, p in enumerate(PH):
        g = 1.25 if k == 4 else 1.0
        events += [(p["make"], "stamp", .22 * g), (p["make"] + .03, "clink", .26 * g), (p["arrive"], "settle", .4 * g),
                   (p["cov"] + .05, "lock", .28 * g), (p["band0"], "glow", .26 * g)]
    events += [(PH[4]["band1"], "zero", .7), (T["same"] + .1, "glow", .4), (T["fin"], "rewind", .3), (T["doubled"], "zero", .95),
               (T["doubled"] + .02, "stamp", .55)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                           stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(frame_at(i / FPS).tobytes())
    enc.stdin.close(); enc.wait()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["doubled"] - .25, T["doubled"]))
    mixed = work / "pre_tp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", str(mixed)], check=True)
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mixed), "-af", "loudnorm=I=-14.4:TP=-2.2:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    ln = (f"loudnorm=I=-14.4:TP=-2.2:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
          f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true,aresample=48000")
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mixed), "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(final)], check=True)
    res = F.check(final, work, film, tl)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:110]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
