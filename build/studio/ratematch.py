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
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
import hooks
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


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(500, 1050, 40, 500, 1050, 860)
    g.add_color_stop_rgba(0, *rgba(TEAL, .16)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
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
    T["l2"] = L["L2"]["a"]; T["val2"] = w("L2", "value"); T["pour2"] = w("L2", "pour"); T["wide"] = w("L2", "wide"); T["height"] = w("L2", "height")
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
    BG = background()

    # ---------------- the state model: sand levels ($M of value) and the completed states
    IN = [(T["val2"] - .2, T["val2"] + .5), (T["wacc4"] - .1, T["wacc4"] + .5), (T["wacc5"] - .1, T["wacc5"] + .5)]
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

    # ---------------- drawing
    def slots(img, t, labels=True):
        s, c = surface()
        for i, ch in enumerate(CHS):
            k = slide(i, t)
            if k <= 0:
                continue
            x0, wd = ch["x"], ch["w"]
            dy = 0
            al = min(1, k * 1.4) * (1 - (dim2(t) if i == 1 else 0))
            edge = (GOLD, CORAL, MINT)[i]
            # glass
            rrect(c, x0, lerp(BASE - 30, GT, k), x0 + wd, BASE + 6, 16)          # the glass grows up from the base
            c.set_source_rgba(1, 1, 1, .045 * al); c.fill_preserve()
            c.set_source_rgba(*rgba(edge, .55 * al)); c.set_line_width(3); c.stroke()
            # faint value ruling every $25M
            for v in range(25, 151, 25):
                if lvl(v) < lerp(BASE - 30, GT, k):
                    continue
                c.move_to(x0 + 6, lvl(v) + dy); c.line_to(x0 + wd - 6, lvl(v) + dy)
                c.set_source_rgba(1, 1, 1, .05 * al); c.set_line_width(1); c.stroke()
            # the width arrow under the slot: the rate
            ya = BASE + 34 + dy
            gw = 0
            if i == 0:
                gw = bump(t, T["wide"], 1.0) + bump(t, T["coe3"], .9)
            if i == 1:
                gw = bump(t, T["narrow"], 1.0)
            c.set_line_width(4 + 3 * gw); c.set_source_rgba(*rgba(edge, (.7 + .3 * gw) * al))
            c.move_to(x0 + 8, ya); c.line_to(x0 + wd - 8, ya); c.stroke()
            for sx, d in ((x0 + 8, 1), (x0 + wd - 8, -1)):
                c.move_to(sx + d * 16, ya - 11); c.line_to(sx, ya); c.line_to(sx + d * 16, ya + 11); c.stroke()
            # sand
            lv = level(i, t)
            if lv > .05:
                top = lvl(lv) + dy
                if i == 2:
                    lf = lift(t)
                    skyk = ease_out(prog(t, SKYON, .35))
                    # equity part (0..100)
                    eqtop = lvl(min(lv, EQ)) + dy
                    col_e = lerp_c(MINT, GOLD, skyk)
                    sand(c, x0, wd, eqtop, BASE + dy, col_e, al, t, wave=lv < EV - .01)
                    if lv > EQ:
                        lt = top - lf * 200
                        sand(c, x0, wd, lt, eqtop - lf * 200, lerp_c(MINT, SKY, skyk), al * (1 - lf), t, wave=lv < EV - .01)
                else:
                    col = GOLD if i == 0 else GOLD
                    sand(c, x0, wd, top, BASE + dy, col, al, t, wave=prog(t, *( (P1[0], P1[1] - P1[0]) if i == 0 else (P2[0], P2[1] - P2[0]))) < 1)
                    if i == 1 and lv > EQ:                  # the invented part: coral, hatched
                        y100 = lvl(EQ) + dy
                        ka = ease_out(prog(t, RES2 - .6, .6))
                        c.save(); c.rectangle(x0 + 3, top, wd - 6, y100 - top); c.clip()
                        c.set_source_rgba(*rgba(CORAL, .75 * ka * al)); c.paint()
                        c.set_line_width(5); c.set_source_rgba(*rgba(INKD, .45 * ka * al))
                        for yy in range(int(top) - 80, int(y100) + 40, 20):
                            c.move_to(x0 - 10, yy); c.line_to(x0 + wd + 10, yy + 30); c.stroke()
                        c.restore()
            # the pouring stream from the spout
            P = (P1, P2, P3)[i]
            if P[0] - .05 <= t < P[1] + .15 and k >= 1:
                fade = min(1, (t - P[0] + .05) / .15, (P[1] + .15 - t) / .15)
                cx = x0 + wd / 2
                ytop = GT - 6
                ysurf = lvl(lv)
                c.set_source_rgba(*rgba(GOLD if i < 2 else MINT, .85 * fade))
                c.rectangle(cx - 5, ytop, 10, max(0, ysurf - ytop)); c.fill()
                for g in range(26):
                    ph = (t * 2.3 + g * .618) % 1.0
                    yy = ytop + ph * max(1, ysurf - ytop)
                    xx = cx + 13 * math.sin(g * 12.9898 + t * 9) * ph
                    c.arc(xx, yy, 3.2, 0, 2 * math.pi); c.fill()
            # the hopper (funnel) above the slot
            if k > 0:
                cx = x0 + wd / 2
                c.move_to(cx - 52, GT - 54 + dy); c.line_to(cx + 52, GT - 54 + dy); c.line_to(cx + 9, GT - 12 + dy); c.line_to(cx - 9, GT - 12 + dy)
                c.close_path(); c.set_source_rgba(*rgba(edge, .35 * al)); c.fill_preserve()
                c.set_source_rgba(*rgba(edge, .8 * al)); c.set_line_width(3); c.stroke()
        # the dashed $100M line from slot 1 across the trap slot (once the trap passes 100)
        if t >= P2[0] and level(1, t) > EQ:
            ka = ease_out(prog(t, RES2 - .6, .5)) * (1 - prog(t, T["match"] - .2, .3))
            if ka > 0:
                y = lvl(EQ)
                c.set_dash([12, 9]); c.move_to(CHS[0]["x"], y); c.line_to(CHS[1]["x"] + CHS[1]["w"] + 4, y)
                c.set_source_rgba(*rgba(IVORY, .8 * ka)); c.set_line_width(3); c.stroke(); c.set_dash([])
        # the match line: both roads at $100M
        if t >= T["match"] - .05:
            km = ease_out(prog(t, T["match"] - .05, .7))
            y = lvl(EQ)
            x1 = lerp(CHS[0]["x"] - 4, CHS[2]["x"] + CHS[2]["w"] + 4, km)
            c.move_to(CHS[0]["x"] - 4, y); c.line_to(x1, y)
            c.set_source_rgba(*rgba(MINT, 1)); c.set_line_width(6 + 4 * bump(t, T["both"], .9)); c.stroke()
        ka = min(1, prog(t, T["add"] - .05, .2)) * (1 - prog(t, U2 + .1, .25))
        if ka > 0:                                          # + $2M of interest after tax streams into the third hopper
            cx = CHS[2]["x"] + CHS[2]["w"] / 2
            c.set_source_rgba(*rgba(MINT, .95 * ka))
            for g in range(18):
                ph = (t * 1.6 + g / 18) % 1.0
                xx = lerp(1060, cx + 30, ph); yy = GT - 32 - 14 * math.sin(math.pi * ph) + 6 * math.sin(g * 7.1 + t * 5)
                c.arc(xx, yy, 5, 0, 2 * math.pi); c.fill()
        # the base line
        c.move_to(X - 4, BASE + 8); c.line_to(860, BASE + 8)
        c.set_source_rgba(*rgba(IVORY, .7 * slide(0, t))); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        if not labels:
            return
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
                text(img, "+$25M", "display", 50, CORAL, cx, lvl(TRAP) - 64, ka, anchor="c", t=t)

    def sand(c, x0, wd, top, bot, col, al, t, wave=False):
        if bot - top < 1 or al <= 0:
            return
        g = cairo.LinearGradient(0, top, 0, bot)
        g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .25), .96 * al))
        g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), .96 * al))
        c.save(); rrect(c, x0 + 3, GT - 400, x0 + wd - 3, bot + 3, 13); c.clip()
        c.new_path()
        c.move_to(x0, bot + 4)
        n = 24
        for q in range(n + 1):
            xx = x0 + wd * q / n
            yy = top + (6 * math.sin(q / n * math.pi) * (1 if wave else 0)) - (8 * math.sin(math.pi * q / n) if wave else 0)
            c.line_to(xx, yy)
        c.line_to(x0 + wd, bot + 4); c.close_path(); c.set_source(g); c.fill()
        c.restore()

    def givens(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a <= 0:
            return
        rows = (("Levered FCF", "$10M a year, forever", GOLD, T["lev1"]), ("Cost of equity", "10%", GOLD, HK),
                ("WACC", "8%", CORAL, HK), ("Debt", "$50M at 5%, tax 20%", SKY, HK))
        s, c = surface()
        rrect(c, X - 4, 640, 860, 1310, 28); c.set_source_rgba(*rgba(INKD, .7 * a)); c.fill_preserve()
        c.set_source_rgba(*rgba(TEAL, .6 * a)); c.set_line_width(3); c.stroke()
        img[:] = over(img, s)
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
        s, c = surface()
        kk = a * ease_out(prog(t, T["height"] - .1, .25))
        if kk > 0:                                          # the height arrow, base to the $100M mark
            xh = 400
            c.set_source_rgba(*rgba(MINT, kk)); c.set_line_width(4)
            c.move_to(xh, BASE); c.line_to(xh, lvl(EQ)); c.stroke()
            c.move_to(xh - 11, lvl(EQ) + 16); c.line_to(xh, lvl(EQ)); c.line_to(xh + 11, lvl(EQ) + 16); c.stroke()
        img[:] = over(img, s)

    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["trap"] - .4, .25))
        if a <= 0:
            return
        kres = ease_out(prog(t, T["res1"], .3))
        yb, ph = 404, 84
        for i in range(2):
            x0 = X + i * 380
            win = i == 0 and t >= T["res1"]
            lose = i == 1 and t >= T["res1"]
            pul = 0 if t >= T["res1"] else max(bump(t, (T["h1"], T["t1"])[i], 1.0), .4 + .4 * math.sin(2 * math.pi * t / 1.4 + i * math.pi))
            s, c = surface()
            rrect(c, x0, yb, x0 + 330, yb + ph, 40)
            c.set_source_rgba(*rgba(GOLD if win else (24, 50, 54), .96 * a)); c.fill_preserve()
            neutral = t < T["res1"]
            edge = (150, 215, 212) if neutral else (GOLD if i == 0 else CORAL)   # neutral until the verdict
            c.set_source_rgba(*rgba(edge, ((.3 + .7 * pul) if neutral else (.6 + .4 * pul)) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if lose:
                kl = ease_out(prog(t, T["res1"], .3))
                c.move_to(x0 + 56, yb + ph / 2); c.line_to(x0 + 56 + 218 * kl, yb + ph / 2)
                c.set_source_rgba(*rgba(CORAL, a)); c.set_line_width(6); c.stroke()
            if win:
                cx, cy = x0 + 280, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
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
            text(img, q, "display", fit(q, "display", 48, TW), IVORY, X, 426, a * ease_out(prog(t, T["wacc4"] + .35, .25)), t=t)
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

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.6, .55, .25], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            slots(img, t)
            givens(img, t)
            legend(img, t)
            pills(img, t)
            header(img, t)
            kin = 1 - ease_out(prog(t, HK, .25))
            if kin > 0:
                img[:] = (img * (1 - .6 * kin)).astype(np.uint8)
        else:
            sub = base_img.copy()
            slots(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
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
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None, a.audit), indent=1, default=str))
