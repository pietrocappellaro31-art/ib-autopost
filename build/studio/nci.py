"""Minority (noncontrolling) interest in EV: if the EBITDA includes it, the EV must too (27 Dec 2026 slot B, built
26 Dec 21:49 ET run; Gazette constitution v1.0; pillar C, accounting and corporate finance; complement to slot A's
sum of the parts: A values each part, B handles a part you only partly own).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Why add noncontrolling interest to EV: market cap $600M, net debt $200M, consolidated EBITDA $100M including 100% of
   a 60%-owned subsidiary; the other owners' 40% is worth $80M. 800 / 100 = 8.0x mixes 60% of the sub (top) with 100%
   (bottom); 880 / 100 = 8.8x. Binary numeric opening, a standard EV-bridge question ("why do you add minority
   interest?"), a rule a candidate can repeat. Never used (topics.md has no NCI line). 47.
2. Conglomerate discount after a SOTP: mostly a definition, the numeric twist is weak. 35.
3. Accretion / dilution: used 18 Nov (inside 60 days). Rejected.
4. Unlevering beta for a segment WACC: strong interview value but a formula, weak animation. 38.
5. Equity-method investments subtracted from EV (the mirror rule): good, but less asked than NCI; kept as the caption's
   "the mirror rule" line. 40.
Share reason: the EV bridge is asked in almost every IB technical; "why add minority interest?" is the follow-up most
candidates answer with "because it's a claim", missing the consistency reason the picture shows.
Creative distance (repetition register, last ten rows): no tank, beam, rolling window, tile count, share tower, coin
splitter, value-as-area blocks or lid. Hero: a literal FRACTION (EV bar over EBITDA bar) with a magnified 10-cell
subsidiary below it; the signature is the others' four lavender $20M cells gathering into one $80M block that drops
across the fraction line into the numerator, the EV and the multiple committing together on the landing frame. Palette: graphite with gold (yours),
lavender (others'), sky (core). New framing: full-height stacked diagram, no low caption band.

MODEL (hypothetical; locked): market cap 600, net debt 200 -> EV before NCI 800. EBITDA: core 80 + subsidiary 20 = 100
(consolidated: all of the sub). Subsidiary worth 200 (10 cells of 10%: $2M EBITDA, $20M value each); you own 6 cells
(your $120M sits inside the market cap), others own 4 cells ($80M = the NCI). EV with NCI = 800 + 20 x tickets landed;
multiple = EV / 100, shown only as the tickets land (8.0, 8.2, ... 8.8).

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/nci.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (244, 242, 236), (170, 172, 180)
BG0, BG1 = (40, 41, 46), (9, 9, 11)                      # graphite: distinct from olive, espresso, violet, slate, wine, teal
SKY, GOLD, LAV, CORAL = (118, 182, 240), (255, 200, 80), (190, 160, 255), (255, 112, 96)
INKD = (14, 14, 18)

CAP, NETDEBT, CORE, SUBE, SUBV, OWN = 600, 200, 80, 20, 200, .6
NCI = round(SUBV * (1 - OWN))
EV0 = CAP + NETDEBT
EBITDA = CORE + SUBE
assert (NCI, EV0, EBITDA, EV0 / EBITDA, (EV0 + NCI) / EBITDA) == (80, 800, 100, 8.0, 8.8)
assert SUBV * OWN == 120 and SUBE / 10 == 2 and SUBV / 10 == 20

X, TW = 124, 736
X0, X1 = 124, 856
PXV = (X1 - X0) / (EV0 + NCI)                            # px per $1M of value (880 fills the width)
PXE = (X1 - X0) / EBITDA                                 # px per $1M of EBITDA
CAPX1 = X0 + CAP * PXV                                   # 620
DEBTX1 = CAPX1 + NETDEBT * PXV                           # 780
GOLDX0 = CAPX1 - SUBV * OWN * PXV                        # your 60% of the sub inside the market cap
COREX1 = X0 + CORE * PXE
NY0, NY1 = 556, 676                                      # numerator bar
FY = 708                                                 # fraction line
DY0, DY1 = 764, 876                                      # denominator bar
CW, CH, CG = 136, 112, 13                                # hero cells
HX0 = X0
HY0 = 1210
RAISE = [None]                                           # (t0, t1): the others' cells stand pulled up out of the grid
def cell_xy(i, t=None):
    r, c = divmod(i, 5)
    y = HY0 + r * (CH + 14)
    if t is not None and i >= 6 and RAISE[0]:
        t0, t1 = RAISE[0]
        y -= 30 * ease_out(prog(t, t0, .4)) * (1 - ease_out(prog(t, t1, .3)))
    return HX0 + c * (CW + CG), y
BANDS = dict(num=(440, 700), den=(700, 950), res=(950, 1135), hero=(1135, 1470))
OTHERS = [6, 7, 8, 9]                                    # cells owned by the other shareholders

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


def grad_fill(c, x0, y0, x1, y1, col, a=1.0, r=8):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .18), .96 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .40), .96 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(500, 900, 40, 500, 900, 900)
    g.add_color_stop_rgba(0, *rgba((90, 90, 120), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for x in range(60, W, 60):                            # faint drafting grid
        c.move_to(x, 0); c.line_to(x, H); c.set_source_rgba(1, 1, 1, .022); c.stroke()
    for y in range(60, H, 60):
        c.move_to(0, y); c.line_to(W, y); c.set_source_rgba(1, 1, 1, .022); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["nci"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["o80"] = w("L1", "eight"); T["o88"] = w("L1", "eight", 1)
    T["cap"], T["debt"], T["ebitda"] = -1, -1, -1          # round 10: the whole setup stands on frame 0            # the bars build at once (frame 0 shows the question)
    T["s_cap"] = w("L1", "market"); T["s_debt"] = w("L1", "net"); T["s_ebitda"] = w("L1", "ebitda", 1); T["own"] = w("L1", "own")
    T["l2"] = L["L2"]["a"]; T["all"] = w("L2", "all"); T["even"] = w("L2", "even")
    T["l3"] = L["L3"]["a"]; T["prices"] = w("L3", "prices"); T["say"] = w("L3", "say"); T["other"] = w("L3", "other"); T["missing"] = w("L3", "missing")
    T["l4"] = L["L4"]["a"]; T["puts"] = w("L4", "puts"); T["cheap"] = w("L4", "cheap")
    T["l5"] = L["L5"]["a"]; T["stake"] = w("L5", "stake"); T["e80"] = w("L5", "eighty")
    T["l6"] = L["L6"]["a"]; T["r88"] = w("L6", "point")
    T["l7"] = L["L7"]["a"]; T["includes"] = w("L7", "includes")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the state model
    # L5: the others' four cells lift, merge into ONE $80M block, and drop into the EV slot. One commit: EV 800 -> 880
    # and the multiple 8.0x -> 8.8x on the landing frame (no partial counts).
    LIFT0 = T["l5"] - .2                                  # cells rise and gather
    MERGE = LIFT0 + .9                                    # merged block, enlarged
    DROP0 = T["e80"] + .15                                # the block flies into the slot
    LAND = DROP0 + .7
    assert LAND < T["l6"] + .2, (LAND, T["l6"])
    committed = lambda t: t >= LAND
    ev_now = lambda t: EV0 + (NCI if committed(t) else 0)
    tk_done = LAND
    MERGED = (X1 - 330, 980, X1, 1110)
    RAISE[0] = None                                       # tried: a raised row overlaps the row above                    # where the merged block hovers (result band, empty then)

    def focus(t):
        """brightness per band: the beat's subject stays lit, the rest dims"""
        f = dict(num=1.0, den=1.0, res=1.0, hero=1.0)
        def dim(keys, a0, a1, lo=.32):
            k = ease_out(prog(t, a0 - .1, .35)) * (1 - ease_out(prog(t, a1 - .3, .35)))
            for q in keys:
                f[q] = min(f[q], 1 - (1 - lo) * k)
        dim(["num", "res"], T["l2"], T["prices"])          # consolidation: EBITDA bar and the cells
        dim(["den", "res"], T["prices"], T["l4"])          # pricing: market cap and the cells
        dim(["hero"], T["l4"], T["l5"] - .2)               # the mismatch: the fraction and the equation
        dim(["hero"], T["l6"], T["l7"])                    # the answer
        return f

    def numer(img, t, tags=True):
        """the EV bar: market cap (your 60% of the sub in gold), net debt, and the NCI slot"""
        ka = ease_out(prog(t, T["cap"] - .1, .4))
        kd = ease_out(prog(t, T["debt"] - .1, .4))
        kg = ease_out(prog(t, T["own"] - .2, .4))
        s, c = surface()
        grad_fill(c, X0, NY0, X0 + (CAPX1 - X0) * ka, NY1, SKY, r=12)
        if kd > 0:
            grad_fill(c, CAPX1 + 4, NY0, CAPX1 + 4 + (DEBTX1 - CAPX1 - 4) * kd, NY1, (150, 150, 165), r=12)
        pulse = .5 + .5 * math.sin(2 * math.pi * (t - T["prices"]) / .9) if (T["prices"] - .1 < t < T["say"] - .2 or T["puts"] - .1 < t < T["l5"] - .2) else 0
        if kg > 0:
            rrect(c, GOLDX0, NY0 + 8, CAPX1 - 6, NY1 - 8, 8)
            c.set_source_rgba(*rgba(GOLD, kg)); c.fill()
            if pulse > 0:
                rrect(c, GOLDX0 - 6, NY0, CAPX1, NY1, 10)
                c.set_source_rgba(*rgba(IVORY, .9 * pulse)); c.set_line_width(5); c.stroke()
        ks = ease_out(prog(t, T["missing"] - .2, .3))
        if ks > 0:
            rrect(c, DEBTX1 + 4, NY0, X1, NY1, 10)
            if committed(t):
                grad_fill(c, DEBTX1 + 4, NY0, X1, NY1, LAV, r=10)
            else:
                pz = .5 + .5 * math.sin(2 * math.pi * t / .8)
                c.set_dash([10, 7], -t * 30)
                c.set_source_rgba(*rgba(CORAL, ks * (.7 + .3 * pz))); c.set_line_width(5); c.stroke(); c.set_dash([])
        for (x0_, x1_, y0_, y1_, ts) in ((X0, CAPX1, NY0, NY1, T["s_cap"]), (CAPX1 + 4, DEBTX1, NY0, NY1, T["s_debt"]),
                                         (X0, X1, DY0, DY1, T["s_ebitda"])):
            kgl = math.sin(math.pi * prog(t, ts - .1, .9))
            if kgl > 0:
                rrect(c, x0_ - 8, y0_ - 8, x1_ + 8, y1_ + 8, 14)
                c.set_source_rgba(*rgba(IVORY, .18 * kgl)); c.fill_preserve()
                c.set_source_rgba(*rgba(IVORY, kgl)); c.set_line_width(7); c.stroke()
        img[:] = over(img, s)
        kyo = ease_out(prog(t, T["say"] + .8, .3)) * (1 - prog(t, T["missing"] - .4, .3))   # round 10: the $120M only once the sub's $200M value is given
        if kyo > 0 and tags:
            s_ = "your 60%: $120M"
            text(img, s_, "display", min(46, fit(s_, "display", 46, 420)), GOLD, X1, 462, kyo, anchor="r", t=t)
        text(img, "Market cap", "headline", 40, INKD, X0 + 18, NY0 + 8, ka * ease_out(prog(t, T["cap"], .3)), shadow=None, t=t)
        text(img, "$600M", "display", 50, INKD, X0 + 18, NY0 + 52, ka * ease_out(prog(t, T["cap"], .3)), shadow=None, t=t)
        text(img, "Net debt", "headline", 40, INKD, (CAPX1 + DEBTX1) / 2 + 2, NY0 + 10, kd, anchor="c", shadow=None, t=t)
        text(img, "$200M", "display", 46, INKD, (CAPX1 + DEBTX1) / 2 + 2, NY0 + 54, kd, anchor="c", shadow=None, t=t)
        k60 = kg * ease_out(prog(t, T["own"], .3))
        text(img, "sub", "headline", 40, INKD, (GOLDX0 + CAPX1) / 2, NY0 + 12, k60, anchor="c", shadow=None, t=t)
        text(img, "60%", "display", 42, INKD, (GOLDX0 + CAPX1) / 2, NY0 + 54, k60, anchor="c", shadow=None, t=t)
        if not tags:
            return
        n_ok = committed(t)
        if ks > 0 and not n_ok and t > T["missing"] - .1:   # round 10: only after "your 60%" has gone (no overlap)
            text(img, "missing: $80M", "display", 50, CORAL, X1, 462, ks, anchor="r", t=t)
        if n_ok:
            text(img, "+ NCI $80M", "display", 50, LAV, X1, 462, ease_out(prog(t, LAND, .25)), anchor="r", t=t)

    def denom(img, t, tags=True):
        """the EBITDA bar: core plus all ten cells of the subsidiary (six yours, four others')"""
        ka = ease_out(prog(t, T["ebitda"] - .1, .4))
        ks = ease_out(prog(t, T["ebitda"] + .2, .4))
        s, c = surface()
        grad_fill(c, X0, DY0, X0 + (COREX1 - X0) * ka, DY1, SKY, r=12)
        cw = (X1 - COREX1 - 4) / 10
        lift = 16 * abs(math.sin(math.pi * (t - T["even"]) / .5)) * (1 - prog(t, T["even"], 1.8)) if T["even"] - .05 < t < T["even"] + 1.8 else 0
        for i in range(10):
            x0 = COREX1 + 4 + i * cw
            dl = lift if i >= 6 else 0
            c.rectangle(x0 + 1, DY0 + (DY1 - DY0) * (1 - ks) - dl, cw - 2, (DY1 - DY0) * ks)
            c.set_source_rgba(*rgba(GOLD if i < 6 else LAV, .97)); c.fill()
        glow = ease_out(prog(t, T["all"] - .1, .3)) * (1 - prog(t, T["l3"] - .2, .3))
        glow = max(glow, ease_out(prog(t, T["puts"] - .1, .3)) * (1 - prog(t, T["l5"] - .1, .3)))
        if glow > 0:
            rrect(c, COREX1 - 2, DY0 - 8, X1 + 8, DY1 + 8, 10)
            c.set_source_rgba(*rgba(IVORY, glow)); c.set_line_width(5); c.stroke()
        img[:] = over(img, s)
        text(img, "Core EBITDA", "headline", 40, INKD, X0 + 18, DY0 + 8, ka, shadow=None, t=t)
        text(img, "$80M", "display", 50, INKD, X0 + 18, DY0 + 52, ka, shadow=None, t=t)
        kth = ease_out(prog(t, T["l7"] + .1, .4)) * (1 - prog(t, T["cta"] - .3, .2))
        text(img, "Sub $20M", "headline", 44, IVORY, X1, DY1 + 16, ks * tags * (1 - kth), anchor="r", t=t)
        text(img, "their 40%: $8M", "headline", 44, LAV, X1, DY1 + 16, kth * tags, anchor="r", t=t)   # round 8: clear of "EBITDA $100M"
        if glow > 0:
            s2, c2 = surface()
            rrect(c2, COREX1 + 2, DY0 + 30, X1 - 2, DY0 + 90, 10); c2.set_source_rgba(*rgba(INKD, .9 * glow)); c2.fill()
            img[:] = over(img, s2)
            text(img, "100%", "display", 46, LAV, (COREX1 + X1) / 2, DY0 + 36, glow, anchor="c", shadow=None, t=t)

    def fraction(img, t, totals=True):
        s, c = surface()
        c.rectangle(X0 - 6, FY - 4, (X1 - X0 + 12) * ease_out(prog(t, 0, .3)), 8)
        c.set_source_rgba(*rgba(IVORY, .9)); c.fill()
        img[:] = over(img, s)
        if not totals:
            return
        ev = ev_now(t)
        text(img, f"EV ${ev:,}M", "display", 62, LAV if committed(t) else IVORY, X0, 456, ease_out(prog(t, T["l2"] - .1, .3)), t=t)
        text(img, "EBITDA $100M", "display", 52, IVORY, X0, 876, ease_out(prog(t, T["ebitda"] + .3, .3)), t=t)

    def result(img, t):
        """the result band: the hook's pills, the live equation (one commit), then the resolved pills"""
        y = 980
        if t < T["l4"] - .1:
            a = 1 - prog(t, T["l2"] - .2, .3)
            if a > 0:
                pills(img, t, y, a, False)
            return
        if t < T["r88"] - .1:
            a = ease_out(prog(t, T["l4"] - .1, .3)) * (1 - prog(t, LIFT0 + .2, .3) * (1 - prog(t, LAND, .2)))
            ev = ev_now(t)
            col = GOLD if committed(t) else CORAL
            text(img, f"${ev:,}M / $100M", "headline", 54, IVORY, X0, y + 20, a, t=t)
            text(img, f"{ev / EBITDA:.1f}x", "display", 116, col, X1, y - 6, a, anchor="r", t=t)
            kc = ease_out(prog(t, T["cheap"] - .1, .3)) * (1 - prog(t, LIFT0, .3))
            text(img, "Too cheap.", "display", 56, CORAL, X0, y + 86, kc, t=t)
            return
        a = ease_out(prog(t, T["r88"] - .1, .3))
        pills(img, t, y, a, True, ease_out(prog(t, T["r88"], .3)))

    def pills(img, t, yb, a, resolved, kres=1.0):
        ph = 120
        for i, lab in enumerate(("8.0x", "8.8x")):
            x0 = X0 + i * 376
            kk = T["o80"] if i == 0 else T["o88"]
            pul = 0 if resolved else max(math.sin(math.pi * min(1, prog(t, kk - .1, .8))), .35 + .35 * math.sin(2 * math.pi * t / 1.2 + i * math.pi))
            win = resolved and i == 1 and kres > .5
            sub, cc = surface()
            rrect(cc, x0, yb, x0 + 356, yb + ph, 40)
            cc.set_source_rgba(*rgba(GOLD if win else ((58, 58, 66) if pul < .01 else (92, 92, 108)), .96 * a)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(GOLD if i == 1 else CORAL, (.6 + .4 * pul) * a)); cc.set_line_width(4 + 3 * pul); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 88, INKD if win else IVORY, x0 + 178, yb + 12, a, anchor="c", shadow=None, t=t)
            if resolved and i == 0 and kres > 0:
                sub, cc = surface()
                cc.move_to(x0 + 40, yb + ph / 2); cc.line_to(x0 + 40 + 276 * kres, yb + ph / 2)
                cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(8); cc.stroke()
                img[:] = over(img, sub)

    def hero(img, t):
        """the subsidiary magnified: ten cells of 10% each; six yours (gold), four the other owners' (lavender)"""
        s, c = surface()
        for i in range(10):
            kc = ease_out(prog(t, T["own"] - .3 + .06 * i, .3))
            if kc <= 0:
                continue
            x, y = cell_xy(i, t)
            if i >= 6 and y < cell_xy(i)[1] - 1:              # the empty place it left, dashed
                x_, y_ = cell_xy(i)
                rrect(c, x_ + 4, y_ + 4, x_ + CW - 4, y_ + CH - 4, 10)
                c.set_dash([8, 6]); c.set_source_rgba(*rgba(LAV, .5 * kc)); c.set_line_width(3); c.stroke(); c.set_dash([])
            col = GOLD if i < 6 else LAV
            yy = y + 30 * (1 - kc)
            pul = 0
            if i >= 6 and T["own"] - .1 < t < T["own"] + 1.6:
                yy -= 18 * abs(math.sin(math.pi * (t - T["own"]) / .4)) * (1 - prog(t, T["own"], 1.6))
            if i >= 6 and (T["even"] - .1 < t < T["l3"] - .2 or T["other"] - .1 < t < T["l4"] or T["l7"] + .1 < t < T["cta"] - .2):
                pul = .5 + .5 * math.sin(2 * math.pi * (t - T["even"]) / .8)
            if i < 6 and T["prices"] - .1 < t < T["say"] - .2:
                pul = .5 + .5 * math.sin(2 * math.pi * (t - T["prices"]) / .9)
            grad_fill(c, x, yy, x + CW, yy + CH, col, kc, r=12)
            if pul > 0:
                rrect(c, x - 4, yy - 4, x + CW + 4, yy + CH + 4, 14)
                c.set_source_rgba(*rgba(IVORY, .85 * pul)); c.set_line_width(5); c.stroke()
        img[:] = over(img, s)
        kl = ease_out(prog(t, T["own"] + .4, .3))
        for i in range(10):
            x, y = cell_xy(i, t)
            tf = T["say"] + .2                               # every cell flips from EBITDA to value together
            if t < tf:
                text(img, "$2M", "display", 46, INKD, x + CW / 2, y + 30, kl * (1 - prog(t, tf - .15, .15)), anchor="c", shadow=None, t=t)
            else:
                text(img, "$20M", "display", 46, INKD, x + CW / 2, y + 30, kl * prog(t, tf, .15), anchor="c", shadow=None, t=t)
        # the flip is a squash of the whole cell: drawn as a dark band closing and opening over it
        s, c = surface()
        for i in range(10):
            x, y = cell_xy(i)
            k = prog(t, T["say"] + .05, .3)
            if 0 < k < 1:
                hh = CH * (1 - abs(2 * k - 1))
                c.rectangle(x, y + CH / 2 - hh / 2, CW, hh); c.set_source_rgba(*rgba(INKD, .55)); c.fill()
        img[:] = over(img, s)
        # "the other forty percent, eighty million": a bracket sweeps the four lavender cells, counting in step
        kb0 = T["other"] + .3
        if kb0 <= t < T["l4"] - .1:
            kk = prog(t, kb0, 1.2)
            n = min(4, int(kk * 4 + 1e-6) + (1 if kk > 0 else 0)) if kk < 1 else 4
            x0, y0 = cell_xy(6); x1 = cell_xy(9)[0] + CW
            xe = lerp(x0, x1, kk)
            yb = y0 + CH + 10
            s, c = surface()
            c.move_to(x0, yb); c.line_to(x0, yb + 14); c.line_to(xe, yb + 14)
            if kk >= 1:
                c.line_to(xe, yb)
            c.set_source_rgba(*rgba(LAV, 1)); c.set_line_width(5); c.stroke()
            img[:] = over(img, s)
        if t < T["l2"] - .1:
            ttl, col = "SUB: 6 of 10 cells yours", IVORY
        elif t < T["say"] + .2:
            ttl, col = "SUB EBITDA: 10 x $2M", IVORY
        else:
            ttl, col = "SUB VALUE: 10x EBITDA = $200M", GOLD
        a = ease_out(prog(t, T["own"] - .2, .3)) * (1 - ease_out(prog(t, T["l4"] - .1, .3)) * (1 - ease_out(prog(t, T["l5"] - .3, .3))))
        text(img, ttl, "headline", min(46, fit(ttl, "headline", 46, TW)), col, X0, HY0 - 66, a, t=t)

    def flows(img, t):
        """traces that show where numbers come from (no number changes) and the L5 merge-and-drop (one commit)"""
        s, c = surface()
        cw = (X1 - COREX1 - 4) / 10
        for i in range(10):                                # "all": every cell's $2M travels into the sub chip
            k = prog(t, T["all"] - .2 + .2 * i, .8)
            if 0 < k < 1:
                x, y = cell_xy(i); e = eio(k)
                tx = lerp(x + CW / 2, COREX1 + 4 + (i + .5) * cw, e); ty = lerp(y + CH / 2, (DY0 + DY1) / 2, e)
                c.arc(tx, ty, lerp(38, 9, e), 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD if i < 6 else LAV, .9 * (1 - .4 * e))); c.fill()
        for i in range(6):                                 # "prices": your six cells' value sits in the gold slice
            k = prog(t, T["prices"] - .2 + .12 * i, .8)
            if 0 < k < 1:
                x, y = cell_xy(i); e = eio(k)
                tx = lerp(x + CW / 2, (GOLDX0 + CAPX1) / 2, e) - 140 * math.sin(math.pi * e); ty = lerp(y + CH / 2, (NY0 + NY1) / 2, e)
                c.arc(tx, ty, lerp(40, 10, e), 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .9 * (1 - .4 * e))); c.fill()
        mx0, my0, mx1, my1 = MERGED
        kgh = ease_out(prog(t, T["missing"] - .1, .35)) * (1 - prog(t, MERGE - .1, .2))
        img[:] = over(img, s)
        if kgh > 0 and T["missing"] - .2 < t < T["l4"] - .1:
            s, c = surface()
            pz = 1 + .04 * math.sin(2 * math.pi * t / .8)
            cx_, cy_ = (mx0 + mx1) / 2, (my0 + my1) / 2
            ww, hh_ = (mx1 - mx0) * pz / 2, (my1 - my0) * pz / 2
            rrect(c, cx_ - ww, cy_ - hh_, cx_ + ww, cy_ + hh_, 14)
            c.set_source_rgba(*rgba(CORAL, .12 * kgh)); c.fill_preserve()
            c.set_dash([14, 9], -t * 40); c.set_source_rgba(*rgba(CORAL, kgh)); c.set_line_width(6); c.stroke(); c.set_dash([])
            c.move_to(cx_, my0 - 10); c.line_to(DEBTX1 + 36, NY1 + 14)
            c.set_dash([8, 8], -t * 40); c.set_source_rgba(*rgba(CORAL, .8 * kgh)); c.set_line_width(4); c.stroke(); c.set_dash([])
            img[:] = over(img, s)
            text(img, "$80M", "display", 76, CORAL, cx_, my0 + 22, kgh, anchor="c", t=t)
            text(img, "not in EV", "display", 56, CORAL, X0, my0 + 34, kgh, t=t)
        s, c = surface()
        # L5: four lavender copies lift and gather into one block
        if LIFT0 <= t < LAND:
            k = eio(prog(t, LIFT0, MERGE - LIFT0))
            if t < MERGE:
                for q, i in enumerate(OTHERS):
                    x, y = cell_xy(i, t)
                    qx0 = mx0 + q * (mx1 - mx0) / 4
                    bx0 = lerp(x, qx0, k); by0 = lerp(y, my0, k) - 60 * math.sin(math.pi * k)
                    bw = lerp(CW, (mx1 - mx0) / 4, k); bh = lerp(CH, my1 - my0, k)
                    rrect(c, bx0, by0, bx0 + bw - 3, by0 + bh, 10)
                    c.set_source_rgba(*rgba(LAV, .95)); c.fill_preserve()
                    c.set_source_rgba(*rgba(IVORY, .8)); c.set_line_width(3); c.stroke()
            else:
                kd = eio(prog(t, DROP0, LAND - DROP0))
                bx0 = lerp(mx0, DEBTX1 + 4, kd); by0 = lerp(my0, NY0, kd) - 80 * math.sin(math.pi * kd)
                bx1 = lerp(mx1, X1, kd); by1 = lerp(my1, NY1, kd) - 80 * math.sin(math.pi * kd)
                grad_fill(c, bx0, by0, bx1, by1, LAV, r=12)
                rrect(c, bx0, by0, bx1, by1, 12); c.set_source_rgba(*rgba(IVORY, .9)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        if MERGE <= t < DROP0 + .15:
            a = ease_out(prog(t, MERGE, .25)) * (1 - prog(t, DROP0, .15))
            text(img, "$80M", "display", 76, INKD, (mx0 + mx1) / 2, my0 + 22, a, anchor="c", shadow=None, t=t)
            text(img, "40% x $200M", "headline", 46, LAV, X0, my0 + 40, a, t=t)

    def link(img, t):
        """L7: a lavender link between the others' EBITDA cells and their slot in EV"""
        kl = ease_out(prog(t, T["l7"] + .1, .5)) * (1 - prog(t, T["cta"] - .3, .2))
        if kl <= 0:
            return
        s, c = surface()
        cw = (X1 - COREX1 - 4) / 10
        ya, yb = (DY0 + DY1) / 2, (NY0 + NY1) / 2
        xr = (DEBTX1 + 4 + X1) / 2                         # round 8: the link runs inside the frame, through the fraction line
        c.set_dash([14, 10], -t * 40)
        c.move_to(xr, NY1 + 6); c.line_to(xr, DY0 - 6)
        c.set_source_rgba(*rgba(LAV, kl)); c.set_line_width(8); c.stroke(); c.set_dash([])
        for y in (NY1 + 6, DY0 - 6):
            r = 9 + 3 * math.sin(2 * math.pi * t / .8)
            c.arc(xr, y, r, 0, 2 * math.pi); c.set_source_rgba(*rgba(LAV, kl)); c.fill()
        for (x0, y0, x1, y1) in ((COREX1 + 4 + 6 * cw, DY0, X1, DY1), (DEBTX1 + 4, NY0, X1, NY1)):
            rrect(c, x0 - 6, y0 - 6, x1 + 6, y1 + 6, 10)
            c.set_source_rgba(*rgba(LAV, kl * (.6 + .4 * math.sin(2 * math.pi * t / .8)))); c.set_line_width(5); c.stroke()
        img[:] = over(img, s)

    def sweep(img, t):
        """round 8: in the hook, a light sweep crosses each bar as the narration names it (motion from 2 s to 9 s)"""
        for t0, (x0, y0, x1, y1) in ((T["s_cap"], (X0, NY0, CAPX1, NY1)), (T["s_debt"], (CAPX1, NY0, DEBTX1, NY1)),
                                     (T["s_ebitda"], (X0, DY0, X1, DY1)), (T["own"], (COREX1, DY0, X1, DY1)),
                                     (T["say"] + .2, (HX0, HY0, HX0 + 5 * CW + 4 * CG, HY0 + 2 * CH + 14))):
            k = prog(t, t0 - .1, 1.0 if t0 != T["say"] + .2 else 2.6)   # the value cells get a slow sweep (23 to 26 s)
            if not 0 < k < 1:
                continue
            s, c = surface()
            xs = lerp(x0 - 100, x1 + 100, k)
            c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
            g = cairo.LinearGradient(xs - 90, 0, xs + 90, 0)
            g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .4); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill(); c.restore()
            img[:] = over(img, s)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        ap = lambda k_: ease_out(prog(t, k_ - .1, .25))
        def line(s_, col, y, a, sz=80):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            k_ = "INTERVIEW Q  |  HYPOTHETICAL"
            text(img, k_, "headline", 44, GOLD, X, 244, a, t=t)
            if t < T["own"] - .3:
                line("EV / EBITDA:", IVORY, 300, a)
                line("8.0x or 8.8x?", GOLD, 390, a)
            else:
                line("You own 60%", IVORY, 300, a * ap(T["own"] - .2))
                line("of one subsidiary.", IVORY, 390, a * ap(T["own"]))
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Consolidated EBITDA", IVORY, 270, a)
            line("counts 100% of it", LAV, 360, a * ap(T["all"]))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            if t < T["say"] - .1:
                line("Market cap prices", IVORY, 270, a)
                line("only your 60%", GOLD, 360, a * ap(T["prices"]))
            else:
                line("Sub worth $200M:", IVORY, 270, a)
                line("40% = $80M, missing", CORAL, 360, a * ap(T["other"]))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("8.0x: 60% of the sub's value", GOLD, 270, a)
            line("over 100% of its EBITDA", LAV, 360, a * ap(T["puts"] + 1.2))
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("Add their 40%:", IVORY, 270, a)
            line("minority interest (NCI)", LAV, 360, a * ap(T["stake"] + .3))
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            line("$880M / $100M", IVORY, 270, a)
            line("= 8.8x", GOLD, 360, a * ap(T["r88"]))
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("In EBITDA?", IVORY, 270, a)
            line("Then in EV too.", GOLD, 360, a * ap(T["includes"]))

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .5, .4))
        r_ = "If EBITDA includes it, EV must too."
        text(img, r_, "headline", min(56, fit(r_, "headline", 56, TW)), LAV, X, 1160, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .8, .3))
        text(img, "Hypothetical. NCI here at implied value;", "headline", min(46, fit("Hypothetical. NCI here at implied value;", "headline", 46, TW)), GREY, X, 1240, k3, t=t)
        text(img, "models often use its book value.", "headline", min(46, fit("Hypothetical. NCI here at implied value;", "headline", 46, TW)), GREY, X, 1300, k3, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 16

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.1)), int(200 + 120 * math.cos(t / 3.7))
        base = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.7, .55, .6], np.float32), 0, 255).astype(np.uint8)
        img = base.copy()
        if t < T["cta"] - .1:
            fraction(img, t)
            numer(img, t)
            denom(img, t)
            result(img, t)
            hero(img, t)
            f = focus(t)
            for key, (y0, y1) in BANDS.items():
                if f[key] < .999:
                    img[y0:y1] = cv2.addWeighted(img[y0:y1], f[key], base[y0:y1], 1 - f[key], 0)
            flows(img, t)
            link(img, t)
            sweep(img, t)
            header(img, t)
        else:
            sub = base.copy()
            fraction(sub, T["cta"] - .2, False); numer(sub, T["cta"] - .2, False); denom(sub, T["cta"] - .2, False); result(sub, T["cta"] - .2)
            k = ease_out(prog(t, T["cta"] - .1, .4))
            img[:] = cv2.addWeighted(base, k * .25, sub, 1 - k * .25, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, tk_done=round(tk_done, 2))
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["o80"], "type", .3), (T["o88"], "type", .3), (T["all"], "paper", .3)]
    events += [(T["prices"], "lock", .3), (T["missing"], "creak", .35), (T["cheap"], "stamp", .35)]
    events += [(MERGE, "lock", .35), (LAND, "stamp", .45)]
    events += [(T["r88"], "stamp", .45), (T["includes"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["r88"] - .9, T["r88"] - .2))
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
