"""The hurdle and the full catch-up in a PE fund (29 Dec 2026 slot A, built 28 Dec 13:49 ET run; Gazette constitution
v1.0; pillar B, private equity; a technical tutorial).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Hurdle plus full catch-up: $100M becomes $130M, $30M of profit; 8% hurdle, 100% catch-up, 20% carry. Investors take
   the first $8M (the hurdle), the manager the next $2M (the catch-up: 2 of 10 = 20%), then every $5M splits 4 / 1.
   Carry $6M = 20% of ALL $30M, not 20% x $22M = $4.4M (that is a fund with no catch-up). Binary numeric opening
   ($4.4M or $6M), a PE-interview staple candidates half-know, a rule the viewer can repeat. Never used (topics.md: the
   26 Dec gross-vs-net Reel had no hurdle). 47.
2. IRR vs MOIC: used 14 Nov, inside 60 days. Rejected.
3. Accretion / dilution: used 18 Nov, inside 60 days. Rejected.
4. Participating vs non-participating preferred: close to the 9 Dec liquidation preference Reel. 36.
5. Broad-based weighted-average anti-dilution: strong, but its levelling picture is close to 27 Dec SOTP's slab. 40.
Pillar: slot A's last pillar was C (28 Dec DTL); B (private equity) is allowed; no LBO (none this week).
Share reason: "carry is 20% of profit above the hurdle" is the answer most candidates give; the picture shows the
catch-up handing the manager back the hurdle, two gold cells in every row of ten.
Creative distance (repetition register, last ten rows): no tank, splitter, beam, window, tower, lid, fraction, caliper or
lines over time. Hero: a 3 x 10 PROFIT GRID ($1M a cell) filled in waterfall order, with a live "manager's share" trace
under it that sits at 0% through the hurdle, climbs to the dashed 20% line through the catch-up and saw-tooths on it
after. Palette: burgundy-ink with sky (investors) and gold (manager), coral for the trap. New end: two summary rows.

MODEL (hypothetical, one year, before fees, whole-fund waterfall; locked): PROFIT 30 cells; owner(i) = investors for
i <= 8 (hurdle 8% x $100M), manager for 9 and 10 (catch-up until the manager holds 20% of profit), then every fifth cell
to the manager. Manager 6 (= 20% x 30), investors 24. No catch-up: 20% x (30 - 8) = 4.4 (14.7% of profit).
Labels and counters change only on landed cells; the trace grows only in step with the cell that lands.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/catchup.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (246, 240, 234), (212, 200, 206)
BG0, BG1 = (58, 16, 34), (14, 4, 10)                     # burgundy-ink: distinct from teal-ink, olive, violet, navy
SKY, GOLD, CORAL = (112, 196, 255), (255, 198, 72), (255, 112, 96)
INKD = (16, 8, 12)

N, HURDLE, CATCH = 30, 8, 2
def owner(i):                                            # 1-based cell index -> "I" investors or "M" manager
    if i <= HURDLE:
        return "I"
    if i <= HURDLE + CATCH:
        return "M"
    return "M" if (i - HURDLE - CATCH) % 5 == 0 else "I"
GP_ALL = sum(owner(i) == "M" for i in range(1, N + 1))
assert GP_ALL == 6 and GP_ALL / N == .2
NO_CU = .2 * (N - HURDLE)
assert abs(NO_CU - 4.4) < 1e-9
def share_to(i, catch=True):
    if catch:
        return sum(owner(j) == "M" for j in range(1, i + 1)) / i
    return .2 * max(0, i - HURDLE) / i
assert abs(share_to(10) - .2) < 1e-9 and abs(share_to(30, False) - 4.4 / 30) < 1e-9

X, TW, XR = 124, 736, 860
GAP, CH = 8, 104
CW = (TW - 9 * GAP) / 10
ROWY = (736, 916, 1044)
def cell_rect(i):
    r, c = (i - 1) // 10, (i - 1) % 10
    x0 = X + c * (CW + GAP)
    return x0, ROWY[r], x0 + CW, ROWY[r] + CH
CX0, CX1, CY0, CY1 = 236, 852, 1300, 1436                # the share chart: profit 0..30 across, 0..25% up
cx = lambda i: CX0 + (CX1 - CX0) * i / N
cy = lambda s: CY1 - (CY1 - CY0) * s / .25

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
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .25), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .28), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(500, 960, 40, 500, 960, 860)
    g.add_color_stop_rgba(0, *rgba((150, 50, 80), .18)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["catchup"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["hurdle1"] = w("L1", "hurdle"); T["catch1"] = w("L1", "catchup"); T["carry1"] = w("L1", "carry")
    T["q44"] = w("L1", "four"); T["q6"] = w("L1", "six")
    T["l2"] = L["L2"]["a"]; T["back"] = w("L2", "back"); T["hurdle2"] = w("L2", "hurdle"); T["m2"] = w("L2", "million", end=True)
    T["nothing"] = w("L2", "nothing")
    T["l3"] = L["L3"]["a"]; T["two3"] = w("L3", "two"); T["mgr3"] = w("L3", "manager", end=True); T["ten3"] = w("L3", "ten")
    T["caught"] = w("L3", "caught")
    T["l4"] = L["L4"]["a"]; T["every4"] = w("L4", "every"); T["l4e"] = L["L4"]["b"]
    T["l5"] = L["L5"]["a"]; T["six5"] = w("L5", "six"); T["all5"] = w("L5", "all")
    T["l6"] = L["L6"]["a"]; T["above"] = w("L6", "above"); T["noc"] = w("L6", "no"); T["tt6"] = w("L6", "twenty", 1); T["only6"] = w("L6", "only"); T["h6"] = w("L6", "hurdle", end=True)
    T["full7"] = w("L7", "full"); T["one7"] = w("L7", "one"); T["cu7"] = w("L7", "catchup"); T["prof7"] = w("L7", "profit", end=True); T["first3"] = w("L3", "first")
    T["l7"] = L["L7"]["a"]; T["all7"] = w("L7", "all")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the state model: when each cell lands
    def seq(cells, a0, end):
        n = len(cells)
        step = (end - a0) / n
        return {c_: (a0 + k * step, a0 + k * step + .85 * step) for k, c_ in enumerate(cells)}
    LAND = {}
    LAND.update(seq(range(1, 9), T["hurdle2"] - .05, T["m2"]))
    LAND.update(seq(range(9, 11), T["two3"] - .05, T["mgr3"]))
    LAND.update(seq(range(11, 31), T["every4"], T["l4e"] + .1))
    for i in range(1, N):
        assert LAND[i][1] < LAND[i + 1][0], i
    RES = max(LAND[N][1], T["six5"] - .05)                         # the quiz closes: $6M
    TR0, TR1 = T["l6"] + .1, L["L6"]["b"] - .15                          # the no-catch-up counterfactual on screen
    MORPH = .5

    def landed(t):
        return sum(1 for i in range(1, N + 1) if t >= LAND[i][1])

    def trap(t):
        """0..1: how far cells 9 and 10 have turned into the no-catch-up case"""
        if t < TR0 or t >= TR1 + MORPH:
            return 0.0
        if t < TR0 + MORPH:
            return eio((t - TR0) / MORPH)
        if t >= TR1:
            return 1 - eio((t - TR1) / MORPH)
        return 1.0

    def trap_committed(t):
        return TR0 + MORPH <= t < TR1

    def money(t):
        n = landed(t)
        gp = sum(owner(i) == "M" for i in range(1, n + 1))
        return n - gp, gp, n

    # ---------------- drawing
    def grid(img, t, labels=True):
        s, c = surface()
        n = landed(t)
        kt = trap(t)
        for i in range(1, N + 1):
            x0, y0, x1, y1 = cell_rect(i)
            c.set_dash([8, 7]); rrect(c, x0 + 2, y0 + 2, x1 - 2, y1 - 2, 10)
            c.set_source_rgba(*rgba(IVORY, .3)); c.set_line_width(3); c.stroke(); c.set_dash([])
            a_, b_ = LAND[i]
            # L1: the thirty cells light up as unassigned profit (ivory), row by row on "thirty million of profit"
            kp = ease_out(prog(t, .4 + (i - 1) * 2.0 / N, .25))
            if t < b_ and kp > 0:
                rrect(c, x0 + 4, y0 + 4, x1 - 4, y1 - 4, 10); c.set_source_rgba(*rgba(IVORY, .2 * kp)); c.fill()
            if t < a_:
                continue
            col = SKY if owner(i) == "I" else GOLD
            if t < b_:                                             # in flight: the colour pours in from the top
                k = eio((t - a_) / (b_ - a_))
                c.save(); rrect(c, x0 + 4, y0 + 4, x1 - 4, y1 - 4, 10); c.clip()
                grad_fill(c, x0 + 4, y0 + 4, x1 - 4, y0 + 4 + (CH - 8) * k, col, a=.55, r=0)
                c.restore()
                continue
            pop = math.sin(math.pi * prog(t, b_, .25)) * 5
            glow = 0
            if owner(i) == "M":                                   # L5: each row's two gold cells glow in turn
                r_ = (i - 1) // 10
                glow = math.sin(math.pi * prog(t, T["l5"] + .1 + .55 * r_, .9))
                glow = max(glow, math.sin(math.pi * prog(t, T["all5"] - .1, 1.0)), math.sin(math.pi * prog(t, T["all7"] - .1, 1.0)))
                if i in (9, 10):
                    glow = max(glow, math.sin(math.pi * prog(t, T["one7"] - .1, 1.6)), math.sin(math.pi * prog(t, T["cu7"] - .3, 1.8)))
            if i in (9, 10) and kt > 0:                            # no catch-up: the cell is 80% investors, 20% manager
                grad_fill(c, x0 + 4 - pop, y0 + 4 - pop, x1 - 4 + pop, y1 - 4 + pop, lerp_c(GOLD, SKY, kt), r=10)
                sw = (x1 - x0 - 8) * .2
                c.save(); rrect(c, x0 + 4, y0 + 4, x1 - 4, y1 - 4, 10); c.clip()
                grad_fill(c, x1 - 4 - sw, y0 + 4, x1 - 4, y1 - 4, GOLD, a=kt, r=0)
                c.restore()
                rrect(c, x0 + 1, y0 + 1, x1 - 1, y1 - 1, 12)
                c.set_source_rgba(*rgba(CORAL, .95 * kt)); c.set_line_width(5); c.stroke()
            else:
                grad_fill(c, x0 + 4 - pop, y0 + 4 - pop, x1 - 4 + pop, y1 - 4 + pop, col, r=10)
            if glow > 0:
                rrect(c, x0 - 2, y0 - 2, x1 + 2, y1 + 2, 13)
                c.set_source_rgba(*rgba((255, 236, 170), .95 * glow)); c.set_line_width(6); c.stroke()
        # tier brackets above the rows, drawn when their tier starts
        def bracket(i0, i1, y, col, a):
            if a <= 0:
                return
            xa, xb = cell_rect(i0)[0] + 2, cell_rect(i1)[2] - 2
            c.move_to(xa, y + 12); c.line_to(xa, y); c.line_to(xb, y); c.line_to(xb, y + 12)
            c.set_source_rgba(*rgba(col, a)); c.set_line_width(4); c.stroke()
        bracket(1, 8, 726, SKY, ease_out(prog(t, T["hurdle2"] - .2, .3)))
        bracket(9, 10, 726, CORAL if kt > .5 else GOLD, ease_out(prog(t, T["two3"] - .2, .3)))
        bracket(11, 20, 906, IVORY, .8 * ease_out(prog(t, T["every4"] - .2, .3)))
        def sweep(i0, i1, a0, a1, col, fade_at, lw=4):
            """outline cells i0..i1 one after another between a0 and a1, held until fade_at"""
            if t < a0 or t > fade_at + .4:
                return
            kf = 1 - prog(t, fade_at, .4)
            for i in range(i0, i1 + 1):
                ki = ease_out(prog(t, a0 + (a1 - a0) * (i - i0) / max(1, i1 - i0 + 1), .2)) * kf
                if ki > 0:
                    x0, y0, x1, y1 = cell_rect(i)
                    rrect(c, x0 - 1, y0 - 1, x1 + 1, y1 + 1, 12); c.set_source_rgba(*rgba(col, .95 * ki)); c.set_line_width(lw); c.stroke()
        # L3: "two of the first ten": the whole first row outlined
        kr = max(math.sin(math.pi * prog(t, T["first3"] - .3, 2.4)), math.sin(math.pi * prog(t, T["cu7"] - .2, 2.2)))
        if kr > 0:
            rrect(c, X - 10, ROWY[0] - 10, XR + 10, ROWY[0] + CH + 10, 16)
            c.set_source_rgba(*rgba(GOLD, .9 * kr)); c.set_line_width(5); c.stroke()
        sweep(9, 30, T["only6"], T["h6"], CORAL, TR1 - .1)      # L6: the $22M above the hurdle
        sweep(1, 30, T["full7"], T["prof7"] - .3, GOLD, T["cta"] - .5, 3)   # L7: all thirty
        # L2: capital comes back first: a sky bar above the grid
        kb = ease_out(prog(t, T["back"] - .2, .6))
        if kb > 0:
            dimb = 1 - .2 * prog(t, T["hurdle2"] - .2, .4)
            grad_fill(c, X, 598, X + TW * kb, 656, (34, 84, 132), a=.95 * dimb * (1 - prog(t, T["cta"] - .4, .3)), r=16)
            rrect(c, X, 598, X + TW * kb, 656, 16); c.set_source_rgba(*rgba(SKY, .9 * kb * (1 - prog(t, T["cta"] - .4, .3)))); c.set_line_width(3); c.stroke()
        # the manager's share trace
        kc = 1.0
        c.set_dash([12, 9]); c.move_to(CX0, cy(.2)); c.line_to(CX1, cy(.2))
        c.set_source_rgba(*rgba(GOLD, .55 * kc)); c.set_line_width(3); c.stroke(); c.set_dash([])
        c.move_to(CX0, CY1); c.line_to(CX1, CY1); c.set_source_rgba(*rgba(IVORY, .4)); c.set_line_width(3); c.stroke()
        pts = []
        for i in range(1, N + 1):
            a_, b_ = LAND[i]
            blk = i > HURDLE + CATCH                               # after the catch-up the trace is read per $5M block,
            if blk and (i - HURDLE - CATCH) % 5:                   # so it holds on the 20% line (no saw-tooth)
                continue
            if blk:
                a_ = LAND[i - 4][0]
            if t >= b_:
                pts.append((cx(i), cy(share_to(i))))
            elif t >= a_:                                          # the trace grows with the cell(s) in flight
                k = eio((t - a_) / (b_ - a_))
                p0 = (cx(i - 5), cy(share_to(i - 5))) if blk else (cx(i - 1), cy(share_to(i - 1))) if i > 1 else (cx(1), cy(0))
                p1 = (cx(i), cy(share_to(i)))
                pts.append((lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)))
                break
            else:
                break
        if len(pts) >= 1:
            c.move_to(cx(0), cy(0))
            for p in pts:
                c.line_to(*p)
            ag = 1 - .7 * kt
            c.set_source_rgba(*rgba(GOLD, ag)); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            c.arc(pts[-1][0], pts[-1][1], 9, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, ag)); c.fill()
        GH0, GH1 = TR0, TR0 + MORPH
        if kt > 0 and n >= N:                                      # the no-catch-up trace, coral dashed, drawn cell by cell
            kg = (N - HURDLE) * eio(prog(t, GH0, GH1 - GH0)) if t < TR1 else N - HURDLE
            c.set_dash([10, 8]); c.move_to(cx(0), cy(0)); c.line_to(cx(HURDLE), cy(0))
            for i in range(HURDLE + 1, N + 1):
                if i - HURDLE > kg + 1:
                    break
                f = min(1, kg - (i - HURDLE - 1))
                c.line_to(lerp(cx(i - 1), cx(i), f), lerp(cy(share_to(i - 1, False)), cy(share_to(i, False)), f))
            c.set_source_rgba(*rgba(CORAL, kt)); c.set_line_width(6); c.stroke(); c.set_dash([])
        img[:] = over(img, s)
        if not labels:
            return
        # labels
        kb = ease_out(prog(t, T["back"] + .2, .3)) * (1 - prog(t, T["cta"] - .4, .3))
        text(img, "First: $100M of capital back", "headline", 44, IVORY, X + 20, 603, kb * (1 - prog(t, T["cta"] - .4, .3)), shadow=None, t=t)
        kh = ease_out(prog(t, T["hurdle2"] - .2, .3)) * (1 - prog(t, T["cta"] - .4, .3))
        text(img, "HURDLE", "headline", 44, SKY, X, 670, kh, t=t)
        kcu = ease_out(prog(t, T["two3"] - .2, .3)) * (1 - prog(t, T["cta"] - .4, .3))
        text(img, "NO CATCH-UP: +$0.4M" if kt > .5 else "CATCH-UP", "headline", 44, CORAL if kt > .5 else GOLD, XR, 670, kcu, anchor="r", t=t)
        ks = ease_out(prog(t, T["every4"] - .2, .3)) * (1 - prog(t, T["cta"] - .4, .3))
        text(img, "THEN 80 / 20", "headline", 44, IVORY, X, 852, ks, t=t)
        text(img, "1 cell = $1M of profit", "headline", 44, GREY, XR, 852, ease_out(prog(t, T["hurdle2"] - .2, .3)) * (1 - prog(t, T["cta"] - .4, .3)), anchor="r", t=t)
        text(img, "20%", "headline", 44, GOLD, X, round(cy(.2)) - 22, .9, t=t)
        text(img, "0%", "headline", 44, GREY, X, CY1 - 42, .9, t=t)
        # the readout: investors and manager, from landed cells only
        lp, gp, n_ = money(t)
        if t < T["hurdle2"] - .1:
            k0 = 1 - prog(t, T["hurdle2"] - .4, .3)
            text(img, "1 cell = $1M of profit", "headline", 48, IVORY, X, 1176, k0, t=t)
            text(img, "Manager's share of profit", "headline", 44, GREY, CX0, 1236, k0 * ease_out(prog(t, .3, .4)), t=t)
        else:
            ka = ease_out(prog(t, T["hurdle2"] - .1, .25)) * (1 - prog(t, T["cta"] - .4, .3))
            kt_ = trap(t)
            if trap_committed(t):
                gps, gcol = "$4.4M", CORAL
            else:
                gps, gcol = f"${gp}M", GOLD
            lps = "$25.6M" if trap_committed(t) else f"${lp}M"
            text(img, f"Investors {lps}", "display", 44, SKY, X, 1172, ka * (1 - kt_ if not trap_committed(t) else 1), t=t)
            text(img, f"Manager {gps}", "display", 44, gcol, XR, 1172, ka, anchor="r", t=t)
            kl = ease_out(prog(t, GH1, .25)) * kt_ if kt_ > 0 else 0
            text(img, "Manager's share of profit", "headline", 44, GREY, CX0, 1236, ka * max(0, 1 - 2 * kl), t=t)
            text(img, "Dashed: no catch-up, 14.7%", "headline", 44, (255, 150, 136), CX0, 1236, ka * max(0, 2 * kl - 1), t=t)
        if t >= T["caught"] - .1 and t < T["l4"] + 1.0:
            kk = ease_out(prog(t, T["caught"] - .1, .25)) * (1 - prog(t, T["every4"] - .3, .3))
            text(img, "CAUGHT UP", "headline", 40, GOLD, cx(10) + 22, round(cy(.2)) + 14, kk, t=t)

    def pills(img, t):
        a = 1 - prog(t, T["cta"] - .4, .3)
        if a <= 0:
            return
        res = t >= RES
        kres = ease_out(prog(t, RES, .3))
        yb, ph = 498, 80
        for i, lab in enumerate(("$4.4M", "$6M")):
            x0 = X + i * 384
            kk = T["q44"] if i == 0 else T["q6"]
            pul = 0 if (res or t >= T["l2"]) else max(0, math.sin(math.pi * min(1, prog(t, kk - .1, .8))))
            if i == 0:
                pul = max(pul, math.sin(math.pi * prog(t, T["noc"] - .1, 1.2)))
            win = res and i == 1
            s, c = surface()
            rrect(c, x0, yb, x0 + 352, yb + ph, 38)
            c.set_source_rgba(*rgba(GOLD if win else (78, 34, 52), .96 * a)); c.fill_preserve()
            edge = CORAL if (i == 0 and t >= T["l6"]) else (SKY if i == 0 else GOLD)
            c.set_source_rgba(*rgba(edge, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if win:
                cxp, cyp = x0 + 300, yb + ph / 2
                c.move_to(cxp - 16, cyp); c.line_to(cxp - 4, cyp + 13); c.line_to(cxp + 18, cyp - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            col = INKD if win else (GREY if (i == 0 and res) else IVORY)
            text(img, lab, "display", 56, col, x0 + 176, yb + 9, a, anchor="c", shadow=None, t=t)

    def chips(img, t):
        a = 1 - prog(t, T["back"] - .6, .3)
        if a <= 0:
            return
        sz = 46
        labs = (("8% hurdle", T["hurdle1"], SKY, X, 596), ("full catch-up", T["catch1"], GOLD, None, 596),
                ("20% carry", T["carry1"], GOLD, X, 666))
        x_next = X
        for lab, kk, col, x, y in labs:
            x = x_next if x is None else x
            k = ease_out(prog(t, kk - .25, .3))
            wd = C.E.font("display", sz).getlength(lab) + 32
            assert x + wd <= XR, lab
            s, c = surface()
            rrect(c, x, y, x + wd, y + 60, 30)
            c.set_source_rgba(*rgba(col, .9 * a * k)); c.set_line_width(4); c.stroke()
            img[:] = over(img, s)
            text(img, lab, "display", sz, col, x + 16, y + 4, a * k, t=t)
            x_next = x + wd + 12

    def header(img, t):
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))
        ap = lambda k_: ease_out(prog(t, k_ - .1, .25))
        def line(s_, col, y, a, sz=80):
            assert fit(s_, "display", sz, TW) == sz, s_
            text(img, s_, "display", sz, col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "PE INTERVIEW  |  HYPOTHETICAL", "headline", 44, GOLD, X, 244, a, t=t)
            line("$100M in, $130M out", IVORY, 300, a, 72)
            line("Manager's carry?", GOLD, 390, a, 80)
        if t >= T["l2"] - .1 and t < T["cta"] - .1:
            text(img, "1 YEAR | WHOLE FUND | BEFORE FEES", "headline", 40, GREY, X, 244, ease_out(prog(t, T["l2"] - .1, .3)) * (1 - prog(t, T["cta"] - .35, .2)), t=t)
        if t < T["l2"] - .1:
            pass
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("1. Money back + hurdle", IVORY, 300, a, 64)
            if t >= LAND[8][1]:
                line("8% x $100M = $8M", SKY, 390, a * ease_out(prog(t, LAND[8][1], .25)))
            else:
                line("the preferred return", SKY, 390, a * ap(T["hurdle2"]), 72)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("2. Catch-up", IVORY, 300, a)
            if t >= LAND[10][1]:
                line("$2M of $10M = 20%", GOLD, 390, a * ease_out(prog(t, LAND[10][1], .25)), 76)
            else:
                line("next $2M: manager", GOLD, 390, a * ap(T["two3"]), 76)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("3. Then 80 / 20", IVORY, 300, a)
            line("each $5M: $4M + $1M", GOLD, 390, a * ap(T["every4"]), 72)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("2 gold in every 10", IVORY, 300, a)
            if t >= RES:
                line("$6M = 20% x $30M", GOLD, 390, a * ease_out(prog(t, RES, .25)))
        elif t < TR1:
            a = ease_out(prog(t, TR0 + MORPH - .05, .15)) * (1 - prog(t, TR1 - .15, .12))
            line("$4.4M = 20% x $22M", CORAL, 300, a, 72)
            if t < T["noc"] - .1:
                line("profit above hurdle", IVORY, 390, a * ap(T["above"]), 76)
            else:
                line("= no catch-up", IVORY, 390, a * ease_out(prog(t, T["noc"] - .1, .25)), 76)
        elif t < T["cta"] - .1:
            a = ease_out(prog(t, TR1 + MORPH, .15)) * (1 - prog(t, T["cta"] - .32, .12))
            if t < T["full7"] - .2:
                line("Check the catch-up:", IVORY, 300, a, 76)
                line("+$1.6M to the manager", GOLD, 390, a * ap(T["one7"]), 64)
            else:
                b_ = ease_out(prog(t, T["full7"] - .2, .2))
                line("Once caught up, carry", IVORY, 300, a * b_, 68)
                line("= 20% of ALL profit", GOLD, 390, a * b_ * ap(T["all7"] - .3), 76)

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
        for j, (col, fill) in enumerate(((CORAL, False), (GOLD, True))):
            y0 = 580 + j * 120
            rrect(c3, X, y0, X + 736, y0 + 96, 48)
            if fill:
                c3.set_source_rgba(*rgba(GOLD, .95 * k3b)); c3.fill()
            else:
                c3.set_source_rgba(*rgba(CORAL, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        s1, s2 = "No catch-up: $4.4M", "Full catch-up: $6M = 20%"
        text(img, s1, "display", fit(s1, "display", 50, 680), IVORY, X + 368, 603, k3, anchor="c", t=t)
        text(img, s2, "display", fit(s2, "display", 50, 680), INKD, X + 368, 723, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        text(img, "Hypothetical fund, one year,", "headline", 44, IVORY, X, 880, k4, t=t)
        text(img, "before fees.", "headline", 44, IVORY, X, 936, k4, t=t)
        k5 = ac * ease_out(prog(t, T["cta"] + 1.1, .3))
        s5, c5 = surface()
        for i in range(10):
            x0 = X + i * (CW + GAP)
            col = GOLD if i in (4, 9) else SKY
            grad_fill(c5, x0, 1060, x0 + CW, 1164, col, a=k5 * ease_out(prog(t, T["cta"] + 1.1 + .05 * i, .2)), r=10)
        img[:] = over(img, s5)
        text(img, "2 gold in every 10 = 20%", "display", 56, GOLD, X, 1190, k5, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.35, .3, .6], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            grid(img, t)
            chips(img, t)
            pills(img, t)
            header(img, t)
        else:
            sub = base_img.copy()
            grid(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, res=round(RES, 2), trap=(round(TR0, 2), round(TR1, 2)),
                land={i: round(LAND[i][1], 2) for i in (8, 10, 30)})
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

    events = [(0.0, "glow", .5), (T["q44"], "type", .3), (T["q6"], "type", .3)]
    events += [(LAND[i][1], "clink", .18 if owner(i) == "I" else .32) for i in range(1, N + 1)]
    events += [(T["caught"], "lock", .4), (RES, "stamp", .5), (TR0, "dissolve", .4), (TR1, "settle", .4)]
    events += [(T["l7"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (RES - .9, RES - .2))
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
