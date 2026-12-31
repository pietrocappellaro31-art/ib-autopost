"""Playbook #2: "If I wanted cash from your company, I'd sell the floor under your feet." (a sale and leaseback)

Share reason: a viewer sends this to a friend who thinks selling the building can't change what the company is worth.

Worked numbers (simplified example, round figures, before tax and fees):
  EBITDA 20 a year in a building the company owns. Buyers pay 6x EBITDA: 6 x 20 = 120, building included.
  The building is sold alone for 50 and rented back at 5 a year: 50 / 5 = 10x the rent (a 10% rental yield).
  EBITDA after rent 20 - 5 = 15. 6 x 15 = 90. Plus the 50 of cash = 140. 140 - 120 = +20.
  Why: each 5 of rent was worth 6 x 5 = 30 inside the company and 10 x 5 = 50 as a building. 50 - 30 = 20.
  The catch, said and in the caption: the rent is fixed, and a careful buyer counts the lease as debt (5 x 10 = 50), which
  takes the gain away. Hence "on paper". Rent sits inside EBITDA here (US GAAP operating lease); under IFRS 16 it does not.
"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from playbook.engine import *
from playbook import engine as E

SLUG = "playbook-leaseback"
LINES = [
    ("If I wanted cash from your company, I'd sell the floor under your feet.", None),
    ("You earn $20 million. Buyers pay six times that. $120 million.",
     "You earn twenty million dollars. Buyers pay six times that. One hundred twenty million dollars."),
    ("But you own the building. I sell it for $50 million.",
     "But you own the building. I sell it for fifty million dollars."),
    ("You don't move. You start paying rent. $5 million a year.",
     "You don't move. You start paying rent. Five million dollars a year."),
    ("So you earn fifteen. Times six, that's ninety.", None),
    ("Plus the fifty in cash, that's $140 million.",
     "Plus the fifty in cash, that's one hundred forty million dollars."),
    ("Twenty million more, on paper, and nothing in the shop changed.", None),
    ("Why? The building sold for ten times its rent. Your company, only six.", None),
    ("But rent comes due in the bad years too.", None),
    ("That's a sale and leaseback. When a company sells its building, ask one thing. What's the rent?", None),
    ("Follow for the finance moves interviewers ask about.", None),
]
CAPTION_SPOKEN = {"$120": 3, "$140": 3, "million.": 2, "million": 2}
KEY = {"cash", "floor", "six", "sell", "rent", "fifteen", "ninety", "$140", "more", "paper", "ten", "bad", "sale", "leaseback", "follow", "$50"}
MUSIC = dict(id="apalonbeats-finance-money-trading-investment-597", start=74.0)
PAUSE = {0: .22, 7: .20, 9: .28}

EBITDA0, RENT, MULT, SALE = 20, 5, 6, 50                       # the whole Reel reads from these four numbers
EBITDA1 = EBITDA0 - RENT
V0, V1 = MULT * EBITDA0, MULT * EBITDA1
assert (V0, V1, V1 + SALE, SALE // RENT) == (120, 90, 140, 10)
M = lambda v: f"${v}M"


def shop_inside(c, x, w, h, t, founder="happy", look=0, cust=True, seed=2):
    """What the company really is: people, a counter, goods. Base centre x, GY."""
    box(c, x - w / 2, GY - h, w, h, 6, "#17171E", G4, 3)
    for r in range(2):                                         # shelves with goods
        y = GY - h * (.62 + .22 * r)
        box(c, x - w * .44, y, w * .88, 9, 3, G4)
        for i in range(9):
            hh = h * (.07 + .05 * ((i * 5 + r * 3) % 3) / 2)
            box(c, x - w * .42 + i * w * .096, y - hh, w * .06, hh, 4, (G3, G4, G5)[(i + r) % 3], LINE, 2)
    if cust:
        person(c, "c1", x - w * .33, GY, h * .70, t, "present_r", "happy", look=1, seed=5)
        person(c, "c2", x - w * .15, GY, h * .67, t, "hold", "happy", look=1, seed=6)
    person(c, "you", x + w * .22, GY, h * .76, t, "present_l", founder, look=look, seed=seed)
    box(c, x + w * .02, GY - h * .27, w * .42, h * .27, 6, G2, LINE, 4)
    box(c, x - w * .01, GY - h * .30, w * .48, h * .045, 5, G4, LINE, 3)


# ---------------------------------------------------------------- what happens on each set
def build(T, S, amp):
    t_cash0, t_sell0, t_floor, t_feet = T(0, "cash"), T(0, "sell"), T(0, "floor"), T(0, "feet.")
    t_20, t_buy, t_six, t_120 = T(1, "$20"), T(1, "Buyers"), T(1, "six"), T(1, "$120")
    t_own, t_bld, t_sell, t_50 = T(2, "own"), T(2, "building."), T(2, "sell"), T(2, "$50")
    t_move, t_start, t_rent, t_5 = T(3, "move."), T(3, "start"), T(3, "rent."), T(3, "$5")
    t_15, t_x6, t_90 = T(4, "fifteen."), T(4, "Times"), T(4, "ninety.")
    t_fif, t_cash, t_140 = T(5, "fifty"), T(5, "cash,"), T(5, "$140")
    t_more, t_pap, t_noth, t_shop, t_chg = T(6, "more,"), T(6, "paper,"), T(6, "nothing"), T(6, "shop"), T(6, "changed.")
    t_why, t_blg7, t_ten, t_co, t_six7 = T(7, "Why?"), T(7, "building"), T(7, "ten"), T(7, "company,"), T(7, "six.")
    t_r8, t_due, t_bad = T(8, "rent"), T(8, "due"), T(8, "bad")
    t_sale, t_lb, t_when, t_sells, t_ask, t_what, t_r9 = T(9, "sale"), T(9, "leaseback."), T(9, "When"), T(9, "sells"), T(9, "ask"), T(9, "What's"), T(9, "rent?")
    t_fol, t_fin = T(10, "Follow"), T(10, "finance")
    talk = lambda t: amp(t)
    YANK, FALL = t_floor - .12, t_feet - .06
    DROPS = t_140 - .05                                        # the cash lands on the scale: 90 becomes 140

    def s0(c, t):                                              # the floor goes
        panels(c); radial(c, 610, 760, 640, "#4A4A5E", .40)
        for r in range(2):
            box(c, 500, 560 + r * 170, 520, 10, 3, G4)
            for i in range(7):
                hh = 46 + 22 * ((i * 5 + r) % 3)
                box(c, 520 + i * 70, 560 + r * 170 - hh, 44, hh, 5, (G3, G2, G4)[(i + r) % 3], G4, 3)
        q = eo(pr(t, YANK, .30)); top = 1090
        for X in (400, 860):                                   # the posts stay, the floor does not
            box(c, X - 13, top + 50, 26, GY - top - 50, 4, G2, LINE, 4)
            box(c, X - 40, GY - 14, 80, 14, 4, G3, LINE, 3)
        f = pr(t, FALL, .20) ** 2
        fy = mix(top, GY, f) + (7 * math.sin(t * 34) if YANK + .1 < t < FALL else 0)
        hang = YANK + .06 < t < FALL + .2
        person(c, "you", 630, fy, 470, t, keys(t, [(0, POSE["hips"]), (t_cash0 + .3, ((-.13, -.80), (.14, -.44))), (t_sell0, POSE["present_l"]), (YANK + .1, POSE["up"])], .14),
               step(t, [(0, "happy"), (t_cash0 + .3, "shock"), (t_sell0, "flat"), (YANK + .06, "shock")]), look=-1, seed=2, walk=t * 1500 if hang else None)
        if t > FALL + .18:                                     # dust where the founder lands
            for i in range(8):
                p = pr(t, FALL + .18, .4)
                disc(c, 630 + (i - 3.5) * 34 * (1 + p), GY - 12 - 26 * p, 13 + 14 * p, G5, a=.6 * (1 - p))
        bp = 175 + 60 * (eo(pr(t, 0, .4)) - 1)
        person(c, "boss", bp, GY, 610, t, keys(t, [(0, POSE["point_r"]), (t_cash0 - .1, POSE["rub"]), (t_sell0 - .1, ((-.10, -.40), (.33, -.40))), (YANK, ((-.20, -.34), (.12, -.34)))], .2),
               step(t, [(0, "smirk"), (FALL, "laugh")]), look=1, talk=talk(t) if t < FALL else 0, seed=1, lean=-.10 * q)
        X0 = mix(370, -190, q)                                 # the slab, pulled out like a tablecloth, under his arm
        front = 90 * q                                         # it comes out in front of him
        with solid(c, front + 60, 190):
            box(c, X0, top, 520, 52, 8, "#E9E7EE", WHITE, 4)
            for i in range(5):
                poly(c, [(X0 + 90 + i * 85, top + 4), (X0 + 90 + i * 85, top + 48)], None, G5, 3, close=False)
        if YANK < t < YANK + .5:
            for i in range(5):
                poly(c, [(X0 + 540, top + 8 + i * 10), (X0 + 540 + 200 * (1 - pr(t, YANK, .5)), top + 8 + i * 10)], None, WHITE, 4, .5, close=False)
        st = pr(t, t_sell0 - .05, .16)
        if st > 0:
            with solid(c, front + 66, 22), at(c, X0 + mix(250, 385, q), top + 100, back(st), -.05):
                box(c, -128, -44, 256, 88, 12, "#160A07", RED, 7); text(c, "FOR SALE", 0, 18, 50, RED)
        for i in range(13):                                    # "cash from your company": it runs from the shop to his hands
            p = pr(t, t_cash0 - .05 + i * .10, .50)
            if 0 < p < 1:
                coin(c, mix(600, bp + 20, eio(p)), mix(880, 950, p) - 330 * math.sin(math.pi * p), 27, spin=t * 9 + i)

    def s1(c, t):                                              # what the company is worth
        for X in (180, 540, 890):
            beam(c, X, 30, 210, -100, GY, WHITE, .07)
        ex = 910 + 330 * (1 - eo(pr(t, t_buy - .3, .4)))
        person(c, "you", 175, GY, 520, t, keys(t, [(0, POSE["present_r"]), (t_buy, POSE["hips"]), (t_120, POSE["up"])]), "happy", look=1, seed=2)
        person(c, "buyer", ex, GY, 560, t, keys(t, [(0, POSE["hips"]), (t_six - .2, ((-.33, -.74), (.14, -.44))), (t_120, POSE["present_l"])]), "happy", look=-1, seed=4, walk=ex if t < t_buy + .1 else None)
        box(c, 390, GY - 26, 300, 26, 6, G3, LINE, 4)
        for i in range(MULT):
            t0 = t_20 - .15 if i == 0 else t_six - .10 + (i - 1) * .17
            q = pr(t, t0, .24)
            if q > 0:
                y = GY - 26 - i * 88
                sx = 260 if i == 0 else 540
                crate(c, mix(sx, 540, eo(q)), y - 110 * (1 - eo(q)) * (i > 0), 250, 82, M(EBITDA0), 52, a=min(1, q * 2))
        n = sum(t >= (t_six - .10 + (i - 1) * .17) for i in range(1, MULT)) + 1
        label(c, f"x{n}", 762, 1010, 64, "#5A1607", RED, p=pr(t, t_six - .10, .2))
        label(c, "EBITDA", 206, 620, 46, p=pr(t, t_20 - .1, .22)); label(c, "$20M a year", 226, 700, 42, p=pr(t, t_20 + .1, .22))
        label(c, f"PRICE  {M(V0)}", 560, 520, 66, "#5A1607", RED, p=pr(t, t_120, .25))

    def lift(t):
        return eio(pr(t, t_sell - .05, .75))

    def s2(c, t):                                              # the signature: a crane takes the building, the shop stays
        city(c, 31); cx = 560
        shop_inside(c, cx, 560, 460, t, founder=step(t, [(0, "happy"), (t_sell + .15, "shock")]), look=step(t, [(0, -1), (t_sell + .15, 0)]))
        q = lift(t); up = 610 * q; sway = .018 * math.sin((t - t_sell) * 5) * (q > 0)
        with at(c, cx, GY - up, 1, sway):
            company(c, 0, 0, 640, 520, t, sign="YOUR BUILDING", lit=1.)
            g = pr(t, t_own, .2) * (1 - pr(t, t_sell, .3))
            if g > 0:                                          # the building itself, outlined
                poly(c, [(-338, 0), (-338, -528), (-262, -604), (262, -604), (338, -528), (338, 0)], None, RED, 12, a=g * (.6 + .4 * math.sin(t * 14)))
        hy = mix(-200, GY - 520 * 1.13 - 62, eo(pr(t, S[2] - .15, .62))) - up
        hook(c, cx, hy)
        for s in (-1, 1):
            if t > t_bld - .05:
                poly(c, [(cx + s * 170, hy), (cx + s * 250, hy + 62)], None, RED, 7, close=False)
        if q > .02:                                            # light spills in where the walls were
            beam(c, cx, 250, 330, GY - up, GY, WHITE, .16 * q)
        lx = 945 + 300 * (1 - eo(pr(t, t_bld, .5)))
        person(c, "landlord", lx, GY, 550, t, keys(t, [(0, POSE["hips"]), (t_sell + .1, POSE["present_l"])]), "happy", look=-1, seed=7, walk=lx if t < t_bld + .5 else None)
        person(c, "boss", 150, GY, 600, t, keys(t, [(0, POSE["hips"]), (t_bld, POSE["point_r"]), (t_sell - .1, ((-.14, -.44), (.24, -1.0))), (t_50 - .1, POSE["present_r"])], .22), step(t, [(0, "smirk"), (t_50 + .4, "laugh")]), look=1, talk=talk(t), seed=1)
        for i in range(5):                                     # five bills cross over
            p = eo(pr(t, t_50 - .30 + i * .09, .42))
            if p > 0:
                money(c, mix(900, 200, p), mix(980, GY - 40 - i * 72, p) - 170 * math.sin(math.pi * p), 160, 64, mine=p > .8)
        label(c, f"SOLD  {M(SALE)}", 560, 800, 70, "#5A1607", RED, p=pr(t, t_50 + .05, .22), rot=-.04)

    def s3(c, t):                                              # same place, now rented
        city(c, 31); cx = 690
        dn = pr(t, S[3] - .10, .42) ** 2; hit = math.sin(math.pi * pr(t, S[3] + .32, .3)) if t > S[3] + .32 else 0
        if dn < 1:
            shop_inside(c, cx, 460, 420, t, cust=False)        # once the building is down it hides the room
        company(c, cx, GY - 620 * (1 - dn), 500, 500, t, squash=.8 * hit, sign="YOUR COMPANY" if t < t_start - .05 else "RENTED")
        if t < S[3] + .55:
            hook(c, cx, GY - 620 * (1 - dn) - 500 * 1.13 - 20 - 900 * eio(pr(t, S[3] + .34, .4)))
        person(c, "you", 690, GY, 335, t, keys(t, [(0, POSE["hips"]), (t_rent - .1, POSE["shock"]), (t_5 + .2, POSE["present_l"])]), step(t, [(0, "flat"), (t_rent - .1, "shock"), (t_5 + .5, "sad")]), look=-1, seed=2, z=70) if t > S[3] + .4 else None
        lx = 190 - 330 * (1 - eo(pr(t, t_move + .1, .45)))
        person(c, "landlord", lx, GY, 570, t, keys(t, [(0, POSE["hips"]), (t_start, ((-.14, -.44), (.33, -.70)))]), "happy", look=1, seed=7, walk=lx if t < t_move + .55 else None)
        hx1 = lx + .33 * 570
        paper_bill(c, hx1 + 20, GY - .70 * 570 - 6, 225, 290, "RENT", M(RENT), "every year", eo(pr(t, t_rent - .15, .32)), .02 * math.sin(t * 3))
        for i in range(9):
            q = pr(t, t_5 + .1 + i * .13, .5)
            if 0 < q < 1:
                with solid(c, 110): coin(c, mix(560, 170, q), mix(1080, 1010, q) - 330 * math.sin(math.pi * q), 27, spin=t * 9 + i)
        bx = 955
        person(c, "boss", bx, GY, 560, t, keys(t, [(0, POSE["hold"]), (t_5, POSE["rub"])]), "smirk", look=-1, talk=talk(t), seed=1)
        for i in range(3):
            if t < t_5:
                with solid(c, 60 + 34 * i): money(c, bx - 8 + i * 9, GY - .55 * 560 - i * 16, 130, 56, mine=True, rot=.06 * i)

    def s4(c, t):                                              # the rent comes out of all six
        panels(c); radial(c, 430, 900, 620, "#3A3A4A", .5)
        person(c, "you", 205, GY, 560, t, keys(t, [(0, POSE["shock"]), (t_x6, POSE["hips"])]), step(t, [(0, "shock"), (t_x6, "sad")]), look=1, seed=2)
        person(c, "boss", 480, GY, 640, t, keys(t, [(0, POSE["hips"]), (t_15 - .2, POSE["up"]), (t_x6, POSE["wide"])]), "smirk", look=step(t, [(0, -1), (t_x6, 1)]), talk=talk(t), seed=1)
        person(c, "landlord", 900, GY, 540, t, keys(t, [(0, POSE["present_l"]), (t_x6, POSE["wide"])]), step(t, [(0, "happy"), (t_x6 + .3, "laugh")]), look=-1, seed=7)
        with solid(c, 58, 120): c.new_path(); c.move_to(812, GY); c.curve_to(770, GY - 190, 840, GY - 230, 850, GY - 236); c.line_to(950, GY - 236); c.curve_to(960, GY - 230, 1030, GY - 190, 988, GY); c.close_path(); paint(c, "#1B1B23", LINE, 5)
        with solid(c, 60): text(c, "RENT", 900, GY - 84, 54)
        u, w = 58, 106
        cut = [t_15 - .10] + [t_x6 - .02 + i * .13 for i in range(5)]
        with solid(c, 130):                                    # the six years stand in front of the three of them
            for i in range(MULT):
                X = 130 + i * 116
                dim = 1 if i == 0 or t >= t_x6 - .2 else .35
                q = pr(t, cut[i], .5)
                h3 = (4 if q <= 0 else 3) * u                       # whole until the cut, so 20 never reads as 20 + 5
                on = dim == 1
                box(c, X - w / 2, GY - h3, w, h3, 7, "#D9D7DE" if on else G2, WHITE if on else G5, 4)
                for k in (1, 2, 3)[:4 if q <= 0 else 2]:
                    poly(c, [(X - w / 2 + 8, GY - k * u), (X + w / 2 - 8, GY - k * u)], None, G5, 2, close=False)
                text(c, M(EBITDA1 if t >= cut[i] else EBITDA0), X, GY - 1.5 * u + 13, 36, "#17171C" if on else "#B9B6C6")
                if 0 < q < 1:                                      # the top quarter flies into the sack
                    p = eio(q)
                    with at(c, mix(X, 900, p), mix(GY - 3.5 * u, GY - 262, p) - 260 * math.sin(math.pi * p), 1 - .35 * p, 2.2 * p):
                        box(c, -w / 2, -u / 2, w, u, 7, "#B5300F" if on else "#4A1508", RED if on else "#8F230B", 4); text(c, M(RENT), 0, 14, 38, WHITE if on else "#C9A79E")
                if 0 < q < .4:
                    poly(c, [(X - 78, GY - h3 + 5), (X + 78, GY - h3 - 9)], None, WHITE, 9, 1 - q / .4, close=False)
        label(c, f"EBITDA  {M(EBITDA0)} - {M(RENT)} = {M(EBITDA1)}", 490, 545, 44, p=pr(t, t_15 - .05, .22))
        label(c, f"6 x {M(EBITDA1)} = {M(V1)}", 490, 412, 66, "#5A1607", RED, p=pr(t, t_90 - .05, .22))

    def s5(c, t):                                              # on the scale
        curtains(c); beam(c, 540, 80, 400, -100, GY, WHITE, .14)
        val = keys(t, [(0, V1), (DROPS, V1 + SALE)], .30); wob = 5 * math.exp(-5 * max(0, t - DROPS - .2)) * math.sin((t - DROPS) * 26) if t > DROPS + .2 else 0
        sag = 14 * eo(pr(t, DROPS, .18))
        py = 1130 + sag
        def cash(front):
            for i in range(5):
                q = pr(t, t_fif - .1 + i * .06, .2); mv = eio(pr(t, t_cash - .25, .45)); fall = pr(t, DROPS - .16, .16) ** 2
                if q > 0 and (mv > .97) == front:
                    money(c, mix(mix(170, 790, mv), 735, fall), mix(790 - i * 54, py - 28 - i * 54, fall), 180, 50, mine=True, a=q)
        cash(False)
        box(c, 520, 740, 40, 380 + sag, 6, G3, LINE, 4)
        box(c, 400, GY - 46, 280, 46, 10, G2, LINE, 4); box(c, 505, 1150, 70, GY - 1190, 4, G2, LINE, 4)
        dial(c, 540, 585, 170, (val + wob) / 160, V0 / 160)
        text(c, M(V1 if t < DROPS + .05 else V1 + SALE), 540, 692, 58, WHITE)
        box(c, 255, py, 590, 30, 8, G4, WHITE, 4)
        crate(c, 390, py, 230, 210, M(V1), 74, sub="company")
        cash(True)
        label(c, f"CASH  {M(SALE)}", 775, 790, 42, "#5A1607", RED, p=pr(t, DROPS + .1, .2))
        person(c, "boss", 130, GY, 600, t, keys(t, [(0, POSE["hold"]), (t_fif - .1, ((-.14, -.44), (.20, -.98))), (t_cash - .2, ((-.14, -.44), (.36, -.86))), (DROPS + .1, POSE["hips"])], .22), step(t, [(0, "smirk"), (DROPS + .2, "laugh")]), look=1, talk=talk(t) if t < DROPS else 0, seed=1)
        person(c, "you", 960, GY, 480, t, keys(t, [(0, POSE["hips"]), (DROPS + .05, POSE["shock"])]), step(t, [(0, "flat"), (DROPS + .05, "shock")]), look=-1, seed=2)

    def s6(c, t):                                              # spot the difference
        city(c, 41, dim=.6)
        hop = 18 * math.sin(math.pi * pr(t, t_chg, .3))
        for k, (X, s, v) in enumerate(((245, "BEFORE", V0), (835, "AFTER", V1 + SALE))):
            with solid(c, -330, 24):                               # the backdrop hangs behind the shop
                box(c, X - 225, 700, 450, GY - 700, 14, "#2A2A36", WHITE if k == 0 else RED, 6)
            company(c, X, GY - 4, 340, 330, t + k * 3, sign="YOUR SHOP")
            person(c, "you", X - 160, GY - 4, 270, t, "hips", "happy", look=1, seed=2, bounce=hop)
            person(c, "c1", X + 160, GY - 4, 255, t, "hold", "happy", look=-1, seed=5, bounce=hop)
            label(c, f"{s}  {M(v)}", X + (18 if k == 0 else -18), 700, 44, "#0E0E12" if k == 0 else "#5A1607", WHITE if k == 0 else RED, p=pr(t, S[6] - .1 + .2 * k, .22))
        for i, X in enumerate((245, 835)):                     # the scan finds nothing
            q = pr(t, t_noth - .05, .8)
            if 0 < q < 1:
                box(c, X - 215, mix(790, GY - 40, eio(q)), 430, 9, 4, TEAL, a=.9)
                box(c, X - 215, mix(790, GY - 40, eio(q)) - 60, 430, 60, 4, TEAL, a=.10)
        bx = 540
        person(c, "boss", bx, GY + 10, 520, t, keys(t, [(0, POSE["up"]), (t_pap - .1, POSE["tie"]), (t_noth, POSE["wide"])]), step(t, [(0, "laugh"), (t_pap - .1, "smirk")]), look=0, talk=talk(t) if t > t_pap - .1 else 0, seed=1, bounce=30 * math.sin(math.pi * pr(t, S[6], .35)))
        q = pr(t, S[6] - .05, .28)
        if q > 0:
            with at(c, 500, 470, back(q)):
                text(c, f"+{M(V1 + SALE - V0)}", 0, 0, 170, TEAL)
        label(c, "on paper", 700, 545, 52, p=pr(t, t_pap - .1, .2), rot=-.05)

    def s7(c, t):                                              # why: ten times against six times
        for X in (250, 640):
            beam(c, X, 40, 200, -100, GY, WHITE, .09)
        n = SALE // RENT; bh = 58; base = GY - 82
        tb, tc = t_ten - .62, t_co + .02
        for X, s in ((250, "BUILDING"), (640, "COMPANY")):
            box(c, X - 125, base, 250, 82, 8, G2, WHITE, 4); text(c, s, X, base + 55, 42)
        def pile(X, k, t0, dt, mine):
            m = 0
            for i in range(k):
                q = pr(t, t0 + i * dt, .16)
                if q > 0:
                    m += 1
                    y = base - i * bh - 60 * (1 - eo(q))
                    box(c, X - 100, y - bh + 3, 200, bh - 6, 8, "#B5300F" if mine else "#D9D7DE", RED if mine else WHITE, 4, min(1, 2 * q))
                    text(c, M(RENT), X, y - bh / 2 + 13, 38, WHITE if mine else "#17171C", min(1, 2 * q))
            return m
        a = pile(250, n, tb, .075, True); b = pile(640, MULT, tc, .085, False)
        ya = base - bh * keys(t, [(0, 0)] + [(tb + i * .075, i + 1) for i in range(n)], .12)
        yb = base - bh * keys(t, [(0, 0)] + [(tc + i * .085, i + 1) for i in range(MULT)], .12)
        person(c, "boss", 250, ya, 300, t, keys(t, [(0, POSE["wide"]), (tb, POSE["hips"]), (t_ten + .5, POSE["up"])]), step(t, [(0, "smirk"), (t_ten + .5, "laugh")]), look=1, talk=talk(t) if t < tb else 0, seed=1)
        person(c, "you", 850, GY, 400, t, keys(t, [(0, POSE["wide"]), (t_ten, ((-.24, -1.0), (.14, -.44))), (t_co, POSE["present_l"]), (t_six7, POSE["shock"])]), step(t, [(0, "flat"), (t_six7, "shock")]), look=-1, seed=2)
        label(c, f"x{a}", 440, 720, 62, "#5A1607", RED, p=pr(t, tb, .2)); label(c, M(RENT * a), 440, 835, 46, p=pr(t, tb + .75, .2))
        if b:
            label(c, f"x{b}", 815, 700, 62, p=pr(t, tc, .2)); label(c, M(RENT * b), 818, 815, 44, p=pr(t, tc + .5, .2))
        g = pr(t, t_six7 - .22, .22)                            # what the company's lower multiple leaves on the table
        if g > 0:
            y0, y1 = base - n * bh, base - MULT * bh
            c.save(); c.set_dash([14, 11]); box(c, 540, y0, 200, y1 - y0 - 4, 8, "#0F2420", TEAL, 5, g); c.restore()
            text(c, f"+{M(RENT * (n - MULT))}", 640, (y0 + y1) / 2 + 18, 54, TEAL, g)
        text(c, "What $5M of rent is worth", 625, 470, 44, "#D9D7DE", pr(t, S[7] + .1, .25), heavy=.02)

    def s8(c, t):                                              # the bad year
        city(c, 52, dim=.25)
        fl = max(0, 1 - pr(t, t_bad - .05, .35)) if t > t_bad - .05 else 0
        if fl > 0:
            box(c, -300, -300, 1800, GY + 300, 0, "#B9B6C6", a=.22 * fl)
            poly(c, [(770, -80), (700, 330), (770, 330), (690, 640)], None, WHITE, 11, fl, close=False)
        company(c, 680, GY, 500, 480, t, lit=.10, sign="YOUR COMPANY")
        with solid(c, 130), at(c, 745, GY - 60, 1, .05 * math.sin(t * 6)):
            box(c, -120, -44, 240, 76, 8, "#F4F2F8", WHITE, 3); text(c, "NO SALES", 0, 11, 44, "#17171C")
        rain(c, t)
        person(c, "you", 960, GY, 400, t, "hips", "tired", look=-1, seed=2, lean=.05)
        lx = 215 - 300 * (1 - eo(pr(t, S[8] - .12, .45)))
        person(c, "landlord", lx, GY, 570, t, keys(t, [(0, POSE["hips"]), (t_r8 - .1, ((-.20, -.62), (.32, -.49)))], .2), "happy", look=1, seed=7, walk=lx if t < S[8] + .3 else None)
        hp = keys(t, [(0, POSE["hips"]), (t_r8 - .1, ((-.20, -.62), (.32, -.49)))], .2)[0]
        hxu, hyu = lx + hp[0] * 570, GY + hp[1] * 570
        umbrella(c, hxu, hyu - 300, 185, "#26262F")
        paper_bill(c, lx + .32 * 570 + 30, GY - .49 * 570 - 4, 250, 262, "RENT DUE", M(RENT), "again", eo(pr(t, t_r8 - .05, .26)), .05 * math.sin(t * 9), warn=True)
        label(c, "BAD YEAR", 660, 560, 60, "#5A1607", RED, p=pr(t, t_bad - .05, .2))

    def s9(c, t):                                              # the turn
        city(c, 61); beam(c, 600, 60, 420, -100, GY, WHITE, .12)
        cx = 555
        squ = .5 * math.sin(math.pi * pr(t, t_sells, .3))
        company(c, cx, GY, 440, 460, t, squash=squ, sign="ANY COMPANY")
        a = eo(pr(t, t_ask, .35))
        person(c, "landlord", 1000 + 260 * (1 - eo(pr(t, t_lb - .2, .4))), GY, 540, t, keys(t, [(0, POSE["present_l"]), (t_what, POSE["shock"])]), step(t, [(0, "happy"), (t_what, "shock")]), look=-1, seed=7)
        person(c, "boss", mix(862, 885, a), GY, 580, t, keys(t, [(0, POSE["hips"]), (t_sells - .2, ((-.27, -.54), (.14, -.44))), (t_ask, POSE["hips"]), (t_what, POSE["shock"])], .2), step(t, [(0, "smirk"), (t_what, "shock")]), look=-1, talk=talk(t) if t < t_ask else 0, seed=1)
        q = pr(t, t_sells - .04, .16)
        if q > 0 and t < t_ask + .1:                           # a board is hammered on
            with solid(c, 130), at(c, cx, 1120, 1 + 1.3 * (1 - eo(q)), -.06):
                box(c, -190, -66, 380, 128, 12, "#160A07", RED, 8); text(c, "FOR SALE", 0, 26, 76, RED)
        lit = eo(pr(t, t_what - .12, .25)); un = eo(pr(t, t_ask + .05, .4))
        hp = keys(t, [(0, POSE["hips"]), (t_ask - .1, ((-.14, -.44), (.27, -.60)))])
        person(c, "you", 165, GY, 560, t, hp, step(t, [(0, "flat"), (t_ask, "smirk"), (t_r9 + .2, "happy")]), look=1, seed=2)
        if un > 0:
            with solid(c, 150): paper_bill(c, cx, 850, 330, 400, "LEASE", M(RENT) if lit > .5 else "$ ? ?", "a year, fixed", un)
        hx1, hy1 = 165 + hp[1][0] * 560, GY + hp[1][1] * 560
        if t > t_ask - .1:                                     # a torch finds the rent
            ty = mix(1240, 1058, lit); d = math.hypot(cx - hx1, ty - hy1); ux, uy = (cx - hx1) / d, (ty - hy1) / d
            if lit > 0:
                g = E.cairo.LinearGradient(hx1, hy1, cx + 100, ty)
                g.add_color_stop_rgba(0, *hx(TEAL, .55 * lit)); g.add_color_stop_rgba(1, *hx(TEAL, .16 * lit))
                c.new_path(); c.move_to(hx1 + ux * 60 - uy * 20, hy1 + uy * 60 + ux * 20); c.line_to(cx + 150, ty + 62); c.line_to(cx + 150, ty - 72); c.line_to(hx1 + ux * 60 + uy * 20, hy1 + uy * 60 - ux * 20)
                c.close_path(); c.set_source(g); c.fill()
                with solid(c, 180): box(c, cx - 150, 998, 300, 122, 14, None, TEAL, 8, lit)
            with at(c, hx1, hy1, 1, math.atan2(uy, ux)):
                box(c, -34, -14, 74, 28, 8, G4, WHITE, 4); poly(c, [(40, -16), (66, -26), (66, 26), (40, 16)], TEAL, WHITE, 4)
        b = pr(t, t_sale - .05, .22) * (1 - pr(t, t_ask - .1, .2))
        if b > 0:
            text(c, "SALE &", 540, 440, 118, WHITE, b); text(c, "LEASEBACK", 540, 560, 118, RED, b * pr(t, t_lb - .08, .15))
        q = pr(t, t_what - .02, .25)
        if q > 0:
            with at(c, 540, 440, back(q, 1.2)):
                text(c, "WHAT'S", 0, 0, 118); text(c, "THE RENT?", 0, 124, 118, TEAL)

    def s10(c, t):                                             # one ask
        panels(c); beam(c, 540, 70, 380, -100, GY, RED, .24)
        for i, (s, X, Y) in enumerate((("CAP RATE", 215, 880), ("EBITDA", 798, 920), ("LEASE", 200, 1070), ("EV", 842, 1110))):
            q = pr(t, t_fin - .15 + i * .10, .22)
            if q > 0:
                tag(c, s, X, Y, 43, q, .07 * math.sin(t * 2.6 + i), string=-200 if i < 2 else None)
        person(c, "boss", 540, GY, 680, t, keys(t, [(0, POSE["wide"]), (t_fin, ((-.14, -.44), (.17, -.80)))]), step(t, [(0, "happy"), (t_fin + .5, "smirk")]), talk=talk(t), seed=1)
        if t > t_fin - .1:                                     # a ring of keys on his finger
            kx, ky = 540 + .17 * 680, GY - .80 * 680
            disc(c, kx, ky - 6, 30, None, RED, 7)
            for j in range(3):
                an = 1.2 + j * .38 + .18 * math.sin(t * 5 + j)
                x1, y1 = kx + 30 * math.cos(an), ky - 6 + 30 * math.sin(an); x2, y2 = kx + 104 * math.cos(an), ky - 6 + 104 * math.sin(an)
                poly(c, [(x1, y1), (x2, y2)], None, LINE, 9, close=False)
                poly(c, [(x2, y2), (x2 + 18 * math.sin(an), y2 - 18 * math.cos(an))], None, LINE, 9, close=False)
        q = back(pr(t, t_fol - .1, .28), 1.3)
        if q > 0:
            with at(c, 540, 470, q):
                box(c, -215, -72, 430, 118, 59, "#D93A12", "#FF8E6E", 4); text(c, "FOLLOW", 0, 16, 74)
                text(c, "@investmentbankinginterviews", 0, 112, 46)

    sets = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
    punch = {0: [(YANK, 1.05, 500, 1000)], 1: [(t_120, 1.04, 540, 900)], 2: [(t_50, 1.04, 520, 1000)], 3: [(t_5, 1.05, 420, 1050)],
             5: [(DROPS, 1.05, 540, 850)], 8: [(t_bad, 1.05, 400, 1050)], 9: [(t_what, 1.05, 560, 900)]}
    shakes = [(YANK, 9), (FALL + .18, 14), (S[3] + .32, 18), (DROPS, 12), (t_bad, 9), (t_sells + .08, 12)]

    def hud(c, t):
        """The meter: 6 x EBITDA plus the cash, always from the four numbers. The teal notch is the value before the sale."""
        a1 = pr(t, t_120 - .05, .25) * (1 - pr(t, S[2] - .35, .2))
        a2 = pr(t, t_90 + .02, .25) * (1 - pr(t, S[8] - .3, .2))
        a = max(a1, a2)
        if a > 0:
            late = t >= S[4]
            co, cash = (V1, keys(t, [(0, 0), (DROPS, SALE)], .3)) if late else (V0 * eo(pr(t, t_120, .4)), 0)
            tot = V1 + (SALE if t >= DROPS + .05 else 0) if late else V0
            k = 762 / 150
            text(c, "COMPANY + CASH" if late and t >= DROPS else "YOUR COMPANY", 130, 266, 38, "#E9E7EE", a, "l")
            text(c, M(tot), 900, 268, 52, TEAL if tot > V0 else "#FF7A55" if tot < V0 else WHITE, a, "r")
            box(c, 130, 286, 770, 26, 13, "#0E0E12", LINE, 3, a)
            if co > 2:
                box(c, 134, 290, co * k, 18, 9, "#E9E7EE", None, a=a)
            if cash > 1:
                box(c, 134 + co * k + 3, 290, cash * k, 18, 9, RED, None, a=a)
            if late:
                poly(c, [(134 + V0 * k, 276), (134 + V0 * k, 322)], None, TEAL, 6, a, close=False)
                text(c, "before", 134 + V0 * k, 356, 34, TEAL, a, heavy=.02)
        b = max(pr(t, S[1] - .1, .3) * (1 - pr(t, t_120 - .35, .2)), pr(t, S[3] + .65, .3) * (1 - pr(t, S[4] - .3, .2)))
        text(c, "Simplified example, before tax and fees", 520, 296, 38, "#B9B6C6", b, heavy=.01, font="sans500")

    events = [(t_cash0, "coins", .4), (t_sell0 - .02, "stamp", .8), (YANK, "slash", .6), (YANK + .02, "paper", .5), (FALL + .16, "thud", .9),
              (t_20 - .1, "pop", .4), *[(t_six - .08 + i * .17, "thud", .32) for i in range(5)], (t_120, "ding", .35),
              (t_bld - .05, "chain", .6), (t_sell - .02, "chain", .5), (t_sell + .1, "paper", .3), (t_50 - .1, "bills", .5), (t_50 + .08, "stamp", .7),
              (S[3] + .32, "boom", .8), (t_start - .05, "tick", .5), (t_rent - .15, "paper", .6), (t_5 + .15, "coins", .45),
              *[(x, "slash", .42) for x in [t_15 - .1] + [t_x6 - .02 + i * .13 for i in range(5)]], (t_90 - .05, "thud", .6),
              (t_fif - .1, "bills", .5), (DROPS, "boom", .7), (DROPS + .1, "coins", .4), (S[6], "chime", .45), (t_pap - .1, "pop", .4), (t_noth, "tick", .4),
              *[(t_ten - .62 + i * .075, "tick", .35) for i in range(10)], *[(t_co + .02 + i * .085, "tick", .35) for i in range(6)], (t_six7 - .22, "pop", .45),
              (t_r8 - .05, "paper", .6), (t_bad - .05, "boom", .7), (t_sale, "thud", .6), (t_sells, "stamp", .8), (t_ask + .05, "paper", .5),
              (t_what - .1, "tick", .5), (t_what, "thud", .7), (t_fol - .08, "pop", .5)] + [(t_fin - .15 + i * .1, "tick", .4) for i in range(4)]
    return sets, punch, shakes, hud, events


def cover(c):
    """Grid cover: the headline and the art stay inside y 420 to 1500."""
    panels(c); E.floor(c); radial(c, 600, 900, 760, "#4A2A22", .6)
    text(c, "I'D SELL", 540, 540, 124); text(c, "YOUR FLOOR.", 540, 662, 124, "#FF6A40")
    for X in (430, 890):
        box(c, X - 14, 1250, 28, 150, 4, G2, LINE, 4); box(c, X - 42, 1386, 84, 14, 4, G3, LINE, 3)
    person(c, "you", 665, 1200, 440, 1.0, "up", "shock", look=-1, seed=2, walk=330)
    for i in range(3):
        poly(c, [(600 + i * 60, 1222), (600 + i * 60, 1262)], None, G5, 6, close=False)
    person(c, "boss", 230, 1410, 640, 1.0, ((-.20, -.34), (.12, -.34)), "laugh", look=1, seed=1, lean=-.08)
    with solid(c, 110, 150):                                   # he carries the floor off in front of him
        box(c, -60, 1190, 520, 56, 8, "#E9E7EE", WHITE, 4)
        for i in range(5):
            poly(c, [(30 + i * 85, 1194), (30 + i * 85, 1242)], None, G5, 3, close=False)
    with solid(c, 140, 22), at(c, 330, 1310, 1, -.06):
        box(c, -150, -52, 300, 104, 12, "#160A07", RED, 8); text(c, "FOR SALE", 0, 21, 60, RED)
