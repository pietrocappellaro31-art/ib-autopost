"""LBO V2 (22 Dec 2026): studio-lbo-double-v2.mp4. The enterprise-value medallion.

MODEL (hypothetical, simplified; locked): EV 100 constant; year 0 debt 50, equity 50; the business generates 10 of
cash a year available for principal (after costs, tax, interest, capex, working capital), all of it repays debt;
debt(t) = 50 - 10 t, equity(t) = 100 - debt(t); exit: debt 0, equity 100, gross MOIC 100 / 50 = 2.0x.
No excess cash, fees, costs, extra equity or distributions.

Picture = model. The medallion is exactly 100 engraved gold units ($1M of enterprise value each); it never changes.
Claims sit on top of it: the lenders' claim is a burgundy enamel cover on 50 units and a burgundy band; the owners'
claim is the gold band. Each year: the business (two gears and a press) stamps ten copper cash coins; they fly to the
lenders' vault; ten enamel covers lift off and follow them in (debt repaid); the owners' gold band extends over the
freed units. Readouts change only when a year completes, so EV = equity + debt on every frame.

    python3 build/studio/lbo2.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, to_sprite, paste, tsprite
from fig100 import engraved_ground, blob, gear_ring, gear_light, GR
from lbo1 import coin_art, mips, pick

F, E = C.F, C.E
CTA = "Send this to a friend with a Superday coming up."
IVORY_T, GOLD_T, BURG_T, GREY_T = (246, 238, 220), (232, 192, 110), (232, 138, 140), (206, 206, 218)
GOLD, GOLD_D, CHAMP, BURG, COPPER = (214, 170, 92), (128, 86, 22), (236, 204, 140), (128, 36, 46), (184, 108, 64)
MODEL = dict(ev=100, debt0=50, cash=10, years=5)
MC = (540, 985)                       # medallion centre
R0, R1, RB0, RB1 = 172, 318, 326, 350  # units ring, claims band
NU = 100
BIZ, VAULT = (270, 1500), (820, 1500)


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def unit_ang(i):
    """Centre angle (rad, screen, 0 = right, clockwise positive) of unit i: from the top, counter-clockwise."""
    return math.radians(-90 - (i + .5) * 360 / NU)


def state(year):
    d = MODEL["debt0"] - MODEL["cash"] * year
    return dict(ev=MODEL["ev"], debt=d, eq=MODEL["ev"] - d, moic=(MODEL["ev"] - d) / (MODEL["ev"] - MODEL["debt0"]))


# ---------------------------------------------------------------- artwork, once
def wedge(kind):
    """One unit (or one enamel cover) as an annular sector pointing right (angle 0), BGRA at 2x."""
    a = math.radians(360 / NU / 2 - .45)
    r0, r1 = (R0, R1) if kind == "unit" else (R0 + 4, R1 - 4)
    sz_w, sz_h = int((r1 + 6) * 2), int(2 * r1 * math.sin(a) * 2 + 16)
    s, c = surface(sz_w * 2, sz_h * 2)
    c.scale(2, 2); c.translate(0, sz_h / 2)
    c.new_path(); c.arc(0, 0, r1, -a, a); c.arc_negative(0, 0, r0, a, -a); c.close_path()
    if kind == "unit":
        g = cairo.RadialGradient(0, 0, r0, 0, 0, r1)
        g.add_color_stop_rgba(0, *rgba((170, 124, 50))); g.add_color_stop_rgba(.35, *rgba((236, 198, 120)))
        g.add_color_stop_rgba(.7, *rgba((214, 170, 92))); g.add_color_stop_rgba(1, *rgba((150, 104, 36)))
    else:
        g = cairo.RadialGradient(0, 0, r0, 0, 0, r1)
        g.add_color_stop_rgba(0, *rgba((84, 18, 30))); g.add_color_stop_rgba(.5, *rgba((146, 40, 56))); g.add_color_stop_rgba(1, *rgba((96, 22, 34)))
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*rgba((96, 60, 14) if kind == "unit" else (200, 120, 80), .9)); c.set_line_width(.8); c.stroke()
    for rr in np.linspace(r0 + 12, r1 - 12, 6 if kind == "unit" else 3):     # engraved arcs
        c.arc(0, 0, rr, -a * .8, a * .8); c.set_source_rgba(*rgba((110, 72, 18) if kind == "unit" else (220, 150, 110), .35)); c.set_line_width(.6); c.stroke()
    img = to_sprite(s)
    return img, sz_w, sz_h          # the sprite's pivot (r = 0) is its left-middle point


def paste_wedge(dst, sp, sw, sh, cx, cy, ang, scale=1.0, alpha=1.0, out=0.0):
    """Paste a wedge whose pivot is the medallion centre (cx, cy), rotated to ang, pushed out radially by out."""
    w2 = sw / 2 * scale
    ox, oy = cx + (w2 + out) * math.cos(ang), cy + (w2 + out) * math.sin(ang)
    paste(dst, sp, ox, oy, ang, scale / 2, alpha)


def hub():
    sz = (R0 - 6) * 4
    s, c = surface(sz, sz)
    c.translate(sz / 2, sz / 2); c.scale(2, 2)
    g = cairo.RadialGradient(-40, -50, 10, 0, 0, R0)
    g.add_color_stop_rgba(0, *rgba((44, 64, 110))); g.add_color_stop_rgba(1, *rgba((10, 18, 40)))
    c.arc(0, 0, R0 - 8, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.set_line_width(.5)
    for k in range(40):
        c.save(); c.rotate(k * math.pi / 40); c.scale(1, .36); c.arc(0, 0, R0 - 30, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba(GOLD, .1)); c.stroke()
    for rr, lw in ((R0 - 10, 3), (R0 - 20, .8)):
        c.arc(0, 0, rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .95)); c.set_line_width(lw); c.stroke()
    return to_sprite(s)


def light_over():
    """Fixed lamp light over the medallion (BGRA overlay at full frame)."""
    s, c = surface()
    g = cairo.LinearGradient(MC[0] - 360, MC[1] - 360, MC[0] + 360, MC[1] + 360)
    g.add_color_stop_rgba(0, 1, 1, .92, .16); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, .04, .28)
    c.arc(*MC, RB1 + 2, 0, 2 * math.pi); c.set_source(g); c.fill()
    return to_sprite(s)


def environment():
    """Engraved navy ground, a tooled leather border, an engraved halo behind the medallion."""
    img = engraved_ground()
    s, c = surface()
    for ins, lw, a in ((26, 2, .55), (36, .8, .35)):
        c.rectangle(ins, ins, W - 2 * ins, H - 2 * ins); c.set_source_rgba(*rgba(GOLD, a)); c.set_line_width(lw); c.stroke()
    for k in range(72):                                              # engraved sunburst behind the medallion
        a = k / 72 * 2 * math.pi
        c.move_to(MC[0] + 380 * math.cos(a), MC[1] + 380 * math.sin(a)); c.line_to(MC[0] + 470 * math.cos(a), MC[1] + 470 * math.sin(a))
        c.set_source_rgba(*rgba(GOLD, .12 if k % 2 else .2)); c.set_line_width(1.2); c.stroke()
    c.arc(*MC, 372, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .3)); c.set_line_width(1); c.stroke()
    c.arc(*MC, 476, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .18)); c.set_line_width(1); c.stroke()
    buf = to_sprite(s)
    a = buf[..., 3:4].astype(np.float32) / 255
    img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
    return img


def vault_art():
    w, h = 250, 150
    s, c = surface(w * 2, h * 2)
    c.scale(2, 2)
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba((120, 34, 48))); g.add_color_stop_rgba(1, *rgba((58, 12, 22)))
    c.rectangle(4, 22, w - 8, h - 26); c.set_source(g); c.fill()
    for y in (40, h - 22):
        c.rectangle(4, y, w - 8, 8); c.set_source_rgba(*rgba(COPPER, .9)); c.fill()
    c.rectangle(4, 22, w - 8, h - 26); c.set_source_rgba(*rgba((220, 150, 110))); c.set_line_width(2); c.stroke()
    c.rectangle(w / 2 - 50, 14, 100, 12); c.set_source_rgba(*rgba((20, 6, 10))); c.fill()       # the slot
    c.arc(w / 2, 96, 20, 0, 2 * math.pi); c.set_source_rgba(*rgba(COPPER)); c.set_line_width(4); c.stroke()
    for k in range(6):
        a = k * math.pi / 3
        c.move_to(w / 2 + 8 * math.cos(a), 96 + 8 * math.sin(a)); c.line_to(w / 2 + 20 * math.cos(a), 96 + 20 * math.sin(a)); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("LENDERS", "headline", 34, (240, 196, 170), 6), w, 64 * 2 - 70)
    return img


def press_art():
    """The business: a press with a chute (the gears are pasted separately and turn)."""
    w, h = 300, 150
    s, c = surface(w * 2, h * 2)
    c.scale(2, 2)
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, *rgba((44, 60, 100))); g.add_color_stop_rgba(1, *rgba((16, 24, 48)))
    c.rectangle(10, 50, w - 20, h - 54); c.set_source(g); c.fill()
    c.rectangle(10, 50, w - 20, h - 54); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(2); c.stroke()
    for x in range(30, w - 20, 24):
        c.move_to(x, 60); c.line_to(x, h - 12); c.set_source_rgba(*rgba(GOLD, .25)); c.set_line_width(.8); c.stroke()
    c.rectangle(w - 70, 20, 40, 34); c.set_source_rgba(*rgba(GOLD_D)); c.fill()                # the chute
    c.rectangle(w - 70, 20, 40, 34); c.set_source_rgba(*rgba(CHAMP)); c.set_line_width(1.2); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("THE BUSINESS", "headline", 32, CHAMP, 6), w - 30, 2 * 112)
    return img


# ---------------------------------------------------------------- the film
def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["lbo2"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(paid=w("L1", "paid"), still=w("L1", "still"), half=w("L2", "half"), debt=w("L2", "debt"), each=w("L2", "each"),
             cash=w("L2", "cash"), same=w("L3", "same"), zero=w("L3", "zero"), eqd=w("L3", "equity"), doubled=w("L3", "doubled"))
    T["count"] = 1.35
    T["eq_band"] = T["half"] - 1.0
    T["covers"] = T["debt"] - 1.3
    T["coherent"] = T["covers"] + .75                     # the readout appears only once the whole structure is there
    T["y0"] = T["each"] - .05
    YEAR = 1.06
    T["years"] = [T["y0"] + k * YEAR for k in range(MODEL["years"])]
    T["fin"] = T["eqd"] - .1
    T["cta"] = T["doubled"] + 1.05
    CASH_OUT, CASH_FLY, COV0, COV_FLY, BAND0, BAND_D, DONE = .0, .45, .55, .36, .72, .26, .95

    def year_of(t):
        """Completed years at time t (the authoritative state)."""
        return sum(1 for ty in T["years"] if t >= ty + DONE)

    def repay_year(i):
        return None if i < 50 else (i - 50) // 10

    def cover_t(i):
        k = repay_year(i)
        return T["years"][k] + COV0 + ((i - 50) % 10) * .028

    def band_frac(t):
        """Owners' share of the band: 0.5 + 0.1 per completed sweep, sweeping as each year lands."""
        f = .5 * eio(prog(t, T["eq_band"], .45))
        for ty in T["years"]:
            f += .1 * eio(prog(t, ty + BAND0, BAND_D))
        return f

    BG, LIGHT, HUB, VA, PR = environment(), light_over(), hub(), vault_art(), press_art()
    UNIT, UW, UH = wedge("unit"); COVER, CW_, CH_ = wedge("cover")
    CASHC = mips(coin_art("cash", 128))
    GEAR, GL = gear_ring(), gear_light()
    SHADOW = blob(RB1 + 10, RB1 + 10, 170, 22)
    MED = None                                             # cached medallion once assembled
    HUBL = dict(ev=tsprite("ENTERPRISE VALUE", "headline", 44, CHAMP, 4), v=tsprite("$100M", "display", 136, IVORY_T, 0),
                same=tsprite("UNCHANGED", "headline", 44, CHAMP, 6), years=[tsprite(f"YEAR {k}", "headline", 50, GOLD_T, 5) for k in range(6)])
    PAID = tsprite("REPAID", "headline", 40, (240, 196, 170), 8)

    def unit_in(i, t):
        """Assembly: unit i flies in from outside (0.1 - 1.3 s)."""
        st = .08 + (i % 100) / 100 * .7
        return eio(prog(t, st, .45))

    def medallion(img, t):
        nonlocal MED
        if t >= 1.3 and MED is not None:
            a = MED[..., 3:4].astype(np.float32) / 255
            return (img * (1 - a) + MED[..., :3] * a).astype(np.uint8)
        layer = np.zeros((H, W, 4), np.uint8)
        paste(layer, SHADOW, MC[0] + 18, MC[1] + 30, 0, 1, eio(prog(t, .2, 1.0)))
        for i in range(NU):
            k = unit_in(i, t)
            if k <= 0:
                continue
            ang = unit_ang(i) + (1 - k) * .6
            paste_wedge(layer, UNIT, UW, UH, MC[0], MC[1], ang, 1.0, min(1, k * 1.6), out=(1 - k) * 260)
        hk = ease_out(prog(t, .5, .5))
        if hk > 0:
            paste(layer, HUB, MC[0], MC[1], 0, .5 * (1 + .15 * (1 - hk)), hk)
        if t >= 1.3:
            MED = layer.copy()
        a = layer[..., 3:4].astype(np.float32) / 255
        return (img * (1 - a) + layer[..., :3] * a).astype(np.uint8)

    def frame_at(t):
        img = BG.copy()
        img = medallion(img, t)
        # claims: enamel covers on the lenders' units
        for i in range(50, NU):
            d0 = T["covers"] + (i - 50) * .012
            k = eio(prog(t, d0, .28))
            if k <= 0:
                continue
            ct = cover_t(i)
            if t < ct:
                paste_wedge(img, COVER, CW_, CH_, MC[0], MC[1], unit_ang(i), 1.0, k, out=(1 - k) * 90)
            else:                                           # lifted off and carried to the vault
                u = eio(prog(t, ct, COV_FLY))
                if u >= 1:
                    continue
                p0 = (MC[0] + (R0 + R1) / 2 * math.cos(unit_ang(i)), MC[1] + (R0 + R1) / 2 * math.sin(unit_ang(i)))
                p1 = (VAULT[0], VAULT[1] - 95)
                x = lerp(p0[0], p1[0], u); y = lerp(p0[1], p1[1], u) - 120 * math.sin(u * math.pi)
                paste(img, COVER, x, y, unit_ang(i) + u * 2.0, .5 * (1 - .65 * u), 1 - .3 * u)
        # the claims band: owners' gold, lenders' burgundy, one boundary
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
                lo, mid = ((150, 104, 36), (246, 214, 140)) if col == GOLD else ((80, 18, 30), (170, 58, 74))
                g.add_color_stop_rgba(0, *rgba(lo, ba)); g.add_color_stop_rgba(.5, *rgba(mid, ba)); g.add_color_stop_rgba(1, *rgba(lo, ba))
                c.set_source(g); c.fill()
            c.arc(*MC, RB1 + 3, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .8 * ba)); c.set_line_width(2); c.stroke()
            c.arc(*MC, RB0 - 3, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .5 * ba)); c.set_line_width(1); c.stroke()
            # a light running round the owners' band at the finale
            if t > T["fin"]:
                g2 = prog(t, T["fin"], 1.3)
                if 0 < g2 < 1:
                    aa = -math.pi / 2 - g2 * 2 * math.pi
                    c.arc(*MC, (RB0 + RB1) / 2, aa - .35, aa); c.set_source_rgba(1, .97, .86, .7 * math.sin(g2 * math.pi)); c.set_line_width(RB1 - RB0); c.stroke()
        buf = to_sprite(s); a = buf[..., 3:4].astype(np.float32) / 255
        img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
        la = LIGHT[..., 3:4].astype(np.float32) / 255 * eio(prog(t, .5, .8))
        img = np.clip(img * (1 - la) + LIGHT[..., :3] * la, 0, 255).astype(np.uint8)
        # counting: a light runs round the 100 units once, the count under the hub follows it
        cu = prog(t, T["count"], 1.25)
        if 0 < cu <= 1 or (cu > 1 and t < T["eq_band"] + .3):
            n = int(round(100 * eio(cu)))
            if cu < 1:
                ov = np.zeros((H, W, 3), np.uint8)
                aa = -90 - 360 * eio(cu)
                cv2.ellipse(ov, MC, ((R0 + R1) // 2, (R0 + R1) // 2), 0, aa, aa + 18, (90, 170, 235), (R1 - R0) - 10, cv2.LINE_AA)
                ov = cv2.GaussianBlur(ov, (0, 0), 6)
                img = cv2.add(img, (ov * .55).astype(np.uint8))
            ca = ease_out(prog(t, T["count"], .2)) * (1 - prog(t, T["eq_band"], .3))
            text(img, f"{n} \u00d7 $1M", "headline", 26, GOLD_T, MC[0], MC[1] + 60, ca, anchor="c", tracking=2)
        # hub text: the persistent EV reference
        hk = ease_out(prog(t, .75, .35))
        bump = 1 + .07 * math.exp(-((t - T["same"] - .3) / .25) ** 2)
        paste(img, HUBL["ev"], MC[0], MC[1] - 62, 0, .5, hk)
        paste(img, HUBL["v"], MC[0], MC[1] + 8, 0, .5 * bump, hk)
        yk = year_of(t)
        if t >= T["y0"] and t < T["fin"]:
            paste(img, HUBL["years"][yk], MC[0], MC[1] + 74, 0, .5, ease_out(prog(t, T["y0"], .2)))
        if t >= T["same"]:
            paste(img, HUBL["same"], MC[0], MC[1] + 74 if t >= T["fin"] else MC[1] + 114, 0, .5, ease_out(prog(t, T["same"], .25)))
        # the business and the lenders (they leave for the finale)
        ra = ease_out(prog(t, T["each"] - .5, .4)) * (1 - prog(t, T["fin"] - .1, .35))
        if ra > 0:
            ang = t * 1.6
            paste(img, PR, BIZ[0], BIZ[1] + 14, 0, .75, ra)
            for gx, gy, sc, d in ((BIZ[0] - 62, BIZ[1] - 92, .36, 1), (BIZ[0] + 38, BIZ[1] - 122, .25, -1.5)):
                paste(img, GEAR, gx, gy, ang * d, sc, ra); paste(img, GL, gx, gy, 0, sc, ra * .8)
            paste(img, VA, VAULT[0], VAULT[1], 0, .72, ra)
            for ty in T["years"]:                           # "REPAID" flashes as each year's covers land
                k = prog(t, ty + COV0 + COV_FLY, .5)
                if 0 < k < 1:
                    paste(img, PAID, VAULT[0], VAULT[1] - 140, 0, .6, math.sin(k * math.pi))
        # cash: ten copper coins per year from the press chute to the vault slot
        for ty in T["years"]:
            for j in range(MODEL["cash"]):
                t0 = ty + CASH_OUT + j * .024
                u = prog(t, t0, CASH_FLY)
                if not 0 < u < 1:
                    continue
                p0 = (BIZ[0] + 165, BIZ[1] - 80); p1 = (VAULT[0], VAULT[1] - 95)
                v = eio(u)
                x = lerp(p0[0], p1[0], v); y = lerp(p0[1], p1[1], v) - (70 + 5 * j) * math.sin(v * math.pi)
                d = 58 * (1 + .3 * math.sin(v * math.pi))
                sp = pick(CASHC, d)
                paste(img, sp, x, y, u * 6, d / sp.shape[0])
        # the readout: EV = equity + debt, from the completed-year state only
        ka = ease_out(prog(t, T["coherent"], .3)) * (1 - prog(t, T["fin"] + .9, .3))
        if ka > 0:
            st = state(yk)
            parts = [("EV", f"${st['ev']}M", IVORY_T), ("=", None, None), ("EQUITY", f"${st['eq']}M", GOLD_T), ("+", None, None),
                     ("DEBT", f"${st['debt']}M", BURG_T)]
            xs = [170, 315, 470, 625, 790]
            for (lb, val, col), x in zip(parts, xs):
                if val is None:
                    text(img, lb, "display", 58, CHAMP, x, 478, ka, anchor="c", shadow="dark")
                else:
                    text(img, lb, "headline", 30, CHAMP, x, 446, ka, anchor="c", tracking=4, shadow="dark")
                    text(img, val, "display", 58, col, x, 486, ka, anchor="c", shadow="dark")
            text(img, "MOIC", "headline", 30, CHAMP, 960, 446, ka, anchor="c", tracking=4, shadow="dark")
            text(img, f"{st['moic']:.1f}\u00d7", "display", 58, GOLD_T, 960, 486, ka, anchor="c", shadow="dark")
        # finale: entry half ring -> exit full ring, 2.0x
        if t >= T["fin"]:
            k = ease_out(prog(t, T["fin"] + .15, .4))
            s2, c2 = surface()
            RO, RI, YC = 112, 80, 1500
            for (cx, frac) in ((200, .5), (880, 1.0)):
                c2.new_path(); c2.arc(cx, YC, RO, -math.pi / 2 - 2 * math.pi * frac * k, -math.pi / 2); c2.arc_negative(cx, YC, RI, -math.pi / 2, -math.pi / 2 - 2 * math.pi * frac * k); c2.close_path()
                g = cairo.RadialGradient(cx, YC, RI, cx, YC, RO)
                g.add_color_stop_rgba(0, *rgba((150, 104, 36))); g.add_color_stop_rgba(.5, *rgba((246, 214, 140))); g.add_color_stop_rgba(1, *rgba((150, 104, 36)))
                c2.set_source(g); c2.fill()
                for rr in (RO + 3, RI - 3):
                    c2.arc(cx, YC, rr, 0, 2 * math.pi); c2.set_source_rgba(*rgba(CHAMP, .55 * k)); c2.set_line_width(1.5); c2.stroke()
            buf = to_sprite(s2); a = buf[..., 3:4].astype(np.float32) / 255
            img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
            text(img, "$50M", "display", 46, GOLD_T, 200, YC - 6, k, anchor="c", shadow="dark")
            text(img, "ENTRY EQUITY", "headline", 26, CHAMP, 200, YC + RO + 40, k, anchor="c", tracking=4, shadow="dark")
            text(img, "$100M", "display", 44, GOLD_T, 880, YC - 6, k, anchor="c", shadow="dark")
            text(img, "EXIT EQUITY", "headline", 26, CHAMP, 880, YC + RO + 40, k, anchor="c", tracking=4, shadow="dark")
            km = prog(t, T["doubled"], .3)
            if km > 0:
                text(img, "2.0\u00d7", "display", int(170 * (1 + .25 * (1 - ease_out(km)))), GOLD_T, 540, 1420, min(1, km * 1.6), anchor="c", shadow="dark")
                text(img, "GROSS MOIC", "headline", 34, CHAMP, 540, 1600, min(1, km * 1.6), anchor="c", tracking=6, shadow="dark")
        img[:420] = (img[:420].astype(np.float32) * SCRIM).astype(np.uint8)
        captions(img, t)
        return img

    SCRIM = np.linspace(.55, 1, 420, dtype=np.float32)[:, None, None]

    def captions(img, t):
        if t < T["half"] - .2:
            a = 1 - prog(t, T["half"] - .4, .2)
            text(img, "Bought at $100M.", "display", 82, IVORY_T, 88, 104, a, shadow="dark")
            text(img, "Sold at $100M.", "display", 82, IVORY_T, 88, 196, a * ease_out(prog(t, .08, .15)), shadow="dark")
            text(img, "Investors doubled their money.", "display", fit("Investors doubled their money.", "display", 80, 910), GOLD_T, 88, 288, a * ease_out(prog(t, .25, .2)), shadow="dark")
            text(img, "$100M = enterprise value, the whole business.", "headline", 32, GREY_T, 92, 382, a * ease_out(prog(t, .9, .3)), shadow="dark")
        elif t < T["each"] - .15:
            a = ease_out(prog(t, T["half"] - .2, .2)) * (1 - prog(t, T["each"] - .35, .2))
            text(img, "$50M equity.", "display", 82, GOLD_T, 88, 110, a, shadow="dark")
            text(img, "$50M debt.", "display", 82, BURG_T, 88, 204, a * ease_out(prog(t, T["debt"] - .2, .2)), shadow="dark")
            text(img, "Equity = what's left for the owners after debt.", "headline", 32, GREY_T, 92, 312, a * ease_out(prog(t, T["debt"] + .1, .3)), shadow="dark")
        elif t < T["same"] - .1:
            a = ease_out(prog(t, T["each"] - .15, .2)) * (1 - prog(t, T["same"] - .3, .2))
            text(img, "Each year the business makes", "display", 62, IVORY_T, 88, 110, a, shadow="dark")
            text(img, "$10M of cash. All of it repays debt.", "display", fit("$10M of cash. All of it repays debt.", "display", 62, 910), GOLD_T, 88, 186, a, shadow="dark")
            text(img, "Illustrative: after costs, tax, interest and capex.", "headline", 32, GREY_T, 92, 286, a * ease_out(prog(t, T["cash"], .3)), shadow="dark")
        elif t < T["fin"] - .05:
            a = ease_out(prog(t, T["same"] - .1, .2)) * (1 - prog(t, T["fin"] - .25, .2))
            text(img, "Same enterprise value.", "display", 78, IVORY_T, 88, 110, a, shadow="dark")
            text(img, "Zero remaining debt.", "display", 78, BURG_T, 88, 204, a * ease_out(prog(t, T["zero"] - .1, .2)), shadow="dark")
        else:
            a = ease_out(prog(t, T["fin"] - .05, .2))
            text(img, "$50M equity became $100M.", "display", fit("$50M equity became $100M.", "display", 80, 910), GOLD_T, 88, 104, a, shadow="dark")
            q = ease_out(prog(t, T["doubled"] + .3, .3))
            text(img, "Hypothetical. Constant EV, no excess cash.", "headline", 32, GREY_T, 92, 200, q, shadow="dark")
            text(img, "Gross, before fees and costs. Not guaranteed.", "headline", 32, GREY_T, 92, 242, q, shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            text(img, CTA, "headline", fit(CTA, "headline", 44, 900), IVORY_T, 92, 316, ac, shadow="dark")

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v2_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if not isinstance(v, list)},
                    years=[round(x, 2) for x in T["years"]])

    events = [(0.05, "slide", .5), (.85, "settle", .55), (1.2, "lock", .3), (T["count"], "rewind", .3), (T["count"] + 1.2, "glow", .35), (T["eq_band"], "glow", .5), (T["covers"], "slide", .3)]
    events += [(T["covers"] + k * .15 + .2, "lock", .22) for k in range(3)]
    for ty in T["years"]:
        events += [(ty, "stamp", .28), (ty + .04, "clink", .3), (ty + CASH_FLY, "settle", .35),
                   (ty + COV0 + COV_FLY, "lock", .3), (ty + BAND0, "glow", .25)]
    events += [(T["same"] + .1, "glow", .45), (T["zero"] + .05, "stamp", .5), (T["fin"], "rewind", .3), (T["doubled"], "zero", .95),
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
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mixed), "-af", "loudnorm=I=-14.5:TP=-2.1:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    ln = (f"loudnorm=I=-14.5:TP=-2.1:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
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
