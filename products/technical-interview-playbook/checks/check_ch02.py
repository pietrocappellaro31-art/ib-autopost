"""Checks every number in Chapter 2 of the Technical Interview Playbook (enterprise value and equity value).
For each numeric answer: compute it here, assert the arithmetic, then assert the computed figures appear in the printed
answer. Also asserts that 2.1 and 2.17 keep the free sample's wording. Run from the repo root:
    python3 products/technical-interview-playbook/checks/check_ch02.py"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _common import load, has, close, done, _fail  # noqa: E402

Q = load(2)
t = 0.25
byid = {q["id"]: q for q in Q.Q}


def ev(equity, debt=0, pref=0, nci=0, cash=0, investments=0, other=0):
    return equity + debt + pref + nci - cash - investments + other


def tsm(basic, price, tranches):
    """treasury stock method; tranches = [(count, strike)]; out-of-the-money tranches ignored"""
    new = 0.0
    for n, k in tranches:
        if k < price:
            new += n - n * k / price
    return basic + new


def fmt(x, d=2):
    return f"{x:.{d}f}"


# ---- free-sample wording held (site/static/downloads/technical-interview-playbook-free-sample.pdf) ----
s21 = byid["2.1"]["a"]
for frag in ("share price times diluted shares", "net of non-operating assets such as excess cash",
             "(net income, EPS, book value)"):
    if frag not in s21:
        _fail.append(f"2.1 drifted from the free sample: '{frag}'")
if "Net new shares = 4. Diluted shares = 104." not in byid["2.17"]["a"]:
    _fail.append("2.17 drifted from the free sample")

# 2.3
eq = 20 * 100; e = ev(eq, debt=500, cash=200)
assert (eq, e) == (2000, 2300) and e - eq == 300
has(Q, "2.3", "$20", "$500", "$200", "$2,000", "$2,300", "$300")

# 2.4 house
assert 500 - 400 == 100 and 550 - 400 == 150
assert close((550 - 500) / 500, 0.10) and close((150 - 100) / 100, 0.50)
has(Q, "2.4", "$500", "$400", "$100", "$550", "$150", "10%", "50%")

# 2.6 negative EV
assert ev(300, debt=50, cash=500) == -150
has(Q, "2.6", "$300", "$50", "$500", "$150")

# 2.8 bonds
assert 1000 * 0.70 == 700 and close(1000 * 1.01, 1010)
has(Q, "2.8", "$1,000", "70%", "$700", "101%", "$1,010")

# 2.9 full bridge
assert ev(1000, debt=400, pref=100, nci=50, cash=150, investments=80) == 1320
has(Q, "2.9", "$1,000", "$400", "$100", "$50", "$150", "$80", "$1,320", "30%")

# 2.11 NCI
assert 100 + 50 == 150 and close(0.20 * 50, 10) and close(1 - 0.80, 0.20)
has(Q, "2.11", "80%", "$50", "$100", "$150", "20%", "$10", "100%")

# 2.12 associates
e = ev(1500, debt=300, investments=120); wrong = ev(1500, debt=300)
assert e == 1680 and close(e / 200, 8.4) and wrong == 1800 and close(wrong / 200, 9.0)
has(Q, "2.12", "20%", "50%", "$200", "$1,500", "$300", "$120", "$1,680", "8.4x", "$1,800", "9.0x")

# 2.13 pension
d = 500 - 420
assert d == 80 and close(d * (1 - t), 60)
has(Q, "2.13", "$500", "$420", "$80", "25%", "$60")

# 2.14 leases
assert 100 + 30 == 130
us = 1000 / 100; ifrs = (1000 + 200) / 130; mixed = 1000 / 130
assert close(us, 10.0) and fmt(ifrs, 1) == "9.2" and fmt(mixed, 1) == "7.7"
has(Q, "2.14", "$1,000", "$200", "$30", "$100", "$130", "10.0x", "9.2x", "7.7x")

# 2.15 cash
assert 300 - 50 == 250
has(Q, "2.15", "$300", "$50", "$250")

# 2.17 TSM (free sample)
assert 10 * 30 == 300 and 300 / 50 == 6
n = tsm(100, 50, [(10, 30)]); assert close(n, 104) and close(n * 50, 5200)
assert tsm(100, 50, [(10, 60)]) == 100 and 100 * 50 == 5000          # $60 strike out of the money
assert close(tsm(100, 60, [(10, 30)]) - 100, 5)                        # price $60: 5 net new
has(Q, "2.17", "$50", "$30", "$300", "$5,200", "$60", "$5,000")

# 2.18 tranches
assert 10 * 10 == 100 and 100 / 25 == 4 and 8 * 20 == 160 and close(160 / 25, 6.4) and close(8 - 6.4, 1.6)
n = tsm(200, 25, [(10, 10), (8, 20), (5, 30)])
assert close(n, 207.6) and close(n * 25, 5190) and 10 + 8 + 5 == 23
has(Q, "2.18", "$25", "$10", "$20", "$30", "$100", "$160", "$5,190")

# 2.20 RSUs: strike zero
n = tsm(100, 50, [(6, 0)]); assert n == 106 and n * 50 == 5300
has(Q, "2.20", "$50", "$5,300")

# 2.21 warrants
assert 20 * 40 == 800 and 800 / 50 == 16 and close(tsm(0, 50, [(20, 40)]), 4)
assert close(tsm(100, 50, [(20, 40)]) * 50, 5200) and 120 * 50 - 800 == 5200   # follow-up equivalence
has(Q, "2.21", "$40", "$50", "$800", "$5,200")

# 2.22 convertible bond
conv = 200 / 40; assert conv == 5
assert conv * 50 == 250 > 200 and 105 * 50 == 5250
assert conv * 30 == 150 < 200 and 100 * 30 == 3000
has(Q, "2.22", "$50", "$200", "$40", "$250", "$5,250", "$30", "$150", "$3,000")

# 2.23 net share settlement
excess = conv * 50 - 200; new = excess / 50
assert excess == 50 and new == 1 and (100 + new) * 50 == 5050 and 5050 + 200 == 5250
has(Q, "2.23", "$50", "$200", "$250", "$5,050", "$5,250")

# 2.24 TSM at the offer price
n = tsm(100, 60, [(10, 30)]); assert close(n, 105) and close(n * 60, 6300)
assert 300 / 60 == 5 and close(tsm(100, 50, [(10, 30)]), 104)
has(Q, "2.24", "$60", "$30", "$50", "$300", "$6,300")

# 2.26 convertible preferred
assert 4 * 30 == 120 > 100 and 4 * 20 == 80 < 100
has(Q, "2.26", "$100", "$30", "$20", "$120", "$80")

# 2.29 multiples
assert close(1200 / 150, 8.0) and close(1200 / 100, 12.0) and close(800 / 50, 16.0)
has(Q, "2.29", "$1,200", "$150", "$100", "$800", "$50", "8.0x", "12.0x", "16.0x")

# 2.30 same business, different leverage
ebit = 100 - 20
ni_a = ebit * (1 - t); pe_a = 800 / ni_a
interest = 400 * 0.05; ni_b = (ebit - interest) * (1 - t); eq_b = 800 - 400; pe_b = eq_b / ni_b
assert close(800 / 100, 8.0) and ni_a == 60 and interest == 20 and ni_b == 45 and eq_b == 400
assert fmt(pe_a, 1) == "13.3" and fmt(pe_b, 1) == "8.9"
has(Q, "2.30", "$100", "$20", "$800", "$400", "5%", "8.0x", "$80", "75%", "$60", "13.3x", "$45", "8.9x")

# 2.34 FCF yields
assert close(60 / 1000, 0.06) and fmt(1000 / 60, 1) == "16.7" and close(84 / 1400, 0.06)
has(Q, "2.34", "$1,000", "$60", "$1,400", "$84", "6.0%", "16.7x")

# 2.35 SBC
assert 160 + 40 == 200 and close(2000 / 200, 10.0) and close(2000 / 160, 12.5)
has(Q, "2.35", "$2,000", "$160", "$40", "$200", "10.0x", "12.5x")

# 2.36 to 2.39, 2.41 to 2.44, 2.46: changes in EV and equity value
base_eq, base_debt, base_cash = 1000.0, 400.0, 150.0
base_ev = ev(base_eq, base_debt, cash=base_cash)


def moves(d_eq, d_debt, d_cash, d_other=0):
    return d_eq, ev(base_eq + d_eq, base_debt + d_debt, cash=base_cash + d_cash, other=d_other) - base_ev


assert moves(0, 100, 100) == (0, 0);       has(Q, "2.36", "$100")      # raise debt, keep cash
assert moves(100, 0, 100) == (100, 0);     has(Q, "2.37", "$100")      # issue shares
assert moves(0, -100, -100) == (0, 0);     has(Q, "2.38", "$100")      # repay debt
assert moves(-50, 0, -50) == (-50, 0);     has(Q, "2.39", "$50")       # dividend
# 2.40 buyback
assert 100 / 10 == 10 and 100 * 10 == 1000 and 90 * 10 == 900 and (900) / 90 == 10
assert moves(-100, 0, -100) == (-100, 0)
has(Q, "2.40", "$10", "$100", "$1,000", "$900")
# 2.41 factory: cash becomes an operating asset (other = +100 of operating value)
assert moves(0, 0, -100) == (0, 100)
assert moves(-30, 0, -100) == (-30, 70)                                 # follow-up: worth only $70
has(Q, "2.41", "$100", "$70", "$30")
# 2.42 acquisition by cash, shares, debt
assert moves(0, 0, -300) == (0, 300) and moves(300, 0, 0) == (300, 300) and moves(0, 300, 0) == (0, 300)
has(Q, "2.42", "$300")
assert moves(-100, 100, 0) == (-100, 0);   has(Q, "2.43", "$100")      # dividend recap
assert moves(200, -200, 0) == (200, 0);    has(Q, "2.44", "$200")      # conversion
# 2.45 share price +10%
e0 = ev(1000, debt=500); e1 = ev(1100, debt=500)
assert (e0, e1) == (1500, 1600) and fmt((e1 - e0) / e0 * 100, 1) == "6.7"
c0 = ev(1000, cash=200); c1 = ev(1100, cash=200)
assert (c0, c1) == (800, 900) and close((c1 - c0) / c0, 0.125)
has(Q, "2.45", "$1,000", "$500", "10%", "$100", "$1,100", "$1,500", "$1,600", "6.7%", "$200", "$800", "$900",
    "12.5%")
assert moves(0, 0, 0) == (0, 0);           has(Q, "2.46", "$50")       # impairment: no market value change

# 2.47 implied share price
eq = 2000 - 600 + 100 - 50 - 50
assert eq == 1400 and eq / 50 == 28
has(Q, "2.47", "$2,000", "$600", "$100", "$50", "$1,400", "$28")

# 2.48 circular share price, closed form then checked with the TSM at that price
p = (1400 + 5 * 20) / (50 + 5)
assert 1400 + 5 * 20 == 1500 and fmt(p) == "27.27" and p > 20
bought = 100 / p; diluted = tsm(50, p, [(5, 20)])
assert fmt(bought) == "3.67" and fmt(diluted) == "51.33" and close(diluted * p, 1400, 1e-6)
has(Q, "2.48", "$1,400", "$20", "$1,500", "$27.27", "$100")

# 2.49 premium and transaction multiple
offer = 40 * 1.25; eqp = 100 * offer; tv = eqp + 1000
assert offer == 50 and eqp == 5000 and tv == 6000 and close(tv / 500, 12.0)
assert 100 * 40 == 4000 and close((4000 + 1000) / 500, 10.0)
has(Q, "2.49", "$40", "$1,000", "$500", "25%", "$50", "$5,000", "$6,000", "12.0x", "$4,000", "10.0x")

# 2.50 what a buyer pays
assert ev(5000, debt=1000, cash=200) == 5800
has(Q, "2.50", "$5,000", "$1,000", "$200", "$5,800")

# 2.2, 2.5, 2.7, 2.10, 2.16, 2.19, 2.25, 2.27, 2.28, 2.31 to 2.33 carry no figures
done(Q, 2)
