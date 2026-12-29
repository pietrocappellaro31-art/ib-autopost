"""Playbook #1: "If I wanted to buy your company, I'd make your company pay for it." (a leveraged buyout)

Share reason: a viewer sends this to a friend who thinks buyout firms pay with their own money, because the company
pays off the debt that bought it.

Worked numbers (simplified example, round figures):
  price 100 = 40 the buyer's own money + 60 borrowed. The loan sits in the company, not with the buyer.
  five years of the company's cash, after interest, tax and investment, pays down 40 (8 a year): 60 - 40 = 20 left.
  (plausible on EBITDA 20 at 5.0x: 3.0x debt, 8 a year of free cash)
  sold for the same 100: 100 - 20 = 80 to the buyer. 80 / 40 = 2.0x with no change in price.
"""
import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from playbook.engine import *
from playbook import engine as E

SLUG = "playbook-lbo"
LINES = [
    ("If I wanted to buy your company, I'd make your company pay for it.", None),
    ("The price is $100 million. I put in forty, and borrow the other sixty.",
     "The price is one hundred million dollars. I put in forty, and borrow the other sixty."),
    ("But I don't owe the bank. Your company does.", None),
    ("So every year, your customers pay you, and your cash pays down the loan.", None),
    ("You work late. You cut costs. The debt keeps shrinking.", None),
    ("Five years later, I sell it for the same $100 million.",
     "Five years later, I sell it for the same one hundred million dollars."),
    ("I clear the last twenty, and keep eighty.", None),
    ("I doubled my money, and the price never moved.", None),
    ("That's a leveraged buyout. So when someone buys a company, ask one thing. Who owes the debt?", None),
    ("Follow for the finance tricks interviewers ask about.", None),
]
KEY = {"your", "forty", "company", "does", "loan", "debt", "same", "eighty", "doubled", "leveraged", "buyout", "owes", "follow"}
KEY -= {"your"}
MUSIC = dict(id="paulyudin-finance-finance-music-632476", start=5.0)
PAUSE = {0: .22, 2: .42, 5: .25, 6: .32, 7: .25}               # held beats after a line, so its picture lands
CAPTION_SPOKEN = {"$100": 2, "million.": 2}          # "$100 million." is said "one hundred million dollars"

# ---------------------------------------------------------------- what happens on each set
def build(T, S, amp):
    """T(line, word, nth=1): start of a word. S: line starts plus the end. amp(t): narrator loudness 0 to 1."""
    t_buy, t_pay = T(0, "buy"), T(0, "pay")
    t_price, t_40, t_bor, t_60 = T(1, "price"), T(1, "forty,"), T(1, "borrow"), T(1, "sixty.")
    t_owe, t_yc, t_does = T(2, "owe"), T(2, "Your"), T(2, "does.")
    t_cust, t_pyou, t_cash, t_down = T(3, "customers"), T(3, "pay"), T(3, "cash"), T(3, "down")
    t_late, t_cut, t_debt, t_shr = T(4, "late."), T(4, "cut"), T(4, "debt"), T(4, "shrinking.")
    t_sell, t_same, t_100b = T(5, "sell"), T(5, "same"), T(5, "$100")
    t_clear, t_last20, t_keep, t_80 = T(6, "clear"), T(6, "twenty,"), T(6, "keep"), T(6, "eighty.")
    t_dbl, t_mny, t_nev = T(7, "doubled"), T(7, "money,"), T(7, "price")
    t_lev, t_when, t_ask, t_who = T(8, "leveraged"), T(8, "when"), T(8, "ask"), T(8, "Who")
    t_fol, t_int = T(9, "Follow"), T(9, "finance")
    LAND = t_does + .02                                   # the debt lands on the company's roof

    PAY = [(t_down - .5, 52), (t_down, 44), (t_late, 36), (t_cut + .1, 28), (t_shr, 20), (t_last20 + .25, 0)]

    def debt(t):
        """The one debt model every label reads: 60, five yearly payments of 8 down to 20, then 0."""
        d = 60
        for tp, v in PAY:
            if t >= tp:
                d = v
        return d

    talk = lambda t: amp(t)

    def s0(c, t):                                          # outside the company, night
        radial(c, 540, 700, 760, "#3A3A4A", .55)
        company(c, 560, GY, 640, 610, t, squash=.0 + .5 * math.sin(math.pi * pr(t, t_pay, .3)))
        p = pr(t, 0, .55)
        x = 210 + 60 * eo(p) if p < 1 else 270
        person(c, "you", 880, GY, 500, t, keys(t, [(0, POSE["hips"]), (.5, POSE["up"]), (1.3, POSE["hips"]), (t_pay, POSE["shock"])]),
               step(t, [(0, "happy"), (t_pay + .05, "shock")]), look=-1, seed=2)
        # the bill unrolls down the front of the building
        q = eo(pr(t, t_pay - .55, .5))
        if q > 0:
            h_ = 330 * q
            box(c, 440, 850, 300, h_, 8, "#F4F2F8", WHITE, 3)
            c.save(); c.rectangle(440, 850, 300, h_); c.clip()
            text(c, "THE BILL", 590, 912, 46, "#17171C")
            for i in range(9):
                box(c, 460 + i * 30, 932, 18, 4, 2, G4)
            text(c, "$100M", 590, 1020, 78, "#17171C")
            text(c, "charge to:", 590, 1070, 34, G4, heavy=.02)
            c.restore()
            st = pr(t, t_pay + .12, .16)
            if st > 0:
                with at(c, 590, 1120, 1 + 1.4 * (1 - eo(st)), -.07):
                    box(c, -156, -36, 312, 72, 10, "#F4F2F8", RED, 6)
                    text(c, "YOUR COMPANY", 0, 15, 38, "#D93A12")
        person(c, "boss", x, GY, 610, t, keys(t, [(0, POSE["hips"]), (.12, POSE["point_r"]), (t_buy + .7, POSE["rub"]), (t_pay - .55, ((-.14, -.44), (.30, -.72)))]),
               step(t, [(0, "smirk"), (t_pay + .3, "laugh")]), look=1, talk=talk(t) if t < t_pay + .3 else 0, walk=None if p >= 1 else x * 1.6, seed=1)

    def s1(c, t):                                          # the deal table
        for X in (250, 540, 830):
            beam(c, X, 30, 230, -100, GY, WHITE, .06)
        a = pr(t, t_price - .15, .28)
        label(c, "PRICE  $100M", 540, 560, 66, p=a)
        person(c, "boss", 178, GY, 590, t, keys(t, [(0, POSE["present_r"]), (t_40 - .35, ((-.14, -.44), (.33, -.60))), (t_60, POSE["hips"])]), "smirk", look=1, talk=talk(t), seed=1)
        bx = 905 + 380 * (1 - eo(pr(t, t_bor - .35, .4)))
        person(c, "banker", bx, GY, 540, t, keys(t, [(0, POSE["hips"]), (t_bor, POSE["present_l"])]), "happy", look=-1, seed=3, walk=None if t > t_bor + .05 else bx)
        box(c, 320, 1130, 440, 26, 8, G3, LINE, 4); box(c, 350, 1156, 26, GY - 1156, 4, G2, LINE, 3); box(c, 704, 1156, 26, GY - 1156, 4, G2, LINE, 3)
        for i in range(10):
            r, k = divmod(i, 2)
            X, Y = 540 + (-1 if k == 0 else 1) * 92, 1130 - 40 - r * 78
            c.save(); c.set_dash([10, 9]); box(c, X - 84, Y - 34, 168, 68, 12, None, G4, 3, a=min(1, a)); c.restore()
            mine = i < 4
            t0 = (t_40 - .28 + i * .07) if mine else (t_60 - .52 + (i - 4) * .085)
            q = eo(pr(t, t0, .30))
            if q > 0:
                sx, sy = (260, 940) if mine else (820, 960)
                money(c, mix(sx, X, q), mix(sy, Y, q) - 120 * math.sin(math.pi * q), mine=mine)
        label(c, "MINE $40M", 190, 640, 42, "#5A1607", RED, p=pr(t, t_40 + .08, .25))
        label(c, "LOAN $60M", 890, 690, 42, p=pr(t, t_60 + .05, .25))

    def s2(c, t):                                          # whose debt is it
        city(c, 5)
        q = pr(t, t_yc - .12, LAND - t_yc + .12)
        hit = math.sin(math.pi * pr(t, LAND, .32)) if t >= LAND else 0
        load = eo(pr(t, LAND, .2)) * .35
        company(c, 760, GY, 520, 500, t, squash=hit + load, sign="YOUR COMPANY")
        person(c, "banker", 120, GY, 500, t, keys(t, [(0, POSE["point_r"]), (t_yc, POSE["hips"])]), step(t, [(0, "angry"), (LAND, "happy")]), look=1, seed=3)
        bubble(c, "Who pays me?", 250, 640, pr(t, S[2] - .15, .25) * (t < t_yc - .1), 42, tail=-1)
        pose = keys(t, [(0, ((-.02, -.42), (.16, -.42))), (t_owe, ((-.30, -.62), (.16, -.42))), (t_yc - .25, ((-.10, -.60), (.02, -.50))), (t_yc, ((-.14, -.44), (.34, -.86)))], .22)
        person(c, "boss", 365, GY, 590, t, pose, step(t, [(0, "flat"), (t_yc, "laugh")]), look=step(t, [(0, -1), (t_yc - .2, 1)]), talk=talk(t) if t < t_yc else 0, seed=1)
        R = 92
        hx0, hy0 = 365 + .16 * 590, GY - 90
        rx, ry = 760, GY - 500 * 1.13 * (1 - .09 * (hit + load)) - R + 8
        x, y = (hx0, hy0) if q <= 0 else (mix(hx0, rx, q), mix(hy0, ry, q) - 380 * math.sin(math.pi * q) * (1 - .25 * q))
        if q <= 0:
            h1 = hand(365, GY, 590, pose, 1)
            chain(c, h1[0], h1[1], x, y - R, 0, 5)
        ball(c, x, y, R, rot=6.28 * q)
        if t >= LAND:
            for s in (-1, 1):                              # it is chained on
                chain(c, x + s * 60, y + 60, 760 + s * 235, GY - 500 * .86, 14, 7)
            for i in range(10):
                a = i / 10 * 6.28; r = 80 + 260 * eo(pr(t, LAND, .5))
                disc(c, rx + r * math.cos(a), ry + 70 + .5 * r * math.sin(a), 9, "#FF9A7C", a=1 - pr(t, LAND, .5))

    def s3(c, t):                                          # the cash machine
        panels(c)
        for i, who in enumerate(("c1", "c2", "c3")):
            hop = 26 * abs(math.sin((t - t_cust) * 7 + i)) if t_cust - .1 < t < t_cash else 0
            person(c, who, 70 + i * 108, GY, 430, t, keys(t, [(0, POSE["hold"]), (t_cust + i * .1, POSE["present_r"])]), "happy", look=1, seed=5 + i, bounce=hop)
        bank(c, 850, GY, 360, 470)
        yt = GY - 470 * 1.02
        person(c, "boss", 925, yt + 222, 480, t, POSE["rub"], "smirk", look=-1, sit=True, talk=talk(t), seed=1)
        person(c, "you", 495, GY, 480, t, keys(t, [(0, POSE["present_l"]), (t_cash, POSE["present_r"])]), step(t, [(0, "happy"), (t_cash + .3, "flat")]), look=step(t, [(0, -1), (t_cash, 1)]), seed=2)
        box(c, 385, 1105, 220, GY - 1105, 8, G2, LINE, 4); text(c, "YOUR", 495, 1185, 46); text(c, "COMPANY", 495, 1232, 38)
        for i in range(9):                                 # customers to the company
            q = pr(t, t_cust + .05 + i * .11, .42)
            if 0 < q < 1:
                coin(c, mix(110 + (i % 3) * 108, 480, q), mix(1000, 1080, q) - 230 * math.sin(math.pi * q), 26, spin=t * 9 + i)
        for i in range(12):                                # the company to the bank
            q = pr(t, t_cash + .02 + i * .10, .42)
            if 0 < q < 1:
                coin(c, mix(520, 830, q), mix(1080, 1130, q) - 280 * math.sin(math.pi * q), 26, spin=t * 9 + i)
        label(c, step(t, [(0, "YEAR 1"), (t_down, "YEAR 2")]), 210, 560, 56, p=pr(t, S[3] - .1, .25))

    def s4(c, t):                                          # you work, I wait
        city(c, 11, base=GY - 160)
        box(c, 20, 330, 1040, GY - 330, 10, None, G3, 12); poly(c, [(560, 330), (560, GY)], None, G3, 10, close=False)
        disc(c, 850, 520, 62, "#E9E7EE"); disc(c, 878, 502, 54, "#101015")
        beam(c, 285, 26, 210, 540, GY - 150, WHITE, .20)
        disc(c, 160, 500, 74, "#111115", WHITE, 6)          # the clock runs through the night
        for sp, ln in ((5.0, 56), (.45, 36)):
            an = (t - S[4]) * sp - 1.57
            poly(c, [(160, 500), (160 + ln * math.cos(an), 500 + ln * math.sin(an))], None, WHITE, 7, close=False)
        person(c, "you", 270, GY, 520, t, keys(t, [(0, POSE["type"]), (t_cut - .1, ((.05, -.46), (.27, -.64))), (t_debt, POSE["type"])]),
               step(t, [(0, "tired"), (t_cut, "sad"), (t_debt, "tired")]), look=1, seed=2, lean=.06)
        box(c, 150, 1100, 390, 22, 6, G3, LINE, 4)
        for X in (170, 505):
            box(c, X, 1122, 18, GY - 1122, 3, G2, LINE, 3)
        poly(c, [(330, 1096), (350, 990), (470, 990), (450, 1096)], G2, WHITE, 5); radial(c, 380, 1030, 130, WHITE, .16)
        for i, (s, y) in enumerate((("TRAVEL", 640), ("HIRING", 735))):
            tt = t_cut + i * .22
            label(c, s, 400, y, 46, p=pr(t, t_cut - .25 + i * .08, .2))
            q = eo(pr(t, tt, .16))
            if q > 0:
                poly(c, [(285, y + 6), (285 + 230 * q, y - 8)], None, RED, 11, close=False)
        # the Dealmaker on a deckchair
        poly(c, [(985, 650), (985, GY)], None, LINE, 8, close=False)
        c.new_path(); c.arc(985, 730, 170, math.pi, 1.5 * math.pi); c.arc(985, 730, 170, 1.5 * math.pi, 2 * math.pi); c.close_path(); paint(c, "#8F230B", RED, 6)
        poly(c, [(650, GY), (880, 1110)], None, LINE, 12, close=False); poly(c, [(900, GY), (740, 1110)], None, LINE, 12, close=False)
        poly(c, [(690, 1135), (850, 1135), (930, 900)], None, RED, 16, close=False)
        with at(c, 800, 1335, 1, 0):
            person(c, "boss", 0, 0, 530, t, ((-.20, -.52), (.20, -.62)), step(t, [(0, "happy"), (t_debt, "smirk")]), look=-1, sit=True, flip=True, lean=-.16, talk=talk(t), seed=1)
        gx, gy = 700, 905
        poly(c, [(gx - 26, gy - 60), (gx + 26, gy - 60), (gx + 17, gy), (gx - 17, gy)], "#D9D7DE", WHITE, 4)
        poly(c, [(gx + 5, gy - 50), (gx + 24, gy - 102)], None, RED, 6, close=False)
        label(c, step(t, [(0, "YEAR 3"), (t_cut + .1, "YEAR 4"), (t_shr, "YEAR 5")]), 700, 420, 56, p=pr(t, S[4] - .1, .25))

    def s5(c, t):                                          # the sale
        curtains(c); beam(c, 540, 90, 420, -100, GY, WHITE, .16)
        box(c, 290, GY - 60, 500, 60, 8, G2, LINE, 4)
        company(c, 540, GY - 60, 420, 410, t, sign="YOUR COMPANY")
        person(c, "boss", 165, GY, 590, t, keys(t, [(0, POSE["hips"]), (t_sell - .15, POSE["present_r"]), (t_100b, POSE["point_r"])]), step(t, [(0, "smirk"), (t_100b + .3, "laugh")]), look=1, talk=talk(t) if t < t_100b + .6 else 0, seed=1)
        bx = 925 + 330 * (1 - eo(pr(t, S[5] + .1, .5)))
        person(c, "buyer", bx, GY, 550, t, keys(t, [(0, POSE["hips"]), (t_sell, POSE["present_l"])]), "happy", look=-1, seed=4, walk=bx if t < S[5] + .6 else None)
        label(c, "BOUGHT  $100M", 540, 470, 58, p=pr(t, S[5] + .15, .25))
        label(c, "SOLD  $100M", 540, 590, 58, "#5A1607", RED, p=pr(t, t_100b, .25))
        st = pr(t, t_100b + .28, .15)
        if st > 0:
            with at(c, 540, 1040, 1 + 1.6 * (1 - eo(st)), -.13):
                box(c, -150, -62, 300, 124, 14, "#160A07", RED, 9); text(c, "SOLD", 0, 32, 92, RED)

    def s6(c, t):                                          # who gets the 100
        panels(c); beam(c, 400, 40, 330, -100, GY, RED, .10)
        bank(c, 890, GY, 320, 420)
        person(c, "boss", 200, GY, 610, t, keys(t, [(0, POSE["present_r"]), (t_clear, ((-.14, -.44), (.34, -.66))), (t_keep, POSE["up"])], .22), step(t, [(0, "smirk"), (t_80, "laugh")]), look=1, talk=talk(t) if t < t_80 else 0, seed=1)
        for i in range(10):
            r, k = divmod(i, 2)
            X, Y = 540 + (-1 if k == 0 else 1) * 92, GY - 40 - r * 78
            if i >= 8:                                     # the last 20 goes to the bank
                q = eo(pr(t, t_last20 - .22 + (i - 8) * .1, .4))
                if q < 1:
                    money(c, mix(X, 890, q), mix(Y, 1130, q) - 160 * math.sin(math.pi * q))
            else:
                money(c, X, Y - 16 * math.sin(math.pi * pr(t, t_keep + i * .03, .3)), mine=t >= t_keep + i * .035)
        label(c, "LOAN PAID", 875, 780, 44, p=pr(t, t_last20 + .28, .22))
        label(c, "I KEEP  $80M", 540, 560, 66, "#5A1607", RED, p=pr(t, t_80 - .05, .25))

    def s7(c, t):                                          # 2.0x
        radial(c, 540, 760, 800, "#5A1607", .55); 
        for i in range(12):
            a = i / 12 * 6.283 + t * .12
            poly(c, [(540, 800), (540 + 1500 * math.cos(a), 800 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a + .2), 800 + 1500 * math.sin(a + .2))], RED, a=.05)
        for i in range(4):
            money(c, 180, GY - 40 - i * 78, mine=True)
        n = 8
        for i in range(n):
            q = 1 if i < 4 else back(pr(t, t_dbl + (i - 4) * .09, .22))
            if q > 0:
                with at(c, 900, GY - 40 - i * 78, q):
                    money(c, 0, 0, mine=True)
        text(c, "PUT IN", 180, 905, 44, "#C9C6D2"); text(c, "$40M", 180, 965, 62)
        a = pr(t, t_dbl + .36, .2)
        text(c, "GOT BACK", 900, 590, 44, "#C9C6D2", a); text(c, "$80M", 900, 650, 62, WHITE, a)
        person(c, "boss", 540, GY, 640, t, keys(t, [(0, POSE["hips"]), (t_dbl, POSE["up"]), (t_nev, POSE["wide"])]), step(t, [(0, "smirk"), (t_dbl, "laugh"), (t_nev, "smirk")]), talk=talk(t) if t > t_nev else 0, seed=1, bounce=40 * math.sin(math.pi * pr(t, t_dbl, .35)))
        q = pr(t, t_dbl + .1, .3)
        if q > 0:
            with at(c, 440, 600, back(q)):
                text(c, "2.0x", 0, 0, 190, TEAL)
        label(c, "PRICE CHANGE  $0", 540, 1235, 50, p=pr(t, t_nev + .1, .25))

    def s8(c, t):                                          # the turn: what to ask
        city(c, 21)
        beam(c, 660, 60, 420, -100, GY, WHITE, .13)
        a = eo(pr(t, t_ask + .1, .35))
        person(c, "boss", mix(mix(700, 945, back(pr(t, t_when - .1, .35))), 1000, a), GY, 560, t, keys(t, [(0, POSE["hips"]), (t_who - .1, POSE["shock"])]), step(t, [(0, "smirk"), (t_who, "shock")]), look=-1, talk=talk(t) if t < t_when else 0, seed=1)
        company(c, 660, GY, 500, 480, t, squash=.35)
        R = 92; rx, ry = 660, GY - 480 * 1.13 * (1 - .09 * .35) - R + 8
        ball(c, rx, ry + 5 * math.sin(t * 2), R, "DEBT", "")
        for s in (-1, 1):
            chain(c, rx + s * 60, ry + 60, 660 + s * 225, GY - 480 * .86, 14, 7)
        person(c, "you", 200, GY, 560, t, keys(t, [(0, POSE["hips"]), (t_ask - .2, ((-.14, -.44), (.33, -.86))), (t_who, ((-.14, -.44), (.36, -.98)))]), step(t, [(0, "flat"), (t_ask, "smirk"), (t_who + .5, "happy")]), look=1, seed=2)
        q = pr(t, t_ask - .15, .25)
        if q > 0:                                          # the magnifier finds the debt
            m = eio(pr(t, t_who - .2, .45))
            X, Y = mix(430, rx, m), mix(760, ry, m)
            hh = hand(200, GY, 560, keys(t, [(0, POSE["hips"]), (t_ask - .2, ((-.14, -.44), (.33, -.86))), (t_who, ((-.14, -.44), (.36, -.98)))]), 1)
            d = math.hypot(X - hh[0], Y - hh[1]) or 1
            poly(c, [hh, (X - (X - hh[0]) / d * 128, Y - (Y - hh[1]) / d * 128)], None, TEAL, 18, close=False)
            disc(c, X, Y, 128 * back(q), None, TEAL, 14); radial(c, X, Y, 125, TEAL, .16)
        b = pr(t, t_lev - .05, .25) * (1 - pr(t, t_when - .1, .2))
        if b > 0:
            text(c, "LEVERAGED", 540, 420, 118, WHITE, b); text(c, "BUYOUT", 540, 540, 118, RED, b)
        q = pr(t, t_who, .25)
        if q > 0:
            with at(c, 540, 350, back(q, 1.2)):
                text(c, "WHO OWES", 0, 0, 104); text(c, "THE DEBT?", 0, 112, 104, TEAL)

    def s9(c, t):                                          # one ask
        curtains(c, "#24140F"); beam(c, 540, 70, 380, -100, GY, RED, .22)
        for i, (s, X, Y) in enumerate((("LBO", 190, 880), ("DCF", 890, 880), ("EBITDA", 200, 1060), ("M&A", 880, 1060))):
            q = pr(t, t_int + i * .10, .22)
            if q > 0:
                with at(c, X, Y + 6 * math.sin(t * 2 + i), back(q), (-.05 if X < 540 else .05)):
                    box(c, -112, -66, 224, 132, 18, "#0E0E12", WHITE, 5); text(c, s, 0, 20, 56)
        person(c, "boss", 540, GY, 680, t, keys(t, [(0, POSE["wide"]), (t_int, POSE["tie"])]), step(t, [(0, "happy"), (t_int + .5, "smirk")]), talk=talk(t), seed=1)
        q = back(pr(t, t_fol - .1, .28), 1.3)
        if q > 0:
            with at(c, 540, 470, q):
                box(c, -215, -72, 430, 118, 59, "#D93A12", "#FF8E6E", 4); text(c, "FOLLOW", 0, 16, 74)
                text(c, "@investmentbankinginterviews", 0, 112, 46)

    sets = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
    # punch-ins: (time, zoom, focus x, focus y); the camera also drifts in slowly on every set
    punch = {0: [(t_pay - .1, 1.10, 560, 960)], 2: [(LAND, 1.05, 700, 800)], 4: [(t_debt, 1.07, 760, 960)],
             8: [(t_who - .2, 1.05, 600, 700)], 7: [(t_dbl, 1.04, 540, 900)]}
    shakes = [(t_pay + .14, 10), (LAND, 22), (t_100b + .3, 12), (t_dbl + .1, 8)]

    def hud(c, t):
        a = pr(t, LAND + .1, .3) * (1 - pr(t, S[7] - .1, .2))
        if a > 0:
            d = debt(t)
            shown = keys(t, [(0, 60), *PAY], .25)
            text(c, "DEBT ON YOUR COMPANY", 130, 266, 38, "#E9E7EE", a, "l")
            text(c, f"${d}M" if d else "$0", 900, 268, 52, "#FF7A55" if d else TEAL, a, "r")
            box(c, 130, 286, 770, 26, 13, "#0E0E12", LINE, 3, a)
            if shown > .5:
                box(c, 134, 290, 762 * shown / 60, 18, 9, RED, None, a=a)
        b = pr(t, t_price - .1, .3) * (1 - pr(t, S[2] - .25, .2))
        text(c, "Simplified example", 540, 300, 40, "#B9B6C6", b, heavy=.01, font="sans500")

    events = [(t_pay - .55, "paper", .5), (t_pay + .14, "stamp", .9), (t_price - .1, "pop", .4), (t_40, "bills", .5), (t_60 - .1, "bills", .5),
              (t_yc - .1, "chain", .4), (LAND, "boom", 1.), (t_cust + .2, "coins", .4), (t_cash + .2, "coins", .4), (t_down, "tick", .5), (t_late, "tick", .5),
              (t_cut, "slash", .5), (t_cut + .22, "slash", .45), (t_shr, "ding", .3), (S[5] + .15, "pop", .4), (t_100b, "pop", .4), (t_100b + .3, "stamp", .9),
              (t_last20 + .2, "coins", .45), (t_keep, "bills", .5), (t_dbl + .1, "chime", .5), (t_nev + .1, "pop", .4), (t_lev, "thud", .7),
              (t_ask - .1, "pop", .35), (t_who, "thud", .7), (t_fol - .08, "pop", .5)] + [(t_int + i * .1, "tick", .4) for i in range(4)]
    return sets, punch, shakes, hud, events


def cover(c):
    """Grid cover: the headline and the art stay inside y 420 to 1500."""
    E.floor(c); radial(c, 540, 820, 760, "#4A2A22", .6)
    text(c, "I'D BUY YOUR", 540, 540, 116); text(c, "COMPANY.", 540, 655, 116)
    company(c, 640, 1400, 560, 520, 1.0)
    box(c, 560, 1010, 330, 240, 10, "#F4F2F8", WHITE, 3)
    text(c, "BILL TO:", 725, 1080, 50, "#17171C")
    with at(c, 725, 1160, 1, -.07):
        box(c, -170, -46, 340, 92, 12, "#F4F2F8", RED, 8); text(c, "THE COMPANY", 0, 17, 44, "#D93A12")
    person(c, "boss", 270, 1410, 680, 1.0, ((-.14, -.44), (.36, -.50)), "smirk", look=1, seed=1)
