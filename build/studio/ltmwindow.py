"""The LTM window (25 Dec 2026, slot A, built 24 Dec 13:49 ET run; Gazette constitution v1.0; pillar A, investment
banking: trading comps).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. LTM EBITDA as a sliding twelve-month window: fiscal year $100M, the new first quarter $30M; LTM is $110M, not $130M
   (FY + new quarter - the same quarter last year). Binary numeric opening ($110M or $130M?). Payoff: the same EV reads
   11.0x on the stale year and 10.0x on LTM, so comps must sit on the same twelve months. Score 47.
2. Unlevering and relevering beta: strong interview value, but it is corporate finance (pillar C, slot A's last pillar). 42.
3. Sources and uses table: too close to the LBO reference within a week. 36.
4. Football field chart: weak mechanism. 33.
5. If-converted method: the 8 Dec convertible Reel covered the conversion. 34.
Picked 1. Share reason: a friend spreading comps for a superday gets the LTM formula as one picture they can redraw.
Creative distance: no column, no glass, no ruler: a row of quarter bars under a sliding gold window frame, a formula
strip that builds term by term, and two multiple cards at the end.

MODEL (hypothetical; locked): quarters Q1 25 to Q4 25 = 20, 25, 25, 30 ($M), FY 2025 = 100; Q1 26 = 30.
LTM to Q1 26 = Q2 25 + Q3 25 + Q4 25 + Q1 26 = 110 = 100 + 30 - 20. EV $1,100M (hypothetical): 1,100 / 100 = 11.0x,
1,100 / 110 = 10.0x. Labels commit only on completed states: the window total counts bar by bar as each value is said;
"LTM = ?" until the formula completes; every panel switches on the same frame.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; essential text 40 px or more. No real images.

    python3 build/studio/ltmwindow.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY, INKD = (246, 242, 234), (178, 184, 200), (26, 22, 34)
NAVY0, NAVY1 = (22, 28, 58), (10, 12, 28)
BAR, BAR_D = (150, 172, 232), (96, 116, 190)
GOLD, CORAL, MINT = (255, 196, 84), (255, 116, 104), (110, 226, 182)

Q = [("Q1 25", 20), ("Q2 25", 25), ("Q3 25", 25), ("Q4 25", 30), ("Q1 26", 30)]
FY = sum(v for _, v in Q[:4])
LTM = sum(v for _, v in Q[1:])
EV = 1100
assert FY == 100 and LTM == 110 == FY + Q[4][1] - Q[0][1]

BW, SP, X0 = 116, 148, 132                 # bar width, pitch, first bar x: bars end at 126 + 4*150 + 118 = 844
BASE, PXV = 1320, 18.0                     # base y; 13 px per $1M (a $30M bar is 390 px)
WY0, WY1 = 652, 1414                       # window frame


def bx(i):
    return X0 + i * SP


def eio(x):
    return ease_io(min(1, max(0, x)))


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
    for k in range(0, H, 48):                                       # a faint calendar grid
        c.move_to(0, k); c.line_to(W, k); c.set_source_rgba(1, 1, 1, .025); c.stroke()
    for k in range(0, W, 48):
        c.move_to(k, 0); c.line_to(k, H); c.set_source_rgba(1, 1, 1, .025); c.stroke()
    g = cairo.RadialGradient(470, 950, 40, 470, 950, 720)
    g.add_color_stop_rgba(0, *rgba((80, 90, 170), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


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
    T["hook_end"] = L["L2"]["a"] - .15
    T["o110"] = w("L1", "ten"); T["o130"] = w("L1", "thirty", 1)
    T["new"] = w("L1", "thirty"); T["trap"] = T["o130"]
    T["twelve"] = 0.0; T["four"] = w("L2", "four"); T["five"] = w("L2", "five")
    T["fy"] = 0.0; T["v"] = [-1.0] * 4
    T["slide"] = L["L3"]["a"]; T["slid"] = T["slide"]
    T["adds"] = w("L3", "thirty"); T["drops"] = w("L3", "twenty")
    T["ltm"] = max(L["L4"]["a"], T["drops"] + .7)                   # the window's left edge lands: LTM commits
    T["formula"] = w("L4", "last"); T["f_last"] = T["formula"]; T["f_ytd"] = w("L4", "plus"); T["f_prior"] = w("L4", "minus")
    T["why"] = L["L5"]["a"]; T["ev"] = w("L5", "one"); T["m10"] = w("L5", "ten"); T["m11"] = w("L5", "eleven"); T["m85"] = w("L5", "eight"); T["pricier"] = T["m85"]
    T["pay"] = L["L6"]["a"] - .1; T["cal"] = w("L6", "calendarize"); T["calz"] = w("L6", "same")
    T["cta"] = L["L7"]["a"] - .1
    BG = background()

    def trapk(t):
        return ease_out(prog(t, T["o130"] - .1, .3)) * (1 - prog(t, T["five"] + .6, .4))

    def pos_add(t):
        return eio(prog(t, T["adds"] - .2, .7))

    def fyview(t):
        return False

    def state(t):
        """window position (0 = FY 2025, 1 = LTM to Q1 26) and how many FY bars have been counted"""
        re = eio(prog(t, T["adds"] - .2, .7))                           # add: the window takes in the new quarter
        le = eio(prog(t, T["drops"], T["ltm"] - T["drops"]))            # the fix: the left edge lets go of the old one
        counted = sum(1 for x in T["v"] if t >= x)
        return (re, le), counted

    def draw(t):
        img = BG.copy()
        s, c = surface()
        hook = t < T["hook_end"]
        pos, counted = state(t)
        # ---------------- bars
        for i, (lab, v) in enumerate(Q):
            x = bx(i)
            grow = ease_out(prog(t, .15 + .4 * i, .4)) if i < 4 else ease_out(prog(t, T["new"] - .25, .45))
            h = v * PXV * grow
            col0, col1 = BAR, BAR_D
            if i == 4:
                col0, col1 = GOLD, (220, 150, 50)
            if i == 0 and t >= T["drops"]:
                k = pos[1]
                col0, col1 = mixc(BAR, (70, 74, 96), k), mixc(BAR_D, (56, 60, 80), k)
            lit = 0
            if not hook and i < 4 and counted > i and t < T["slide"]:
                lit = .6 * (1 - prog(t, T["v"][i] + .25, .6))
            gr = cairo.LinearGradient(x, 0, x + BW, 0)
            gr.add_color_stop_rgba(0, *rgba(mixc(col0, (255, 255, 255), lit))); gr.add_color_stop_rgba(1, *rgba(col1))
            rrect(c, x, BASE - h, x + BW, BASE, 10); c.set_source(gr); c.fill()
            if T["f_last"] - .1 <= t < T["why"] - .2:                    # the spoken formula lights its quarters in turn
                grp = 0 if t < T["f_ytd"] - .1 else (1 if t < T["f_prior"] - .1 else 2)
                on = (grp == 0 and i < 4) or (grp == 1 and i == 4) or (grp == 2 and i == 0)
                if on:
                    colr = (IVORY, GOLD, CORAL)[grp]
                    pk = .95
                    rrect(c, x - 7, BASE - h - 7, x + BW + 7, BASE + 4, 14); c.set_source_rgba(*rgba(colr, pk)); c.set_line_width(5); c.stroke()
            if i == 4 and False:
                pk = .5 + .5 * math.sin(2 * math.pi * t / 1.1)
                rrect(c, x - 6, BASE - h - 6, x + BW + 6, BASE + 6, 14); c.set_source_rgba(*rgba(GOLD, .3 + .5 * pk)); c.set_line_width(4); c.stroke()
        if False:
            for k0, (i0, i1), colr in ((T["o110"], (1, 4), GOLD), (T["o130"], (0, 4), CORAL)):
                kk = ease_out(prog(t, k0 - .1, .3)) * (1 - prog(t, T["hook_end"] - .3, .25))
                if kk > 0:
                    off = 0 if colr == GOLD else 14
                    c.set_dash([16, 10]); rrect(c, bx(i0) - 12 - off, WY0 + 30 - off, bx(i1) + BW + 12 + off, BASE + 54 + off, 24)
                    c.set_source_rgba(*rgba(colr, .95 * kk)); c.set_line_width(5); c.stroke(); c.set_dash([])
        c.move_to(100, BASE + 2); c.line_to(860, BASE + 2); c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(3); c.stroke()
        # ---------------- the window frame
        if True:
            fa = 1.0 - trapk(t)
            wx0 = lerp(bx(0) - 14, bx(1) - 14, pos[1])
            wx1 = lerp(bx(3) + BW + 14, bx(4) + BW + 14, pos[0])
            fcol = GOLD
            draw_k = fa
            c.save()
            rrect(c, wx0, WY0, wx1, WY1, 26)
            c.set_source_rgba(*rgba(GOLD, .07 * draw_k)); c.fill_preserve()
            c.set_dash([int(1400 * draw_k) + 1, 4000]); c.set_source_rgba(*rgba(fcol, .95)); c.set_line_width(7); c.stroke()
            c.restore()
            if T["o130"] - .1 <= t < T["five"] + 1.0:                       # the trap: five quarters, dashed coral
                k5 = ease_out(prog(t, T["o130"] - .1, .3)) * (1 - prog(t, T["five"] + .6, .4))
                c.set_dash([16, 10]); rrect(c, bx(0) - 28, WY0 - 22, bx(4) + BW + 22, WY1 - 50, 30)
                c.set_source_rgba(*rgba(CORAL, .95 * k5)); c.set_line_width(6); c.stroke(); c.set_dash([])
            if False:
                k5 = ease_out(prog(t, T["five"] - .05, .2)) * (1 - prog(t, T["v"][0] - .45, .2))
                c.set_dash([16, 10]); rrect(c, bx(0) - 26, WY0 - 24, bx(4) + BW + 26, WY1 + 12, 30)
                c.set_source_rgba(*rgba(CORAL, .95 * k5)); c.set_line_width(5); c.stroke(); c.set_dash([])
        img = over(img, s)
        # ---------------- bar labels
        for i, (lab, v) in enumerate(Q):
            x = bx(i) + BW / 2
            grow = ease_out(prog(t, .15 + .4 * i, .4)) if i < 4 else ease_out(prog(t, T["new"] - .25, .45))
            top = BASE - v * PXV * grow
            dim = .7 if (i == 0 and t >= T["drops"]) else 1
            if grow < 1:
                pass
            elif i == 4:
                if grow >= 1:
                    text(img, f"${v}M", "display", 46, GOLD, x, top - 58, 1, anchor="c", shadow="dark")
            else:
                text(img, f"${v}M", "display", 46, IVORY, x, top - 58, dim, anchor="c", shadow="dark")
            text(img, lab, "headline", 46, GOLD if i == 4 else GREY, x, BASE + 14, dim if i == 0 else 1, anchor="c", shadow="dark")
        # year brackets
        text(img, "FY 2025", "headline", 44, GREY, (bx(0) + bx(3) + BW) / 2, BASE + 70, 0, anchor="c", tracking=2, shadow="dark")
        for k0, i0, lab, colr, dy in ((T["adds"], 4, "+30", IVORY, -1), (T["drops"], 0, "-20", CORAL, 1)):
            if k0 - .1 <= t < k0 + 1.4:
                u = prog(t, k0 - .1, 1.5)
                ytop = BASE - Q[i0][1] * PXV
                text(img, lab, "display", 60, colr, bx(i0) + BW / 2, (ytop + 120 - 70 * ease_out(u) if dy < 0 else ytop + 30 + 90 * ease_out(u)), (1 - prog(u, .7, .3)), anchor="c", shadow="dark")
        if T["o130"] - .1 <= t < T["five"] + 1.0:
            k5 = ease_out(prog(t, T["o130"] - .1, .3)) * (1 - prog(t, T["five"] + .6, .4))
            pass
        # ---------------- window tag on the frame's bottom edge
        if True:
            fa = 1.0
            wx0 = lerp(bx(0) - 14, bx(1) - 14, pos[1])
            wx1 = lerp(bx(3) + BW + 14, bx(4) + BW + 14, pos[0])
            moving = 0 < pos[0] < 1 or 0 < pos[1] < 1
            if pos[1] >= 1:
                tag, tcol = "LTM TO Q1 26", GOLD
            elif pos[0] > 0:
                tag, tcol = "", GOLD
            else:
                tag, tcol = "FY 2025: $100M", GOLD
            ta = fa * (0 if (moving or not tag) else 1) * ease_out(prog(t, 1.8, .3)) * (1 - trapk(t))
            sub, cc = surface()
            cx = (wx0 + wx1) / 2
            tw = 500
            rrect(cc, cx - tw / 2, WY1 - 32, cx + tw / 2, WY1 + 32, 32); cc.set_source_rgba(*rgba(tcol, ta)); cc.fill()
            img[:] = over(img, sub)
            text(img, tag, "headline", fit(tag, "headline", 46, tw - 30), INKD, cx, WY1 - 28, ta, anchor="c", tracking=1)
            if T["five"] - .05 <= t < T["slide"] - .1:
                k5 = ease_out(prog(t, T["five"] - .05, .2)) * (1 - prog(t, T["slide"] - .3, .2))
                pass
        scene2(img, t)
        scene3(img, t)
        captions(img, t)
        pills(img, t)
        hk = 1 - ease_out(prog(t, T["why"] - .1, .3))
        text(img, "HYPOTHETICAL", "headline", 40 if t < T["hook_end"] else 46, GREY, 856 if t < T["hook_end"] else 142, 246 if t < T["hook_end"] else 716, min(1, hk), anchor="r" if t < T["hook_end"] else "l", shadow="dark")
        z = 1 + .012 * t / total
        M = cv2.getRotationMatrix2D((540, 960), 0, z)
        return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def scene2(img, t):
        """The multiples beat: one EV over three EBITDA answers, each card on its own word."""
        if not (T["why"] - .15 <= t < T["pay"] + .3):
            return
        k = ease_out(prog(t, T["why"] - .15, .2)) * (1 - prog(t, T["pay"], .25))
        img[:] = cv2.addWeighted(img, 1 - k, BG, k, 0)
        cards = (("LTM", "$110M", "10.0x", w("L5", "enterprise"), GOLD), ("LAST FY", "$100M", "11.0x", T["m11"], GREY), ("TRAP", "$130M", "8.5x", T["m85"], CORAL))
        sub, cc = surface()
        for j, (_, _, _, k0, col) in enumerate(cards):
            x0 = 120 + j * 250
            ck = ease_out(prog(t, k0 - .15, .3))
            rrect(cc, x0, 760, x0 + 236, 1120, 28)
            if j == 0:
                rrect(cc, x0, 1128, x0 + 236, 1196, 22); cc.set_source_rgba(*rgba(GOLD, .95 * k * ease_out(prog(t, T["m10"], .3)))); cc.fill()
                rrect(cc, x0, 760, x0 + 236, 1120, 28); cc.set_source_rgba(*rgba((32, 40, 84), .96 * k * ck)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(col, .95 * k * ck)); cc.set_line_width(5); cc.stroke()
        img[:] = over(img, sub)
        text(img, "HYPOTHETICAL", "headline", 46, GREY, 490, 540, k, anchor="c", tracking=2)
        text(img, "EV $1.1B", "display", 96, IVORY, 490, 600, k, anchor="c")
        for j, (lab, den, mult, k0, col) in enumerate(cards):
            ck = ease_out(prog(t, k0 - .15, .3))
            cx = 120 + j * 250 + 118
            text(img, lab, "headline", fit(lab, "headline", 46, 214), col, cx, 786, k * ck, anchor="c")
            text(img, "EBITDA", "headline", 44, GREY, cx, 844, k * ck, anchor="c")
            text(img, den, "display", 58, IVORY, cx, 900, k * ck, anchor="c")
            text(img, mult, "display", 80, col, cx, 1010, k * ck, anchor="c")
        pk = ease_out(prog(t, T["m85"] + .6, .3))
        text(img, "5 quarters: 8.5x, about 15% too low.", "display", fit("5 quarters: 8.5x, about 15% too low.", "display", 60, 720), CORAL, 490, 1250, k * pk, anchor="c")
        text(img, "USE THIS", "headline", 44, INKD, 238, 1140, k * ease_out(prog(t, T["m10"], .3)), anchor="c")

    CQ = ["Q4 24", "Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26"]

    def scene3(img, t):
        """Calendarizing: two hypothetical comps with different year-ends snap onto the same LTM window."""
        if t < T["pay"] - .1:
            return
        k = ease_out(prog(t, T["pay"] - .1, .35))
        img[:] = cv2.addWeighted(img, 1 - k, BG, k, 0)
        snap = eio(prog(t, T["cal"] + .1, .6))
        text(img, "CALENDAR QUARTERS", "headline", 44, MINT, 132, 690, k, tracking=2)
        sub, cc = surface()
        cw, pitch, x0 = 108, 120, 132
        rows = (("A: FISCAL YEAR ENDS DEC", 1, 860), ("B: FISCAL YEAR ENDS SEP", 0, 1130))
        for lab, f0, y in rows:
            for j in range(6):
                rrect(cc, x0 + j * pitch, y, x0 + j * pitch + cw, y + 120, 14); cc.set_source_rgba(*rgba(BAR, .85 * k)); cc.fill()
            s0 = lerp(f0, 2, snap)
            bxa, bxb = x0 + s0 * pitch - 10, x0 + (s0 + 3) * pitch + cw + 10
            col = mixc(CORAL, GOLD, snap)
            rrect(cc, bxa, y - 14, bxb, y + 134, 20); cc.set_source_rgba(*rgba(col, .95 * k)); cc.set_line_width(7); cc.stroke()
        img[:] = over(img, sub)
        for lab_, f0_, y_ in rows:
            for j, q in enumerate(CQ):
                qa, yr = q.split()
                text(img, qa, "headline", 42, INKD, x0 + j * pitch + cw / 2, y_ + 10, k, anchor="c")
                text(img, "'" + yr, "headline", 40, INKD, x0 + j * pitch + cw / 2, y_ + 62, k, anchor="c")
        for lab, f0, y in rows:
            text(img, lab, "headline", fit(lab, "headline", 46, 700), IVORY, x0, y - 74, k)
            tg = "OWN FISCAL YEAR" if snap < 1 else "SAME LTM"
            text(img, tg, "headline", 46, mixc(CORAL, GOLD, snap), 840, y + 148, k * (0 if 0 < snap < 1 else 1), anchor="r")
        text(img, "HYPOTHETICAL", "headline", 46, GREY, x0, 1396, k, tracking=2)

    def pills(img, t):
        end = T["why"] - .6
        if t > end + .3:
            return
        a = 1 - prog(t, end, .3)
        res = t >= T["ltm"]
        for i, lab in enumerate(("$110M", "$130M")):
            x0 = 130 + i * 280
            y0 = 546
            sub, cc = surface()
            pul = .2
            if t < T["hook_end"]:
                kk = T["o110"] if i == 0 else T["o130"]
                pul = .2 + .8 * math.sin(math.pi * min(1, prog(t, kk - .1, .7)))
            fill = mixc((40, 48, 92), (80, 92, 160), pul)
            if res:
                fill = GOLD if i == 0 else (40, 44, 64)
            rrect(cc, x0, y0, x0 + 256, y0 + 120, 30)
            cc.set_source_rgba(*rgba(fill, .95 * a)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(IVORY if not res or i == 0 else GREY, .8 * a)); cc.set_line_width(3); cc.stroke()
            if res and i == 1:
                cc.move_to(x0 + 26, y0 + 102); cc.line_to(x0 + 230, y0 + 18); cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 70, INKD if (res and i == 0) else (GREY if res else IVORY), x0 + 128, y0 + 18, a, anchor="c")

    X, TW = 130, 720

    def captions(img, t):
        FF = lambda s_, sz, role="display": fit(s_, role, sz, TW)
        foot = lambda lines, a: [text(img, q, "headline", 42, GREY, X + 4, 1450 - 46 * (len(lines) - i), a, shadow="dark") for i, q in enumerate(lines)]
        if t < T["hook_end"] + .1:
            a = 1 - prog(t, T["hook_end"] - .1, .2)
            text(img, "COMPS QUESTION", "headline", 40, MINT, X + 4, 246, a, tracking=3, shadow="dark")
            text(img, "FY 2025: $100M.", "display", 72, IVORY, X, 292, a, shadow="dark")
            text(img, "New quarter: $30M.", "display", FF("New quarter: $30M.", 72), GOLD, X, 374, a, shadow="dark")
            text(img, "LTM EBITDA?", "display", 72, IVORY, X, 456, a, shadow="dark")
        elif t < T["slide"] - .1:
            a = ease_out(prog(t, T["hook_end"] + .1, .2)) * (1 - prog(t, T["slide"] - .3, .2))
            l1, l2 = "LTM = the last", "twelve months."
            text(img, l1, "display", 88, IVORY, X, 250, a, shadow="dark")
            text(img, l2, "display", 88, GOLD, X, 352, a, shadow="dark")
            l3 = "5 quarters = $130M?" if t < T["five"] - .05 else "Not 5 quarters."
            text(img, l3, "display", 70, CORAL, X, 456, a, shadow="dark")
            pos_, counted = state(t)
            if False:
                tot = sum(v for _, v in Q[:counted])
                lbl = " + ".join(str(v) for _, v in Q[:counted]) + (f" = {tot}" if counted == 4 else "")
                text(img, lbl, "display", 70, IVORY, X, 466, a * ease_out(prog(t, T["v"][0], .2)), shadow="dark")
        elif t < T["why"] - .1:
            a = ease_out(prog(t, T["slide"] - .1, .2)) * (1 - prog(t, T["why"] - .3, .2))
            (re, le), _ = state(t)
            if t < T["ltm"]:
                text(img, "Roll the window", "display", FF("Roll the window", 88), IVORY, X, 250, a, shadow="dark")
                text(img, "forward.", "display", 88, GOLD, X, 352, a, shadow="dark")
                (re_, le_), _ = state(t)
                if le_ > 0:
                    terms = "100 + 30 - 20"
                elif re_ > 0:
                    terms = "100 + 30"
                else:
                    terms = ""
                text(img, terms, "display", 76, IVORY, X, 456, a, shadow="dark")
            else:
                text(img, "LTM = $110M", "display", 110, GOLD, X, 250, a * ease_out(prog(t, T["ltm"], .25)), shadow="dark")
                text(img, "100 + 30 - 20 = 110", "display", 70, IVORY, X, 380, a, shadow="dark")
                fa_ = ease_out(prog(t, T["formula"] - .1, .25))
                xo = 0
                for word, colr, k0 in (("FY", IVORY, T["f_last"]), ("+ YTD", GOLD, T["f_ytd"]), ("- prior YTD", CORAL, T["f_prior"])):
                    text(img, word, "display", 60, colr, X + xo, 458, a * ease_out(prog(t, k0 - .1, .2)), shadow="dark")
                    xo += C.E.font("display", 60).getlength(word + " ") + 6
        elif t < T["pay"]:
            a = ease_out(prog(t, T["why"] - .1, .2)) * (1 - prog(t, T["pay"] - .2, .2))
            text(img, "Same company,", "display", 84, IVORY, X, 250, a, shadow="dark")
            text(img, "three answers.", "display", 84, GOLD, X, 350, a, shadow="dark")
        else:
            a = ease_out(prog(t, T["pay"], .25)) * (1 - prog(t, T["cta"] - .2, .2))
            l1, l2 = "Different fiscal years?", "Calendarize."
            szc = min(FF(l1, 84), 84)
            text(img, l1, "display", szc, IVORY, X, 250, a, shadow="dark")
            text(img, l2, "display", szc, GOLD, X, 250 + szc + 12, a * ease_out(prog(t, T["cal"] + .6, .2)), shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            if ac > 0:                                                  # a clean closing card
                img[:] = cv2.addWeighted(img, 1 - ac, BG, ac, 0)
                for j, cl in enumerate(("Send this to a friend", "who'd say $130M.")):
                    text(img, cl, "display", 72, GOLD, X, 300 + j * 86, ac, shadow="dark")
                text(img, "LTM =", "display", 110, IVORY, 540, 760, ac, anchor="c")
                text(img, "FY + YTD", "display", 110, MINT, 540, 890, ac, anchor="c")
                text(img, "- prior YTD", "display", 110, CORAL, 540, 1020, ac, anchor="c")
                text(img, "Hypothetical example.", "headline", 44, GREY, 540, 1220, ac, anchor="c")

    meta = dict(total=total, T={k: (round(float(v), 2) if not isinstance(v, list) else [round(float(x), 2) for x in v]) for k, v in T.items()})
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"lw_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (.15, "slide", .3), (T["twelve"], "paper", .3)]
    events += [(x, "clink", .35) for x in T["v"]] + [(T["fy"], "settle", .4), (T["slide"], "slide", .45), (T["slid"] - .05, "settle", .35),
               (T["adds"], "type", .35), (T["drops"], "type", .35), (T["ltm"], "stamp", .5), (T["m10"], "glow", .4), (T["pay"], "zero", .55),
               (T["cta"], "paper", .3)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["pay"] - .4, T["pay"]))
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
