"""The growth gap (24 Dec 2026, slot B, rescue run 13:49 ET; Gazette constitution v1.0; pillar F, practical interview prep).

Complements slot A of the same day (studio-tv-glass: how much of a DCF is terminal value). Slot B answers the classic
follow-up: why is the perpetuity growth rate the most dangerous input in a DCF?

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Growth doubles, 4% to 8%, at a 10% discount rate: does terminal value double or triple? It triples ($200M to $600M)
   because the gap r - g falls from 6 points to 2. One more point (9%) doubles it again; at 10% the formula breaks.
   Binary numeric opening (the format of #6, #7, #14). Payoff an interviewee can repeat: "terminal value runs on the
   gap; keep long-run growth below the discount rate and the economy's growth." Score 49.
2. Exit multiple vs perpetuity growth cross-check (implied multiple): strong interview value, weak hook, two models on
   screen at once. 40.
3. Mid-year convention: niche. 30.
4. Why the discount rate falls when a company adds cheap debt (WACC): taught 10 Nov. 33.
5. Unlevered vs levered FCF in a DCF: useful but no single moving mechanism. 37.
Picked 1. Share reason: a friend with a DCF interview gets the "why must g stay below r?" answer as one picture.
Creative distance (repetition register): not the A-slot glass (no glass, no discount stream, no blocks crossing); hero
is a horizontal rate RULER whose gold GAP segment is the divisor, driving a vertical VALUE COLUMN that breaks through
the top of the frame; a centred-left column with a right readout stack (not the upper-stage / low-band grid).

MODEL (hypothetical; locked; the only source of every number, label and graphic): Gordon growth terminal value
TV = next year's cash flow / (r - g), next year's cash flow $12M (held fixed as the input), r = 10%.
g 4% -> 12 / 6% = $200M; 5% -> $240M; 6% -> $300M; 7% -> $400M; 8% -> $600M (3x of $200M; gap 6 -> 2 points, a third);
9% -> $1,200M (doubles again); 10% -> gap 0, no finite value. Value column 1 px per $1M; ruler 70 px per 1 point.
Growth and gap labels change only on a committed state; the TV readout counts in step with the column (same eased u).

ATTENTION TIMELINE: 0 s premise on screen (4% -> 8% ghost on the ruler, two option pills 2x / 3x, the column at $200M
with a ghost "?"); 3 to 12 s the formula (cash flow / gap) lands with the first state ($200M); 12 to 18 s four quickening
steps to $600M; "triples": the 3x pill locks, 2x struck; 20 to 24 s 9% sends the column through the top of the frame,
10% zeroes the gap and the column shatters; then the payoff and the one ask on screen.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; nothing under 34 px. No real images.

    python3 build/studio/gapgrowth.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

# palette: deep teal-ink night, coral for the discount-rate wall, sea-green growth, gold for the gap, pale value column
IVORY, GREY, SEA, CORAL, GOLD, INKD = (242, 244, 238), (170, 190, 192), (92, 214, 160), (255, 112, 96), (255, 204, 72), (20, 30, 34)
COL, COL_D = (214, 230, 255), (120, 150, 200)

CF, R = 12.0, 10                                  # $12M next year; discount rate 10%
STATES = [4, 5, 6, 7, 8, 9, 10]                   # growth, in points


def tv(g):
    return None if g >= R else CF / ((R - g) / 100)


assert [round(tv(g)) for g in STATES[:-1]] == [200, 240, 300, 400, 600, 1200]

RX0, RX1 = 150, 830                               # ruler 0% .. 10%
PP = (RX1 - RX0) / R                               # 70 px a point
RY0, RY1 = 1222, 1280                              # ruler band
CX0, CX1, CBASE = 150, 430, 1138                   # the value column
PXM = .75                                          # px per $1M
PX_R = 466                                         # right readout column x
RW = 360                                           # its width (ends at 850)


def lerp(a, b, k):
    return a + (b - a) * k


def eio(x):
    return ease_io(min(1, max(0, x)))


def mixc(a, b, k):
    return tuple(int(lerp(a[i], b[i], k)) for i in range(3))


def money(v):
    if v is None:
        return "NO ANSWER"
    if v >= 1000 - 1e-6:
        return f"${v / 1000:.1f}B" if v < 10000 else f"${v / 1000:.0f}B"
    return f"${v:.0f}M"


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgba(0, *rgba((16, 40, 46))); g.add_color_stop_rgba(.6, *rgba((10, 26, 32))); g.add_color_stop_rgba(1, *rgba((6, 14, 18)))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(-40, 80):                                         # fine diagonal hatching: a drafting table
        x = k * 36
        c.move_to(x, 0); c.line_to(x + H * .35, H); c.set_source_rgba(1, 1, 1, .022); c.stroke()
    g = cairo.RadialGradient(290, 900, 30, 290, 900, 760)
    g.add_color_stop_rgba(0, *rgba((60, 140, 150), .20)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["gapgrowth"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["hook_end"] = L["L2"]["a"] - .2
    T["gap"] = w("L2", "gap"); T["cash"] = w("L2", "cash"); T["div"] = w("L2", "divided"); T["minus"] = w("L3", "minus")
    T["c4"] = w("L3", "two")                                         # $200M commits on "two (hundred)"
    T["s5"], T["c5"] = w("L4a", "five"), w("L4a", "two")
    T["s6"], T["c6"] = L["L4b"]["a"], w("L4b", "three")
    T["s7"], T["c7"] = L["L4c"]["a"], w("L4c", "four")
    T["s8"], T["c8"] = L["L4d"]["a"], w("L4d", "six")
    T["triple"] = w("L5", "triples"); T["shrank"] = w("L5", "six")
    T["s9"], T["c9"] = w("L6", "nine"), w("L6", "doubles")
    T["s10"], T["c10"] = w("L6", "ten"), w("L6", "formula")
    T["breaks"] = w("L6", "breaks")
    T["pay"] = L["L7"]["a"] - .1
    T["below"] = w("L7", "divide"); T["runs"] = w("L7", "with"); T["m4"] = w("L7", "times"); T["m8"] = w("L7", "times", 1)
    T["cta"] = L["L7"]["b"] + 1.7
    # state schedule: (start of the move, commit) per growth value
    SCHED = [(-1.0, 0.0, 4)]                                         # the 4% state ($200M) is the premise, committed on frame 0
    for g in (5, 6, 7, 8, 9, 10):
        a, b = T[f"s{g}"], T[f"c{g}"]
        a = min(a, b - .35)
        SCHED.append((a, b, g))

    def state(t):
        """Committed growth (or None before $200M) and the in-motion growth for the graphics (float)."""
        com, mov, u = None, 4.0, 0.0
        prev = 4
        for a, b, g in SCHED:
            if t >= b:
                com, mov, prev = g, float(g), g
            elif t >= a:
                u = eio((t - a) / (b - a))
                mov = lerp(prev if com is not None else 4, g, u)
                return com, mov, u, g
        return com, mov, 1.0, com

    BG = background()

    def col_val(mov, com):
        """Exact model value at the moving growth: TV = 12 / (10% - g). The column and its number share it."""
        if com is None:
            return 200.0
        return CF / max(R - mov, 1e-4) * 100

    CAPV = 1300.0                                                    # the column leaves the scale above $1.3B

    def draw_main(t):
        img = BG.copy()
        s, c = surface()
        hook = t < T["hook_end"]
        com, mov, u, tgt = state(t)
        broken = t >= T["c10"]
        moving = tgt != com and u < 1
        val = col_val(mov, com)
        # ---------------- the value column (0.75 px per $1M; capped at the top of the safe area)
        top = CBASE - min(val, CAPV) * PXM
        if broken:                                                      # the column collapses: no finite value
            k = eio(prog(t, T["c10"], .55))
            top = lerp(CBASE - CAPV * PXM, CBASE, k)
            if False:
                c.rectangle(CX0, top, CX1 - CX0, CBASE - top); c.set_source_rgba(*rgba(mixc(COL, CORAL, min(1, k * 2.5)), .95 * (1 - .5 * k))); c.fill()
                for v in range(0, 14):
                    yy = top + v * 75 * (1 - k)
                    c.move_to(CX0, yy); c.line_to(CX1, yy); c.set_source_rgba(*rgba(INKD, .35)); c.set_line_width(3); c.stroke()
            c.set_dash([12, 9]); c.rectangle(CX0, CBASE - 330, CX1 - CX0, 330)
            c.set_source_rgba(*rgba(CORAL, .75)); c.set_line_width(4); c.stroke(); c.set_dash([])
        else:
            g = cairo.LinearGradient(CX0, 0, CX1, 0)
            g.add_color_stop_rgba(0, *rgba(COL, .95)); g.add_color_stop_rgba(1, *rgba(COL_D, .95))
            c.rectangle(CX0, top, CX1 - CX0, CBASE - top); c.set_source(g); c.fill()
            for v in range(100, int(min(val, CAPV)) + 1, 100):         # $100M bands
                yy = CBASE - v * PXM
                c.move_to(CX0, yy); c.line_to(CX1, yy); c.set_source_rgba(*rgba(INKD, .35)); c.set_line_width(3); c.stroke()
            yb = lerp(CBASE + 100, top - 200, (t / 2.2) % 1)            # a moving sheen
            c.save(); c.rectangle(CX0, top, CX1 - CX0, CBASE - top); c.clip()
            gr = cairo.LinearGradient(0, yb - 90, 0, yb + 90)
            gr.add_color_stop_rgba(0, 1, 1, 1, 0); gr.add_color_stop_rgba(.5, 1, 1, 1, .22); gr.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.rectangle(CX0, 0, CX1 - CX0, CBASE); c.set_source(gr); c.fill(); c.restore()
            if hook:                                                    # a ghost of the answer swings between 2x and 3x
                sw = .5 - .5 * math.cos(2 * math.pi * t / 1.4)
                gy = CBASE - lerp(400, 600, sw) * PXM
                c.rectangle(CX0, gy, CX1 - CX0, top - gy); c.set_source_rgba(*rgba(GOLD, .22)); c.fill()
            if hook or t < T["triple"] + 1.5:                          # the quiz on the column: where 2x and 3x would be
                qa = 1.0 if t < T["triple"] else 1 - prog(t, T["triple"] + 1.0, .5)
                for mult in (2, 3):
                    yy = CBASE - 200 * mult * PXM
                    pul = .5 + .5 * math.sin(2 * math.pi * (t / 1.4 - mult / 2)) if hook else .3
                    win = (mult == 3 and t >= T["triple"])
                    c.set_dash([14, 10]); c.move_to(CX0 - 6, yy); c.line_to(CX1 + 6, yy)
                    c.set_source_rgba(*rgba(GOLD if (hook or win) else GREY, (.5 + .45 * pul) * qa)); c.set_line_width(4); c.stroke(); c.set_dash([])
            # the increment from the last committed state, lit for a moment after each commit
            for (a_, b_, g_), (_, _, gp) in zip(SCHED[1:6], SCHED[:5]):
                if b_ <= t < min(b_ + 1.4, T["triple"] - .1) and com == g_ and not moving:
                    k = 1 - prog(t, b_ + .8, .6)
                    y_old = CBASE - tv(gp) * PXM
                    c.rectangle(CX0, top, CX1 - CX0, y_old - top); c.set_source_rgba(*rgba(GOLD, .55 * k)); c.fill()
            if val > CAPV:                                              # off the scale: chevrons stream upward
                k = min(1, (val - CAPV) / 800)
                for i in range(3):
                    yy = top - 16 - ((t * 140 + i * 40) % 120)
                    c.move_to(CX0 + 40, yy + 26); c.line_to((CX0 + CX1) / 2, yy); c.line_to(CX1 - 40, yy + 26)
                    c.set_source_rgba(*rgba(GOLD, .9 * k)); c.set_line_width(6); c.stroke()
        c.move_to(CX0 - 30, CBASE + 2); c.line_to(CX1 + 30, CBASE + 2); c.set_source_rgba(*rgba(IVORY, .55)); c.set_line_width(3); c.stroke()

        # ---------------- the ruler: 0% .. 10%, growth fill, gold gap, coral wall
        rrect(c, RX0, RY0, RX1, RY1, 10); c.set_source_rgba(1, 1, 1, .07); c.fill()
        gx = RX0 + mov * PP
        if hook:                                                        # premise: 4% lit, a ghost reaching for 8%
            pul = eio(prog(t, .1, .7)) * (1 - .25 * (.5 - .5 * math.cos(2 * math.pi * max(0, t - .8) / 1.6)))
            gh = RX0 + lerp(4, 8, pul) * PP
            rrect(c, RX0, RY0, gh, RY1, 10); c.set_source_rgba(*rgba(SEA, .6)); c.fill()
            c.move_to(RX0 + 8 * PP, RY0 - 18); c.line_to(RX0 + 8 * PP, RY1 + 18); c.set_source_rgba(*rgba(SEA, .9)); c.set_line_width(4); c.stroke()
        rrect(c, RX0, RY0, gx, RY1, 10); c.set_source_rgba(*rgba(SEA, .95)); c.fill()
        if gx < RX1 - 1:                                               # the gap: the divisor
            gpul = .35 * math.sin(math.pi * prog(t, T["gap"] - .1, .9)) if not hook else 0
            c.rectangle(gx + 3, RY0, RX1 - gx - 3, RY1 - RY0); c.set_source_rgba(*rgba(mixc(GOLD, (255, 240, 190), gpul), .95)); c.fill()
            for x in np.arange(gx + 3, RX1, 14):
                c.move_to(x, RY1); c.line_to(min(RX1, x + 14), RY0); c.set_source_rgba(*rgba(INKD, .25)); c.set_line_width(2); c.stroke()
        for p_ in range(0, R + 1):
            x = RX0 + p_ * PP
            c.move_to(x, RY1 + 2); c.line_to(x, RY1 + (14 if p_ % 5 == 0 else 8)); c.set_source_rgba(*rgba(IVORY, .55)); c.set_line_width(2); c.stroke()
        c.move_to(RX1, RY0 - 26); c.line_to(RX1, RY1 + 26); c.set_source_rgba(*rgba(CORAL, 1)); c.set_line_width(7); c.stroke()   # the wall
        if broken:                                                      # gap closed: a ring at the wall, then a slow pulse
            k = prog(t, T["c10"], .6)
            c.arc(RX1, (RY0 + RY1) / 2, 30 + 90 * k, 0, 2 * math.pi); c.set_source_rgba(*rgba(CORAL, .6 * (1 - k))); c.set_line_width(5); c.stroke()
            pk = .5 + .5 * math.sin(2 * math.pi * t / 1.2)
            c.arc(RX1, (RY0 + RY1) / 2, 18 + 8 * pk, 0, 2 * math.pi); c.set_source_rgba(*rgba(CORAL, .35 + .3 * pk)); c.set_line_width(4); c.stroke()
        # the gap lifts off the ruler into the formula (on "gap")
        fl = prog(t, T["gap"] - .05, .7)
        if 0 < fl < 1 or (fl >= 1 and t < T["minus"] - .05):
            m = eio(fl)
            x0 = lerp(RX0 + 4 * PP + 3, PX_R, m); x1 = lerp(RX1, PX_R + 170, m)
            y0 = lerp(RY0, 846, m); y1 = lerp(RY1, 912, m)
            rrect(c, x0, y0, x1, y1, 12); c.set_source_rgba(*rgba(GOLD, .95)); c.fill()
        img = over(img, s)
        if fl >= 1 and t < T["minus"] - .05:
            text(img, "6%", "display", 52, INKD, PX_R + 85, 848, 1, anchor="c")

        if hook or t < T["triple"] + 1.5:
            qa = 1.0 if t < T["triple"] else 1 - prog(t, T["triple"] + 1.0, .5)
            for mult in (2, 3):
                yy = CBASE - 200 * mult * PXM
                if hook:
                    text(img, f"{mult}x" if hook else "3x", "display", 50, GOLD, CX0 + 12, yy - 60, qa * (1 if hook or mult == 3 or t < T["triple"] else .4), shadow="dark")
        for (a_, b_, g_), (_, _, gp) in zip(SCHED[1:6], SCHED[:5]):
            if b_ <= t < min(b_ + 1.4, T["triple"] - .1) and com == g_ and not moving:
                k = ease_out(prog(t, b_, .15)) * (1 - prog(t, b_ + 1.0, .4))
                inc = tv(g_) - tv(gp)
                y_old = CBASE - tv(gp) * PXM
                if y_old - top >= 80:
                    text(img, f"+{money(inc)}", "display", 50, INKD, (CX0 + CX1) / 2, (top + y_old) / 2 - 30, k, anchor="c")
                else:
                    text(img, f"+{money(inc)}", "display", 50, GOLD, (CX0 + CX1) / 2, top - 140, k, anchor="c", shadow="dark")
        if T["c8"] <= t < T["triple"] + 1.2:                           # the bar meets the 3x line
            fk = math.sin(math.pi * min(1, prog(t, T["c8"], .5))) if t < T["c8"] + .5 else .6
            yy = CBASE - 600 * PXM
            sub, cc = surface()
            cc.move_to(CX0 - 14, yy); cc.line_to(CX1 + 14, yy); cc.set_source_rgba(*rgba(GOLD, .9 * fk)); cc.set_line_width(8); cc.stroke()
            img[:] = over(img, sub)
        if T["triple"] - .1 <= t < T["s9"] - .1:                         # the triple, shown: three $200M blocks
            ka = ease_out(prog(t, T["triple"] - .1, .25)) * (1 - prog(t, T["s9"] - .35, .2))
            sub, cc = surface()
            for v in (200, 400):
                yy2 = CBASE - v * PXM
                cc.move_to(CX0, yy2); cc.line_to(CX1, yy2); cc.set_source_rgba(*rgba(IVORY, ka)); cc.set_line_width(7); cc.stroke()
            img[:] = over(img, sub)
            for j in range(3):
                text(img, f"$200M", "display", 46, INKD, (CX0 + CX1) / 2, CBASE - (j * 200 + 100) * PXM - 28, ka, anchor="c")
        # ---------------- ruler labels (committed state only)
        gcom = com
        gap = R - gcom
        text(img, "0%", "headline", 46, GREY, RX0, RY1 + 20, 1, shadow="dark")
        text(img, "DISCOUNT RATE 10%", "headline", 42, CORAL, RX1, RY1 + 20, 1, anchor="r", tracking=1, shadow="dark")
        text(img, "GROWTH 4% TO 8%" if hook else f"GROWTH {gcom}%", "headline", 48, SEA, RX0 + 4, RY0 - 66, 1, tracking=1, shadow="dark")
        if not hook and not moving and gap >= 1:
            gxm = (RX0 + gcom * PP + RX1) / 2 if gap >= 3 else RX1 - 16
            text(img, f"GAP {gap}%", "headline", 48, GOLD, gxm, RY0 - 66, 1, anchor="c" if gap >= 3 else "r", shadow="dark")
        # ---------------- column value tag (committed values only; hidden while the column moves)
        if not broken and not moving:
            v = tv(gcom)
            if top > 330:
                text(img, money(v), "display", 60, IVORY, (CX0 + CX1) / 2, top - 72, 1, anchor="c", shadow="dark")
            else:
                text(img, money(v), "display", 60, INKD, (CX0 + CX1) / 2, top + 14, 1, anchor="c")
        if hook:
            text(img, "?", "display", 110, GOLD, CX1 + 40, CBASE - 500 * PXM - 70, .6 + .4 * math.sin(2 * math.pi * t / 1.4), anchor="c", shadow="dark")
        if broken:
            na = 1.0
            text(img, "NO FINITE", "display", 46, CORAL, (CX0 + CX1) / 2, CBASE - 250, na, anchor="c", shadow="dark")
            text(img, "VALUE", "display", 46, CORAL, (CX0 + CX1) / 2, CBASE - 190, na, anchor="c", shadow="dark")

        # ---------------- right readout stack (one model, committed values; numbers snap on the commit frame)
        pills(img, t)
        if not hook:
            ra = ease_out(prog(t, T["hook_end"], .3))
            ca = ra * ease_out(prog(t, T["cash"] - .1, .3))
            text(img, "NEXT CASH FLOW", "headline", fit("NEXT CASH FLOW", "headline", 46, RW), GREY, PX_R, 626, ca, shadow="dark")
            text(img, "$12M", "display", 70, IVORY, PX_R, 676, ca, shadow="dark")
            dv = ease_out(prog(t, T["div"] - .1, .4))
            c2s, c2 = surface()
            c2.move_to(PX_R, 772); c2.line_to(PX_R + 340 * dv, 772); c2.set_source_rgba(*rgba(IVORY, .7 * ra)); c2.set_line_width(4); c2.stroke()
            img[:] = over(img, c2s)
            ga = ra * ease_out(prog(t, T["gap"] - .15, .3))
            text(img, "THE GAP: r - g", "headline", 46, GOLD, PX_R, 788, ga, shadow="dark")
            gl = f"10% - {gcom}% = {gap}%"
            text(img, gl, "display", fit(gl, "display", 68, RW), IVORY, PX_R, 840, ra * ease_out(prog(t, T["minus"] - .1, .2)) * (.35 if moving else 1), shadow="dark")
            ta = ra * ease_out(prog(t, T["c4"] - .3, .3))
            text(img, "TERMINAL VALUE", "headline", fit("TERMINAL VALUE", "headline", 46, RW), COL, PX_R, 950, ta, shadow="dark")
            if broken:
                tvs, form, col = "NO FINITE VALUE", "$12M / 0%", CORAL
            else:
                tvs, form, col = money(tv(gcom)), f"$12M / {gap}%", IVORY
            vis = .35 if moving else 1
            if broken:
                text(img, "NO FINITE", "display", 72, col, PX_R, 994, ta, shadow="dark")
                text(img, "VALUE", "display", 72, col, PX_R, 1070, ta, shadow="dark")
                form = ""
            else:
                text(img, tvs, "display", fit(tvs, "display", 100, RW), col, PX_R, 1000, ta * vis, shadow="dark")

        captions(img, t)
        z = 1 + .012 * t / total
        M = cv2.getRotationMatrix2D((540, 960), 0, z)
        return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    RB = [4, 5, 6, 7, 8]                                             # the recap: every committed state side by side

    def draw_recap(t):
        img = BG.copy()
        s, c = surface()
        t0 = T["pay"]
        xs = [150 + i * 140 for i in range(5)]
        bw = 104
        tops = []
        for i, g in enumerate(RB):
            k = eio(prog(t, t0 + .25 + .16 * i, .45))
            h = tv(g) * PXM * k
            tops.append(CBASE - tv(g) * PXM)
            gr = cairo.LinearGradient(xs[i], 0, xs[i] + bw, 0)
            gr.add_color_stop_rgba(0, *rgba(COL, .95)); gr.add_color_stop_rgba(1, *rgba(COL_D, .95))
            c.rectangle(xs[i], CBASE - h, bw, h); c.set_source(gr); c.fill()
            if i:                                                       # this step's increment, in gold
                hp = min(h, tv(RB[i - 1]) * PXM)
                c.rectangle(xs[i], CBASE - h, bw, h - hp); c.set_source_rgba(*rgba(GOLD, .8)); c.fill()
        c.move_to(130, CBASE + 2); c.line_to(840, CBASE + 2); c.set_source_rgba(*rgba(IVORY, .55)); c.set_line_width(3); c.stroke()
        # the convex curve through the tops, drawn after the bars land (exact model points between them)
        ck = eio(prog(t, t0 + 1.3, 1.0))
        if ck > 0:
            pts = []
            n = 60
            for j in range(int(n * ck) + 1):
                gg = 4 + 4 * j / n
                x = xs[0] + bw / 2 + (gg - 4) * 140
                pts.append((x, CBASE - tv(gg) * PXM))
            c.move_to(*pts[0])
            for p_ in pts[1:]:
                c.line_to(*p_)
            c.set_source_rgba(*rgba(GOLD, .95)); c.set_line_width(6); c.stroke()
            for i in range(5):
                if (i / 4) <= ck:
                    c.arc(xs[i] + bw / 2, tops[i], 9, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, 1)); c.fill()
        img = over(img, s)
        for i, g in enumerate(RB):
            la = ease_out(prog(t, t0 + .70 + .16 * i, .2))
            v = money(tv(g))
            text(img, f"g {g}%", "headline", 46, SEA, xs[i] + bw / 2, CBASE + 16, la, anchor="c", shadow="dark")
            text(img, "GAP", "headline", 40, INKD, xs[i] + bw / 2, CBASE - 124, la, anchor="c")
            text(img, f"{R - g}%", "display", 60, INKD, xs[i] + bw / 2, CBASE - 82, la, anchor="c")
        fa = ease_out(prog(t, t0 + .6, .3))
        for j, q in enumerate(("Hypothetical: final-year EBITDA $25M.", "Real models: g near the economy's,", "and higher g needs more reinvestment.")):
            text(img, q, "headline", 40, GREY if j == 0 else IVORY, 124, 1300 + 48 * j, fa if j == 0 else ease_out(prog(t, T["m8"] + .6, .3)), shadow="dark")
        ma = ease_out(prog(t, T["below"], .3))                          # implied exit multiples: TV / EBITDA ($25M, hypothetical)
        for i, g in enumerate(RB):
            m = tv(g) / 25.0
            hl = (g == 4 and t >= T["m4"] - .1) or (g == 8 and t >= T["m8"] - .1)
            text(img, f"{m:.0f}x" if m == int(m) else f"{m:.1f}x", "display", 56, GOLD if hl else (220, 210, 170), xs[i] + bw / 2, tops[i] - 78, ma, anchor="c", shadow="dark")
            if g == 8 and t >= T["m8"] - .1:                           # the sanity question on the 24x bar
                fa8 = ease_out(prog(t, T["m8"] - .1, .25))
                sub, cc = surface()
                cc.save(); cc.translate(xs[i] + bw / 2, tops[i] - 46); cc.scale(1.45, 1); cc.arc(0, 0, 40 + 4 * math.sin(2 * math.pi * t / 1.2), 0, 2 * math.pi)
                cc.restore(); cc.set_source_rgba(*rgba(CORAL, .9 * fa8)); cc.set_line_width(5); cc.stroke()
                img[:] = over(img, sub)
        captions(img, t)
        z = 1 + .012 * t / total
        M = cv2.getRotationMatrix2D((540, 960), 0, z)
        return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def draw(t):
        if t < T["pay"]:
            return draw_main(t)
        r = draw_recap(t)
        k = prog(t, T["pay"], .4)
        if k >= 1:
            return r
        return cv2.addWeighted(draw_main(t), 1 - k, r, k, 0)

    def pills(img, t):
        """The quiz: 2x or 3x. Pulses in the hook, stays (smaller) until 'triples' locks the answer, then leaves."""
        end = T["s9"] - .45
        if t > end + .3:
            return
        a = 1 - prog(t, end, .3)
        res = t >= T["triple"]
        for i, lab in enumerate(("2x", "3x")):
            x0 = PX_R + i * 190
            y0 = 508
            sub, cc = surface()
            pul = .5 + .5 * math.sin(2 * math.pi * (t / 1.5 - i / 2)) if not res else 0
            fill = mixc((30, 60, 66), (60, 110, 120), pul)
            if res:
                fill = GOLD if i == 1 else (40, 48, 52)
            rrect(cc, x0, y0, x0 + 170, y0 + 104, 26)
            cc.set_source_rgba(*rgba(fill, .95 * a)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(IVORY if not res or i == 1 else GREY, .8 * a)); cc.set_line_width(3); cc.stroke()
            if res and i == 0:                                         # struck
                cc.move_to(x0 + 20, y0 + 88); cc.line_to(x0 + 150, y0 + 16); cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 76, INKD if (res and i == 1) else (GREY if res else IVORY), x0 + 85, y0 + 10, a, anchor="c")

    X0, TW = 120, 730

    def captions(img, t):
        FF = lambda s_, sz, role="display": fit(s_, role, sz, TW)
        foot = lambda lines, a: [text(img, q, "headline", 40, GREY, X0 + 4, 1450 - 46 * (len(lines) - i), a, shadow="dark") for i, q in enumerate(lines)]
        if t < T["hook_end"] + .1:
            a = 1 - prog(t, T["hook_end"] - .1, .2)
            k0 = "DCF INTERVIEW QUESTION"
            text(img, k0, "headline", 40, SEA, X0 + 4, 246, a, tracking=3, shadow="dark")
            l1, l2 = "Growth: 4% to 8%.", "Terminal value: 2x or 3x?"
            text(img, l1, "display", FF(l1, 96), IVORY, X0, 300, a, shadow="dark")
            text(img, l2, "display", FF(l2, 76), GOLD, X0, 410, a, shadow="dark")
            foot(["Hypothetical. 10% discount rate."], a)
        elif t < T["s5"] - .2:
            a = ease_out(prog(t, T["hook_end"] + .1, .25)) * (1 - prog(t, T["s5"] - .4, .2))
            l1, l2 = "Terminal value =", "cash flow / the gap"
            sz = FF(l2, 84)
            hi = math.sin(math.pi * prog(t, T["gap"] - .2, .9))
            text(img, l1, "display", sz, IVORY, X0, 250, a, shadow="dark")
            text(img, l2, "display", sz, mixc(GOLD, (255, 244, 200), .6 * hi), X0, 250 + sz + 10, a, shadow="dark")
            foot(["Hypothetical. Gordon growth:", "TV = next year's cash flow / (r - g)"], a)
        elif t < T["triple"] - .15:
            a = ease_out(prog(t, T["s5"] - .2, .2)) * (1 - prog(t, T["triple"] - .3, .15))
            l1 = "Add growth, one point at a time."
            text(img, l1, "display", FF(l1, 76), IVORY, X0, 250, a, shadow="dark")
            l2 = "Each point adds more than the last."
            text(img, l2, "headline", FF(l2, 50, "headline"), GOLD, X0 + 4, 340, a * ease_out(prog(t, T["c6"], .3)), shadow="dark")
            foot(["Hypothetical; cash flow held at $12M.", "If it grew with g, jumps would be larger."], a)
        elif t < T["c9"] - .1:
            a = ease_out(prog(t, T["triple"] - .15, .15)) * (1 - prog(t, T["s9"] - .05, .15))
            l1, l2 = "It triples.", "The gap fell from 6% to 2%."
            text(img, l1, "display", 104, GOLD, X0, 250, a, shadow="dark")
            text(img, l2, "display", FF(l2, 70), IVORY, X0, 372, a * ease_out(prog(t, T["shrank"] - .3, .2)), shadow="dark")
        elif t < T["pay"]:
            a = ease_out(prog(t, T["c9"] - .1, .15)) * (1 - prog(t, T["pay"] - .2, .2)) * (1 - prog(t, T["s10"] - .15, .1) + ease_out(prog(t, T["c10"], .15)))
            if t < T["c10"]:
                ls, cols = ["9%: the gap", "halves, the value", "doubles again."], [IVORY, IVORY, GOLD]
            else:
                ls, cols = ["10%: the gap", "is zero. The", "formula breaks."], [IVORY, IVORY, CORAL]
            sz = min(fit(x, "display", 68, RW + 10) for x in ls)
            for i, (x, cl) in enumerate(zip(ls, cols)):                # right half while the column climbs
                text(img, x, "display", sz, cl, PX_R, 262 + i * (sz + 8), a, shadow="dark")
        else:
            a = ease_out(prog(t, T["pay"], .25)) * (1 - prog(t, T["cta"] - .2, .2))
            l1, l2 = "Interview check:", "turn TV into a multiple."
            sz = FF(l2, 76)
            text(img, l1, "display", sz, IVORY, X0, 250, a, shadow="dark")
            text(img, l2, "display", sz, GOLD, X0, 250 + sz + 8, a, shadow="dark")
            l3 = "4% implies 8x. 8% implies 24x."
            text(img, l3, "display", FF(l3, 60), IVORY, X0, 250 + 2 * sz + 30, a * ease_out(prog(t, T["m4"] - .1, .25)) * (1 - prog(t, T["m8"] + .55, .2)), shadow="dark")
            l4 = "Would peers trade at 24x?"
            text(img, l4, "display", FF(l4, 60), CORAL, X0, 250 + 2 * sz + 30, a * ease_out(prog(t, T["m8"] + .75, .2)), shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            c1, c2 = "Send this to a friend", "with a Superday coming up."
            cs = FF(c2, 70)
            text(img, c1, "display", cs, GOLD, X0, 260, ac, shadow="dark")
            text(img, c2, "display", cs, GOLD, X0, 260 + cs + 8, ac, shadow="dark")

    meta = dict(total=total, T={k: round(float(v), 2) for k, v in T.items()}, sched=[(round(a, 2), round(b, 2), g) for a, b, g in SCHED])
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"gg_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["hook_end"], "paper", .3), (T["gap"] - .1, "glow", .35)]
    for a, b, g in SCHED:
        if g < 10:
            events += [(a, "slide", .3), (b, "clink", .35 + .05 * (g - 4))]
    events += [(T["triple"], "stamp", .5), (T["c9"] - .05, "rewind", .45), (T["c10"], "crack", .7), (T["c10"] + .2, "shard", .4),
               (T["pay"], "zero", .6), (T["cta"], "paper", .3)]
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
