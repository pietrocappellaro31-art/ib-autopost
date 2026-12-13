"""Checks every number in Chapter 1 of the Technical Interview Playbook.
For each numeric answer: compute it here, assert the arithmetic (and, for walk-throughs, that the balance sheet
balances), then assert the computed figures appear in the printed answer. Run from the repo root:
    python3 products/technical-interview-playbook/checks/check_ch01.py"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _common import load, has, close, balanced, done  # noqa: E402

Q = load(1)
t = 0.25

# 1.13 depreciation +10
ni = -10 * (1 - t); cfo = ni + 10
assert close(ni, -7.5) and close(cfo, 2.5)
balanced(d_assets=cfo - 10, d_liab=0, d_equity=ni)
has(Q, "1.13", "$10", "$7.50", "$2.50", "25%")

# 1.14 buy PP&E 100 cash
balanced(d_assets=-100 + 100, d_liab=0, d_equity=0)
has(Q, "1.14", "$100")

# 1.15 depreciation of 100 over 5 years
dep = 100 / 5; ni = -dep * (1 - t); cfo = ni + dep
assert dep == 20 and ni == -15 and cfo == 5
balanced(cfo - dep, 0, ni)
has(Q, "1.15", "$20", "$15", "$5", "$80")
assert 100 - dep == 80

# 1.16 inventory bought with cash
balanced(-10 + 10, 0, 0); has(Q, "1.16", "$10")

# 1.17 credit sale 10
ni = 10 * (1 - t); cfo = ni - 10
assert ni == 7.5 and cfo == -2.5
balanced(cfo + 10, 0, ni); has(Q, "1.17", "$10", "$7.50", "$2.50")

# 1.18 collection
balanced(10 - 10, 0, 0); has(Q, "1.18", "$10")

# 1.19 inventory cost 10 sold for 15
pti = 15 - 10; tax = pti * t; ni = pti - tax; cfo = ni + 10
assert (pti, tax, ni, cfo) == (5, 1.25, 3.75, 13.75)
balanced(cfo - 10, 0, ni); has(Q, "1.19", "$15", "$10", "$5", "$1.25", "$3.75", "$13.75")

# 1.20 write-down 10
ni = -10 * (1 - t); cfo = ni + 10
balanced(cfo - 10, 0, ni); has(Q, "1.20", "$10", "$7.50", "$2.50")

# 1.21 prepaid subscription 120
monthly = 120 / 12; ni = monthly * (1 - t); cfo = ni - monthly
assert monthly == 10 and ni == 7.5 and cfo == -2.5
balanced(120, 120, 0)                        # day one
balanced(cfo, -monthly, ni)                  # month one
has(Q, "1.21", "$120", "$10", "$7.50", "$2.50", "12-month")

# 1.22 accrued wages 10
ni = -7.5; cfo = ni + 10
balanced(cfo, 10, ni); has(Q, "1.22", "$10", "$7.50", "$2.50")

# 1.23 prepaid insurance 12, one month
m = 12 / 12; ni = -m * (1 - t); cfo = ni + m
assert m == 1 and ni == -0.75 and close(cfo, 0.25)
balanced(-12 + 12, 0, 0); balanced(cfo - m, 0, ni)
has(Q, "1.23", "$12", "$1", "$0.75", "$0.25")

# 1.24 SBC 10
ni = -7.5; cfo = ni + 10; d_eq = ni + 10
assert cfo == 2.5 and d_eq == 2.5
balanced(cfo, 0, d_eq); has(Q, "1.24", "$10", "$7.50", "$2.50")

# 1.25 to 1.29 financing
balanced(100, 100, 0); has(Q, "1.25", "$100")
ni = -10 * (1 - t); balanced(ni, 0, ni); has(Q, "1.26", "$10", "$7.50")
balanced(-20, -20, 0); has(Q, "1.27", "$20")
balanced(100, 0, 100); has(Q, "1.28", "$100")
balanced(-10, 0, -10); has(Q, "1.29", "$10")
balanced(-50, 0, -50); has(Q, "1.30", "$50")

# 1.31 goodwill impairment, not deductible
ni = -10; cfo = ni + 10
assert cfo == 0
balanced(-10, 0, ni); has(Q, "1.31", "$10")

# 1.32 sale at a gain
gain = 70 - 50; ni = gain * (1 - t); cfo = ni - gain; cash = cfo + 70
assert (gain, ni, cfo, cash) == (20, 15, -5, 65) and gain * t == 5
balanced(cash - 50, 0, ni); has(Q, "1.32", "$50", "$70", "$20", "$15", "$5", "$65")

# 1.33 sale at a loss
loss = 50 - 40; ni = -loss * (1 - t); cfo = ni + loss; cash = cfo + 40
assert (ni, cfo, cash) == (-7.5, 2.5, 42.5)
balanced(cash - 50, 0, ni); has(Q, "1.33", "$10", "$7.50", "$2.50", "$40", "$42.50")

# 1.34 debt-funded PP&E, year one
dep = 20; interest = 100 * 0.10; ni = -(dep + interest) * (1 - t); cfo = ni + dep
assert interest == 10 and ni == -22.5 and cfo == -2.5
d_assets = cfo + (100 - dep); d_le = 100 + ni
assert d_assets == 77.5 and d_le == 77.5
balanced(d_assets, 100, ni)
tax_saved = (dep + interest) * t
assert tax_saved == 7.5
has(Q, "1.34", "$100", "10%", "$20", "$10", "$30", "$22.50", "$2.50", "$80", "$77.50", "$7.50")

# 1.35 deferred tax liability
book_tax = (100 - 10) * t; cash_tax = (100 - 30) * t
assert book_tax == 22.5 and cash_tax == 17.5 and book_tax - cash_tax == 5
has(Q, "1.35", "$100", "$10", "$30", "$90", "$22.50", "$70", "$17.50", "$5")

# 1.37 NOL
simple_saving = 60 * t; simple_left = 100 - 60
assert simple_saving == 15 and simple_left == 40
used = min(100, 0.8 * 60); taxable = 60 - used; tax = taxable * t
assert used == 48 and taxable == 12 and tax == 3 and 60 * t - tax == 12 and 100 - used == 52
has(Q, "1.37", "$100", "$60", "$15", "$40", "80%", "$48", "$12", "$3", "$52")

# 1.39 EBIT and EBITDA
pti = 60 + 20; ebit = pti + 15; ebitda = ebit + 25
assert (pti, ebit, ebitda) == (80, 95, 120) and 20 / 80 == t
has(Q, "1.39", "$80", "$95", "$120", "25%")

# 1.40 margins
gp = 500 - 300; ebit = gp - 120; pti = ebit - 20; ni = pti * (1 - t)
assert gp / 500 == 0.40 and ebit / 500 == 0.16 and pti == 60 and ni == 45 and ni / 500 == 0.09
has(Q, "1.40", "$200", "40%", "$80", "16%", "$60", "$45", "9%")

# 1.41 FCF
assert 150 - 60 == 90; has(Q, "1.41", "$150", "$60", "$90")

# 1.42 capitalise vs expense
exp_ni = -100 * (1 - t); exp_cash = exp_ni
amort = 100 / 5; cap_ni = -amort * (1 - t); cap_cfo = cap_ni + amort; cap_cash = cap_cfo - 100
assert exp_ni == -75 and amort == 20 and cap_ni == -15 and cap_cfo == 5 and cap_cash == -95
balanced(exp_cash, 0, exp_ni)
balanced(cap_cash + (100 - amort), 0, cap_ni)
has(Q, "1.42", "$100", "$75", "$20", "$15", "$5", "$95", "$80")

# 1.44 FIFO / LIFO
fifo_gp, lifo_gp = 20 - 10, 20 - 14
assert fifo_gp == 10 and lifo_gp == 6
has(Q, "1.44", "$10", "$14", "$20", "$6")

# 1.45 growth absorbs cash
assert 0.2 * 100 == 20 and 0.2 * 150 == 30
has(Q, "1.45", "20%", "$100", "$150", "$20", "$30", "$10")

# 1.46 working capital days
dso = 50 / 365 * 365; dio = 40 / 365 * 365; dpo = 30 / 365 * 365
assert close(dso, 50) and close(dio, 40) and close(dpo, 30) and close(dso + dio - dpo, 60)
has(Q, "1.46", "50 days", "40", "30 days", "60")

# 1.47 DSO cut
rel = 1000 * 10 / 365
assert close(rel, 27.40, 0.005)
has(Q, "1.47", "$1,000", "10 days", "$27", "$27.40")

# 1.48 goodwill
assert 500 - 350 == 150; has(Q, "1.48", "$500", "$350", "$150")

# 1.50 debt-funded buyback
bought = 100 / 20; shares = 100 - bought; after_tax_int = 100 * 0.06 * (1 - t); ni = 200 - after_tax_int
eps0, eps1 = 200 / 100, ni / shares
assert bought == 5 and shares == 95 and close(after_tax_int, 4.5) and close(ni, 195.5)
assert close(eps1, 2.058, 0.0005) and close(eps1 / eps0 - 1, 0.029, 0.0005)
assert 2 / 20 == 0.10 and close(0.06 * (1 - t), 0.045)
has(Q, "1.50", "$200", "$20", "$100", "6%", "5 shares", "95", "$4.50", "$195.50", "$2.00", "$2.058", "2.9%", "10%",
    "4.5%")

# ---------------- batch 2: 1.51 to 1.97 ----------------
# 1.51 inventory on credit, 1.52 pay the supplier
balanced(10, 10, 0); assert -10 + 10 == 0; has(Q, "1.51", "$10")
balanced(-10, -10, 0); has(Q, "1.52", "$10")

# 1.53 PP&E impairment, deduction deferred: deferred tax asset
imp = 100; dta = imp * t; ni = -imp + dta; cfo = ni + imp - dta
assert dta == 25 and ni == -75 and cfo == 0
balanced(-imp + dta, 0, ni); has(Q, "1.53", "$100", "$75", "$25")

# 1.54 bad-debt allowance (tax follows book), 1.55 write-off
ni = -10 * (1 - t); cfo = ni + 10
assert ni == -7.5 and cfo == 2.5
balanced(cfo - 10, 0, ni); has(Q, "1.54", "$10", "$7.50", "$2.50")
balanced(-10 + 10, 0, 0); assert 10 * t == 2.5; has(Q, "1.55", "$10", "$2.50")

# 1.56 bond issued at a discount, straight-line amortisation
face, coupon, price, n = 100, 0.05, 90, 5
amort = (face - price) / n; int_exp = face * coupon + amort; ni = -int_exp * (1 - t); cfo = ni + amort
assert amort == 2 and int_exp == 7 and close(ni, -5.25) and close(cfo, -3.25)
balanced(price, price, 0)                       # issue
balanced(cfo, amort, ni)                        # year one
assert price + amort == 92 and price + amort * n == face
ytm = 0.0
lo, hi = 0.0, 0.5
for _ in range(200):                            # bisection for the effective (yield) rate
    mid = (lo + hi) / 2
    pv = sum(face * coupon / (1 + mid) ** k for k in range(1, n + 1)) + face / (1 + mid) ** n
    lo, hi = (mid, hi) if pv > price else (lo, mid)
ytm = mid
assert round(ytm, 3) == 0.075                   # about 7.5% (7.47%)
has(Q, "1.56", "$100", "5%", "$90", "$7", "$5", "$2", "$5.25", "$3.25", "$92", "7.5%")

# 1.57 debt fees 3 over 3 years
fees = 3; am = fees / 3; ni = -am * (1 - t); cfo = ni + am
assert am == 1 and ni == -0.75 and close(cfo, 0.25)
balanced(97, 97, 0); balanced(cfo, am, ni)
has(Q, "1.57", "$100", "$3", "$97", "$1", "$0.75", "$0.25")

# 1.58 PIK notes
pik = 100 * 0.10; ni = -pik * (1 - t); cfo = ni + pik
assert pik == 10 and ni == -7.5 and cfo == 2.5 and 110 * 0.10 == 11
balanced(cfo, pik, ni); has(Q, "1.58", "$100", "10%", "$10", "$7.50", "$2.50", "$110", "$11", "30%")

# 1.59 early repayment at a 2% premium
prem = 100 * 0.02; ni = -prem * (1 - t); cfo = ni + prem; fin = -(100 + prem); cash = cfo + fin
assert prem == 2 and ni == -1.5 and cfo == 0.5 and fin == -102 and cash == -101.5 and prem * t == 0.5
balanced(cash, -100, ni); has(Q, "1.59", "$100", "2%", "$2", "$1.50", "$0.50", "$102", "$101.50")

# 1.60 capitalised interest
ci = 100 * 0.08; assert ci == 8
balanced(-ci + ci, 0, 0); has(Q, "1.60", "$100", "8%", "$8")

# 1.61 depreciation with no tax shield
balanced(-10 + 0, 0, -10); assert -10 + 10 == 0; has(Q, "1.61", "$10", "$2.50")

# 1.62 lease: US GAAP operating vs IFRS 16, year one, no tax
r, pay, yrs = 0.06, 10, 5
L0 = sum(pay / (1 + r) ** k for k in range(1, yrs + 1)); intr = L0 * r; princ = pay - intr; dep = L0 / yrs
assert round(L0, 2) == 42.12 and round(intr, 2) == 2.53 and round(princ, 2) == 7.47 and round(dep, 2) == 8.42
assert round(dep + intr, 2) == 10.95 and round(L0 + intr - pay, 2) == 34.65
# US GAAP: lease cost = payment; ROU falls by the plug so total cost is straight line
us_ni = -pay; us_rou = -(pay - intr); us_liab = -princ
balanced(-pay + us_rou, us_liab, us_ni)
assert round(-pay + us_rou, 2) == -17.47
# IFRS
if_ni = -(dep + intr); if_cfo = if_ni + dep; if_fin = -princ
assert close(if_cfo + if_fin, -pay) and round(if_cfo, 2) == -2.53
balanced(-pay - dep, -princ, if_ni)
assert round(-pay - dep, 2) == -18.42
has(Q, "1.62", "$10", "6%", "$42.12", "$10.95", "$2.53", "$8.42", "$7.47", "$34.65", "$17.47", "$18.42")

# 1.63 lawsuit provision, no tax
balanced(0, 40, -40); has(Q, "1.63", "$40")

# 1.64 thresholds (no arithmetic)
has(Q, "1.64", "20%", "50%", "100%")

# 1.65 equity method 30%
share = 0.30 * 50; div = 0.30 * 20; inv = share - div
assert close(share, 15) and close(div, 6) and close(inv, 9)
balanced(div + inv, 0, share); has(Q, "1.65", "30%", "$50", "$20", "$15", "$6", "$9")

# 1.66 noncontrolling interest 80%
assert 0.2 * 50 == 10 and 50 - 10 == 40
has(Q, "1.66", "80%", "$50", "$10", "20%", "$40", "100%")

# 1.67 intercompany profit in inventory
assert 30 - 20 == 10; has(Q, "1.67", "$20", "$30", "$10")

# 1.68 pension deficit
d = 500 - 420; assert d == 80 and d * (1 - t) == 60
has(Q, "1.68", "$500", "$420", "$80", "25%", "$60")

# 1.69 convertible, if-converted EPS
basic = 50 / 20; after_tax = 100 * 0.04 * (1 - t); dil = (50 + after_tax) / 24
assert basic == 2.5 and close(after_tax, 3) and round(dil, 2) == 2.21 and dil < basic
has(Q, "1.69", "$50", "$100", "4%", "$2.50", "$3", "$53", "$2.21", "24")

# 1.71 LIFO reserve
assert 300 + 60 == 360 and 1000 - (60 - 50) == 990 and 10 * (1 - t) == 7.5
has(Q, "1.71", "$300", "$60", "$50", "$1,000", "$360", "$10", "$990", "$7.50")

# 1.72 cost-to-cost revenue, 1.73 loss contract
pct = 300 / 800; rev = pct * 1000
assert pct == 0.375 and rev == 375 and rev - 300 == 75 and rev - 250 == 125 and 450 - rev == 75
has(Q, "1.72", "$1,000", "$800", "$300", "$250", "37.5%", "$375", "$75", "$125", "$450")
assert 1000 - 1100 == -100; has(Q, "1.73", "$1,000", "$1,100", "$100")

# 1.74 gross vs net
assert 100 - 15 == 85 and 15 / 100 == 0.15
has(Q, "1.74", "$100", "$15", "$85", "15%")

# 1.75 revaluation
has(Q, "1.75", "$50", "25%")

# 1.79 weighted average shares
w = 100 + 20 * 3 / 12; assert w == 105 and 210 / w == 2 and 210 / 120 == 1.75
has(Q, "1.79", "$210", "105", "$2.00", "$1.75")

# 1.80 split
assert 100 * 40 == 200 * 20 == 4000; has(Q, "1.80", "$40", "$20", "$4,000")

# 1.82 effective tax rate
assert 44 / 200 == 0.22; has(Q, "1.82", "$200", "$44", "22%", "21%", "25%")

# 1.83 DTL remeasured on a rate cut
new = 50 * 0.20 / 0.25; assert close(new, 40) and close(50 - new, 10)
balanced(0, -10, 10); has(Q, "1.83", "$50", "25%", "20%", "$40", "$10")

# 1.84 leverage and coverage
assert 600 / 200 == 3.0 and (600 - 100) / 200 == 2.5 and 200 / 40 == 5.0
has(Q, "1.84", "$200", "$600", "$100", "$40", "3.0x", "2.5x", "5.0x")

# 1.85 current and quick
assert (50 + 100 + 150) / 200 == 1.5 and (50 + 100) / 200 == 0.75
has(Q, "1.85", "$50", "$100", "$150", "$200", "1.5x", "0.75x")

# 1.86 DuPont
m, at, em = 45 / 500, 500 / 600, 600 / 300
assert close(m, 0.09) and round(at, 2) == 0.83 and em == 2.0 and close(m * at * em, 45 / 300) and close(45 / 300, 0.15)
has(Q, "1.86", "$45", "$500", "$600", "$300", "15%", "9%", "0.83x", "2.0x")

# 1.87 ROIC
nopat = 80 * (1 - t); assert nopat == 60 and nopat / 400 == 0.15
has(Q, "1.87", "$80", "25%", "$400", "$60", "15%", "9%")

# 1.88 adjusted EBITDA
assert 100 + 15 - 5 == 110; has(Q, "1.88", "$100", "$15", "$5", "$110")

# 1.92 CFO from balance sheet changes
assert 50 + 20 - 15 + 5 + 8 - 3 == 65; has(Q, "1.92", "$50", "$20", "$15", "$5", "$8", "$3", "$65")

# 1.93 PP&E roll-forward
capex = 430 - 400 + 50 + 10; assert capex == 90 and 400 + capex - 50 - 10 == 430
has(Q, "1.93", "$400", "$430", "$50", "$10", "$90")

# 1.94 retained earnings roll, 1.95 debt roll
assert 300 + 70 - 340 == 30; has(Q, "1.94", "$300", "$340", "$70", "$30")
assert 500 + 100 - 450 == 150; has(Q, "1.95", "$500", "$450", "$100", "$150")

# 1.96 halve the gap
assert 20 / 2 == 10; has(Q, "1.96", "$20", "$10")

# 1.97 FCF conversion
cfo = 80 + 30 - 20; fcf = cfo - 50
assert cfo == 90 and fcf == 40 and fcf / 80 == 0.5
has(Q, "1.97", "$80", "$30", "$20", "$50", "$90", "$40", "50%")

# qualitative questions (1.70, 1.76 to 1.78, 1.81, 1.89 to 1.91) carry no figures
assert len(Q.Q) == 97, len(Q.Q)
done(Q, chapter=1)
