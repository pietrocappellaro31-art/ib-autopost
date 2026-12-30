"""Goodwill in a stock deal: the write-up creates a new deferred tax liability (30 Dec 2026 slot A, built 29 Dec 13:49 ET
run; Gazette constitution v1.0; pillar A, investment banking / M&A accounting; technical tutorial).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Goodwill with the DTL from a write-up: pay $500M for a company with $300M of book equity, write its assets up by
   $100M, 25% tax, stock deal. Goodwill = 500 - (300 + 100 - 25) = $125M, not $100M. A classic purchase price
   allocation question in M&A interviews; binary numeric opening ($100M or $125M); a formula the viewer can repeat.
   The 18 Dec studio-goodwill film (impairment) was never posted; the 8 Nov Reel covered goodwill in a balance sheet
   line, not the DTL in a PPA. 46.
2. Unlevering beta with tax (1.2 levered, D/E 50%, 25% tax: 0.87 not 0.80): good, but a weak visual. 38.
3. Treasury stock method: used 9 Nov, inside 60 days. Rejected.
4. Interest tax shield in WACC: WACC used 10 Nov, inside 60 days. Rejected.
5. Implied perpetuity growth from an exit multiple: close to the 24 Dec Gordon-gap Reel. Rejected.
Pillar: slot A ran C (28 Dec) then B (29 Dec); A is allowed (last A in slot A was 27 Dec). Not an LBO.
Share reason: almost every candidate answers $100M; the $25M gap is the line that separates a prepared answer.
Creative distance (repetition register, last ten rows): no tower of floors, grid, caliper, lines, fraction, lid, tank,
squeeze. Hero: the PRICE as a dashed gold FRAME standing on a floor line; what you bought is a STACK inside it (mint
book equity, sky write-up). The new DTL is a coral SLAB that drops onto the stack and PRESSES it into the floor by
$25M: net assets are what stands above the floor. Goodwill is the gold block that fills the frame down to the stack.
A ledger on the right is the readout of the same state model. Palette: deep ocean navy with gold, mint, sky, coral.

MODEL (hypothetical; locked): PRICE 500, BOOK 300, WRITEUP 100, TAX 25% -> DTL 25; NET 400 -> 375; GOODWILL 125.
Scale 1.65 px per $1M. Every label commits on the frame its graphic lands (asserted below).

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/goodwillppa.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (240, 244, 250), (160, 172, 190)
BG0, BG1 = (16, 34, 62), (4, 10, 22)                      # deep ocean navy
GOLD, MINT, SKY, CORAL = (255, 198, 72), (112, 224, 176), (120, 186, 255), (255, 110, 96)
INKD = (6, 12, 24)

PRICE, BOOK, WRITEUP, TAX = 500, 300, 100, .25
DTL = WRITEUP * TAX
NET0, NET1 = BOOK + WRITEUP, BOOK + WRITEUP - DTL
GW = PRICE - NET1
assert (DTL, NET0, NET1, GW) == (25, 400, 375, 125)

S = 1.6
FLOOR = 1388                                              # 30 Dec polish: the pit clears the bottom bar
CX0, CX1 = 128, 512                                       # the price frame and the stack
LX0, LX1 = 552, 860                                       # the ledger
TOP = FLOOR - PRICE * S                                   # 595
X, TW = 124, 736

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


def grad_fill(c, x0, y0, x1, y1, col, a=1.0, r=6):
    if y1 - y0 < 1:
        return
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .22), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(300, 1000, 40, 300, 1000, 800)
    g.add_color_stop_rgba(0, *rgba((40, 110, 170), .16)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, 21):                                 # faint $25M ruling
        y = FLOOR - k * 25 * S
        c.move_to(60, y); c.line_to(CX1 + 20, y); c.set_source_rgba(1, 1, 1, .03); c.stroke()
    # the ground below the floor line
    g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + 90)
    g.add_color_stop_rgba(0, *rgba((40, 56, 80), .55)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(40, FLOOR, CX1 + 60 - 40, 90); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["goodwillppa"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["price"] = w("L1", "five"); T["book"] = w("L1", "three"); T["written"] = w("L1", "writeup")
    T["tax"] = w("L1", "twenty"); T["q100"] = w("L1", "hundred", 3); T["q125"] = w("L1", "twenty", 1)
    T["l2"] = L["L2"]["a"]; T["four2"] = w("L2", "four"); T["plus"] = w("L2", "plus")
    T["l3"] = L["L3"]["a"]; T["hund3"] = w("L3", "hundred", 2); T["trap"] = w("L3", "trap")
    T["five3"] = w("L3", "five"); T["four3"] = w("L3", "four")
    T["l4"] = L["L4"]["a"]; T["basis"] = w("L4", "basis"); T["deferred"] = w("L4", "deferred"); T["tw4"] = w("L4", "twenty")
    T["dtl"] = w("L4", "million", 0, True)
    T["l5"] = L["L5"]["a"]; T["presses"] = w("L5", "pulls"); T["seventy"] = w("L5", "seventy", 0, True)
    T["l6"] = L["L6"]["a"]; T["fills"] = w("L6", "fills"); T["gw"] = w("L6", "twenty")
    T["l7"] = L["L7"]["a"]; T["price7"] = w("L7", "price"); T["net7"] = w("L7", "net"); T["def7"] = w("L7", "deferred")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the state model
    FR = (0.0, T["price"] + .35)                           # the price frame rises from frame 0 to "five hundred"
    BK = (-0.2, 0.35)                                     # book equity rises from frame 0; the write-up lands on its word
    WU = (T["written"] - .1, T["written"] + .4)
    PRESS0 = max(T["presses"], w("L5", "down") - .1)         # and presses it into the floor; NET and the gap commit on
    PRESS1 = max(PRESS0 + .45, w("L5", "three") + .1)      # PRESS1, as "three hundred seventy five" is spoken
    CHIP0, CHIP1 = T["dtl"] + .05, T["dtl"] + .75          # the $25M chip flies from the chart into the pit
    MC0, MC1 = T["basis"] - .1, CHIP1 + .3                # the book vs tax basis mini chart; out right after the chip lands
    RET = MC1 + .25                                         # then the ledger's net and goodwill entries come back
    TAG = RET + .35                                         # then the pit's tag: one change at a time (polish 30 Dec)
    assert CHIP1 < MC1 and TAG + .3 < PRESS0
    GW0, GW1 = T["fills"] - .05, T["gw"] + .15             # goodwill pours down; commits on GW1
    RES = GW1
    assert WU[1] < T["q100"]
    assert T["dtl"] < PRESS0 < PRESS1 < GW0 < GW1 < T["l7"]

    def sink(t):                                           # $M pressed below the floor
        return DTL * eio(prog(t, PRESS0, PRESS1 - PRESS0))

    def net_label(t):
        return NET1 if t >= PRESS1 else NET0

    for tt in (PRESS1, PRESS1 + 1, RES, RES + 1):          # the committed labels match the geometry
        top = FLOOR + sink(tt) * S - (BOOK + WRITEUP) * S
        assert abs((FLOOR - top) / S - net_label(tt)) < 1e-6, tt
    assert abs((FLOOR + sink(T["dtl"]) * S - (BOOK + WRITEUP) * S - TOP) / S - 100) < 1e-6
    assert FLOOR + DTL * S + 4 < 1440

    def pulse(t, a0, a1, per=1.0):
        if not (a0 <= t < a1):
            return 0.0
        return (.5 - .5 * math.cos(2 * math.pi * (t - a0) / per)) * min(1, (t - a0) / .3, (a1 - t) / .3)

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    # ledger entries: (key, y)
    LY = dict(price=636, dtl=790, net=962, gw=1136)

    # ---------------- drawing
    def scene(img, t, labels=True):
        s, c = surface()
        sk = sink(t) * S
        kb = ease_out(prog(t, BK[0], BK[1] - BK[0]))
        kw = ease_out(prog(t, WU[0], WU[1] - WU[0]))
        b0 = FLOOR + sk
        b1 = b0 - BOOK * S * kb
        w1 = b1 - WRITEUP * S * kw
        stack_top = w1 if kw > 0 else b1
        kf = ease_out(prog(t, FR[0], FR[1] - FR[0]))
        ftop = lerp(FLOOR, TOP, kf)
        hp = max(bump(t, T["price"]), bump(t, T["l6"] + .2, 1.2), bump(t, T["five3"]), bump(t, T["price7"]))
        c.set_dash([16, 10]); rrect(c, CX0 - 8, ftop - 8, CX1 + 8, FLOOR + 2, 12)
        c.set_source_rgba(*rgba(GOLD, .75 + .25 * hp)); c.set_line_width(5 + 4 * hp); c.stroke(); c.set_dash([])
        if kb > 0:
            grad_fill(c, CX0, b1 + 2, CX1, b0, MINT, r=8)
        if kw > 0:
            grad_fill(c, CX0, w1, CX1, b1 - 2, SKY, r=8)
        for kk_, y0_, y1_ in ((T["book"], b1, b0), (T["written"], w1, b1)):   # each block glows on its spoken input
            g_ = bump(t, kk_)
            if g_ > 0 and t > WU[1]:
                rrect(c, CX0 - 4, y0_ - 2, CX1 + 4, y1_ + 2, 10); c.set_source_rgba(*rgba(IVORY, .9 * g_)); c.set_line_width(6); c.stroke()
        # the part pressed below the floor: the new liability, hatched coral
        if sk > .5:
            c.save(); c.rectangle(CX0 - 10, FLOOR, CX1 - CX0 + 20, sk + 2); c.clip()
            rrect(c, CX0, FLOOR, CX1, b0, 6); c.set_source_rgba(*rgba(CORAL, .9)); c.fill()
            c.set_line_width(4); c.set_source_rgba(*rgba(INKD, .55))
            for xx in range(CX0 - 60, CX1 + 60, 22):
                c.move_to(xx, FLOOR); c.line_to(xx + 40, FLOOR + 40); c.stroke()
            c.restore()
            kc = ease_out(prog(t, PRESS1, .4)) * (1 - prog(t, T["cta"] - .5, .3))
            if kc > 0:                                     # pit -> the ledger's DTL entry
                c.set_dash([6, 6]); c.move_to(CX1 + 6, FLOOR + sk / 2); c.line_to(LX0 - 20, LY["dtl"] + 60)
                c.set_source_rgba(*rgba(CORAL, .6 * kc)); c.set_line_width(3); c.stroke(); c.set_dash([])
        c.move_to(CX0 - 30, FLOOR); c.line_to(CX1 + 30, FLOOR); c.set_source_rgba(*rgba(IVORY, .85)); c.set_line_width(4); c.stroke()
        # L2: a light band climbs the stack while book equity and the write-up are added
        if T["l2"] + .1 <= t < T["l3"] - .1 and kw > 0:
            ph = ((t - T["l2"] - .1) / 1.6) % 1
            yb_ = lerp(FLOOR, stack_top, ph)
            g = cairo.LinearGradient(0, yb_ - 60, 0, yb_ + 60)
            g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            y_a = max(stack_top, yb_ - 60); c.rectangle(CX0, y_a, CX1 - CX0, max(0, min(yb_ + 60, FLOOR) - y_a)); c.set_source(g); c.fill()
        gq = max(bump(t, T["four3"]), bump(t, T["net7"]))
        if gq > 0:
            rrect(c, CX0 - 6, stack_top - 6, CX1 + 6, FLOOR + 4, 12); c.set_source_rgba(*rgba(IVORY, .9 * gq)); c.set_line_width(6); c.stroke()
        # hook: the two candidate goodwill blocks hanging from the frame top, on the spoken answers
        kh = 1 - prog(t, T["l2"] - .2, .3)
        for kk_, v, col, inset in ((T["q100"], 100, CORAL, 12), (T["q125"], 125, GOLD, 0)):
            kq = ease_out(prog(t, kk_ - .15, .5)) * kh
            if kq <= 0:
                continue
            bot = lerp(TOP, TOP + v * S, kq)
            c.set_dash([14, 9]); rrect(c, CX0 + inset, TOP + 4, CX1 - inset, bot - (inset / 2), 8)
            c.set_source_rgba(*rgba(col, .95 * kq)); c.set_line_width(5); c.stroke(); c.set_dash([])
        # L3: the naive answer fills the gap above $400M; it stays as a dashed ghost until goodwill pours
        kg = ease_out(prog(t, T["hund3"] - .1, .4)) * (1 - prog(t, GW0 + .4, .5))
        if kg > 0:                                         # the gap above the stack: it grows as the stack is pressed down
            gcol = GOLD if t >= PRESS1 else CORAL
            gp_ = pulse(t, PRESS1 + .1, GW0, 1.0)
            c.set_dash([14, 9]); rrect(c, CX0 + 6, TOP + 4, CX1 - 6, stack_top - 4, 8)
            c.set_source_rgba(*rgba(gcol, .95 * kg)); c.set_line_width(5 + 2 * gp_); c.stroke(); c.set_dash([])
            rrect(c, CX0 + 6, TOP + 4, CX1 - 6, stack_top - 4, 8); c.set_source_rgba(*rgba(gcol, (.12 + .12 * gp_) * kg)); c.fill()
        # goodwill: the gold block pours down from the frame top to the stack
        kgw = eio(prog(t, GW0, GW1 - GW0))
        if kgw > 0:
            grad_fill(c, CX0, TOP, CX1, lerp(TOP, stack_top - 2, kgw), GOLD, r=8)
            if t >= GW1:
                pop = max(math.sin(math.pi * prog(t, GW1, .3)), pulse(t, T["l7"] + .2, T["cta"] - .3, 1.3) * .6)
                rrect(c, CX0 - 4, TOP - 4, CX1 + 4, stack_top + 2, 10); c.set_source_rgba(*rgba(IVORY, .8 * pop)); c.set_line_width(5); c.stroke()
        # L4: the write-up is on the books only; its tax basis stays where it was
        kbo = ease_out(prog(t, T["basis"] - .1, .3)) * (1 - prog(t, T["dtl"] + .3, .4))
        if kbo > 0:
            gp = .5 + .5 * math.sin(2 * math.pi * (t - T["basis"]) / 1.0)
            c.set_dash([12, 8]); rrect(c, CX0 - 6, w1 - 6, CX1 + 6, b1 + 4, 10)
            c.set_source_rgba(*rgba(SKY, (.6 + .4 * gp) * kbo)); c.set_line_width(5 + 2 * gp); c.stroke(); c.set_dash([])
        # "doesn't step up": a dashed copy of the write-up (its tax basis) collapses to nothing beside the block
        kt = prog(t, T["basis"] + .1, .9)
        if 0 < kt and t < T["deferred"] + .5:
            hh = (b1 - w1) * (1 - eio(kt))
            at_ = 1 - prog(t, T["deferred"], .5)
            c.set_dash([10, 7]); rrect(c, CX0 + 14, b1 - 2 - hh, CX1 - 14, b1 - 2, 8)
            c.set_source_rgba(*rgba(IVORY, .9 * at_)); c.set_line_width(4); c.stroke(); c.set_dash([])
            c.move_to(CX0 + 14, b1 - 2); c.line_to(CX1 - 14, b1 - 2); c.set_source_rgba(*rgba(IVORY, .9 * at_ * (kt >= 1))); c.set_line_width(5); c.stroke()
        # the new DTL is a liability: a coral pit opens in the floor under the stack while "25% of $100M" is spoken
        # (full depth on the commit); on "pulls" the stack sinks into it, so what stands above the floor is $375M
        kpit = eio(prog(t, CHIP1 - .15, .3)) * (1 - prog(t, T["cta"] - .5, .3))
        if kpit > 0:
            dep = DTL * S * kpit
            rrect(c, CX0, FLOOR, CX1, FLOOR + dep, 4); c.set_source_rgba(*rgba(CORAL, .35 if t < PRESS0 else .2)); c.fill()
            c.set_dash([10, 7]); rrect(c, CX0 - 4, FLOOR, CX1 + 4, FLOOR + dep + 3, 6)
            gl = max(bump(t, T["dtl"], .9), pulse(t, T["dtl"] + .5, PRESS0, 1.0))
            c.set_source_rgba(*rgba(CORAL, .8 + .2 * gl)); c.set_line_width(4 + 3 * gl); c.stroke(); c.set_dash([])
            if PRESS0 <= t < PRESS1 + .3:                  # the sink: small dust lines at the floor
                ki = prog(t, PRESS0, PRESS1 + .3 - PRESS0)
                for dx in (-1, 1):
                    xe = (CX0 - 14) if dx < 0 else (CX1 + 14)
                    c.move_to(xe, FLOOR - 4); c.line_to(xe + dx * (18 + 26 * ki), FLOOR - 16 - 10 * ki)
                    c.set_source_rgba(*rgba(IVORY, .8 * (1 - ki))); c.set_line_width(4); c.stroke()
        # net assets bracket on the stack's right side, drawn up on "plus", linked to the ledger's net entry
        kn = ease_out(prog(t, T["plus"] - .2, .3)) * (1 - prog(t, T["cta"] - .5, .3))
        if kn > 0 and kw > 0:
            xb = CX1 + 22
            kbr = eio(prog(t, T["plus"] - .2, T["four2"] - T["plus"] + .2))
            ybt = lerp(FLOOR, stack_top, kbr)
            c.move_to(xb - 10, FLOOR); c.line_to(xb, FLOOR); c.line_to(xb, ybt); c.line_to(xb - 10 * kbr, ybt)
            c.set_source_rgba(*rgba(IVORY, .9 * kn)); c.set_line_width(4); c.stroke()
            c.set_dash([6, 6]); c.move_to(xb, (ybt + FLOOR) / 2); c.line_to(LX0 - 20, LY["net"] + 60)
            c.set_source_rgba(*rgba(IVORY, .45 * kn)); c.set_line_width(3); c.stroke(); c.set_dash([])
        img[:] = over(img, s)
        if not labels:
            return
        cx = (CX0 + CX1) / 2
        if kb > .8:
            a_ = min(1, (kb - .8) * 5)
            text(img, "Book equity", "display", fit("Book equity", "display", 50, CX1 - CX0 - 30), INKD, cx, (b0 + b1) / 2 - 60, a_, anchor="c", shadow=None, t=t)
            text(img, "$300M", "display", 64, INKD, cx, (b0 + b1) / 2 + 2, a_, anchor="c", shadow=None, t=t)
        if kw > .8:
            a_ = min(1, (kw - .8) * 5)
            kbo2 = ease_out(prog(t, T["basis"] - .1, .3)) * (1 - prog(t, T["dtl"] + .3, .4))
            ym = (b1 + w1) / 2
            text(img, "Write-up", "display", 48, INKD, cx, ym - 56, a_, anchor="c", shadow=None, t=t)
            text(img, "+$100M", "display", 56, INKD, cx, ym - 4, a_, anchor="c", shadow=None, t=t)

        if kgw > .85:
            kk = min(1, (kgw - .85) / .15)
            text(img, "Goodwill", "display", 52, INKD, cx, TOP + 34, kk, anchor="c", shadow=None, t=t)
            if t >= GW1:
                text(img, "$125M", "display", 72, INKD, cx, TOP + 98, ease_out(prog(t, GW1, .2)), anchor="c", shadow=None, t=t)
        kh2 = 1 - prog(t, T["l2"] - .2, .3)
        for kk_, v, col, lab in ((T["q100"], 100, CORAL, "$100M?"), (T["q125"], 125, GOLD, "$125M?")):
            kq = ease_out(prog(t, kk_ + .25, .3)) * kh2
            if kq <= 0:
                continue
            yy = TOP + 22 if v == 100 else TOP + 96
            s_, c_ = surface()
            rrect(c_, cx - 100, yy - 6, cx + 100, yy + 60, 18); c_.set_source_rgba(*rgba(INKD, .85 * kq)); c_.fill(); img[:] = over(img, s_)
            text(img, lab, "display", 52, col, cx, yy, kq, anchor="c", t=t)
        kg2 = ease_out(prog(t, T["hund3"] + .1, .3)) * (1 - prog(t, GW0, .3))
        if kg2 > 0:
            if t < PRESS1:
                text(img, "Gap: $100M?", "display", 52, CORAL, cx, TOP + 36, kg2, anchor="c", t=t)
            else:
                text(img, "Gap: $125M", "display", 56, GOLD, cx, TOP + 70, kg2, anchor="c", t=t)
        kpl = ease_out(prog(t, TAG, .3)) * (1 - prog(t, T["cta"] - .5, .3))
        if kpl > 0:                                        # the pit's tag, under the ledger, with an arrow to the pit
            s_, c_ = surface()
            c_.move_to(LX0 - 6, 1402); c_.line_to(CX1 + 12, FLOOR + 18); c_.set_source_rgba(*rgba(CORAL, .9 * kpl)); c_.set_line_width(4); c_.stroke()
            c_.move_to(CX1 + 8, FLOOR + 18); c_.line_to(CX1 + 26, FLOOR + 6); c_.line_to(CX1 + 24, FLOOR + 30); c_.close_path(); c_.fill()
            img[:] = over(img, s_)
            text(img, "DTL: a liability", "display", fit("DTL: a liability", "display", 46, LX1 - LX0 - 12), CORAL, LX0 + 4, 1318, kpl, t=t)
            text(img, "-$25M", "display", 56, CORAL, LX0 + 4, 1370, kpl, t=t)
        kdl = ease_out(prog(t, T["dtl"], .25)) * (1 - prog(t, PRESS0 - .2, .2))
        if kdl > 0 and False:
            text(img, "New DTL $25M", "display", fit("New DTL $25M", "display", 46, CX1 - CX0 - 20), CORAL, cx, TOP + 56, kdl, anchor="c", t=t)

    def ledger(img, t):
        a = 1 - prog(t, T["cta"] - .4, .3)
        if a <= 0:
            return
        s, c = surface()
        ents = []
        kp = a
        ents.append(("price", GOLD, kp, max(bump(t, T["price"]), bump(t, T["five3"]), bump(t, T["price7"]))))
        kbs = ease_out(prog(t, T["basis"] - .1, .3)) * a
        ents.append(("dtl", CORAL if t >= T["dtl"] else SKY, kbs, max(bump(t, T["dtl"]), bump(t, PRESS1), bump(t, T["def7"]), pulse(t, T["basis"] + .3, T["deferred"], 1.0))))
        kmc = ease_out(prog(t, MC0, .3)) * (1 - ease_out(prog(t, MC1, .22)))
        hide = ease_out(prog(t, MC0, .3)) * (1 - ease_out(prog(t, RET, .3)))
        kn = ease_out(prog(t, T["plus"] - .1, .3)) * a * (1 - hide)
        ents.append(("net", IVORY, kn, max(bump(t, T["four2"]), bump(t, PRESS1, .7), bump(t, T["four3"]), bump(t, T["net7"]))))
        kg = ease_out(prog(t, T["l3"] - .1, .3)) * a * (1 - hide)
        ents.append(("gw", GOLD, kg, bump(t, GW1, .7)))
        for key, col, k, gl in ents:
            if k <= 0:
                continue
            y = LY[key]
            hgt = 150 if key == "gw" else 132
            if key == "gw":
                rrect(c, LX0 - 4, y - 8, LX1, y + hgt, 20)
                c.set_source_rgba(*rgba(GOLD, (.95 if t >= GW1 else .12) * k)); c.fill_preserve()
                c.set_source_rgba(*rgba(GOLD, (.5 + .5 * gl) * k)); c.set_line_width(3 + 4 * gl); c.stroke()
            else:
                rrect(c, LX0 - 4, y - 8, LX1, y + hgt, 18)
                c.set_source_rgba(*rgba(col, (.07 + .2 * gl) * k)); c.fill()
                rrect(c, LX0 - 4, y - 8, LX0 + 6, y + hgt, 4); c.set_source_rgba(*rgba(col, k)); c.fill()
        # the mini chart: book basis $400M against tax basis $300M; the $100M difference x 25% becomes the $25M chip
        MB, MS = 1290, .75
        bx, tx_, bw = 566, 728, 112
        if kmc > 0:
            kb_ = ease_out(prog(t, MC0, .5))
            hb = 400 * MS * kb_
            grad_fill(c, bx, MB - 300 * MS * kb_, bx + bw, MB, MINT, a=kmc, r=6)
            grad_fill(c, bx, MB - hb, bx + bw, MB - 300 * MS * kb_ - 2, SKY, a=kmc, r=6)
            grad_fill(c, tx_, MB - 300 * MS * kb_, tx_ + bw, MB, MINT, a=kmc, r=6)
            kc_ = prog(t, MC0 + .5, .9)                    # the tax bar's dashed +$100M collapses: no step-up
            if kc_ < 1:
                hh = 100 * MS * (1 - eio(kc_))
                c.set_dash([8, 6]); rrect(c, tx_ + 6, MB - 300 * MS - hh, tx_ + bw - 6, MB - 300 * MS - 2, 6)
                c.set_source_rgba(*rgba(IVORY, .9 * kmc)); c.set_line_width(3); c.stroke(); c.set_dash([])
            kd_ = ease_out(prog(t, T["deferred"] - .1, .3))
            if kd_ > 0:                                    # the difference: a dashed line across at the tax top
                c.set_dash([10, 7]); c.move_to(bx - 8, MB - 300 * MS); c.line_to(tx_ + bw + 8, MB - 300 * MS)
                c.set_source_rgba(*rgba(CORAL, .9 * kd_ * kmc)); c.set_line_width(4); c.stroke(); c.set_dash([])
                gd = pulse(t, T["deferred"], T["tw4"], 1.0)
                rrect(c, bx - 6, MB - 400 * MS - 6, bx + bw + 6, MB - 300 * MS + 4, 8)
                c.set_source_rgba(*rgba(CORAL, (.6 + .4 * gd) * kd_ * kmc)); c.set_line_width(4 + 3 * gd); c.stroke()
            kf_ = eio(prog(t, T["tw4"] - .1, T["dtl"] - T["tw4"] + .1))
            if kf_ > 0 and t < CHIP0:                      # x 25%: the difference shrinks into the chip
                hc = 100 * MS * lerp(1, .25, kf_)
                grad_fill(c, bx + 4, MB - 300 * MS - hc, bx + bw - 4, MB - 300 * MS - 2, lerp_c(SKY, CORAL, kf_), a=kmc, r=4)
        if CHIP0 <= t < CHIP1:                             # the chip flies to the pit under the stack
            kk = eio(prog(t, CHIP0, CHIP1 - CHIP0))
            src = (bx + 4, MB - 300 * MS - 25 * MS, bx + bw - 4, MB - 300 * MS)
            dst = (CX0, FLOOR, CX1, FLOOR + DTL * S)
            kx_, ky_ = eio(prog(kk, .4, .6)), eio(prog(kk, 0, .45))   # down beside the stack first, then under it
            r_ = [lerp(src[q], dst[q], kx_ if q % 2 == 0 else ky_) for q in range(4)]
            lift = 0
            grad_fill(c, r_[0], r_[1] + lift, r_[2], r_[3] + lift, CORAL, r=6)
        img[:] = over(img, s)
        if kmc > 0:
            kb_ = ease_out(prog(t, MC0, .5)) * kmc * (1 - prog(t, CHIP0, .2))   # clear the chip's path down
            text(img, "Book", "display", 44, IVORY, bx + bw / 2, MB + 8, kb_, anchor="c", t=t)
            text(img, "$400M", "display", 46, SKY, bx + bw / 2, MB + 54, kb_, anchor="c", t=t)
            text(img, "Tax", "display", 44, IVORY, tx_ + bw / 2, MB + 8, kb_, anchor="c", t=t)
            text(img, "$300M", "display", 46, MINT, tx_ + bw / 2, MB + 54, kb_, anchor="c", t=t)
            kd_ = ease_out(prog(t, T["deferred"] - .1, .3)) * kmc
            if kd_ > 0:
                lab = "$100M x 25%" if t >= T["tw4"] - .1 else "$100M apart"
                text(img, lab, "display", fit(lab, "display", 48, LX1 - LX0 - 16), CORAL, LX0 + 4, 934, kd_, t=t)
        x = LX0 + 24
        for key, col, k, gl in ents:
            if k <= 0:
                continue
            y = LY[key]
            if key == "price":
                text(img, "Price paid", "display", 48, IVORY, x, y + 4, k, t=t)
                text(img, "$500M", "display", 68, GOLD, x, y + 54, k, t=t)
            elif key == "dtl":
                if t < T["dtl"]:
                    text(img, "Tax basis", "display", 48, IVORY, x, y + 4, k, t=t)
                    text(img, "+$0", "display", 68, SKY, x, y + 54, k, t=t)
                else:
                    kd = ease_out(prog(t, T["dtl"], .2))
                    text(img, "New DTL", "display", 48, IVORY, x, y + 4, k * kd, t=t)
                    text(img, "-$25M", "display", 68, CORAL, x, y + 54, k * kd, t=t)
            elif key == "net":
                text(img, "Net assets", "display", 48, IVORY, x, y + 4, k, t=t)
                nv = int(net_label(t))
                text(img, f"${nv}M" + ("" if t >= PRESS1 else "?"), "display", 68, CORAL if PRESS1 <= t < GW1 + 1 else IVORY, x, y + 54, k, t=t)
            else:
                on = t >= GW1
                text(img, "Goodwill", "display", 48, INKD if on else GOLD, x, y + 8, k, shadow=None if on else "dark", t=t)
                text(img, "$125M" if on else "?", "display", 76, INKD if on else GOLD, x, y + 58, k, shadow=None if on else "dark", t=t)

    def pills(img, t):
        a = 1 - prog(t, T["l7"] - .3, .3)
        if a <= 0:
            return
        res = t >= RES
        kres = ease_out(prog(t, RES, .3))
        yb, ph = 494, 80
        for i, (lab, kk) in enumerate((("$100M", T["q100"]), ("$125M", T["q125"]))):
            x0 = X + i * 380
            kin = 1.0
            pul = 0 if (res or t >= T["l2"]) else max(.35 + .25 * math.sin(2 * math.pi * t / 1.4 + i * math.pi), math.sin(math.pi * min(1, prog(t, kk - .1, .8))))
            if i == 0:
                pul = max(pul, .8 * math.sin(math.pi * prog(t, T["trap"] - .15, 1.4)))
            win = res and i == 1
            s, c = surface()
            rrect(c, x0, yb, x0 + 352, yb + ph, 40)
            c.set_source_rgba(*rgba(GOLD if win else (30, 50, 84), .96 * a * kin)); c.fill_preserve()
            edge = CORAL if (i == 0 and t >= T["trap"] - .15) else GOLD
            c.set_source_rgba(*rgba(edge, (.6 + .4 * pul) * a * kin)); c.set_line_width(4 + 3 * pul); c.stroke()
            if win:
                cx, cy = x0 + 296, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            if i == 0 and t >= RES:
                ks = ease_out(prog(t, RES, .3))
                c.move_to(x0 + 40, yb + ph / 2); c.line_to(x0 + 40 + 272 * ks, yb + ph / 2)
                c.set_source_rgba(*rgba(CORAL, a)); c.set_line_width(6); c.stroke()
            img[:] = over(img, s)
            text(img, lab, "display", 62, INKD if win else IVORY, x0 + 176 - (20 if win else 0) * kres, yb + 7, a * kin, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=78):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "INTERVIEW Q | HYPOTHETICAL", "display", fit("INTERVIEW Q | HYPOTHETICAL", "display", 50, TW), GOLD, X, 242, a, t=t)
            line("What's the goodwill?", IVORY, 304, a)
            line("Stock deal, 25% tax", GOLD, 392, a)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Book + write-up", IVORY, 304, a)
            line("= $400M net assets?", MINT, 392, a * ease_out(prog(t, T["four2"] - .1, .25)))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("$500M - $400M = $100M?", IVORY, 304, a)
            line("That's the trap", CORAL, 392, a * ease_out(prog(t, T["trap"] - .1, .25)))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            if t < T["deferred"] - .1:
                line("Stock deal: tax basis", IVORY, 304, a)
                line("does not step up", SKY, 392, a * ease_out(prog(t, T["basis"] - .1, .25)))
            else:
                ka = ease_out(prog(t, T["deferred"] - .1, .2))
                line("New DTL = 25% x $100M", IVORY, 304, a * ka)
                if t >= T["dtl"]:
                    line("= $25M", CORAL, 392, a * ease_out(prog(t, T["dtl"], .2)))
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("A liability pulls", IVORY, 304, a)
            if t >= PRESS1:
                line("net assets to $375M", CORAL, 392, a * ease_out(prog(t, PRESS1, .2)))
            else:
                line("net assets down", CORAL, 392, a)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            line("Goodwill fills the gap", IVORY, 304, a)
            if t >= RES:
                line("$500M - $375M = $125M", GOLD, 392, a * ease_out(prog(t, RES, .2)))
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("Goodwill = price -", IVORY, 304, a)
            line("net assets after DTL", GOLD, 392, a)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        text(img, "Goodwill = price - (book", "display", fit("Goodwill = price - (book", "display", 58, TW), SKY, X, 566, k2, t=t)
        text(img, "+ write-up - new DTL)", "display", fit("+ write-up - new DTL)", "display", 58, TW), SKY, X, 638, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .5, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .8, .25))
        s3, c3 = surface()
        for j, fill in enumerate((False, True)):
            y0 = 760 + j * 120
            rrect(c3, X, y0, X + 736, y0 + 96, 48)
            if fill:
                c3.set_source_rgba(*rgba(GOLD, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(CORAL, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "$100M: forgets the DTL", "$125M = $500M - $375M"
        text(img, r1, "display", fit(r1, "display", 56, 650), IVORY, X + 368, 783, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 56, 650), INKD, X + 368, 903, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "Stock deal, no 338(h)(10) election.", "No goodwill on the target's books.")):
            text(img, q_, "display", fit(q_, "display", 50, TW), IVORY, X, 1030 + 66 * i_, k4, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.6, .4, .2], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            scene(img, t)
            ledger(img, t)
            pills(img, t)
            header(img, t)
        else:
            sub = base_img.copy()
            scene(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()},
                press=(round(PRESS0, 2), round(PRESS1, 2)), gw=(round(GW0, 2), round(GW1, 2)))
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

    events = [(0.0, "glow", .5), (BK[1], "settle", .4), (WU[1], "settle", .4), (T["q100"], "type", .3), (T["q125"], "type", .3)]
    events += [(T["hund3"], "paper", .3), (T["dtl"], "stamp", .35), (PRESS0, "creak", .5), (PRESS1, "settle", .4)]
    events += [(GW1, "zero", .5), (T["l7"], "paper", .3), (T["cta"], "settle", .35)]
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
