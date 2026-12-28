"""The takeover premium is measured from the unaffected price (28 Dec 2026 slot B, built 27 Dec 21:49 ET run; Gazette
constitution v1.0; pillar A, investment banking; an interview question complementary to slot A's deferred tax liability:
A teaches an accounting mechanism, B a deal-room number the viewer will be asked to quote).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Premium to the unaffected price: offer $30, the stock traded at $24 until a leak pushed it to $27. Measured from $27
   the premium is $3 / $27 = 11%; measured from the unaffected $24 it is $6 / $24 = 25%. The leaked price already holds
   part of the bid, so premiums are measured from the unaffected price. Binary numeric opening (11% or 25%), a
   deal-room definition candidates get wrong, a rule the viewer can repeat. Never used (topics.md: no unaffected-price
   line; the 1 Dec premium-vs-synergies and 6 Dec control-premium Reels are different ideas). 47.
2. Accretion / dilution P/E shortcut: used 18 Nov, inside 60 days. Rejected.
3. Interest tax shield (complements the DTL's tax theme): inside the 10 Nov WACC Reel's ground. Rejected.
4. Equity purchase price vs EV in a takeover (offer x shares + net debt): close to the 6 Dec EV after a share issue. 38.
5. Shares issued in an all-stock deal: overlaps the 4 Dec fixed exchange ratio. 35.
Pillar: slot B's last pillar was C (27 Dec NCI); A is allowed. Slot A on 28 Dec is C (DTL), so the day has two pillars.
Share reason: "what premium did they pay?" sounds trivial until a leak moves the price; the picture shows why the base
matters by counting how many copies of the gap fit into the base (nine vs four).
Creative distance (repetition register, last ten rows): no lines over time (DTL), tank, beam, window, tower, lid,
fraction, tiles inside an EV. Hero: a vertical PRICE COLUMN with a gold CALIPER whose lower jaw chooses the base; the
measured gap is copied and stacked into a second column until it reaches the base (9 x $3 = $27, then 4 x $6 = $24).
Palette: deep teal-ink with ivory (unaffected), teal (leak), gold (offer and gap). New end: a stacked quarter.

MODEL (hypothetical; locked): OFFER 30, UNAFFECTED 24, LEAKED 27. gap(b) = 30 - b; copies(b) = b / gap(b);
premium(b) = gap / b: b = 27 -> 3, 9, 11.1% (shown 11%); b = 24 -> 6, 4, 25%.
Labels change only on commits (a block landing, the jaw locking); the counter equals the landed blocks on every frame.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/premium.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (244, 242, 236), (172, 186, 190)
BG0, BG1 = (10, 44, 52), (3, 12, 16)                     # deep teal-ink: distinct from navy, graphite, olive, violet
SLATE, TEAL, GOLD, CORAL, LAV = (150, 170, 190), (64, 214, 196), (255, 196, 70), (255, 112, 96), (196, 170, 255)
INKD = (8, 14, 18)

OFFER, UNAFF, LEAKED = 30, 24, 27
gap = lambda b: OFFER - b
copies = lambda b: b // gap(b)
prem = lambda b: gap(b) / b
assert (gap(27), copies(27), round(100 * prem(27), 1)) == (3, 9, 11.1)
assert (gap(24), copies(24), prem(24)) == (6, 4, .25)

X, TW = 124, 736
VY0, PX = 1430, 25                                       # $0 at y 1430, 25 px per $1 ($30 at y 680)
vy = lambda v: VY0 - PX * v
PC0, PC1 = 128, 468                                      # price column
JX = 490                                                 # caliper spine
CC0, CC1 = 512, 852                                      # copies column
LX = 772                                                 # level labels and readout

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


def grad_fill(c, x0, y0, x1, y1, col, a=1.0, r=8):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .22), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(420, 1000, 40, 420, 1000, 820)
    g.add_color_stop_rgba(0, *rgba((40, 130, 130), .2)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for y in range(VY0, 200, -PX * 3):                     # faint $3 ruling, like a tape measure
        c.move_to(0, y); c.line_to(W, y); c.set_source_rgba(1, 1, 1, .022); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["premium"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["thirty"] = w("L1", "thirty"); T["tf1"] = w("L1", "twenty"); T["leak"] = w("L1", "leak"); T["ts1"] = w("L1", "twenty", 1)
    T["q11"] = w("L1", "eleven"); T["q25"] = w("L1", "twenty", 2)
    T["l2"] = L["L2"]["a"]; T["three0"] = w("L2", "three"); T["three1"] = w("L2", "three", 1); T["nine"] = w("L2", "nine")
    T["eleven"] = w("L2", "eleven")
    T["l3"] = L["L3"]["a"]; T["already"] = w("L3", "already"); T["bid"] = w("L3", "bid"); T["unaff"] = w("L3", "unaffected")
    T["l4"] = L["L4"]["a"]; T["six0"] = w("L4", "six"); T["six1"] = w("L4", "six", 1); T["four2"] = w("L4", "four", 2)
    T["quarter"] = w("L4", "quarter"); T["tw25"] = w("L4", "twenty", 2)
    T["l5"] = L["L5"]["a"]; T["offer5"] = w("L5", "offer"); T["unaff5"] = w("L5", "unaffected"); T["minus"] = w("L5", "minus")
    T["cta"] = L["L6"]["a"] - .15
    BG = background()

    # ---------------- the state model: the caliper's base b(t), and the copies that land in the second column
    SL0, SL1 = T["unaff"] - .15, T["unaff"] + .75                  # the jaw slides 27 -> 24
    LOCK1 = T["l2"] + .35                                          # the jaw locks on 27

    def base(t):
        if t < SL0:                                                # the caliper appears on L2, already on $27
            return float(LEAKED)
        if t < SL1:
            return lerp(LEAKED, UNAFF, eio((t - SL0) / (SL1 - SL0)))
        return float(UNAFF)

    def committed(t):
        """the base the frame may label: 27 or 24 once the jaw is locked, None while it moves"""
        if LOCK1 <= t < SL0:
            return LEAKED
        if t >= SL1:
            return UNAFF
        return None

    FL1, FL2 = .3, .45
    def drops(b, a0, a1, fl):
        n = copies(b)
        step = (a1 - a0) / max(1, n - 1)
        return [(a0 + i * step, a0 + i * step + fl, b, i) for i in range(n)]
    def seq(b, a0, end):
        """one copy at a time: each lands before the next one leaves (the counter can never lag the stack)"""
        n = copies(b)
        step = (end - a0) / n
        return [(a0 + i * step, a0 + i * step + .9 * step, b, i) for i in range(n)]
    D1 = seq(LEAKED, T["three0"] + .45, T["nine"] + .05)
    D2 = seq(UNAFF, T["six0"] + .45, T["four2"] + .1)
    for ph in (D1, D2):
        for p_, q_ in zip(ph, ph[1:]):
            assert p_[1] < q_[0], (p_, q_)
    assert D1[-1][1] <= T["nine"] + .06 and D2[-1][1] <= T["four2"] + .11, (D1[-1], T["nine"], D2[-1], T["four2"])
    assert D1[0][0] > LOCK1 and D2[0][0] > SL1
    OUT1 = (SL0 - .7, SL0 - .3)                                    # phase-1 copies stay through the trap note, then fade
    assert OUT1[1] < SL0
    RES1 = max(D1[-1][1], T["eleven"] - .05)                       # 11% commits
    RES2 = max(D2[-1][1], T["tw25"] - .05)                         # 25% commits (the quiz closes)

    def landed(t):
        """(base, number of copies landed) for the phase on screen"""
        if t >= D2[0][0]:
            return UNAFF, sum(1 for d in D2 if t >= d[1])
        if t < OUT1[0] and t >= D1[0][0]:
            return LEAKED, sum(1 for d in D1 if t >= d[1])
        return None, 0

    for d in D1 + D2:                                              # the counter equals the landed blocks at each landing
        b, n = landed(d[1])
        assert b == d[2] and n == d[3] + 1, (d, b, n)

    # ---------------- drawing
    def column(img, t, labels=True):
        s, c = surface()
        b = base(t)
        # the hook builds the column on the spoken words: $24, the leak to $27, the $30 offer, then the caliper
        k24 = 1.0                                                  # frame 0: the stock at $24
        k27 = ease_out(prog(t, T["leak"], T["ts1"] + .25 - T["leak"]))   # built on the spoken words
        koff = ease_out(prog(t, T["thirty"] - .15, .3))
        kjaw = ease_out(prog(t, T["l2"] - .05, .4))
        c.set_dash([10, 8]); rrect(c, PC0, vy(OFFER), PC1, vy(0), 6)
        c.set_source_rgba(1, 1, 1, .22 * (1 - k24)); c.set_line_width(3); c.stroke(); c.set_dash([])
        # the price column: unaffected (slate), leak (teal, hatched), and the empty run to the offer (dashed)
        if k24 > 0:
            grad_fill(c, PC0, vy(UNAFF * k24), PC1, vy(0), SLATE, r=6)
        top27 = UNAFF + 3 * k27
        kl = 0.0
        hl_leak = max(math.sin(math.pi * prog(t, T["leak"] - .1, 1.2)), math.sin(math.pi * prog(t, T["ts1"] - .1, 1.6)), math.sin(math.pi * prog(t, T["ts1"] + 1.3, 1.2)), math.sin(math.pi * prog(t, T["already"] - .1, 1.6)),
                      .9 * math.sin(math.pi * prog(t, T["bid"] - .2, 1.4)))
        if k27 > 0:
            grad_fill(c, PC0, vy(top27), PC1, vy(UNAFF) + 2, TEAL, a=(.85 + .15 * hl_leak) * (1 - .7 * kl), r=4)
        c.save(); c.rectangle(PC0, vy(top27), PC1 - PC0, PX * 3 * k27); c.clip()
        off = (t * 30) % 24
        for k in range(-8, 12):
            x0 = PC0 + k * 24 + off
            c.move_to(x0, vy(UNAFF)); c.line_to(x0 + PX * 3, vy(LEAKED))
            c.set_source_rgba(*rgba(INKD, .22)); c.set_line_width(5); c.stroke()
        c.restore()
        if hl_leak > 0 and k27 >= 1:
            rrect(c, PC0 - 6, vy(LEAKED) - 6, PC1 + 6, vy(UNAFF) + 6, 8)
            c.set_source_rgba(*rgba(TEAL, .9 * hl_leak)); c.set_line_width(5); c.stroke()
        c.set_dash([10, 8]); c.rectangle(PC0 + 2, vy(OFFER), PC1 - PC0 - 4, vy(LEAKED) - vy(OFFER))
        c.set_source_rgba(1, 1, 1, .35 * koff); c.set_line_width(3); c.stroke(); c.set_dash([])
        # the measured gap on the price column (gold, from the jaw to the offer)
        kg = .3 + .25 * (committed(t) is not None) + .4 * max(math.sin(math.pi * prog(t, T["three0"] - .1, 1.1)), math.sin(math.pi * prog(t, T["six0"] - .1, 1.1)))
        # the base: an ivory bracket from $0 up to the jaw, grown on "start at 27" and kept while the copies count
        cb_ = committed(t)
        kb = 0
        if cb_ == LEAKED:
            kb = ease_out(prog(t, LOCK1 - .1, 1.2)) * (1 - prog(t, OUT1[0], .4))
        elif cb_ == UNAFF:
            kb = ease_out(prog(t, SL1, 1.0)) * (1 - prog(t, T["cta"] - .4, .3))
        rrect(c, PC0 + 3, vy(OFFER), PC1 - 3, vy(b), 4); c.set_source_rgba(*rgba(GOLD, kg * kjaw)); c.fill()
        # L4: the $6 gap is the leak's $3 plus $3 more; a divider pulses at $27
        kd = math.sin(math.pi * prog(t, T["six0"] - .2, T["six1"] - T["six0"]))
        if kd > 0 and committed(t) == UNAFF:
            c.move_to(PC0 - 10, vy(LEAKED)); c.line_to(JX, vy(LEAKED))
            c.set_source_rgba(*rgba(TEAL, kd)); c.set_line_width(6); c.stroke()
        # the dashed unaffected line, across both columns
        c.set_dash([16, 10]); c.move_to(PC0 - 20, vy(UNAFF)); c.line_to(CC1 + 14, vy(UNAFF))
        hu = math.sin(math.pi * prog(t, T["unaff"] - .1, 1.4)) + math.sin(math.pi * prog(t, T["tf1"] - .1, 1.0)) + math.sin(math.pi * prog(t, T["unaff5"] - .1, 1.2))
        c.set_source_rgba(*rgba(IVORY, (.45 + .5 * min(1, hu)) * k24)); c.set_line_width(3 + 3 * min(1, hu)); c.stroke(); c.set_dash([])
        # the offer cap
        ho = max(math.sin(math.pi * prog(t, T["thirty"] - .1, 1.0)), math.sin(math.pi * prog(t, T["offer5"] - .1, 1.0)))
        yo = vy(OFFER) - 120 * (1 - koff) + 10 * math.sin(math.pi * prog(t, T["thirty"] + .15, .25))
        c.move_to(PC0 - 20, yo); c.line_to(CC1 + 14, yo)
        c.set_source_rgba(*rgba(GOLD, koff)); c.set_line_width(7 + 5 * ho); c.stroke()
        # the caliper: spine, two jaws (top on the offer, bottom on the base)
        moving = committed(t) is None
        c.move_to(JX, vy(OFFER) - 14); c.line_to(JX, vy(b) + 14)
        c.set_source_rgba(*rgba(GOLD, kjaw)); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        for yv in (OFFER, b):
            c.move_to(PC0 - 4, vy(yv)); c.line_to(JX, vy(yv))
            c.set_source_rgba(*rgba(GOLD, kjaw)); c.set_line_width(8); c.stroke()
            c.move_to(PC0 - 4, vy(yv) - 12); c.line_to(PC0 - 4, vy(yv) + 12); c.set_line_width(8); c.stroke()
        if moving and t < T["l2"]:
            pq = .5 + .5 * math.sin(2 * math.pi * t / .9)
            c.arc(JX, vy(b), 14 + 8 * pq, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .6 * kjaw)); c.set_line_width(4); c.stroke()
        # L3: the leak's $3 slab lifts out and slides right, under the note that names it
        if kl > 0:
            dx = (CC0 - PC0) * kl
            grad_fill(c, PC0 + dx, vy(LEAKED) - 10 * kl, PC1 + dx, vy(UNAFF) - 10 * kl, TEAL, a=kl, r=6)
            rrect(c, PC0 + dx - 4, vy(LEAKED) - 10 * kl - 4, PC1 + dx + 4, vy(UNAFF) - 10 * kl + 4, 8)
            c.set_source_rgba(*rgba(IVORY, .8 * kl)); c.set_line_width(4); c.stroke()
        # the copies column: an empty dashed slot from $0 to the base while copies are counted
        bc, n = landed(t)
        kslot = 0
        if bc is not None:
            ph = D1 if bc == LEAKED else D2
            kslot = ease_out(prog(t, ph[0][0] - .4, .3))
            if bc == LEAKED:
                kslot *= 1 - prog(t, OUT1[0], OUT1[1] - OUT1[0])
        if kslot > 0:
            c.set_dash([10, 8]); rrect(c, CC0, vy(bc), CC1, vy(0), 6)
            c.set_source_rgba(*rgba(IVORY, .4 * kslot)); c.set_line_width(3); c.stroke(); c.set_dash([])
        blocks = []
        if bc is not None:
            ph = D1 if bc == LEAKED else D2
            g_ = gap(bc)
            fade = 1 - (prog(t, OUT1[0], OUT1[1] - OUT1[0]) if bc == LEAKED else 0)
            final = (bc == LEAKED and t >= RES1) or (bc == UNAFF and t >= RES2)
            for a_, b_, _, i in ph:
                dst = (CC0 + 3, vy(g_ * (i + 1)) + 2, CC1 - 3, vy(g_ * i) - 2)
                if t >= b_:
                    r_ = dst
                    kk = 1.0
                    inflight = False
                elif t >= a_:
                    inflight = True
                    kk = eio((t - a_) / (b_ - a_))
                    src = (PC0 + 3, vy(OFFER) + 2, PC1 - 3, vy(bc) - 2)
                    kx = ease_out(min(1, kk * 1.7))                    # out sideways first, then down onto the stack
                    ky = eio(max(0, (kk - .25) / .75))
                    r_ = [lerp(src[q], dst[q], kx if q in (0, 2) else ky) for q in range(4)]
                    lift = -12 * math.sin(math.pi * kk) - 16 * kk                  # in flight: visibly above its slot until the landing frame
                    r_[1] += lift; r_[3] += lift
                else:
                    continue
                col = GOLD
                grad_fill(c, *r_, col, a=fade * (.6 if inflight else 1), r=6)   # translucent until it lands
                if bc == UNAFF and T["l5"] <= t < T["cta"] - .1:
                    gl = 0
                    if gl > 0:
                        rrect(c, r_[0] - 5, r_[1] - 5, r_[2] + 5, r_[3] + 5, 9); c.set_source_rgba(*rgba(IVORY, .9 * gl)); c.set_line_width(5); c.stroke()
                if final and fade > 0:
                    rrect(c, r_[0], r_[1], r_[2], r_[3], 6); c.set_source_rgba(*rgba(INKD, .7 * fade)); c.set_line_width(3); c.stroke()
                blocks.append((r_, fade * (.6 if inflight else 1), g_, bc == LEAKED and i == copies(bc) - 1 and t >= RES1))
        k5 = ease_out(prog(t, T["unaff5"] + .3, .45)) * (1 - prog(t, T["cta"] - .4, .3))
        if k5 > 0:
            r5 = (CC0 + 3 - (CC0 - PC0) * (1 - k5), vy(OFFER) + 2, CC1 - 3 - (CC0 - PC0) * (1 - k5), vy(UNAFF) - 2)
            grad_fill(c, *r5, GOLD, a=k5, r=6)
            gp5 = .5 + .5 * math.sin(2 * math.pi * (t - T["minus"]) / .8) if t > T["minus"] else 0
            rrect(c, r5[0] - 5, r5[1] - 5, r5[2] + 5, r5[3] + 5, 9); c.set_source_rgba(*rgba(IVORY, (.5 + .5 * gp5) * k5)); c.set_line_width(5); c.stroke()
        km = ease_out(prog(t, T["minus"] - .05, .4)) * (1 - prog(t, T["cta"] - .4, .3))
        if km > 0:
            for x0_, x1_ in ((PC0 - 2, PC1 + 2), (CC0 - 2, CC1 + 2)):
                c.rectangle(x0_, vy(UNAFF), x1_ - x0_, vy(0) - vy(UNAFF) + 2); c.set_source_rgba(*rgba(INKD, .6 * km)); c.fill()
            gp = .5 + .5 * math.sin(2 * math.pi * (t - T["minus"]) / .8)
            rrect(c, PC0 - 4, vy(OFFER) - 4, PC1 + 4, vy(UNAFF) + 4, 8); c.set_source_rgba(*rgba(GOLD, (.6 + .4 * gp) * km)); c.set_line_width(6 + 6 * gp); c.stroke()
            rrect(c, PC0 + 3, vy(OFFER) + 3, PC1 - 3, vy(UNAFF) - 3, 4); c.set_source_rgba(*rgba(GOLD, .35 * gp * km)); c.fill()
        if t < T["l2"] + .3:
            hs = math.sin(math.pi * prog(t, T["tf1"] - .1, 1.0))
            if hs > 0:
                rrect(c, PC0 - 6, vy(UNAFF) - 6, PC1 + 6, vy(0) + 6, 10); c.set_source_rgba(*rgba(IVORY, .9 * hs)); c.set_line_width(6); c.stroke()
            ko = 1 - prog(t, T["l2"] - .1, .35)
            for xb, val, col, kk_ in ((CC0 + 16, LEAKED, TEAL, T["q11"]), (CC0 + 52, UNAFF, IVORY, T["q25"])):
                kq = ease_out(prog(t, kk_ - .15, .45)) * ko
                if kq <= 0:
                    continue
                ytop = lerp(vy(0), vy(val), kq)
                c.set_dash([12, 8]); c.move_to(xb, vy(0)); c.line_to(xb, ytop)
                c.set_source_rgba(*rgba(col, .95 * ko)); c.set_line_width(6); c.stroke(); c.set_dash([])
                for yy in (vy(0), ytop):
                    c.move_to(xb - 12, yy); c.line_to(xb + 12, yy); c.stroke()
        kg6 = ease_out(prog(t, T["bid"] - .2, .4)) * (1 - prog(t, SL0, .3))
        if kg6 > 0:
            gp6 = .5 + .5 * math.sin(2 * math.pi * (t - T["bid"]) / .9)
            c.set_dash([14, 9]); rrect(c, PC0 - 10, vy(OFFER) - 10, PC1 + 10, vy(UNAFF) + 10, 12)
            c.set_source_rgba(*rgba(GOLD, (.5 + .5 * gp6) * kg6)); c.set_line_width(6); c.stroke(); c.set_dash([])
        img[:] = over(img, s)
        if not labels:
            return
        if t < T["l2"] + .3:
            ko = 1 - prog(t, T["l2"] - .1, .35)
            for yl, s_, col, kk_ in ((vy(19), "from $27?", TEAL, T["q11"]), (vy(9), "from $24?", IVORY, T["q25"])):
                kq = ease_out(prog(t, kk_ + .2, .3)) * ko
                text(img, s_, "display", 54, col, CC0 + 80, yl, kq, t=t)
            kqm = ease_out(prog(t, T["thirty"] + .2, .3)) * (1 - prog(t, LOCK1 - .15, .15))
            pq = 1 + .12 * math.sin(2 * math.pi * t / 1.0)
            text(img, "+$?", "display", int(50 * pq), GOLD, (PC0 + PC1) / 2, (vy(OFFER) + vy(LEAKED)) / 2 - 24, kqm, anchor="c", t=t)
        # labels on the blocks (only where they fit)
        for (x0, y0, x1, y1), a, g_, top11 in blocks:
            if a > .4 and (y1 - y0) >= 60:
                k11 = ease_out(prog(t, RES1, .2)) if top11 else 0
                text(img, f"${g_}", "display", 50, INKD, (x0 + x1) / 2, (y0 + y1) / 2 - 23, a * (1 - k11), anchor="c", shadow=None, t=t)
                if k11 > 0:
                    text(img, "= 11.1%", "display", 46, INKD, (x0 + x1) / 2, (y0 + y1) / 2 - 22, a * k11, anchor="c", shadow=None, t=t)
        # the measured gap's label, inside the gold region of the price column, once the jaw is locked
        cb = committed(t)
        if cb is not None:
            ka = ease_out(prog(t, LOCK1 if cb == LEAKED else SL1, .3))
            if any(a_ - .05 <= t < b_ + .1 for a_, b_, _, _ in D1 + D2):
                ka = 0                                             # a copy is leaving the gap: no label under it
            if cb == UNAFF and T["six0"] - .2 <= t < T["six1"] - .2:
                ka = 0                                             # the divider beat labels the two halves instead
            text(img, f"+${gap(cb)}", "display", 52, INKD, (PC0 + PC1) / 2, (vy(OFFER) + vy(cb)) / 2 - 26, ka, anchor="c", shadow=None, t=t)
        # level labels
        sw = T["unaff"] - .1
        cx_ = (PC0 + PC1) / 2
        kd = math.sin(math.pi * prog(t, T["six0"] - .2, T["six1"] - T["six0"]))
        text(img, "$30 offer", "display", 52, GOLD, cx_, vy(OFFER) - 66, ease_out(prog(t, T["thirty"], .25)), anchor="c", t=t)
        k27l = ease_out(prog(t, T["ts1"] + .1, .3)) * (1 - prog(t, SL0, .3))
        text(img, "$27 leaked", "display", 50, INKD, cx_, vy(LEAKED) + 12, k27l, anchor="c", shadow=None, t=t)
        text(img, "$24", "display", 68, INKD, cx_, vy(UNAFF) + 22, 1.0, anchor="c", shadow=None, t=t)
        text(img, "before leak", "display", 52, INKD, cx_, vy(UNAFF) + 100, (1 - prog(t, sw, .15)), anchor="c", shadow=None, t=t)
        text(img, "unaffected", "display", 52, INKD, cx_, vy(UNAFF) + 100, ease_out(prog(t, sw + .15, .25)), anchor="c", shadow=None, t=t)
        k5 = ease_out(prog(t, T["unaff5"] + .3, .45)) * (1 - prog(t, T["cta"] - .4, .3))
        if k5 > 0:
            yc5 = (vy(OFFER) + vy(UNAFF)) / 2
            km_ = ease_out(prog(t, T["minus"], .3))
            text(img, "$6", "display", 50, INKD, (CC0 + CC1) / 2 - (CC0 - PC0) * (1 - k5), yc5 - 26, k5 * (1 - prog(t, T["minus"] - .2, .15)), anchor="c", shadow=None, t=t)
            text(img, "= 25%", "display", 52, INKD, (CC0 + CC1) / 2, yc5 - 27, k5 * km_, anchor="c", shadow=None, t=t)
        # the live count beside the stack's top
        bc_, n_ = landed(t)
        if bc_ is not None and n_ > 0:
            fd = 1 - (prog(t, OUT1[0], OUT1[1] - OUT1[0]) if bc_ == LEAKED else 0)
            fd *= 1 - prog(t, T["l5"] - .7, .3)
            last = max(d[1] for d in (D1 if bc_ == LEAKED else D2) if d[1] <= t)
            pop = 1 + .15 * math.sin(math.pi * prog(t, last, .3))
            pass
        if kd > 0 and committed(t) == UNAFF:
            text(img, "+$3", "display", 50, INKD, (PC0 + PC1) / 2, (vy(OFFER) + vy(LEAKED)) / 2 - 26, kd, anchor="c", shadow=None, t=t)
            text(img, "+$3", "display", 50, INKD, (PC0 + PC1) / 2, (vy(LEAKED) + vy(UNAFF)) / 2 - 26, kd, anchor="c", shadow=None, t=t)

    def readout(img, t):
        bc, n = landed(t)
        if bc is None:
            return
        g_ = gap(bc)
        ph = D1 if bc == LEAKED else D2
        res = RES1 if bc == LEAKED else RES2
        fade = 1 - (prog(t, OUT1[0], OUT1[1] - OUT1[0]) if bc == LEAKED else 0)
        fade *= 1 - prog(t, T["cta"] - .4, .3)
        if n == 0 or fade <= 0:
            return
        last = max(d[1] for d in ph if d[1] <= t)
        pop = 1 + .08 * math.sin(math.pi * prog(t, last, .3))
        trap = ease_out(prog(t, T["already"] - .1, .3)) if bc == LEAKED else 0
        dim = 1 - .45 * trap
        text(img, f"${g_} x {n}", "display", int(62 * pop), GOLD, LX, 880, fade * dim, t=t)
        text(img, f"= ${g_ * n}", "display", 62, IVORY if n < copies(bc) else (TEAL if bc == LEAKED else IVORY), LX, 956, fade * dim, t=t)
        kr = ease_out(prog(t, res, .3)) * fade
        if kr > 0:
            frac = f"1/{copies(bc)} of ${bc}"
            text(img, frac, "display", 44, GREY, LX, 1046, kr * dim, t=t)
            pct = "11.1%" if bc == LEAKED else "25%"
            sc = 1 + .1 * math.sin(math.pi * prog(t, res, .4))
            wp = text(img, pct, "display", int(min(88, fit(pct, "display", 88, 860 - LX - 30)) * sc), GOLD if bc == UNAFF else TEAL, LX, 1104, kr * dim, t=t)
            tag = "base: $27" if bc == LEAKED else "base: $24"
            text(img, tag, "headline", max(36, min(40, fit(tag, "headline", 40, 860 - LX))), GREY, LX, 1222, kr * dim, t=t)
            if trap > 0:
                s2, c2 = surface()
                c2.move_to(LX - 6, 1150); c2.line_to(LX - 6 + (wp + 12) * trap, 1150)
                c2.set_source_rgba(*rgba(CORAL, fade)); c2.set_line_width(7); c2.stroke()
                img[:] = over(img, s2)
                text(img, "base includes", "display", fit("base includes", "display", 42, 860 - LX), CORAL, LX, 1290, trap * fade, t=t)
                text(img, "the leak", "display", 42, CORAL, LX, 1342, trap * fade, t=t)

    def diary(img, t):
        """the hook's story in order, on the spoken words: trades at $24, the leak to $27, the $30 offer"""
        a = 1 - prog(t, T["l2"] - .2, .4)
        if a <= 0:
            return
        rows = [(T["tf1"], "Trades at $24", IVORY), (T["ts1"], "Leak: $27", TEAL), (T["thirty"], "Offer: $30", GOLD)]
        s, c = surface()
        for i, (k_, lab, col) in enumerate(rows):
            ki = ease_out(prog(t, k_ - .15, .35))
            y = 960 + i * 120
            if i:
                c.move_to(LX + 16, y - 120 + 46); c.line_to(LX + 16, lerp(y - 120 + 46, y + 2, ki))
                c.set_source_rgba(*rgba(GREY, .6 * a)); c.set_line_width(4); c.stroke()
            if ki > 0:
                c.arc(LX + 16, y + 26, 12 + 6 * math.sin(math.pi * prog(t, k_ - .15, .5)), 0, 2 * math.pi)
                c.set_source_rgba(*rgba(col, a * ki)); c.fill()
        img[:] = over(img, s)
        for i, (k_, lab, col) in enumerate(rows):
            ki = ease_out(prog(t, k_ - .15, .35))
            text(img, lab, "display", min(50, fit(lab, "display", 50, 860 - LX - 48)), col, LX + 48 - 30 * (1 - ki), 960 + i * 120, a * ki, t=t)

    def leak_note(img, t):
        """L3: the leak's $3 is the bid showing early, pointed at the teal band"""
        a = ease_out(prog(t, T["already"] - .1, .35)) * (1 - prog(t, SL0 - .1, .3))
        if a <= 0:
            return
        s, c = surface()
        y0 = (vy(LEAKED) + vy(UNAFF)) / 2
        sx, sy = (CC0 + CC1) / 2, vy(UNAFF) + 4
        c.move_to(sx, sy); c.curve_to(sx, sy + 90, LX - 50, 960, LX - 12, 985)
        c.set_source_rgba(*rgba(TEAL, .9 * a)); c.set_line_width(5); c.stroke()
        c.arc(sx, sy, 8, 0, 2 * math.pi); c.fill()
        img[:] = over(img, s)
        for i, s_ in enumerate(("That $3 jump:", "the market", "pricing in a bid")):
            ki = a * ease_out(prog(t, T["already"] + .25 * i, .35))
            text(img, s_, "display", min(52, fit(s_, "display", 52, 860 - LX)), TEAL if i else IVORY, LX, 960 + i * 74, ki, t=t)

    def pills(img, t):
        a = 1.0 * (1 - prog(t, T["l5"] - .2, .4))
        if a <= 0:
            return
        res = t >= RES2
        kres = ease_out(prog(t, RES2, .3))
        yb, ph = 498, 80
        for i, lab in enumerate(("11%", "25%")):
            x0 = X + i * 380
            ST = T["already"] - .1

            kk = T["q11"] if i == 0 else T["q25"]
            pul = 0 if (res or t >= T["l2"]) else max(0, math.sin(math.pi * min(1, prog(t, kk - .1, .8))))
            win = res and i == 1
            s, c = surface()
            rrect(c, x0, yb, x0 + 352, yb + ph, 38)
            c.set_source_rgba(*rgba(GOLD if win else (36, 70, 78), .96 * a)); c.fill_preserve()
            c.set_source_rgba(*rgba(TEAL if i == 0 else GOLD, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if i == 0 and t >= ST:                                 # 11% is the premium to the leaked price: tagged, dimmed
                rrect(c, x0, yb, x0 + 352, yb + ph, 38)
                c.set_source_rgba(*rgba(GREY, .9 * ease_out(prog(t, ST, .3)) * a)); c.set_line_width(5); c.stroke()
            if win:
                cx, cy = x0 + 296, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            if i == 0:
                kt = ease_out(prog(t, ST, .3))
                text(img, "11%", "display", 56, IVORY, x0 + 176, yb + 9, a * (1 - kt), anchor="c", shadow=None, t=t)
                text(img, "11% vs $27", "display", 48, GREY, x0 + 176, yb + 16, a * kt * (1 - .35 * kres), anchor="c", shadow=None, t=t)
            else:
                text(img, lab, "display", 56, INKD if win else IVORY, x0 + 176, yb + 9, a, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))
        ap = lambda k_: ease_out(prog(t, k_ - .1, .25))
        def line(s_, col, y, a, sz=80):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "INTERVIEW Q  |  HYPOTHETICAL", "headline", 44, GOLD, X, 244, a, t=t)
            line("What premium is", IVORY, 300, a)
            line("a $30 offer?", GOLD, 390, a)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("From the leaked $27:", IVORY, 300, a)
            bc_, n_ = landed(t)
            if t >= RES1:
                line("$3 / $27 = 11.1%", TEAL, 390, a * ease_out(prog(t, RES1, .25)))
            elif n_ > 0:
                line(f"$3 x {n_} = ${3 * n_}", GOLD, 390, a)
            else:
                line("the offer is +$3", GOLD, 390, a * ap(T["three0"]))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            if t < T["unaff"] - .1:
                line("$27 already holds", IVORY, 300, a)
                line("part of the bid", TEAL, 390, a)
            else:
                b_ = ease_out(prog(t, T["unaff"] - .1, .25))
                line("Measure from the", IVORY, 300, a * b_)
                line("unaffected $24", GOLD, 390, a * b_)
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("Now from $24:", IVORY, 300, a)
            bc_, n_ = landed(t)
            if t >= RES2:
                line("$6 / $24 = 25%", GOLD, 390, a * ease_out(prog(t, RES2, .25)))
            elif n_ > 0:
                line(f"$6 x {n_} = ${6 * n_}", GOLD, 390, a)
            else:
                line("+$6: $3 leak + $3 more", TEAL, 390, a * ap(T["six0"]))
        elif t < T["cta"] - .1:
            a = seg(T["l5"], T["cta"])
            if t < T["unaff5"] + .4:
                line("Premium =", IVORY, 300, a)
                line("(offer / unaffected) - 1", GOLD, 390, a)
            else:
                b_ = ease_out(prog(t, T["unaff5"] + .4, .25))
                line("$30 / $24 = 1.25", IVORY, 300, a * b_)
                line("1.25 - 1 = 25%", GOLD, 390, a * ease_out(prog(t, T["minus"], .3)))

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        text(img, "Premium = (offer /", "display", 60, TEAL, X, 560, k2, t=t)
        text(img, "unaffected price) - 1", "display", 60, TEAL, X, 632, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .5, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .8, .25))
        s3, c3 = surface()
        for j, (col, fill) in enumerate(((GREY, False), (GOLD, True))):
            y0 = 760 + j * 120
            rrect(c3, X, y0, X + 736, y0 + 96, 48)
            if fill:
                c3.set_source_rgba(*rgba(GOLD, .95 * k3b)); c3.fill()
            else:
                c3.set_source_rgba(*rgba(GREY, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        text(img, "11%: from the leaked $27", "display", fit("11%: from the leaked $27", "display", 50, 680), IVORY, X + 368, 783, k3, anchor="c", t=t)
        text(img, "25%: from the unaffected $24", "display", fit("25%: from the unaffected $24", "display", 50, 680), INKD, X + 368, 903, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        text(img, "Hypothetical prices.", "headline", 44, IVORY, X, 1030, k4, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.5, .55, .3], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            column(img, t)
            pills(img, t)
            header(img, t)
        else:
            sub = base_img.copy()
            column(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, lock1=round(LOCK1, 2), slide=(round(SL0, 2), round(SL1, 2)),
                d1=[round(d[1], 2) for d in D1], d2=[round(d[1], 2) for d in D2], res=(round(RES1, 2), round(RES2, 2)))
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

    events = [(0.0, "glow", .5), (T["q11"], "type", .3), (T["q25"], "type", .3), (T["leak"], "slide", .3)]
    events += [(LOCK1, "lock", .35)] + [(d[1], "clink", .22) for d in D1] + [(RES1, "stamp", .4)]
    events += [(OUT1[0], "dissolve", .4), (SL1, "lock", .4)] + [(d[1], "clink", .3) for d in D2] + [(RES2, "stamp", .5)]
    events += [(T["l5"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (RES2 - .9, RES2 - .2))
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
