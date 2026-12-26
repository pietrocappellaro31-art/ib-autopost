"""Gross vs net in a private equity fund: the distribution waterfall (26 Dec 2026 slot A, built 25 Dec 13:49 ET run;
Gazette constitution v1.0; pillar B, private equity; NOT an LBO mechanism: fund economics).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Gross vs net returns through the waterfall: the deals make 2.0x gross; LPs paid in $100M, $10M went on fees (2% a
   year for 5 years), $90M doubled to $180M; capital back first ($100M), the $80M profit splits 80/20 ($64M LPs,
   $16M carry): $164M, 1.64x net. Binary numeric opening (1.8x or 1.64x?), the 1.8x trap (carry only, fees
   forgotten) paid off. Never used (topics.md). 47.
2. Hurdle and catch-up: harder to show in 40 s, more assumptions. 38.
3. Dividend recap: an LBO mechanism inside a week of LBO V6. Rejected by the editorial rule.
4. Management fee on committed vs invested capital: narrower. 35.
5. IRR vs MOIC: used 14 Nov (inside 60 days). 30.
Share reason: a friend who is about to talk "2 and 20" in a PE interview gets gross vs net as one picture.
Creative distance (repetition register): no beam, window, tiles, column, ruler, glass or ring. A two-level machine:
a fund TANK of $2M units on top, a fee drain, units SPLITTING in two (the doubling), then a gate that releases the units
one by one into two basins (investors, manager), the second tier splitting every fifth unit to the manager.

MODEL (hypothetical; simplified: whole-fund (European) waterfall, no hurdle, no catch-up, fees 2% a year of $100M
for 5 years; locked): one unit = $2M. Paid in 50 units ($100M). Fees 5 units ($10M) to the manager. Invested 45
units ($90M) doubled to 90 units ($180M, 2.0x gross). Waterfall: the first 50 units released go to the investors
(capital back, fees included); the next 40 (profit, $80M) go 4 to investors, 1 to the manager, repeating: 32 + 8,
so investors $164M (1.64x net), carry $16M. 1.8x would be carry only, no fees: (200 - 20) / 100.
Every counter is the count of LANDED units times $2M, so numbers move only in step with the graphic, and the labels
change on landed (completed) states only.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 46 px or more. No real images.

    python3 build/studio/grossnet.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (248, 240, 236), (214, 186, 190)
BG0, BG1 = (66, 18, 38), (22, 6, 14)                  # deep wine: distinct from the indigo, slate, forest and teal covers
GOLD, GOLD_D, MINT, FEE, SKY = (255, 204, 92), (214, 150, 48), (120, 232, 190), (255, 146, 110), (150, 204, 255)
GLASS = (236, 210, 220)
INKD = (34, 10, 20)

U = 2                                                  # $M per unit
PAID, FEES, INV = 50, 5, 45
GROSS = 2 * INV                                        # 90 units = $180M
CAP = PAID                                             # first tier: 50 units of capital back
PROFIT = GROSS - CAP                                   # 40 units = $80M
LP_PROFIT = sum(1 for k in range(PROFIT) if k % 5 != 4)
CARRY = PROFIT - LP_PROFIT
assert (PAID * U, FEES * U, INV * U, GROSS * U) == (100, 10, 90, 180)
assert (LP_PROFIT * U, CARRY * U, (CAP + LP_PROFIT) * U) == (64, 16, 164)
assert f"{(CAP + LP_PROFIT) / PAID:.2f}" == "1.64" and (200 - 20) / 100 == 1.8

X, TW = 124, 736
# the tank: 15 x 6 slots, pitch 40
TX0, TYB, TP, TC = 160, 972, 44, 15
# basins
LX0, LC, BP, BYB = 134, 13, 38, 1364                  # investors: 13 columns
GX0, GC = 676, 4                                      # manager: 4 columns
GATE = (490, 1000)


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def tank_xy(s):
    return TX0 + (s % TC) * TP + TP / 2, TYB - (s // TC) * TP - TP / 2


def lp_xy(k):
    return LX0 + (k % LC) * BP + BP / 2, BYB - (k // LC) * BP - BP / 2


def gp_xy(k):
    return GX0 + (k % GC) * BP + BP / 2, BYB - (k // GC) * BP - BP / 2


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(490, 1000, 40, 490, 1000, 760)
    g.add_color_stop_rgba(0, *rgba((150, 60, 90), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, H, 60):
        c.move_to(0, k); c.line_to(W, k); c.set_source_rgba(1, 1, 1, .018); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["grossnet"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["o18"] = w("L1", "one"); T["o164"] = w("L1", "one", 1); T["two"] = w("L1", "two"); T["h"] = w("L1", "hundred")
    T["l2"] = L["L2"]["a"]; T["paid"] = L["L2"]["a"]; T["fees"] = w("L2", "fees"); T["ten"] = w("L2", "ten")
    T["l3"] = L["L3"]["a"]; T["ninety"] = w("L3", "ninety"); T["double"] = w("L3", "invested"); T["n180"] = w("L3", "eighty")
    T["l4"] = L["L4"]["a"]; T["back"] = w("L4", "back"); T["l4e"] = L["L4"]["b"]
    T["l5"] = L["L5"]["a"]; T["split"] = w("L5", "profit"); T["sixty"] = w("L5", "sixty"); T["carried"] = w("L5", "carry", end=True)
    T["l6"] = L["L6"]["a"]; T["n164"] = w("L6", "sixty"); T["net"] = w("L6", "one"); T["forgets"] = w("L6", "eight"); T["nofees"] = w("L6", "fees")
    T["l7"] = L["L7"]["a"]; T["gross"] = w("L7", "gross"); T["netw"] = w("L7", "net"); T["ask"] = w("L7", "ask")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the unit model: every unit's path is a function of t; counters count LANDED units
    FLY = .55
    units = []                                        # dict(p0, p1, t0, kind, via_gate, born)
    t_in = [max(.05, T["h"] - .15) + .022 * i for i in range(PAID)]
    fee_t = [T["fees"] + (T["ten"] - T["fees"] - FLY + .1) * j / (FEES - 1) for j in range(FEES)]
    dbl_span = max(.8, T["n180"] - T["double"] - FLY + .15)
    dbl_t = [T["double"] + dbl_span * i / (INV - 1) for i in range(INV)]
    tier1 = [T["l4"] + .5 + (T["l4e"] - T["l4"] - .5 - FLY + .2) * k / (CAP - 1) for k in range(CAP)]
    NG = PROFIT // 5
    tier2g = [T["split"] + .2 + (T["carried"] - T["split"] - .4 - FLY) * g / (NG - 1) for g in range(NG)]
    tier2 = [tier2g[k // 5] + .05 * (k % 5) for k in range(PROFIT)]
    fly2 = [FLY + .2 - .05 * (k % 5) for k in range(PROFIT)]          # a group of five lands on one frame
    # tank occupant per slot, release order top first
    rel = {}
    order = list(range(GROSS - 1, -1, -1))           # slot 89 ... 0
    lpk = gpk = 0
    for r, s in enumerate(order):
        if r < CAP:
            rel[s] = (tier1[r], lp_xy(lpk), "cap", FLY); lpk += 1
        else:
            k = r - CAP
            if k % 5 == 4:
                rel[s] = (tier2[k], gp_xy(FEES + gpk), "carry", fly2[k]); gpk += 1
            else:
                rel[s] = (tier2[k], lp_xy(lpk), "lpprofit", fly2[k]); lpk += 1
    assert lpk == CAP + LP_PROFIT and gpk == CARRY

    def fee_state(j, t):
        """the five fee units: in with the $100M, then out to the manager's basin"""
        sl = INV + j
        if t < t_in[sl]:
            return None
        x1, y1 = tank_xy(sl)
        k = ease_out(prog(t, t_in[sl], .35))
        if t < fee_t[j]:
            return x1, lerp(620, y1, k), 36, GOLD, k
        u = prog(t, fee_t[j], FLY)
        gx, gy = gp_xy(j)
        xe = lerp(x1, gx, eio(u)); ye = lerp(y1, gy, u * u) - 160 * math.sin(math.pi * u)
        return xe, ye, lerp(36, 32, u), FEE if u >= 1 else lerp_c(GOLD, FEE, u), 1

    def unit_state(s, t):
        """(x, y, size, colour, alpha) for the unit that sits in tank slot s after the doubling, or None"""
        if s < INV:
            if t < t_in[s]:
                return None
            x1, y1 = tank_xy(s)
            k = ease_out(prog(t, t_in[s], .35))
            pos = (x1, lerp(620, y1, k), 36, GOLD, k)
        else:                                            # a child born in the doubling
            i = s - INV
            if t < dbl_t[i]:
                return None
            px, py = tank_xy(i)
            x1, y1 = tank_xy(s)
            u = eio(prog(t, dbl_t[i], .45))
            pos = (lerp(px, x1, u), lerp(py, y1, u) - 40 * math.sin(math.pi * u), 36, GOLD, 1)
        # the waterfall release
        tr, (bx, by), kind, fl = rel[s]
        if t < tr:
            col_ = s % TC
            return (pos[0], pos[1] + 3 * math.sin(2 * math.pi * t / 2.2 + .45 * col_), pos[2], pos[3], pos[4])
        u = prog(t, tr, fl)
        x0, y0 = pos[0], pos[1]
        col = {"cap": GOLD, "lpprofit": MINT, "carry": SKY}[kind]
        if u < .35:                                      # to the gate
            v = u / .35
            return lerp(x0, GATE[0], eio(v)), lerp(y0, GATE[1], v * v), 36, GOLD, 1
        v = (u - .35) / .65                              # from the gate to the basin
        return lerp(GATE[0], bx, eio(v)), lerp(GATE[1], by, v ** 1.6), lerp(36, 32, v), lerp_c(GOLD, col, v) if v < 1 else col, 1

    def landed(t):
        fees = sum(1 for j in range(FEES) if t >= fee_t[j] + FLY)
        kids = sum(1 for i in range(INV) if t >= dbl_t[i] + .45)
        cap = lpp = car = 0
        for s, (tr, _, kind, fl) in rel.items():
            if t >= tr + fl:
                if kind == "cap": cap += 1
                elif kind == "lpprofit": lpp += 1
                else: car += 1
        return fees, kids, cap, lpp, car

    def lerp_c(a, b, k):
        return tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))

    def shine(x, y, t):
        """a light sweep: across the tank as the $90M is invested, up the investors' basin on their total"""
        k = 0.0
        h0, h1 = T["two"] - .1, max(T["two"] + 1.1, T["o18"] + .3)                       # the hook: a glint runs across the $100M on "two times"
        if h0 <= t <= h1 and y < TYB + 20:
            sx = lerp(TX0 - 80, TX0 + TC * TP + 80, (t - h0) / (h1 - h0))
            k = max(k, .45 * math.exp(-((x - sx) / 50) ** 2))
        a0, a1 = T["l3"] - .2, T["double"] - .1
        if a0 <= t <= a1 and y < TYB + 20:
            sx = lerp(TX0 - 80, TX0 + TC * TP + 80, (t - a0) / (a1 - a0))
            k = max(k, .7 * math.exp(-((x - sx) / 70) ** 2))
        c0, c1 = T["l4e"] - .3, T["split"] + .1                      # the $100M of capital back, lit bottom to top
        if c0 <= t <= c1 and x < GX0 - 20 and y > TYB + 60:
            sy = lerp(BYB + 40, BYB - 5 * BP, (t - c0) / (c1 - c0))
            k = max(k, .6 * math.exp(-((y - sy) / 50) ** 2))
        b0, b1 = T["l6"] - .1, T["forgets"] - .2
        if b0 <= t <= b1 and x < GX0 - 20 and y > TYB + 60:
            sy = lerp(BYB + 40, BYB - 7 * BP - 40, (t - b0) / (b1 - b0))
            k = max(k, .55 * math.exp(-((y - sy) / 40) ** 2))
        return k

    def machine(img, t, alpha=1.0):
        s, c = surface()
        ka = alpha * ease_out(prog(t, 0, .3))
        # tank glass
        open_gate = t >= T["l4"] + .2
        rrect(c, TX0 - 14, TYB - 6 * TP - 14, TX0 + TC * TP + 14, TYB + 14, 22)
        c.set_source_rgba(*rgba((255, 255, 255), .04 * ka)); c.fill()
        c.set_line_width(4); c.set_source_rgba(*rgba(GLASS, .55 * ka))
        x0, x1, y0, y1 = TX0 - 14, TX0 + TC * TP + 14, TYB - 6 * TP - 14, TYB + 14
        c.move_to(x0, y0); c.line_to(x0, y1)
        if open_gate:
            c.line_to(GATE[0] - 26, y1); c.move_to(GATE[0] + 26, y1)
        c.line_to(x1, y1); c.line_to(x1, y0); c.stroke()
        if open_gate:                                    # the gate's lips
            kg = ease_out(prog(t, T["l4"] + .2, .3))
            for sg in (-1, 1):
                c.move_to(GATE[0] + sg * 26, y1); c.line_to(GATE[0] + sg * 14, y1 + 22 * kg)
                c.set_source_rgba(*rgba(GOLD, ka)); c.set_line_width(5); c.stroke()
        # basins (U shapes)
        for bx0, cols in ((LX0, LC), (GX0, GC)):
            c.move_to(bx0 - 10, BYB - 7 * BP - 10); c.line_to(bx0 - 10, BYB + 10); c.line_to(bx0 + cols * BP + 10, BYB + 10)
            c.line_to(bx0 + cols * BP + 10, BYB - 7 * BP - 10)
            c.set_source_rgba(*rgba(GLASS, .5 * ka)); c.set_line_width(4); c.stroke()
        # the splitter: appears for tier 2
        ks = ease_out(prog(t, T["split"] - .2, .3)) * (1 - prog(t, T["l7"] - .3, .3))
        if ks > 0:
            gx, gy = GATE[0], GATE[1] + 50
            c.move_to(gx, gy - 18); c.line_to(gx - 60, gy + 30); c.move_to(gx, gy - 18); c.line_to(gx + 60, gy + 30)
            c.set_source_rgba(*rgba(GOLD, ks * alpha)); c.set_line_width(6); c.stroke()
        # units
        for sl in list(range(-FEES, 0)) + list(range(GROSS)):
            st = fee_state(sl + FEES, t) if sl < 0 else unit_state(sl, t)
            if not st:
                continue
            x, y, sz, col, a = st
            if a <= 0:
                continue
            col = lerp_c(col, (255, 250, 235), shine(x, y, t))
            rrect(c, x - sz / 2, y - sz / 2, x + sz / 2, y + sz / 2, 7)
            gr = cairo.LinearGradient(0, y - sz / 2, 0, y + sz / 2)
            gr.add_color_stop_rgba(0, *rgba(col, a * alpha)); gr.add_color_stop_rgba(1, *rgba(lerp_c(col, (60, 20, 30), .35), a * alpha))
            c.set_source(gr); c.fill()
        img[:] = over(img, s)
        if ks > 0:
            text(img, "80%", "headline", 54, MINT, GATE[0] - 120, GATE[1] + 10, ks * alpha, anchor="r", shadow="dark")
            text(img, "20%", "headline", 54, SKY, GATE[0] + 120, GATE[1] + 10, ks * alpha, shadow="dark")
        kp = ease_out(prog(t, T["l7"] - .1, .35)) * alpha        # the payoff: gross is the tank, net is the investors' basin
        if kp > 0:
            kg = ease_out(prog(t, T["gross"] - .1, .25)) * alpha
            kn = ease_out(prog(t, T["netw"] - .1, .25)) * alpha
            s2, c2 = surface()
            for sl in range(GROSS):
                x, y = tank_xy(sl)
                rrect(c2, x - 17, y - 17, x + 17, y + 17, 7)
                c2.set_source_rgba(*rgba(GOLD, .3 * kp)); c2.set_line_width(2); c2.stroke()
            rrect(c2, TX0 - 22, TYB - 6 * TP - 22, TX0 + TC * TP + 22, TYB + 22, 26)
            c2.set_source_rgba(*rgba(IVORY, .9 * kg * (1 - .6 * kn))); c2.set_line_width(5); c2.stroke()
            rrect(c2, LX0 - 18, BYB - 7 * BP - 18, LX0 + LC * BP + 18, BYB + 18, 16)
            c2.set_source_rgba(*rgba(GOLD, .9 * kn)); c2.set_line_width(6); c2.stroke()
            img[:] = over(img, s2)
            text(img, "GROSS: $180M on $90M", "display", 56, IVORY, 490, TYB - 3 * TP - 46, kg, anchor="c", shadow="dark")
            text(img, "NET: $164M", "display", 68, GOLD, LX0, BYB - 7 * BP - 100, kn, shadow="dark")
        # the trap, worked inside the empty tank
        kt = ease_out(prog(t, T["forgets"] - .1, .3)) * (1 - prog(t, T["l7"] - .3, .2)) * alpha
        if kt > 0:
            s3, c3 = surface()
            rrect(c3, TX0 - 20, 702, TX0 + TC * TP + 20, TYB + 20, 24)
            c3.set_source_rgba(*rgba((40, 12, 24), .96 * kt)); c3.fill_preserve()
            c3.set_source_rgba(*rgba(FEE, kt)); c3.set_line_width(4); c3.stroke()
            img[:] = over(img, s3)
            y0 = 712
            text(img, "Carry only, no mgmt fee:", "headline", 52, FEE, 490, y0, kt, anchor="c", shadow="dark")
            text(img, "$100M x 2 = $200M", "display", 60, IVORY, 490, y0 + 62, kt * ease_out(prog(t, T["forgets"] + .3, .3)), anchor="c", shadow="dark")
            text(img, "- $20M carry = $180M", "display", 58, IVORY, 490, y0 + 130, kt * ease_out(prog(t, T["forgets"] + .9, .3)), anchor="c", shadow="dark")
            text(img, "= 1.8x", "display", 60, FEE, 490, y0 + 198, kt * ease_out(prog(t, T["forgets"] + 1.5, .3)), anchor="c", shadow="dark")
        kb = ease_out(prog(t, T["paid"] + .2, .3)) * (1 - prog(t, T["l4"] - .2, .25)) * alpha
        if kb > 0:
            text(img, "1 block = $2M", "headline", 46, GREY, TX0 - 10, TYB + 34, kb, shadow="dark")
        kl = ease_out(prog(t, T["fees"] - .2, .3)) * alpha
        text(img, "INVESTORS (LPs)", "headline", 46, IVORY, LX0 - 10, BYB + 20, kl, shadow="dark")
        text(img, "MANAGER (GP)", "headline", 46, IVORY, 846, BYB + 20, kl, anchor="r", shadow="dark")

    def pills(img, t, yb, a, resolved, ph=120):
        for i, lab in enumerate(("1.8x", "1.64x")):
            x0 = 124 + i * 340
            kk = T["o18"] if i == 0 else T["o164"]
            pul = 0 if resolved else math.sin(math.pi * min(1, prog(t, kk - .1, .8)))
            pin = ease_out(prog(t, .6 + .4 * i, .3)) if not resolved else 1.0
            win = resolved and i == 1
            y0 = yb + 40 * (1 - pin)
            sub, cc = surface()
            rrect(cc, x0, y0, x0 + 320, y0 + ph, 34)
            cc.set_source_rgba(*rgba(GOLD if win else ((90, 34, 56) if pul < .01 else (130, 56, 84)), .96 * a * pin)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(FEE if i == 0 else GOLD, (.6 + .4 * pul) * a * pin)); cc.set_line_width(4 + 3 * pul); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 84 if ph >= 120 else 76, INKD if win else IVORY, x0 + 160, y0 + (12 if ph >= 120 else 10), a * pin, anchor="c")
            if resolved:
                tag = "NO MGMT FEE" if i == 0 else "NET"
                kt = ease_out(prog(t, T["forgets"] - .1 if i == 0 else T["net"] - .1, .15))
                if i == 0:                                   # left-aligned inside the safe edge (x >= 124)
                    text(img, tag, "headline", 50, FEE, x0 + 4, y0 + 126, a * kt, shadow="dark")
                else:
                    text(img, tag, "headline", 58, GOLD, x0 + 160, y0 + 124, a * kt, anchor="c", shadow="dark")
            if resolved and i == 0:                      # struck through once it is answered
                kx = ease_out(prog(t, T["nofees"] - .1, .3))
                sub, cc = surface()
                cc.move_to(x0 + 36, y0 + 60); cc.line_to(x0 + 36 + 248 * kx, y0 + 60)
                cc.set_source_rgba(*rgba(FEE, a * kx)); cc.set_line_width(7); cc.stroke()
                img[:] = over(img, sub)

    def board(img, t):
        """the scoreboard under the header: counts landed units only"""
        fees, kids, cap, lpp, car = landed(t)
        if t < T["l2"] - .1:
            return
        if t < T["l3"] - .1:                             # paid in and fees
            a = ease_out(prog(t, T["l2"] - .1, .25)) * (1 - prog(t, T["l3"] - .3, .2))
            text(img, "PAID IN", "headline", 48, GREY, X, 488, a * ease_out(prog(t, T["paid"] - .1, .25)), shadow="dark")
            text(img, f"${PAID * U}M", "display", 88, IVORY, X, 540, a * ease_out(prog(t, T["paid"] - .1, .25)), shadow="dark")
            kf = ease_out(prog(t, T["fees"] - .1, .25))
            text(img, "FEES", "headline", 48, GREY, 820, 488, a * kf, anchor="r", shadow="dark")
            text(img, f"${fees * U}M", "display", 88, FEE, 820, 540, a * kf, anchor="r", shadow="dark")
        elif t < T["l4"] - .1:                           # invested and doubled
            a = ease_out(prog(t, T["l3"] - .1, .25)) * (1 - prog(t, T["l4"] - .3, .2))
            v = (INV + kids) * U
            text(img, "IN THE DEALS", "headline", 48, GREY, X, 488, a, shadow="dark")
            text(img, f"${v}M", "display", 88, GOLD, X, 540, a, shadow="dark")
            if kids == INV:
                text(img, "= 2.0x gross", "display", 60, GOLD, 820, 628, a * ease_out(prog(t, dbl_t[-1] + .45, .25)), anchor="r", shadow="dark")
        elif t < T["forgets"] - .2:                      # the waterfall
            a = ease_out(prog(t, T["l4"] - .1, .25)) * (1 - prog(t, T["forgets"] - .4, .2))
            text(img, "INVESTORS", "headline", 48, GREY, X, 488, a, shadow="dark")
            if t < T["split"] - .1:
                text(img, f"${cap * U}M", "display", 88, GOLD, X, 540, a, shadow="dark")
            else:
                wc = text(img, f"${cap * U}M", "display", 60, GOLD, X, 560, a, shadow="dark")
                text(img, f" + ${lpp * U}M", "display", 60, MINT, X + wc, 560, a, shadow="dark")
            text(img, "GP CARRY", "headline", 48, GREY, 820, 488, a * ease_out(prog(t, T["split"] - .1, .25)), anchor="r", shadow="dark")
            text(img, f"${car * U}M", "display", 80, SKY, 820, 546, a * ease_out(prog(t, T["split"] - .1, .25)), anchor="r", shadow="dark")
            text(img, f"+ ${FEES * U}M fees", "headline", 56, FEE, 820, 636, a * ease_out(prog(t, T["split"] - .1, .25)), anchor="r", shadow="dark")
        elif t < T["l7"] - .1:
            a = ease_out(prog(t, T["forgets"] - .3, .25)) * (1 - prog(t, T["l7"] - .3, .2))
            pills(img, t, 486, a, True)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        def two(l1, c1, l2, c2, a, s1=96, s2=96):
            text(img, l1, "display", FF(l1, s1), c1, X, 250, a, shadow="dark")
            text(img, l2, "display", FF(l2, s2), c2, X, 362, a, shadow="dark")
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "PE FUND  |  HYPOTHETICAL", "headline", 48, MINT, X, 244, a, shadow="dark")
            text(img, "$100M in. Deals: 2.0x.", "display", FF("$100M in. Deals: 2.0x.", 92), IVORY, X, 298, a, shadow="dark")
            text(img, "Fees 2% x 5 yrs, carry 20%", "headline", min(56, fit("Fees 2% x 5 yrs, carry 20%", "headline", 56, TW)), MINT, X, 400, a * ease_out(prog(t, .4, .3)), shadow="dark")
            text(img, "You get back?", "display", 80, GOLD, X, 468, a * ease_out(prog(t, .7, .3)), shadow="dark")
            pills(img, t, 566, a, False, 108)
        elif t < T["l3"] - .1:
            two("Fees come out first:", IVORY, "2% a year x 5 years", FEE, seg(T["l2"], T["l3"]))
        elif t < T["l4"] - .1:
            two("$90M invested,", IVORY, "the deals double it.", GOLD, seg(T["l3"], T["l4"]))
        elif t < T["l5"] - .1:
            two("Step 1: $100M back,", IVORY, "fees included.", GOLD, seg(T["l4"], T["l5"]))
        elif t < T["l6"] - .1:
            two("Step 2: $80M profit", IVORY, "splits 80 / 20.", MINT, seg(T["l5"], T["l6"]))
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            text(img, "$164M on $100M:", "display", FF("$164M on $100M:", 96), IVORY, X, 250, a, shadow="dark")
            text(img, "1.64x net", "display", 110, GOLD, X, 358, a * ease_out(prog(t, T["l6"] + .3, .25)), shadow="dark")
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            kg = a * ease_out(prog(t, T["gross"] - .1, .2)); kn = a * ease_out(prog(t, T["netw"] - .1, .2))
            text(img, "Gross: 2.0x", "display", 92, IVORY, X, 250, kg, shadow="dark")
            text(img, "$180M / $90M invested", "headline", 54, GREY, X, 356, kg, shadow="dark")
            text(img, "Net: 1.64x", "display", 92, GOLD, X, 430, kn, shadow="dark")
            text(img, "$164M / $100M paid in", "headline", 54, GREY, X, 536, kn, shadow="dark")
            ka = a * ease_out(prog(t, T["ask"] - .1, .2))
            text(img, "Interview: ask which one.", "display", min(64, fit("Interview: ask which one.", "display", 64, TW)), MINT, X, 606, ka, shadow="dark")

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(84, fit("Send this to a friend", "display", 84, TW)), IVORY, X, 250, ac, shadow="dark")
        text(img, "with a superday", "display", 84, GOLD, X, 342, ac, shadow="dark")
        text(img, "coming up.", "display", 84, GOLD, X, 434, ac, shadow="dark")
        text(img, "2.0x gross, 1.64x net", "display", min(72, fit("2.0x gross, 1.64x net", "display", 68, TW)), IVORY, X + 40 * (1 - ease_out(prog(t, T["cta"] + .4, .4))), 532, ac * ease_out(prog(t, T["cta"] + .4, .4)), shadow="dark")
        text(img, "Hypothetical; 5 fee years, no hurdle.", "headline", min(48, fit("Hypothetical; 5 fee years, no hurdle.", "headline", 48, TW)), GREY, X, 614, ac * ease_out(prog(t, T["cta"] + .8, .3)), shadow="dark")

    GL = np.zeros((H + 400, W + 400), np.float32)                     # a soft light that drifts slowly behind the machine
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 22

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.1)), int(200 + 120 * math.cos(t / 3.7))
        img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.5, .35, 1.0], np.float32), 0, 255).astype(np.uint8)
        machine(img, t)
        header(img, t)
        board(img, t)
        cta(img, t)
        z = 1.0                                      # no push-in: it nudged edge text past x 120 / 860
        Mx = cv2.getRotationMatrix2D((490, 960), 0, z)
        return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()},
                last_landing=round(max(tier2) + FLY, 2))
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"gn_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["o18"], "type", .3), (T["o164"], "type", .3), (T["paid"], "settle", .35)]
    events += [(fee_t[j] + FLY, "clink", .2) for j in range(FEES)]
    events += [(T["double"], "glow", .4), (dbl_t[-1] + .45, "lock", .4)]
    events += [(T["l4"] + .2, "slide", .35)] + [(tier1[k] + FLY, "clink", .1) for k in range(0, CAP, 5)]
    events += [(T["split"], "lock", .35)] + [(tier2[k] + FLY, "clink", .14) for k in range(PROFIT) if k % 5 == 4]
    events += [(T["net"], "stamp", .4), (T["forgets"] + .2, "paper", .3), (T["cta"], "settle", .35)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                           stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(draw(i / FPS).tobytes())
    enc.stdin.close(); enc.wait()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["l6"] - .5, T["l6"]))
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
    meta.update(final=str(final), checks={k_: (v["ok"], v["detail"][:200]) for k_, v in res.items()})
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
