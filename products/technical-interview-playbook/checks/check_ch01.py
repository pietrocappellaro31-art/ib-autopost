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

# 1.4x qualitative questions carry no figures that need checking beyond the ones above
done(Q, chapter=1)
