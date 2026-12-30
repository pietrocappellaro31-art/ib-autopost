"""Who carries the synergy risk: in a stock deal the sellers lose their stake's share of vanished synergies; in a cash
deal they lose nothing (30 Dec 2026 slot B, built 29 Dec 21:49 ET run; Gazette constitution v1.0; pillar A, investment
banking; complementary to the same day's slot A, goodwill in a stock deal: A shows the accounting of paying in shares,
B who bears the risk when the deal's promise fails).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Synergy risk, stock vs cash: a buyer pays $300M in its own shares; $100M of expected synergies vanish; the sellers
   own 30% of the combined company, so they lose $30M (cash sellers lose $0, the buyer all $100M). Binary numeric
   opening ($0 or $30M); the classic "why pay in stock / why would a seller want cash" M&A question. Never used
   (topics.md: the 1 Dec premium-vs-synergies and 8 Dec revenue-vs-cost synergy Reels teach what synergies are worth,
   not who carries the risk; the 4 Dec exchange-ratio Reel is a different mechanism). 46.
2. Accretion / dilution in a stock deal: used 18 Nov, inside 60 days. Rejected.
3. Asset deal vs stock deal tax step-up (PV of the tax shield): asset vs stock deal used 12 Dec, inside 60 days. Rejected.
4. Dividend recap and IRR: an LBO topic within a week of LBO V6 (24 Dec). Rejected.
5. Unlevering and relevering beta: CAPM used 24 Nov; weaker animation and payoff. 38. Rejected.
Pillar: slot B's last pillar was E (29 Dec); A is allowed. Share reason: "the sellers lose money in a deal that already
closed" surprises students who think a sale ends the seller's exposure.
Creative distance (repetition register, last ten rows): no tower, vessel, caliper, lid, fraction, two lines, price frame
or waterfall grid. Hero: the COMBINED COMPANY as a 10 x 10 board of $10M squares whose ROWS say where the value comes
from (buyer 7 rows, target 2, synergies the top row) and whose COLUMNS say who owns it (sellers 3 gold columns, buyer 7
sky); the signature move is the repaint from rows to columns, then the top row falling straight down each column into a
loss tray, so each owner's loss is literally the squares that drop out of their columns. The cash case repaints every
column sky on one frame (paid at closing: the buyer owns all the downside). Palette: deep green-black with sky, gold,
mint synergies, coral losses.

MODEL (hypothetical; locked, $M): BUYER 700, TARGET 200, SYN 100, PRICE 300 paid in new shares at the buyer's value.
Combined 1,000; sellers' stake 300 / 1,000 = 30% (3 of 10 columns). Synergies vanish: sellers 300 -> 270 (-30),
buyer 700 -> 630 (-70). Cash deal: sellers keep 300 cash, the buyer loses 100. Labels change only on commits (OWN,
FALL, CASH, BACK); every panel switches on the commit frame (asserted).

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 40 px or more. No real images.

    python3 build/studio/synergyrisk.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (240, 246, 238), (160, 176, 166)
BG0, BG1 = (16, 44, 36), (4, 12, 10)                       # deep green-black: distinct from espresso, navy, burgundy
SLATE, TEAL, MINT = (130, 150, 176), (96, 168, 170), (120, 236, 170)
SKY, GOLD, CORAL = (110, 180, 255), (255, 198, 72), (255, 108, 92)
SKYT = (176, 214, 255)                                     # sky for text on the dark ground
INKD = (6, 14, 12)

BUYER, TARGET, SYN, PRICE = 700, 200, 100, 300
COMB = BUYER + TARGET + SYN
STAKE = PRICE / (BUYER + PRICE)
SQ = 10
assert COMB == 1000 and abs(STAKE - .30) < 1e-9
NCOLS_S = round(STAKE * 10)
assert NCOLS_S == 3 and BUYER // 100 == 7 and TARGET // 100 == 2
LOSS_S, LOSS_B = SYN * STAKE, SYN * (1 - STAKE)
assert (LOSS_S, LOSS_B) == (30, 70)

X, TW = 140, 690
P = 60                                                     # cell pitch
GX0 = 225                                                  # grid x 225 to 825 (columns 0..9)
GY0 = 1310                                                 # bottom of row 1; row 10 top at 710
TRAY = (1326, 1380)                                        # loss tray cells
cx = lambda c: GX0 + c * P
ry = lambda r: (GY0 - r * P, GY0 - (r - 1) * P)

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


def grad_fill(c, x0, y0, x1, y1, col, a=1.0, r=6):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .22), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background(slots=True):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1000, 40, 540, 1000, 820)
    g.add_color_stop_rgba(0, *rgba((40, 120, 90), .18)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for r in range(1, 11 if slots else 1):                  # empty board slots
        y0, y1 = ry(r)
        for q in range(10):
            rrect(c, cx(q) + 4, y0 + 4, cx(q) + P - 4, y1 - 4, 6)
            c.set_source_rgba(*rgba(GREY, .16)); c.set_line_width(2); c.stroke()
    if slots:                                                # the board's tray line (not under the side-by-side close)
        c.move_to(GX0 - 14, TRAY[0] - 12); c.line_to(GX0 + 10 * P + 14, TRAY[0] - 12)
        c.set_source_rgba(*rgba(GREY, .35)); c.set_line_width(2); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["synergyrisk"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["syn1"] = w("L1", "synergies"); T["van1"] = w("L1", "vanish")
    T["q0"] = w("L1", "nothing"); T["q30"] = w("L1", "thirty")
    T["l2"] = L["L2"]["a"]; T["sev2"] = w("L2", "seven"); T["two2"] = w("L2", "two"); T["syn2"] = w("L2", "synergies")
    T["bil2"] = w("L2", "billion"); T["ten2"] = w("L2", "ten")
    T["l3"] = L["L3"]["a"]; T["th3"] = w("L3", "thirty"); T["col3"] = w("L3", "columns"); T["syn3"] = w("L3", "synergies")
    T["l4"] = L["L4"]["a"]; T["van4"] = w("L4", "vanish"); T["three4"] = w("L4", "three"); T["sev4"] = w("L4", "seven")
    T["l5"] = L["L5"]["a"]; T["cash5"] = w("L5", "cash"); T["whole5"] = w("L5", "whole")
    T["l6"] = L["L6"]["a"]; T["stock6"] = w("L6", "stock"); T["prop6"] = w("L6", "proportion"); T["unsure6"] = w("L6", "unsure"); T["cashpref6"] = w("L6", "sellers", 1)
    T["cta"] = L["L7"]["a"] - .15; T["l7"] = T["cta"]
    BG = background()
    BGC = background(False)

    # ---------------- the state model (one source for every number, label and graphic)
    ROWLAND = [.10 + .22 * (r - 1) for r in range(1, 10)]          # rows 1..9 drop in from the first word to "synergies"
    ROWLAND.append(max(T["syn1"] + .05, ROWLAND[-1] + .25))        # the synergy row lands on "synergies"
    DROP = .28
    OWN0 = w("L3", "three") - .05; OWN1 = max(OWN0 + 2.1, T["th3"])  # repaint rows -> columns, one column at a time
    FS0, FS = T["three4"] - .35, T["three4"] + .1                  # the sellers' three synergy squares fall
    FB0, FB = T["sev4"] - .35, T["sev4"] + .1                      # then the buyer's seven
    FALL0, FALL = FS0, FB
    f0 = lambda q: FS0 if q < NCOLS_S else FB0
    f1 = lambda q: FS if q < NCOLS_S else FB
    CASH0 = w("L5", "cash", 0) - .1                                 # the board cross-fades to the cash world
    R0 = w("L5", "cash", 1) - .1                                    # the $300M leaves, the buyer's squares re-flow
    CASH = R0 + 1.0                                                 # commit: sellers paid, buyer owns all $700M
    CF0, CFALL = T["whole5"] - .35, T["whole5"] + .1                # the synergy row falls: buyer -$100M
    BACK = w("L6", "sellers") - .1                                        # every panel back to the stock case
    CMP0 = T["unsure6"] - .3                                         # polish 30 Dec: side-by-side close, cash vs stock
    CDROP0, CDROP = T["unsure6"] + .35, T["unsure6"] + .85           # both synergy rows fall together; losses commit on CDROP
    ST2, CSH = w("L6", "stock", 1), w("L6", "cash")
    assert BACK + 2.0 < CMP0 and CDROP < ST2 < CSH < T["cta"] - .3
    assert ROWLAND[-1] < T["q0"], (ROWLAND[-1], T["q0"])
    assert OWN1 < T["col3"] + .3 and T["van4"] < FS0 and FS < FB0 and FALL < CASH - .6 and CASH < BACK - .6 < T["cta"]

    def mode(t):
        if t < OWN1:
            return "source"
        if t < FS:
            return "own"
        if t < FB:
            return "half"
        if t < CASH:
            return "lost"
        if t < BACK:
            return "cash"
        return "back"

    SW = .6                                                         # the cash swap animates into each commit frame
    def kswap(t):                                                   # 0 = stock layout, 1 = cash layout
        return 0.0                                                  # (cash case now drawn by cash_scene)
    MOVERS = (3, 4, 5)                                              # buyer squares (row 9) that cover the cash in a cash deal

    def owner(c_, t):                                               # column owner on the completed state
        m = mode(t)
        if m == "source":
            return None
        return "S" if c_ < NCOLS_S else "B"

    def values(t):                                                  # (sellers, buyer) in $M, from the board
        m = mode(t)
        if m == "cash":                                             # sellers: 30 squares paid out; buyer: 7 rows of 10, then 6
            return 30 * SQ, (60 if t >= CFALL else 70) * SQ
        top = lambda c_: 10 if m in ("source", "own") or (m == "half" and c_ >= NCOLS_S) else 9
        cells_s = sum(1 for c_ in range(10) for r in range(1, top(c_) + 1) if owner(c_, t) == "S")
        cells_b = sum(1 for c_ in range(10) for r in range(1, top(c_) + 1) if owner(c_, t) == "B")
        return cells_s * SQ, cells_b * SQ

    def losses(t):
        m = mode(t)
        if m in ("lost", "back"):
            return LOSS_S, LOSS_B
        if m == "half":
            return LOSS_S, None
        if m == "cash":
            return (0, SYN) if t >= CFALL else None
        return None

    for tt in (OWN1, FS - .01):
        assert values(tt) == (PRICE, BUYER), values(tt)
    assert values(FS) == (270, 700) and values(FB - .01) == (270, 700)
    assert values(FALL) == (PRICE - LOSS_S, BUYER - LOSS_B) == (270, 630)
    assert values(CASH) == (PRICE, BUYER) and values(CFALL) == (PRICE, BUYER - SYN) == (300, 600) and values(BACK) == (270, 630)
    assert CASH < CF0 and CFALL < BACK - .5
    assert losses(FALL) == (30, 70) and losses(CFALL) == (0, 100) and losses(BACK) == (30, 70)
    RES = FS                                                        # the quiz closes when the sellers' squares land

    def colour(r, c_, t):
        m = mode(t)
        src = SLATE if r <= 7 else (TEAL if r <= 9 else MINT)
        if t < OWN0:
            return src
        kc = eio(prog(t, OWN0 + c_ * .2, .3))                       # the wipe; owners committed at OWN1
        own = GOLD if c_ < NCOLS_S else SKY
        return lerp_c(src, own, kc)

    def pulse(t, a0, a1, per=1.0):
        if not (a0 <= t < a1):
            return 0.0
        return (.5 - .5 * math.cos(2 * math.pi * (t - a0) / per)) * min(1, (t - a0) / .3, (a1 - t) / .3)

    # ---------------- drawing
    def scene(img, t, labels=True):
        s, c = surface()
        m = mode(t)
        for r in range(1, 11):
            land = ROWLAND[r - 1]
            if t < land - DROP:
                continue
            kr = ease_out(prog(t, land - DROP, DROP))
            y0, y1 = ry(r)
            dy = -70 * (1 - kr)
            for q in range(10):
                if r == 10 and t >= f0(q):
                    continue                                        # the falling squares are drawn below
                if r == 9 and q in MOVERS and kswap(t) > 0:
                    continue                                        # drawn by the cash swap
                col = colour(r, q, t)
                grad_fill(c, cx(q) + 4, y0 + 4 + dy, cx(q) + P - 4, y1 - 4 + dy, col, a=kr, r=6)
                if r == 10:                                         # synergy squares keep a mint rim
                    rrect(c, cx(q) + 4, y0 + 4 + dy, cx(q) + P - 4, y1 - 4 + dy, 6)
                    c.set_source_rgba(*rgba(MINT, .9 * kr)); c.set_line_width(4); c.stroke()
            if t >= land:
                pop = math.sin(math.pi * prog(t, land, .25))
                if pop > 0:
                    rrect(c, GX0, y0, GX0 + 10 * P, y1, 8); c.set_source_rgba(*rgba(IVORY, .6 * pop)); c.set_line_width(3); c.stroke()
        # a slow glint travels across the board (the board is never a still picture)
        for r in range(1, 11):
            if t < ROWLAND[r - 1]:
                continue
            y0, y1 = ry(r)
            for q in range(10):
                if r == 10 and t >= f0(q):
                    continue
                g_ = math.cos((q + (10 - r)) * .45 - t * 2.2)
                if g_ > .6:
                    rrect(c, cx(q) + 4, y0 + 4, cx(q) + P - 4, y1 - 4, 6)
                    c.set_source_rgba(*rgba(IVORY, .22 * (g_ - .6) / .4)); c.fill()
        # L1 "vanish": the synergy row flickers (a preview, nothing falls yet)
        fl = math.sin(math.pi * prog(t, T["van1"] - .05, .9))
        if fl > 0 and t >= ROWLAND[-1]:
            y0, y1 = ry(10)
            rrect(c, GX0 - 2, y0 - 2, GX0 + 10 * P + 2, y1 + 2, 10); c.set_source_rgba(*rgba(CORAL, .9 * fl)); c.set_line_width(6); c.stroke()
        # L2 source bands on the left edge: buyer 7 rows, target 2, synergies 1
        kb = ease_out(prog(t, T["sev2"] - .1, .3)) * (1 - prog(t, OWN0 - .2, .25))
        for (r0, r1, kk, col) in ((1, 7, T["sev2"], SLATE), (8, 9, T["two2"], TEAL), (10, 10, T["syn2"], MINT)):
            k_ = ease_out(prog(t, kk - .1, .3)) * (1 - prog(t, OWN0 - .2, .25))
            if k_ <= 0:
                continue
            ya, yb = ry(r1)[0] + 4, ry(r0)[1] - 4
            rrect(c, GX0 - 26, ya, GX0 - 12, yb, 7); c.set_source_rgba(*rgba(col, k_)); c.fill()
            hp = math.sin(math.pi * prog(t, kk - .1, 1.0))
            if hp > 0:
                rrect(c, GX0 - 2, ya - 4, GX0 + 10 * P + 2, yb + 4, 10); c.set_source_rgba(*rgba(IVORY, .8 * hp)); c.set_line_width(5); c.stroke()
        # L2 "ten million a square": one square outlined
        ks = math.sin(math.pi * prog(t, T["ten2"] - .1, 1.6))
        if ks > 0:
            y0, y1 = ry(6)
            rrect(c, cx(4) - 2, y0, cx(4) + P + 2, y1, 10); c.set_source_rgba(*rgba(IVORY, ks)); c.set_line_width(6); c.stroke()
        # L3: the sellers' three columns, and their three synergy squares
        p3 = pulse(t, OWN1 + .1, T["syn3"] - .1, 1.0)
        if p3 > 0:
            rrect(c, GX0 - 4, ry(10)[0] - 4, cx(NCOLS_S) + 4, GY0 + 4, 10); c.set_source_rgba(*rgba(GOLD, .95 * p3)); c.set_line_width(6); c.stroke()
        p3b = pulse(t, T["syn3"] - .1, FALL0, 1.0)
        if p3b > 0:
            y0, y1 = ry(10)
            rrect(c, GX0 - 4, y0 - 4, cx(NCOLS_S) + 4, y1 + 4, 10); c.set_source_rgba(*rgba(GOLD, p3b)); c.set_line_width(7); c.stroke()
            rrect(c, cx(NCOLS_S) - 2, y0 - 2, GX0 + 10 * P + 2, y1 + 2, 10); c.set_source_rgba(*rgba(SKY, .6 * p3b)); c.set_line_width(4); c.stroke()
        # L4: crack, then the row falls straight down each column into the tray
        if T["van4"] - .1 <= t < FB0:
            kq = prog(t, T["van4"] - .1, .3)
            y0, y1 = ry(10)
            xa = GX0 if t < FS0 else cx(NCOLS_S)
            rrect(c, xa - 3, y0 - 3, GX0 + 10 * P + 3, y1 + 3, 10); c.set_source_rgba(*rgba(CORAL, kq)); c.set_line_width(6); c.stroke()
        if t >= FALL0:
            yf0 = ry(10)[0] + 4
            for q in range(10):
                if t < f0(q):
                    continue
                sh = (q % 7) * .02; kq = min(1, max(0, (prog(t, f0(q), f1(q) - f0(q)) - sh) / (1 - sh)))
                yy = lerp(yf0, TRAY[0], kq * kq)
                bounce = -10 * math.sin(math.pi * prog(t, f1(q), .22)) if t >= f1(q) else 0
                col = GOLD if q < NCOLS_S else SKY
                hgt = lerp(P - 8, TRAY[1] - TRAY[0], kq)
                ksw = kswap(t)
                if q < NCOLS_S and ksw > 0:                         # cash: the sellers' three squares go back up as cash
                    yy = lerp(TRAY[0], ry(10)[0] + 4, ksw); hgt = lerp(TRAY[1] - TRAY[0], P - 8, ksw); bounce = 0
                grad_fill(c, cx(q) + 4, yy + bounce, cx(q) + P - 4, yy + hgt + bounce, col, a=1, r=6)
                rrect(c, cx(q) + 4, yy + bounce, cx(q) + P - 4, yy + hgt + bounce, 6)
                c.set_source_rgba(*rgba(CORAL, (.9 if t >= f1(q) else .5) * (1 - (ksw if q < NCOLS_S else 0)))); c.set_line_width(4); c.stroke()
            ksw = kswap(t)
            if ksw > 0:                                             # three buyer squares drop into the tray to cover the cash
                for i_, q in enumerate(MOVERS):
                    x0 = lerp(cx(q), cx(i_), ksw); y0_ = lerp(ry(9)[0] + 4, TRAY[0], ksw * ksw)
                    hh = lerp(P - 8, TRAY[1] - TRAY[0], ksw)
                    grad_fill(c, x0 + 4, y0_, x0 + P - 4, y0_ + hh, SKY, a=1, r=6)
                    rrect(c, x0 + 4, y0_, x0 + P - 4, y0_ + hh, 6); c.set_source_rgba(*rgba(CORAL, .9 * ksw)); c.set_line_width(4); c.stroke()
                    c.set_dash([8, 7]); rrect(c, cx(q) + 6, ry(9)[0] + 6, cx(q) + P - 6, ry(9)[1] - 6, 6)
                    c.set_source_rgba(*rgba(SKY, .6 * ksw)); c.set_line_width(3); c.stroke(); c.set_dash([])
                c.save(); rrect(c, GX0 + 2, ry(10)[0] + 2, cx(NCOLS_S) - 2, GY0 - 2, 8); c.clip()   # the cash block: hatched, locked
                for k_ in range(-20, 40):
                    c.move_to(GX0 + k_ * 22, ry(10)[0]); c.line_to(GX0 + k_ * 22 - 600, ry(10)[0] + 600)
                c.set_source_rgba(*rgba(INKD, .35 * ksw)); c.set_line_width(5); c.stroke(); c.restore()
                rrect(c, GX0 - 4, ry(10)[0] - 4, cx(NCOLS_S) + 4, GY0 + 4, 10); c.set_source_rgba(*rgba(GOLD, ksw)); c.set_line_width(6); c.stroke()
                c.rectangle(cx(NCOLS_S) - 3, ry(10)[0] - 12, 6, GY0 - ry(10)[0] + 24); c.set_source_rgba(*rgba(INKD, ksw)); c.fill()   # cut: cash is out of the company
                rrect(c, cx(NCOLS_S) + 6, ry(9)[0] - 4, GX0 + 10 * P + 4, GY0 + 4, 10); c.set_source_rgba(*rgba(SKY, .8 * ksw)); c.set_line_width(5); c.stroke()
            # tray brackets: sellers under the gold columns, buyer under the sky ones (cash: one bracket)
            if t >= FS:
                kt = ease_out(prog(t, FS, .25)); kt2 = ease_out(prog(t, FB, .25))
                hs = math.sin(math.pi * prog(t, T["three4"] - .1, 1.0)); hb = math.sin(math.pi * prog(t, T["sev4"] - .1, 1.0))
                hw = math.sin(math.pi * prog(t, T["whole5"] - .1, 1.2))
                if m == "cash":
                    rrect(c, GX0, TRAY[0] - 6, GX0 + 10 * P, TRAY[1] + 6, 10)
                    c.set_source_rgba(*rgba(SKY, (.6 + .4 * hw) * kt)); c.set_line_width(4 + 4 * hw); c.stroke()
                else:
                    rrect(c, GX0, TRAY[0] - 6, cx(NCOLS_S), TRAY[1] + 6, 10)
                    c.set_source_rgba(*rgba(GOLD, (.6 + .4 * hs) * kt)); c.set_line_width(4 + 4 * hs); c.stroke()
                    rrect(c, cx(NCOLS_S), TRAY[0] - 6, GX0 + 10 * P, TRAY[1] + 6, 10)
                    c.set_source_rgba(*rgba(SKY, (.6 + .4 * hb) * kt2)); c.set_line_width(4 + 4 * hb); c.stroke()
        # the empty top row once it has fallen: dashed ghost
        if t >= FS:
            y0, y1 = ry(10)
            c.set_dash([10, 8]); rrect(c, GX0 + 4 + NCOLS_S * P * kswap(t), y0 + 4, (GX0 + 10 * P if t >= FB else cx(NCOLS_S)) - 4, y1 - 4, 8)
            c.set_source_rgba(*rgba(CORAL, .55)); c.set_line_width(3); c.stroke(); c.set_dash([])
        # cash case: the gold columns flash as they turn sky on the commit frame
        kc = math.sin(math.pi * prog(t, CASH, .8))
        if kc > 0:
            rrect(c, cx(NCOLS_S) - 4, ry(9)[0] - 4, GX0 + 10 * P + 4, GY0 + 4, 10); c.set_source_rgba(*rgba(SKY, kc)); c.set_line_width(7); c.stroke()
        kbk = math.sin(math.pi * prog(t, BACK, .8))
        if kbk > 0:
            rrect(c, GX0 - 4, ry(9)[0] - 4, cx(NCOLS_S) + 4, GY0 + 4, 10); c.set_source_rgba(*rgba(GOLD, kbk)); c.set_line_width(7); c.stroke()
        p6 = pulse(t, BACK + .3, T["cta"] - .1, 1.1)               # L6: each owner's columns and the squares they lost
        if p6 > 0:
            rrect(c, GX0 - 4, ry(9)[0] - 4, cx(NCOLS_S) + 4, TRAY[1] + 8, 12); c.set_source_rgba(*rgba(GOLD, p6)); c.set_line_width(7); c.stroke()
            rrect(c, cx(NCOLS_S) - 2, ry(9)[0] - 4, GX0 + 10 * P + 4, TRAY[1] + 8, 12); c.set_source_rgba(*rgba(SKY, .55 * p6)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        if not labels:
            return
        # in-board labels (INKD on the cells, at least 44 px)
        a2 = ease_out(prog(t, ROWLAND[6], .3)) * (1 - prog(t, OWN0, .3))
        if a2 > 0:
            for lab, yy, kk in (("Buyer $700M", ry(4)[0] + 4, ROWLAND[6] + .1), ("Target $200M", ry(9)[0] + 34, ROWLAND[8] + .1)):
                ka = a2 * ease_out(prog(t, kk - .1, .3))
                if ka <= 0:
                    continue
                s2, c2 = surface()
                rrect(c2, GX0 + 5 * P - 200, yy - 8, GX0 + 5 * P + 200, yy + 64, 18); c2.set_source_rgba(*rgba(INKD, .82 * ka)); c2.fill()
                img[:] = over(img, s2)
                text(img, lab, "display", 52, IVORY, GX0 + 5 * P, yy, ka, anchor="c", shadow=None, t=t)
        ksq = math.sin(math.pi * prog(t, T["ten2"] - .1, 1.6))
        if False:
            pass
        # the synergy tag above the top row (until it falls)
        ksy = ease_out(prog(t, ROWLAND[-1], .3)) * (1 - prog(t, FALL0, .2))
        if ksy > 0:
            text(img, "SYNERGIES $100M", "display", 50, MINT, GX0, ry(10)[0] - 56, ksy, t=t)
        if t >= FS:
            kt = ease_out(prog(t, FS, .25)); kt2 = ease_out(prog(t, FB, .25))
            lo = losses(t)
            ksw = kswap(t)
            if ksw > .05:                                   # the cash block's label, on the gold columns
                s3, c3 = surface()
                rrect(c3, GX0 + 8, ry(7)[0] - 6, cx(NCOLS_S) - 8, ry(6)[1] + 6, 16); c3.set_source_rgba(*rgba(INKD, .85 * ksw)); c3.fill()
                img[:] = over(img, s3)
                text(img, "PAID", "display", 48, GOLD, GX0 + NCOLS_S * P / 2, ry(7)[0] + 2, ksw, anchor="c", shadow=None, t=t)
                text(img, "$300M", "display", 44, GOLD, GX0 + NCOLS_S * P / 2, ry(6)[0] + 4, ksw, anchor="c", shadow=None, t=t)
            if ksw > .05:
                text(img, "Company: $600M", "display", 46, SKYT, (cx(NCOLS_S) + GX0 + 10 * P) / 2, ry(10)[0] + 4, ksw, anchor="c", t=t)
            if mode(t) == "cash":
                text(img, "Buyer -$100M", "display", 62, SKYT, GX0 + 5 * P, TRAY[1] + 6, kt, anchor="c", t=t)
            else:
                text(img, f"-${lo[0]:.0f}M", "display", 62, GOLD, GX0 + NCOLS_S * P / 2, TRAY[1] + 6, kt, anchor="c", t=t)
                if lo[1] is not None:
                    text(img, f"-${lo[1]:.0f}M", "display", 62, SKYT, cx(NCOLS_S) + (10 - NCOLS_S) * P / 2, TRAY[1] + 6, kt2, anchor="c", t=t)

    def cash_scene(img, t):
        """Cash deal: the sellers' $300M is paid out of the company (30 squares leave: their 27 plus 3 of the buyer's),
        the buyer's 70 re-flow into 7 rows of 10 with the synergy row on top, then that row falls: $700M -> $600M."""
        s, c = surface()
        kr = eio(prog(t, R0, 1.0))
        # destinations: synergy squares (row 10, every column) -> row 7; 60 sky squares -> rows 1..6; 30 leave
        stay = [(r, q) for r in range(1, 10) for q in range(NCOLS_S, 10)]          # 63 buyer squares, rows 1..9
        leave = [(r, q) for r in range(1, 10) for q in range(NCOLS_S)] + stay[60:]   # 27 + 3 = 30
        assert len(leave) == 30 and len(stay[:60]) == 60
        def sq(x0, y0, col, a=1.0, rim=None):
            grad_fill(c, x0 + 4, y0 + 4, x0 + P - 4, y0 + P - 4, col, a=a, r=6)
            if rim:
                rrect(c, x0 + 4, y0 + 4, x0 + P - 4, y0 + P - 4, 6); c.set_source_rgba(*rgba(rim, .9 * a)); c.set_line_width(4); c.stroke()
        for i, (r, q) in enumerate(stay[:60]):
            dr, dq = i // 10 + 1, i % 10
            k_ = eio(prog(t, R0 + .25 + .004 * i, .7))
            sq(lerp(cx(q), cx(dq), k_), lerp(ry(r)[0], ry(dr)[0], k_), SKY)
        for i, (r, q) in enumerate(leave):
            k_ = eio(prog(t, R0, .8))
            col = GOLD if q < NCOLS_S else lerp_c(SKY, GOLD, min(1, 3 * k_))   # the $300M of cash; 3 buyer squares turn gold only as they go
            sq(cx(q) - 520 * k_, ry(r)[0] - 60 * k_ * math.sin(i), col, a=1 - k_)
        for q in range(10):                                         # the synergy row, all the buyer's in a cash deal
            k_ = eio(prog(t, R0 + .3, .7))
            y = lerp(ry(10)[0], ry(7)[0], k_)
            col = lerp_c(GOLD, SKY, min(1, eio(prog(t, CASH0, .4)))) if q < NCOLS_S else SKY
            if t >= CF0:
                kq = prog(t, CF0, CFALL - CF0)
                y = lerp(ry(7)[0], TRAY[0] - 4, kq * kq)
                if t >= CFALL:
                    y = TRAY[0] - 4
            sq(cx(q), y, col, rim=CORAL if t >= CF0 else MINT)
        if t >= CFALL:
            y0, y1 = ry(7)
            c.set_dash([10, 8]); rrect(c, GX0 + 4, y0 + 4, GX0 + 10 * P - 4, y1 - 4, 8)
            c.set_source_rgba(*rgba(CORAL, .55)); c.set_line_width(3); c.stroke(); c.set_dash([])
            hw = math.sin(math.pi * prog(t, CFALL, 1.0))
            rrect(c, GX0, TRAY[0] - 10, GX0 + 10 * P, TRAY[1] + 2, 10); c.set_source_rgba(*rgba(SKY, .6 + .4 * hw)); c.set_line_width(4 + 4 * hw); c.stroke()
        if t >= CASH:                                               # the company outline: the buyer owns all of it
            top = ry(7)[0] if t < CFALL else ry(6)[0]
            pk = .6 + .4 * math.sin(2 * math.pi * (t - CASH) / 1.4)
            rrect(c, GX0 - 6, top - 6, GX0 + 10 * P + 6, GY0 + 6, 12); c.set_source_rgba(*rgba(SKY, pk)); c.set_line_width(5); c.stroke()
        img[:] = over(img, s)
        kl = ease_out(prog(t, R0 + .1, .3)) * (1 - prog(t, R0 + .9, .3))
        if kl > 0:
            pass
        if t >= CASH:
            v = 60 if t >= CFALL else 70
            lab = f"Buyer owns 100%: ${v * 10}M"
            text(img, lab, "display", fit(lab, "display", 52, 10 * P), SKYT, GX0, (ry(6)[0] if t >= CFALL else ry(7)[0]) - 66, ease_out(prog(t, CASH, .3)), t=t)
        if t >= CFALL:
            text(img, "Buyer -$100M", "display", 62, SKYT, GX0 + 5 * P, TRAY[1] + 6, ease_out(prog(t, CFALL, .25)), anchor="c", t=t)

    def compare(img, t):
        """Cash and stock side by side; the two synergy rows fall on the same frame (one model: LOSS_S, LOSS_B, SYN)."""
        s, c = surface()
        pw, ph, top_ = 34, 44, 760
        kin = ease_out(prog(t, CMP0, .45))
        kd = prog(t, CDROP0, CDROP - CDROP0)
        done = t >= CDROP
        boards = (("CASH", 132, [SKY] * 10, (0, SYN)), ("STOCK", 516, [GOLD] * NCOLS_S + [SKY] * (10 - NCOLS_S), (LOSS_S, LOSS_B)))
        tray_y = top_ + 10 * ph + 22
        hl = {"CASH": pulse(t, CSH - .1, T["cta"] - .1, 1.1), "STOCK": pulse(t, ST2 - .1, CSH - .2, 1.0)}
        for name, x0, cols, lo in boards:
            rows = 6 if name == "CASH" else 9                       # cash: the buyer's $600M left after paying $300M
            for r in range(1, rows + 1):
                y = top_ + (10 - r) * ph
                for q in range(10):
                    grad_fill(c, x0 + q * pw + 2, y + 2, x0 + (q + 1) * pw - 2, y + ph - 2, cols[q] if name == "STOCK" else SKY, a=kin, r=5)
            yr0 = top_ + (10 - (rows + 1)) * ph                     # the synergy row, on top, then in the tray
            yr = lerp(yr0, tray_y, kd * kd)
            for q in range(10):
                grad_fill(c, x0 + q * pw + 2, yr + 2, x0 + (q + 1) * pw - 2, yr + ph - 2, cols[q], a=kin, r=5)
                rrect(c, x0 + q * pw + 2, yr + 2, x0 + (q + 1) * pw - 2, yr + ph - 2, 5)
                c.set_source_rgba(*rgba(CORAL if t >= CDROP0 else MINT, .9 * kin)); c.set_line_width(3); c.stroke()
            if t >= CDROP0:
                c.set_dash([8, 6]); rrect(c, x0 + 2, yr0 + 2, x0 + 10 * pw - 2, yr0 + ph - 2, 6)
                c.set_source_rgba(*rgba(CORAL, .5)); c.set_line_width(2); c.stroke(); c.set_dash([])
            c.move_to(x0 - 6, tray_y - 10); c.line_to(x0 + 10 * pw + 6, tray_y - 10); c.set_source_rgba(*rgba(GREY, .5 * kin)); c.set_line_width(2); c.stroke()
            g_ = max(math.sin(math.pi * prog(t, CDROP, .5)), hl[name])
            if g_ > 0:
                rrect(c, x0 - 8, top_ - 8, x0 + 10 * pw + 8, tray_y + ph + 8, 12)
                c.set_source_rgba(*rgba(GOLD if name == "STOCK" else SKY, .9 * g_)); c.set_line_width(4 + 3 * g_); c.stroke()
        img[:] = over(img, s)
        for name, x0, cols, lo in boards:
            xc = x0 + 5 * pw
            text(img, name, "display", 64, GOLD if name == "STOCK" else SKYT, xc, top_ - 84, kin, anchor="c", t=t)
            if done:
                kl = ease_out(prog(t, CDROP, .25))
                ls, lb = lo
                l1, l2 = ("Sellers $0" if ls == 0 else f"Sellers -${ls:.0f}M"), f"Buyer -${lb:.0f}M"
                sz = min(fit("Sellers -$30M", "display", 58, 10 * pw), fit("Buyer -$100M", "display", 58, 10 * pw))
                text(img, l1, "display", sz, GOLD, xc, tray_y + ph + 22, kl, anchor="c", t=t)
                text(img, l2, "display", sz, SKYT, xc, tray_y + ph + 22 + sz + 12, kl, anchor="c", t=t)

    def readouts(img, t):
        a = 1 - prog(t, T["cta"] - .4, .3)
        if t >= CMP0:
            return
        if CASH0 - .1 <= t < CASH or BACK - .45 <= t < BACK:
            return
        m = mode(t)
        y = 488
        if m == "source":
            k = ease_out(prog(t, T["bil2"] - .1, .25)) * (1 - prog(t, OWN1 - .15, .15))
            if k > 0:
                pass                                                # the header says "A $1B company"
            return
        kc = 1 + .08 * math.sin(math.pi * prog(t, max(x_ for x_ in (OWN1, FS, FB, CASH, CFALL, BACK) if x_ <= t), .3))
        sv, bv = values(t)
        sl = f"Sellers ${sv}M" + (" cash" if m == "cash" else "")
        text(img, sl, "display", fit(sl, "display", int(70 * kc), TW), GOLD, X, y, a, t=t)
        text(img, f"Buyer ${bv}M", "display", fit(f"Buyer ${bv}M", "display", int(70 * kc), TW), SKYT, X, y + 72, a, t=t)

    def pills(img, t):
        a = 1 - prog(t, T["l2"] - .3, .3)
        if a <= 0:
            return
        res = t >= RES
        kres = ease_out(prog(t, RES, .3))
        yb, ph = 540, 90
        text(img, "The sellers lose:", "display", 58, IVORY, X, 466, a, t=t)   # polish 30 Dec: whose loss
        for i, (lab, kk) in enumerate((("$0", T["q0"]), ("$30M", T["q30"]))):
            x0 = X + i * 360
            pul = 0 if (res or t >= T["l2"]) else max(0, math.sin(math.pi * min(1, prog(t, kk - .1, .8))))
            win = res and i == 1
            s, c = surface()
            rrect(c, x0, yb, x0 + 330, yb + ph, 40)
            c.set_source_rgba(*rgba(GOLD if win else (24, 60, 50), .96 * a)); c.fill_preserve()
            c.set_source_rgba(*rgba(GOLD, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if win:
                ccx, ccy = x0 + 296, yb + ph / 2
                c.move_to(ccx - 16, ccy); c.line_to(ccx - 4, ccy + 13); c.line_to(ccx + 18, ccy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            text(img, lab, "display", 68, INKD if win else IVORY, x0 + 165 - (22 if win else 0) * kres, yb + 9, a, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))
        def line(s_, col, y, a, sz=76):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        m = mode(t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "HYPOTHETICAL", "display", 48, GOLD, X, 242, a, t=t)
            line("$300M, in stock.", IVORY, 294, a, 82)
            line("Synergies vanish.", GOLD, 380, a, 80)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("A $1B company", IVORY, 294, a, 82)
            line("1 square = $10M", MINT, 380, a * ease_out(prog(t, T["ten2"] - .1, .25)), 80)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("Sellers own 30%", IVORY, 294, a * (1 if t >= OWN1 else 0), 82)
            line("3 of 10 columns", GOLD, 380, a * ease_out(prog(t, T["col3"] - .1, .25)), 80)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("Synergies vanish", IVORY, 294, a, 82)
            if t >= FB:
                line("Buyer loses $70M", SKYT, 380, a, 80)
            elif t >= FS:                                           # the quiz closes: the answer pill
                kq = ease_out(prog(t, FS, .25))
                s5, c5 = surface()
                rrect(c5, X, 384, X + 600, 470, 43); c5.set_source_rgba(*rgba(GOLD, .97 * a * kq)); c5.fill()
                c5.move_to(X + 530, 427); c5.line_to(X + 545, 443); c5.line_to(X + 572, 410)
                c5.set_source_rgba(*rgba(INKD, a * kq)); c5.set_line_width(8); c5.stroke()
                img[:] = over(img, s5)
                text(img, "Sellers lose $30M", "display", fit("Sellers lose $30M", "display", 64, 480), INKD, X + 34, 392, a * kq, shadow=None, t=t)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            if m != "cash":
                line("What if cash?", IVORY, 294, a, 82)
                if t >= CASH0:                                      # polish 30 Dec: name the rewind
                    line("Same deal, paid in cash", SKYT, 380, a * ease_out(prog(t, CASH0, .25)), 80)
            if m == "cash":
                line("$300M to sellers", GOLD, 294, a, 82)
                if t >= CFALL:
                    line("Buyer: -$100M", SKYT, 380, a, 80)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            if m == "back" and t >= T["cashpref6"] - .1:
                line("Unsure? Pay stock.", GOLD, 294, a, 82)
                line("Sellers want cash.", IVORY, 380, a, 80)
            elif m == "back" and t >= T["unsure6"] - .1:
                line("Unsure? Pay stock.", GOLD, 294, a, 82)
            elif m == "cash" and t < BACK - .45:
                line("$300M to sellers", GOLD, 294, a, 82)
                line("Buyer: -$100M", SKYT, 380, a, 80)
            elif m == "back":
                line("Stock shares risk", IVORY, 294, a, 82)
                line("30% x $100M = $30M", GOLD, 380, a * ease_out(prog(t, T["prop6"] - .1, .25)), 80)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        text(img, "Synergies vanish, who pays?", "display", fit("Synergies vanish, who pays?", "display", 58, TW), MINT, X, 570, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .5, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .8, .25))
        s3, c3 = surface()
        for j, fill in enumerate((False, True)):
            y0 = 680 + j * 124
            rrect(c3, X, y0, X + 736, y0 + 100, 50)
            if fill:
                c3.set_source_rgba(*rgba(GOLD, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(SKY, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "Cash: the buyer, all of it", "Stock: shared, 30/70"
        text(img, r1, "display", fit(r1, "display", 56, 650), IVORY, X + 368, 704, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 56, 650), INKD, X + 368, 828, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "A fixed number of shares,", "issued at the buyer's value.")):
            text(img, q_, "display", fit(q_, "display", 56, TW), IVORY, X, 960 + 70 * i_, k4, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.35, .5, .3], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            if CASH0 <= t < BACK:                                   # the cash world, cross-faded in and out
                kx = ease_out(prog(t, CASH0, .4)) * (1 - ease_out(prog(t, BACK - .4, .4)))
                im_s = img.copy(); scene(im_s, CASH0 - .01 if t < R0 else BACK)
                im_c = img.copy(); cash_scene(im_c, t)
                img[:] = cv2.addWeighted(im_c, kx, im_s, 1 - kx, 0)
            elif t >= CMP0:                                         # the side-by-side close
                kx = ease_out(prog(t, CMP0, .4))
                im_s = img.copy(); scene(im_s, t)
                im_c = np.clip(BGC.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.35, .5, .3], np.float32), 0, 255).astype(np.uint8)
                compare(im_c, t)
                img[:] = cv2.addWeighted(im_c, kx, im_s, 1 - kx, 0)
            else:
                scene(img, t)
            readouts(img, t)
            pills(img, t)
            header(img, t)
        else:
            base_img = np.clip(BGC.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.35, .5, .3], np.float32), 0, 255).astype(np.uint8)
            sub = base_img.copy()
            compare(sub, T["cta"] - .2)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()},
                commits=dict(own=round(OWN1, 2), fall=round(FALL, 2), cash=round(CASH, 2), back=round(BACK, 2)))
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 40]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5)] + [(x_, "clink", .18) for x_ in ROWLAND[:9:2]] + [(ROWLAND[-1], "settle", .5)]
    events += [(T["q0"], "type", .3), (T["q30"], "type", .3), (OWN0, "paper", .3), (OWN1, "settle", .4)]
    events += [(T["van4"], "dissolve", .5), (FS, "stamp", .45), (FB, "stamp", .5), (R0, "dissolve", .4), (CASH, "settle", .35), (CFALL, "stamp", .45), (BACK, "settle", .4), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (FS - .9, FS - .2))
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
