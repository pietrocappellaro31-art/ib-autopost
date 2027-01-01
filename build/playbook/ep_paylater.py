"""Playbook #3: "If I wanted a free loan, I'd skip the bank. I'd just pay you later." (stretching supplier payments)

Share reason: a viewer who runs a business, or freelances, sends this to the person whose big client pays in ninety days.

Worked numbers (simplified example, round figures, every day counted, steady purchases):
  Goods bought: 1 a day. Paid after 30 days: 30 x 1 = 30 always unpaid. Paid after 90 days: 90 x 1 = 90 unpaid.
  90 - 30 = 60 of cash the buyer has not handed over. Same goods, same price, so cost of goods sold and profit do not move
  (interest it might earn on the cash is left out). Zero interest: trade credit carries no stated rate here; suppliers often answer with
  higher prices, which is the risk in the caption.
  Only once: payables rise from 30 to 90 in the year of the change (+60 of operating cash flow). Held at 90 days, the change next
  year is 0. Going back to 30 days costs the 60 again.
  The move is legal here because the customer ASKS for new terms and the supplier agrees; paying an agreed bill late is another matter.
"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from playbook.engine import *
from playbook import engine as E

SLUG = "playbook-paylater"
LINES = [
    ("If I wanted a free loan, I'd skip the bank. I'd just pay you later.", None),
    ("You sell me $1 million of goods a day.", "You sell me one million dollars of goods a day."),
    ("I used to pay in thirty days. So I owed you $30 million.",
     "I used to pay in thirty days. So I owed you thirty million dollars."),
    ("Now I'm your biggest customer. So I ask for ninety.", None),
    ("Same goods. Same price. Now I owe you $90 million.",
     "Same goods. Same price. Now I owe you ninety million dollars."),
    ("So I keep $60 million more in my bank. Zero interest.",
     "So I keep sixty million dollars more in my bank. Zero interest."),
    ("My profit? It didn't move.", None),
    ("The money came from you. You wait ninety days. Your staff won't.", None),
    ("It's called stretching payables. It only works once.", None),
    ("So when cash jumps and profit doesn't, ask one thing. Who is still waiting to be paid?", None),
    ("Follow for the finance moves interviewers ask about.", None),
]
CAPTION_SPOKEN = {"$1": 1, "$30": 1, "$90": 1, "$60": 1, "million.": 2, "million": 2}
PAUSE = {0: .12, 6: .12, 7: .24, 8: .24, 9: .18}
MUSIC = dict(id="alex-morgan-corporate-business-background-568143", start=15.0)
KEY = {"free", "loan", "bank", "later", "thirty", "$30", "ninety", "$90", "$60", "zero", "profit", "money", "staff", "stretching", "payables", "once", "waiting", "paid", "follow"}

PER_DAY, D0, D1 = 1, 30, 90                                    # the whole Reel reads from these three numbers
OWE0, OWE1 = PER_DAY * D0, PER_DAY * D1
GAIN = OWE1 - OWE0
assert (OWE0, OWE1, GAIN) == (30, 90, 60)
M = lambda v: f"${v}M"
GOLD = "#F2C14E"
is3 = lambda c: hasattr(c, "ops")


# ---------------------------------------------------------------- new props
def bar(c, x, y, w, h, txt, size=34, d=90, a=1.):
    """A polished gold bar, base centre at x, y."""
    c.box(x, y - h / 2, w, h, GOLD, d=d, r=9, mt="metal", a=a); text(c, txt, x, y - h / 2 + size * .36, size, "#4A3206", a)


def belt(c, x0, x1, y, t, speed=170):
    """A conveyor: two rails, turning rollers, a dark belt with moving slats."""
    w = x1 - x0; cx = (x0 + x1) / 2
    c.box(cx, y + 16, w, 32, "#3B3D4A", d=170, r=14, z=40); c.box(cx, y + 26, w + 10, 12, "#D9D7DE", d=12, r=5, z=52)
    n = int(w // 74)
    for i in range(n):
        X = x0 + (i * 74 + t * speed) % (n * 74)
        if X < x1 - 8: c.box(X, y + 1, 7, 5, "#8C8A96", d=160, r=2, z=36, bevel=1)
    for X in (x0 + 40, cx, x1 - 40):
        c.box(X, (y + GY) / 2 + 16, 18, GY - y - 32, "#55586A", d=18, r=3, z=30)
        with c.at(X, y + 16, 62, rot=t * speed / 20): c.disc(0, 0, 15, "#8C8A96", d=10, bevel=3); c.box(0, 0, 22, 5, "#24242D", d=5, r=1, z=3)


def gate(c, x, t, y=None, roll=0., h=560, w=300):
    """PAY DAY as a finish gate on wheels: whoever owns the gate decides when you get there."""
    y = GY if y is None else y
    for s in (-1, 1):
        c.box(x + s * w / 2, y - h / 2 - 20, 30, h - 40, "#F1EEF6", d=30, r=6)
        for i in range(6): c.box(x + s * w / 2, y - 90 - i * 84, 32, 36, RED, d=32, r=4, z=1)
        c.box(x + s * w / 2, y - 46, 120, 20, "#55586A", d=50, r=6, z=10)
        for q in (-1, 1):
            with c.at(x + s * w / 2 + q * 42, y - 24, 40, rot=roll / 24): c.disc(0, 0, 24, "#1B1C25", d=24, bevel=5); c.disc(0, 0, 10, "#D9D7DE", d=6, z=3); c.box(0, 0, 36, 6, "#8C8A96", d=4, r=1, z=4)
    c.box(x, y - h - 20, w + 90, 104, "#C22E0B", d=46, r=14, z=16); c.frame(x, y - h - 20, w + 78, 92, "#FF8E6E", lw=5, d=8, r=12, z=20)
    text_z(c, "PAY DAY", x, y - h + 4, 64, z=22)


def text_z(c, s, x, y, size, col=WHITE, a=1., z=0., em=.5):
    c.text(s, x, y, size, col, a, z=z, em=em)


def hourglass(c, x, y, h, p, sc=1.):
    """Base centre at x, y. p 0 to 1: how much sand has run."""
    w = h * .52
    with c.at(x, y, 0, sc):
        for yy in (-h + h * .035, -h * .035): c.box(0, yy, w * 1.25, h * .07, "#C22E0B", d=w * 1.1, r=8, z=w * .5)
        for s in (-1, 1): c.rod((s * w * .54, -h * .05, w * .3), (s * w * .54, -h * .95, w * .3), h * .018, GOLD, mt="metal")
        c.lathe([(w * .44, -h * .93), (w * .44, -h * .78), (w * .30, -h * .62), (w * .05, -h * .5), (w * .30, -h * .38), (w * .44, -h * .22), (w * .44, -h * .07)], "#CFE3F2", mt="glass", a=.22)
        a, b = 1 - p, p
        if a > .03: c.lathe([(0, -h * .515), (w * .04, -h * .515), (w * .36 * a ** .5, -h * (.52 + .26 * a ** .6)), (0, -h * (.52 + .24 * a ** .6))], GOLD, mt="satin")
        if b > .03: c.lathe([(0, -h * .075), (w * .41, -h * .075), (w * .36 * b ** .5, -h * (.08 + .14 * b)), (0, -h * (.08 + .32 * b))], GOLD, mt="satin")
        if 0 < p < 1: c.rod((0, -h * .5, 0), (0, -h * .1, 0), h * .008, GOLD)


def cal(c, x, y, w, h, n, flip=0., head="DAYS TO PAY", old=None):
    """A tear-off calendar block, centre x, y. flip 0 to 1 lets the top page (showing `old`) swing up and away."""
    c.box(x, y, w, h, "#F4F2F8", d=70, r=14); c.box(x, y - h / 2 + h * .13, w + 6, h * .26, "#C22E0B", d=76, r=14, z=3)
    text_z(c, head, x, y - h / 2 + h * .165, h * .105, z=4)
    for s in (-1, 1): c.ring(x + s * w * .28, y - h / 2 - 4, 15, 6, "#D9D7DE", z=10, mt="metal")
    if flip < 1: c.text(str(n if old is None or flip > 0 else old), x, y + h * .36, h * .56, "#17171C", z=2)
    else: c.text(str(n), x, y + h * .36, h * .56, "#D93A12", z=2)
    if old is not None and 0 < flip < 1:
        with c.at(x + 260 * flip, y - h * .24 - 300 * flip ** 1.4, 60 + 160 * flip, rot=.8 * flip, tilt=-2.1 * flip):
            c.box(0, h * .37, w, h * .74, "#F4F2F8", d=5, r=4, bevel=1); c.text(str(old), 0, h * .60, h * .56, "#17171C", z=1)


def invoice(c, x, y, sc=1., rot=0., big="$1M", title="BILL", late=0., z=110.):
    """The supplier's bill, centre x, y; late 0 to 1 stamps it."""
    with c.at(x, y, z, sc, rot):
        c.box(0, 0, 190, 236, "#F7F5FA", d=8, r=6, bevel=2)
        c.text(title, 0, -66, 46, "#17171C", d=3); c.box(0, -46, 150, 5, "#55555F", d=3, r=1, bevel=.5, z=1)
        c.text(big, 0, 24, 62, "#17171C", d=3)
        for i in range(2): c.box(-20 * i, 62 + i * 24, 130 - 40 * i, 8, "#B9B6C6", d=3, r=2, z=1, bevel=.5)
        if late > 0:
            with c.at(4, 78, 22 + 260 * (1 - eo(late)), 1 + 1.2 * (1 - eo(late)), -.22):
                c.box(0, 0, 236, 84, "#D8330C", d=16, r=10); c.frame(0, 0, 222, 70, "#FFD0C0", lw=5, d=5, r=8, z=2); c.text("LATER", 0, 21, 58, WHITE, z=2, em=.5)


# ---------------------------------------------------------------- what happens on each set
def build(T, S, amp):
    t_free, t_loan, t_skip, t_bank, t_pay, t_later = T(0, "free"), T(0, "loan,"), T(0, "skip"), T(0, "bank."), T(0, "pay"), T(0, "later.")
    t_sell, t_1m, t_day = T(1, "sell"), T(1, "$1"), T(1, "day.")
    t_30, t_days, t_owed, t_o30 = T(2, "thirty"), T(2, "days."), T(2, "owed"), T(2, "$30")
    t_big, t_cust, t_ask, t_90 = T(3, "biggest"), T(3, "customer."), T(3, "ask"), T(3, "ninety.")
    t_goods, t_price, t_now, t_owe, t_o90 = T(4, "goods."), T(4, "price."), T(4, "Now"), T(4, "owe"), T(4, "$90")
    t_60, t_mybank, t_zero = T(5, "$60"), T(5, "bank."), T(5, "Zero")
    t_prof, t_didnt, t_move = T(6, "profit?"), T(6, "didn't"), T(6, "move.")
    t_money, t_from, t_wait, t_n7, t_staff, t_wont = T(7, "money"), T(7, "from"), T(7, "wait"), T(7, "ninety"), T(7, "staff"), T(7, "won't.")
    t_str, t_payb, t_only, t_once = T(8, "stretching"), T(8, "payables."), T(8, "only"), T(8, "once.")
    t_cash, t_p9, t_dont, t_one, t_who, t_wtg, t_paid = T(9, "cash"), T(9, "profit"), T(9, "doesn't,"), T(9, "ask"), T(9, "Who"), T(9, "waiting"), T(9, "paid?")
    t_fol, t_fin = T(10, "Follow"), T(10, "finance")
    talk = lambda t: amp(t)
    KICK = t_free + .10                                        # the bank is gone inside the first 1.2 seconds
    ROLL0, ROLL1 = t_now - .05, t_o90 + .10

    def owed_days(t):                                          # unpaid days behind the gate: 30, then 90
        return mix(D0, D1, eio((t - ROLL0) / (ROLL1 - ROLL0)))

    def s0(c, t):                                              # he kicks the bank out of the picture
        city(c, 7, dim=.5); radial(c, 560, 900, 640, "#4A4A5E", .4)
        q = pr(t, KICK, .75); k = q ** 1.15
        if q < 1:
          with c.at(mix(560, 1900, k), GY - 760 * math.sin(math.pi * min(1, k * .62)), -1500 * k, 1, 2.6 * k):
              bank(c, 0, 0, 480, 590)
              if t < KICK + .2:
                with c.at(0, -30, 130, rot=-.05): c.box(0, -60, 286, 84, "#24242D", d=20, r=10); c.frame(0, -60, 276, 74, "#E9E7EE", lw=4, d=6, r=9, z=2); c.text("INTEREST", 0, -43, 50, WHITE, z=2, em=.5)
        for i in range(7):                                     # dust where it stood
            p = pr(t, KICK, .55)
            if 0 < p < 1: disc(c, 560 + (i - 3) * 74 * (1 + .5 * p), GY - 16 - 60 * p, 18 + 24 * p, G5, a=.35 * (1 - p))
        hit = math.sin(math.pi * pr(t, KICK - .12, .34))
        bx = mix(170, 290, eio(pr(t, KICK - .22, .2))) + 60 * eio(pr(t, t_bank + .1, .5))
        person(c, "boss", bx, GY, 620, t, keys(t, [(0, POSE["hips"]), (KICK - .22, ((-.26, -.50), (.36, -.66))), (t_bank, POSE["wide"]), (t_pay - .15, ((-.14, -.44), (.34, -.86))), (t_later + .16, ((-.14, -.44), (.36, -.60)))], .16),
               step(t, [(0, "smirk"), (KICK, "laugh"), (t_pay - .2, "smirk")]), look=1, talk=talk(t), seed=1, lean=.16 * hit, z=20)
        yx = 900 - 90 * eio(pr(t, t_bank + .05, .45))
        person(c, "you", yx, GY, 500, t, keys(t, [(0, POSE["present_l"]), (KICK, POSE["shock"]), (t_bank + .05, ((-.33, -.66), (.14, -.44)))], .18),
               step(t, [(0, "happy"), (KICK, "shock"), (t_bank + .1, "happy"), (t_later, "shock")]), look=-1, seed=2, walk=yx if t_bank < t < t_bank + .5 else None)
        a = back(pr(t, t_bank + .02, .22), 1.3)                # the bill held out, then stamped
        if a > 0: invoice(c, 615, GY - 410, a * 1.22, .03 * math.sin(t * 3), late=pr(t, t_later - .05, .16))

    def s1(c, t):                                              # a crate a day
        panels(c)
        company(c, 190, GY, 360, 430, t, sign="YOUR SHOP")
        c.box(1010, GY - 320, 320, 640, "#3A1710", d=260, r=10, z=-60); c.box(905, GY - 190, 130, 250, "#0B0B10", d=20, r=6, z=-40)
        c.box(930, GY - 560, 250, 84, "#C22E0B", d=30, r=10, z=-30); text_z(c, "MY SHOP", 930, GY - 543, 46, z=-29)
        y = GY - 150; belt(c, 250, 900, y, t)
        for i in range(-1, 9):                                 # one crate a beat
            X = 200 + (t - S[1]) * 170 + 205 - i * 205
            if 245 < X < 880: crate(c, X, y, 142, 124, "$1M", 46, a=min(1, (X - 245) / 40, (880 - X) / 40))
        person(c, "you", 335, GY, 480, t, keys(t, [(0, POSE["present_r"]), (t_1m, POSE["up"]), (t_day, POSE["present_r"])]), "happy", look=1, seed=2, z=-90)
        person(c, "boss", 745, GY, 620, t, keys(t, [(0, POSE["rub"]), (t_day - .1, POSE["present_l"])]), "smirk", look=-1, talk=talk(t), seed=1, z=-90)
        n = 1 + int(max(0, t - S[1]) / .42)
        label(c, f"{M(PER_DAY)} A DAY", 520, 500, 72, "#5A1607", RED, p=pr(t, t_1m - .05, .22))
        label(c, f"DAY {n}", 520, 640, 46, p=pr(t, S[1] - .1, .2))

    def s2(c, t):                                              # thirty unpaid bills on the wall
        panels(c); radial(c, 520, 780, 620, "#4A2A22", .5)
        c.box(520, 715, 800, 600, "#2A2B37", d=40, r=18, z=-150); c.frame(520, 715, 790, 590, "#8C8A96", lw=8, d=12, r=16, z=-146)
        t0, t1 = S[2] - .05, t_days + .15
        for i in range(D0):
            q = pr(t, mix(t0, t1, i / D0), .2)
            x, y = 187 + (i % 6) * 133, 490 + (i // 6) * 112
            c.box(x, y, 118, 98, "#1B1C25", d=8, r=8, z=-142)
            if q > 0:
                hot = pr(t, mix(t_owed - .1, t_o30 + .1, i / D0), .15)
                with c.at(x, y, -128 + 200 * (1 - eo(q)), 1, .05 * math.sin(i * 7), tilt=-1.2 * (1 - eo(q))):
                    c.box(0, 0, 112, 90, E.mix_hex("#E4E1EA", "#D8330C", hot), d=12, r=7); c.text("$1M", 0, 14, 40, WHITE if hot > .5 else "#17171C", z=1)
        person(c, "you", 185, GY, 390, t, keys(t, [(0, POSE["present_r"]), (t_days, POSE["hips"]), (t_o30, ((-.14, -.44), (.20, -1.0)))]), step(t, [(0, "happy"), (t_o30, "flat")]), look=1, seed=2, z=40)
        person(c, "boss", 870, GY, 500, t, keys(t, [(0, POSE["hips"]), (t_30 - .2, POSE["point_l"]), (t_owed - .2, POSE["wide"]), (t_o30, POSE["present_l"])]), "smirk", look=-1, talk=talk(t), seed=1, z=40)
        label(c, f"{D0} DAYS", 520, 1120, 64, p=pr(t, t_30 - .05, .2) * (1 - pr(t, t_owed - .15, .12)))
        label(c, f"I OWE {M(OWE0)}", 520, 1120, 72, "#5A1607", RED, p=pr(t, t_o30 - .05, .22))

    def s3(c, t):                                              # he is too big to refuse
        curtains(c); beam(c, 420, 70, 430, -100, GY, WHITE, .13)
        g = eio(pr(t, t_big - .15, .55)); h = mix(560, 890, g)
        person(c, "boss", mix(360, 330, g), GY, h, t, keys(t, [(0, POSE["hips"]), (t_big, POSE["wide"]), (t_ask - .1, ((-.14, -.44), (.30, -.62)))], .25), step(t, [(0, "smirk"), (t_big, "laugh"), (t_ask, "smirk")]), look=1, talk=talk(t), seed=1, z=-40)
        sh = 12 * math.sin(t * 40) * (0 < t - t_big - .3 < .3)
        person(c, "you", 850 + sh, GY, mix(470, 360, g), t, keys(t, [(0, POSE["hips"]), (t_big, POSE["shock"]), (t_90 + .15, POSE["up"])]), step(t, [(0, "flat"), (t_big, "shock")]), look=-1, seed=2)
        fl = pr(t, t_90 - .34, .38)
        p = back(pr(t, t_cust + .1, .28), 1.3)
        if p > 0:
            with c.at(650, 735, 140, p): cal(c, 0, 0, 320, 310, D1, fl, old=D0)
        if g > .3: label(c, "BIGGEST CUSTOMER", 455, 400, 52, "#5A1607", RED, p=pr(t, t_cust - .1, .22))

    def s4(c, t):                                              # the signature: pay day rolls away
        city(c, 23)
        d = owed_days(t); run = (d - D0) * 46                  # the world scrolls under the chase
        v = D0 < d < D1 - .5
        for k in range(0, 121, 10):                            # the road, a post every ten days
            X = 822 + (k - D0) * 46 - run
            if -260 < X < 1340:
                maj = k in (0, 30, 60, 90)
                c.box(X, GY - 6, 12 if not maj else 20, 12, "#8C8A96" if not maj else RED, d=420, r=3, z=180)
                if maj:
                    c.rod((X, GY, 90), (X, GY - 250, 90), 8, "#D9D7DE"); c.box(X, GY - 290, 180, 84, "#24242D", d=20, r=10, z=112); text_z(c, f"DAY {k}", X, GY - 273, 48, z=113)
        gate(c, 620, t, roll=run, h=590, w=290)
        hop = 10 * abs(math.sin(t * 13)) if v else 0
        person(c, "boss", 640, GY - 60, 470, t, keys(t, [(0, POSE["hips"]), (t_price + .2, POSE["wide"]), (ROLL0, ((-.30, -.66), (.29, -.66))), (ROLL1, POSE["up"])], .2), step(t, [(0, "smirk"), (ROLL0, "laugh")]), look=-1, talk=talk(t) if t < ROLL0 else 0, seed=1, z=40, bounce=hop * .4)
        c.box(620, GY - 52, 280, 18, "#55586A", d=120, r=5, z=70)
        person(c, "you", mix(230, 205, pr(t, ROLL0, .4)), GY, 490, t, keys(t, [(0, POSE["hips"]), (t_price, POSE["present_r"]), (ROLL0, ((.04, -.58), (.37, -.72))), (ROLL1 + .15, POSE["shock"])], .2), step(t, [(0, "flat"), (ROLL0, "shock"), (ROLL1 + .15, "tired")]), look=1, seed=2, walk=run * .9 if v else None, lean=.13 if v else 0, bounce=hop)
        a = 1 - pr(t, ROLL0 - .1, .15)
        label(c, "SAME GOODS", 290, 430, 50, p=pr(t, t_goods - .1, .2) * a); label(c, "SAME PRICE", 690, 430, 50, p=pr(t, t_price - .1, .2) * a)
        if t > ROLL0: label(c, f"I OWE {M(int(round(d)) * PER_DAY)}", 520, 480, 84, "#5A1607", RED, p=pr(t, ROLL0, .2))
        if v:
            for i in range(8):
                X = (i * 190 - run * 1.6) % 1500 - 200; c.rod((X, 620 + (i * 97) % 560, 120), (X + 170, 620 + (i * 97) % 560, 120), 2.5, WHITE, a=.35, mt="light")

    def s5(c, t):                                              # the money he didn't hand over
        panels(c); radial(c, 560, 850, 640, "#5A4A1E", .55)
        n = GAIN // 10; x0 = 560; bh = 92
        c.box(x0, GY - 15, 470, 30, "#55586A", d=300, r=8, z=110)
        top = 0
        for i in range(n):
            t0 = t_60 - .30 + i * .13; q = pr(t, t0, .22)
            if q > 0:
                row, col = i // 2, i % 2; y = GY - 32 - row * bh - 430 * (1 - eo(q)) ** 2
                with c.at(x0 + (col - .5) * 196, y, 60, 1, (1 - eo(q)) * .5): bar(c, 0, 0, 186, bh - 8, M(10), 46, d=150)
                top = max(top, row + 1) if q >= 1 else top
        lift = bh * keys(t, [(0, 0)] + [(t_60 - .30 + r * 2 * .13 + .1, r + 1) for r in range(3)], .16)
        with c.at(x0, GY - 200, 0):                            # the vault: a glass box with steel corners
            c.box(0, 0, 430, 340, "#BFD9EA", d=10, r=10, z=150, a=.07, mt="glass")
            for s in (-1, 1): c.rod((s * 222, 170, 150), (s * 222, -170, 150), 9, "#D9D7DE", mt="metal")
            c.rod((-222, -170, 150), (222, -170, 150), 9, "#D9D7DE", mt="metal")
        up = eio(pr(t, t_mybank - .2, .4))
        person(c, "boss", mix(185, 185, up), GY, 620, t, keys(t, [(0, POSE["rub"]), (t_60, POSE["present_r"]), (t_mybank, ((-.14, -.44), (.33, -.72))), (t_zero, POSE["up"])]), step(t, [(0, "smirk"), (t_zero, "laugh")]), look=1, talk=talk(t), seed=1)
        yy = 905
        person(c, "you", yy, GY, 430, t, keys(t, [(0, POSE["present_l"]), (t_60, POSE["shock"]), (t_zero, POSE["hips"])]), step(t, [(0, "flat"), (t_60, "shock"), (t_zero, "sad")]), look=-1, seed=2, z=-60)
        label(c, f"+{M(GAIN)} IN MY BANK", 540, 560, 64, "#5A1607", RED, p=pr(t, t_60 + .10, .22))
        label(c, f"{GAIN} more days x {M(PER_DAY)}", 530, 440, 48, p=pr(t, S[5] - .05, .2))
        for i in range(12):                                    # a coin for every five of those days
            p = pr(t, t_60 + .75 + i * .11, .55)
            if 0 < p < 1: coin(c, x0 - 150 + (i * 83) % 300, mix(600, GY - 330, p ** 2), 30, spin=t * 8 + i)
        q = back(pr(t, t_zero - .05, .24), 1.5)
        if q > 0:
            with c.at(560, 800, 190, q, -.07): c.disc(0, 0, 118, "#F4F2F8", d=34, bevel=9); c.ring(0, 0, 104, 6, "#D93A12", z=2); c.text("0%", 0, 20, 104, "#D93A12", z=2); c.text("INTEREST", 0, 62, 34, "#17171C", z=2)

    def s6(c, t):                                              # one tube fills, the other will not budge
        curtains(c)
        for X in (330, 760): beam(c, X, 40, 190, -100, GY, WHITE, .10)
        fill = eio(pr(t, S[6] - .25, .55)); jolt = 7 * math.sin(t * 60) * (t_didnt - .05 < t < t_didnt + .3)
        for X, s, col, lv, big in ((330, "CASH", GOLD, mix(.16, .92, fill), f"+{M(GAIN)}"), (760, "PROFIT", TEAL, .42, "+$0")):
            j = jolt if s == "PROFIT" else 0
            c.box(X, GY - 50, 260, 100, "#2A2B37", d=180, r=12, z=60); text_z(c, s, X, GY - 32, 54, z=61)
            H0 = 470; y1 = GY - 104
            c.cone((X + j, y1, -30), (X + j, y1 - H0 * lv, -30), 74, 74, col, mt="metal" if s == "CASH" else "satin")
            c.cone((X + j, y1, -30), (X + j, y1 - H0, -30), 90, 90, "#CFE3F2", mt="glass", a=.18)
            c.ring(X + j, y1 - H0, 1, .5, WHITE)
            for k in range(1, 6): c.box(X + j + 78, y1 - H0 * k / 6, 30, 5, "#E9E7EE", d=5, r=1, z=46, bevel=1)
            label(c, big, X, 610, 74, "#5A1607" if s == "CASH" else "#0E0E12", RED if s == "CASH" else LINE, p=pr(t, (S[6] - .1) if s == "CASH" else t_prof, .2))
        person(c, "boss", 545, GY, 560, t, keys(t, [(0, POSE["present_l"]), (t_prof - .1, POSE["present_r"]), (t_didnt - .15, ((-.14, -.44), (.27, -.84))), (t_didnt, ((-.14, -.44), (.27, -.50))), (t_move + .1, POSE["wide"])], .12), step(t, [(0, "laugh"), (t_prof, "flat"), (t_move, "smirk")]), look=step(t, [(0, -1), (t_prof - .1, 1)]), talk=talk(t), seed=1)

    def s7(c, t):                                              # your till, your payroll
        city(c, 52, dim=.25)
        dark = pr(t, t_wait, .4)
        company(c, 470, GY, 640, 620, t, lit=mix(1, .12, dark), sign="YOUR SHOP", door=False)
        lvl = mix(1, .0, eio(pr(t, t_money - .1, t_wait - t_money + .1)))
        sx = mix(185, -330, eio(pr(t, t_wait - .1, .5)))       # the Dealmaker leaves with the coins
        jx = mix(590, 285, eio(pr(t, t_wait + .05, .45))); jy = GY - 20
        person(c, "you", jx - 165, GY, 480, t, keys(t, [(0, POSE["present_l"]), (t_from, POSE["shock"]), (t_wait + .3, POSE["hips"]), (t_staff, POSE["present_r"]), (t_wont, POSE["up"])]), step(t, [(0, "flat"), (t_from, "shock"), (t_wait + .3, "tired"), (t_wont - .1, "shock")]), look=step(t, [(0, -1), (t_staff - .2, 1)]), seed=2, z=-30)
        with c.at(jx, jy, 110):                                # the glass till
            c.box(0, 10, 220, 24, "#55586A", d=180, r=6, z=10)
            for i in range(18):
                if i < 18 * lvl - .01: c.disc(((i * 37) % 130) - 65, -12 - (i // 3) * 24, 34, GOLD, d=14, z=-20 - (i % 3) * 34, mt="metal")
            c.cone((0, 0, -60), (0, -190, -60), 96, 96, "#CFE3F2", mt="glass", a=.20); c.ring(0, -190, .5, .2, WHITE)
        if sx > -300:
            person(c, "boss", sx, GY, 620, t, keys(t, [(0, ((-.14, -.44), (.30, -.70))), (t_from + .1, POSE["hold"])]), "laugh", look=1, seed=1, talk=talk(t), walk=sx if t > t_wait - .1 else None, z=40)
            for i in range(14):
                p = pr(t, t_money - .05 + i * .065, .5)
                if 0 < p < 1: coin(c, mix(jx, sx + 180, p), mix(jy - 170, GY - 440, p) - 300 * math.sin(math.pi * p), 30, spin=t * 9 + i)
        label(c, f"{D1} DAYS", 300, 490, 64, p=pr(t, t_n7 - .05, .2) * (1 - pr(t, t_staff - .1, .1)))
        for i, (w, X) in enumerate((("c3", 560), ("c1", 720), ("c2", 870))):           # payday for the staff is Friday
            q = eio(pr(t, t_staff - .42 + i * .08, .4)); xx = X + 620 * (1 - q)
            if q > 0: person(c, w, xx, GY, 500 - 20 * i, t, keys(t, [(0, POSE["hips"]), (t_staff + .05 + i * .07, ((-.33, -.64), (.14, -.44)))], .16), step(t, [(0, "flat"), (t_wont - .05, "angry")]), look=-1, seed=5 + i, walk=xx if q < 1 else None, z=-20 + 45 * i, bounce=14 * abs(math.sin((t - t_wont) * 9 + i)) if t > t_wont else 0)
        label(c, "WAGES: FRIDAY", 560, 490, 66, "#5A1607", RED, p=pr(t, t_staff - .02, .2), rot=-.03)

    def s8(c, t):                                              # a rubber band, pulled once
        panels(c); beam(c, 500, 80, 430, -100, GY, WHITE, .13)
        yb = GY - 330; x0 = 215; snap = t_once - .02
        pull = eio(pr(t, t_str - .25, .75)); bx = mix(520, 790, pull) + 26 * eio(pr(t, t_only - .1, .5)) + (7 * math.sin(t * 46) if t_only < t < snap else 0)
        c.cone((x0, GY, 0), (x0, yb - 50, 0), 34, 28, "#55586A"); c.ball(x0, yb - 52, 34, "#D9D7DE", mt="metal"); c.cone((x0, GY, 0), (x0, GY - 26, 0), 90, 80, "#3B3D4A")
        fx = eo(pr(t, snap, .3))
        hxx = bx - .30 * 600
        if t < snap:
            th = mix(15, 7, pull)
            for s in (-1, 1): c.rod((x0, yb + s * 20, 30), (hxx, yb + s * 8, 60), th, "#FF6A40", mt="gloss")
            c.ring(x0, yb, 30, th, "#FF6A40", mt="gloss")
        else:                                                  # it snaps
            for i in range(9):
                an = i * 2.3; d = 60 + 420 * fx; X, Y = 420 + math.cos(an) * d * .8, yb - 60 + math.sin(an) * d * .6 + 420 * pr(t, snap, .7) ** 2
                if Y < GY: c.rod((X, Y, 80), (X + 46 * math.cos(an * 2 + t * 9), Y + 46 * math.sin(an * 2 + t * 9), 100), 9, "#FF6A40", mt="gloss")
        fall = eo(pr(t, snap, .35))
        person(c, "boss", bx - 30 * fall, GY, 600, t, keys(t, [(0, ((-.30, -.56), (-.22, -.52))), (snap, POSE["up"])], .12), step(t, [(0, "smirk"), (t_only, "angry"), (snap, "shock")]), look=-1, talk=talk(t) if t < snap else 0, seed=1, lean=.14 * pull + .30 * fall)
        p = pr(t, t_str - .05, .2)
        if p > 0: text(c, "STRETCHING", mix(480, 500, pull), 472, mix(84, 118, pull), WHITE, p)
        if t > t_payb - .1: text(c, "PAYABLES", 500, 590, 118, "#FF6A40", pr(t, t_payb - .1, .15))
        label(c, f"THIS YEAR  +{M(GAIN)}", 380, 712, 46, "#5A1607", RED, p=pr(t, t_only - .25, .2)); label(c, "NEXT YEAR  +$0", 380, 808, 46, p=pr(t, t_once - .05, .2))

    def s9(c, t):                                              # the turn: the report is a door
        city(c, 61); beam(c, 560, 60, 430, -100, GY, WHITE, .12)
        op = eio(pr(t, t_who - .12, .55)); W2, H2 = 500, 690; x0 = 360; cx = x0 + W2 / 2
        # behind the door: everyone who has not been paid
        c.box(cx, GY - H2 / 2, W2 + 50, H2 + 40, "#0C1512", d=20, r=12, z=-420); c.frame(cx, GY - H2 / 2, W2 + 40, H2 + 30, "#D9D7DE", lw=18, d=60, r=12, z=-40)
        if op > .02:
            c.glow(cx, GY - 380, 430, TEAL, .5 * op, z=-400)
            for i, (w, X, h, z) in enumerate((("landlord", 430, 520, -300), ("c3", 560, 500, -290), ("c2", 690, 505, -300), ("c1", 790, 480, -260), ("c1", 480, 430, -170), ("c2", 625, 420, -150), ("c3", 755, 425, -160))):
                person(c, w, X, GY, h, t, ((-.10, -.60), (.14, -.44)) if i > 3 else "hips", step(t, [(0, "flat"), (t_paid, "angry")]), look=-.4, seed=3 + i, z=z, bounce=(10 * abs(math.sin(t * 7 + i * 1.3)) if t > t_wtg else 0))
                if i > 3: invoice(c, X - 40, GY - 275, .52 * back(pr(t, t_who + .12 + .08 * (i - 4), .25)), .05 * math.sin(t * 5 + i), z=-60)
        with c.at(x0 + W2, GY, 0, turn=2.0 * op):             # the page swings on its right edge
            c.box(-W2 / 2, -H2 / 2, W2, H2, "#F4F2F8", d=22, r=10); 
            c.box(-W2 / 2, -H2 + 62, W2, 104, "#C22E0B", d=26, r=10, z=2); text_z(c, "THE REPORT", -W2 / 2, -H2 + 82, 58, z=3)
            for yy, s, v, col, t0 in ((-430, "CASH", f"+{M(GAIN)}", "#1E8A74", t_cash), (-250, "PROFIT", "+$0", "#17171C", t_p9)):
                q = pr(t, t0 - .05, .2); c.text(s, -W2 + 44, yy, 52, "#17171C", anchor="l", z=1); c.box(-W2 / 2, yy + 34, W2 - 80, 4, "#B9B6C6", d=3, r=1, z=1, bevel=.5)
                if q > 0: c.text(v, -44, yy, 70, col, anchor="r", z=1)
            c.ball(-W2 + 34, -H2 * .18, 18, GOLD, z=26, mt="metal")
        reach = eio(pr(t, t_one - .1, .3))
        person(c, "you", mix(185, 215, reach), GY, 540, t, keys(t, [(0, POSE["hips"]), (t_cash, POSE["present_r"]), (t_one - .05, ((-.14, -.44), (.33, -.34))), (t_who + .1, POSE["present_r"])], .22), step(t, [(0, "flat"), (t_one, "smirk"), (t_wtg, "happy")]), look=1, seed=2, z=70)
        person(c, "boss", 955, GY, 560, t, keys(t, [(0, POSE["hips"]), (t_who, POSE["shock"])], .2), step(t, [(0, "smirk"), (t_who, "shock")]), look=-1, talk=talk(t) if t < t_one else 0, seed=1, z=-160)
        q = back(pr(t, t_who - .05, .25), 1.2)
        if q > 0:
            with c.at(520, 380, 200, q): text_z(c, "WHO IS STILL", 0, 0, 96); text_z(c, "WAITING?", 0, 112, 116, TEAL)

    def s10(c, t):                                             # pay day arrives
        panels(c); beam(c, 540, 70, 380, -100, GY, RED, .2)
        gx = 540; gate(c, gx, t, h=560, w=520, roll=0)
        person(c, "boss", 395, GY, 540, t, keys(t, [(0, POSE["wide"]), (t_fin - .1, ((-.14, -.44), (.33, -.58)))]), step(t, [(0, "happy"), (t_fin + .5, "smirk")]), look=.5, talk=talk(t), seed=1, z=20)
        q = eio(pr(t, t_fin, .4))
        person(c, "you", 712, GY, 470, t, keys(t, [(0, POSE["hips"]), (t_fin, ((-.33, -.62), (.14, -.44)))]), step(t, [(0, "flat"), (t_fin + .1, "happy")]), look=-.5, seed=2, z=20, bounce=26 * abs(math.sin((t - t_fin) * 8)) if t > t_fin + .55 else 0)
        if q > 0:                                              # the viewer's win: paid
            hop = 26 * abs(math.sin((t - t_fin) * 8)) if t > t_fin + .55 else 0
            for i in range(4): money(c, mix(510, 566, q), GY - 318 - i * 46 - hop, 120, 44, mine=False, txt="$1M")
        for i, (s, X, Y) in enumerate((("DPO", 172, 930), ("DSO", 880, 960), ("DIO", 172, 1120))):
            tag(c, s, X, Y, 42, pr(t, t_fin + .25 + i * .12, .22), .07 * math.sin(t * 2.6 + i), string=-200 if i < 2 else 965)
        q = back(pr(t, t_fol - .1, .28), 1.3)
        if q > 0:
            with c.at(540, 420, 40, q):
                c.box(0, -14, 430, 118, "#D93A12", d=40, r=59); text_z(c, "FOLLOW", 0, 14, 74, z=2); text_z(c, "@investmentbankinginterviews", 0, 112, 46)

    sets = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
    punch = {0: [(KICK, 1.04, 520, 1000), (t_later, 1.05, 600, 950)], 2: [(t_o30, 1.03, 520, 900)], 3: [(t_90, 1.05, 620, 900)], 4: [(ROLL1, 1.05, 560, 950)],
             5: [(t_zero, 1.05, 560, 900)], 6: [(t_didnt, 1.05, 760, 950)], 7: [(t_wont, 1.04, 640, 1000)], 8: [(t_once, 1.05, 600, 950)], 9: [(t_who, 1.04, 580, 900)]}
    shakes = [(KICK, 16), (t_later + .08, 10), (t_big + .15, 12), (t_90 + .1, 8), (ROLL1, 9), (t_zero, 8), (t_didnt, 8), (t_once, 14), (t_who, 8)]

    def hud(c, t):
        """The meter: unpaid bills in days, always days x $1M. The teal notch is the thirty days of before."""
        a = pr(t, t_o30 - .05, .25) * (1 - pr(t, S[9] - .35, .2))
        if a > 0:
            d = owed_days(t) if t > ROLL0 else D0; k = 762 / 100
            text(c, "BILLS I HAVEN'T PAID", 130, 266, 38, "#E9E7EE", a, "l")
            text(c, M(int(round(d)) * PER_DAY), 900, 268, 52, "#FF7A55", a, "r")
            box(c, 130, 286, 770, 26, 13, "#0E0E12", LINE, 3, a)
            if d > 1:
                box(c, 134, 290, min(d, D0) * k, 18, 9, "#E9E7EE", None, a=a)
            if d > D0 + 1:
                box(c, 134 + D0 * k + 3, 290, (d - D0) * k, 18, 9, RED, None, a=a)
            if t > ROLL0:
                poly(c, [(134 + D0 * k, 276), (134 + D0 * k, 322)], None, TEAL, 6, a, close=False)
                text(c, "30 days", 134 + D0 * k, 356, 34, TEAL, a, heavy=.02); text(c, "90 days", 134 + D1 * k - 20, 356, 34, "#FF7A55", a * pr(t, ROLL1 - .1, .2), heavy=.02)
        b = max(pr(t, S[1] - .1, .3) * (1 - pr(t, t_o30 - .35, .2)), pr(t, S[9] + .05, .3) * (1 - pr(t, t_who - .3, .15)))
        text(c, "Simplified example, round numbers", 520, 296, 38, "#B9B6C6", b, heavy=.01, font="sans500")

    events = [(KICK, "boom", .9), (KICK + .03, "slash", .6), (t_bank + .02, "paper", .6), (t_later + .06, "stamp", .9),
              *[(S[1] + i * .42, "thud", .28) for i in range(6)], (t_1m, "ding", .35),
              *[(mix(S[2] - .05, t_days + .15, i / 10), "tick", .35) for i in range(10)], (t_30, "pop", .4), (t_o30, "stamp", .7),
              (t_big - .1, "boom", .6), (t_cust + .1, "pop", .4), (t_90 - .32, "paper", .8), (t_90 + .05, "thud", .6),
              (t_goods - .1, "pop", .35), (t_price - .1, "pop", .35), (ROLL0, "chain", .6), *[(mix(ROLL0, ROLL1, i / 7), "tick", .4) for i in range(7)], (ROLL1, "boom", .6),
              *[(t_60 - .12 + i * .13, "thud", .42) for i in range(6)], (t_60 + .4, "coins", .4), (t_60 + 1.1, "coins", .35), (t_zero, "stamp", .8),
              (S[6] - .1, "coins", .35), (t_didnt, "thud", .7), (t_move, "tick", .4),
              (t_money, "coins", .5), (t_from, "coins", .4), (t_staff - .05, "stamp", .6), (t_wont, "thud", .5),
              (t_str - .2, "chain", .4), (t_payb - .1, "thud", .5), (t_once - .02, "slash", .9), (t_once, "boom", .6),
              (t_cash, "pop", .4), (t_p9, "pop", .35), (t_who - .1, "chain", .5), (t_who + .1, "chime", .45), (t_paid, "thud", .5),
              (t_fol - .08, "pop", .5), (t_fin, "bills", .5), (t_fin + .25, "tick", .4), (t_fin + .49, "tick", .4)]
    return sets, punch, shakes, hud, events


def cover(c):
    """Grid cover: the headline and the art stay inside y 420 to 1500."""
    panels(c); radial(c, 560, 900, 760, "#4A2A22", .6)
    text(c, "YOUR MONEY,", 540, 530, 118); text(c, "MY FREE LOAN.", 540, 648, 118, "#FF6A40")
    gate(c, 690, 1.0, y=1400, h=560, w=300)
    person(c, "boss", 700, 1340, 470, 1.0, ((-.30, -.66), (.29, -.66)), "laugh", look=-1, seed=1, z=40)
    c.box(690, 1348, 290, 18, "#55586A", d=120, r=5, z=70)
    person(c, "you", 270, 1400, 520, 1.0, ((.04, -.58), (.37, -.72)), "shock", look=1, seed=2, walk=330, lean=.13)
