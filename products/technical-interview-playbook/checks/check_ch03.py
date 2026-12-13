"""Checks every number in Chapter 3 of the Technical Interview Playbook (valuation): 3.1 to 3.88 (batches 4 and 5).
For each numeric answer: compute it here, assert the arithmetic, then assert the computed figures appear in the printed
answer. Also asserts that 3.32, 3.46 and 3.70 keep the free sample's wording. Run from the repo root:
    python3 products/technical-interview-playbook/checks/check_ch03.py"""
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _common import load, has, close, done, _fail  # noqa: E402

Q = load(3)
t = 0.25
byid = {q["id"]: q for q in Q.Q}


def f(x, d=2):
    return f"{x:,.{d}f}"


def pv(cf, r, n):
    return cf / (1 + r) ** n


def gordon(next_cf, r, g):
    assert r > g
    return next_cf / (r - g)


# ---- free-sample wording held (site/static/downloads/technical-interview-playbook-free-sample.pdf) ----
for frag in ("Project unlevered free cash flow for a period, usually five to ten years.",
             "using either the perpetuity growth method or an exit multiple",
             "Discount the cash flows and terminal value to today at WACC",
             "the share of value in the terminal value and the implied exit multiple or growth rate"):
    if frag not in byid["3.32"]["a"]:
        _fail.append(f"3.32 drifted from the free sample: '{frag}'")
if "WACC, terminal growth or multiple, and the margin and growth path" not in byid["3.32"]["fu"]:
    _fail.append("3.32 follow-up drifted from the free sample")
for frag in ("100 × 1.02 / 0.06 = $1,700", "next year's cash flow goes in the numerator", "about $1,157",
             "discounted five years"):
    if frag not in byid["3.46"]["a"]:
        _fail.append(f"3.46 drifted from the free sample: '{frag}'")
if "100 × 1.03 / 0.05 = $2,060, 21% higher" not in byid["3.46"]["fu"]:
    _fail.append("3.46 follow-up drifted from the free sample")

# 3.4 football field bar
lo, hi = 8.0 * 200, 10.0 * 200
assert (lo, hi) == (1600, 2000) and (lo - 400, hi - 400) == (1200, 1600)
assert ((lo - 400) / 50, (hi - 400) / 50) == (24.0, 32.0)
has(Q, "3.4", "8.0x", "10.0x", "$200", "$400", "$1,600", "$2,000", "$1,200", "$24.00", "$32.00")

# 3.7 sum of the parts
a_, b_ = 100 * 8.0, 50 * 12.0
assert (a_, b_) == (800, 600) and a_ + b_ == 1400 and a_ + b_ - 300 == 1100
assert f((1100 - 1000) / 1100 * 100, 1) == "9.1"
has(Q, "3.7", "$100", "8.0x", "$50", "12.0x", "$300", "$800", "$600", "$1,400", "$1,100", "$1,000", "9.1%")

# 3.9 (figures are the premise only)
has(Q, "3.9", "$30", "$45")

# 3.14 LTM
assert 1000 + 800 - 720 == 1080
has(Q, "3.14", "$1,000", "$800", "$720", "$1,080")

# 3.15 calendarisation: Jan-Mar 2026 in FY Mar-26, Apr-Dec 2026 in FY Mar-27
assert close(3 / 12 * 100, 25) and close(9 / 12 * 120, 90) and close(25 + 90, 115)
has(Q, "3.15", "$100", "$120", "$25", "$90", "$115")

# 3.17 mean, median, quartiles
m = [7.0, 8.0, 9.0, 10.0, 16.0]
assert statistics.mean(m) == 10.0 and statistics.median(m) == 9.0 and statistics.mean(m[:4]) == 8.5
qs = statistics.quantiles(m, n=4, method="inclusive")
assert qs[0] == 8.0 and qs[2] == 10.0
assert 50 * 9.0 == 450 and 50 * 10.0 == 500
has(Q, "3.17", "7.0x", "8.0x", "9.0x", "10.0x", "16.0x", "$50", "$450", "$500", "8.5x")

# 3.18 comps to a share price, two routes
ev_ = 200 * 9.0; eq_ = ev_ - 500
assert ev_ == 1800 and eq_ == 1300 and eq_ / 100 == 13.0
assert 90 * 15.0 == 1350 and 1350 / 100 == 13.5
has(Q, "3.18", "9.0x", "15.0x", "$200", "$90", "$500", "$1,800", "$1,300", "$13.00", "$1,350", "$13.50")

# 3.20 PEG
assert 20.0 / 10 == 2.0 and 30.0 / 20 == 1.5
has(Q, "3.20", "20.0x", "10%", "30.0x", "20%")

# 3.21 normalised EBITDA
assert 90 + 15 == 105 and close(945 / 105, 9.0) and close(945 / 90, 10.5)
has(Q, "3.21", "$90", "$15", "$945", "$105", "9.0x", "10.5x")

# 3.25 points to 2.49: 25% premium, 10.0x to 12.0x (asserted in check_ch02 too)
assert close((40 * 1.25 * 100 + 1000) / 500, 12.0) and close((40 * 100 + 1000) / 500, 10.0)
has(Q, "3.25", "25%", "10.0x", "12.0x")

# 3.26 strategic vs financial buyer
assert 100 * 9.0 == 900 and (100 + 20) * 9.0 == 1080 and close(1080 / 100, 10.8)
has(Q, "3.26", "$100", "9.0x", "$20", "$900", "$120", "$1,080", "10.8x")

# 3.27 premiums paid
assert close(52 / 40 - 1, 0.30) and f((52 / 46 - 1) * 100, 1) == "13.0"
has(Q, "3.27", "$40", "$46", "$52", "30%", "13.0%")

# 3.28 and 3.29 unlevered FCF two ways, same company; 3.31 levered FCF
ebit, da, capex, dnwc, interest = 200, 50, 70, 20, 40
nopat = ebit * (1 - t)
ufcf = nopat + da - capex - dnwc
assert nopat == 150 and ufcf == 110
has(Q, "3.28", "$200", "$50", "$70", "$20", "25%", "$150", "$110")
ebt = ebit - interest; ni = ebt * (1 - t); tax = ebt * t
assert (ebt, tax, ni) == (160, 40, 120) and interest * (1 - t) == 30 and interest * t == 10
assert ni + interest * (1 - t) + da - dnwc - capex == ufcf
has(Q, "3.29", "$40", "$120", "25%", "$30", "$50", "$20", "$70", "$110", "$200", "$160", "$10")
cfo = ni + da - dnwc; lfcf = cfo - capex
assert cfo == 150 and lfcf == 80 and ufcf - lfcf == interest * (1 - t) == 30 and lfcf - 20 == 60
has(Q, "3.31", "$110", "$120", "$50", "$20", "$150", "$70", "$80", "$30", "$60")

# 3.35 discounting
pvs = [pv(100, .1, 1), pv(110, .1, 2), pv(121, .1, 3)]
assert all(f(x) == "90.91" for x in pvs) and f(sum(pvs)) == "272.73"
has(Q, "3.35", "$100", "$110", "$121", "10%", "$90.91", "$272.73")

# 3.36 mid-year convention
assert f(pv(100, .1, 1)) == "90.91" and f(pv(100, .1, .5)) == "95.35"
assert f((1.1 ** .5 - 1) * 100, 1) == "4.9"
has(Q, "3.36", "$100", "10%", "$90.91", "$95.35", "4.9%")

# 3.37 stub period
stub = 3 / 12 * 120
assert stub == 30 and f(pv(30, .1, .25)) == "29.29" and f(pv(130, .1, 1.25)) == "115.40"
assert f(pv(30, .1, .125)) == "29.64" and f(pv(130, .1, .75)) == "121.03"
has(Q, "3.37", "$120", "$130", "10%", "$30", "$29.29", "$115.40", "$29.64", "$121.03")

# 3.38 EV to share price
assert 2400 - 600 + 200 == 2000 and 2000 / 50 == 40.0
has(Q, "3.38", "$2,400", "$600", "$200", "$2,000", "$40.00")

# 3.39 (figure is the premise only)
has(Q, "3.39", "60%")

# 3.40 WACC sensitivity
v8, v9, v7 = gordon(100, .08, .02), gordon(100, .09, .02), gordon(100, .07, .02)
assert f(v8, 0) == "1,667" and f(v9, 0) == "1,429" and close(v7, 2000)
assert f((1 - v9 / v8) * 100, 0) == "14" and close(v7 / v8 - 1, 0.20)
has(Q, "3.40", "$100", "2%", "8%", "7%", "9%", "$1,667", "$1,429", "14%", "$2,000", "20%")

# 3.44 exit multiple terminal value
tv = 200 * 8.0
assert tv == 1600 and f(1.1 ** 5, 3) == "1.611" and f(pv(tv, .1, 5), 0) == "993"
has(Q, "3.44", "$200", "8.0x", "10%", "$1,600", "$993")

# 3.45 growth close to WACC
assert close(gordon(100, .08, .07), 10000, 1e-6)
has(Q, "3.45", "2%", "3%", "8%", "7%", "$100", "1%", "$10,000")

# 3.46 perpetuity TV (free sample)
tv = 100 * 1.02 / (0.08 - 0.02)
assert close(tv, 1700) and f(pv(tv, .08, 5), 0) == "1,157"
tv3 = 100 * 1.03 / (0.08 - 0.03)
assert close(tv3, 2060) and f((tv3 / tv - 1) * 100, 0) == "21"
has(Q, "3.46", "$100", "8%", "2%", "$1,700", "$1,157", "3%", "$2,060", "21%")

# 3.47 cross-checks: implied multiple and implied growth
assert close(1700 / 170, 10.0)
g = (1600 * .08 - 100) / (1600 + 100)
assert close(1600 * .08 - 100, 28) and f(g * 100, 1) == "1.6"
assert close(100 * (1 + g) / (.08 - g), 1600, 1e-9)          # the implied rate gives back the terminal value
has(Q, "3.47", "$1,700", "$170", "10.0x", "$1,600", "$100", "8%", "$28", "1.6%")

# 3.48 share of value in the terminal value (3.46's $1,157)
assert 400 + 1157 == 1557 and f(1157 / 1557 * 100, 1) == "74.3"
has(Q, "3.48", "$400", "$1,157", "$1,557", "74.3%")

# 3.49 premise figures
has(Q, "3.49", "15%", "2%")

# 3.50 negative growth
tv = 100 * (1 - .02) / (.10 + .02)
assert f(tv, 0) == "817" and close(100 * .98, 98) and f(tv / 100, 1) == "8.2" and close(gordon(100, .10, 0) / 100, 10.0)
has(Q, "3.50", "$100", "10%", "2%", "$98", "12%", "$817", "8.2", "10.0")

# ======================= batch 5: 3.51 to 3.88 =======================
# 3.70 free-sample wording held exactly
if byid["3.70"]["q"] != ("A company has $600 of equity, $400 of debt, a cost of equity of 10%, a pre-tax cost of debt "
                         "of 6% and a 25% tax rate. What is WACC?"):
    _fail.append("3.70 question drifted from the free sample")
if byid["3.70"]["a"] != ("0.6 × 10% + 0.4 × 6% × 0.75 = 6.0% + 1.8% = 7.8%. Variant: equity $700, debt $300, cost of "
                         "equity 11%, pre-tax cost of debt 5%: 0.7 × 11% + 0.3 × 5% × 0.75 = 7.70% + 1.125% = 8.825%."):
    _fail.append("3.70 answer drifted from the free sample")
if byid["3.70"]["trap"] != ("Forgetting to tax-affect the cost of debt, or weighting by book values rather than market "
                            "values, are the two classic slips."):
    _fail.append("3.70 trap drifted from the free sample")


def wacc(parts):
    """parts: list of (value, cost, tax_affected)"""
    tot = sum(v for v, _, _ in parts)
    return sum(v / tot * c * ((1 - t) if ta else 1) for v, c, ta in parts)


def unlever(bl, de, tax):
    return bl / (1 + (1 - tax) * de)


def relever(bu, de, tax):
    return bu * (1 + (1 - tax) * de)


# 3.51 tax rate up
assert 200 * .75 == 150 and close(200 * .70, 140) and close(150 - 200 * .70, 10) and close(10 / .08, 125)
has(Q, "3.51", "$200", "25%", "30%", "75%", "70%", "$150", "$140", "$10", "8%", "$125")

# 3.52 depreciation up $10: +$2.50
d_ebit = -10; d_tax = d_ebit * t; d_nopat = d_ebit - d_tax; d_ufcf = d_nopat + 10
assert close(d_tax, -2.5) and close(d_nopat, -7.5) and close(d_ufcf, 2.5)
has(Q, "3.52", "$10", "25%", "$2.50", "$7.50")

# 3.53 receivables 20% -> 15% of revenue
assert 1000 * .20 == 200 and 1000 * .15 == 150 and 200 - 150 == 50
assert close(.15 * 100, 15) and close(.20 * 100, 20) and close(20 - 15, 5) and 1100 - 1000 == 100
has(Q, "3.53", "$1,000", "20%", "15%", "$1,100", "$200", "$150", "$50", "$100", "$15", "$20", "$5")

# 3.54 capex +$20 every year incl. the final year
ann = (1 - 1.08 ** -5) / .08
assert f(ann, 3) == "3.993" and f(20 * ann, 0) == "80"
dtv = 20 * 1.02 / (.08 - .02)
assert close(dtv, 340, 1e-9) and f(pv(dtv, .08, 5), 0) == "231"
tot = 20 * ann + pv(dtv, .08, 5)
assert f(tot, 0) == "311" and 0.72 < pv(dtv, .08, 5) / tot < 0.78          # "three quarters"
has(Q, "3.54", "$20", "8%", "2%", "$80", "3.993", "$340", "$231", "$311")

# 3.55 real rate
assert f((1.08 / 1.02 - 1) * 100, 1) == "5.9" and close(.08 - .02, .06)
has(Q, "3.55", "8%", "2%", "5.9%", "6%")

# 3.56 reverse DCF
g = .09 - 100 / 2000
assert close(g, .04) and close(100 / 2000, .05) and close(gordon(100, .09, g), 2000, 1e-9)
has(Q, "3.56", "$2,000", "$100", "9%", "5%", "4%", "2%", "3%")


def value_driver(nopat, roic, wacc_, g):
    reinv = g / roic if g else 0
    fcf = nopat * (1 - reinv)
    return reinv, fcf, fcf / (wacc_ - g)


# 3.57 growth, ROIC and value
r15, f15, v15 = value_driver(100, .15, .08, .03)
r8, f8, v8 = value_driver(100, .08, .08, .03)
_, _, v0 = value_driver(100, .08, .08, 0)
r6, f6, v6 = value_driver(100, .06, .08, .03)
assert close(r15, .20) and close(f15, 80) and close(v15, 1600, 1e-9)
assert close(r8, .375) and close(f8, 62.5) and close(v8, 1250, 1e-9) and close(v0, 1250, 1e-9)
assert close(r6, .50) and close(f6, 50) and close(v6, 1000, 1e-9)
has(Q, "3.57", "$100", "8%", "3%", "15%", "20%", "$80", "$1,600", "37.5%", "$62.50", "5%", "$1,250", "6%", "50%",
    "$50", "$1,000")

# 3.58 NOLs
sav = 100 * t / 2
assert close(sav, 12.5) and f(pv(sav, .1, 1)) == "11.36" and f(pv(sav, .1, 2)) == "10.33"
assert f(pv(sav, .1, 1) + pv(sav, .1, 2)) == "21.69" and 100 * t == 25
has(Q, "3.58", "$100", "25%", "10%", "$25", "$12.50", "$11.36", "$10.33", "$21.69", "80%", "50%")

# 3.61 terminal year without reinvestment
reinv = .03 / .12
model_tv = 120 * 1.03 / (.09 - .03)
fcf_next = 120 * 1.03 * (1 - reinv)
right_tv = fcf_next / (.09 - .03)
assert close(reinv, .25) and close(model_tv, 2060, 1e-9) and close(fcf_next, 92.7, 1e-9) and close(right_tv, 1545, 1e-9)
assert close(model_tv - right_tv, 515, 1e-9) and close((model_tv - right_tv) / right_tv, 1 / 3, 1e-9)
has(Q, "3.61", "$120", "3%", "9%", "12%", "25%", "$2,060", "75%", "$92.70", "6%", "$1,545", "$515")

# 3.64 CAPM
assert close(.04 + 1.2 * .05, .10) and close(1.2 * .05, .06)
has(Q, "3.64", "4%", "1.2", "5%", "6%", "10%")

# 3.65 adjusted beta (Blume)
assert f(2 / 3 * 1.5 + 1 / 3 * 1.0, 2) == "1.33"
has(Q, "3.65", "1.5", "1.33")

# 3.68 after-tax cost of debt
assert close(.06 * (1 - t), .045)
has(Q, "3.68", "6%", "25%", "4.5%", "3%")

# 3.69 book vs market weights
assert 300 / 600 == .5 and 900 / 1200 == .75 and 300 / 1200 == .25
has(Q, "3.69", "$300", "$900", "50%", "$1,200", "75%", "25%")

# 3.70 WACC (free sample)
assert close(wacc([(600, .10, False), (400, .06, True)]), .078)
assert close(.6 * .10, .06) and close(.4 * .06 * .75, .018)
assert close(wacc([(700, .11, False), (300, .05, True)]), .08825)
assert close(.7 * .11, .077) and close(.3 * .05 * .75, .01125)
has(Q, "3.70", "$600", "$400", "10%", "6%", "25%", "6.0%", "1.8%", "7.8%", "$700", "$300", "11%", "5%", "7.70%",
    "1.125%", "8.825%")

# 3.71 unlever
bu = unlever(1.2, .5, t)
assert close(1 + .75 * .5, 1.375) and f(bu, 3) == "0.873"
has(Q, "3.71", "1.2", "50%", "25%", "1.375", "0.873")

# 3.72 relever and cost of equity (from the rounded 0.873 as printed, and from the unrounded beta)
for b in (0.873, bu):
    bl = relever(b, .3, t)
    assert f(bl, 3) == "1.069" and f((.04 + bl * .05) * 100, 2) == "9.35"
assert close(1 + .75 * .3, 1.225)
has(Q, "3.72", "0.873", "30%", "25%", "4%", "5%", "1.225", "1.069", "9.35%")

# 3.74 WACC as debt is added (Hamada, debt beta zero)
ke0 = .04 + 1.0 * .05
bl = relever(1.0, .5, t)
ke = .04 + bl * .05
w = wacc([(2, ke, False), (1, .05, True)])
assert close(ke0, .09) and close(bl, 1.375) and close(ke, .10875) and close(w, .085)
assert close(2 / 3 * ke, .0725) and close(1 / 3 * .05 * .75, .0125)
has(Q, "3.74", "4%", "1.0", "5%", "50%", "25%", "9.0%", "1.375", "10.875%", "75%", "7.25%", "1.25%", "8.5%")

# 3.78 currency conversion of the discount rate
r = 1.08 * 1.05 / 1.02 - 1
assert f(r * 100, 1) == "11.2" and r > .11
has(Q, "3.78", "8%", "2%", "5%", "11.2%", "3%", "11%")

# 3.79 WACC with preferred stock
w = wacc([(500, .11, False), (100, .08, False), (400, .06, True)])
assert close(w, .081) and close(.5 * .11, .055) and close(.1 * .08, .008) and close(.4 * .06 * .75, .018)
has(Q, "3.79", "$500", "11%", "$100", "8%", "$400", "6%", "25%", "50%", "10%", "40%", "$1,000", "75%", "5.5%",
    "0.8%", "1.8%", "8.1%")

# 3.83 justified P/B
pb = (.12 - .03) / (.10 - .03)
assert f(pb, 2) == "1.29" and f(pb * 40, 2) == "51.43" and f(1.29 * 40, 2) == "51.60"   # hence "unrounded"
has(Q, "3.83", "12%", "10%", "3%", "$40", "9%", "7%", "1.29x", "$51.43", "1.0x")

# 3.84 dividend discount model
p = 2.00 / (.09 - .04)
assert close(p, 40) and close(p / 4.00, 10)
has(Q, "3.84", "$2.00", "9%", "4%", "$40.00", "$4.00", "10.0x")

# 3.85 IPO discount
assert close(25 * (1 - .10), 22.5)
has(Q, "3.85", "$25", "10%", "$22.50")

# 3.59, 3.60, 3.62, 3.63, 3.66, 3.67, 3.73, 3.75 to 3.77, 3.80 to 3.82, 3.86 to 3.88 carry no figures

# 3.1 to 3.3, 3.5, 3.6, 3.8, 3.10 to 3.13, 3.16, 3.19, 3.22 to 3.24, 3.30, 3.32 to 3.34, 3.41 to 3.43 carry no
# checked figures (3.24's "three to five years" is a convention, written in words)
done(Q, 3)
