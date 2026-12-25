"""The mid-year convention (RESERVE Reel, built 25 Dec 2026 05:49 ET run; Gazette constitution v1.0; pillar C,
accounting and corporate finance: DCF discounting).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. The mid-year convention: $100M of cash this year at 10%. Year-end discounting puts it all on 31 Dec (t = 1.0,
   $90.9M); cash really arrives through the year, so its balance point is mid-year (t = 0.5, $95.3M). Every year moves
   back half a year: five years of $100M go from $379M to $398M, about 4.9% more at 10%. Binary numeric opening
   ($90.9M or $95.3M?). Never used (topics.md). 46.
2. IRR vs MOIC: used 14 Nov (inside 60 days). 30.
3. Dividend recap: too close to the LBO reference within a week. 33.
4. Rule of 40: weak interview relevance for IB. 31.
5. Equity-method investments in the EV bridge: strong, but a static subject. 38.
Share reason: a friend building a DCF for a case study gets the "t minus a half" rule as one picture (a balance).
Creative distance: no window, no tiles, no column, no glass, no ruler, no ring: a balance beam that is one year long,
twelve monthly coins, and a fulcrum that slides to the balance point; then five PV bars that slide back half a year
and grow.

MODEL (hypothetical; locked): r = 10%. PV(t) = 100 / 1.1^t. End-year t = 1: 90.91 (shown $90.9M); mid-year t = 0.5:
95.35 (shown $95.3M). Five years of 100: end-year sum 379.08 ($379M), mid-year 397.58 ($398M), ratio 1.0488 (+4.9%).
Twelve monthly coins of 8.33 sit at month centres, so their balance point is exactly 0.5. The beam's tilt is computed
from the coins' torque about the fulcrum (one model drives tilt, labels and numbers). Labels commit only when the
fulcrum or bars have landed; the total counts in step with the bars' slide.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; essential text 46 px or more.
No real images.

    python3 build/studio/midyear.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY, INKD = (244, 244, 236), (176, 196, 190), (16, 26, 24)
BG0, BG1 = (16, 46, 42), (6, 18, 17)                 # deep green: distinct from the navy, plum and forest covers of late
GOLD, GOLD_D, CORAL, MINT, SKY = (255, 204, 92), (214, 150, 48), (255, 120, 104), (120, 230, 190), (150, 200, 255)
BEAM = (210, 222, 214)

R = .10
PV = lambda t: 100 / (1 + R) ** t
END = [PV(t) for t in range(1, 6)]
MID = [PV(t - .5) for t in range(1, 6)]
assert f"{PV(1):.1f}" == "90.9" and f"{PV(.5):.1f}" == "95.3"
assert round(sum(END)) == 379 and round(sum(MID)) == 398 and f"{sum(MID) / sum(END) - 1:.1%}" == "4.9%"

X, TW = 124, 736
BX0, BX1, BY = 150, 760, 1010                         # the year beam: 660 px = one year
YL = BX1 - BX0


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


def lerp_c(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(490, 1000, 40, 490, 1000, 720)
    g.add_color_stop_rgba(0, *rgba((60, 130, 110), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, W, 60):
        c.move_to(k, 0); c.line_to(k, H); c.set_source_rgba(1, 1, 1, .02); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["midyear"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["o909"] = w("L1", "ninety"); T["o953"] = w("L1", "ninety", 1)
    T["l2"] = L["L2"]["a"]; T["dec"] = w("L2", "december"); T["v909"] = w("L2", "ninety")
    T["l3"] = L["L3"]["a"]; T["month"] = w("L3", "month"); T["bal"] = w("L3", "balance"); T["midw"] = w("L3", "midyear")
    T["l4"] = L["L4"]["a"]; T["half"] = w("L4", "half"); T["v953"] = w("L4", "ninety")
    T["l5"] = L["L5"]["a"]; T["back"] = w("L5", "move"); T["five"] = w("L5", "five"); T["n379"] = w("L5", "three"); T["n398"] = w("L5", "three", 1)
    T["l6"] = L["L6"]["a"]; T["conv"] = w("L6", "convention"); T["more"] = w("L6", "five")
    T["cta"] = L["L8"]["a"] - .15; T["l7"] = L["L7"]["a"]; T["exit"] = w("L7", "exit")   # round 4: the terminal-value trap
    BG = background()

    # ---------------- the beam model: coin positions (in years) and the fulcrum position drive the tilt
    def coins(t):
        """list of (pos_in_years, mass, alpha); one $100M stack until "month", then twelve coins slide out"""
        drop = eio(prog(t, T["dec"] - .2, .45))                       # the stack lands on 31 Dec
        spread = [eio(prog(t, T["month"] - .1 + .09 * i, .55)) for i in range(12)]
        if t < T["month"] - .1:
            wob = .5 + .5 * eio(prog(t, T["o909"] - .1, .5)) - .5 * eio(prog(t, T["o953"] - .1, .5))   # the hook: each answer puts the cash somewhere
            pos = lerp(wob, 1.0, drop)
            return [(pos, 100.0, 1.0)], drop
        out = []
        for i in range(12):
            out.append((lerp(1.0, (i + .5) / 12, spread[i]), 100 / 12, 1.0))
        return out, 1.0

    def fulcrum(t):
        return lerp(1.0, .5, eio(prog(t, T["bal"] - .1, .9)))

    def tilt(t):
        cs, landed = coins(t)
        f = fulcrum(t)
        if landed < 1:
            return 0.0
        torque = sum(m * (p - f) for p, m, _ in cs)                 # + means the right side is heavier
        return max(-.16, min(.16, .0035 * torque)) * eio(prog(t, T["dec"], .3))

    def beam_scene(img, t, alpha):
        if alpha <= 0:
            return
        s, c = surface()
        f = fulcrum(t)
        fx = BX0 + f * YL
        a = tilt(t)
        # fulcrum (appears on "December")
        kf = ease_out(prog(t, T["dec"] - .1, .3)) * alpha
        c.move_to(fx, BY + 14); c.line_to(fx - 46, BY + 96); c.line_to(fx + 46, BY + 96); c.close_path()
        c.set_source_rgba(*rgba(GOLD, kf)); c.fill()
        c.move_to(fx - 90, BY + 98); c.line_to(fx + 90, BY + 98); c.set_source_rgba(*rgba(IVORY, .5 * kf)); c.set_line_width(4); c.stroke()
        # the beam, rotated about the fulcrum
        c.save(); c.translate(fx, BY); c.rotate(a); c.translate(-fx, -BY)
        rrect(c, BX0 - 20, BY - 9, BX1 + 20, BY + 9, 9); c.set_source_rgba(*rgba(BEAM, alpha)); c.fill()
        for m in range(13):                                         # month ticks
            x = BX0 + YL * m / 12
            c.move_to(x, BY - 9); c.line_to(x, BY - 24 if m % 6 == 0 else BY - 16)
            c.set_source_rgba(*rgba(IVORY, .55 * alpha)); c.set_line_width(3); c.stroke()
        cs, landed = coins(t)
        for p, m, ca in cs:
            x = BX0 + p * YL
            if m > 50:                                              # the single $100M stack
                hgt = 220
                yb = BY - 9 - (1 - landed) * 30 - (1 - landed) * 10 * math.sin(2 * math.pi * t / 1.6)
                for k in range(6):
                    rrect(c, x - 62, yb - (k + 1) * hgt / 6, x + 62, yb - k * hgt / 6 - 4, 10)
                    c.set_source_rgba(*rgba(GOLD if k % 2 == 0 else GOLD_D, alpha)); c.fill()
            else:
                rrect(c, x - 22, BY - 9 - 62, x + 22, BY - 11, 8)
                c.set_source_rgba(*rgba(GOLD, alpha)); c.fill()
        c.restore()
        img[:] = over(img, s)
        # labels on the beam ends (they ride the tilt only slightly; small angles)
        yl = lambda x: BY + (x - fx) * math.sin(a)
        text(img, "JAN 1", "headline", 50, GREY, BX0 - 20, BY + 200, alpha, shadow="dark")
        text(img, "DEC 31", "headline", 50, GREY, BX1 + 20, BY + 200, alpha, anchor="r", shadow="dark")
        cs, landed = coins(t)
        if len(cs) == 1:
            x = BX0 + cs[0][0] * YL
            yb = BY - 9 - (1 - landed) * 30 - (1 - landed) * 10 * math.sin(2 * math.pi * t / 1.6) + (x - fx) * math.sin(a)
            text(img, "$100M", "display", 64, GOLD, x, yb - 220 - 76, alpha, anchor="c", shadow="dark")
        elif prog(t, T["month"] + 1.2, .3) > 0 and t < T["l4"]:
            text(img, "12 months x $8.3M", "headline", 52, GOLD, 490, BY - 190, alpha * ease_out(prog(t, T["month"] + 1.2, .3)), anchor="c", shadow="dark")
        # the fulcrum's committed label
        moving = 0 < prog(t, T["bal"] - .1, .9) < 1
        if t >= T["dec"] + .2 and not moving:
            lab = "t = 1.0" if f > .75 else "t = 0.5"
            col = CORAL if f > .75 else GOLD
            text(img, lab, "display", 64, col, fx, BY + 112, alpha * ease_out(prog(t, T["dec"] + .2, .25)), anchor="c", shadow="dark")
        if f <= .5 and t >= T["bal"] + .9:
            text(img, "MID-YEAR", "headline", 50, GOLD, fx, BY + 190, alpha * ease_out(prog(t, T["bal"] + .9, .25)), anchor="c", shadow="dark")

    def readout(img, t, alpha):
        """the PV line under the beam: commits on its spoken numbers"""
        if alpha <= 0 or t < T["dec"]:
            return
        y = 1300
        if T["bal"] + .9 <= t < T["half"] - .1:                       # the fulcrum has landed: the exponent follows it
            k = 1
            text(img, "100 / 1.1", "display", 72, IVORY, X, y, alpha, shadow="dark")
            text(img, "0.5", "display", 44, GOLD, X + C.E.font("display", 72).getlength("100 / 1.1") + 6, y - 8, alpha * ease_out(prog(t, T["bal"] + .9, .25)), shadow="dark")
            text(img, "= ?", "display", 72, GOLD, 860, y, alpha, anchor="r", shadow="dark")
        elif t < T["half"] - .1:
            k = ease_out(prog(t, T["v909"] - .2, .25)) * (1 - prog(t, T["month"], .3))   # the year-end sum clears as the coins spread
            text(img, "100 / 1.1", "display", 72, IVORY, X, y, alpha * k, shadow="dark")
            text(img, "1", "display", 44, CORAL, X + C.E.font("display", 72).getlength("100 / 1.1") + 6, y - 8, alpha * k, shadow="dark")
            text(img, "= $90.9M", "display", 72, CORAL, 850, y, alpha * k, anchor="r", shadow="dark")
        else:
            k = ease_out(prog(t, T["half"] - .1, .25))
            k2 = ease_out(prog(t, T["v953"] - .1, .25))
            text(img, "100 / 1.1", "display", 72, IVORY, X, y, alpha * k, shadow="dark")
            text(img, "0.5", "display", 44, GOLD, X + C.E.font("display", 72).getlength("100 / 1.1") + 6, y - 8, alpha * k, shadow="dark")
            text(img, "= $95.3M", "display", 72, GOLD, 860, y, alpha * k2, anchor="r", shadow="dark")

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "HYPOTHETICAL DCF", "headline", 50, MINT, X, 244, a, shadow="dark")
            text(img, "$100M this year,", "display", FF("$100M this year,", 96), IVORY, X, 300, a, shadow="dark")
            text(img, "10% rate. PV?", "display", 84, GOLD, X, 410, a, shadow="dark")
            for i, lab in enumerate(("$90.9M", "$95.3M")):
                x0, y0 = 124 + i * 370, 520
                kk = T["o909"] if i == 0 else T["o953"]
                pul = math.sin(math.pi * min(1, prog(t, kk - .1, .8)))
                pin = ease_out(prog(t, .05 + .15 * i, .3))
                sub, cc = surface()
                rrect(cc, x0, y0, x0 + 350, y0 + 120, 34)
                cc.set_source_rgba(*rgba((30, 70, 62) if pul < .01 else (60, 120, 104), .96 * a * pin)); cc.fill_preserve()
                cc.set_source_rgba(*rgba(CORAL if i == 0 else GOLD, (.6 + .4 * pul) * a * pin)); cc.set_line_width(4 + 3 * pul); cc.stroke()
                img[:] = over(img, sub)
                text(img, lab, "display", 84, IVORY, x0 + 175, y0 + 12, a * pin, anchor="c")
        elif t < T["l3"] - .1:
            a = ease_out(prog(t, T["l2"] - .1, .2)) * (1 - prog(t, T["l3"] - .3, .2))
            text(img, "Year-end:", "display", 100, CORAL, X, 250, a, shadow="dark")
            text(img, "all cash on Dec 31.", "display", FF("all cash on Dec 31.", 84), IVORY, X, 366, a, shadow="dark")
        elif t < T["l4"] - .1:
            a = ease_out(prog(t, T["l3"] - .1, .2)) * (1 - prog(t, T["l4"] - .3, .2))
            text(img, "Really, cash comes", "display", FF("Really, cash comes", 96), IVORY, X, 250, a, shadow="dark")
            text(img, "in all year.", "display", 96, GOLD, X, 360, a, shadow="dark")
            text(img, "Balance:", "display", 72, IVORY, X, 490, a * ease_out(prog(t, T["bal"] - .1, .25)), shadow="dark")
            done = t >= T["bal"] + .8
            text(img, "mid-year", "display", 72, GOLD, X + C.E.font("display", 72).getlength("Balance: "), 490, a * (1 if done else 0) * ease_out(prog(t, T["bal"] + .8, .2)), shadow="dark")
        elif t < T["l5"] - .1:
            a = ease_out(prog(t, T["l4"] - .1, .2)) * (1 - prog(t, T["l5"] - .3, .2))
            text(img, "Mid-year:", "display", 100, GOLD, X, 250, a, shadow="dark")
            text(img, "discount half a year.", "display", FF("discount half a year.", 90), IVORY, X, 366, a, shadow="dark")
            # the hook's two answers come back, resolved
            for i, (lab, colr) in enumerate((("$90.9M", CORAL), ("$95.3M", GOLD))):
                x0, y0 = 124 + i * 370, 540
                res = i == 1 and t >= T["v953"] - .1
                sub, cc = surface()
                rrect(cc, x0, y0, x0 + 350, y0 + 130, 34)
                cc.set_source_rgba(*rgba(GOLD if res else (30, 70, 62), .96 * a)); cc.fill_preserve()
                cc.set_source_rgba(*rgba(colr, a)); cc.set_line_width(4); cc.stroke()
                img[:] = over(img, sub)
                text(img, lab, "display", 84, INKD if res else IVORY, x0 + 175, y0 + 18, a, anchor="c")
                tag = "YEAR-END" if i == 0 else "MID-YEAR"                 # two conventions, not a right and a wrong
                kt = ease_out(prog(t, T["half"] if i == 0 else T["v953"] - .1, .25))
                text(img, tag, "headline", 48, colr, x0 + 175, y0 + 140, a * kt, anchor="c", shadow="dark")

    # ---------------- scene 2: five years of PV bars that slide back half a year and grow
    AX0, AX1, AY = 140, 780, 1186
    PXY = (AX1 - AX0) / 5.0                                          # 136 px a year
    PXV = 4.4                                                        # px per $1M of PV

    def bars(img, t):
        if t < T["l5"] - .3:
            return 0.0
        k = ease_out(prog(t, T["l5"] - .3, .35)) * (1 - prog(t, T["cta"] - .2, .3))
        u = eio(prog(t, T["back"] - .1, (T["n398"] + .2) - (T["back"] - .1)))   # the slide ends as "three ninety eight" lands                       # 0 = year-end, 1 = mid-year
        s, c = surface()
        c.move_to(AX0, AY); c.line_to(AX1, AY); c.set_source_rgba(*rgba(IVORY, .6 * k)); c.set_line_width(4); c.stroke()
        for y in range(6):
            x = AX0 + y * PXY
            c.move_to(x, AY); c.line_to(x, AY + 16); c.set_source_rgba(*rgba(IVORY, .6 * k)); c.set_line_width(3); c.stroke()
        for i in range(5):                                          # the year-end bars stay behind as coral outlines
            if u > 0:
                xe, ve = AX0 + (i + 1) * PXY, PV(i + 1)
                rrect(c, xe - 34, AY - ve * PXV, xe + 34, AY, 8); c.set_source_rgba(*rgba(CORAL, .8 * k * min(1, u * 3))); c.set_line_width(4); c.stroke()
        for i in range(5):
            tt = (i + 1) - .5 * u
            v = PV(tt)
            x = AX0 + tt * PXY
            gi = ease_out(prog(t, T["l5"] - .1 + .22 * i, .4))          # the bars grow one by one, coral (year-end)
            hh = v * PXV * gi
            gr = cairo.LinearGradient(0, AY - hh, 0, AY)
            gr.add_color_stop_rgba(0, *rgba(lerp_c(CORAL, GOLD, u), k)); gr.add_color_stop_rgba(1, *rgba(lerp_c((200, 84, 72), GOLD_D, u), k))
            rrect(c, x - 34, AY - hh, x + 34, AY, 8); c.set_source(gr); c.fill()
        img[:] = over(img, s)
        moving = 0 < u < 1
        for i in range(5):                                          # axis: whole years stay; half years join once landed
            text(img, f"{i + 1}", "headline", 46, GREY if u >= 1 else IVORY, AX0 + (i + 1) * PXY, AY + 24, k, anchor="c", shadow="dark")
            if u >= 1:
                text(img, f"{i + .5:.1f}", "headline", 50, GOLD, AX0 + (i + .5) * PXY, AY + 80, k, anchor="c", shadow="dark")
        text(img, "years", "headline", 46, GREY, X, AY + 24, k, shadow="dark")
        for i in (0, 4):                                            # values on the first and last bars, committed states only
            if not moving and t >= T["n379"] - .2:
                tt = (i + 1) - .5 * u
                lab = f"${PV(tt):.1f}M"
                text(img, lab, "headline", 46, GOLD if u >= 1 else CORAL, AX0 + tt * PXY, AY - PV(tt) * PXV - 96, k, anchor="c", shadow="dark")
        text(img, "$100M a year at 10%.", "headline", 46, GREY, X, AY + 146, k, shadow="dark")
        text(img, "Coral: year-end. Gold: mid-year.", "headline", 46, GREY, X, AY + 198, k, shadow="dark")
        tot = sum(PV((i + 1) - .5 * u) for i in range(5))
        return k, tot, u

    def header2(img, t, info):
        if not info:
            return
        k, tot, u = info
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        if t < T["l6"] - .1:
            a = k * (1 - prog(t, T["l6"] - .3, .2))
            if t < T["back"] - .1:
                text(img, "Five years,", "display", 96, IVORY, X, 250, a, shadow="dark")
                text(img, "year-end.", "display", 96, CORAL, X, 360, a, shadow="dark")
            else:
                ab = ease_out(prog(t, T["back"] - .1, .2))
                text(img, "Each year moves", "display", FF("Each year moves", 96), IVORY, X, 250, a * ab, shadow="dark")
                text(img, "back half a year.", "display", FF("back half a year.", 96), GOLD, X, 360, a * ab, shadow="dark")
        elif t >= T["l7"] - .1 and t < T["cta"] - .1:
            a = ease_out(prog(t, T["l7"] - .1, .2)) * (1 - prog(t, T["cta"] - .3, .2))
            text(img, "Interview trap:", "display", FF("Interview trap:", 90), MINT, X, 250, a, shadow="dark")
            text(img, "terminal value", "display", 84, IVORY, X, 356, a, shadow="dark")
            text(img, "Gordon growth: N - 0.5", "display", FF("Gordon growth: N - 0.5", 64), GOLD, X, 474, a * ease_out(prog(t, T["l7"] + 1.0, .25)), shadow="dark")
            text(img, "Exit multiple: N, usually", "display", FF("Exit multiple: N, usually", 64), CORAL, X, 560, a * ease_out(prog(t, T["exit"] - .1, .25)), shadow="dark")
        elif t < T["cta"] - .1:
            a = ease_out(prog(t, T["l6"] - .1, .2)) * (1 - prog(t, T["l7"] - .3, .2))
            text(img, "Mid-year convention:", "display", FF("Mid-year convention:", 90), GOLD, X, 250, a, shadow="dark")
            text(img, "discount at t - 0.5", "display", FF("discount at t - 0.5", 90), IVORY, X, 356, a, shadow="dark")
        # the total, counting in step with the slide
        if t < T["l7"] - .1:
            a = k * (1 - prog(t, T["l7"] - .3, .2))
            col = GOLD if u >= 1 else IVORY
            text(img, f"Total PV: ${tot:.0f}M", "display", 76, col, X, 478, a * ease_out(prog(t, T["n379"] - .2, .25)), shadow="dark")
            if t >= T["more"] - .1:
                text(img, "+4.9% vs year-end", "display", 64, MINT, X, 574, a * ease_out(prog(t, T["more"] - .1, .25)), shadow="dark")

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        img[:] = cv2.addWeighted(img, 1 - ac, BG, ac, 0)
        sz = min(84, fit("with a superday coming up.", "display", 84, TW))
        text(img, "Send this to a friend", "display", sz, IVORY, X, 290, ac, shadow="dark")
        text(img, "with a superday coming up.", "display", sz, GOLD, X, 290 + sz + 12, ac, shadow="dark")
        text(img, "Year-end: $90.9M", "display", 76, CORAL, X, 600, ac, shadow="dark")
        text(img, "Mid-year: $95.3M", "display", 76, GOLD, X, 700, ac, shadow="dark")
        text(img, "Discount at t - 0.5.", "display", min(68, fit("Discount at t - 0.5.", "display", 68, TW)), IVORY, X, 820, ac, shadow="dark")
        # the balanced beam, small
        s, c = surface()
        bx0, bx1, by = 200, 780, 1110
        kb = ease_out(prog(t, T["cta"] + .2, .4))
        rrect(c, bx0 - 10, by - 7, bx1 + 10, by + 7, 7); c.set_source_rgba(*rgba(BEAM, ac * kb)); c.fill()
        for i in range(12):
            x = bx0 + (i + .5) / 12 * (bx1 - bx0)
            rrect(c, x - 16, by - 52, x + 16, by - 9, 6); c.set_source_rgba(*rgba(GOLD, ac * kb)); c.fill()
        fx = (bx0 + bx1) / 2
        c.move_to(fx, by + 10); c.line_to(fx - 36, by + 74); c.line_to(fx + 36, by + 74); c.close_path(); c.set_source_rgba(*rgba(GOLD, ac * kb)); c.fill()
        img[:] = over(img, s)
        text(img, "Cash arrives all year.", "headline", 54, IVORY, 490, 1210, ac * kb, anchor="c", shadow="dark")
        text(img, "Hypothetical example, 10% rate.", "headline", 48, GREY, 490, 1290, ac, anchor="c", shadow="dark")

    def draw(t):
        img = BG.copy()
        k1 = 1 - ease_out(prog(t, T["l5"] - .45, .3))
        if k1 > 0:
            beam_scene(img, t, k1)
            readout(img, t, k1)
            header(img, t)
        info = bars(img, t)
        header2(img, t, info if info else None)
        cta(img, t)
        z = 1 + .012 * t / total
        Mx = cv2.getRotationMatrix2D((490, 960), 0, z)
        return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()})
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"my_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["o909"], "type", .3), (T["o953"], "type", .3), (T["dec"], "settle", .45),
              (T["v909"], "stamp", .4)] + [(T["month"] - .1 + .09 * i + .5, "clink", .14) for i in range(12)] + [
              (T["bal"], "slide", .4), (T["bal"] + .9, "lock", .45), (T["half"], "stamp", .4), (T["v953"], "glow", .45),
              (T["l5"], "paper", .3), (T["back"], "slide", .4), (T["back"] + 1.0, "lock", .4), (T["conv"], "settle", .35),
              (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["l5"] - .5, T["l5"]))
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
