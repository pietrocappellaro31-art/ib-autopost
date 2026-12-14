"""Checks every number in Chapter 5 of the Technical Interview Playbook (Leveraged buyouts): 5.1 to 5.31 (batch 7).
For each numeric answer: compute it here, assert the arithmetic, then assert the computed figures appear in the printed
answer. Walk-throughs are asserted to balance. 5.25 is compared word for word with the published free sample PDF.
5.32 (the 5.25 LBO at a 9.0x exit) is promised by the sample and comes in the next batch. Run from the repo root:
    python3 products/technical-interview-playbook/checks/check_ch05.py"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _common import load, has, close, done, balanced, _fail  # noqa: E402

Q = load(5)
t = 0.25
byid = {q["id"]: q for q in Q.Q}


def f(x, d=2):
    return f"{x:,.{d}f}"


def pct(x, d=1):
    return f"{x * 100:.{d}f}"


def irr_m(moic, years):
    return moic ** (1 / years) - 1


def irr_cf(cfs):
    """IRR of annual cash flows by bisection"""
    lo, hi = -0.99, 5.0
    for _ in range(300):
        mid = (lo + hi) / 2
        npv = sum(c / (1 + mid) ** i for i, c in enumerate(cfs))
        lo, hi = (mid, hi) if npv > 0 else (lo, mid)
    return (lo + hi) / 2


def lbo(ebitda0, entry_x, debt0, ebitda_n, paydown, exit_x):
    ev0 = ebitda0 * entry_x
    eq0 = ev0 - debt0
    ev_n = ebitda_n * exit_x
    eq_n = ev_n - (debt0 - paydown)
    return ev0, eq0, ev_n, eq_n, eq_n / eq0


# ---- 5.25 word for word against the free sample (site/static/downloads/technical-interview-playbook-free-sample.pdf)
def squash(s):
    return re.sub(r"\s+", " ", s.replace("−", "-")).strip()


try:
    from pypdf import PdfReader
    pdf = HERE.parents[2] / "site" / "static" / "downloads" / "technical-interview-playbook-free-sample.pdf"
    sample = squash(" ".join(p.extract_text() for p in PdfReader(str(pdf)).pages))
    q = byid["5.25"]
    fu = q["fu"][0].lower() + q["fu"][1:]
    mine = squash(f"5.25 INTERMEDIATE {q['q']} {q['a']} Follow-up: {fu}").replace("^", "")
    if mine not in sample:
        _fail.append("5.25 drifted from the free sample")
except Exception as e:  # noqa: BLE001
    _fail.append(f"5.25 sample comparison could not run: {e}")

# 5.2 leverage on a $1,000 purchase
assert close(irr_m(1.3, 5), irr_m(1300 / 1000, 5)) and pct(irr_m(1.3, 5)) == "5.4"
assert 1300 - 600 == 700 and close(700 / 400, 1.75) and pct(irr_m(1.75, 5)) == "11.8"
has(Q, "5.2", "$1,000", "$1,300", "$600", "1.3x", "5.4%", "$400", "$700", "1.75x", "11.8%", "$300", "30%",
    "£2m")

# 5.6 IRR vs MOIC
assert pct(irr_m(2, 3)) == "26.0" and pct(irr_m(2, 7)) == "10.4"
has(Q, "5.6", "2.0x", "26.0%", "10.4%", "3.0x", "20%")

# 5.7 sources and uses
uses = 100 * 9 + 15 + 10 + 10
debt = 5 * 100
eq = uses - debt
assert uses == 935 and debt == 500 and eq == 435 and pct(eq / uses) == "46.5"
has(Q, "5.7", "$100", "9.0x", "$15", "$10", "5.0x", "$900", "$935", "$500", "$435", "46.5%")

# 5.9 debt capacity: leverage and coverage tests
assert 500 * .08 == 40 and close(100 / 40, 2.5)
assert close(500 * .11, 55) and f(100 / 55) == "1.82"
max_int = 100 / 2.0
max_debt = max_int / .11
assert max_int == 50 and f(max_debt) == "454.55" and f(max_debt, 0) == "455" and f(max_debt / 100, 1) == "4.5"
has(Q, "5.9", "$100", "5.0x", "2.0x", "8%", "11%", "$500", "$40", "2.5x", "$55", "1.82x", "$50", "$455", "4.5x")

# 5.12 dividend recap on 5.25
ex = 1200 - 200 - 36
cfs = [-400, 0, 200, 0, 0, ex]
assert close(200 * .08 * (1 - t), 12) and 12 * 3 == 36 and ex == 964
assert f((200 + ex) / 400) == "2.91" and pct(irr_cf(cfs)) == "28.2" and pct(irr_m(3, 5)) == "24.6"
has(Q, "5.12", "$200", "$12", "$36", "$1,200", "$964", "$400", "2.91x", "3.0x", "28.2%", "24.6%")

# 5.14 levered free cash flow
ebit = 120 - 20
pti = ebit - 40
tax = pti * t
ni = pti - tax
fcf = ni + 20 - 25 - 5
assert ebit == 100 and pti == 60 and tax == 15 and ni == 45 and fcf == 35 and 120 - 40 - 15 - 25 - 5 == fcf
has(Q, "5.14", "$120", "$20", "$40", "$25", "$5", "$100", "$60", "$15", "$45", "$35")

# 5.15 mandatory amortisation and cash sweep
mand = 400 * .01
sweep = (fcf - mand) * .75
rep = mand + sweep
assert mand == 4 and fcf - mand == 31 and close(sweep, 23.25) and close(rep, 27.25) and close(400 - rep, 372.75)
assert close(fcf - rep, 7.75)
has(Q, "5.15", "$400", "1%", "75%", "$4", "$35", "$31", "$23.25", "$27.25", "$372.75", "$7.75")

# 5.16 interest on opening vs average balance
assert 500 * .08 == 40 and (500 + 450) / 2 == 475 and 475 * .08 == 38
has(Q, "5.16", "$500", "8%", "$50", "$40", "$450", "$475", "$38")

# 5.17 PIK note
assert f(100 * 1.12 ** 5) == "176.23"
d_int = 100 * .12
d_ni = -d_int * (1 - t)
d_cash = d_ni + d_int
assert d_int == 12 and close(d_ni, -9) and close(d_cash, 3)
balanced(d_cash, d_int, d_ni)
has(Q, "5.17", "$100", "12%", "$176.23", "$12", "$3", "$9", "$112")

# 5.18 revolver funds inventory
d_cash = -30 + 30
balanced(d_cash + 30, 30, 0)
has(Q, "5.18", "$30", "$0")

# 5.19 leverage covenant
assert close(500 / 100, 5.0) and close(500 / 80, 6.25) and f(500 / 6) == "83.33" and pct(1 - (500 / 6) / 100) == "16.7"
has(Q, "5.19", "$500", "6.0x", "$100", "$80", "5.0x", "6.25x", "$83.33", "16.7%")

# 5.20 floating rate
assert close(.04 + .035, .075) and close(400 * .075, 30) and close(400 * .01, 4) and close(4 * (1 - t), 3)
has(Q, "5.20", "$400", "3.5%", "4.0%", "1%", "7.5%", "$30", "$4", "$3")

# 5.21 IRR shortcuts
assert round(irr_m(2, 3) * 100) == 26 and round(irr_m(2, 5) * 100) == 15 and round(irr_m(2.5, 5) * 100) == 20
assert round(irr_m(3, 5) * 100) == 25 and close(72 / 15, 4.8) and round(irr_m(2.2, 5) * 100) == 17
has(Q, "5.21", "2.0x", "26%", "15%", "2.5x", "20%", "3.0x", "25%", "4.8", "2.2x", "17%")

# 5.22 leverage alone
ev0, eq0, ev_n, eq_n, m = lbo(50, 8, 200, 50, 0, 8)
assert ev0 == 400 and eq0 == 200 and eq_n == 200 and m == 1.0 and close(irr_m(m, 5), 0)
has(Q, "5.22", "$50", "8.0x", "50%", "$400", "$200", "1.0x", "0%")

# 5.23 three-year paper LBO
ev0, eq0, ev_n, eq_n, m = lbo(100, 8, 500, 130, 150, 8)
assert (ev0, eq0, ev_n, eq_n) == (800, 300, 1040, 690) and close(m, 2.3) and pct(irr_m(2.3, 3)) == "32.0"
assert eq_n - eq0 == 390 == 30 * 8 + 150
has(Q, "5.23", "$100", "8.0x", "5.0x", "$130", "$150", "$800", "$500", "$300", "$1,040", "$350", "$690", "2.3x",
    "32.0%", "2.0x", "26%", "30%", "$390", "$30", "$240")

# 5.24 exit EBITDA needed for a 20% IRR
need = 400 * 1.2 ** 5
assert f(1.2 ** 5) == "2.49" and f(need) == "995.33" and f(need + 300) == "1,295.33" and f((need + 300) / 10) == "129.53"
assert f((need + 300) / 9) == "143.93"
has(Q, "5.24", "$400", "$300", "10.0x", "20%", "2.49x", "2.49", "$995.33", "$1,295.33", "$129.53", "9.0x",
    "$143.93")

# 5.25 paper LBO (free sample)
ev0, eq0, ev_n, eq_n, m = lbo(100, 10, 600, 150, 300, 10)
assert (ev0, eq0, ev_n, eq_n) == (1000, 400, 1500, 1200) and m == 3.0 and pct(irr_m(3, 5)) == "24.6"
assert close(600 / 1000, .60)
has(Q, "5.25", "$100", "10.0x", "60%", "$150", "$300", "$1,000", "$600", "$400", "$1,500", "$1,200", "3.0x",
    "24.6%", "25%", "9.0x")

# 5.26 early exit
ev0, eq0, ev_n, eq_n, m = lbo(100, 10, 600, 130, 180, 10)
assert ev_n == 1300 and 600 - 180 == 420 and eq_n == 880 and close(m, 2.2) and round(irr_m(2.2, 3) * 100) == 30
has(Q, "5.26", "$130", "$180", "10.0x", "$1,300", "$600", "$420", "$880", "$400", "2.2x", "30%", "24.6%", "3.0x")

# 5.27 returns attribution of 5.25
growth, mult, pay = (150 - 100) * 10, (10 - 10) * 150, 300
assert growth == 500 and mult == 0 and growth + mult + pay == 800 == 1200 - 400
assert close(growth / 800, .625) and close(pay / 800, .375) and 150 * (11 - 10) == 150
has(Q, "5.27", "$800", "$50", "10.0x", "$500", "$0", "$300", "$400", "$1,200", "62.5%", "37.5%", "11.0x", "$150",
    "1.0x")

# 5.28 70% debt
ev0, eq0, ev_n, eq_n, m = lbo(100, 10, 700, 150, 300, 10)
assert eq0 == 300 and eq_n == 1100 and f(m) == "3.67" and pct(irr_m(m, 5)) == "29.7" and 700 - 600 == 100
has(Q, "5.28", "70%", "$300", "$700", "$1,500", "$1,100", "3.67x", "29.7%", "24.6%", "$100")

# 5.29 EBITDA shortfall
ev0, eq0, ev_n, eq_n, m = lbo(100, 10, 600, 120, 300, 10)
assert ev_n == 1200 and eq_n == 900 and m == 2.25 and pct(irr_m(m, 5)) == "17.6"
assert close(30 / 150, .2) and 1200 - 900 == 300 and close(300 / 1200, .25)
has(Q, "5.29", "$120", "$300", "10.0x", "$1,200", "$900", "$400", "2.25x", "17.6%", "$30", "20%", "$150", "25%")

# 5.30 management pool
assert close(.1 * 1200, 120) and 1200 - 120 == 1080 and close(1080 / 400, 2.7) and pct(irr_m(2.7, 5)) == "22.0"
assert close(.1 * 800, 80) and 1200 - 80 == 1120 and close(1120 / 400, 2.8) and pct(irr_m(2.8, 5)) == "22.9"
has(Q, "5.30", "10%", "$1,200", "$120", "$1,080", "$400", "2.7x", "22.0%", "24.6%", "$80", "$1,120", "2.8x", "22.9%")

# 5.31 fees, then fees and pool
assert 400 + 30 == 430 and f(1200 / 430) == "2.79" and pct(irr_m(1200 / 430, 5)) == "22.8"
assert f(1080 / 430) == "2.51" and pct(irr_m(1080 / 430, 5)) == "20.2" and 24.6 - 20.2 > 4
has(Q, "5.31", "$30", "10%", "$400", "$430", "$1,200", "2.79x", "22.8%", "$1,080", "2.51x", "20.2%", "24.6%")

# 5.1, 5.3 to 5.5, 5.8, 5.10, 5.11 and 5.13 carry no figures
done(Q, 5, pending=("5.32",))
