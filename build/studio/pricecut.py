"""A 10% price cut and the volume it takes to keep profit (1 Jan 2027 slot B, built 31 Dec 21:49 ET run; Gazette
constitution v1.0; pillar D, consulting case). People hook: `rejection` (docs/production/reel-hooks.md rotation: the log's
last five rows used clock, goldman and night; first use, so the drawing as it is). 3D throughout (3d-standard.md).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Price cut vs volume: price $80, variable cost $60, so $20 of margin; a 10% cut is $8, all of it out of the margin,
   which falls to $12; to keep the same profit you need 20 / 12 = 1.67 times the units: +67%, not +10%. A classic
   profitability-case question in consulting interviews, binary numeric, and the WHY is one image: 10% off the price
   is two of the five margin chips. 48.
2. Breakeven units: already in the reserve (studio-breakeven). 30.
3. Pre-money vs post-money: used 7 Dec (within 60 days). 27.
4. Market sizing by population: weak on accuracy (needs sourced figures) and weak on a binary question. 31.
5. Operating leverage (a 10% sales drop and EBIT): good, but needs fixed costs on screen and more numbers. Kept. 39.
Pillar: slot B went F (31 Dec rate match), A (30 Dec synergy risk); D is allowed. Complement to slot A (working capital
peg, a deal mechanic) from the other side of the interview table: the case round.
Share reason: "just sell 10% more" is the instinct of most people in a case; the chips show in one second why it is wrong.
Creative distance (repetition register, last ten rows): no price column of bars, rack, coins, sand slots, risk columns,
board, frame, pit, tower or grid. Hero: each UNIT as a standing column: a copper cost block with five gold chips of $4 on
top. Signature: the price cut lifts the top two chips off EVERY column at once and they fly away; then eight new columns
rise, each carrying only three chips, until the gold is back to $240. Palette: dark forest-green room, copper, gold, coral cut,
mint answer.

MODEL (hypothetical, locked; fixed costs and variable cost per unit unchanged; profit before fixed costs = contribution):
   margin = 80 - 60 = 20 = 5 chips of 4;  after a 10% cut: 80 - 8 - 60 = 12 = 3 chips.
   12 units x 20 = 240;  12 x 12 = 144;  +10% volume: 13.2 x 12 = 158.4 (shown $158);  240 / 12 = 20 units: +8 = +66.7%.
   The resting gold chips x $4 equal the shown total at every completed state; labels change only on completed states.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/pricecut.py [--stills '{"name": t}'] [--audit] [--picture]
"""
import argparse, json, math, os, subprocess, sys

import cv2
import numpy as np

import cut as C

sys.path.append(str(C.BUILD))
import hooks
from studio3d import film3d as S3
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (240, 244, 238), (176, 196, 178)
GOLD, CORAL, MINT = (255, 196, 76), (255, 111, 97), (139, 224, 188)
COPPER, TEAL = (214, 128, 84), (110, 170, 120)
SOFT = (216, 230, 218)
INKD = (10, 18, 18)

PRICE, COST, CHIP = 80, 60, 4
M0, M1 = PRICE - COST, PRICE * 9 // 10 - COST
N0 = 12
N1 = N0 * M0 // M1
assert (M0, M1, N1) == (20, 12, 20) and N0 * M0 == 240 and N0 * M1 == 144 and round(N0 * 1.1 * M1) == 158

X, TW = 124, 736
BASE = 1380                                              # floor line
PITCH, CWID, RPPD = 37, 30, 6.0                          # the row: column pitch, width, px per dollar
HX, HWID, HPPD = 320, 210, 9.0                           # the hero unit (L2)

AUDIT = []


def text(img, s, role, size, color, x, y, alpha=1.0, anchor="l", shadow="dark", t=None):
    w = C.text(img, s, role, size, color, x, y, alpha, anchor=anchor, shadow=shadow)
    if AUDIT is not None and alpha > .05 and s:
        x0 = x - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        AUDIT.append((t, s, round(x0), round(x0 + w), round(y), round(y + size), size))
    return w


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def lerp_c(a, b, k):
    k = min(1, max(0, k))
    return tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def rowx(i):
    return X + 15 + PITCH * i


def render(stills=None, audit=False, picture=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["pricecut"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    HOOK = hooks.Hook("rejection")
    HK = HOOK.start(tl)
    T = {}
    T["cut1"] = w("L1", "cut"); T["price1"] = w("L1", "price"); T["vol1"] = w("L1", "volume"); T["prof1"] = w("L1", "profit")
    T["q10"] = w("L1", "ten", 1); T["q67"] = w("L1", "sixty")
    T["l2"] = L["L2"]["a"]; T["eighty"] = w("L2", "eighty"); T["sixty2"] = w("L2", "sixty"); T["twenty2"] = w("L2", "twenty")
    T["five2"] = w("L2", "five"); T["four2"] = w("L2", "four")
    T["l3"] = L["L3"]["a"]; T["twelve3"] = w("L3", "twelve"); T["forty3"] = w("L3", "forty", 0, True); T["fixed3"] = w("L3", "fixed")
    T["l4"] = L["L4"]["a"]; T["ten4"] = w("L4", "ten"); T["eight4"] = w("L4", "eight"); T["margin4"] = w("L4", "margin")
    T["two4"] = w("L4", "two"); T["every4"] = w("L4", "every")
    T["l5"] = L["L5"]["a"]; T["one5"] = w("L5", "one"); T["four5"] = w("L5", "four", 0, True); T["ten5"] = w("L5", "ten")
    T["thirteen"] = w("L5", "thirteen"); T["fifty5"] = w("L5", "eight", 0, True); T["trap"] = w("L5", "trap")
    T["l6"] = L["L6"]["a"]; T["twenty6"] = w("L6", "twenty"); T["eight6"] = w("L6", "eight"); T["ans"] = w("L6", "sixty")
    T["l7"] = L["L7"]["a"]; T["fixed7"] = w("L7", "fixed"); T["margin7"] = w("L7", "new"); T["old7"] = w("L7", "equals")
    T["new7"] = w("L7", "new", 1); T["onlym"] = w("L7", "margin"); T["oldv"] = w("L7", "old", 0); T["oldm"] = w("L7", "old", 1)
    T["cta"] = L["L8"]["a"] - .15

    # ---------------- the state model
    COSTIN = (T["l2"] + .05, T["l2"] + .75)              # the hero's copper cost block rises (its $60 was given in L1)
    CHIPS = (T["twenty2"] - .05, T["four2"] + .1)        # its five gold chips drop on, one by one
    ROW = (T["twelve3"] - .05, T["forty3"] + .1)         # the hero shrinks into unit 1; eleven more rise
    SLICE = T["ten4"] - .05                              # the top 10% of every price outlined in coral
    CORALC = T["eight4"] - .05                           # the top two chips of every unit turn coral
    FLY = (T["two4"] - .05, T["every4"] + .35)           # and fly off, left to right
    GH = (T["thirteen"] - .1, T["fifty5"] + .05)         # the +10% counterfactual: 1.2 ghost units, own total
    GE = T["l6"] - .05                                   # ghost leaves
    ADD = (T["l6"] + .3, T["twenty6"] + .35)             # eight new units rise, three chips each, the last one on "twenty"
    OUTL = (HK - .05, ROW[0] + .3)                   # a glass outline of one unit's $80 price, filled by cost and chips
    KEYS_OUT = min(T["ans"] + 1.6, T["l7"] - .25)

    assert HK < OUTL[0] + .1 < COSTIN[0] < COSTIN[1] < CHIPS[0] < CHIPS[1] < ROW[0] < ROW[1] < T["l4"] < SLICE < CORALC < FLY[0] < FLY[1] \
        < T["l5"] < GH[0] < GH[1] < T["trap"] < GE < ADD[0] < ADD[1] < T["ans"] < T["l7"], T

    def chip_in(t, j):                                   # hero chip j's arrival, 0..1
        return eio(prog(t, CHIPS[0] + (CHIPS[1] - CHIPS[0] - .3) * j / 4, .3))

    def col_in(t, i):                                    # units 1..11 rising in L3
        return eio(prog(t, ROW[0] + .25 + (ROW[1] - ROW[0] - .6) * (i - 1) / 10, .35))

    def fly(t, i):                                       # unit i's top two chips leaving
        return eio(prog(t, FLY[0] + (FLY[1] - FLY[0] - .5) * i / (N0 - 1), .5))

    def add_in(t, i):                                    # new unit i (12..19)
        return eio(prog(t, ADD[0] + (ADD[1] - ADD[0] - .35) * (i - N0) / (N1 - N0 - 1), .35))

    def added(t):                                        # new units fully landed
        return sum(1 for i in range(N0, N1) if add_in(t, i) >= 1)

    def shown(t):                                        # the completed profit before fixed costs, $
        if t < ROW[1]:
            return None
        if t < FLY[1]:
            return 240
        if GH[1] <= t < GE + .35:
            return 158                                   # the +10% case, shown and labelled as such
        if t < ADD[0]:
            return 144
        return 144 + 12 * added(t)

    def units(t):
        if t < ROW[1]:
            return 1
        if t < ADD[0]:
            return N0
        return N0 + added(t)

    def columns(t):
        """Every unit: dict(x, ppd, wid, d, a, z, chips=[(y_off_from_cost_top, colour, alpha, dx, dy, dz, turn)])."""
        out = []
        km = eio(prog(t, ROW[0], .6))                    # hero -> unit 0
        for i in range(N1):
            if i == 0:
                if t < COSTIN[0]:
                    continue
                kc = eio(prog(t, COSTIN[0], COSTIN[1] - COSTIN[0]))
                x, ppd, wid = lerp(HX, rowx(0), km), lerp(HPPD, RPPD, km), lerp(HWID, CWID, km)
                a, rise = min(1, kc * 1.6), 1 - kc
            elif i < N0:
                k = col_in(t, i)
                if k <= 0:
                    continue
                x, ppd, wid, a, rise = rowx(i), RPPD, CWID, min(1, k * 1.6), 1 - k
            else:
                k = add_in(t, i)
                if k <= 0:
                    continue
                x, ppd, wid, a, rise = rowx(i), RPPD, CWID, min(1, k * 1.6), 1 - k
            chips = []
            nch = 5 if i < N0 else 3
            for j in range(nch):
                if i == 0 and t < ROW[0]:
                    kj = chip_in(t, j)
                    if kj <= 0:
                        continue
                    chips.append((j, GOLD, min(1, kj * 2), 0, -120 * (1 - kj), 80 * (1 - kj), 0))
                    continue
                col, al, dx, dy, dz, tr = GOLD, 1.0, 0, 0, 0, 0
                if i < N0 and j >= 3 and t >= CORALC:
                    col = lerp_c(GOLD, CORAL, prog(t, CORALC + .02 * i, .3))
                    kf = fly(t, i)
                    if kf >= 1:
                        continue
                    lift = 18 * eio(prog(t, CORALC, .4))
                    dx = (560 + 14 * (11 - i)) * kf + 40 * (j - 3) * kf; dy = -lift - 40 * kf - 50 * math.sin(math.pi * kf); dz = 360 * math.sin(math.pi * kf) + 200 * kf
                    tr = 2.4 * kf * (1 if j == 3 else -1); al = 1 - prog(kf, .6, .4)
                chips.append((j, col, al, dx, dy, dz, tr))
            out.append(dict(i=i, x=x, ppd=ppd, wid=wid, a=a, rise=rise, chips=chips))
        return out

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    # ---------------- solids
    def unit(c, u, t):
        x, ppd, wid, a = u["x"], u["ppd"], u["wid"], u["a"]
        hc = COST * ppd
        hq = CHIP * ppd
        sink = 260 * u["rise"]
        dep = wid * 1.4 + 20
        i = u["i"]
        gv = bump(t, T["margin7"], 1.1) if True else 0          # "new volume": every unit of the 20
        go = bump(t, T["oldv"], 1.1) if i < N0 else 0           # "old volume": the first 12
        hop = 22 * max(gv, go)
        with c.at(0, sink - hop, 40 * u["rise"] + 30 * max(gv, go)):
            c.box(x, BASE - hc / 2, wid, hc - 2, lerp_c(COPPER, MINT, .5 * gv) if gv > go else lerp_c(COPPER, GOLD, .4 * go), d=dep,
                  r=min(8, wid * .18), mt="satin", a=a, em=.15 * max(gv, go))
            for (j, col, al, dx, dy, dz, tr) in u["chips"]:
                y = BASE - hc - hq * (j + .5)
                with c.at(x + dx, y + dy, dz, turn=tr, sc=1 + 1.0 * math.sin(math.pi * min(1, abs(dx) / 600)) if dx > 0 and col != GOLD else 1):
                    c.box(0, 0, wid + 6, hq - max(3, ppd * 1.1), col, d=dep + 6, r=min(5, hq * .25), mt="metal", a=a * al,
                          em=.25 if col != GOLD else .3 * max(bump(t, T["one5"], 1.2), bump(t, T["eight6"], 1.0), bump(t, T["new7"], 1.1), bump(t, T["onlym"], 1.2)))

    def solids(c, t):
        cols = columns(t)
        for u in cols:
            unit(c, u, t)
        ko = ease_out(prog(t, OUTL[0], .4)) * (1 - prog(t, OUTL[1] - .3, .3))
        if ko > 0:                                       # the price, $80, as an empty glass unit waiting to be filled
            hp = PRICE * HPPD
            c.box(HX, BASE - hp / 2, HWID + 8, hp, TEAL, d=HWID * 1.4 + 26, r=10, mt="glass", a=.16 * ko, ns=1)
            c.frame(HX, BASE - hp / 2, HWID + 14, hp + 6, IVORY, lw=3, d=8, r=10, z=6, a=.7 * ko, em=.4 + .4 * bump(t, T["eighty"], .9))
        if t >= OUTL[0]:                                 # a low plinth under the row
            kp = eio(prog(t, OUTL[0], .5))
            c.box((X + 860) / 2, BASE + 18, 860 - X + 20, 34, (26, 52, 34), d=120, r=8, z=20, a=kp)
        # the 10% slice: a coral frame round the top $8 of every unit's price
        ks = ease_out(prog(t, SLICE, .3)) * (1 - prog(t, FLY[0] + .2, .4))
        if ks > 0:
            ytop = BASE - PRICE * RPPD
            for i in range(N0):
                c.frame(rowx(i), ytop + 4 * RPPD, CWID + 8, 8 * RPPD + 6, CORAL, lw=3, d=6, r=3, z=4, a=ks, em=.8)
        # the +10% counterfactual: one more unit and a fifth of another, in coral glass, three chips each
        kg = ease_out(prog(t, GH[0], .4)) * (1 - ease_out(prog(t, GE, .35)))
        if kg > 0:
            for i, frac in ((N0, 1.0), (N0 + 1, .2)):
                wd = CWID * frac
                xc = rowx(i) - CWID / 2 + wd / 2
                up = 80 * (1 - kg)
                c.box(xc, BASE - COST * RPPD / 2 + up, wd, COST * RPPD - 2, CORAL, d=CWID * 1.4 + 20, r=3, mt="glass", a=.55 * kg, em=.35)
                c.frame(xc, BASE - PRICE * 9 / 10 * RPPD / 2 + up, wd + 6, PRICE * 9 / 10 * RPPD + 4, CORAL, lw=3.5, d=6, r=4, z=6, a=kg, em=.9)
                for j in range(3):
                    c.box(xc, BASE - COST * RPPD - CHIP * RPPD * (j + .5) + up, wd, CHIP * RPPD - 4, CORAL, d=CWID * 1.4 + 20, r=3,
                          mt="glass", a=.8 * kg, em=.5)
        # empty places for the eight new units (L6)
        ke = ease_out(prog(t, T["l6"] - .1, .4)) * (1 - prog(t, ADD[1] + .2, .4))
        if ke > 0:
            for i in range(N0, N1):
                if add_in(t, i) > .05:
                    continue
                c.frame(rowx(i), BASE - 12 * RPPD * 0 - 8, CWID + 4, 10, MINT, lw=2.5, d=CWID * 1.4 + 20, r=3, z=2, a=.8 * ke, em=.6)
        slice1(c, t); keys3(c, t)

    def slice1(c, t):                                    # L1: the cut, a coral slice on top of the empty $80 unit
        k = ease_out(prog(t, T["cut1"] - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if k > 0:
            hp = PRICE * HPPD
            c.box(HX, BASE - hp + 4 * HPPD, HWID + 10, 8 * HPPD, CORAL, d=HWID * 1.4 + 28, r=8, mt="glass", a=.45 * k, em=.3, z=4)
            c.frame(HX, BASE - hp + 4 * HPPD, HWID + 16, 8 * HPPD + 4, CORAL, lw=4, d=8, r=8, z=10, a=k, em=.8 + .4 * bump(t, T["q10"], .9))

    def board(c, t):                                     # unused since round 3
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a > 0:
            up = 60 * (1 - a)
            c.box((X + 856) / 2, 985 + up, 864 - X, 640, (22, 44, 30), d=46, r=26, z=-4, a=a)
            c.frame((X + 856) / 2, 985 + up, 864 - X, 640, TEAL, lw=5, d=12, r=26, z=3, a=a, em=.35)
            for j in range(3):
                c.rod((X + 24, 668 + 140 * (j + 1) + 3 + up, 0), (832, 668 + 140 * (j + 1) + 3 + up, 0), 1.3, TEAL, a=.6 * a)

    def keys3(c, t):                                     # the two answers: solid keys, neutral until the verdict
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, KEYS_OUT, .35))
        if a <= 0:
            return
        yb, ph = 372, 84
        ktr = ease_out(prog(t, T["trap"], .3))
        kok = ease_out(prog(t, T["ans"], .3))
        for i in range(2):
            cx = X + i * 380 + 165; cy = yb + ph / 2
            pul = 0 if t >= T["trap"] else bump(t, (T["q10"], T["q67"])[i], 1.0)
            fillc = lerp_c((26, 50, 34), CORAL, ktr * .35) if i == 0 else lerp_c((26, 50, 34), MINT, kok)
            edge = lerp_c(IVORY, CORAL, ktr) if i == 0 else lerp_c(IVORY, MINT, kok)
            c.box(cx, cy, 330, ph, fillc, d=52, r=34, z=-2, a=a, em=.12 * (kok if i else 0))
            c.frame(cx, cy, 330, ph, edge, lw=5 + 3 * pul, d=14, r=36, z=2, a=a, em=.3 + .5 * pul)
            if i == 0 and ktr > 0:
                c.wire([(cx - 109, cy), (cx - 109 + 218 * ktr, cy)], 4, CORAL, a, z=12, em=.6)
            if i == 1 and kok > .3:
                c.wire([(cx + 99, cy), (cx + 111, cy + 13), (cx + 133, cy - 14)], 4.5, INKD, a, z=8)

    # ---------------- flat text
    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, KEYS_OUT, .35))
        if a <= 0:
            return
        kok = t >= T["ans"]
        for i, lab in enumerate(("+10%", "+67%")):
            win = i == 1 and kok
            text(img, lab, "display", 62, INKD if win else IVORY, X + i * 380 + 165 - (18 if win else 0), 372 + 6, a, anchor="c",
                 shadow=None if win else "dark", t=t)

    def givens(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a <= 0:
            return
        lx = HX + HWID / 2 + 40
        ytop = BASE - PRICE * HPPD
        rows = (("Price $80", IVORY, ytop - 70, 60, T["price1"]), ("Cut 10%", CORAL, ytop + 8, 60, T["cut1"] + .3),
                ("= $8 a unit", CORAL, ytop + 76, 56, T["vol1"]), ("Cost $60", COPPER, BASE - COST * HPPD / 2 - 30, 60, T["vol1"] + .6),
                ("Fixed costs:", SOFT, BASE - 190, 52, T["prof1"]), ("unchanged", SOFT, BASE - 130, 52, T["prof1"]))
        for (s_, col, y, sz, at) in rows:
            kk = a * ease_out(prog(t, at - .1, .25))
            text(img, s_, "display", fit(s_, "display", sz, 860 - lx), col, lx, y, kk, t=t)

    def hero_labels(img, t):                             # L2: what one unit is made of
        a = 1 - ease_out(prog(t, ROW[0], .3))
        if a <= 0 or t < OUTL[0]:
            return
        lx = HX + HWID / 2 + 40
        ytop = BASE - PRICE * HPPD
        kp = a * ease_out(prog(t, T["l2"] - .1, .25))
        text(img, "Price $80", "display", 60, IVORY, lx, ytop - 70, kp, t=t)
        kc = a * ease_out(prog(t, T["l2"] - .1, .25))
        text(img, "Cost $60", "display", 60, COPPER, lx, BASE - COST * HPPD / 2 - 30, kc, t=t)
        km = a * ease_out(prog(t, T["twenty2"] - .05, .25))
        text(img, "Margin $20", "display", 60, GOLD, lx, BASE - COST * HPPD - 10 * HPPD - 44, km, t=t)
        kq = a * ease_out(prog(t, T["four2"] - .1, .25))
        text(img, "5 chips of $4", "display", 54, SOFT, lx, BASE - COST * HPPD - 10 * HPPD + 24, kq, t=t)

    def labels(img, t):
        v = shown(t)
        fade = 1 - ease_out(prog(t, T["cta"] - .2, .2))
        if v is not None:
            ka = ease_out(prog(t, ROW[1] - .1, .25)) * fade
            ghost = GH[1] <= t < GE + .35
            pk = 1 + .12 * max(bump(t, FLY[1], .6), bump(t, GH[1], .6), bump(t, ADD[1], .6))
            col = CORAL if ghost else MINT if t >= ADD[1] else GOLD
            nm = "Profit, +10% volume" if ghost else "Profit before fixed costs"
            text(img, nm, "display", 52, CORAL if ghost else SOFT, X, 708, ka, t=t)
            text(img, "$158.40" if ghost else f"${v}", "display", int(84 * pk), col, X, 772 - 8 * (pk - 1), ka, t=t)
            n = units(t)
            per = 20 if t < FLY[1] else 12
            s_ = "13.2 x $12" if ghost else f"{n} x ${per}"
            text(img, s_, "display", 60, col, 806, 786, ka, anchor="r", t=t)
        kg = ease_out(prog(t, GH[0] + .3, .3)) * (1 - ease_out(prog(t, GE, .3)))
        if kg > 0:
            text(img, "+1.2", "display", 60, CORAL, 656, 1060, kg, t=t); text(img, "units", "display", 56, CORAL, 656, 1130, kg, t=t)
        for (a0, s_, col_) in ((T["margin7"] - .1, "New volume: 20 units", MINT), (T["oldv"] - .1, "Old volume: 12 units", GOLD)):
            kv = ease_out(prog(t, a0, .2)) * (1 - ease_out(prog(t, a0 + 1.15, .2)))
            if kv > 0:
                text(img, s_, "display", 54, col_, X, 590, kv, t=t)
        kl = ease_out(prog(t, CHIPS[1], .3)) * fade
        text(img, "1 chip = $4", "display", 62, IVORY, X, BASE + 6, kl, t=t)
        # L5: what one unit is worth after the cut, beside the row, gone before the +10% ghost arrives
        ku = ease_out(prog(t, T["l5"] - .1, .3)) * (1 - ease_out(prog(t, GH[0] - .35, .25)))
        if ku > 0:
            for q_, (s_, col_, sz_) in enumerate((("Each unit:", SOFT, 52), ("3 chips", GOLD, 60), ("= $12", GOLD, 60), ("Price $72", CORAL, 56))):
                kq_ = ku * (ease_out(prog(t, T["l5"] + .4, .3)) if q_ == 3 else 1)
                text(img, s_, "display", fit(s_, "display", sz_, 284), col_, 572, 930 + 70 * q_, kq_, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW - 6))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=62):
            if a > 0:
                text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)

        def pick(opts, y, a, sz=62):                    # (start time, text, colour): the last started one shows
            cur = [o for o in opts if t >= o[0]]
            if cur:
                s0, s_, col = cur[-1]
                line(s_, col, y, a * ease_out(prog(t, s0, .18)), sz)
        if t < T["l2"] - .1:
            a = seg(HK, T["l2"])
            text(img, "HYPOTHETICAL CASE", "display", 50, (150, 206, 160), X, 240, a, t=t)
            line("More volume to keep profit?", IVORY, 294, a, 64)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            pick([(T["l2"] - .1, "One unit: price $80", IVORY), (T["twenty2"] - .1, "$80 - $60 = $20 margin", GOLD)], 262, a)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            pick([(T["l3"] - .1, "Sell 12 units", IVORY), (ROW[1], "12 x $20 = $240", GOLD)], 262, a)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            pick([(T["l4"] - .1, "Cut the price 10%", CORAL), (T["eight4"] - .1, "10% of $80 = $8", CORAL),
                  (T["margin4"] - .1, "All $8 comes off the margin", CORAL), (T["two4"] - .1, "Margin: $20 - $8 = $12", CORAL)], 262, a)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            pick([(T["l5"] - .1, "12 x $12 = $144", GOLD), (GH[1] - .15, "+10%: 13.2 x $12 = $158.40", CORAL),
                  (T["trap"] - .1, "+10%? That's the trap.", CORAL)], 262, a)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            pick([(T["l6"] - .1, "Back to $240 at a $12 margin", IVORY), (ADD[1], "$240 / $12 = 20 units", MINT),
                  (T["eight6"] - .1, "+8 units = +67%", MINT)], 262, a)
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("Fixed costs cancel.", SOFT, 262, a * ease_out(prog(t, T["l7"] - .1, .2)), 60)
            kom = ease_out(prog(t, T["onlym"] - .1, .2)) * (1 - ease_out(prog(t, T["margin7"] - .25, .15)))
            line("Only the margin matters.", GOLD, 336, a * kom, 60)
            line("New volume / old volume", IVORY, 336, a * ease_out(prog(t, T["margin7"] - .1, .2)), 60)
            line("= old margin / new margin", GOLD, 410, a * ease_out(prog(t, T["old7"] - .1, .2)), 60)
            line("= $20 / $12 = 1.67x: +67%", MINT, 484, a * ease_out(prog(t, T["oldm"] + .2, .2)), 64)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .2, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .4, .25))
        s3, c3 = surface()
        for j, fill_ in enumerate((False, True)):
            y0 = 600 + j * 120
            rrect(c3, X, y0, X + 712, y0 + 96, 48)
            if fill_:
                c3.set_source_rgba(*rgba(MINT, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(CORAL, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "+10% forgets the margin", "+67% = $20 / $12 margin"
        text(img, r1, "display", fit(r1, "display", 54, 650), IVORY, X + 356, 618, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 54, 650), INKD, X + 356, 738, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .6, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "Fixed costs and cost", "per unit unchanged.")):
            text(img, q_, "display", fit(q_, "display", 50, TW), IVORY, X, 880 + 68 * i_, k4, t=t)

    SET = S3.Set(bg=(18, 30, 20), glow=TEAL, floor=BASE + 35, floor_col=(12, 22, 14), cut=HK, glow_at=(480, 1080, 1000), mirror=.2)

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        if t < T["cta"] - .1:
            img = SET.shot(lambda c: solids(c, t), t)
            labels(img, t)
            hero_labels(img, t)
            givens(img, t)
            pills(img, t)
            header(img, t)
            kin = 1 - ease_out(prog(t, HK, .25))
            if kin > 0:
                img[:] = (img * (1 - .6 * kin)).astype(np.uint8)
        else:                                            # the finished scene out of focus behind the ask
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img = SET.shot(lambda c: solids(c, T["cta"] - .2), t)
            img = cv2.resize(cv2.GaussianBlur(cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .1 + 5 * k), (W, H))
            img = (img * (1 - .72 * k)).astype(np.uint8)
            cta(img, t)
        return img

    meta = dict(total=total, hk=round(HK, 2), T={k_: round(float(v), 2) for k_, v in T.items()},
                states=dict(cost=COSTIN, chips=CHIPS, row=ROW, fly=FLY, ghost=GH, add=ADD))
    if audit:
        for i in range(int(HK * 4) + 1, int(total * 4)):
            t = i / 4
            draw(t)
            v = shown(t)
            if v is not None and not (GH[1] <= t < GE + .35):
                gold = sum(1 for u in columns(t) if u["a"] > .99 and u["rise"] < .01 for ch in u["chips"]
                           if ch[1] == GOLD and ch[2] > .99 and ch[3] == 0)
                busy = any(a0 - .05 <= t <= a1 + .05 for a0, a1 in (ROW, (CORALC, FLY[1]), ADD))
                if not busy and gold * CHIP != v:
                    AUDIT.append((t, f"MODEL chips {gold} vs ${v}", 0, 0, 0, 0, 0))
        bad = [b for b in AUDIT if b[1].startswith("MODEL") or b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=sorted(set(b[1:] for b in bad))[:40], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = list(HOOK.events())
    events += [(HK + .1, "glow", .4), (COSTIN[0], "slide", .3), (COSTIN[1], "settle", .35)]
    events += [(CHIPS[0] + (CHIPS[1] - CHIPS[0] - .3) * j / 4 + .25, "clink", .25) for j in range(5)]
    events += [(ROW[0], "slide", .3), (ROW[1], "settle", .35), (SLICE, "light", .3), (CORALC, "crack", .4), (FLY[0], "slide", .3),
               (FLY[1], "zero", .45), (GH[0], "light", .3), (T["trap"], "stamp", .4), (GE, "slide", .3)]
    events += [(ADD[0] + (ADD[1] - ADD[0] - .35) * q / 7 + .3, "clink", .25) for q in range(8)]
    events += [(T["ans"], "light", .45), (T["one5"], "light", .3), (T["new7"] + .1, "light", .45), (T["cta"], "settle", .35)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    S3.render(draw, n, vid)
    if picture:
        return meta
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["ans"] - .9, T["ans"] - .2))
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
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--picture", action="store_true")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None, a.audit, a.picture), indent=1, default=str))
