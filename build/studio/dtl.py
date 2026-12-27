"""The deferred tax liability: the gap between book value and tax value, times the tax rate (28 Dec 2026 slot A, built
27 Dec 13:49 ET run; Gazette constitution v1.0; pillar C, accounting and corporate finance; a technical tutorial).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Deferred tax liability from faster tax depreciation: a $40M machine, books $10M a year (4 years), tax return $20M a
   year (2 years), 25% rate. Year-1 DTL = (book value 30 - tax value 20) x 25% = $2.5M, not 25% x $20M = $5M; it
   builds to $5M in year 2 and unwinds to $0 by year 4. Binary numeric opening, a standard accounting technical
   ("what is a DTL and how does it arise?"), a rule the viewer can repeat. Never used (topics.md has no DTL line). 47.
2. Unlevering and relevering beta: strong interview value, weak animation (a formula). 37.
3. Operating leverage (+10% sales, +30% EBIT): good, but close to the reserve's breakeven contribution story. 39.
4. Goodwill in a purchase price allocation: goodwill appears in the 18 Dec studio film and the 8 Nov Reel. 36.
5. Interest tax shield: inside the 10 Nov WACC Reel's ground (after-tax cost of debt). Rejected.
Share reason: "walk me through a DTL" is a classic accounting question that candidates answer with a definition; the
picture gives them the mechanism (two speeds of depreciation, a gap, times the rate) and the unwinding.
Creative distance (repetition register, last ten rows): no tank, beam, window, tiles of shares, coin splitter, area
blocks, lid or fraction. Hero: TWO DEPRECIATION LINES racing down from one $40M point (books slow, tax fast); the
vertical GAP between them is a lavender bar that is sliced into $2.5M quarters; one quarter in four (the 25% rate)
turns gold and flies into a DTL column, which fills to two tiles and then empties as the books catch up. Palette:
midnight navy with sky (books), coral (tax), lavender (gap), gold (DTL). New: a line chart over time with a side column.

MODEL (hypothetical; locked): cost 40; book value after year k = 40 - 10k; tax value = max(0, 40 - 20k).
Gap_k = book - tax = 10, 20, 10, 0; DTL_k = 25% x gap = 2.5, 5.0, 2.5, 0 (tiles of 2.5: 1, 2, 1, 0).
Labels and the column change only on commits (the line landing at a year end, a tile landing).

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/dtl.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (244, 242, 236), (176, 180, 194)
BG0, BG1 = (20, 30, 56), (5, 8, 18)                      # midnight navy: distinct from graphite, olive, violet, wine
SKY, CORAL, LAV, GOLD = (118, 182, 240), (255, 112, 96), (190, 160, 255), (255, 200, 80)
INKD = (12, 14, 22)

COST, BOOK_D, TAX_D, RATE = 40, 10, 20, .25
book = lambda p: COST - BOOK_D * p
taxv = lambda p: max(0.0, COST - TAX_D * p)
GAP = [book(k) - taxv(k) for k in range(5)]
DTL = [RATE * g for g in GAP]
assert GAP == [0, 10, 20, 10, 0] and DTL == [0, 2.5, 5.0, 2.5, 0]
assert RATE * TAX_D == 5.0                                # the wrong answer: 25% of the whole tax deduction

X, TW = 124, 736
XC0, XYR = 236, 114                                       # year 0 at x 236, 114 px a year
VY0, PXM = 1336, 15                                       # $0 at y 1336, 15 px per $1M ($40M at y 736)
xy = lambda yr: XC0 + XYR * yr
vy = lambda v: VY0 - PXM * v
BARW = 110
COLX0, COLX1 = 726, 852                                   # the DTL column
TILEH, TILEG = 64, 8
def tile_rect(i):
    y1 = VY0 - i * (TILEH + TILEG)
    return (COLX0, y1 - TILEH, COLX1, y1)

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
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .2), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .35), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(480, 940, 40, 480, 940, 860)
    g.add_color_stop_rgba(0, *rgba((70, 100, 170), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for x in range(40, W, 40):                            # faint ledger-paper grid
        c.move_to(x, 0); c.line_to(x, H); c.set_source_rgba(1, 1, 1, .018); c.stroke()
    for y in range(40, H, 40):
        c.move_to(0, y); c.line_to(W, y); c.set_source_rgba(1, 1, 1, .018); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["dtl"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["q25"] = w("L1", "two"); T["q5"] = w("L1", "five"); T["mach"] = w("L1", "machine")
    T["books1"] = w("L1", "books"); T["taxr"] = w("L1", "tax", 1); T["rate"] = w("L1", "rate")
    T["four"] = w("L1", "four"); T["twoyr"] = w("L1", "two", 1); T["l2"] = L["L3"]["a"] - .25   # no L2 line since round 6
    T["l3"] = L["L3"]["a"]; T["one3"] = w("L3", "one", end=True); T["thirty"] = w("L3", "thirty"); T["twenty3"] = w("L3", "twenty"); T["gap3"] = w("L3", "gap")
    T["l4"] = L["L4"]["a"]; T["quarter"] = w("L4", "quarter"); T["half"] = w("L4", "half"); T["later"] = w("L4", "later"); T["not5"] = w("L4", "not", 1); T["sheet"] = w("L4", "sheet")
    T["l5"] = L["L5"]["a"]; T["two5"] = w("L5", "two", end=True); T["twenty5"] = w("L5", "twenty"); T["five5"] = w("L5", "five"); T["owed"] = w("L5", "owed")
    T["l6"] = L["L6"]["a"]; T["keep"] = w("L6", "keep"); T["closes"] = w("L6", "closes", end=True); T["paid"] = w("L6", "paid"); T["zero"] = w("L6", "zero")
    T["l7"] = L["L7"]["a"]; T["times"] = w("L7", "times"); T["same"] = w("L7", "same")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the state model: the playhead year p(t) and the DTL tiles (the only things that move values)
    MOVES = [(T["l3"] + .15, T["one3"] + .25),                       # year 0 -> 1
             (T["l5"] + .05, T["two5"] + .25),                       # 1 -> 2
             (T["l6"] + .2, T["closes"]),                           # 2 -> 3 (runs under the whole first clause)
             (T["paid"] - .1, T["zero"] + .15)]                      # 3 -> 4
    for a_, b_ in MOVES:
        assert b_ - a_ >= .45, (a_, b_)
    YLAND = [None] + [b_ for _, b_ in MOVES]                          # the commit frame of each year end

    def p_of(t):
        for k, (a_, b_) in enumerate(MOVES):
            if t < a_:
                return float(k)
            if t < b_:
                return k + eio((t - a_) / (b_ - a_))
        return 4.0

    def year_done(t):
        return sum(1 for b_ in YLAND[1:] if t >= b_)

    # tile flights: (start, land, kind, index): "in" flies a gold gap slice into slot index, "out" lifts slot index away
    SLICE1 = T["quarter"] - .2                                        # year 1 gap is cut into four quarters
    FLY1 = (T["half"] - .25, T["half"] + .55, "in", 0)
    SLICE2 = T["twenty5"] + .2
    FLY2 = (T["five5"] - .2, T["owed"] + .1, "in", 1)
    OUT3 = (MOVES[2][1] - .6, MOVES[2][1], "out", 1)                  # leaves at the end of the move, lands with the year-3 commit
    OUT4 = (MOVES[3][1] - .6, MOVES[3][1], "out", 0)                  # lands with the year-4 commit
    FLIGHTS = [FLY1, FLY2, OUT3, OUT4]
    assert FLY1[1] < T["l5"] and FLY2[1] < T["l6"], (FLY1, FLY2, T["l5"], T["l6"])
    assert FLY1[0] > YLAND[1] and FLY2[0] > YLAND[2]

    def tiles(t):
        """committed tiles in the column (count)"""
        n = 0
        for a_, b_, kind, i in FLIGHTS:
            if t >= b_:
                n += 1 if kind == "in" else -1
        return n

    def dtl_now(t):
        return tiles(t) * 2.5

    # consistency of the model at every commit
    assert dtl_now(FLY1[1]) == 2.5 and dtl_now(FLY2[1]) == 5.0 and dtl_now(OUT3[1]) == 2.5 and dtl_now(OUT4[1]) == 0

    def readout_ok(t):
        """the formula row only shows when gap and DTL agree (DTL = 25% x the committed year's gap)"""
        k = year_done(t)
        return k >= 1 and abs(DTL[k] - dtl_now(t)) < 1e-9

    R0, R1 = T["l7"] + .3, T["same"] - .4                            # the recap: a cursor replays the four year ends
    def recap_q(t):
        """the cursor moves one year in 60% of each quarter of the recap and holds on the year end for the rest"""
        if R0 <= t <= R1 + .6:
            u = min(1.0, (t - R0) / (R1 - R0)) * 4
            k = min(3, int(u))
            f = u - k
            return k + eio(min(1, f / .6)) if u < 4 else 4.0
        return None

    # ---------------- drawing
    def chart(img, t, labels=True):
        s, c = surface()
        ka = 1.0                                              # frame 0 complete
        # value gridlines and axis
        for v in (0, 10, 20, 30, 40):
            c.move_to(XC0 - 14, vy(v)); c.line_to(xy(4) + 10, vy(v))
            c.set_source_rgba(1, 1, 1, (.28 if v == 0 else .08) * ka); c.set_line_width(3 if v == 0 else 2); c.stroke()
        for yr in range(5):
            c.move_to(xy(yr), VY0 - 6); c.line_to(xy(yr), VY0 + 8)
            c.set_source_rgba(1, 1, 1, .35 * ka); c.set_line_width(3); c.stroke()
        # dashed projections (the two speeds), shown in the hook and in L2, gone before the real lines run
        kout = 1 - .7 * prog(t, T["l3"] - .3, .6) - .3 * prog(t, T["cta"] - .4, .3)
        if kout > 0:
            for col, f, end, emph, e0 in ((SKY, book, 4, T["four"], T["books1"]), (CORAL, taxv, 2, T["twoyr"], T["taxr"])):
                kp = ease_out(prog(t, e0 - .1, 1.2))
                kp = kp * kout
                if kp <= 0:
                    continue
                hl = max(math.sin(math.pi * prog(t, emph - .15, 1.1)), math.sin(math.pi * prog(t, e0 - .1, 1.1)))
                c.set_dash([14, 10]); c.new_path()
                c.move_to(xy(0), vy(COST))
                c.line_to(lerp(xy(0), xy(end), kp), vy(lerp(COST, f(end), kp)))
                if col == CORAL and kp >= 1:
                    c.line_to(xy(4), vy(0))
                c.set_source_rgba(*rgba(col, (.55 + .45 * hl) * kp)); c.set_line_width(5 + 4 * hl); c.stroke(); c.set_dash([])
        # the real lines up to the playhead, and the gap between them
        p = p_of(t)
        if p > 0:
            n = 40
            ps = [p * i / n for i in range(n + 1)]
            c.new_path()
            for i, q in enumerate(ps):
                (c.move_to if i == 0 else c.line_to)(xy(q), vy(book(q)))
            for q in reversed(ps):
                c.line_to(xy(q), vy(taxv(q)))
            br = 0
            if T["l7"] < t:
                br = .12 * (.5 + .5 * math.sin(2 * math.pi * (t - T["l7"]) / 1.4))
            c.close_path(); c.set_source_rgba(*rgba(LAV, .16 + br)); c.fill()
            rq = recap_q(t)
            if rq is not None and rq > 0:
                c.move_to(xy(rq), vy(book(rq))); c.line_to(xy(rq), vy(taxv(rq)))
                c.set_source_rgba(*rgba(GOLD, .95)); c.set_line_width(10); c.stroke()
                for yr in range(1, 4):
                    if rq >= yr:
                        c.move_to(xy(yr), vy(book(yr))); c.line_to(xy(yr), vy(taxv(yr)))
                        c.set_source_rgba(*rgba(GOLD, .45)); c.set_line_width(6); c.stroke()
            for s0, s1 in ((T["not5"] - .6, T["l5"] - .1),):
                if s0 < t < s1 and p >= 1:
                    q = p * eio((t - s0) / (s1 - s0))
                    c.move_to(xy(q), vy(book(q))); c.line_to(xy(q), vy(taxv(q)))
                    c.set_source_rgba(*rgba(GOLD, .9 * math.sin(math.pi * (t - s0) / (s1 - s0)))); c.set_line_width(10); c.stroke()
            for col, f in ((CORAL, taxv), (SKY, book)):
                c.new_path()
                for i, q in enumerate(ps):
                    (c.move_to if i == 0 else c.line_to)(xy(q), vy(f(q)))
                c.set_source_rgba(*rgba(col, 1)); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            for col, f in ((CORAL, taxv), (SKY, book)):
                c.arc(xy(p), vy(f(p)), 11, 0, 2 * math.pi); c.set_source_rgba(*rgba(col, 1)); c.fill()
        # the machine: a $40M column at year 0 that rises when it is named, gone once the years run
        km = ease_out(prog(t, .15, .7)) * (1 - prog(t, T["l3"] - .3, .4))
        if km > 0:
            rrect(c, xy(0) - 12, vy(COST * km), xy(0) + 12, vy(0), 5)
            c.set_source_rgba(*rgba(IVORY, .55 * (1 - prog(t, T["l3"] - .3, .4)))); c.fill()
        # the machine: one point at $40M, pulsing in the hook
        pr = .5 + .5 * math.sin(2 * math.pi * t / 1.1)
        c.arc(xy(0), vy(COST), 14, 0, 2 * math.pi); c.set_source_rgba(*rgba(IVORY, ka)); c.fill()
        if t < T["l3"]:
            c.arc(xy(0), vy(COST), 22 + 16 * pr, 0, 2 * math.pi); c.set_source_rgba(*rgba(IVORY, .5 * (1 - pr) * ka)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        if not labels:
            return
        for v in (0, 20, 40):
            text(img, f"${v}M" if v else "$0", "headline", 40, GREY, X, vy(v) - 20, ka, t=t)
        kml = ease_out(prog(t, .6, .3)) * (1 - prog(t, T["l2"] - .3, .3))
        text(img, "$40M machine", "display", 44, IVORY, xy(0) + 40, vy(COST) + 24, kml, t=t)
        text(img, "year", "headline", 40, GREY, X, VY0 + 18, ka, t=t)
        for yr in range(5):
            text(img, str(yr), "headline", 42, IVORY if yr <= year_done(t) else GREY, xy(yr), VY0 + 18, ka, anchor="c", t=t)

    def gapbar(img, t):
        """the committed year's gap as a lavender bar between the two lines; sliced into $2.5M quarters in L4 / L5"""
        k = year_done(t)
        if k == 0 or GAP[k] == 0:
            return
        if t > T["cta"] - .2:
            return
        moving = p_of(t) % 1 > 0 and p_of(t) < 4
        if moving:
            return
        x0, x1 = xy(k) - BARW / 2, xy(k) + BARW / 2
        y0, y1 = vy(book(k)), vy(taxv(k))
        kin = ease_out(prog(t, YLAND[k], .3))
        s, c = surface()
        rrect(c, x0, y0, x1, y1, 6); c.set_source_rgba(*rgba(LAV, .92 * kin)); c.fill()
        nsl = int(GAP[k] / 2.5)
        sl0 = SLICE1 if k == 1 else SLICE2 if k == 2 else None
        ksl = ease_out(prog(t, sl0, .5)) if sl0 else 0
        gold = [] if not sl0 else ([0] if k == 1 else [0, 1])
        flying = FLY1 if k == 1 else FLY2 if k == 2 else None
        if ksl > 0:
            h = (y1 - y0) / nsl
            for i in range(1, nsl):
                c.move_to(x0, y1 - i * h); c.line_to(x1, y1 - i * h)
                c.set_source_rgba(*rgba(INKD, .9 * ksl)); c.set_line_width(4); c.stroke()
            kg = ease_out(prog(t, sl0 + .6, .4))
            for i in gold:
                if flying and i == len(gold) - 1 and t >= flying[0]:
                    rrect(c, x0 + 2, y1 - (i + 1) * h + 2, x1 - 2, y1 - i * h - 2, 4)
                    c.set_source_rgba(*rgba(GOLD, .45 * kg)); c.fill_preserve()
                    c.set_dash([8, 6]); c.set_source_rgba(*rgba(GOLD, .95)); c.set_line_width(3); c.stroke(); c.set_dash([])
                    continue
                rrect(c, x0 + 2, y1 - (i + 1) * h + 2, x1 - 2, y1 - i * h - 2, 4)
                c.set_source_rgba(*rgba(GOLD, kg)); c.fill()
                if flying and t < flying[0] and kg > .5:
                    gp = .5 + .5 * math.sin(2 * math.pi * (t - sl0) / .7)
                    rrect(c, x0 - 4, y1 - (i + 1) * h - 4, x1 + 4, y1 - i * h + 4, 6)
                    c.set_source_rgba(*rgba(IVORY, .9 * gp)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        kl = kin * (1 - ksl)
        kl = kl * (ease_out(prog(t, T["gap3"] - .1, .3)) if k == 1 else 1)
        text(img, "gap", "headline", 36, INKD, xy(k), (y0 + y1) / 2 - 44, kl, anchor="c", shadow=None, t=t)
        text(img, f"${GAP[k]:.0f}M", "display", 42, INKD, xy(k), (y0 + y1) / 2 - 6, kl, anchor="c", shadow=None, t=t)
        if ksl > 0:
            kx = ease_out(prog(t, sl0 + .6, .4)) * (1 - prog(t, (flying[1] if flying else sl0) + .6, .3))
            lab = "x 25%" if k == 1 else "x 25%"
            text(img, lab, "display", 44, GOLD, x1 + 14, (y0 + y1) / 2 - 22, kx, t=t)

    def point_labels(img, t):
        k = year_done(t)
        if k in (0, 4) or t > T["cta"] - .2 or (p_of(t) % 1 > 0):
            return
        a = ease_out(prog(t, YLAND[k], .3))
        bx = xy(k) + BARW / 2 + 12
        kb = a * (ease_out(prog(t, T["thirty"] - .1, .3)) if k == 1 else 1)
        kt = a * (ease_out(prog(t, T["twenty3"] - .1, .3)) if k == 1 else 1)
        if k == 3:
            text(img, f"${book(k):.0f}M", "display", 42, SKY, xy(k) - 30, vy(book(k)) - 64, kb, anchor="c", t=t)
        else:
            text(img, f"${book(k):.0f}M", "display", 42, SKY, bx, vy(book(k)) - 46, kb, t=t)
        ty = vy(taxv(k)) + 6 if taxv(k) > 0 else vy(0) - 52
        text(img, f"${taxv(k):.0f}M" if taxv(k) else "$0", "display", 42, CORAL, bx, ty, kt, t=t)

    def column(img, t):
        """the DTL column: committed tiles plus the one in flight (faded out for the recap)"""
        ka = 1 - prog(t, R0 - .4, .4)
        if ka <= 0:
            return
        if t > T["cta"] - .2:
            return
        s, c = surface()
        x0, y0, x1, y1 = tile_rect(1)
        rrect(c, COLX0 - 8, y0 - 8, COLX1 + 8, VY0 + 8, 12)
        c.set_source_rgba(*rgba(GOLD, .35 * ka)); c.set_line_width(3); c.set_dash([10, 7]); c.stroke(); c.set_dash([])
        n = tiles(t)
        inflight = [f for f in FLIGHTS if f[0] <= t < f[1]]
        stay = n
        for f in inflight:
            if f[2] == "out":
                stay = n - 1                                        # the leaving tile is drawn in flight
        for i in range(stay):
            x0, y0, x1, y1 = tile_rect(i)
            hl = 0
            if FLY2[0] - .4 <= t < FLY2[1] + .3 and i == 0:
                hl = .5 + .5 * math.sin(2 * math.pi * (t - FLY2[0]) / .6)
            grad_fill(c, x0, y0, x1, y1, GOLD, r=8)
            if hl:
                rrect(c, x0 - 4, y0 - 4, x1 + 4, y1 + 4, 10); c.set_source_rgba(*rgba(IVORY, hl)); c.set_line_width(4); c.stroke()
        labels = [(tile_rect(i), 1.0) for i in range(stay)]
        for a_, b_, kind, i in inflight:
            k = eio((t - a_) / (b_ - a_))
            if kind == "in":
                yr = 1 if i == 0 else 2
                gx0, gx1 = xy(yr) - BARW / 2, xy(yr) + BARW / 2
                h = (vy(taxv(yr)) - vy(book(yr))) / (GAP[yr] / 2.5)
                gy1 = vy(taxv(yr)) - i * h
                src = (gx0 + 2, gy1 - h + 2, gx1 - 2, gy1 - 2)
                dst = tile_rect(i)
                arc = 0
                r_ = [lerp(src[q], dst[q], k) for q in range(4)]
                r_[1] += arc; r_[3] += arc
                grad_fill(c, *r_, GOLD, r=6)
                labels.append((r_, k))
            else:
                src = tile_rect(i)
                cx_, cy_ = (src[0] + src[2]) / 2, (src[1] + src[3]) / 2
                sc = 1 - .7 * k
                r_ = [cx_ - (src[2] - src[0]) / 2 * sc, cy_ - (src[3] - src[1]) / 2 * sc + 40 * k, cx_ + (src[2] - src[0]) / 2 * sc, cy_ + (src[3] - src[1]) / 2 * sc + 40 * k]
                grad_fill(c, *r_, lerp_c(GOLD, CORAL, k), a=1 - .55 * k, r=8)   # visible until the landing frame
                labels.append((r_, 1 - k))
        img[:] = over(img, s)
        for (x0, y0, x1, y1), a in labels:
            if a > .35 and (y1 - y0) > 50 and x1 <= 860:
                text(img, "$2.5M", "display", 38, INKD, (x0 + x1) / 2, (y0 + y1) / 2 - 20, min(1, a), anchor="c", shadow=None, t=t)
        text(img, "DTL", "display", 48, GOLD, (COLX0 + COLX1) / 2, tile_rect(1)[1] - 76, ka, anchor="c", t=t)
        v = dtl_now(t)
        just = max([b_ for a_, b_, *_ in FLIGHTS if b_ <= t] or [-9])
        pop = 1 + .1 * math.sin(math.pi * prog(t, just, .35))
        if t < FLY1[1]:
            qp = .5 + .5 * math.sin(2 * math.pi * t / 1.0)
            text(img, "?", "display", int(48 + 10 * qp), GOLD, (COLX0 + COLX1) / 2, tile_rect(1)[1] - 136, 1.0, anchor="c", t=t)
        else:
            text(img, f"${v:g}M" if v else "$0", "display", int(42 * pop), GOLD, (COLX0 + COLX1) / 2, tile_rect(1)[1] - 130, ka, anchor="c", t=t)

    def pills(img, t):
        """the hook's two options; resolved on the year-1 DTL landing"""
        a = 1.0 * (1 - prog(t, T["l5"] - .2, .4))
        if a <= 0:
            return
        res = t >= FLY1[1]
        kres = ease_out(prog(t, FLY1[1], .3))
        yb, ph = 498, 80
        for i, lab in enumerate(("$2.5M", "$5M")):
            x0 = X + i * 380 + (1 - ease_out(prog(t, .05 + .15 * i, .45))) * (70 if i else -70)
            if res and i == 1:
                x0 += 12 * math.sin(2 * math.pi * (t - T["not5"]) / .16) * max(0, 1 - prog(t, T["not5"] - .1, .9)) * (t > T["not5"] - .1)
            kk = T["q25"] if i == 0 else T["q5"]
            pul = 0 if res else max(math.sin(math.pi * min(1, prog(t, kk - .1, .8))), .3 + .3 * math.sin(2 * math.pi * t / 1.2 + i * math.pi))
            win = res and i == 0
            s, c = surface()
            rrect(c, x0, yb, x0 + 352, yb + ph, 38)
            c.set_source_rgba(*rgba(GOLD if win else (52, 60, 86), .96 * a)); c.fill_preserve()
            c.set_source_rgba(*rgba(GOLD if i == 0 else CORAL, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if res and i == 1:
                c.move_to(x0 + 50, yb + ph / 2); c.line_to(x0 + 50 + 252 * kres, yb + ph / 2)
                c.set_source_rgba(*rgba(CORAL, a)); c.set_line_width(7); c.stroke()
            if win:
                cx, cy = x0 + 300, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            text(img, lab, "display", 56, INKD if win else IVORY, x0 + 176, yb + 9, a, anchor="c", shadow=None, t=t)
        # under the pills: the inputs, then (once resolved) why $5M is wrong
        ki = 1 - kres
        s_ = "Machine $40M  |  tax rate 25%"
        text(img, s_, "headline", min(46, fit(s_, "headline", 46, TW)), IVORY, X, 594, ki * a, t=t)
        s_ = "$5M = 25% x all $20M, not the $10M gap"
        text(img, s_, "headline", min(46, fit(s_, "headline", 46, TW)), CORAL, X, 596, kres * a, t=t)

    def legend(img, t):
        a = 1.0
        if t > T["cta"] - .2:
            return
        hb = math.sin(math.pi * prog(t, T["books1"] - .1, 1.0)) + math.sin(math.pi * prog(t, T["four"] - .15, 1.1))
        ht = math.sin(math.pi * prog(t, T["taxr"] - .1, 1.0)) + math.sin(math.pi * prog(t, T["twoyr"] - .15, 1.1))
        s, c = surface()
        for x0, col, h in ((X, SKY, hb), (X + 388, CORAL, ht)):
            c.rectangle(x0, 674, 40, 8); c.set_source_rgba(*rgba(col, a)); c.fill()
            if h > 0:
                rrect(c, x0 - 10, 648, x0 + (370 if col == SKY else 300), 710, 14); c.set_source_rgba(*rgba(col, .25 * min(1, h) * a)); c.fill()
        img[:] = over(img, s)
        text(img, "Books: $10M/yr", "headline", 42, SKY, X + 52, 656, a, t=t)
        text(img, "Tax: 2 x $20M", "headline", 42, CORAL, X + 440, 656, a, t=t)

    def readout(img, t):
        if t > T["cta"] - .2:
            return
        k = year_done(t)
        rq = recap_q(t)
        if rq is not None:
            kr = int(rq + 1e-6)
            if kr >= 1:
                ka_ = 1 - prog(t, R1 + .3, .3)
                s_ = f"Year {kr}: gap ${GAP[kr]:.0f}M x 25% = ${DTL[kr]:g}M" if GAP[kr] else "Year 4: gap $0, DTL $0"
                text(img, s_, "display", min(50, fit(s_, "display", 50, TW)), GOLD, X, 1398, ka_, t=t)
        elif readout_ok(t) and not (p_of(t) % 1 > 0) and t < R0:
            land = max(b_ for b_ in [YLAND[k]] + [f[1] for f in FLIGHTS if f[1] <= t])
            a = ease_out(prog(t, land, .3))
            if k < 4:
                s_ = f"Gap ${GAP[k]:.0f}M x 25% = DTL ${DTL[k]:g}M"
            else:
                s_ = "Gap $0 = DTL $0"
            text(img, s_, "display", min(50, fit(s_, "display", 50, TW)), IVORY, X, 1398, a * (1 - prog(t, T["same"] - .5, .3)), t=t)
        # paid back: under the readout while a tile leaves and after
        kt = ease_out(prog(t, T["same"] + .2, .4))
        if kt > 0:
            s_ = "Same total tax, just later."
            text(img, s_, "display", min(50, fit(s_, "display", 50, TW)), GOLD, X, 1398, kt, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        ap = lambda k_: ease_out(prog(t, k_ - .1, .25))
        def line(s_, col, y, a, sz=80):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "INTERVIEW Q  |  HYPOTHETICAL", "headline", 44, GOLD, X, 244, a, t=t)
            line("Deferred tax liability", IVORY, 300, a)
            line("after year 1?", GOLD, 390, a)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("One machine,", IVORY, 300, a)
            line("two speeds", GOLD, 390, a * ap(T["l2"] + .5))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("After year 1:", IVORY, 300, a)
            line("a $10M gap", LAV, 390, a * ap(T["gap3"]))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("Less tax now,", IVORY, 300, a)
            if t < T["sheet"] - .1:
                line("owed later", GOLD, 390, a * ap(T["later"]))
            else:
                line("a liability", GOLD, 390, a * ap(T["sheet"]))
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("Year 2: gap $20M", IVORY, 300, a)
            line("DTL $5M", GOLD, 390, a * ap(FLY2[1] - .1))
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            line("Tax deductions stop,", IVORY, 300, a)
            if t < YLAND[3] - .1:
                line("the gap closes", CORAL, 390, a * ap(T["keep"]))
            else:
                line("tax paid back", CORAL, 390, a * ap(YLAND[3]))
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("DTL = the gap", IVORY, 300, a)
            line("x the tax rate", GOLD, 390, a)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        r_ = "DTL = (book value - tax basis)"
        text(img, r_, "display", min(54, fit(r_, "display", 54, TW)), LAV, X, 560, k2, t=t)
        text(img, "x tax rate", "display", 54, LAV, X, 628, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .7, .3))
        q_ = "Hypothetical: one machine, one 25% rate."
        text(img, q_, "headline", min(44, fit(q_, "headline", 44, TW)), GREY, X, 712, k3, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 14

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.75, .55, .4], np.float32), 0, 255).astype(np.uint8)
        img = base.copy()
        if t < T["cta"] - .1:
            chart(img, t)
            gapbar(img, t)
            point_labels(img, t)
            column(img, t)
            legend(img, t)
            pills(img, t)
            readout(img, t)
            header(img, t)
        else:
            sub = base.copy()
            tt = T["cta"] - .2
            chart(sub, tt, False)
            k = ease_out(prog(t, T["cta"] - .1, .4))
            img[:] = cv2.addWeighted(base, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, yland=[round(x, 2) for x in YLAND[1:]],
                flights=[(round(a, 2), round(b, 2), k, i) for a, b, k, i in FLIGHTS])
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

    events = [(0.0, "glow", .5), (T["q25"], "type", .3), (T["q5"], "type", .3), (T["four"], "slide", .3), (T["twoyr"], "slide", .3)]
    events += [(YLAND[1], "lock", .35), (T["gap3"], "paper", .3), (SLICE1, "type", .35), (FLY1[1], "stamp", .45)]
    events += [(YLAND[2], "lock", .35), (SLICE2, "type", .35), (FLY2[1], "stamp", .45)]
    events += [(YLAND[3], "creak", .35), (YLAND[4], "settle", .45), (T["times"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (FLY1[1] - .9, FLY1[1] - .2))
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
