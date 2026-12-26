"""Breakeven units in a consulting case: divide by contribution, not by price (RESERVE, built 26 Dec 2026 05:49 ET
run; Gazette constitution v1.0; pillar D, consulting).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Breakeven units: fixed costs $600k, price $50, variable cost $30. The trap divides by price (12,000 units); the
   answer divides by the $20 contribution (30,000). Binary numeric opening, a paid-off trap (at 12,000 units revenue is
   $600k but only $240k of the fixed costs is covered), a repeatable formula and a price-change follow-up (at $60,
   20,000 units), the classic consulting-case follow-up. Never used (topics.md: operating leverage 17 Nov is a
   different lesson). 47.
2. Market sizing of a product line: needs many assumptions, no single verifiable answer. 34.
3. Price up 10%, volume down 10%: used 29 Nov. Rejected.
4. Payback period vs NPV: a pillar C lesson, and the reserve already holds a pillar C Reel. 38.
5. Customer lifetime value: more assumptions (churn, margin, discounting) than 45 s allows. 36.
Share reason: case interviews ask "what's breakeven?" and the price-division slip is the common one; a friend with a
consulting or banking superday gets the rule as one picture.
Creative distance (repetition register, last ten rows): no tank, beam, window, tiles on an EV track, column, ruler,
glass, ring or share tower. Hero object: a COIN SPLITTER feeding a RENT ROLL: each $50 coin is cut, the $30 shard
leaves for the suppliers, the $20 chip slots into a grid of thirty $20k slots that IS the fixed cost. New palette
(espresso and copper).

MODEL (hypothetical; locked): one batch = 1,000 units. Fixed costs $600k = 30 slots of $20k. Price $50, variable $30,
contribution $20 a unit = $20k a batch. Batch b fills slot b. At 12 batches: revenue $600k, covered $240k (12 slots),
uncovered $360k. At 30 batches: covered $600k: breakeven 30,000 units. Price $60: contribution $30 = $30k a batch:
20 slots of $30k, 20,000 units. Every counter counts LANDED chips, so numbers move only in step with the graphic.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 40 px or more. No real images.

    python3 build/studio/breakeven.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (250, 242, 232), (206, 186, 168)
BG0, BG1 = (56, 34, 22), (16, 9, 5)                     # espresso: distinct from wine, violet, slate, forest, indigo, teal
COPPER, GOLD, MINT, CORAL = (236, 150, 86), (255, 206, 98), (116, 228, 180), (255, 124, 104)
INKD = (34, 18, 8)

FIXED, PRICE, VAR = 600, 50, 30                         # $k, $, $
CONTR = PRICE - VAR
N1 = FIXED // CONTR                                      # 30 batches of 1,000 units
TRAP = FIXED // PRICE                                    # 12 (thousand units): the price-division slip
PRICE2 = 60
N2 = FIXED // (PRICE2 - VAR)                             # 20
assert (CONTR, N1, TRAP, N2) == (20, 30, 12, 20) and TRAP * CONTR == 240 and TRAP * PRICE == 600

X, TW = 124, 736
COLS = 10
GX0, GP = 130, 72                                        # slot grid: 10 columns, pitch 72 (x 130 to 850)
GY0 = 958                                                # first row top
SS = 62                                                  # slot size
STAGE = (470, 700)                                       # where coins are cut

AUDIT = []


def text(img, s, role, size, color, x, y, alpha=1.0, anchor="l", shadow="dark", t=None):
    w = C.text(img, s, role, size, color, x, y, alpha, anchor=anchor, shadow=shadow)
    if AUDIT is not None and alpha > .05 and s:
        x0 = x - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        AUDIT.append((t, s, round(x0), round(x0 + w), round(y), round(y + size), size))
    return w


def money(k):
    """$k figures: $600k, $1.5M"""
    return f"${k / 1000:g}M" if k >= 1000 else f"${k}k"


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


def slot_xy(k, n):
    """centre of slot k in a grid of n slots (30: 3 rows of 10; 20: 2 rows of 10, taller)"""
    rows = n // COLS
    hh = (3 * GP) / rows
    return GX0 + (k % COLS) * GP + SS / 2, GY0 + (k // COLS) * hh + (hh - (GP - SS)) / 2, hh - (GP - SS)


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(490, 900, 40, 490, 900, 780)
    g.add_color_stop_rgba(0, *rgba((170, 96, 50), .20)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, W, 60):
        c.move_to(k, 0); c.line_to(k, H); c.set_source_rgba(1, 1, 1, .016); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["breakeven"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["fixed"] = w("L1", "fixed"); T["price"] = w("L1", "price"); T["var"] = w("L1", "variable")
    T["o12"] = w("L1", "twelve"); T["o30"] = w("L1", "thirty", 1)
    T["l2"] = L["L2"]["a"]; T["sells"] = w("L2", "sells"); T["cut"] = w("L2", "thirty"); T["left"] = w("L2", "twenty")
    T["l3"] = L["L3"]["a"]; T["thousand"] = w("L3", "thousand"); T["slot"] = w("L3", "slot"); T["l3e"] = L["L3"]["b"]
    T["l4"] = L["L4"]["a"]; T["rev"] = w("L4", "revenue"); T["only"] = w("L4", "only"); T["l4e"] = L["L4"]["b"]
    T["l5"] = L["L5"]["a"]; T["keep"] = w("L5", "selling"); T["all"] = w("L5", "all"); T["be"] = w("L5", "breakeven")
    T["l6"] = L["L6"]["a"]; T["div"] = w("L6", "divided"); T["notp"] = w("L6", "price")
    T["l7"] = L["L7"]["a"]; T["sixty"] = w("L7", "sixty"); T["contr7"] = w("L7", "contributes"); T["falls"] = w("L7", "falls")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the chip model: batch b is cut at cut[b] and its chip lands in slot b at land[b]
    FLY = .5
    cut = [T["cut"]]                                                     # batch 0: the slow demo
    land = [T["slot"] + .1]
    a0, a1 = T["l3e"] + .1, T["rev"] - .4                                # batches 1..11 before "revenue"
    for b in range(1, TRAP):
        cut.append(a0 + (a1 - a0 - FLY) * (b - 1) / (TRAP - 2)); land.append(cut[-1] + FLY)
    b0, b1 = T["keep"] - .1, T["all"] + .2                               # batches 12..29 while "keep selling ... all"
    for b in range(TRAP, N1):
        cut.append(b0 + (b1 - b0 - FLY) * (b - TRAP) / (N1 - TRAP - 1)); land.append(cut[-1] + FLY)
    c0, c1 = T["contr7"] + .2, T["falls"] + .9                           # price $60: 20 batches into 20 slots of $30k
    cut2 = [c0 + (c1 - c0 - FLY) * b / (N2 - 1) for b in range(N2)]
    land2 = [x + FLY for x in cut2]
    assert land[TRAP - 1] < T["rev"], (land[TRAP - 1], T["rev"])
    assert land[-1] < T["be"] + .05, (land[-1], T["be"])
    PH2 = T["l7"] + .1                                                   # the grid re-slots for the $60 case

    def landed(t):
        if t >= PH2:
            return sum(1 for x in land2 if t >= x), 2
        return sum(1 for x in land if t >= x), 1

    def coin(c, x, y, r, col, a):
        c.arc(x, y, r, 0, 2 * math.pi)
        g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r)
        g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 250, 230), .35), a)); g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .25), a))
        c.set_source(g); c.fill()

    def stage(img, t):
        """the cutter: each batch's coin arrives, splits; the coral shard leaves right, the mint chip flies to its slot"""
        s, c = surface()
        n_slots = N1 if t < PH2 else N2
        seq = [(cut[b], land[b], b, N1, PRICE) for b in range(N1)] if t < PH2 else [(cut2[b], land2[b], b, N2, PRICE2) for b in range(N2)]
        labels = []
        for k_, (tc, tl_, b, n, pr) in enumerate(seq):
            demo = (t < PH2 and b == 0)
            t_in = (T["sells"] - .2) if demo else tc - .35
            if t < t_in or t > tl_ + .6:
                continue
            R = 92 if demo else 40
            xs, ys = STAGE
            if t < tc:                                   # arriving from above
                u = eio(prog(t, t_in, .35 if not demo else .4))
                coin(c, xs, lerp(560, ys, u), R, GOLD, u)
                if demo:
                    labels.append(("$50", xs, ys - 34, 64, INKD, u))
                continue
            u = prog(t, tc, .6 if demo else .4)          # the split: coral shard right and down, out of frame
            fv = VAR / pr                                # the shard's share of the coin
            xr = lerp(xs, 760 if demo else 820, eio(u)); yr = ys + 120 * u * u
            ar = (1 - prog(t, tc + (.9 if demo else .35), .3))
            if ar > 0:
                coin(c, xr, yr, R * math.sqrt(fv), CORAL, ar)
                if demo:
                    labels.append(("$30", xr, yr - 30, 54, INKD, ar))
            # the mint chip: rests at the stage (demo: until "slot"), then flies to slot b
            sx, sy, sh = slot_xy(b, n)
            rc = R * math.sqrt(1 - fv)
            if t < tl_ - FLY:
                coin(c, xs - (40 if demo else 0) * eio(u), ys, rc, MINT, 1)
                if demo:
                    labels.append(("$20", xs - 40 * eio(u), ys - 28, 50, INKD, eio(u)))
            elif t < tl_:
                v = eio((t - (tl_ - FLY)) / FLY)
                x0_ = xs - (40 if demo else 0)
                coin(c, lerp(x0_, sx, v), lerp(ys, sy, v) - 60 * math.sin(math.pi * v), lerp(rc, 22, v), MINT, 1)
        img[:] = over(img, s)
        for lab, x, y, sz, col, a in labels:
            text(img, lab, "display", sz, col, x, y, a, anchor="c", shadow=None, t=t)
        # stage captions (the demo)
        kd = ease_out(prog(t, T["cut"] - .1, .3)) * (1 - prog(t, T["l4"] - .3, .25))
        if kd > 0:
            text(img, "to suppliers", "headline", 44, CORAL, 856, 598, kd, anchor="r", t=t)
        kc = ease_out(prog(t, T["left"] - .1, .3)) * (1 - prog(t, T["l4"] - .3, .25))
        if kc > 0:
            text(img, "contribution", "headline", 44, MINT, X, 598, kc, t=t)
        kx = ease_out(prog(t, T["thousand"] - .1, .3)) * (1 - prog(t, T["l4"] - .3, .25))
        if kx > 0:
            text(img, "x 1,000 units = 1 slot", "headline", 44, MINT, X, 770, kx, t=t)

    def grid(img, t):
        s, c = surface()
        n_land, ph = landed(t)
        n = N1 if ph == 1 else N2
        val = 20 if ph == 1 else 30
        kg = ease_out(prog(t, T["fixed"] - .1, .4)) * (1 - prog(t, T["cta"] - .3, .3))
        if ph == 2:
            kg *= ease_out(prog(t, PH2, .4))
        # rent-roll frame
        rrect(c, GX0 - 12, GY0 - 14, GX0 + COLS * GP + 2, GY0 + 3 * GP + 4, 16)
        c.set_source_rgba(*rgba(COPPER, .7 * kg)); c.set_line_width(4); c.stroke()
        unc = ease_out(prog(t, T["only"] - .1, .3)) * (1 - prog(t, T["l5"] - .2, .3))
        for k in range(n):
            x, y, sh = slot_xy(k, n)
            filled = k < n_land
            rrect(c, x - SS / 2, y - sh / 2, x + SS / 2, y + sh / 2, 10)
            if filled:
                fresh = 1 - prog(t, (land if ph == 1 else land2)[k], .3)
                g = cairo.LinearGradient(0, y - sh / 2, 0, y + sh / 2)
                col = lerp_c(MINT, (250, 255, 245), .6 * fresh)
                g.add_color_stop_rgba(0, *rgba(col, kg)); g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), kg))
                c.set_source(g); c.fill()
            else:
                c.set_source_rgba(*rgba((255, 255, 255), .05 * kg)); c.fill_preserve()
                pul = .5 + .5 * math.sin(2 * math.pi * (t - T["only"]) / 1.0)
                c.set_source_rgba(*rgba(lerp_c(COPPER, CORAL, unc), (.45 + .5 * unc * pul) * kg)); c.set_line_width(2 + 2 * unc); c.stroke()
        # breakeven stamp: the full frame glows
        kb = ease_out(prog(t, T["be"] - .1, .3)) * (1 - prog(t, T["l7"] - .2, .3))
        kb2 = ease_out(prog(t, land2[-1], .3)) * (1 - prog(t, T["cta"] - .3, .3)) if ph == 2 else 0
        kk = max(kb, kb2)
        if kk > 0:
            rrect(c, GX0 - 18, GY0 - 20, GX0 + COLS * GP + 8, GY0 + 3 * GP + 10, 20)
            c.set_source_rgba(*rgba(GOLD, .95 * kk)); c.set_line_width(6); c.stroke()
        img[:] = over(img, s)
        text(img, "FIXED COSTS $600k", "headline", 48, COPPER, X, GY0 - 124, kg, t=t)
        text(img, f"1 slot = ${val}k of contribution", "headline", 44, GREY, X, GY0 - 70, kg, t=t)

    def board(img, t):
        n_land, ph = landed(t)
        if t < T["l3"] or t >= T["cta"] - .1:
            return
        a = ease_out(prog(t, T["l3"], .3)) * (1 - prog(t, T["cta"] - .3, .2))
        pr = PRICE if ph == 1 else PRICE2
        val = 20 if ph == 1 else 30
        y0 = GY0 + 3 * GP + 40
        text(img, "UNITS", "headline", 46, GREY, X, y0, a, t=t)
        text(img, f"{n_land * 1000:,}", "display", 76, IVORY, X, y0 + 48, a, t=t)
        kr = a * ease_out(prog(t, T["rev"] - .1, .25))
        text(img, "REVENUE", "headline", 46, GREY, 856, y0, kr, anchor="r", t=t)
        text(img, money(n_land * pr), "display", 76, GOLD, 856, y0 + 48, kr, anchor="r", t=t)
        kv = a * ease_out(prog(t, T["only"] - .2, .25))
        text(img, f"COVERED {money(n_land * val)} of $600k", "headline", 50, MINT, X, y0 + 136, kv, t=t)

    def pills(img, t, yb, a, resolved):
        ph = 100
        for i, lab in enumerate(("12,000", "30,000")):
            x0 = 124 + i * 370
            kk = T["o12"] if i == 0 else T["o30"]
            pul = 0 if resolved else math.sin(math.pi * min(1, prog(t, kk - .1, .8)))
            pin = ease_out(prog(t, T["o12"] - .6 + .3 * i, .3)) if not resolved else 1.0
            win = resolved and i == 1
            y0 = yb + 40 * (1 - pin)
            sub, cc = surface()
            rrect(cc, x0, y0, x0 + 350, y0 + ph, 34)
            cc.set_source_rgba(*rgba(GOLD if win else ((92, 56, 34) if pul < .01 else (130, 82, 50)), .96 * a * pin)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(CORAL if i == 0 else GOLD, (.6 + .4 * pul) * a * pin)); cc.set_line_width(4 + 3 * pul); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 72, INKD if win else IVORY, x0 + 175, y0 + 12, a * pin, anchor="c", shadow=None, t=t)
            if resolved and i == 0:
                sub, cc = surface()
                cc.move_to(x0 + 40, y0 + ph / 2); cc.line_to(x0 + 310, y0 + ph / 2)
                cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
                img[:] = over(img, sub)
                text(img, "$600k / $50", "headline", 46, CORAL, x0 + 175, y0 + ph + 10, a, anchor="c", t=t)
            if resolved and i == 1:
                text(img, "$600k / $20", "headline", 46, GOLD, x0 + 175, y0 + ph + 10, a, anchor="c", t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        def two(l1, c1, l2, c2, a, a2=None, s1=88, s2=88):
            text(img, l1, "display", FF(l1, s1), c1, X, 250, a, t=t)
            text(img, l2, "display", FF(l2, s2), c2, X, 356, a if a2 is None else a2, t=t)
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            k_ = "CONSULTING CASE  |  HYPOTHETICAL"
            text(img, k_, "headline", min(46, fit(k_, "headline", 46, TW)), MINT, X, 244, a, t=t)
            text(img, "Fixed costs $600k", "display", FF("Fixed costs $600k", 84), IVORY, X, 296, a * ease_out(prog(t, T["fixed"] - .1, .25)), t=t)
            s_ = "Price $50, variable cost $30"
            text(img, s_, "headline", min(58, fit(s_, "headline", 58, TW)), GOLD, X, 394, a * ease_out(prog(t, T["price"] - .1, .25)), t=t)
            text(img, "Breakeven units?", "display", 72, IVORY, X, 464, a * ease_out(prog(t, T["o12"] - .8, .25)), t=t)
            pills(img, t, 560, a, False)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            two("Each unit: $50", GOLD, "$30 to suppliers", CORAL, a, a * ease_out(prog(t, T["cut"] - .1, .25)))
            text(img, "$20 left", "display", 88, MINT, X, 462, a * ease_out(prog(t, T["left"] - .1, .25)), t=t)
        elif t < T["l4"] - .1:
            two("Only the $20", MINT, "pays the fixed costs.", IVORY, seg(T["l3"], T["l4"]))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            two("12,000 units:", IVORY, "revenue $600k", GOLD, a, a * ease_out(prog(t, T["rev"] - .1, .25)))
            text(img, "but covered: $240k", "display", FF("but covered: $240k", 80), CORAL, X, 462, a * ease_out(prog(t, T["only"] - .1, .25)), t=t)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            two("30,000 units:", IVORY, "all 30 slots full", MINT, a, a * ease_out(prog(t, T["all"] - .1, .25)))
            text(img, "BREAKEVEN", "display", 96, GOLD, X, 462, a * ease_out(prog(t, T["be"] - .1, .2)), t=t)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            text(img, "Breakeven units =", "display", FF("Breakeven units =", 84), IVORY, X, 250, a, t=t)
            text(img, "fixed costs / contribution", "display", FF("fixed costs / contribution", 84), GOLD, X, 346, a * ease_out(prog(t, T["div"] - .1, .25)), t=t)
            text(img, "$600k / $20 = 30,000", "display", FF("$600k / $20 = 30,000", 76), MINT, X, 440, a * ease_out(prog(t, T["div"] + .4, .25)), t=t)
            text(img, "not / price", "display", 68, CORAL, X, 524, a * ease_out(prog(t, T["notp"] - .2, .25)), t=t)
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            two("Price $60:", IVORY, "contribution $30", MINT, a, a * ease_out(prog(t, T["contr7"] - .1, .25)))
            text(img, "$600k / $30 = 20,000", "display", FF("$600k / $30 = 20,000", 76), GOLD, X, 462, a * ease_out(prog(t, land2[-1] - .05, .25)), t=t)

    def resolved_pills(img, t):
        a = ease_out(prog(t, T["l6"] - .2, .3)) * (1 - prog(t, T["l7"] - .3, .2))
        if a > 0:
            pills(img, t, 640, a, True)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(84, fit("Send this to a friend", "display", 84, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 84, GOLD, X, 342, ac, t=t)
        text(img, "coming up.", "display", 84, GOLD, X, 434, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        s_ = "Divide by $20, not $50."
        text(img, s_, "display", min(68, fit(s_, "display", 68, TW)), MINT, X, 534, k2, t=t)
        s_ = "Hypothetical example."
        text(img, s_, "headline", 48, GREY, X, 640, ac * ease_out(prog(t, T["cta"] + .8, .3)), t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 20

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.1)), int(200 + 120 * math.cos(t / 3.7))
        img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.35, .6, 1.0], np.float32), 0, 255).astype(np.uint8)
        grid(img, t)
        if T["l6"] - .3 < t < T["l7"]:
            resolved_pills(img, t)
        else:
            stage(img, t)
        board(img, t)
        header(img, t)
        cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()},
                land_trap=round(land[TRAP - 1], 2), land_last=round(land[-1], 2), land2_last=round(land2[-1], 2))
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 40]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"be_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["o12"], "type", .3), (T["o30"], "type", .3)]
    events += [(cut[0], "paper", .35)] + [(land[b], "clink", .14 if b else .3) for b in range(N1)]
    events += [(T["only"], "creak", .35), (T["be"], "stamp", .45), (T["div"], "lock", .35)]
    events += [(PH2, "slide", .35)] + [(x, "clink", .12) for x in land2] + [(land2[-1] + .05, "lock", .35), (T["cta"], "settle", .35)]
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
    ap.add_argument("--audit", action="store_true")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None, a.audit), indent=1, default=str))
