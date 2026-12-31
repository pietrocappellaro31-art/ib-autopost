"""Match the cash flow to the discount rate (31 Dec 2026 slot B, built 30 Dec 21:49 ET run; Gazette constitution v1.0;
pillar F, practical interview prep; complement to the same day's slot A, unlevering beta, which feeds the WACC).
People hook: `goldman` (docs/production/reel-hooks.md rotation: first kind the log's last five rows did not use; first
use, so the drawing as it is).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Discount rate matching: levered FCF $10M a year forever; cost of equity 10%, WACC 8%. Equity value $100M, not the
   $125M you get at the WACC; and the WACC road (unlevered $12M / 8% = $150M EV, less $50M debt) lands on $100M too.
   A classic DCF question ("which rate goes with which cash flow?"), binary numeric, two roads that agree. 48.
2. Cost of debt after tax inside the WACC: inside the 10 Nov WACC Reel's ground. 33.
3. Relevering beta for a target: too close to slot A the same day. 31.
4. Equity risk premium, historical vs implied: needs sourced figures we cannot verify tonight. 30.
5. Terminal value as a share of the DCF: used 13 Nov. 29.
Pillar: slot B went A (30 Dec synergy risk), E (29), A (28), A (27); F is allowed; no LBO.
Share reason: the mismatch is the mistake everyone makes once; the picture shows both roads meeting at $100M.
Creative distance (repetition register, last ten rows): no columns of chips, frame, pit, board, tower, vessel of rows,
grid, caliper, lines over time, fraction or Marimekko. Hero: three glass SLOTS whose WIDTH is the discount rate; one year
of cash is poured in as sand (its AREA), so the HEIGHT it reaches is the value: area = rate x value = cash. A narrower
slot (a lower rate) stacks the same sand higher. Palette: deep teal with gold sand, coral trap, mint firm, sky debt.
New end: a level line at $100M joining the two matched slots over the mismatched one.

MODEL (hypothetical, locked; no growth, no cash, debt constant forever):
   LFCF 10, Ke 10%: equity = 10 / 0.10 = 100.   Trap: 10 / 0.08 = 125 (+25 invented).
   Debt 50 at 5%, tax 20%: interest after tax 50 x 5% x 80% = 2; UFCF = 10 + 2 = 12; EV = 12 / 0.08 = 150; 150 - 50 = 100.
   WACC check: E/V 2/3 x 10% + D/V 1/3 x 5% x 80% = 6.67% + 1.33% = 8%.
   Labels change only on completed states; each value label equals its sand level on every frame.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/ratematch.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess, sys

import cairocffi as cairo
import cv2
import numpy as np

import cut as C

sys.path.append(str(C.BUILD))
import hooks
from studio3d import film3d as S3
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (240, 246, 244), (170, 190, 188)
BG0, BG1 = (10, 40, 44), (3, 10, 12)
GOLD, SKY, CORAL, MINT, TEAL = (255, 196, 76), (120, 190, 255), (255, 104, 90), (110, 228, 178), (60, 170, 170)
INKD = (8, 16, 18)

LFCF, KE, WACC, DEBT, KD, TAX = 10, .10, .08, 50, .05, .20
EQ = LFCF / KE
TRAP = LFCF / WACC
UFCF = LFCF + DEBT * KD * (1 - TAX)
EV = UFCF / WACC
assert abs(EQ - 100) < 1e-9 and abs(TRAP - 125) < 1e-9 and abs(UFCF - 12) < 1e-9 and abs(EV - 150) < 1e-9
assert abs(EV - DEBT - EQ) < 1e-9
assert abs((EQ / EV) * KE + (DEBT / EV) * KD * (1 - TAX) - WACC) < 1e-12

X, TW = 124, 736
BASE, S = 1336, 4.7                                      # base line, px per $1M of value
GT = BASE - 154 * S                                      # glass top
PXR = 26                                                 # px of width per 1% of rate
CHS = [dict(x=124, w=KE * 100 * PXR), dict(x=414, w=WACC * 100 * PXR), dict(x=652, w=WACC * 100 * PXR)]
assert CHS[0]["x"] + CHS[0]["w"] == 384 and CHS[2]["x"] + CHS[2]["w"] == 860
lvl = lambda v: BASE - v * S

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
    return tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def render(stills=None, audit=False, picture=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["ratematch"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    HOOK = hooks.Hook("goldman")
    HK = HOOK.start(tl)
    T = {}
    T["l1"] = L["L1"]["a"]; T["lev1"] = w("L1", "levered"); T["h1"] = w("L1", "hundred"); T["t1"] = w("L1", "twenty")
    T["l2"] = L["L2"]["a"]; T["pour2"] = w("L2", "pour"); T["wide"] = w("L2", "wide"); T["height"] = w("L2", "height")
    T["l3"] = L["L3"]["a"]; T["sh3"] = w("L3", "shareholders"); T["coe3"] = w("L3", "their"); T["over3"] = w("L3", "over")
    T["res1"] = w("L3", "million", 0, True)
    T["l4"] = L["L4"]["a"]; T["trap"] = w("L4", "trap"); T["wacc4"] = w("L4", "wacc"); T["pour4"] = w("L4", "pour")
    T["narrow"] = w("L4", "narrower"); T["inv"] = w("L4", "invent"); T["inv_end"] = w("L4", "million", 0, True)
    T["l5"] = L["L5"]["a"]; T["wacc5"] = w("L5", "wacc"); T["add"] = w("L5", "add"); T["tw0"] = w("L5", "tax", 0, True)
    T["tw1"] = w("L5", "over"); T["f150"] = w("L5", "fifty", 0, True); T["take"] = w("L5", "minus")
    T["debt5"] = w("L5", "debt", 0, True)
    T["l6"] = L["L6"]["a"]; T["match"] = L["L6"]["a"]; T["lev6"] = w("L6", "levered"); T["unl6"] = w("L6", "unlevered")
    T["both"] = w("L6", "both")
    T["cta"] = L["L7"]["a"] - .15

    # ---------------- the state model: sand levels ($M of value) and the completed states
    IN = [(T["pour2"] - .2, T["pour2"] + .5), (T["wacc4"] - .1, T["wacc4"] + .5), (T["wacc5"] - .1, T["wacc5"] + .5)]
    P1 = (T["pour2"] + .55, T["res1"])                 # one continuous pour from "pour" to the answer
    P2 = (T["pour4"], T["inv"] + .1)
    P3 = (T["tw1"], T["f150"])
    SKYON = T["take"] + .45                                 # "$150M" holds clean, then the debt band turns sky
    LIFT = (SKYON, T["debt5"] + .45)                        # and lifts away
    RES2 = P2[1]                                            # the $25M invented: a completed state
    RES3 = P3[1]                                            # EV $150M
    RES4 = LIFT[1]                                          # equity $100M again
    U2 = T["tw0"]                                           # the hopper reads $12M from "twelve"
    assert P1[0] < P1[1] < T["l4"] < P2[0] < P2[1] < T["l5"] < U2 < P3[0] < P3[1] < LIFT[0] < LIFT[1] < T["l6"], T

    def level(i, t):
        if i == 0:
            return EQ * eio(prog(t, P1[0], P1[1] - P1[0]))
        if i == 1:
            return TRAP * eio(prog(t, P2[0], P2[1] - P2[0]))
        lv = EV * eio(prog(t, P3[0], P3[1] - P3[0]))
        return lv

    def lift(t):                                            # round 3: the debt stays in the slot (height = $12M / 8%)
        return 0.0

    def shown(i, t):                                        # the value label: equals the sand on every frame
        if i == 2 and t >= RES4:
            return EQ
        return level(i, t)

    for tt in (P1[1], P1[1] + 1):
        assert abs(level(0, tt) - 100) < 1e-6
    assert abs(level(1, P2[1]) - 125) < 1e-6 and abs(level(2, P3[1]) - 150) < 1e-6

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    def pulse(t, a0, a1, per=1.0):
        if not (a0 <= t < a1):
            return 0.0
        return (.5 - .5 * math.cos(2 * math.pi * (t - a0) / per)) * min(1, (t - a0) / .3, (a1 - t) / .3)

    def slide(i, t):
        return ease_out(prog(t, IN[i][0], IN[i][1] - IN[i][0]))

    def dim2(t):                                            # the mismatched slot steps back once both roads agree
        return .55 * ease_out(prog(t, T["match"], .5))

    # ---------------- drawing (3D since 31 Dec: tanks on plinths, sand, hoppers; docs/production/3d-standard.md)
    PH = 118                                                # plinth height; the rate stands on its front
    EDGE = (GOLD, CORAL, MINT)

    def solids(c, t):
        for i, ch in enumerate(CHS):
            k = slide(i, t)
            if k <= 0:
                continue
            x0, wd = ch["x"], ch["w"]; cx = x0 + wd / 2; edge = EDGE[i]
            d2 = dim2(t) if i == 1 else 0
            al = min(1, k * 1.4) * (1 - d2)
            top = lerp(BASE - 30, GT, k)
            sink = 260 * (1 - k)                            # the plinth rises out of the floor and the glass grows from it
            c.box(cx, BASE + 6 + PH / 2 + sink, wd + 12, PH, lerp_c((24, 58, 62), (12, 30, 33), d2), d=190, r=10, z=26)
            # a glass tank: back, sides and rim in the slot's colour
            c.box(cx, (top + BASE) / 2, wd, BASE - top, edge, d=6, r=6, z=-146, a=.10 * al, mt="glass", ns=1)
            for sx in (x0 + 2, x0 + wd - 2):
                c.box(sx, (top + BASE) / 2, 5, BASE - top, edge, d=150, r=2, z=2, a=.30 * al, mt="glass", ns=1)
                for z in (0, -148):
                    c.rod((sx, top, z), (sx, BASE, z), 2.4, edge, a=al, em=.35)
            for z in (0, -148):
                c.rod((x0 + 2, top, z), (x0 + wd - 2, top, z), 2.4, edge, a=al, em=.35)
            for v in range(25, 151, 25):                    # faint value ruling every $25M, on the back glass
                if lvl(v) > top:
                    c.rod((x0 + 6, lvl(v), -140), (x0 + wd - 6, lvl(v), -140), 1.2, IVORY, a=.22 * al)
            # the width arrow along the plinth's top edge: the rate
            ya = BASE + 34 + sink
            gw = bump(t, T["wide"], 1.0) + bump(t, T["coe3"], .9) if i == 0 else bump(t, T["narrow"], 1.0) if i == 1 else 0
            rr = 2.6 + 2.2 * gw
            c.wire([(x0 + 10, ya), (x0 + wd - 10, ya)], rr, edge, al, z=32, em=.4 + .4 * gw)
            for sx, d in ((x0 + 10, 1), (x0 + wd - 10, -1)):
                c.wire([(sx + d * 15, ya - 11), (sx, ya), (sx + d * 15, ya + 11)], rr, edge, al, z=32, em=.4 + .4 * gw)
            # the sand: a solid block of it, with a pile on top while it pours
            lv = level(i, t); P = (P1, P2, P3)[i]; pouring = P[0] < t < P[1]
            st = lvl(lv)
            def sand(y0, y1, col, a=1.0, em=0.0):
                if y1 - y0 > 1 and a > 0:
                    c.box(cx, (y0 + y1) / 2, wd - 12, y1 - y0, lerp_c(col, INKD, .10), d=134, r=5, z=-6, a=a, em=em, mt="matte" if a > .95 else "glass")
            if lv > .05:
                sa = al
                if i == 2:                                  # equity first, then the debt band turns sky on top of it
                    skyk = ease_out(prog(t, SKYON, .35))
                    sand(lvl(min(lv, EQ)), BASE, lerp_c(MINT, GOLD, skyk), sa)
                    if lv > EQ:
                        sand(st, lvl(EQ) - (2 if skyk > 0 else 0), lerp_c(MINT, SKY, skyk), sa)
                elif i == 1 and lv > EQ:                    # the invented part: coral, banded
                    ka = ease_out(prog(t, RES2 - .6, .6))
                    sand(lvl(EQ), BASE, GOLD, sa)
                    sand(st, lvl(EQ), lerp_c(GOLD, CORAL, ka), sa, em=.10 * ka)
                    if ka > .05:
                        for q in range(1, 5):
                            yy = st + (lvl(EQ) - st) * q / 5
                            c.box(cx, yy, wd - 11, 5, lerp_c(CORAL, INKD, .55), d=135, r=1, z=-5.5, a=ka * sa)
                else:
                    sand(st, BASE, GOLD, sa)
                if pouring:                                 # the pile under the stream
                    m = 26 * min(1, (t - P[0]) / .3, (P[1] - t) / .25)
                    if m > 2:
                        c.cone((cx, st + 1, -72), (cx, st - m, -72), 60, 9, GOLD if i < 2 else MINT, em=.12, mt="matte")
            # the stream and its grains
            if P[0] - .05 <= t < P[1] + .15 and k >= 1:
                fade = min(1, (t - P[0] + .05) / .15, (P[1] + .15 - t) / .15)
                ytop = GT - 14; col = GOLD if i < 2 else MINT
                if st - ytop > 14:
                    c.rod((cx, ytop, -72), (cx, st - 6, -72), 5.5 * fade, col, em=.35)
                    for g in range(26):
                        ph = (t * 2.3 + g * .618) % 1.0
                        an = g * 2.39996 + t * 4
                        c.ball(cx + 17 * math.cos(an) * ph, ytop + ph * (st - ytop - 6), 4.2 * fade, col, z=-72 + 17 * math.sin(an) * ph, em=.35)
            # the hopper above the tank
            c.cone((cx, GT - 14, -72), (cx, GT - 54, -72), 10, 54, edge, a=al, em=.45, mt="satin" if al > .95 else "glass")
            c.ball(cx, GT - 54, 52, lerp_c(edge, INKD, .45), ry=5, rz=52, z=-72, a=al)
        # the dashed $100M line from slot 1 across the trap slot (once the trap passes 100)
        if t >= P2[0] and level(1, t) > EQ:
            ka = ease_out(prog(t, RES2 - .6, .5)) * (1 - prog(t, T["match"] - .2, .3))
            if ka > 0:
                y = lvl(EQ)
                c.set_dash([14, 11]); c.wire([(CHS[0]["x"], y), (CHS[1]["x"] + CHS[1]["w"] + 4, y)], 2.4, IVORY, .9 * ka, z=14, em=.6); c.set_dash(None)
        # the match line: both roads at $100M
        if t >= T["match"] - .05:
            km = ease_out(prog(t, T["match"] - .05, .7))
            y = lvl(EQ); x1 = lerp(CHS[0]["x"] - 4, CHS[2]["x"] + CHS[2]["w"] + 4, km)
            c.wire([(CHS[0]["x"] - 4, y), (x1, y)], 4 + 2.5 * bump(t, T["both"], .9), MINT, 1, z=16, em=.8)
        board(c, t); arrow(c, t); keys3(c, t)

    def slots(img, t):                                      # the flat labels only
        for i, ch in enumerate(CHS):
            k = slide(i, t)
            if k < .6:
                continue
            x0, wd = ch["x"], ch["w"]
            cx = x0 + wd / 2
            al = ease_out(prog(k, .6, .4)) * (1 - (dim2(t) if i == 1 else 0))
            edge = (GOLD, CORAL, MINT)[i]
            rate = ("10%", "8%", "8%")[i]
            text(img, rate, "display", 56, edge, cx, BASE + 46, al, anchor="c", t=t)
            # hopper label
            if i == 2:
                hl = "$12M" if t >= U2 else "$10M + ?"
                if T["add"] - .05 <= t < U2:
                    hl = "+ $2M"
            else:
                hl = "$10M"
            text(img, hl, "display", fit(hl, "display", 56, 208), IVORY, cx, GT - 116, al, anchor="c", t=t)
            # value label inside the sand
            v = shown(i, t)
            if v >= 14 or (i == 2 and t >= RES4):
                top = lvl(v if not (i == 2 and RES3 <= t < RES4) else EV)
                if i == 2 and t < RES4 and t >= LIFT[0]:
                    top = lvl(EQ)                           # during the lift the label waits on the equity part
                lab = f"${int(round(v))}M"
                col = INKD
                y = top + 14
                if i == 2 and t >= LIFT[0]:
                    al2 = ease_out(prog(t, LIFT[1] - .3, .3))
                    text(img, "$100M", "display", 56, col, cx, lvl(EQ) + 14, al * al2, anchor="c", shadow=None, t=t)
                else:
                    text(img, lab, "display", 56, col, cx, y, al, anchor="c", shadow=None, t=t)
            if i == 2 and t >= SKYON:                       # the debt band's label rides on it
                lf = lift(t)
                ka = ease_out(prog(t, SKYON, .3)) * (1 - lf)
                yb = (lvl(EV) + lvl(EQ)) / 2 - 50
                text(img, "Debt", "display", 48, INKD, cx, yb, ka, anchor="c", shadow=None, t=t)
                text(img, "$50M", "display", 48, INKD, cx, yb + 54, ka, anchor="c", shadow=None, t=t)
            if i == 1 and t >= RES2 - .2:
                ka = ease_out(prog(t, RES2 - .2, .3)) * (1 - (dim2(t)))
                text(img, "+$25M", "display", 50, CORAL, cx, lvl(TRAP) - 90, ka, anchor="c", t=t)

    def board(c, t):                                        # the givens' board
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a > 0:
            up = 60 * (1 - a)
            c.box((X + 856) / 2, 975 + up, 864 - X, 670, (15, 48, 52), d=46, r=26, z=-4, a=a)
            c.frame((X + 856) / 2, 975 + up, 864 - X, 670, TEAL, lw=5, d=12, r=26, z=3, a=a, em=.35)
            for j in range(3):
                c.rod((X + 24, 668 + 138 * (j + 1) + 3 + up, 0), (832, 668 + 138 * (j + 1) + 3 + up, 0), 1.3, TEAL, a=.55 * a)

    def arrow(c, t):                                        # L2: the height arrow, base to the $100M mark
        a = ease_out(prog(t, T["pour2"] + .2, .3)) * (1 - prog(t, T["l3"] - .1, .3)) * ease_out(prog(t, T["height"] - .1, .25))
        if a > 0:
            xh = 402; y1 = lvl(EQ)
            c.rod((xh, BASE, 4), (xh, y1 + 22, 4), 3.5, MINT, a=a, em=.5)
            c.cone((xh, y1 + 26, 4), (xh, y1, 4), 13, 1, MINT, a=a, em=.5)

    def keys3(c, t):                                        # the two answers: solid keys
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["trap"] - .4, .25))
        if a <= 0:
            return
        yb, ph = 404, 84
        kres = ease_out(prog(t, T["res1"], .3))
        for i in range(2):
            cx = X + i * 380 + 165; cy = yb + ph / 2; edge = GOLD if i == 0 else CORAL
            pul = 0 if t >= T["res1"] else max(bump(t, (T["h1"], T["t1"])[i], 1.0), .3 + .2 * math.sin(2 * math.pi * t / 1.4))
            win = kres if i == 0 else 0
            c.box(cx, cy, 330, ph, lerp_c((24, 60, 64), GOLD, win), d=52, r=34, z=-2, a=a, em=.12 * win)
            c.frame(cx, cy, 330, ph, edge, lw=5 + 3 * pul, d=14, r=36, z=2, a=a, em=.3 + .5 * pul)
            if i == 1 and kres > 0:
                c.wire([(cx - 109, cy), (cx - 109 + 218 * kres, cy)], 4, CORAL, a, z=12, em=.6)
            if i == 0 and kres > .3:
                c.wire([(cx + 99, cy), (cx + 111, cy + 13), (cx + 133, cy - 14)], 4.5, INKD, a, z=8)

    def givens(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a <= 0:
            return
        rows = (("Levered FCF", "$10M a year, forever", GOLD, T["lev1"]), ("Cost of equity", "10%", GOLD, HK),
                ("WACC", "8%", CORAL, HK), ("Debt", "$50M at 5%, tax 20%", SKY, HK))
        for j, (k_, v_, col, at) in enumerate(rows):
            y = 668 + j * 138
            kk = a * ease_out(prog(t, at - .1, .25)) if at > HK else a
            text(img, k_, "display", 50, GREY, X + 24, y, kk, t=t)
            text(img, v_, "display", fit(v_, "display", 64, 680), col, X + 24, y + 54, kk, t=t)
        text(img, "No growth. No cash. Debt stays $50M.", "display", fit("No growth. No cash. Debt stays $50M.", "display", 46, 690), IVORY, X + 24, 1240, a, t=t)

    def legend(img, t):                                     # L2: what the picture means, beside the first slot
        a = ease_out(prog(t, T["pour2"] + .2, .3)) * (1 - prog(t, T["l3"] - .1, .3))
        if a <= 0:
            return
        rows = (("Width = rate", T["wide"], GOLD), ("Sand = 1 year", T["pour2"] + .2, IVORY), ("of cash", T["pour2"] + .2, IVORY),
                ("Height = value", T["height"], MINT))
        ys = (1270, 880, 934, 700)
        for (s_, at, col), y in zip(rows, ys):
            kk = a * ease_out(prog(t, at - .1, .25))
            text(img, s_, "display", fit(s_, "display", 54, 440), col, 420, y, kk, t=t)

    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["trap"] - .4, .25))
        if a <= 0:
            return
        kres = ease_out(prog(t, T["res1"], .3))
        yb, ph = 404, 84
        for i in range(2):
            x0 = X + i * 380
            win = i == 0 and t >= T["res1"]
            lab = ("$100M", "$125M")[i]
            text(img, lab, "display", 60, INKD if win else IVORY, x0 + 165 - (20 if win else 0) * kres, yb + 4, a, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW - 10))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=70):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = seg(HK, T["l2"])
            text(img, "HYPOTHETICAL EXAMPLE", "display", 46, TEAL, X, 250, a, t=t)
            line("What is the equity worth?", IVORY, 304, a)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Forever: value = cash / rate", IVORY, 300, a)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"] + 1)
            if t < T["coe3"] - .3:
                line("Levered FCF: to shareholders", GOLD, 300, a)
            elif t < T["res1"]:
                line("Their rate: cost of equity", IVORY, 300, a * ease_out(prog(t, T["coe3"] - .3, .2)))
            else:
                line("$10M / 10% = $100M", GOLD, 300, a * ease_out(prog(t, T["res1"], .2)))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            if t < T["trap"] - .15:
                line("$10M / 10% = $100M", GOLD, 300, ease_out(prog(t, T["l4"] - .5, .1)) * (1 - prog(t, T["trap"] - .3, .15)))
                return
            line("$125M is the trap", CORAL, 270, a * ease_out(prog(t, T["trap"] - .15, .15)))
            q = "2/3 x 10% + 1/3 x 5% x 80% = 8%"
            text(img, q, "display", fit(q, "display", 44, TW), IVORY, X, 426, a * ease_out(prog(t, T["wacc4"] + .35, .25)), t=t)
            if t < RES2:
                line("WACC: lenders + shareholders", IVORY, 350, a * ease_out(prog(t, T["wacc4"] - .1, .2)), 60)
            else:
                line("$10M / 8% = $125M", CORAL, 350, a * ease_out(prog(t, RES2, .2)), 60)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("WACC: unlevered FCF", MINT, 270, a)
            if t < RES3:
                line("$10M + $2M interest after tax", IVORY, 350, a * ease_out(prog(t, T["add"] - .1, .2)), 56)
                q = "Debt $50M at 5%, tax 20%"
                text(img, q, "display", fit(q, "display", 44, TW), IVORY, X, 424, a * ease_out(prog(t, T["add"] + .3, .2)), t=t)
            elif t < RES4:
                line("$12M / 8% = $150M EV", MINT, 350, a * ease_out(prog(t, RES3, .2)), 60)
            else:
                line("EV $150M - debt $50M = $100M", GOLD, 350, a * ease_out(prog(t, RES4, .2)), 60)
        elif t < T["cta"] - .1:
            a = seg(T["l6"], T["cta"])
            line("Levered FCF: cost of equity", GOLD, 270, a * ease_out(prog(t, T["lev6"] - .1, .2)), 60)
            line("Unlevered FCF: WACC", MINT, 346, a * ease_out(prog(t, T["unl6"] - .1, .2)), 60)
            kb = ease_out(prog(t, T["both"] - .1, .25))
            if kb > 0:                                       # the payoff, said and shown together
                z = 72 + 10 * bump(t, T["both"], .6)
                text(img, "$100M = $100M", "display", z, GOLD, X, 418 - (z - 72) / 2, a * kb, t=t)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .4, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .7, .25))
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
        r1, r2 = "$125M: equity cash at the WACC", "$100M either way, when matched"
        text(img, r1, "display", fit(r1, "display", 54, 650), IVORY, X + 356, 618, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 54, 650), INKD, X + 356, 738, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "No growth, no cash, debt constant.", "Weights at market value (E 100, D 50):", "WACC = 2/3 x 10% + 1/3 x 5% x 80% = 8%",
                                 "Not affiliated with Goldman Sachs.")):
            text(img, q_, "display", fit(q_, "display", 44, TW), IVORY, X, 880 + 62 * i_, k4, t=t)

    SET = S3.Set(bg=(12, 40, 44), glow=TEAL, floor=BASE + 6 + PH, floor_col=(9, 30, 33), cut=HK)

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        if t < T["cta"] - .1:
            img = SET.shot(lambda c: solids(c, t), t)
            slots(img, t)
            givens(img, t)
            legend(img, t)
            pills(img, t)
            header(img, t)
            kin = 1 - ease_out(prog(t, HK, .25))
            if kin > 0:
                img[:] = (img * (1 - .6 * kin)).astype(np.uint8)
        else:                                               # the matched tanks stay on their floor, out of focus, behind the ask
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img = SET.shot(lambda c: solids(c, T["cta"] - .2), t)
            img = cv2.resize(cv2.GaussianBlur(cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .1 + 5 * k), (W, H))
            img = (img * (1 - .72 * k)).astype(np.uint8)
            cta(img, t)
        return img

    meta = dict(total=total, hk=round(HK, 2), T={k_: round(float(v), 2) for k_, v in T.items()},
                pours=[[round(a, 2), round(b, 2)] for a, b in (P1, P2, P3)], lift=[round(LIFT[0], 2), round(LIFT[1], 2)])
    if audit:
        for i in range(int(HK * 4) + 1, int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=sorted(set(b[1:] for b in bad))[:40], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = list(HOOK.events())
    events += [(HK + .1, "glow", .4), (IN[0][1], "settle", .35), (T["wide"], "light", .3)]
    events += [(P1[0], "slide", .3), (T["res1"], "zero", .5), (T["trap"], "stamp", .4), (IN[1][1], "settle", .35)]
    events += [(P2[0], "slide", .3), (RES2, "crack", .45), (IN[2][1], "settle", .35), (T["add"] + .3, "clink", .3)]
    events += [(P3[0], "slide", .3), (RES3, "settle", .4), (LIFT[0] + .35, "dissolve", .4), (RES4, "zero", .5)]
    events += [(T["match"], "light", .45), (T["cta"], "settle", .35)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    S3.render(draw, n, vid)
    if picture:                                             # only the picture: the sound of an earlier build goes back on it
        return meta
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["res1"] - .9, T["res1"] - .2))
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
