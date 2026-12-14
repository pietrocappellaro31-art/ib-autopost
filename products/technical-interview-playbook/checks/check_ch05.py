"""Checks every number in Chapter 5 of the Technical Interview Playbook (Leveraged buyouts): 5.1 to 5.31 (batch 7),
5.32 to 5.61 (batch 8, chapter complete).
For each numeric answer: compute it here, assert the arithmetic, then assert the computed figures appear in the printed
answer. Walk-throughs are asserted to balance. 5.25 is compared word for word with the published free sample PDF.
5.32 (the 5.25 LBO at a 9.0x exit) is promised by the sample. The year-by-year paper LBO (5.33 to 5.39) is run by one
schedule function. Run from the repo root:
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

# 5.32 the 5.25 LBO at a 9.0x exit (promised by the free sample)
ev0, eq0, ev_n, eq_n, m = lbo(100, 10, 600, 150, 300, 9)
assert ev_n == 1350 and eq_n == 1050 and m == 2.625 and pct(irr_m(m, 5)) == "21.3"
assert 1050 - 400 == 650 == 500 + 300 - 150
need = 400 * 1.2 ** 5
assert f(need) == "995.33" and f(need + 300) == "1,295.33" and f((need + 300) / 150) == "8.64"
has(Q, "5.32", "9.0x", "10.0x", "$150", "$1,350", "$300", "$1,050", "$400", "2.625x", "21.3%", "24.6%", "$800",
    "$650", "$500", "20%", "$995.33", "$1,295.33", "8.64x")


# 5.33 to 5.39: one schedule function runs the year-by-year paper LBO
def schedule(debt0, rate, e0=100, growth=10, da=15, capex=15, years=5):
    """interest on the opening balance, 100% of free cash flow repays debt; returns rows and closing debt"""
    rows, d = [], debt0
    for y in range(1, years + 1):
        e = e0 + growth * y
        ebit = e - da
        i = d * rate
        pti = ebit - i
        tx = pti * t
        ni = pti - tx
        fcf = ni + da - capex
        assert fcf <= d  # never repays more than the balance
        d -= fcf
        rows.append(dict(y=y, ebitda=e, ebit=ebit, i=i, pti=pti, tax=tx, ni=ni, fcf=fcf, debt=d, lev=d / e))
    return rows, d


rows, d5 = schedule(500, .08)
r1 = rows[0]
assert 800 - 500 == 300 and close(500 / 100, 5.0)
assert (r1["ebitda"], r1["ebit"], r1["i"], r1["pti"]) == (110, 95, 40, 55)
assert close(r1["tax"], 13.75) and close(r1["ni"], 41.25) and close(r1["fcf"], 41.25) and close(r1["debt"], 458.75)
assert f(r1["lev"]) == "4.17"
has(Q, "5.33", "$100", "8.0x", "5.0x", "8%", "$10", "$15", "25%", "$800", "$500", "$300", "$110", "$95", "$40",
    "$55", "$13.75", "$41.25", "$458.75", "4.17x")

# 5.34 the five-year debt schedule
assert [f(r["i"], 1) for r in rows] == ["40.0", "36.7", "32.6", "27.7", "21.8"]
assert [f(r["fcf"], 1) for r in rows[1:]] == ["51.2", "61.8", "73.0", "84.9"]
assert [f(r["debt"], 1) for r in rows[1:]] == ["407.5", "345.7", "272.7", "187.8"]
assert [f(r["lev"], 1) for r in rows] == ["4.2", "3.4", "2.7", "1.9", "1.3"]
assert rows[1]["lev"] > 3 > rows[2]["lev"] and f(500 - d5, 1) == "312.2" and close(.08 * (1 - t), .06)
assert close(500 - d5, sum(r["fcf"] for r in rows))  # paydown equals the sum of free cash flow
# the trap: holding interest at the entry $40 understates the paydown by more than $30
flat_int = sum((100 + 10 * y - 15 - 40) * (1 - t) for y in range(1, 6))
assert (500 - d5) - flat_int > 30
has(Q, "5.34", "$40.0", "$36.7", "$32.6", "$27.7", "$21.8", "$41.25", "$51.2", "$61.8", "$73.0", "$84.9",
    "$458.75", "$407.5", "$345.7", "$272.7", "$187.8", "$312.2", "$500", "5.0x", "4.2x", "3.4x", "2.7x", "1.9x",
    "1.3x", "3.0x", "8%", "6%", "$40", "$30")

# 5.35 exit at 8.0x
eq5 = 150 * 8 - d5
assert 150 * 8 == 1200 and f(eq5, 1) == "1,012.2" and f(eq5 / 300) == "3.37" and pct(irr_m(eq5 / 300, 5)) == "27.5"
assert pct(irr_m(3.37, 5)) == "27.5" and round(irr_m(3, 5) * 100) == 25
has(Q, "5.35", "$150", "8.0x", "$1,200", "$187.8", "$1,012.2", "$300", "3.37x", "27.5%", "3.0x", "25%")

# 5.36 attribution
gain = eq5 - 300
gr, mu, pay = 50 * 8, 0, 500 - d5
assert close(gain, gr + mu + pay) and f(gain, 1) == "712.2" and gr == 400 and f(pay, 1) == "312.2"
assert round(gr / gain * 100) == 56 and round(pay / gain * 100) == 44 and close(500 / 800, .625)
has(Q, "5.36", "$300", "$1,012.2", "$712.2", "$50", "8.0x", "$400", "$0", "$312.2", "56%", "44%", "62.5%")

# 5.37 exit multiple sensitivity
sens = {x: (150 * x - d5, (150 * x - d5) / 300) for x in (7, 8, 9)}
assert f(sens[7][0], 1) == "862.2" and f(sens[7][1]) == "2.87" and pct(irr_m(sens[7][1], 5)) == "23.5"
assert f(sens[9][0], 1) == "1,162.2" and f(sens[9][1]) == "3.87" and pct(irr_m(sens[9][1], 5)) == "31.1"
assert close(sens[9][0] - sens[8][0], 150) and close(150 / 300, .5)
assert f(27.5 - 23.5, 1) == "4.0" and f(31.1 - 27.5, 1) == "3.6"
has(Q, "5.37", "7.0x", "9.0x", "$187.8", "$150", "$300", "0.5x", "$862.2", "2.87x", "23.5%", "8.0x", "$1,012.2",
    "3.37x", "27.5%", "$1,162.2", "3.87x", "31.1%", "4.0", "3.6")

# 5.38 debt at 10%
rows10, d10 = schedule(500, .10)
eq10 = 1200 - d10
assert rows10[0]["i"] == 50 and close((50 - 40) * (1 - t), 7.5)
assert f(d10, 1) == "223.1" and f(d10 - d5, 1) == "35.3" and f(eq10, 1) == "976.9"
assert f(eq10 / 300) == "3.26" and pct(irr_m(eq10 / 300, 5)) == "26.6"
has(Q, "5.38", "10%", "8%", "$40", "$50", "$7.50", "$223.1", "$187.8", "$35.3", "$976.9", "3.26x", "26.6%",
    "27.5%", "5.0x")

# 5.39 leverage at the same $800 price
_, d4 = schedule(400, .08)
_, d6 = schedule(600, .08)
e4, e6 = 1200 - d4, 1200 - d6
assert f(d4, 1) == "54.0" and f(e4, 1) == "1,146.0" and f(e4 / 400) == "2.86" and pct(irr_m(e4 / 400, 5)) == "23.4"
assert f(d6, 1) == "321.7" and f(e6, 1) == "878.3" and f(e6 / 200) == "4.39" and pct(irr_m(e6 / 200, 5)) == "34.4"
assert 600 * .08 == 48 and f(110 / 48, 1) == "2.3"
has(Q, "5.39", "4.0x", "6.0x", "$400", "$54.0", "$1,146.0", "2.86x", "23.4%", "$600", "$200", "$321.7",
    "$878.3", "4.39x", "34.4%", "$48", "$110", "2.3x", "$800")

# 5.46 closing balance sheet
eq_price = 800 - 200
uses = eq_price + 200 + 10 + 15
spons = uses - 500
gw = eq_price - 250
assets = 450 + gw + 10
equity = spons - 15
assert 450 == 200 + 250 and eq_price == 600 and uses == 825 and spons == 325 and gw == 350
assert assets == 810 and equity == 310 and assets == 500 + equity
assert 450 + gw == 800 == (500 - 10) + equity
has(Q, "5.46", "$450", "$200", "$250", "$800", "$10", "$15", "$500", "$600", "$825", "$325", "$350", "$810",
    "$310", "$490")

# 5.47 write-up and deferred tax liability
dtl = 100 * t
gw2 = 600 - (250 + 100 - dtl)
a2 = 450 + 100 + gw2 + 10
assert dtl == 25 and 100 - dtl == 75 and gw2 == 275 and a2 == 835 and 500 + dtl == 525 and 525 + 310 == a2
has(Q, "5.47", "$100", "25%", "$25", "$75", "$600", "$250", "$275", "$450", "$10", "$835", "$500", "$525", "$310")

# 5.48 cash-free, debt-free and the working capital adjustment
assert 800 + 30 - 200 - 10 == 620
has(Q, "5.48", "$800", "$30", "$200", "$10", "$620")

# 5.50 IPO exit in two steps
cfs = [-400, 0, 0, 0, 0, 300, 975]
assert close(300 / .25, 1200) and close(975 / .75, 1300) and f(1275 / 400) == "3.19"
assert pct(irr_cf(cfs)) == "22.4" and pct(irr_m(3, 5)) == "24.6"
has(Q, "5.50", "25%", "$300", "75%", "$975", "$1,200", "$1,300", "$400", "$1,275", "3.19x", "3.0x", "22.4%",
    "24.6%")

# 5.54 fee and carry conventions (stated as traditional, terms vary)
has(Q, "5.54", "2%", "20%", "8%")


# 5.55 to 5.57 whole-fund waterfall by one function
def waterfall(proceeds, capital=100, pref=.08, years=5, carry=.2):
    """European waterfall with full catch-up; returns (to investors, to the firm)"""
    left = proceeds
    lp = min(left, capital); left -= lp
    p = capital * ((1 + pref) ** years - 1)
    x = min(left, p); lp += x; left -= x
    cu_full = p * carry / (1 - carry)
    cu = min(left, cu_full); gp = cu; left -= cu
    lp += left * (1 - carry); gp += left * carry
    assert close(lp + gp, proceeds)
    return lp, gp, p, cu_full


lp, gp, p, cu = waterfall(250)
rest = 250 - 100 - p - cu
assert f(p) == "46.93" and f(cu) == "11.73" and f(p / 4) == "11.73" and f(rest) == "91.33"
assert f(rest * .8) == "73.07" and f(rest * .2) == "18.27" and f(gp) == "30.00" and close(gp, .2 * 150) and close(lp, 220)
has(Q, "5.55", "$100", "$250", "8%", "80/20", "$46.93", "100%", "20%", "$11.73", "$91.33", "80%", "$73.07",
    "$18.27", "$30.00", "$150", "$220")

assert f(irr_m(2.5, 5) * 100, 1) == "20.1" and f(irr_m(2.2, 5) * 100, 1) == "17.1"
has(Q, "5.56", "$100", "$250", "2.5x", "20.1%", "$220", "2.2x", "17.1%")

lp140, gp140, _, _ = waterfall(140)
lp160, gp160, _, _ = waterfall(160)
r160 = 160 - 100 - p - cu
assert lp140 == 140 and gp140 == 0 and 140 - 100 == 40 < p
assert f(r160) == "1.33" and f(r160 * .8) == "1.07" and f(r160 * .2) == "0.27" and f(gp160) == "12.00" and close(gp160, .2 * 60)
has(Q, "5.57", "$140", "$160", "$100", "$40", "$46.93", "$11.73", "$1.33", "80/20", "$1.07", "$0.27", "$12.00",
    "20%", "$60")

# 5.58 take-private
offer = 40 * 1.3
eqv = offer * 50e6
ev = eqv + 400e6
assert close(offer, 52) and close(eqv, 2.6e9) and close(ev, 3.0e9) and close(ev / 300e6, 10)
has(Q, "5.58", "30%", "$40", "$400", "$300", "$52", "$2.6", "$3.0", "10.0x", "75%")

# 5.59 credit tightens: 4.67 with $400 of debt
ex_eq = 140 * 9 - (400 - 250)
mx = ex_eq / 1.2 ** 5
old = (140 * 9 - 250) / 1.2 ** 5 + 500
assert 140 * 9 == 1260 and ex_eq == 1110 and f(mx) == "446.08" and f(mx + 400) == "846.08" and f(old) == "905.90"
assert f((mx + 400) / 100, 1) == "8.5" and round(old - (mx + 400)) == 60
has(Q, "5.59", "$140", "9.0x", "20%", "$400", "$500", "$250", "$1,260", "$1,110", "$446.08", "$846.08", "8.5x",
    "$905.90", "$60")

# 5.60 distress
assert 60 * 7 == 420 and close(420 / 600, .7) and close(600 / 60, 10)
has(Q, "5.60", "$600", "$60", "7.0x", "$420", "70%", "10.0x")

# 5.1, 5.3 to 5.5, 5.8, 5.10, 5.11, 5.13, 5.40 to 5.45, 5.49, 5.51 to 5.53 and 5.61 carry no figures
done(Q, 5)

