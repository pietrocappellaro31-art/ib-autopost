"""The LTM window v2 (25 Dec 2026, slot A; first built 24 Dec 13:49 ET run, rebuilt in the 21:49 ET run after 18 review
rounds peaked at 79; Gazette constitution v1.0; pillar A, investment banking: trading comps).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. LTM EBITDA as a sliding twelve-month window: fiscal year $100M, the new first quarter $30M; LTM is $110M, not $130M
   (FY + new quarter - the same quarter last year). Binary numeric opening ($110M or $130M?). Payoff: the same EV reads
   10.0x on LTM, 11.0x on the stale year and 8.5x on five quarters, so comps must sit on the same twelve months. 47.
2. Unlevering and relevering beta: strong, but corporate finance (pillar C, slot A's last pillar). 42.
3. Sources and uses table: too close to the LBO reference within a week. 36.
4. Football field chart: weak mechanism. 33.
5. If-converted method: the 8 Dec convertible Reel covered the conversion. 34.
Share reason: a friend spreading comps for a superday gets the LTM formula as one picture they can redraw.
Creative distance: no column, no glass, no ruler, no ring: a row of quarter bars under a sliding gold window frame, an
equation that builds term by term, EBITDA chips that fly into three multiple cards, and two calendar rows that snap.

v2 CHANGES (the three fixes logged after round 18): every essential label 50 px or more and the chart filling x 120 to
860; the trap is a narrated beat ("never five") and the multiple card says "5 QUARTERS" (no 15% line); the window's
EBITDA flies into the multiple cards and EV / EBITDA divides on screen; the question is the first spoken words and the
pills are on screen from frame 0 while the bars build in 1.5 s.

MODEL (hypothetical; locked): quarters Q1 25 to Q4 25 = 20, 25, 25, 30 ($M), FY 2025 = 100; Q1 26 = 30.
LTM to Q1 26 = Q2 25 + Q3 25 + Q4 25 + Q1 26 = 110 = 100 + 30 - 20. EV $1,100M: /110 = 10.0x, /100 = 11.0x,
/130 = 8.46x (said "about eight and a half", shown 8.5x). Calendar: company A's year ends Dec (FY = Q1 25 to Q4 25),
company B's ends Mar (FY to Mar 26 = Q2 25 to Q1 26 = the LTM window); calendarizing moves A onto B's twelve months.
Labels commit only on completed states: the window tag is hidden while the frame moves; "LTM = $110M" appears only when
the left edge has landed; each multiple appears on its spoken word after its chip has landed.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; essential text 50 px or more (footnotes 46).
No real images.

    python3 build/studio/ltmwindow.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY, INKD = (246, 242, 234), (184, 190, 208), (26, 22, 34)
NAVY0, NAVY1, CARD = (22, 28, 58), (10, 12, 28), (34, 42, 86)
BAR, BAR_D, DIMB, DIMB_D = (150, 172, 232), (96, 116, 190), (70, 74, 96), (56, 60, 80)
GOLD, GOLD_D, CORAL, MINT = (255, 196, 84), (220, 150, 50), (255, 116, 104), (110, 226, 182)

Q = [("Q1", "'25", 20), ("Q2", "'25", 25), ("Q3", "'25", 25), ("Q4", "'25", 30), ("Q1", "'26", 30)]
FY = sum(v for *_, v in Q[:4])
LTM = sum(v for *_, v in Q[1:])
EV = 1100
assert FY == 100 and LTM == 110 == FY + Q[4][2] - Q[0][2]
MULT = [("LTM", LTM, f"{EV / LTM:.1f}x", GOLD), ("LAST FY", FY, f"{EV / FY:.1f}x", GREY), ("5 QTRS", 130, f"{EV / 130:.1f}x", CORAL)]
assert [m[2] for m in MULT] == ["10.0x", "11.0x", "8.5x"]

BW, SP, X0 = 124, 150, 124                 # bars x 124 .. 848
BASE, PXV = 1290, 17.0                     # a $30M bar is 510 px (top 780)
WY0, WY1 = 660, 1306                       # window frame (tag pill sits on its top edge)
X, TW = 124, 736                           # text column


def bx(i):
    return X0 + i * SP


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def mixc(a, b, k):
    return tuple(int(lerp(a[i], b[i], k)) for i in range(3))


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(NAVY0)); g.add_color_stop_rgba(1, *rgba(NAVY1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, H, 48):
        c.move_to(0, k); c.line_to(W, k); c.set_source_rgba(1, 1, 1, .025); c.stroke()
    for k in range(0, W, 48):
        c.move_to(k, 0); c.line_to(k, H); c.set_source_rgba(1, 1, 1, .025); c.stroke()
    g = cairo.RadialGradient(490, 980, 40, 490, 980, 760)
    g.add_color_stop_rgba(0, *rgba((80, 90, 170), .24)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def tw_(s, role, size):
    return C.E.font(role, size).getlength(s)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["ltmwindow"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["o110"] = w("L1", "ten"); T["o130"] = w("L1", "thirty")
    T["fy"] = w("L2", "last"); T["new"] = w("L2", "thirty")
    T["l3"] = L["L3"]["a"]; T["four"] = w("L3", "four"); T["five"] = w("L3", "five")
    T["l4"] = L["L4"]["a"]; T["adds"] = w("L4", "comes"); T["drops"] = w("L4", "goes")
    T["ltm"] = max(L["L5"]["a"], T["drops"] + .9)
    T["f_fy"] = w("L5", "last"); T["f_ytd"] = w("L5", "plus"); T["f_prior"] = w("L5", "minus")
    T["ev"] = w("L6", "billion"); T["why"] = max(L["L6"]["a"], T["ev"] - .7)   # the LTM screen holds through "Now value it."
    T["c0"] = w("L6", "hundred"); T["m0"] = w("L6", "ten", 0)
    T["c1"] = w("L6", "stale"); T["m1"] = w("L6", "eleven")
    T["c2"] = w("L6", "five"); T["m2"] = w("L6", "eight")
    T["cta"] = L["L8"]["a"] - .15
    T["pay"] = T["cta"] + 10                     # round 5: the year-end segment is cut; the cards hand straight to the CTA
    BG = background()

    def window(t):
        """(left index, right index) of the gold frame; 0..1 fractions while moving"""
        r = 3 + eio(prog(t, T["adds"] - .1, .6))
        l = eio(prog(t, T["drops"] - .1, .6))
        return l, r

    def chart(img, t, alpha=1.0):
        s, c = surface()
        l, r = window(t)
        for i, (qa, yr, v) in enumerate(Q):
            x = bx(i)
            grow = ease_out(prog(t, -.3 + .2 * i, .5))
            h = v * PXV * grow
            col0, col1 = (GOLD, GOLD_D) if i == 4 else (BAR, BAR_D)
            if i == 0:
                k = l
                col0, col1 = mixc(BAR, DIMB, k), mixc(BAR_D, DIMB_D, k)
            if i == 4 and T["new"] - .1 <= t < T["new"] + 1.0:         # the newest quarter flashes on its word
                col0 = mixc(GOLD, (255, 240, 200), .6 * math.sin(math.pi * prog(t, T["new"] - .1, 1.1)))
            gr = cairo.LinearGradient(x, 0, x + BW, 0)
            gr.add_color_stop_rgba(0, *rgba(col0, alpha)); gr.add_color_stop_rgba(1, *rgba(col1, alpha))
            rrect(c, x, BASE - h, x + BW, BASE, 12); c.set_source(gr); c.fill()
            if T["f_fy"] - .1 <= t < T["why"] - .2:                     # the spoken formula lights its quarters
                grp = 0 if t < T["f_ytd"] - .05 else (1 if t < T["f_prior"] - .05 else 2)
                on = (grp == 0 and i < 4) or (grp == 1 and i == 4) or (grp == 2 and i == 0)
                if on:
                    rrect(c, x - 8, BASE - h - 8, x + BW + 8, BASE + 4, 16)
                    c.set_source_rgba(*rgba((IVORY, GOLD, CORAL)[grp], alpha)); c.set_line_width(6); c.stroke()
        c.move_to(112, BASE + 2); c.line_to(860, BASE + 2); c.set_source_rgba(*rgba(IVORY, .5 * alpha)); c.set_line_width(3); c.stroke()
        # the trap: five quarters, dashed coral, struck through on "five"
        if T["o130"] - .1 <= t < T["five"] + 1.0:
            k5 = ease_out(prog(t, T["o130"] - .1, .3)) * (1 - prog(t, T["five"] + .7, .3))
            if t < T["fy"] - .2 or t >= T["four"] - .1:
                c.set_dash([18, 12]); rrect(c, bx(0) - 22, WY0 - 4, bx(4) + BW + 22, WY1 + 14, 30)
                c.set_source_rgba(*rgba(CORAL, .95 * k5 * alpha)); c.set_line_width(6); c.stroke(); c.set_dash([])
        # the gold window
        fa = ease_out(prog(t, T["fy"] - .15, .3)) * alpha
        trap = ease_out(prog(t, T["five"] - .15, .15)) * (1 - prog(t, T["five"] + .7, .3))    # the trap gets its own clean beat
        fa *= 1 - trap
        if fa > 0:
            wx0 = lerp(bx(0) - 12, bx(1) - 12, l)
            wx1 = lerp(bx(3) + BW + 12, bx(4) + BW + 12, r - 3)
            rrect(c, wx0, WY0 + 20, wx1, WY1, 26)
            c.set_source_rgba(*rgba(GOLD, .08 * fa)); c.fill_preserve()
            c.set_source_rgba(*rgba(GOLD, .95 * fa)); c.set_line_width(7); c.stroke()
        img[:] = over(img, s)
        # value labels and axis
        for i, (qa, yr, v) in enumerate(Q):
            x = bx(i) + BW / 2
            grow = ease_out(prog(t, -.3 + .2 * i, .5))
            top = BASE - v * PXV * grow
            dim = .55 if i == 0 else 1
            d = 1 - (1 - dim) * l if i == 0 else 1
            text(img, f"${v}M", "display", 50, GOLD if i == 4 else IVORY, x, top - 64, alpha * d * prog(t, -.3 + .2 * i + .4, .2), anchor="c", shadow="dark")
            text(img, qa, "headline", 54, GOLD if i == 4 else IVORY, x, BASE + 16, alpha * d, anchor="c", shadow="dark")
            text(img, yr, "headline", 50, GOLD if i == 4 else GREY, x, BASE + 76, alpha * d, anchor="c", shadow="dark")
        # +30 / -20 chips
        for k0, i0, lab, colr, up in ((T["adds"], 4, "+30", GOLD, True), (T["drops"], 0, "-20", CORAL, False)):
            if k0 - .1 <= t < k0 + 1.5:
                u = prog(t, k0 - .1, 1.6)
                ytop = BASE - Q[i0][2] * PXV
                y = ytop + 70 + 40 * (1 - ease_out(u)) if up else ytop + 40 + 160 * ease_out(u)
                text(img, lab, "display", 64, INKD if up else (255, 170, 160), bx(i0) + BW / 2, y, alpha * (1 - prog(u, .75, .25)), anchor="c", shadow=None if up else "dark")
        # window tag on the frame's top edge (hidden while the frame moves)
        moving = 0 < l < 1 or 3 < r < 4
        if l >= 1:
            tag = "LTM TO Q1 '26: $110M" if t >= T["ltm"] else ""
        elif r > 3:
            tag = ""
        else:
            tag = "FY 2025: $100M"
        ta = fa * (0 if (moving or not tag) else 1)
        if tag == "FY 2025: $100M":
            ta *= 1 - prog(t, T["five"] - .1, .2) * (1 - prog(t, T["five"] + .7, .3))
        if ta > 0:
            wx0 = lerp(bx(0) - 12, bx(1) - 12, l)
            wx1 = lerp(bx(3) + BW + 12, bx(4) + BW + 12, r - 3)
            cx = (wx0 + wx1) / 2
            sz = 52
            tw = tw_(tag, "headline", sz) + 56
            sub, cc = surface()
            rrect(cc, cx - tw / 2, WY0 - 16, cx + tw / 2, WY0 + 60, 36); cc.set_source_rgba(*rgba(GOLD, ta)); cc.fill()
            img[:] = over(img, sub)
            text(img, tag, "headline", sz, INKD, cx, WY0 - 6, ta, anchor="c")
        early = T["o130"] - .1 <= t < T["fy"] - .2                       # the $130M option names its five quarters
        if early or T["five"] - .1 <= t < T["five"] + 1.0:              # the trap's own tag, struck out on "five"
            if early:
                k5 = ease_out(prog(t, T["o130"] - .1, .3)) * (1 - prog(t, T["fy"] - .45, .25)) * alpha
            else:
                k5 = ease_out(prog(t, T["five"] - .1, .2)) * (1 - prog(t, T["five"] + .7, .3)) * alpha
            tag = "5 QUARTERS: $130M"
            tw = tw_(tag, "headline", 52) + 56
            sub, cc = surface()
            rrect(cc, 490 - tw / 2, WY0 - 16, 490 + tw / 2, WY0 + 60, 36); cc.set_source_rgba(*rgba(CORAL, k5)); cc.fill()
            img[:] = over(img, sub)
            text(img, tag, "headline", 52, INKD, 490, WY0 - 6, k5, anchor="c")
            sx = 0 if early else ease_out(prog(t, T["five"] + .15, .25))
            sub, cc = surface()
            cc.move_to(490 - tw / 2 - 10, WY0 + 22); cc.line_to(490 - tw / 2 - 10 + (tw + 20) * sx, WY0 + 22)
            cc.set_source_rgba(*rgba(IVORY, k5)); cc.set_line_width(7); cc.stroke()
            img[:] = over(img, sub)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        if t < L["L3"]["a"] - .1:
            a = 1 - prog(t, L["L3"]["a"] - .3, .2)
            text(img, "HYPOTHETICAL COMPS", "headline", 50, MINT, X, 244, a, shadow="dark")
            text(img, "LTM EBITDA?", "display", 110, IVORY, X, 304, a, shadow="dark")
            res = 0.0
            for i, lab in enumerate(("$110M", "$130M")):
                x0 = 124 + i * 376
                y0 = 456
                kk = T["o110"] if i == 0 else T["o130"]
                pul = .25 + .75 * math.sin(math.pi * min(1, prog(t, kk - .1, .8))) if t < L["L2"]["a"] else .25
                pin = ease_out(prog(t, .05 + .15 * i, .3))
                sub, cc = surface()
                rrect(cc, x0, y0 + 30 * (1 - pin), x0 + 360, y0 + 140 + 30 * (1 - pin), 34)
                cc.set_source_rgba(*rgba(mixc((40, 48, 92), (86, 98, 170), pul), .96 * a * pin)); cc.fill_preserve()
                cc.set_source_rgba(*rgba(GOLD if i == 0 else CORAL, .9 * a * pin)); cc.set_line_width(4); cc.stroke()
                img[:] = over(img, sub)
                text(img, lab, "display", 92, IVORY, x0 + 180, y0 + 16 + 30 * (1 - pin), a * pin, anchor="c")
        elif t < L["L4"]["a"] - .1:
            a = ease_out(prog(t, L["L3"]["a"] - .1, .2)) * (1 - prog(t, L["L4"]["a"] - .3, .2))
            text(img, "LTM = last", "display", 100, IVORY, X, 250, a, shadow="dark")
            text(img, "twelve months.", "display", FF("twelve months.", 100), GOLD, X, 364, a, shadow="dark")
            l3 = "4 quarters, never 5." if t >= T["four"] - .05 else ""
            text(img, l3, "display", 72, IVORY, X, 492, a * ease_out(prog(t, T["four"] - .05, .2)), shadow="dark")
        elif t < T["why"] - .1:
            a = ease_out(prog(t, L["L4"]["a"] - .1, .2)) * (1 - prog(t, T["why"] - .3, .2))
            if t < T["ltm"]:
                text(img, "Roll the window", "display", FF("Roll the window", 100), IVORY, X, 250, a, shadow="dark")
                text(img, "forward.", "display", 100, GOLD, X, 364, a, shadow="dark")
                l, r = window(t)
                xo = 0
                for s_, colr, k0 in (("100", IVORY, L["L4"]["a"]), ("+ 30", GOLD, T["adds"]), ("- 20", CORAL, T["drops"])):
                    ka = ease_out(prog(t, k0 - .05, .2))                 # each term appears on its word; the total slides over
                    text(img, s_, "display", 80, colr, X + xo, 490, a * ka, shadow="dark")
                    xo += (tw_(s_ + " ", "display", 80) + 8) * (ka if s_ != "100" else 1)
                if r > 3:                                  # the running total counts in step with the frame's edges
                    tot = int(round(FY + Q[4][2] * (r - 3) - Q[0][2] * l))
                    colr = GOLD if l >= 1 else (CORAL if r >= 4 and l <= 0 else IVORY)
                    text(img, f"= {tot}", "display", 80, colr, X + xo, 490, a * ease_out(prog(t, T["adds"] - .1, .15)), shadow="dark")
            else:
                ka = ease_out(prog(t, T["ltm"], .25))
                text(img, "LTM = $110M", "display", 116, GOLD, X, 244, a * ka, shadow="dark")
                xo = 0
                for s_, colr, k0 in (("FY", IVORY, T["f_fy"]), ("+ YTD", GOLD, T["f_ytd"]), ("- prior YTD", CORAL, T["f_prior"])):
                    ka2 = .35 + .65 * ease_out(prog(t, k0 - .1, .2))
                    text(img, s_, "display", 72, colr, X + xo, 400, a * ka * ka2, shadow="dark")
                    xo += tw_(s_ + " ", "display", 72) + 8
                text(img, "100 + 30 - 20 = 110", "display", 60, GREY, X, 500, a * ka, shadow="dark")

    def multiples(img, t):
        if not (T["why"] - .3 <= t < T["pay"]):
            return
        k = ease_out(prog(t, T["why"] - .1, .3)) * (1 - prog(t, T["cta"] + .2, .3))
        text(img, "Same company:", "display", 90, IVORY, X, 250, k, shadow="dark")
        text(img, "EV / EBITDA", "display", 90, GOLD, X, 356, k * ease_out(prog(t, T["ev"] - .1, .25)), shadow="dark")
        ke = ease_out(prog(t, T["why"] - .1, .35))
        sub, cc = surface()
        cw = 236
        for j, (lab, den, mult, colr) in enumerate(MULT):
            x0 = 124 + j * 250
            rrect(cc, x0, 560, x0 + cw, 1220, 28)
            cc.set_source_rgba(*rgba(CARD, .96 * k * ke)); cc.fill_preserve()
            hl = 1 if (j == 0 and t >= T["m0"]) else 0
            cc.set_source_rgba(*rgba(colr, (.5 + .45 * hl) * k * ke)); cc.set_line_width(6 if hl else 4); cc.stroke()
            cc.move_to(x0 + 24, 864); cc.line_to(x0 + cw - 24, 864); cc.set_source_rgba(*rgba(IVORY, .7 * k * ke)); cc.set_line_width(4); cc.stroke()
        img[:] = over(img, sub)
        for j, (lab, den, mult, colr) in enumerate(MULT):
            cx = 124 + j * 250 + cw / 2
            text(img, lab, "headline", min(52, fit(lab, "headline", 52, cw - 24)), colr, cx, 590, k * ke, anchor="c")
            kv = ease_out(prog(t, T["ev"] + .12 * j, .3))
            text(img, "$1.1B", "display", 66, IVORY, cx, 760 - 60 * (1 - kv), k * kv, anchor="c")
            # the EBITDA chip flies in from the window tag's place to the denominator
            c0 = T[f"c{j}"]
            u = eio(prog(t, c0 - .1, .55))
            sx, sy = 490, WY0 + 120
            x_, y_ = lerp(sx, cx, u), lerp(sy, 884, u)
            if t >= c0 - .1:
                text(img, f"${den}M", "display", min(66, fit(f"${den}M", "display", 66, cw - 40)), colr if j else GOLD, x_, y_, k, anchor="c", shadow="dark")
            km = ease_out(prog(t, T[f"m{j}"] - .08, .25))
            if u >= 1:
                text(img, "=", "display", 66, GREY, cx, 990, k * km, anchor="c")
                text(img, mult, "display", min(90, fit(mult, "display", 90, cw - 44)), colr if j else GOLD, cx, 1080, k * km, anchor="c")
        for j, (pl, colr, k0) in enumerate((("USE LTM", GOLD, T["m0"] + .1), ("STALE", GREY, T["c1"] - .1), ("NEVER", CORAL, T["c2"] - .1))):
            kc = ease_out(prog(t, k0, .3))
            x0 = 124 + j * 250
            sub, cc = surface()
            rrect(cc, x0, 1240, x0 + cw, 1316, 30); cc.set_source_rgba(*rgba(colr, k * kc)); cc.fill()
            img[:] = over(img, sub)
            text(img, pl, "headline", 50, INKD, x0 + cw / 2, 1250, k * kc, anchor="c")
        text(img, "Hypothetical EV of $1.1B.", "headline", 46, GREY, X, 1350, k * ke, shadow="dark")

    CQ = Q  # calendar quarters Q1 '25 .. Q1 '26

    def calendar(img, t):
        if t < T["pay"] - .05:
            return
        k = ease_out(prog(t, T["pay"] - .05, .3)) * (1 - prog(t, T["cta"] - .3, .25))
        if k <= 0:
            return
        snap = eio(prog(t, T["same"] - .05, .6))
        a2 = ease_out(prog(t, T["cal"] - .05, .25))
        text(img, "Different year-ends?", "display", min(90, fit("Different year-ends?", "display", 90, TW)), IVORY, X, 250, k, shadow="dark")
        text(img, "Same 12 months.", "display", min(90, fit("Same 12 months.", "display", 90, TW)), GOLD, X, 352, k * a2, shadow="dark")
        rows = (("A: YEAR ENDS DEC", 0, 640), ("B: YEAR ENDS MAR", 1, 980))
        sub, cc = surface()
        for lab, f0, y in rows:
            for j in range(5):
                x0 = bx(j)
                rrect(cc, x0, y, x0 + BW, y + 150, 16); cc.set_source_rgba(*rgba(BAR, .9 * k)); cc.fill()
            s0 = lerp(f0, 1, snap)
            col = mixc(CORAL, GOLD, snap)
            rrect(cc, bx(0) + s0 * SP - 12, y - 14, bx(0) + s0 * SP + 3 * SP + BW + 12, y + 164, 22)
            cc.set_source_rgba(*rgba(col, .95 * k)); cc.set_line_width(7); cc.stroke()
        img[:] = over(img, sub)
        for lab, f0, y in rows:
            text(img, lab, "headline", 52, IVORY, X, y - 76, k, shadow="dark")
            for j, (qa, yr, _) in enumerate(CQ):
                text(img, qa, "headline", 54, INKD, bx(j) + BW / 2, y + 14, k, anchor="c")
                text(img, yr, "headline", 50, INKD, bx(j) + BW / 2, y + 78, k, anchor="c")
            moving = 0 < snap < 1
            if f0 == 0:
                tg, colr = (f"FY TO DEC '25: {EV / FY:.1f}x", CORAL) if snap == 0 else (f"LTM TO MAR '26: {EV / LTM:.1f}x", GOLD)
            else:
                tg, colr = ("OWN FY: TO MAR '26", CORAL) if snap == 0 else ("LTM TO MAR '26", GOLD)
            text(img, tg, "headline", 52, colr, 860, y + 184, k * (0 if moving else 1), anchor="r", shadow="dark")
        text(img, "Now A and B compare.", "headline", 54, GOLD, X, 1262, k * ease_out(prog(t, T["same"] + .7, .25)), shadow="dark")
        text(img, "A = our company, EV $1.1B.", "headline", 46, GREY, X, 1330, k, shadow="dark")
        text(img, "Hypothetical companies.", "headline", 46, GREY, X, 1384, k, shadow="dark")

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        img[:] = cv2.addWeighted(img, 1 - ac, BG, ac, 0)
        for j, cl in enumerate(("Send this to a friend", "who'd say $130M.")):
            text(img, cl, "display", min(84, fit("Send this to a friend", "display", 84, TW)), GOLD if j else IVORY, X, 300 + j * 100, ac, shadow="dark")
        for j, (s_, colr) in enumerate((("LTM =", IVORY), ("FY + YTD", GOLD), ("- prior YTD", CORAL))):
            kj = ease_out(prog(t, T["cta"] + .15 + .35 * j, .3))
            text(img, s_, "display", 104, colr, 490, 560 + j * 120 + 24 * (1 - kj), ac * kj, anchor="c")
        # a small recap strip: the window keeps rolling from the fiscal year onto LTM
        roll = eio(prog(t, T["cta"] + 1.4, .8))
        sub, cc = surface()
        for i, (_, _, v) in enumerate(Q):
            x0 = 205 + i * 120
            hh = v * 6.5
            colr = GOLD if i == 4 else mixc(BAR, DIMB, roll) if i == 0 else BAR
            rrect(cc, x0, 1180 - hh, x0 + 96, 1180, 8); cc.set_source_rgba(*rgba(colr, ac)); cc.fill()
        fx0 = 195 + roll * 120
        rrect(cc, fx0, 940, fx0 + 3 * 120 + 116, 1194, 18); cc.set_source_rgba(*rgba(GOLD, .95 * ac)); cc.set_line_width(6); cc.stroke()
        img[:] = over(img, sub)
        lab = "FY: $100M" if roll < .02 else ("LTM: $110M" if roll > .98 else "")
        text(img, lab, "headline", 52, GOLD, 490, 1214, ac, anchor="c", shadow="dark")
        text(img, "Hypothetical example.", "headline", 46, GREY, 490, 1300, ac, anchor="c")

    def draw(t):
        img = BG.copy()
        ka = 1 - ease_out(prog(t, T["why"] - .4, .3))
        if ka > 0:
            chart(img, t, ka)
            header(img, t)
        multiples(img, t)
        calendar(img, t)
        cta(img, t)
        z = 1 + .012 * t / total
        M = cv2.getRotationMatrix2D((490, 960), 0, z)
        return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    json.dump(tl, open(work / "tl.json", "w"))
    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()})
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"lw_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (.1, "slide", .3), (T["fy"] - .1, "settle", .35), (T["new"], "clink", .35),
              (T["five"], "stamp", .45), (T["adds"], "slide", .4), (T["drops"], "slide", .4), (T["ltm"], "stamp", .5),
              (T["f_fy"], "type", .3), (T["f_ytd"], "type", .3), (T["f_prior"], "type", .3),
              (T["why"], "paper", .3), (T["m0"], "glow", .45), (T["m1"], "clink", .3), (T["m2"], "clink", .3),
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
    audio = F.mix(work, voice, starts, events, total, music, (T["why"] - .5, T["why"]))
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
