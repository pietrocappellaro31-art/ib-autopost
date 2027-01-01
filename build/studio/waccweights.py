"""WACC weights: book value or market value (2 Jan 2027 slot A, built 1 Jan 13:49 ET run; Gazette constitution v1.0;
pillar C, accounting and corporate finance). People hook: `nontarget` (docs/production/reel-hooks.md rotation: the log's last
five rows used clock, goldman, night and rejection; first use, so the drawing as it is, its third line now says what the voice
says). 3D throughout (3d-standard.md).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. WACC weights at market value, not book: debt $200M at 4% after tax, equity $200M on the books but $800M on the market,
   cost of equity 10%. Book weights give 7.0%, market weights 8.8%. A standard technical question ("book or market value in
   the WACC?"), binary and numeric, and a weighted average IS a balance point: one image carries it. 47.
2. Treasury stock method: used 9 Nov (within 60 days). 28.
3. Participating vs non-participating preferred: close to the 9 Dec liquidation preference Reel. 33.
4. Full ratchet vs weighted-average anti-dilution: strong, but the broad-based formula is too long for one minute. 36.
5. Capitalised vs expensed software and EBITDA: used 20 Nov. 27.
Pillar: slot A went C (31 Dec unlever), A (1 Jan wc peg); C is allowed again (not twice in a row). Topic check: the 10 Nov Reel
was WACC in general (after-tax cost of debt, given 60/40 weights) and 31 Dec B matched cash flows to rates; neither asked which
weights to use, which is this Reel's whole lesson.
Share reason: "book value" is the answer many candidates give because it is the number on the balance sheet; the beam tipping
shows in one second why the market value moves the WACC.
Creative distance (repetition register, last ten rows): no columns of bars or chips, no rack, sand slots, tanks, board, grid,
tower or pit. Hero: a BALANCE BEAM over a rate rail from 4% to 10%: every $100M of capital is a block standing at its own rate
(debt blocks at 4%, equity blocks at 10%); the fulcrum that holds the beam level IS the WACC. Signature: six more gold blocks
drop onto the equity end, the beam tips, and the fulcrum slides along the rail from 7.0% to 8.8% until it is level again.
Palette: dark bronze-olive room, bronze glow, sky-blue debt, gold equity, coral trap, mint answer.

MODEL (hypothetical, locked):
   rail x(r) = 180 + (620 / 6) (r - 4): x(4) = 180, x(7) = 490, x(8.8) = 676, x(10) = 800.
   book:   (2 x 4 + 2 x 10) / 4 = 7.0;   market: (2 x 4 + 8 x 10) / 10 = 8.8  (weights 20% / 80%).
   beam tilt = TMAX x torque / torque(8 gold, 2 blue, pivot at 7%); torque = sum of (x_block - pivot) over landed blocks, so it
   is exactly zero at 7.0% with 2 + 2 blocks and at 8.8% with 2 + 8. The readout shows a rate only when the beam is level.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/waccweights.py [--stills '{"name": t}'] [--audit] [--picture]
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

IVORY, SOFT = (242, 240, 230), (222, 216, 196)
GOLD, CORAL, MINT, SKY = (255, 196, 76), (255, 111, 97), (139, 224, 188), (127, 181, 240)
BRONZE = (196, 150, 84)
INKD = (14, 14, 10)

RD, RE = 4.0, 10.0                                       # after-tax cost of debt, cost of equity (%)
ND, NB, NM = 2, 2, 8                                     # debt blocks, equity blocks at book, at market ($100M each)
BOOK = (ND * RD + NB * RE) / (ND + NB)
MKT = (ND * RD + NM * RE) / (ND + NM)
assert (BOOK, round(MKT, 6)) == (7.0, 8.8)

X, TW = 124, 736
BASE = 1330                                              # rail and floor
BEAM_Y = 1110                                            # beam centre line when level
BT = 26                                                  # beam thickness
BW, BH, BP = 128, 62, 67                                 # block width, height, pitch


def xr(r):
    return 180 + (620 / 6) * (r - 4)


def rate_at(x):
    return 4 + (x - 180) * 6 / 620


P7, P88 = xr(BOOK), xr(MKT)
TQ_MAX = NM * (xr(RE) - P7) + ND * (xr(RD) - P7)         # 1720
TMAX = .115                                              # radians at TQ_MAX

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


def render(stills=None, audit=False, picture=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["waccweights"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    HOOK = hooks.Hook("nontarget")
    HK = HOOK.start(tl)
    T = {}
    T["books"] = w("L1", "books"); T["market1"] = w("L1", "market"); T["wacc1"] = w("L1", "wacc")
    T["q7"] = w("L1", "seven"); T["q88"] = w("L1", "eight", 1)
    T["l2"] = L["L2"]["a"]; T["balance2"] = w("L2", "balance"); T["block2"] = w("L2", "block"); T["debt2"] = w("L2", "debt")
    T["four2"] = w("L2", "four"); T["ten2"] = w("L2", "ten")
    T["l3"] = L["L3"]["a"]; T["two3"] = w("L3", "two"); T["two3b"] = w("L3", "two", 1); T["bal3"] = w("L3", "balances")
    T["seven3"] = w("L3", "seven")
    T["l4"] = L["L4"]["a"]; T["trap"] = w("L4", "trap"); T["acct"] = w("L4", "accounting"); T["paid"] = w("L4", "paid")
    T["market4"] = w("L4", "market"); T["eight4"] = w("L4", "eight")
    T["l5"] = L["L5"]["a"]; T["eight5"] = w("L5", "eight"); T["two5"] = w("L5", "two"); T["slides"] = w("L5", "slides")
    T["ans"] = w("L5", "eight", 1)
    T["l6"] = L["L6"]["a"]; T["today"] = w("L6", "today"); T["weight"] = w("L6", "weight"); T["debt6"] = w("L6", "debt")
    T["par"] = w("L6", "par")
    T["cta"] = L["L8"]["a"] - .15

    # ---------------- the state model
    GLB = HK + .05                                       # L1: book equity as a glass stack of 2 on the floor
    GLM = T["market1"] - .1                              # and market equity as a glass stack of 8 beside it
    GLX = T["l2"] - .1                                   # both glass stacks sink away
    BEAM_IN = (T["l2"] - .05, T["l2"] + .65)             # beam, fulcrum at 7% and rail rise from the floor
    DEMO = (T["block2"] - .15, T["debt2"] + .2)          # one $100M block turns above the beam while it is defined
    DEBT = (T["two3"] - .1, T["two3"] + .9)              # two blue blocks land at 4%
    EQB = (T["two3b"] - .1, T["two3b"] + .9)             # two gold blocks land at 10%
    LEVEL7 = EQB[1] + .05                                # book state complete: level at 7.0%
    DROP = (T["eight4"] - .15, T["l5"] - .05)        # six more gold blocks, one after another
    SLIDE = (T["slides"] - .1, T["ans"] + .45)        # fulcrum 7.0% -> 8.8%, the beam levels as it arrives
    LEVEL88 = SLIDE[1] + .02
    KEYS_OUT = min(T["ans"] + 1.8, T["l6"] - .25)

    assert HK < GLB < GLM < GLX < BEAM_IN[0] < BEAM_IN[1] < DEMO[0] < DEMO[1] < T["four2"] < T["ten2"] < T["l3"] < DEBT[0] < DEBT[1] < EQB[0] < EQB[1] \
        < T["seven3"] + .6 and LEVEL7 < T["l4"] < T["trap"] < DROP[0] < DROP[1] < T["l5"] < SLIDE[0] < SLIDE[1] < T["l6"], T

    def land(t, a, b, j, n):                             # block j of n landing in [a, b]
        step = (b - a - .45) / max(1, n - 1)
        return eio(prog(t, a + step * j, .45))

    def blocks(t):
        """Landed or falling blocks: (side, index on its stack, landing progress 0..1)."""
        out = []
        for j in range(ND):
            k = land(t, *DEBT, j, ND)
            if k > 0:
                out.append(("d", j, k))
        for j in range(NB):
            k = land(t, *EQB, j, NB)
            if k > 0:
                out.append(("e", j, k))
        for j in range(NB, NM):
            k = land(t, *DROP, j - NB, NM - NB)
            if k > 0:
                out.append(("e", j, k))
        return out

    def pivot(t):
        return lerp(P7, P88, eio(prog(t, SLIDE[0], SLIDE[1] - SLIDE[0])))

    def weight(k):                                       # a block weighs on the beam only as it lands
        return prog(k, .85, .15)

    def torque(t, p=None):
        p = pivot(t) if p is None else p
        return sum(weight(k) * ((xr(RD) if s == "d" else xr(RE)) - p) for s, j, k in blocks(t))

    def tilt(t):
        return TMAX * torque(t) / TQ_MAX

    def counts(t):
        d = sum(1 for s, j, k in blocks(t) if s == "d" and k >= 1)
        e = sum(1 for s, j, k in blocks(t) if s == "e" and k >= 1)
        return d, e

    def shown(t):
        """The completed balance point shown by the readout, or None while the beam is out of balance."""
        if LEVEL7 <= t < DROP[0]:
            return BOOK
        if t >= LEVEL88:
            return MKT
        return None

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    # ---------------- solids
    def block(c, lx, ly, col, a, k, t, glow=0.0):
        fall = 1 - k
        with c.at(lx + 30 * math.sin(math.pi * fall) * (1 if col == GOLD else -1), ly - 420 * fall * fall, 160 * math.sin(math.pi * min(1, fall * 1.2)),
                  turn=1.6 * fall, tilt=.5 * fall):
            c.box(0, 0, BW, BH, col, d=110, r=10, mt="metal" if col == GOLD else "satin", a=a * min(1, k * 3 + .2), em=.08 + .35 * glow)

    def solids(c, t):
        ghosts(c, t); demo(c, t)
        kb = eio(prog(t, *BEAM_IN[:1], BEAM_IN[1] - BEAM_IN[0])) if t >= BEAM_IN[0] else 0
        if kb <= 0:
            keys(c, t)
            return
        rise = 240 * (1 - kb)
        p = pivot(t)
        # the rate rail on the floor: a glowing line from 4% to 10% with a tick for every point
        c.box(490, BASE + 14, 780, 26, (40, 34, 20), d=150, r=8, z=30, a=kb)
        c.wire([(xr(4) - 20, BASE - 2), (xr(10) + 20, BASE - 2)], 4, BRONZE, kb, z=34, em=.7)
        for r in range(4, 11):
            c.rod((xr(r), BASE - 14, 34), (xr(r), BASE + 8, 34), 2.6, lerp_c(BRONZE, IVORY, .3), a=kb, em=.5)
        # the fulcrum: a bronze wedge whose tip holds the beam; it rides on the rail
        with c.at(0, rise, 0):
            tipy = BEAM_Y + BT / 2
            c.shape([["M", p, tipy], ["L", p + 86, BASE - 6], ["L", p - 86, BASE - 6], ["Z"]], BRONZE, d=120, bevel=6, z=20, mt="metal", a=kb)
            c.disc(p, BASE - 6, 12, MINT, d=10, z=40, a=kb, em=.9)
        th = tilt(t)
        with c.at(p, BEAM_Y + rise, 0, rot=th):
            # the beam: one long satin bar, the pivot notch lit
            c.box(490 - p, 0, 780, BT, (86, 78, 60), d=150, r=10, z=20, a=kb)
            c.wire([(xr(4) - p, -BT / 2 - 1), (xr(10) - p, -BT / 2 - 1)], 2.2, BRONZE, .6 * kb, z=22, em=.5)
            # the two places, lit as each rate is said (L2)
            for (at_, rx, col) in ((T["four2"], RD, SKY), (T["ten2"], RE, GOLD)):
                kp = ease_out(prog(t, at_ - .1, .3)) * (1 - ease_out(prog(t, T["l3"] + .6, .4)))
                if kp > 0:
                    c.frame(xr(rx) - p, -BT / 2 - 3 - BH / 2, BW + 14, BH + 8, col, lw=4, d=8, r=10, z=6, a=.9 * kp, em=.9 * (.5 + .5 * bump(t, at_, .9)))
            for s, j, k in blocks(t):
                col = SKY if s == "d" else GOLD
                bx = (xr(RD) if s == "d" else xr(RE)) - p
                by = -BT / 2 - 2 - BH / 2 - BP * j
                glow = 0.0
                if s == "e":
                    glow = max(bump(t, T["ten2"], .9) * 0, bump(t, T["eight5"], 1.0), bump(t, T["today"], 1.2),
                               bump(t, T["acct"], 1.2) if j < NB else 0)
                else:
                    glow = max(bump(t, T["two5"], 1.0), bump(t, T["debt6"], 1.2))
                block(c, bx, by, col, 1.0, k, t, glow)
        keys(c, t)

    def ghosts(c, t):                                    # L1: the same equity twice, book (2 blocks) and market (8)
        for (a0, n, gx) in ((GLB, NB, 330), (GLM, NM, 640)):
            kg = ease_out(prog(t, a0, .4)) * (1 - ease_out(prog(t, GLX, .4)))
            if kg <= 0:
                continue
            for j in range(n):
                kj = kg * ease_out(prog(t, a0 + .06 * j, .3))
                y = BASE - 14 - BH / 2 - BP * j + 60 * (1 - kj) + 120 * (1 - kg) * (t > GLX)
                c.box(gx, y, BW, BH, GOLD, d=110, r=10, mt="glass", a=.35 * kj, em=.25, z=10)
                c.frame(gx, y, BW + 6, BH + 4, GOLD, lw=2.5, d=6, r=10, z=14, a=.8 * kj, em=.5)

    def demo(c, t):                                      # L2: one block, a hundred million of capital, turning in the air
        kd = ease_out(prog(t, DEMO[0], .35)) * (1 - ease_out(prog(t, DEMO[1] - .3, .3)))
        if kd <= 0:
            return
        with c.at(490, BEAM_Y - 380 + 40 * (1 - kd), 120, turn=1.3 * (t - DEMO[0]), tilt=.25):
            c.box(0, 0, BW * 1.3, BH * 1.3, GOLD, d=140, r=12, mt="metal", a=kd, em=.2)

    def keys(c, t):                                      # the two answers: solid keys, neutral until the verdict
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, KEYS_OUT, .35))
        if a <= 0:
            return
        yb, ph = 372, 84
        ktr = ease_out(prog(t, T["trap"], .3))
        kok = ease_out(prog(t, T["ans"], .3))
        for i in range(2):
            cx = X + i * 380 + 165; cy = yb + ph / 2
            pul = 0 if t >= T["trap"] else bump(t, (T["q7"], T["q88"])[i], 1.0)
            fillc = lerp_c((44, 38, 22), CORAL, ktr * .35) if i == 0 else lerp_c((44, 38, 22), MINT, kok)
            edge = lerp_c(IVORY, CORAL, ktr) if i == 0 else lerp_c(IVORY, MINT, kok)
            c.box(cx, cy, 330, ph, fillc, d=52, r=34, z=-2, a=a, em=.12 * (kok if i else 0))
            c.frame(cx, cy, 330, ph, edge, lw=5 + 3 * pul, d=14, r=36, z=2, a=a, em=.3 + .5 * pul)
            if i == 0 and ktr > 0:
                c.wire([(cx - 100, cy), (cx - 100 + 200 * ktr, cy)], 4, CORAL, a, z=12, em=.6)
            if i == 1 and kok > .3:
                c.wire([(cx + 99, cy), (cx + 111, cy + 13), (cx + 133, cy - 14)], 4.5, INKD, a, z=8)

    # ---------------- flat text
    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, KEYS_OUT, .35))
        if a <= 0:
            return
        kok = t >= T["ans"]
        for i, lab in enumerate(("7.0%", "8.8%")):
            win = i == 1 and kok
            text(img, lab, "display", 62, INKD if win else IVORY, X + i * 380 + 165 - (18 if win else 0), 372 + 6, a, anchor="c",
                 shadow=None if win else "dark", t=t)

    def rail_labels(img, t):
        fade = 1 - ease_out(prog(t, T["cta"] - .2, .2))
        kb = ease_out(prog(t, BEAM_IN[1] - .1, .3)) * fade
        if kb <= 0:
            return
        kd = kb * max(ease_out(prog(t, T["four2"] - .1, .25)), 0)
        ke = kb * ease_out(prog(t, T["ten2"] - .1, .25))
        text(img, "4% debt", "display", 48, SKY, 130, 1398, kd, t=t)
        text(img, "10% equity", "display", 48, GOLD, 856, 1398, ke, anchor="r", t=t)
        # the pointer under the fulcrum: counts only with the fulcrum as it slides
        p = pivot(t)
        r = rate_at(p)
        text(img, f"{r:.1f}%", "display", 52, MINT, p, 1344, kb, anchor="c", t=t)

    def readout(img, t):
        fade = 1 - ease_out(prog(t, T["cta"] - .2, .2))
        v = shown(t)
        k7 = ease_out(prog(t, LEVEL7 - .05, .25)) * (1 - ease_out(prog(t, DROP[0], .2)))
        k88 = ease_out(prog(t, LEVEL88 - .05, .25))
        kx = ease_out(prog(t, DROP[1] - .2, .25)) * (1 - ease_out(prog(t, SLIDE[0] + .1, .2)))
        if v is not None:
            k = (k7 if v == BOOK else k88) * fade
            pk = 1 + .1 * max(bump(t, LEVEL7, .6), bump(t, LEVEL88, .6))
            text(img, "Balance point = WACC", "display", 50, SOFT, X, 566, k * (1 - ease_out(prog(t, T["l6"] - .2, .25))), t=t)
            text(img, f"{v:.1f}%", "display", int(104 * pk), CORAL if v == BOOK and t >= T["trap"] else (GOLD if v == BOOK else MINT),
                 X, 630 - 8 * (pk - 1), k, t=t)
        if kx > 0:
            text(img, "Out of balance", "display", 56, CORAL, X, 590, kx, t=t)
        # block counts beside the stacks, only on completed states
        d, e = counts(t)
        if t >= BEAM_IN[1] and t < T["cta"] - .2:
            th = tilt(t)
            kd = ease_out(prog(t, DEBT[1] - .1, .25)) * fade
            if d and kd > 0 and abs(th) < .002:
                text(img, f"${d * 100}M", "display", 48, SKY, 124, BEAM_Y - BT / 2 - d * BP - 84, kd, t=t)
            ke = ease_out(prog(t, EQB[1] - .1, .25)) * fade
            if e and ke > 0 and abs(th) < .002 and (e in (NB, NM)):
                lab = f"${e * 100}M"
                ex = xr(RE) - BW / 2 - 20 - (P88 - P7 if False else 0)
                text(img, lab, "display", 52, GOLD, ex, BEAM_Y - BT / 2 - min(e, 4) * BP + 4, ke, anchor="r", t=t)
        # L1 ghost labels
        kgb = ease_out(prog(t, GLB + .2, .3)) * (1 - ease_out(prog(t, GLX, .3)))
        kgm = ease_out(prog(t, GLM + .2, .3)) * (1 - ease_out(prog(t, GLX, .3)))
        if kgb > 0:
            text(img, "Book", "display", 56, IVORY, 330, BASE - 14 - NB * BP - 150, kgb, anchor="c", t=t)
            text(img, "$200M", "display", 64, IVORY, 330, BASE - 14 - NB * BP - 86, kgb, anchor="c", t=t)
        if kgm > 0:
            text(img, "Market", "display", 56, GOLD, 640, BASE - 14 - NM * BP - 150, kgm, anchor="c", t=t)
            text(img, "$800M", "display", 64, GOLD, 640, BASE - 14 - NM * BP - 86, kgm, anchor="c", t=t)
        kd = ease_out(prog(t, DEMO[0] + .2, .3)) * (1 - ease_out(prog(t, DEMO[1] - .3, .3)))
        if kd > 0:
            text(img, "= $100M", "display", 64, GOLD, 590, BEAM_Y - 380 - 34, kd, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW - 6))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=62):
            if a > 0:
                text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)

        def pick(opts, y, a, sz=62):
            cur = [o for o in opts if t >= o[0]]
            if cur:
                s0, s_, col = cur[-1]
                line(s_, col, y, a * ease_out(prog(t, s0, .18)), sz)
        if t < T["l2"] - .1:
            a = seg(HK, T["l2"])
            text(img, "HYPOTHETICAL COMPANY", "display", 50, (214, 196, 140), X, 240, a, t=t)
            pick([(HK, "Equity: book or market?", IVORY), (T["wacc1"] - .1, "What's the WACC?", IVORY)], 294, a, 64)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            pick([(T["l2"] - .1, "WACC = a weighted average", IVORY), (T["block2"] - .1, "1 block = $100M of capital", GOLD),
                  (T["debt2"] - .1, "Debt 4% after tax, equity 10%", IVORY)], 262, a)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            pick([(T["l3"] - .1, "Book values: $200M + $200M", IVORY), (LEVEL7 - .05, "(2 x 4% + 2 x 10%) / 4 = 7.0%", GOLD)], 262, a)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            pick([(T["l4"] - .1, "7.0%? That's the trap.", CORAL), (T["acct"] - .1, "Book: an accounting number", SOFT),
                  (T["market4"] - .1, "Market value of equity: $800M", GOLD)], 262, a)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            pick([(T["l5"] - .1, "Debt $200M, equity $800M", IVORY), (T["slides"] - .1, "Weights: 20% debt, 80% equity", IVORY),
                  (LEVEL88 - .05, "0.2 x 4% + 0.8 x 10% = 8.8%", MINT)], 262, a)
        elif t < T["cta"] - .1:
            a = seg(T["l6"], T["cta"])
            k1 = a * ease_out(prog(t, T["l6"] - .1, .2)) * (1 - ease_out(prog(t, T["debt6"] - .25, .15)))
            line("Shareholders require 10%", IVORY, 262, k1, 62)
            line("on today's value: $800M.", GOLD, 336, a * ease_out(prog(t, T["l6"] + .4, .2)) * (1 - ease_out(prog(t, T["debt6"] - .25, .15))), 62)
            kd = a * ease_out(prog(t, T["debt6"] - .1, .2))
            line("Debt: book value is fine", SKY, 262, kd, 62)
            line("when it trades near par.", SKY, 336, kd, 62)
            line("Weight by market value.", MINT, 410, a * ease_out(prog(t, T["weight"] - .1, .2)), 66)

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
        r1, r2 = "Book weights: 7.0% (wrong)", "Market weights: 8.8%"
        text(img, r1, "display", fit(r1, "display", 54, 650), IVORY, X + 356, 618, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 54, 650), INKD, X + 356, 738, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .6, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "Debt at book value,", "trading near par.")):
            text(img, q_, "display", fit(q_, "display", 50, TW), IVORY, X, 880 + 68 * i_, k4, t=t)

    SET = S3.Set(bg=(30, 26, 14), glow=BRONZE, floor=BASE + 28, floor_col=(20, 17, 9), cut=HK, glow_at=(490, 980, 1000), mirror=.22)

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        if t < T["cta"] - .1:
            img = SET.shot(lambda c: solids(c, t), t)
            readout(img, t)
            rail_labels(img, t)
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
                states=dict(beam=BEAM_IN, debt=DEBT, eqb=EQB, level7=LEVEL7, drop=DROP, slide=SLIDE, level88=LEVEL88))
    if audit:
        for i in range(int(HK * 4) + 1, int(total * 4)):
            t = i / 4
            draw(t)
            v = shown(t)
            if v is not None:
                d, e = counts(t)
                bal = (d * RD + e * RE) / (d + e)
                if abs(bal - v) > 1e-6 or abs(torque(t)) > 1e-6 or abs(rate_at(pivot(t)) - v) > 1e-6:
                    AUDIT.append((t, f"MODEL blocks {d}+{e} balance {bal:.2f} vs shown {v} torque {torque(t):.1f}", 0, 0, 0, 0, 0))
        bad = [b for b in AUDIT if b[1].startswith("MODEL") or b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=sorted(set(b[1:] for b in bad))[:40], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = list(HOOK.events())
    events += [(HK + .1, "glow", .4), (BEAM_IN[0], "slide", .3), (BEAM_IN[1], "settle", .35), (GLB, "light", .3), (GLM, "light", .3)]
    events += [(DEBT[0] + (DEBT[1] - DEBT[0] - .45) * j + .42, "clink", .3) for j in range(ND)]
    events += [(EQB[0] + (EQB[1] - EQB[0] - .45) * j + .42, "clink", .3) for j in range(NB)]
    events += [(LEVEL7, "light", .4), (T["trap"], "stamp", .4)]
    events += [(DROP[0] + (DROP[1] - DROP[0] - .45) * j / (NM - NB - 1) + .42, "clink", .28) for j in range(NM - NB)]
    events += [(DROP[1] - .2, "creak", .5), (SLIDE[0], "slide", .5), (LEVEL88, "settle", .4), (T["ans"], "light", .45),
               (T["weight"], "light", .35), (T["cta"], "settle", .35)]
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
