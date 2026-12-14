"""Checks every number in Chapter 4 of the Technical Interview Playbook (M&A): 4.1 to 4.50 (batch 6) and 4.51 to 4.69
(batch 7, chapter complete).
For each numeric answer: compute it here, assert the arithmetic, then assert the computed figures appear in the printed
answer. Walk-throughs are asserted to balance. Also asserts that 4.11 keeps the free sample's wording and that 4.15
answers the sample's promised breakeven follow-up. Run from the repo root:
    python3 products/technical-interview-playbook/checks/check_ch04.py"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _common import load, has, close, done, balanced, _fail  # noqa: E402

Q = load(4)
t = 0.25
byid = {q["id"]: q for q in Q.Q}


def f(x, d=2):
    return f"{x:,.{d}f}"


def pct(x, d=1):
    return f"{x * 100:.{d}f}"


def eps_deal(ni_b, sh_b, px_b, ni_t, price, stock=0.0, debt=0.0, debt_r=0.0, cash=0.0, cash_r=0.0, syn_at=0.0,
             extra_at=0.0):
    """pro forma EPS for buyer + target, funded with stock / debt / cash, plus after-tax synergies less extra charges"""
    assert close(stock + debt + cash, price)
    ni = ni_b + ni_t - debt * debt_r * (1 - t) - cash * cash_r * (1 - t) + syn_at - extra_at
    return ni / (sh_b + stock / px_b)


# ---- free-sample wording held (site/static/downloads/technical-interview-playbook-free-sample.pdf) ----
S411 = ("New shares = 300 / 20 = 15. Pro forma EPS = (100 + 20) / 65 = $1.846 versus standalone $2.00. Dilutive by "
        "about 7.7%. The reason: the buyer trades at 10x earnings (a 10% earnings yield) and pays 15x for the target "
        "(a 6.7% yield), so each new share buys less earnings than the average existing share.")
if byid["4.11"]["a"] != S411:
    _fail.append("4.11 answer drifted from the free sample")
if byid["4.11"]["q"] != ("Buyer: net income $100, 50 shares, share price $20. Target: net income $20. The buyer pays "
                         "$300 entirely in new stock. Accretive or dilutive?"):
    _fail.append("4.11 question drifted from the free sample")
if byid["4.11"]["fu"] != "How much in synergies would you need to break even? See 4.15.":
    _fail.append("4.11 follow-up drifted from the free sample")

# 4.5 control premium
assert close(50 / 40 - 1, .25)
has(Q, "4.5", "$40", "$50", "25%")

# 4.9 approval thresholds (stated law, figures only)
has(Q, "4.9", "75%", "50%", "90%")

# 4.10 accretion
assert f((2.10 / 2.00 - 1) * 100, 1) == "5.0"
has(Q, "4.10", "$2.00", "$2.10", "5%")

# 4.11 all stock (sample)
new = 300 / 20
e = eps_deal(100, 50, 20, 20, 300, stock=300)
assert new == 15 and f(e, 3) == "1.846" and pct(1 - e / 2.0) == "7.7"
assert close(20 * 50 / 100, 10) and close(300 / 20, 15) and pct(20 / 300) == "6.7"
has(Q, "4.11", "$100", "$20", "$300", "$1.846", "$2.00", "7.7%", "10%", "6.7%")

# 4.12 cash at 2%
e = eps_deal(100, 50, 20, 20, 300, cash=300, cash_r=.02)
assert close(300 * .02, 6) and close(6 * .75, 4.5) and close(e, 2.31) and pct(e / 2 - 1) == "15.5"
has(Q, "4.12", "$300", "2%", "$6", "$4.50", "$100", "$20", "$115.50", "$2.31", "$2.00", "15.5%")

# 4.13 debt at 6%
e = eps_deal(100, 50, 20, 20, 300, debt=300, debt_r=.06)
assert close(300 * .06, 18) and close(18 * .75, 13.5) and close(e, 2.13) and pct(e / 2 - 1) == "6.5"
has(Q, "4.13", "$300", "6%", "$18", "$13.50", "$100", "$20", "$106.50", "$2.13", "6.5%")

# 4.14 yield shortcut
y_t, c_s, c_d, c_c = 20 / 300, 2.0 / 20, .06 * .75, .02 * .75
assert pct(y_t) == "6.7" and close(c_s, .10) and close(c_d, .045) and close(c_c, .015)
assert c_s > y_t > c_d > c_c   # stock dilutive, debt and cash accretive: matches 4.11 to 4.13
has(Q, "4.14", "$20", "$300", "6.7%", "$2.00", "10%", "6%", "25%", "4.5%", "2%", "1.5%")

# 4.15 breakeven synergies (promised by the sample)
need = 65 * 2.00 - 120
assert close(need, 10) and f(need / .75) == "13.33"
assert close(eps_deal(100, 50, 20, 20, 300, stock=300, syn_at=need), 2.0)
assert close(need / 20, .5)   # follow-up: half the target's net income
has(Q, "4.15", "$2.00", "$130", "$120", "$10", "25%", "$13.33")

# 4.16 half stock, half debt
e = eps_deal(100, 50, 20, 20, 300, stock=150, debt=150, debt_r=.06)
assert close(150 / 20, 7.5) and close(150 * .06, 9) and close(9 * .75, 6.75) and f(113.25 / 57.5) == "1.97"
assert close(e, 113.25 / 57.5) and pct(1 - e / 2) == "1.5"
w = .5 * .10 + .5 * .045
assert close(w, .0725) and w > y_t
s_be = (100 + 20 - .045 * 300 - 100) / (2.0 / 20 - .045)       # stock amount that breaks even, exact
assert close(eps_deal(100, 50, 20, 20, 300, stock=s_be, debt=300 - s_be, debt_r=.06), 2.0)
assert 0.38 < s_be / 300 < 0.41                                  # "roughly 40% stock and 60% debt"
has(Q, "4.16", "$150", "$20", "6%", "$9", "$6.75", "$100", "$113.25", "$1.97", "$2.00", "1.5%", "10%", "4.5%",
    "7.25%", "6.7%", "40%", "60%")

# 4.18 amortisation of a $40 write-up
am = 40 / 10
e = eps_deal(100, 50, 20, 20, 300, stock=300, extra_at=am * .75)
assert am == 4 and close(am * .75, 3) and close(e, 1.80) and close(1 - e / 2, .10)
has(Q, "4.18", "$40", "$4", "$3", "$120", "$117", "$1.80", "10%", "7.7%")

# 4.19 P/E rule
e0 = 100 / 100
e = eps_deal(100, 100, 20, 20, 300, stock=300)
assert close(20 / e0, 20) and close(15 * 20, 300) and close(300 / 20, 15)
assert f(e) == "1.04" and pct(e / e0 - 1) == "4.3"
has(Q, "4.19", "$100", "$20", "$1.00", "$300", "$120", "$1.04", "4.3%")

# 4.20 phased synergies
y1 = eps_deal(100, 50, 20, 20, 300, stock=300, syn_at=16 * .5 * .75)
y2 = eps_deal(100, 50, 20, 20, 300, stock=300, syn_at=16 * .75)
assert close(16 * .5, 8) and close(8 * .75, 6) and close(16 * .75, 12)
assert f(y1) == "1.94" and pct(1 - y1 / 2) == "3.1" and f(y2) == "2.03" and pct(y2 / 2 - 1) == "1.5"
has(Q, "4.20", "$16", "$8", "$6", "$120", "$1.94", "3.1%", "$12", "$2.03", "1.5%")

# 4.22 contribution analysis
assert pct(15 / 65) == "23.1" and pct(20 / 120) == "16.7" and pct(50 / 65) == "76.9" and pct(100 / 120) == "83.3"
has(Q, "4.22", "23.1%", "$20", "$120", "16.7%", "76.9%", "83.3%")

# 4.24 synergy value
at = 30 * .75
v = at / .09
assert close(at, 22.5) and close(v, 250) and close(40 * .75, 30) and close(v - 30, 220) and close(30 * 8.0, 240)
has(Q, "4.24", "$30", "$40", "9%", "25%", "$22.50", "$250", "$220", "8.0x", "$240")

# 4.25 premium vs synergies
prem = 1000 * .30
assert close(prem, 300) and close(prem - 220, 80)
has(Q, "4.25", "$1,000", "30%", "$300", "$220", "$80")

# 4.27 revenue vs cost synergies
assert close(50 * .30, 15)
has(Q, "4.27", "$50", "30%", "$15")

# 4.29 goodwill
assert 1000 - 600 == 400
has(Q, "4.29", "$1,000", "$600", "$400")

# 4.30 write-ups, no tax
assert 600 + 100 + 150 == 850 and 1000 - 850 == 150
has(Q, "4.30", "$1,000", "$600", "$100", "$150", "$850")

# 4.31 deferred tax liability on write-ups (promised by 1.35 and 1.48)
dtl = .25 * 250
ina = 600 + 250 - dtl
assert close(dtl, 62.5) and close(ina, 787.5) and close(1000 - ina, 212.5) and close((1000 - ina) - 150, dtl)
has(Q, "4.31", "$250", "25%", "$62.50", "$600", "$787.50", "$1,000", "$212.50")

# 4.32 unwinding the DTL on the PP&E write-up
dep = 100 / 10
d_ni = -dep * (1 - t)
d_dtl = -dep * t
d_cash = d_ni + dep + d_dtl
assert dep == 10 and close(d_ni, -7.5) and close(d_dtl, -2.5) and close(d_cash, 0)
balanced(d_cash - dep, d_dtl, d_ni)
assert close(100 * t, 25)
has(Q, "4.32", "$100", "$10", "25%", "$2.50", "$7.50", "$0", "$25")

# 4.33 amortisation of $250 of customer relationships
assert close(250 / 10, 25) and close(25 * .75, 18.75)
has(Q, "4.33", "$250", "$25", "$18.75")

# 4.34 non-deductible goodwill impairment
d_ni, d_cash = -50, -50 + 50
assert d_cash == 0
balanced(d_cash - 50, 0, d_ni)
has(Q, "4.34", "$50", "25%")

# 4.35 bargain purchase
assert 560 - 500 == 60
has(Q, "4.35", "$500", "$560", "$60")

# 4.36 old goodwill written off
assert 600 - 100 == 500 and 1000 - 500 == 500 and 1000 - 600 == 400
has(Q, "4.36", "$1,000", "$600", "$100", "$500", "$400")

# 4.37 combined balance sheet, cash deal
gw = 1000 - (900 - 300)
A_, L_, E_ = 3000 - 1000 + 900 + gw, 1800 + 300, 1200
assert gw == 400 and (A_, L_, E_) == (3300, 2100, 1200)
balanced(A_, L_, E_)
has(Q, "4.37", "$3,000", "$1,800", "$1,200", "$1,000", "$900", "$300", "$600", "$400", "$3,300", "$2,100")

# 4.38 debt-funded and stock-funded
Ad, Ld, Ed = 3000 + 900 + 400, 1800 + 300 + 1000, 1200
As, Ls, Es = 3000 + 900 + 400, 1800 + 300, 1200 + 1000
assert (Ad, Ld, Ed) == (4300, 3100, 1200) and (As, Ls, Es) == (4300, 2100, 2200)
balanced(Ad, Ld, Ed); balanced(As, Ls, Es)
has(Q, "4.38", "$1,000", "$3,000", "$900", "$400", "$4,300", "$1,800", "$300", "$3,100", "$1,200", "$2,100",
    "$2,200")

# 4.39 fees
assert close(10 / 5, 2)
has(Q, "4.39", "$20", "$10", "$500", "$2")

# 4.40 inventory step-up sold in year one
d_ni, d_dtl, d_inv = -30 * .75, -30 * .25, -30
d_cash = d_ni + 30 + d_dtl
assert close(d_ni, -22.5) and close(d_dtl, -7.5) and close(d_cash, 0)
balanced(d_cash + d_inv, d_dtl, d_ni)
has(Q, "4.40", "$30", "$7.50", "$22.50", "$0")

# 4.43 exchange ratio
er = 50 / 25
assert er == 2.0 and 40 * er == 80 and 80 * 25 == 2000 == 40 * 50
has(Q, "4.43", "$50", "$25", "2.0", "80", "$2,000")

# 4.44 fixed ratio vs fixed price
p2 = 25 * .9
assert close(p2, 22.5) and close(2.0 * p2, 45) and close(80 * p2, 1800)
assert f(50 / p2) == "2.22" and f(40 * 50 / p2, 1) == "88.9"
has(Q, "4.44", "10%", "$22.50", "$45", "$1,800", "$50", "2.22", "88.9")

# 4.45 premium, TSM at the offer price, transaction value
proceeds = 4 * 25
bought = proceeds / 50
dil = 40 + 4 - bought
eq = dil * 50
assert close(50 / 40 - 1, .25) and proceeds == 100 and bought == 2 and dil == 42 and eq == 2100
assert eq + 400 == 2500 and close(2500 / 250, 10.0)
has(Q, "4.45", "$40", "$50", "$25", "$400", "$250", "25%", "$100", "$2,100", "$2,500", "10.0x")

# 4.46 sources and uses
uses = 2100 + 500 + 50
plug = uses - 1200 - 1000 - 100
assert uses == 2650 and plug == 350 and 500 - 100 == 400
has(Q, "4.46", "$400", "$500", "$100", "$50", "$1,200", "$1,000", "$2,100", "$2,650", "$350")

# 4.47 debt capacity
assert 3.0 * 500 == 1500 and 1500 - 900 == 600
has(Q, "4.47", "$500", "$900", "3.0x", "$1,500", "$600")

# 4.48 earn-out
assert 800 + 120 == 920 and 200 - 120 == 80 and 800 + 200 == 1000
has(Q, "4.48", "$800", "$200", "$120", "$920", "$80", "$1,000")

# 4.50 termination fee
assert close(60 / 2000, .03)
has(Q, "4.50", "$60", "$2,000", "3.0%")

# 4.1 to 4.4, 4.6 to 4.8, 4.17, 4.21, 4.23, 4.26, 4.28, 4.41, 4.42, 4.49 carry no figures

# ================= batch 7: 4.51 to 4.69 =================
def annuity(r, n):
    return (1 - (1 + r) ** -n) / r


# 4.52 asset deal step-up
step = 1000 - 600
ded = step / 15
save = ded * t
pv_step = save * annuity(.10, 15)
assert step == 400 and f(ded) == "26.67" and f(save) == "6.67" and f(annuity(.10, 15)) == "7.61" and f(pv_step) == "50.71"
has(Q, "4.52", "$1,000", "$600", "10%", "$400", "$26.67", "25%", "$6.67", "$50.71")

# 4.54 C corporation: stock sale vs asset sale (double tax)
cg = .20
keep_stock = 1000 - (1000 - 200) * cg
corp_tax = (1000 - 600) * t
dist = 1000 - corp_tax
keep_asset = dist - (dist - 200) * cg
extra_price = (keep_stock - keep_asset) / ((1 - t) * (1 - cg))
extra_step = extra_price / 15 * t * annuity(.10, 15)
assert keep_stock == 840 and corp_tax == 100 and dist == 900 and dist - 200 == 700 and close((dist - 200) * cg, 140)
assert close(keep_asset, 760) and close(keep_stock - keep_asset, 80) and close((1 - t) * (1 - cg), .6)
assert f(extra_price) == "133.33" and f(extra_step) == "16.90" and pv_step + extra_step < extra_price
has(Q, "4.54", "$200", "$600", "$1,000", "25%", "20%", "$800", "$160", "$840", "$400", "$100", "$900", "$700",
    "$140", "$760", "$80", "$133.33", "$0.60", "$50.71", "$16.90", "21%")

# 4.55 Section 382 limit
cap = 500 * .035
assert close(cap, 17.5) and f(200 / cap, 1) == "11.4" and f(cap * t, 3) == "4.375"
has(Q, "4.55", "$200", "$500", "3.5%", "50", "$17.50", "11.4", "25%", "$4.375", "80%")

# 4.56 UK stamp duty on shares
assert close(200 * .005, 1.0)
has(Q, "4.56", "£200m", "0.5%", "£1m", "10%", "12")

# 4.58 two-year accretion test
sh = 100 + 300 / 40
intr = 300 * .06
y1 = (10 - 8 - intr) * (1 - t)
y2 = (20 - 8 - intr) * (1 - t)
e1, e2 = (200 + 30 + y1) / sh, (220 + 33 + y2) / sh
assert sh == 107.5 and intr == 18 and y1 == -12 and y2 == -4.5 and 200 + 30 + y1 == 218 and 220 + 33 + y2 == 248.5
assert f(e1) == "2.03" and f(e2) == "2.31" and pct(e1 / 2.00 - 1) == "1.4" and pct(e2 / 2.20 - 1) == "5.1"
has(Q, "4.58", "$200", "$220", "$40", "$30", "$33", "$600", "6%", "$10", "$20", "$8", "$300", "$18", "$16", "$12",
    "$218", "$2.03", "$2.00", "1.4%", "$6", "$4.50", "$248.50", "$2.31", "$2.20", "5.1%")

# 4.59 foregone interest on cash
assert close(200 * .03, 6) and close(6 * (1 - t), 4.5)
has(Q, "4.59", "$200", "3%", "$6", "$4.50")

# 4.61 merger of equals: contribution and exchange ratio
x = .40 * 100 / (1 - .40)
ratio = x / 80
assert close(200 / 500, .40) and 100 * 45 + 80 * 30 == 6900 and pct(2400 / 6900) == "34.8"
assert f(x) == "66.67" and f(ratio, 4) == "0.8333" and close(ratio * 45, 37.5) and close(37.5 / 30 - 1, .25)
has(Q, "4.61", "$45", "$300", "$30", "$200", "40%", "$500", "$2,400", "$6,900", "34.8%", "66.67", "0.8333",
    "$37.50", "25%")

# 4.62 maximum all-stock price with no year-one dilution
pe = 40 / 2.00
assert pe == 20 and pe * 30 == 600 and 600 / 40 == 15 and close((200 + 30) / 115, 2.00)
ni = 230 + (10 - 8) * (1 - t)
sh_max = ni / 2.00
assert ni == 231.5 and sh_max == 115.75 and close((sh_max - 100) * 40, 630)
has(Q, "4.62", "$40", "$2.00", "20x", "$30", "$600", "15", "$200", "$10", "$8", "$2", "75%", "$1.50", "$231.50",
    "115.75", "15.75", "$630")

# 4.64 carve-out: standalone EBITDA and stranded costs
sa = 50 + 15 - 18
assert sa == 47 and sa * 8 == 376 and 50 * 8 == 400 and 15 - 6 == 9
has(Q, "4.64", "$50", "$15", "$6", "$18", "8.0x", "$47", "$376", "$400", "$9")

# 4.65 minority stake, equity method
assert close(.30 * 50, 15) and close(300 / 15, 20)
has(Q, "4.65", "$300", "30%", "$50", "$15", "20x")

# 4.66 conglomerate discount and spin-off
sotp = 200 * 8 + 100 * 12
mkt = 300 * 8.5
assert sotp == 2800 and mkt == 2550 and sotp - mkt == 250 and pct(1 - mkt / sotp) == "8.9" and 10 * 12 == 120
has(Q, "4.66", "$200", "8.0x", "$100", "12.0x", "8.5x", "$300", "$10", "$1,600", "$1,200", "$2,800", "$2,550",
    "$250", "8.9%", "$120", "$130")

# 4.67 private equity maximum price
ev_x = 140 * 9
eq_x = ev_x - 250
m = 1.2 ** 5
eq0 = eq_x / m
assert ev_x == 1260 and eq_x == 1010 and f(m) == "2.49" and f(eq0) == "405.90" and f(eq0 + 500) == "905.90"
assert f((eq0 + 500) / 100, 1) == "9.1"
has(Q, "4.67", "$100", "$140", "$500", "$250", "9.0x", "20%", "$1,260", "$1,010", "2.49x", "2.49", "$405.90",
    "$905.90", "9.1x")

# 4.68 buy-and-build
assert 100 * 10 + 50 * 6 == 1300 and 150 * 10 == 1500 and 1500 - 1300 == 200
has(Q, "4.68", "$100", "10.0x", "$50", "6.0x", "$1,000", "$300", "$1,300", "$150", "$1,500", "$200")

# 4.51, 4.53, 4.57, 4.60, 4.63 and 4.69 carry no figures
done(Q, 4)
