"""The terminal value glass (24 Dec 2026, slot A, Gazette constitution v1.0; pillar C, accounting and corporate finance).

CONCEPT GATE (five angles, scored 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation
potential, accuracy, payoff, shares, saves, follows; total of 55):
1. Terminal value share of a DCF: a $100M business, only $37.9M from the next five years (hypothetical, exact
   arithmetic). Stop: "worth $100M, but the next five years bring $38M?". Surprise: most value sits after the
   forecast even with zero growth. Reward: the TV-share answer and why a DCF is so sensitive to terminal assumptions.
   Different: no Reel has taught terminal value (NPV 23 Nov and the perpetuity choice 1 Dec taught discounting and a
   perpetuity's price, not the split of a DCF). Share: a friend prepping DCF questions. Works without animation:
   partly; the shrinking slices make it obvious. Score 47.
2. Buyback and EPS accretion at a fair price: close to the 26 Nov fair-price share issue (same moral). 36.
3. Mid-year convention: niche, weak hook. 31.
4. Inventory build and cash: the 12 Dec collection-days Reel has the same moral. 33.
5. Goodwill impairment and cash: the 18 Dec goodwill studio films (not posted) used it. 38.
Picked 1. "A viewer will send this to a friend with a DCF interview because it answers 'how much of a DCF is terminal
value, and why?' with one picture they can redraw on a whiteboard."

MODEL (hypothetical; locked; the only source of every number, label and graphic): unlevered free cash flow $10M a year
from year 1, forever, no growth, discount rate 10%. Present value of year n: 10 / 1.1^n (year 1 $9.09M, year 5
$6.21M). Years 1 to 5: $37.91M. Everything after year 5 (the terminal value, discounted to today): $62.09M. Total
10 / 0.10 = $100M of enterprise value. The glass is drawn at 8 px per $1M; a slice exists in the glass only once its
year has landed, and the readout, the year labels and the split labels change on that same frame.

HERO: a tall glass (VALUE TODAY) beside a shelf of identical gold $10M blocks (the future). SIGNATURE: each year's
block crosses to the glass and shrinks on the way, landing as a thinner slice (discounting made visible); after year 5
an endless stream of ever-smaller amber slices fills the top 62%. Payoff: "In a DCF, most of the value often sits
after the forecast." One closing ask on screen.

ATTENTION TIMELINE: 0 to 0.5 s full glass, $100M, the 5-year part lit, the rest a question mark (premise on screen);
6 s the glass drains (rewind); 6 to 11 s the five identical blocks, "worth less today"; 12 to 15 s five slices land,
each thinner; 16.5 to 19.6 s the stream fills the rest, readout reaches $100M; 20 s the split 38% / 62% commits;
22 s the payoff; 26.4 s the ask; 29.4 s end.

LAYOUT (Instagram-safe, Pietro 23 Dec): essential text and art inside x 120 to 900, y 240 to 1500. No real images.

    python3 build/studio/tvglass.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F
CTA = "Send this to a friend with a Superday coming up."

# palette (RGB): aubergine night, mint for the forecast years, amber for the terminal value, cream-gold future blocks
IVORY, GREY, MINT, AMBER, CREAM, INKD = (244, 240, 232), (186, 178, 200), (104, 222, 196), (250, 166, 80), (240, 214, 150), (40, 26, 30)
MINT_D, AMBER_D = (36, 120, 108), (150, 78, 26)

R, CF, NTAIL = .10, 10.0, 30
PX = 8.0                                  # px per $1M in the glass
GX0, GX1, GBOT = 130, 390, 1440           # glass interior
GTOP = GBOT - 100 * PX                    # 640: $100M
BX0, BX1, BH = 580, 890, 80               # the future shelf: $10M at face value = 80 px


def pv(n):
    return CF / (1 + R) ** n


def slices():
    """(label, pv, kind) in landing order: years 1..30, then everything after year 30 as one slab."""
    out = [(f"YEAR {n}", pv(n), "fc" if n <= 5 else "tv") for n in range(1, NTAIL + 1)]
    out.append(("YEAR 31 TO FOREVER", CF / R / (1 + R) ** NTAIL, "tv"))
    return out


SL = slices()
assert abs(sum(s[1] for s in SL) - 100) < 1e-9
G2 = .02                                            # sensitivity: 2% growth after year 5 (hypothetical)
BUMP = CF * (1 + G2) / (R - G2) / (1 + R) ** 5 - CF / R / (1 + R) ** 5     # extra PV: 79.167 - 62.092 = 17.075
FC = sum(s[1] for s in SL if s[2] == "fc")          # 37.908
TV = sum(s[1] for s in SL if s[2] == "tv")          # 62.092
assert abs(100 + BUMP - 117.0753) < 1e-3


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def m1(x):
    return f"${x:.1f}M"


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba((34, 22, 44))); g.add_color_stop_rgba(.55, *rgba((22, 16, 32))); g.add_color_stop_rgba(1, *rgba((12, 10, 18)))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for x in range(0, W + 1, 40):                                    # a faint ledger grid
        c.move_to(x, 0); c.line_to(x, H); c.set_source_rgba(*rgba((120, 100, 160), .05 if x % 200 else .09)); c.stroke()
    for y in range(0, H + 1, 40):
        c.move_to(0, y); c.line_to(W, y); c.set_source_rgba(*rgba((120, 100, 160), .05 if y % 200 else .09)); c.stroke()
    g = cairo.RadialGradient(300, 1040, 40, 300, 1040, 700)             # a soft light behind the glass
    g.add_color_stop_rgba(0, *rgba((120, 90, 170), .22)); g.add_color_stop_rgba(1, *rgba((0, 0, 0), 0))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    base = np.zeros((H, W, 3), np.uint8)
    return over(base, s)


def rrect(c, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def mixc(a, b, k):
    return tuple(int(lerp(a[i], b[i], k)) for i in range(3))


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["tvglass"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(next=w("L1", "next"), makes=w("L2", "makes"), later=w("L2", "later"), at=w("L2", "less"), yr1=w("L2", "year", 1),
             y1=w("L2", "year"), nine=w("L2", "nine"), six=w("L2", "six"), every=w("L3", "everything"),
             terminal=w("L3", "terminal"), today=w("L3", "today"), sixty=w("L3", "sixty"), dcf=w("L4", "in"), most=w("L4", "most"), add=w("L5", "add"), grow=w("L5", "growth"), same=w("L5", "same"), sev=w("L5", "seventeen"), more=w("L1", "more"))
    T["drain"] = tl["lines"]["L2"]["a"] - .35
    T["shelf"] = T["makes"] - .1
    T["cta"] = tl["lines"]["L5"]["b"] + .05
    T["bulge"] = T["sev"]                                          # the +2% growth slab commits on "seventeen"
    # landing schedule: year 1 lands on "nine", year 5 on "six"; the tail streams from "Everything" to "Today"
    land = [T["nine"]] + [lerp(T["nine"], T["six"], k / 4) for k in range(1, 5)]
    fly = [T["yr1"] - .05] + [land[k] - .5 for k in range(1, 5)]
    ntail = len(SL) - 5
    for j in range(ntail - 1):                                        # years 6..30 accelerate into a stream
        u = j / (ntail - 2)
        st = T["every"] + .05 + 2.25 * (1 - (1 - u) ** 1.6)
        fly.append(st); land.append(st + .42 - .12 * u)
    fly.append(T["today"] - .7); land.append(T["today"])               # everything after year 30 lands on "Today"
    T["split"] = land[-1]
    LAND, FLY = land, fly

    def landed(t):
        return sum(1 for x in LAND if t >= x)

    # glass slots (y of each slice's top and bottom), stacked from the bottom in landing order
    slot, y = [], GBOT
    for _, v, _ in SL:
        slot.append((y - v * PX, y)); y -= v * PX

    BG = background()

    def shelf_y(k):                                                   # face-value $10M blocks for years 1..5
        y1 = GBOT - k * (BH + 12)
        return y1 - BH, y1

    def draw(t):
        img = BG.copy()
        s, c = surface()
        hook = t < T["drain"] + .5
        # ---- the glass
        c.set_line_width(4)
        rrect(c, GX0 - 10, GTOP - 30, GX1 + 10, GBOT + 10, 22); c.set_source_rgba(*rgba((210, 220, 255), .07)); c.fill_preserve()
        c.set_source_rgba(*rgba((220, 228, 255), .55)); c.stroke()
        c.move_to(GX0 + 8, GTOP - 10); c.line_to(GX0 + 8, GBOT - 14); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(6); c.stroke()
        for v in range(10, 101, 10):                                    # $10M ticks on the left wall
            yy = GBOT - v * PX
            c.move_to(GX0 - 10, yy); c.line_to(GX0 - 10 - (16 if v % 50 == 0 else 9), yy)
            c.set_source_rgba(*rgba((220, 228, 255), .45)); c.set_line_width(2); c.stroke()
        c.set_dash([10, 8]); c.move_to(GX0 - 4, GTOP); c.line_to(GX1 + 4, GTOP)
        c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(2); c.stroke(); c.set_dash([])
        # ---- slices in the glass
        if hook:
            dk = prog(t, T["drain"], .5)                                # the rewind empties from the top
            n_show = len(SL) - int(round(eio(dk) * len(SL)))
            lit = 1.0                                                    # the premise is complete on frame 0
            idx = range(n_show)
        else:
            idx = range(landed(t))
            lit = 0
        for i in idx:
            y0, y1 = slot[i]
            kind = SL[i][2]
            col = MINT if kind == "fc" else AMBER
            if kind == "tv" and not hook:                                # "most of the value": the terminal part glows
                col = mixc(col, (255, 230, 190), .45 * math.sin(math.pi * prog(t, T["most"] - .1, .9)))
            if hook:                                                    # one neutral glass: the split is the question, not shown
                col = (118, 104, 140)
                pk = prog(t, T["next"] + .02 * i, .6)                   # one light sweeps up the whole glass
                col = mixc(col, (200, 190, 230), .5 * math.sin(math.pi * pk))
            gap = 2 if y1 - y0 > 6 else 0
            c.rectangle(GX0, y0 + gap / 2, GX1 - GX0, max(1, y1 - y0 - gap)); c.set_source_rgba(*rgba(col, .92)); c.fill()
            if y1 - y0 > 8:
                c.move_to(GX0, y0 + gap / 2 + 1.5); c.line_to(GX1, y0 + gap / 2 + 1.5); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(2); c.stroke()
        # ---- the future shelf: five identical $10M blocks (years 1..5), then the stream
        sh = ease_out(prog(t, T["shelf"], .45)) if not hook else 0
        flying = []
        for k in range(len(SL)):
            if FLY[k] <= t < LAND[k]:
                flying.append(k)
        if sh > 0:
            for k in range(5):
                if t >= FLY[k]:
                    continue
                y0, y1 = shelf_y(k)
                a = ease_out(prog(t, T["shelf"] + .08 * k, .35))
                yo = 40 * (1 - a)
                dimk = (1 - pv(k + 1) / CF) * 1.5 * eio(prog(t, T["later"] + .1 * k, .5))   # later years look worth less
                rrect(c, BX0, y0 + yo, BX1, y1 + yo, 10); c.set_source_rgba(*rgba(mixc(CREAM, (120, 96, 70), dimk), a)); c.fill()
                rrect(c, BX0, y0 + yo, BX1, y1 + yo, 10); c.set_source_rgba(*rgba((255, 246, 220), .8 * a)); c.set_line_width(2); c.stroke()
            # the dotted "forever" above the shelf
            if t < T["every"]:
                for d in range(4):                                      # the dots keep rising: forever
                    dy = d * 26 + (t * 26) % 26
                    c.arc((BX0 + BX1) / 2, shelf_y(4)[0] - 30 - dy, 6, 0, 2 * math.pi)
                    c.set_source_rgba(*rgba(CREAM, .75 * sh * max(0, 1 - dy / 100))); c.fill()
        for k in flying:
            u = (t - FLY[k]) / (LAND[k] - FLY[k])
            src = shelf_y(k) if k < 5 else shelf_y(4)
            v = SL[k][1]
            h0, h1 = BH, v * PX
            hh = lerp(h0, h1, eio(min(1, u / .55)))                     # the press: the block shrinks first
            m = prog(u, .35, .65) ** 1.3                                 # then it crosses to the glass, arriving at speed
            my = prog(u, .35, .65) ** 2                                  # and drops in: it hits the stack on the commit frame
            ty0 = slot[k][0]
            cy = lerp((src[0] + src[1]) / 2, ty0 + h1 / 2, my) - 90 * math.sin(min(1, m * 1.15) * math.pi)
            cx = lerp((BX0 + BX1) / 2, (GX0 + GX1) / 2, m)
            col = mixc(CREAM, MINT if SL[k][2] == "fc" else AMBER, eio(min(1, u / .55)))
            bw = lerp(BX1 - BX0, GX1 - GX0, m)
            rrect(c, cx - bw / 2, cy - hh / 2, cx + bw / 2, cy + hh / 2, min(10, hh / 2)); c.set_source_rgba(*rgba(col)); c.fill()
            if hh > 6:                                                  # in transit: a bright rim until it lands
                rrect(c, cx - bw / 2, cy - hh / 2, cx + bw / 2, cy + hh / 2, min(10, hh / 2))
                c.set_source_rgba(1, 1, 1, .75); c.set_line_width(3); c.stroke()
            if k < 5 and u < .6:                                        # the face-value outline left behind
                y0, y1 = src
                c.set_dash([8, 6]); rrect(c, BX0, y0, BX1, y1, 10)
                c.set_source_rgba(*rgba(CREAM, .55 * (1 - u / .6))); c.set_line_width(2); c.stroke(); c.set_dash([])
        # the sensitivity beat: +2% growth after year 5 adds $17.1M on top of the glass (hypothetical)
        if t >= T["add"] - .1:
            ga = ease_out(prog(t, T["add"] - .1, .3))
            top = GTOP - BUMP * PX
            c.set_dash([10, 8]); rrect(c, GX0, top, GX1, GTOP, 8)
            c.set_source_rgba(*rgba(AMBER, .8 * ga)); c.set_line_width(3); c.stroke(); c.set_dash([])
            if t >= T["bulge"]:                                         # the slab exists only once committed
                rrect(c, GX0, top, GX1, GTOP - 2, 8); c.set_source_rgba(*rgba(mixc(AMBER, (255, 214, 150), .3), .92)); c.fill()
            elif t >= T["grow"]:                                        # in transit: rises from the stack with a bright rim
                u = eio(prog(t, T["grow"], T["bulge"] - T["grow"]))
                h = BUMP * PX * u
                rrect(c, GX0 + 6, GTOP - h, GX1 - 6, GTOP - 2, 8); c.set_source_rgba(*rgba(AMBER, .7)); c.fill_preserve()
                c.set_source_rgba(1, 1, 1, .75); c.set_line_width(3); c.stroke()
        # a slow light keeps passing over the glass
        g2 = (t / 1.8) % 1.0
        c.save(); c.rectangle(GX0, GTOP - 20, GX1 - GX0, GBOT - GTOP + 20); c.clip()
        yb = lerp(GBOT + 200, GTOP - 300, g2)
        gr = cairo.LinearGradient(0, yb - 120, 0, yb + 120)
        gr.add_color_stop_rgba(0, 1, 1, 1, 0); gr.add_color_stop_rgba(.5, 1, 1, 1, .13); gr.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.rectangle(GX0, GTOP - 20, GX1 - GX0, GBOT - GTOP + 20); c.set_source(gr); c.fill(); c.restore()
        img = over(img, s)

        # ---- typography on the shelf blocks and flights
        if sh > 0:
            for k in range(5):
                if t >= FLY[k]:
                    continue
                y0, y1 = shelf_y(k)
                a = ease_out(prog(t, T["shelf"] + .08 * k, .35)); yo = 40 * (1 - a)
                text(img, f"YEAR {k + 1}", "headline", 34, INKD, BX0 + 22, y0 + yo + 20, a, tracking=1)
                text(img, "$10M", "display", 44, INKD, BX1 - 22, y0 + yo + 12, a, anchor="r")
        fc_fly = [k for k in flying if k < 5]
        if fc_fly:                                                      # the discount ticker for the forecast years
            k = fc_fly[-1]
            u = (t - FLY[k]) / (LAND[k] - FLY[k])
            ta = min(1, u * 6)
            text(img, f"YEAR {k + 1}", "headline", 40, CREAM, 850, 770, ta, anchor="r", tracking=2, shadow="dark")
            text(img, f"$10M is {m1(SL[k][1])} today", "display", 50, IVORY, 850, 818, ta, anchor="r", shadow="dark")
        tl_fly = [k for k in flying if k >= 5]
        if tl_fly or (LAND[5] - .5 <= t < LAND[-1] + .3):
            nl = landed(t)                                              # the label follows the counter: years counted so far
            k = len(SL) - 1 if nl == len(SL) or (tl_fly and max(tl_fly) == len(SL) - 1) else nl
            lbl = f"COUNTED TO YEAR {max(5, nl)}"
            ta = 1 - prog(t, LAND[-1] - .2, .2)        # gone before the split labels commit
            if k == len(SL) - 1:
                text(img, "YEAR 31", "headline", 48, AMBER, 850, 1090, ta, anchor="r", tracking=2, shadow="dark")
                text(img, "TO FOREVER", "headline", 48, AMBER, 850, 1146, ta, anchor="r", tracking=2, shadow="dark")
            else:
                text(img, lbl, "headline", 44, AMBER, 850, 1100, ta, anchor="r", tracking=2, shadow="dark")
        # per-year labels beside the forecast slices (commit on landing), until the stream begins
        la = 1 - prog(t, T["every"] - .2, .3)
        if not hook and la > 0:
            for k in range(min(5, landed(t))):
                y0, y1 = slot[k]
                ka = ease_out(prog(t, LAND[k], .2)) * la
                text(img, f"Y{k + 1}  {m1(SL[k][1])}", "headline", 44, MINT, GX1 + 24, (y0 + y1) / 2 - 22, ka, shadow="dark")
        # the readout over the glass: counted value today, from landed slices only
        if hook:
            ra = 1 - prog(t, T["drain"], .25)
            text(img, "VALUE TODAY", "headline", 34, GREY, GX0 - 10, 548, ra, tracking=3, shadow="dark")
            text(img, "$100.0M", "display", 64, IVORY, GX0 - 10, 576, ra, shadow="dark")
        elif t >= LAND[0]:
            ra = ease_out(prog(t, LAND[0], .2)) * (1 - prog(t, T["add"] - .45, .25))
            val = sum(SL[i][1] for i in range(landed(t)))
            text(img, "VALUE TODAY", "headline", 34, GREY, GX0 - 10, 548, ra, tracking=3, shadow="dark")
            text(img, "$100.0M" if landed(t) == len(SL) else m1(val), "display", 64, IVORY, GX0 - 10, 576, ra, shadow="dark")
        # the split labels (hook: forecast lit, the rest a question; close: both committed)
        if hook:
            a = lit * (1 - prog(t, T["drain"], .25))
            for ci, lab in enumerate(("MORE THAN 50%", "UNDER 40%")):    # the two answers, pulsing in turn
                ca = a * ease_out(prog(t, .4 + .25 * ci, .3))
                pul = .5 + .5 * math.sin(2 * math.pi * (t / 1.6 - ci / 2))
                yy = 780 + ci * 170
                sub, sc2 = surface()
                rrect(sc2, GX1 + 34, yy, GX1 + 454, yy + 120, 26)
                sc2.set_source_rgba(*rgba(mixc((60, 48, 76), (110, 92, 140), pul), .95 * ca)); sc2.fill_preserve()
                sc2.set_source_rgba(*rgba(CREAM, .8 * ca)); sc2.set_line_width(3); sc2.stroke()
                img = over(img, sub)
                text(img, lab, "headline", fit(lab, "headline", 46, 380), CREAM, GX1 + 244, yy + 34, ca, anchor="c", tracking=2)
        elif t >= T["split"]:
            a = ease_out(prog(t, T["split"], .3))
            RW = 420                                                    # right column ends at x 844: clear of the button rail
            RX = GX1 + 34
            fr = lambda txt, sz, role="headline": fit(txt, role, sz, RW)
            gc = t >= T["bulge"]                                        # growth case committed: the panel follows the glass
            dim = 1 - .6 * prog(t, T["add"], .3) if not gc else 1
            fcv, tvv = (FC, TV) if not gc else (FC, TV + BUMP)
            tot = fcv + tvv
            pa = a * dim
            cy = (slot[0][1] + slot[4][0]) / 2
            text(img, "YEARS 1 TO 5", "headline", fr("YEARS 1 TO 5", 40), MINT, RX, cy - 96, pa, tracking=3, shadow="dark")
            text(img, f"{100 * fcv / tot:.0f}%", "display", 100, MINT, RX, cy - 54, pa, shadow="dark")
            text(img, f"{m1(fcv)} today", "headline", 46, IVORY, RX, cy + 60, pa, shadow="dark")
            top = GTOP - (BUMP * PX if gc else 0)
            cy2 = (slot[5][1] + top) / 2 + (40 if gc else 0)
            g = ease_out(prog(t, T["sixty"] - .1, .3))
            text(img, "AFTER YEAR 5", "headline", fr("AFTER YEAR 5", 40), AMBER, RX, cy2 - 130, pa, tracking=3, shadow="dark")
            text(img, f"{100 * tvv / tot:.0f}%", "display", int(124 + 16 * g), AMBER, RX, cy2 - 88, pa, shadow="dark")
            text(img, f"{m1(tvv)} today", "headline", 48, IVORY, RX, cy2 + 62, pa, shadow="dark")
            l = "= PV of the terminal value"
            text(img, l, "headline", fr(l, 42), GREY, RX, cy2 + 118, pa, shadow="dark")
            tq = ease_out(prog(t, T["sixty"] + .6, .3)) * dim
            l1, l2 = ("Terminal value at year 5:", "$10M / 10% = $100M") if not gc else ("Terminal value at year 5:", "$10.2M / 8% = $127.5M")
            text(img, l1, "headline", fr(l1, 44), IVORY, RX, cy2 + 176, tq, shadow="dark")
            text(img, l2, "headline", fr(l2, 44), IVORY, RX, cy2 + 226, tq, shadow="dark")
            if t >= T["add"] and not gc:
                text(img, "NO GROWTH CASE", "headline", fr("NO GROWTH CASE", 34), GREY, RX, cy2 - 176, ease_out(prog(t, T["add"], .3)), tracking=2, shadow="dark")
        if t >= T["add"]:
            sa = ease_out(prog(t, T["add"], .3))
            RX = GX1 + 34
            text(img, "WITH 2% GROWTH", "headline", 40, AMBER, RX, 486, sa, tracking=2, shadow="dark")
            text(img, "AFTER YEAR 5", "headline", 40, AMBER, RX, 532, sa, tracking=2, shadow="dark")
            if t >= T["bulge"]:
                v = 100 + BUMP
            else:                                                       # counts in step with the rising slab (same u)
                v = 100 + BUMP * eio(prog(t, T["grow"], T["bulge"] - T["grow"])) if t >= T["grow"] else 100.0
            if t >= T["grow"]:                                          # no value is claimed before the slab starts to rise
                text(img, "$117.1M" if t >= T["bulge"] else m1(min(v, 117.0)), "display", 84, IVORY, RX, 580, ease_out(prog(t, T["grow"], .2)), shadow="dark")
            if t >= T["bulge"]:
                text(img, f"+{m1(BUMP)}", "display", 46, INKD, (GX0 + GX1) / 2, GTOP - BUMP * PX / 2 - 26, 1, anchor="c")
        captions(img, t)
        z = 1 + .022 * t / total                                        # a slow, continuous push-in
        M = cv2.getRotationMatrix2D((540, 1000), 0, z)
        return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    X0, TW = 120, 730

    def captions(img, t):
        F_ = lambda txt, sz, role="display": fit(txt, role, sz, TW)
        if t < T["drain"] + .15:
            a = 1 - prog(t, T["drain"] - .05, .2)
            l1, l2 = "Worth $100M today.", "How much is the next 5 years?"
            sz = F_(l2, 76)
            text(img, l1, "display", sz, IVORY, X0, 250, a, shadow="dark")
            text(img, l2, "display", sz, MINT, X0, 250 + sz + 8, a, shadow="dark")
            l3 = "More than half? Or under 40%?"
            text(img, l3, "display", F_(l3, 58), CREAM, X0, 250 + 2 * sz + 22, a * ease_out(prog(t, .9, .3)), shadow="dark")
            q = "Hypothetical company. Value = enterprise value."
            text(img, q, "headline", F_(q, 38, "headline"), GREY, X0 + 4, 1456, a * ease_out(prog(t, .6, .25)), shadow="dark")
        elif t < T["every"] - .15:
            a = ease_out(prog(t, T["drain"] + .2, .25)) * (1 - prog(t, T["every"] - .35, .2))
            l1 = "$10M of cash a year. Forever."
            text(img, l1, "display", F_(l1, 76), IVORY, X0, 250, a, shadow="dark")
            l2 = "Later cash is worth less today."
            text(img, l2, "display", F_(l2, 66), CREAM, X0, 340, a * ease_out(prog(t, T["later"] - .1, .2)), shadow="dark")
            q = "At 10%: divide by 1.1 for each year you wait."
            text(img, q, "headline", F_(q, 42, "headline"), IVORY, X0 + 4, 430, a * ease_out(prog(t, T["at"] - .1, .25)), shadow="dark")
            q2 = "Hypothetical. Unlevered free cash flow, no growth."
            text(img, q2, "headline", F_(q2, 38, "headline"), GREY, X0 + 4, 1456, a * ease_out(prog(t, T["at"] + .2, .25)), shadow="dark")
        elif t < T["dcf"] - .1:
            a = ease_out(prog(t, T["every"] - .15, .12)) * (1 - prog(t, T["dcf"] - .3, .2))
            l1 = "Every year after year 5:"
            text(img, l1, "display", F_(l1, 76), IVORY, X0, 250, a, shadow="dark")
            l2 = "the terminal value."
            text(img, l2, "display", F_(l1, 76), AMBER, X0, 340, a * ease_out(prog(t, T["terminal"] - .1, .2)), shadow="dark")
        else:
            a = ease_out(prog(t, T["dcf"] - .1, .2))
            sw = ease_out(prog(t, T["add"] - .1, .25))                    # the headline turns to the sensitivity
            l1, l2 = "In a DCF, most of the value", "often sits after the forecast."
            sz = F_(l2, 70)
            text(img, l1, "display", sz, IVORY, X0, 250, a * (1 - sw), shadow="dark")
            text(img, l2, "display", sz, AMBER, X0, 334, a * (1 - sw), shadow="dark")
            m1_, m2_ = "Small terminal assumptions", "move the whole answer."
            sz2 = F_(m1_, 70)
            text(img, m1_, "display", sz2, IVORY, X0, 250 + 20 * (1 - sw), sw * (1 - prog(t, T["cta"] - .2, .2)), shadow="dark")
            text(img, m2_, "display", sz2, AMBER, X0, 334 + 20 * (1 - sw), sw * (1 - prog(t, T["cta"] - .2, .2)), shadow="dark")
            q = "Hypothetical. 10% discount rate."
            text(img, q, "headline", F_(q, 38, "headline"), GREY, X0 + 4, 1456, a * ease_out(prog(t, T["dcf"] + .6, .3)), shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            c1, c2 = "Send this to a friend", "with a Superday coming up."
            cs = F_(c2, 64)
            text(img, c1, "display", cs, CREAM, X0, 260, ac, shadow="dark")
            text(img, c2, "display", cs, CREAM, X0, 260 + cs + 6, ac, shadow="dark")

    meta = dict(total=total, T={k: round(float(v), 2) for k, v in T.items()}, land=[round(float(x), 2) for x in LAND],
                fly=[round(float(x), 2) for x in FLY], FC=FC, TV=TV)
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"tv_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["drain"], "rewind", .3), (T["shelf"], "slide", .4)]
    for k in range(len(SL)):
        if k < 5:
            events += [(FLY[k], "slide", .35), (FLY[k] + .15, "creak", .25), (LAND[k], "clink", .3 if k else .4), (LAND[k], "settle", .4)]
        elif k < len(SL) - 1:
            events += [(LAND[k], "type", .18 + .1 * (k % 2))]
        else:
            events += [(FLY[k], "slide", .4), (LAND[k], "zero", .75), (LAND[k] + .02, "stamp", .45)]
    events += [(T["dcf"], "glow", .45), (T["cta"], "paper", .3)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["split"] - .3, T["split"]))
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
    meta.update(final=str(final), checks={k: (v["ok"], v["detail"][:160]) for k, v in res.items()})
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
