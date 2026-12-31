"""Cash-free, debt-free, and the working capital peg (1 Jan 2027 slot A, built 31 Dec 13:49 ET run; Gazette constitution
v1.0; pillar A, investment banking / M&A). People hook: `night` (docs/production/reel-hooks.md rotation: the log's last five
rows used clock and goldman; first use, so the drawing as it is). 3D throughout (docs/production/3d-standard.md).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Cash-free, debt-free price with a working capital peg: $500M headline, debt $100M, cash $20M, working capital $40M
   against a $50M peg. Sellers get $410M, not $420M. A real M&A mechanic asked in IB and PE interviews ("walk me from the
   headline price to what the sellers receive"), binary numeric, and the WHY has a picture: a crate of receivables turned
   into a coin of cash moves nothing once the peg is there. 47.
2. Accretion / dilution again: used 18 Nov (within 60 days). 30.
3. P/E vs EV / EBITDA under leverage: used 23 Nov. 29.
4. Treasury stock method: used 9 Nov. 28.
5. Locked box vs completion accounts: same ground as 1 but needs two timelines and more words; kept as an idea. 36.
Pillar: slot A went C (31 Dec unlever beta), C (30 Dec goodwill); A is allowed; no LBO (the 30 Dec trial was the last).
Share reason: everyone learns EV minus net debt; the peg is the step people forget, and the early-collection move shows why
it exists in one image.
Creative distance (repetition register, last ten rows): no chips in risk columns, slots of sand, board, frame, pit, tower,
grid, caliper, fraction or Marimekko. Hero: the PRICE as a column of gold bars ($10M each) that the deal adds to and takes
from, beside the business's CASH (coins on a plinth) and its WORKING CAPITAL (crates in a five-slot rack whose top edge is
the peg). Signature: a crate leaves the rack, turns in the air into a coin and lands with the cash; the column takes one
gold bar and gives one coral bar back: the price does not move. Palette: dark aubergine room, gold, sky debt, copper
crates, coral shortfall, mint peg.

MODEL (hypothetical, locked; no debt-like items, fees or tax; net working capital against an agreed peg):
   sellers get = price - debt + cash - (peg - working capital)
   as delivered: 500 - 100 + 20 - (50 - 40) = 410.  Trap: 500 - 100 + 20 = 420 (ignores the peg).
   collect $10M early: cash 30, working capital 30: 500 - 100 + 30 - (50 - 30) = 410 (same).
   The column holds exactly (shown total / 10) bars at every completed state; labels change only on completed states.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/wcpeg.py [--stills '{"name": t}'] [--audit] [--picture]
"""
import argparse, json, math, os, subprocess, sys

import cv2
import numpy as np

import cut as C

sys.path.append(str(C.BUILD))
import hooks
from studio3d import film3d as S3
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (244, 240, 236), (186, 172, 182)
GOLD, SKY, CORAL, MINT = (255, 196, 76), (127, 181, 240), (255, 111, 97), (139, 224, 188)
COPPER, PLUM = (214, 128, 84), (150, 96, 150)
INKD = (16, 10, 16)

PRICE, DEBT, CASH, WC, PEG = 500, 100, 20, 40, 50
GET = PRICE - DEBT + CASH - (PEG - WC)
TRAP = PRICE - DEBT + CASH
assert GET == 410 and TRAP == 420 and PRICE - DEBT + (CASH + 10) - (PEG - (WC - 10)) == 410

X, TW = 124, 736
BASE = 1380                                              # floor line
BAR = 16                                                 # px per $10M bar
CX, CW = 290, 236                                        # the price column
RX, RW, SL = 690, 250, 56                                # the working capital rack: centre, width, slot height
RTOP = BASE - 5 * SL                                     # the peg line
PX, PY = 700, 830                                        # cash plinth centre x, plinth top y
COINS = [612, 706, 800]
CR = 44
CY = PY - CR - 2                                         # coin centre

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
    k = min(1, max(0, k))
    return tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def bary(i):
    return BASE - BAR * (i + .5)


def render(stills=None, audit=False, picture=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["wcpeg"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    HOOK = hooks.Hook("night")
    HK = HOOK.start(tl)
    T = {}
    T["five"] = w("L1", "five"); T["cf1"] = w("L1", "cashfree"); T["df1"] = w("L1", "debtfree"); T["sel1"] = w("L1", "sellers")
    T["q420"] = w("L1", "four", 0); T["q410"] = w("L1", "four", 1)
    T["l2"] = L["L2"]["a"]; T["price2"] = w("L2", "price"); T["debt2"] = w("L2", "debt", 0); T["cash2"] = w("L2", "cash", 0)
    T["so2"] = w("L2", "so"); T["repay"] = w("L2", "repay"); T["debtb"] = w("L2", "debt", 1); T["minus2"] = w("L2", "minus")
    T["hund"] = w("L2", "hundred", 0, True)
    T["l3"] = L["L3"]["a"]; T["plus3"] = w("L3", "plus"); T["tw3"] = w("L3", "twenty", 0, True); T["q3"] = w("L3", "four")
    T["trap"] = w("L3", "trap")
    T["l4"] = L["L4"]["a"]; T["wk4"] = w("L4", "working"); T["fifty"] = w("L4", "fifty"); T["forty"] = w("L4", "forty")
    T["short"] = w("L4", "short"); T["minus4"] = w("L4", "minus"); T["ten4"] = w("L4", "ten", 1, True); T["ans"] = w("L4", "four")
    T["l5"] = L["L5"]["a"]; T["collect"] = w("L5", "collect"); T["up"] = w("L5", "up"); T["down"] = w("L5", "down")
    T["l6"] = L["L6"]["a"]; T["plus6"] = w("L6", "plus"); T["ten6a"] = w("L6", "ten", 0, True); T["minus6"] = w("L6", "minus")
    T["ten6b"] = w("L6", "ten", 1, True); T["still"] = w("L6", "still"); T["without"] = w("L6", "without"); T["thirty"] = w("L6", "thirty", 0, True)
    T["refill"] = w("L6", "refills")
    T["l7"] = L["L7"]["a"]; T["debt7"] = w("L7", "debt"); T["cash7"] = w("L7", "cash"); T["peg7"] = w("L7", "peg")
    T["cta"] = L["L8"]["a"] - .15

    # ---------------- the state model
    BUILD = (T["l2"] + .05, T["price2"] + .55)           # 50 bars land
    BLUE = T["debtb"] - .1                               # the top ten bars turn sky on "the debt"
    DF = (T["minus2"], T["hund"] + .15)                  # and leave
    CS = (T["plus3"], T["tw3"] + .15)                    # two bars rise out of the cash coins
    SHC = T["short"] - .05                               # the top bar turns coral on "short"
    SH = (T["minus4"], T["ten4"] - .05)                  # and drops away
    RACK = (T["wk4"] - .35, T["wk4"] + .25)
    FL = (T["collect"] - .05, T["up"])                   # a crate flies to the cash and becomes a coin
    CL = FL[1]
    P6 = (T["plus6"] - .1, T["ten6a"])                  # a bar rises from the new coin
    M6C = P6[1] + .02
    M6 = (P6[1] + .12, T["ten6b"] + .2)                 # a coral bar drops away
    CASHIN = (T["cash2"] - .15, T["cash2"] + .4)
    GH = (T["without"] - .05, T["thirty"])               # L6, no peg: both shortfall bars come back onto the column
    GE = T["l7"] - .15                                   # and leave again before the recap

    def ghost(t):
        return ease_out(prog(t, GH[0], .3)) * (1 - prog(t, GE, .35))

    assert HK < BUILD[0] < BUILD[1] < BLUE < DF[0] < DF[1] < T["l3"] < CS[0] < CS[1] < T["trap"] < RACK[0] < SHC < SH[0] < SH[1] \
        < T["ans"] < T["l5"] < FL[0] < FL[1] < T["l6"] < P6[0] < P6[1] < M6C < M6[1] < T["without"], T

    def shown(t):                                        # the completed total, $M
        if t < BUILD[1]:
            return None
        if t < DF[1]:
            return 500
        if t < CS[1]:
            return 400
        if t < SH[1]:
            return 420
        if t < P6[1]:
            return 410
        if t < M6[1]:
            return 420
        if GH[1] <= t < GE:
            return 430                                   # the no-peg case, shown and labelled as such
        return 410

    def cash(t):
        return 30 if t >= CL else 20

    def wc(t):
        return 30 if t >= CL else 40

    def ncoins(t):
        return 3 if t >= CL else 2


    def bars(t):
        """Every bar: (x, y, z, colour, alpha, turn). Bars at rest sit at x CX."""
        out = []
        for i in range(50):                              # the price
            k = eio(prog(t, BUILD[0] + (BUILD[1] - BUILD[0] - .35) * i / 49, .35))
            if k <= 0:
                continue
            x, y, z, col, a, tr = CX, bary(i) - 170 * (1 - k), 60 * (1 - k), GOLD, min(1, k * 2), 0
            if i >= 40:                                  # the debt
                j = i - 40
                col = lerp_c(GOLD, SKY, prog(t, BLUE + j * .02, .3))
                kf = eio(prog(t, DF[0] + j * .05, DF[1] - DF[0] - .45))
                if kf >= 1:
                    continue
                x += 520 * kf; y -= 260 * kf + 40 * math.sin(math.pi * kf); z += 260 * math.sin(math.pi * kf); tr = 1.3 * kf
                a *= 1 - prog(kf, .7, .3)
            out.append((x, y, z, col, a, tr))
        # bars that arrive: from coins 0 and 1 (L3), from coin 2 (L6); bars that leave: shortfalls (L4, L6)
        arrivals = [(40, COINS[0], CS[0], CS[1] - .15), (41, COINS[1], CS[0] + .15, CS[1]), (41, COINS[2], P6[0], P6[1])]
        for idx, cx0, a0, a1 in arrivals:
            if t < a0:
                continue
            k = eio(prog(t, a0, a1 - a0))
            leave = None
            if idx == 41 and a0 == CS[0] + .15:
                leave = (SHC, SH)                        # the shortfall in L4 takes this bar
            if idx == 41 and a0 == P6[0]:
                leave = (M6C, M6)
            x = lerp(cx0, CX, k); y = lerp(CY, bary(idx), k) - 140 * math.sin(math.pi * k); z = 40 * (1 - k) + 220 * math.sin(math.pi * k)
            col, a, tr = GOLD, min(1, prog(t, a0, .2) * 1.5), (1 - k) * 1.2
            if leave:
                kc = prog(t, leave[0], .3)
                col = lerp_c(GOLD, CORAL, kc)
                kl = eio(prog(t, leave[1][0], leave[1][1] - leave[1][0]))
                if kl >= 1:
                    continue
                x -= 300 * kl; y += 120 * kl * kl; z += 240 * math.sin(math.pi * kl); tr = -1.1 * kl
                a *= 1 - prog(kl, .65, .35)
            out.append((x, y, z, col, a, tr))
        return out

    def crate_pos(t):                                    # crate 3 in flight: centre, z, crate scale, coin scale, turn
        k = eio(prog(t, FL[0], FL[1] - FL[0]))
        x0, y0 = RX, BASE - SL * 3.5
        x = lerp(x0, COINS[2], k); y = lerp(y0, CY, k) - 260 * math.sin(math.pi * k); z = 300 * math.sin(math.pi * k)
        m = eio(prog(k, .35, .3))
        return x, y, z, 1 - m, m, 2 * math.pi * k

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    # ---------------- solids
    def solids(c, t):
        # the price column
        for (x, y, z, col, a, tr) in bars(t):
            with c.at(x, y, z, turn=tr):
                c.box(0, 0, CW, BAR - 2.5, col, d=110, r=3, mt="metal", a=a)
        if t >= BUILD[0]:                                # a low plinth under the column
            c.box(CX, BASE + 18, CW + 40, 34, (52, 30, 50), d=150, r=8, z=20)
        kg = ghost(t)
        if kg > 0:                                       # no peg: the two shortfalls are not deducted; they rise out of the empty slots
            for q, j in enumerate((4, 3)):
                k = eio(prog(t, GH[0] + .25 * q, GH[1] - GH[0] - .25))
                kb = eio(prog(t, GE, .35))
                x = lerp(RX, CX, k); y = lerp(BASE - SL * (j + .5), bary(41 + q), k) - 160 * math.sin(math.pi * k)
                with c.at(x, y, 140 * math.sin(math.pi * k) + 90 * kb):
                    c.box(0, 0, CW, BAR - 2.5, CORAL, d=110, r=3, mt="glass", a=.6 * kg, em=.3)
                    c.frame(0, 0, CW + 6, BAR + 2, CORAL, lw=3.5, d=6, r=4, z=4, a=kg, em=.9)
        # the cash: plinth and coins
        kc = eio(prog(t, CASHIN[0], CASHIN[1] - CASHIN[0]))
        if kc > 0:
            sink = 200 * (1 - kc)
            c.box(PX, PY + 26 + sink, 290, 52, (60, 36, 58), d=150, r=10, z=10, a=min(1, kc * 1.5))
            for j in range(2):
                pul = bump(t, CS[0] + j * .15, .5)
                with c.at(COINS[j], CY + sink, -40, turn=.35 * math.sin(t * .9 + j)):
                    c.disc(0, 0, CR, GOLD, d=14, mt="metal", em=.15 * pul, a=min(1, kc * 1.5))
        if t >= FL[0]:                                   # the crate in flight, then the third coin
            x, y, z, sc, mc, tr = crate_pos(t)
            if t < FL[1]:
                if sc > .02:
                    with c.at(x, y, z, turn=tr * .5, sc=max(sc, .05)):
                        c.box(0, 0, RW - 34, SL - 12, COPPER, d=86, r=6, mt="satin")
                if mc > .02:
                    with c.at(x, y, z - 40, turn=tr, sc=max(mc, .05)):
                        c.disc(0, 0, CR, GOLD, d=14, mt="metal", em=.2)
            else:
                pul = bump(t, P6[0], .5)
                with c.at(COINS[2], CY, -40, turn=.35 * math.sin(t * .9 + 2)):
                    c.disc(0, 0, CR, GOLD, d=14, mt="metal", em=.15 + .2 * pul)
        # the working capital rack
        kr = eio(prog(t, RACK[0], RACK[1] - RACK[0]))
        if kr > 0:
            up = 240 * (1 - kr)
            al = min(1, kr * 1.4)
            c.box(RX, (RTOP + BASE) / 2 + up, RW + 14, BASE - RTOP, PLUM, d=6, r=6, z=-118, a=.14 * al, mt="glass", ns=1)
            for sx in (RX - RW / 2 - 4, RX + RW / 2 + 4):
                for z in (0, -116):
                    c.rod((sx, RTOP + up, z), (sx, BASE + up, z), 2.6, PLUM, a=al, em=.3)
            for j in range(1, 5):                        # shelves
                y = BASE - SL * j + up
                c.box(RX, y, RW + 8, 4, PLUM, d=116, r=1, z=0, a=.55 * al, mt="glass")
            # the peg line: the top edge of the rack
            pg = bump(t, T["fifty"], .9) + bump(t, T["peg7"], .9)
            c.wire([(RX - RW / 2 - 10, RTOP + up), (RX + RW / 2 + 10, RTOP + up)], 4 + 3 * pg, MINT, al, z=8, em=.6 + .5 * pg)
            # crates: slots 0 to 3 full; slot 3 leaves in L5
            for j in range(4):
                if j == 3 and t >= FL[0]:
                    continue
                pul = bump(t, T["forty"] + .1 * j, .5)
                c.box(RX, BASE - SL * (j + .5) + up, RW - 34, SL - 12, lerp_c(COPPER, GOLD, .3 * pul), d=86, r=6, z=-12, mt="satin", a=al)
            # empty slots: coral once the shortfall is named
            for j in (4, 3):
                if j == 3 and t < FL[0] + .3:
                    continue
                k0 = prog(t, SHC if j == 4 else FL[0] + .3, .4)
                if k0 <= 0:
                    continue
                pu = .5 + .5 * math.sin(2 * math.pi * t / 1.6)
                hi = ghost(t) * (.6 + .4 * math.sin(2 * math.pi * t / 1.1))
                c.box(RX, BASE - SL * (j + .5) + up, RW - 34, SL - 12, CORAL, d=86, r=6, z=-12, mt="glass", a=(.18 + .12 * pu + .3 * hi) * k0)
                c.frame(RX, BASE - SL * (j + .5) + up, RW - 34, SL - 12, CORAL, lw=3 + 3 * hi, d=8, r=6, z=-8, a=.8 * k0, em=.4 + .4 * hi)
        board(c, t); keys3(c, t)

    def board(c, t):                                     # the givens' board (L1)
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a > 0:
            up = 60 * (1 - a)
            c.box((X + 856) / 2, 985 + up, 864 - X, 640, (40, 24, 40), d=46, r=26, z=-4, a=a)
            c.frame((X + 856) / 2, 985 + up, 864 - X, 640, PLUM, lw=5, d=12, r=26, z=3, a=a, em=.35)
            for j in range(3):
                c.rod((X + 24, 668 + 140 * (j + 1) + 3 + up, 0), (832, 668 + 140 * (j + 1) + 3 + up, 0), 1.3, PLUM, a=.6 * a)

    def keys3(c, t):                                     # the two answers: solid keys, neutral until the verdict
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["ans"] + 1.6, .35))
        if a <= 0:
            return
        yb, ph = 372, 84
        ktr = ease_out(prog(t, T["trap"], .3))
        kok = ease_out(prog(t, T["ans"], .3))
        for i in range(2):
            cx = X + i * 380 + 165; cy = yb + ph / 2
            pul = 0 if t >= T["trap"] else bump(t, (T["q420"], T["q410"])[i], 1.0)
            fillc = lerp_c((52, 34, 52), CORAL, ktr * .35) if i == 0 else lerp_c((52, 34, 52), MINT, kok)
            edge = lerp_c(IVORY, CORAL, ktr) if i == 0 else lerp_c(IVORY, MINT, kok)
            c.box(cx, cy, 330, ph, fillc, d=52, r=34, z=-2, a=a, em=.12 * (kok if i else 0))
            c.frame(cx, cy, 330, ph, edge, lw=5 + 3 * pul, d=14, r=36, z=2, a=a, em=.3 + .5 * pul)
            if i == 0 and ktr > 0:
                c.wire([(cx - 109, cy), (cx - 109 + 218 * ktr, cy)], 4, CORAL, a, z=12, em=.6)
            if i == 1 and kok > .3:
                c.wire([(cx + 99, cy), (cx + 111, cy + 13), (cx + 133, cy - 14)], 4.5, INKD, a, z=8)

    # ---------------- flat text
    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["ans"] + 1.6, .35))
        if a <= 0:
            return
        kok = t >= T["ans"]
        for i, lab in enumerate(("$420M", "$410M")):
            win = i == 1 and kok
            text(img, lab, "display", 60, INKD if win else IVORY, X + i * 380 + 165 - (18 if win else 0), 372 + 6, a, anchor="c",
                 shadow=None if win else "dark", t=t)

    def givens(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l2"] - .2, .3))
        if a <= 0:
            return
        rows = (("Price, cash-free, debt-free", "$500M", GOLD, T["five"]), ("Cash", "$20M", GOLD, T["cf1"]),
                ("Debt", "$100M", SKY, T["df1"]), ("Working capital", "$40M (normal: $50M)", COPPER, T["sel1"]))
        for j, (k_, v_, col, at) in enumerate(rows):
            y = 690 + j * 140
            kk = a * ease_out(prog(t, at - .1, .25))
            text(img, k_, "display", fit(k_, "display", 50, 690), GREY, X + 24, y, kk, t=t)
            text(img, v_, "display", fit(v_, "display", 64, 690), col, X + 24, y + 56, kk, t=t)

    def labels(img, t):
        v = shown(t)
        if v is not None:                                # the total above the column
            ka = ease_out(prog(t, BUILD[1], .25)) * (1 - ease_out(prog(t, T["cta"] - .2, .2)))
            top = BASE - BAR * (v // 10)
            pk = 1 + .12 * max(bump(t, DF[1], .6), bump(t, CS[1], .6), bump(t, SH[1], .6), bump(t, P6[1], .6), bump(t, M6[1], .6),
                               bump(t, T["still"], .8))
            col = MINT if (t >= SH[1] and v == 410) else CORAL if v == 430 else GOLD
            text(img, f"${v}M", "display", int(66 * pk), col, CX, top - 92 - 8 * (pk - 1), ka, anchor="c", t=t)
        # what the column is
        if v is not None:
            top = BASE - BAR * (v // 10)
            nm, nc = ("No peg", CORAL) if v == 430 else ("Sellers get", GREY)
            kn = ka * ease_out(prog(t, DF[1], .3))
            if kn > 0 and t >= DF[1]:
                text(img, nm, "display", 48, nc if v == 430 else (226, 214, 226), CX, top - 152, kn, anchor="c", t=t)
        # the debt on its bars
        kd = ease_out(prog(t, BLUE + .2, .25)) * (1 - prog(t, DF[0], .2))
        if kd > 0:
            text(img, "Debt", "display", 48, INKD, CX, bary(45) - 52, kd, anchor="c", shadow=None, t=t)
            text(img, "$100M", "display", 48, INKD, CX, bary(45) - 4, kd, anchor="c", shadow=None, t=t)
        # signed tags beside the column top while bars arrive or leave
        for (a0, a1, s_, col_) in ((CS[0], CS[1] + .9, "+$20M", GOLD), (SHC, SH[1] + .9, "-$10M", CORAL),
                                   (P6[0], M6C, "+$10M", GOLD), (M6C, M6[1] + .9, "-$10M", CORAL)):
            if a0 <= t < a1:
                kt = ease_out(prog(t, a0, .15)) * (1 - prog(t, a1 - .2, .2))
                text(img, s_, "display", 52, INKD, CX, BASE - BAR * ((shown(t) or 410) // 10) + 22, kt, anchor="c", shadow=None, t=t)
        # bar legend on the floor's edge
        kl = ease_out(prog(t, BUILD[1], .3)) * (1 - ease_out(prog(t, T["cta"] - .2, .2)))
        text(img, "1 bar = $10M", "display", 48, IVORY, X, BASE + 4, kl, t=t)
        # the cash
        kc = ease_out(prog(t, CASHIN[1] - .1, .25)) * (1 - ease_out(prog(t, T["cta"] - .2, .2)))
        if kc > 0:
            text(img, "Cash at close", "display", 48, (226, 214, 226), 500, 598, kc, t=t)
            pk = bump(t, CL, .6) + bump(t, T["cash7"], .7)
            text(img, f"${cash(t)}M", "display", int(64 + 8 * pk), GOLD, 500, 652, kc, t=t)
        # the working capital
        kr = ease_out(prog(t, RACK[1] - .1, .25)) * (1 - ease_out(prog(t, T["cta"] - .2, .2)))
        if kr > 0:
            text(img, "Working capital", "display", 46, (226, 214, 226), 490, 902, kr, t=t)
            pk = bump(t, T["forty"], .7) + bump(t, T["down"], .7)
            text(img, f"${wc(t)}M", "display", int(64 + 8 * pk), COPPER, 500, 956, kr, t=t)
            kp = ease_out(prog(t, T["fifty"] - .1, .25)) * kr
            text(img, "Peg $50M", "display", 48, MINT, 490, RTOP - 84, kp, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW - 6))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=62):
            if a > 0:
                text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)

        def pick(opts, y, a, sz=62):                    # (start time, text, colour): the last started one shows
            cur = [o for o in opts if t >= o[0]]
            if cur:
                s0, s_, col = cur[-1]
                line(s_, col, y, a * ease_out(prog(t, s0, .18)), sz)
        if t < T["l2"] - .1:
            a = seg(HK, T["l2"])
            text(img, "HYPOTHETICAL EXAMPLE", "display", 46, (196, 140, 196), X, 240, a, t=t)
            line("What do the sellers get?", IVORY, 294, a, 60)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            pick([(T["l2"] - .1, "Price assumes no debt, no cash", IVORY), (T["so2"], "Sellers repay the debt", SKY),
                  (DF[1], "$500M - $100M = $400M", GOLD)], 262, a)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            pick([(T["l3"] - .1, "They keep the cash", IVORY), (CS[1], "+ $20M cash = $420M", GOLD),
                  (T["trap"] - .1, "$420M? That's the trap.", CORAL)], 262, a)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            pick([(T["l4"] - .1, "Price also assumes:", IVORY), (T["fifty"] - .1, "Working capital peg: $50M", MINT), (T["short"] - .1, "$10M short of the $50M peg", CORAL),
                  (SH[1], "$500M - $100M + $20M - $10M", MINT)], 262, a)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("Why the peg?", IVORY, 262, a, 66)
            pick([(T["collect"] - .1, "Collect $10M early", COPPER), (CL, "Cash +$10M", GOLD), (T["down"] - .1, "Working capital -$10M", COPPER)], 346, a, 56)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            pick([(T["l6"] - .1, "With the peg: +$10M, -$10M", MINT), (T["without"] - .1, "No peg: 500 - 100 + 30", CORAL)], 262, a)
            pick([(T["still"] - .1, "500 - 100 + 30 - 20 = $410M", MINT), (T["without"] - .1, "= ?", CORAL),
                  (GH[1], "= $430M; buyer refills $20M", CORAL)], 346, a, 56)
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("Sellers get: price", IVORY, 262, a * ease_out(prog(t, T["l7"] - .1, .2)), 60)
            line("- debt + cash", GOLD, 336, a * ease_out(prog(t, T["debt7"] - .1, .2)), 60)
            line("- shortfall to the peg", MINT, 410, a * ease_out(prog(t, T["peg7"] - .25, .2)), 60)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .2, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .4, .25))
        s3, c3 = surface()
        for j, fill_ in enumerate((False, True)):
            y0 = 600 + j * 120
            rrect(c3, X, y0, X + 712, y0 + 96, 48)
            if fill_:
                c3.set_source_rgba(*rgba(MINT, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(CORAL, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "$420M forgets the peg", "$410M = 500 - 100 + 20 - 10"
        text(img, r1, "display", fit(r1, "display", 54, 650), IVORY, X + 356, 618, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 54, 650), INKD, X + 356, 738, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .6, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "No debt-like items,", "fees or tax.")):
            text(img, q_, "display", fit(q_, "display", 50, TW), IVORY, X, 880 + 68 * i_, k4, t=t)

    SET = S3.Set(bg=(34, 20, 32), glow=PLUM, floor=BASE + 35, floor_col=(24, 14, 22), cut=HK, glow_at=(500, 960, 1000), mirror=.2)

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        if t < T["cta"] - .1:
            img = SET.shot(lambda c: solids(c, t), t)
            labels(img, t)
            givens(img, t)
            pills(img, t)
            header(img, t)
            kin = 1 - ease_out(prog(t, HK, .25))
            if kin > 0:
                img[:] = (img * (1 - .6 * kin)).astype(np.uint8)
        else:                                            # the finished scene out of focus behind the ask
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img = SET.shot(lambda c: solids(c, T["cta"] - .2), t)
            img = cv2.resize(cv2.GaussianBlur(cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), .1 + 5 * k), (W, H))
            img = (img * (1 - .72 * k)).astype(np.uint8)
            cta(img, t)
        return img

    meta = dict(total=total, hk=round(HK, 2), T={k_: round(float(v), 2) for k_, v in T.items()},
                states=dict(build=BUILD, debt=DF, cash=CS, short=SH, flight=FL, plus6=P6, minus6=M6))
    if audit:
        for i in range(int(HK * 4) + 1, int(total * 4)):
            t = i / 4
            draw(t)
            # model check: resting bars equal the shown total at every completed state
            v = shown(t)
            if v is not None:
                rest = [b for b in bars(t) if abs(b[0] - CX) < .5 and abs(b[2]) < .5 and b[4] > .99 and b[3] != CORAL]
                busy = any(a0 - .05 <= t <= a1 + .05 for a0, a1 in (DF, CS, SH, P6, M6, (BLUE, BLUE + .6), (SHC, SHC + .4), (M6C, M6C + .4), GH, (GE, GE + .4)))
                if GH[1] <= t < GE:
                    rest = rest + [None, None]           # the two no-peg ghost bars
                if not busy and len(rest) * 10 != v:
                    AUDIT.append((t, f"MODEL bars {len(rest)} vs ${v}M", 0, 0, 0, 0, 0))
        bad = [b for b in AUDIT if b[1].startswith("MODEL") or b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=sorted(set(b[1:] for b in bad))[:40], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = list(HOOK.events())
    events += [(HK + .1, "glow", .4), (BUILD[0], "slide", .3), (BUILD[1], "settle", .35), (BLUE, "light", .3)]
    events += [(DF[0], "slide", .3), (DF[1], "zero", .45), (CS[0], "clink", .3), (CS[1], "settle", .35), (T["trap"], "stamp", .4)]
    events += [(RACK[1], "settle", .35), (T["fifty"], "light", .35), (SHC, "crack", .4), (SH[1], "zero", .45), (T["ans"], "light", .45)]
    events += [(FL[0], "slide", .3), (CL, "clink", .35), (P6[1], "clink", .3), (M6[1], "zero", .4), (T["without"], "stamp", .4), (GH[1], "settle", .35), (GE, "slide", .3)]
    events += [(T["peg7"], "light", .45), (T["cta"], "settle", .35)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    S3.render(draw, n, vid)
    if picture:
        return meta
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["ans"] - .9, T["ans"] - .2))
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
    ap.add_argument("--picture", action="store_true")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None, a.audit, a.picture), indent=1, default=str))
