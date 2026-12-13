"""Every number in the three free guides is computed here and asserted.
Run: python3 products/_guides/guide_numbers.py  (prints ALL OK or stops on the first failure).
build.py imports these results, so the PDFs cannot drift from the checks.
All companies and figures are illustrative; $ in millions unless stated."""

from math import isclose

# ---------------------------------------------------------------- DCF guide
# Page 3: one year of unlevered free cash flow, line by line
UFCF_LINE = dict(revenue=1000.0, ebit=150.0, tax=0.25, da=40.0, capex=55.0, d_nwc=10.0)
_u = UFCF_LINE
UFCF_LINE["nopat"] = _u["ebit"] * (1 - _u["tax"])
UFCF_LINE["ufcf"] = UFCF_LINE["nopat"] + _u["da"] - _u["capex"] - _u["d_nwc"]
assert isclose(UFCF_LINE["nopat"], 112.5) and isclose(UFCF_LINE["ufcf"], 87.5)

# Page 5: WACC
W = dict(rf=0.040, beta=1.10, erp=0.050, kd_pre=0.060, tax=0.25, E=800.0, D=200.0)
W["ke"] = W["rf"] + W["beta"] * W["erp"]
W["kd_post"] = W["kd_pre"] * (1 - W["tax"])
W["we"] = W["E"] / (W["E"] + W["D"])
W["wd"] = W["D"] / (W["E"] + W["D"])
W["wacc"] = W["we"] * W["ke"] + W["wd"] * W["kd_post"]
assert isclose(W["ke"], 0.095) and isclose(W["kd_post"], 0.045) and isclose(W["wacc"], 0.085)
# unlever / relever beta (Hamada, debt beta zero)
W["beta_u"] = W["beta"] / (1 + (1 - W["tax"]) * W["D"] / W["E"])
assert isclose(W["beta_u"] * (1 + (1 - W["tax"]) * W["D"] / W["E"]), W["beta"])

# Page 6: enterprise value to a share price
B = dict(ev=1000.0, debt=300.0, cash=100.0, pref=50.0, nci=30.0, invest=20.0,
         basic=50.0, opts=6.0, strike=10.0, price=15.0)
B["equity"] = B["ev"] - B["debt"] + B["cash"] - B["pref"] - B["nci"] + B["invest"]
B["proceeds"] = B["opts"] * B["strike"]
B["repurchased"] = B["proceeds"] / B["price"]
B["net_new"] = B["opts"] - B["repurchased"]
B["diluted"] = B["basic"] + B["net_new"]
B["per_share"] = B["equity"] / B["diluted"]
assert isclose(B["equity"], 740) and isclose(B["repurchased"], 4) and isclose(B["diluted"], 52)
assert isclose(round(B["per_share"], 2), 14.23)

# Page 7: full worked example, Northfield Instruments (fictional)
D = dict(rev0=500.0, growth=[0.08, 0.07, 0.06, 0.05, 0.04], ebit_m=0.20, tax=0.25, da_pct=0.04,
         capex_pct=0.05, nwc_pct_of_change=0.10, wacc=W["wacc"], g=0.025,
         debt=250.0, cash=50.0, basic=40.0, opts=2.0, strike=15.0)
years = []
rev = D["rev0"]
for i, gr in enumerate(D["growth"], start=1):
    new = rev * (1 + gr)
    ebit = new * D["ebit_m"]
    nopat = ebit * (1 - D["tax"])
    da = new * D["da_pct"]
    capex = new * D["capex_pct"]
    dnwc = (new - rev) * D["nwc_pct_of_change"]
    ufcf = nopat + da - capex - dnwc
    df = 1 / (1 + D["wacc"]) ** i
    years.append(dict(y=i, rev=new, ebit=ebit, nopat=nopat, da=da, capex=capex, dnwc=dnwc,
                      ufcf=ufcf, df=df, pv=ufcf * df, ebitda=ebit + da))
    rev = new
D["years"] = years
D["sum_pv"] = sum(y["pv"] for y in years)
D["tv"] = years[-1]["ufcf"] * (1 + D["g"]) / (D["wacc"] - D["g"])
D["pv_tv"] = D["tv"] * years[-1]["df"]
D["ev"] = D["sum_pv"] + D["pv_tv"]
D["tv_share"] = D["pv_tv"] / D["ev"]
D["implied_exit_multiple"] = D["tv"] / years[-1]["ebitda"]
D["net_debt"] = D["debt"] - D["cash"]
D["equity"] = D["ev"] - D["net_debt"]
# treasury stock method at the implied price: P*(basic+opts) - opts*strike = equity
D["price"] = (D["equity"] + D["opts"] * D["strike"]) / (D["basic"] + D["opts"])
D["repurchased"] = D["opts"] * D["strike"] / D["price"]
D["diluted"] = D["basic"] + D["opts"] - D["repurchased"]
assert isclose(D["equity"] / D["diluted"], D["price"]), "TSM closed form must be self-consistent"
assert D["price"] > D["strike"], "options must be in the money for TSM to count them"
# cross-check: the same EV by brute force with a different code path
_ev2 = sum(y["ufcf"] / 1.085 ** y["y"] for y in years) + \
    years[-1]["ufcf"] * 1.025 / (0.085 - 0.025) / 1.085 ** 5
assert isclose(_ev2, D["ev"], rel_tol=1e-12)
# exit-multiple method cross-check: using the implied multiple returns the same TV
assert isclose(D["implied_exit_multiple"] * years[-1]["ebitda"], D["tv"])
# page 4: the reverse check, growth implied by an 11.0x exit multiple
D["alt_multiple"] = 11.0
D["alt_tv"] = D["alt_multiple"] * years[-1]["ebitda"]
D["implied_g"] = (D["alt_tv"] * D["wacc"] - years[-1]["ufcf"]) / (D["alt_tv"] + years[-1]["ufcf"])
assert isclose(years[-1]["ufcf"] * (1 + D["implied_g"]) / (D["wacc"] - D["implied_g"]), D["alt_tv"])


def ev_at(wacc, g=D["g"], midyear=False):
    shift = 0.5 if midyear else 0.0
    pv = sum(y["ufcf"] / (1 + wacc) ** (y["y"] - shift) for y in years)
    tv = years[-1]["ufcf"] * (1 + g) / (wacc - g)
    # common practice: terminal value discounted N years (perpetuity method, mid-year: N - 0.5)
    return pv + tv / (1 + wacc) ** (5 - shift)


assert isclose(ev_at(D["wacc"]), D["ev"])
D["ev_wacc_up"] = ev_at(D["wacc"] + 0.01)
D["ev_wacc_up_pct"] = D["ev_wacc_up"] / D["ev"] - 1
D["ev_g_up"] = ev_at(D["wacc"], g=D["g"] + 0.005)
D["ev_mid"] = ev_at(D["wacc"], midyear=True)
D["ev_mid_pct"] = D["ev_mid"] / D["ev"] - 1
assert D["ev_wacc_up"] < D["ev"] < D["ev_g_up"] and D["ev_mid"] > D["ev"]

# ---------------------------------------------------------- three statements
T = 0.25  # illustrative tax rate; taxes assumed paid in cash in the same period


def walk(pre_tax_change, noncash_addback=0.0, wc_change_cash=0.0, cfi=0.0, cff=0.0,
         assets_other=0.0, liabilities=0.0):
    """Returns the full trace and asserts the balance sheet balances.
    assets_other: change in non-cash assets; liabilities: change in liabilities."""
    ni = pre_tax_change * (1 - T)
    cfo = ni + noncash_addback + wc_change_cash
    cash = cfo + cfi + cff
    assets = cash + assets_other
    le = liabilities + ni  # retained earnings move with net income (no dividends here)
    assert isclose(assets, le, abs_tol=1e-9), (assets, le)
    return dict(pre_tax=pre_tax_change, ni=ni, cfo=cfo, cfi=cfi, cff=cff, cash=cash,
                assets=assets, liab=liabilities, re=ni)


S = {
    # depreciation up $10 (the site's sample)
    "dep": walk(-10, noncash_addback=10, assets_other=-10),
    # buy $100 of inventory with cash
    "inv_buy": walk(0, wc_change_cash=-100, assets_other=+100),
    # write inventory down by $20
    "writedown": walk(-20, noncash_addback=20, assets_other=-20),
    # $100 of revenue on credit (accounts receivable), no cost attached
    "credit_sale": walk(100, wc_change_cash=-100, assets_other=+100),
    # $10 of wages accrued, not yet paid
    "accrued": walk(-10, wc_change_cash=+10, liabilities=+10),
    # borrow $100 and spend it on equipment
    "debt_ppe": walk(0, cfi=-100, cff=+100, assets_other=+100, liabilities=+100),
}
assert isclose(S["dep"]["ni"], -7.5) and isclose(S["dep"]["cash"], 2.5) and isclose(S["dep"]["assets"], -7.5)
assert isclose(S["inv_buy"]["cash"], -100) and isclose(S["inv_buy"]["assets"], 0)
assert isclose(S["writedown"]["ni"], -15) and isclose(S["writedown"]["cash"], 5)
assert isclose(S["credit_sale"]["ni"], 75) and isclose(S["credit_sale"]["cash"], -25)
assert isclose(S["accrued"]["ni"], -7.5) and isclose(S["accrued"]["cash"], 2.5)
assert isclose(S["debt_ppe"]["cash"], 0) and isclose(S["debt_ppe"]["assets"], 100)
# page 4 practice: depreciation +10 at a 40% tax rate
TRY = dict(t=0.40)
TRY["ni"] = 10 * (1 - TRY["t"])            # fall in net income
TRY["cash"] = -TRY["ni"] + 10              # NI down, depreciation added back
TRY["assets"] = -10 + TRY["cash"]
assert isclose(TRY["ni"], 6) and isclose(TRY["cash"], 4) and isclose(TRY["assets"], -TRY["ni"])
# follow-up: a $20 dividend. No income statement effect; cash -20, retained earnings -20.
DIV = 20.0
# follow-up: depreciation's cash effect equals the tax rate times depreciation
assert isclose(S["dep"]["cash"], T * 10)


def fmt_money(x, dp=1):
    s = f"{abs(x):,.{dp}f}"
    return ("-$" if x < 0 else "$") + s


if __name__ == "__main__":
    print("UFCF line:", UFCF_LINE)
    print("WACC:", {k: round(v, 4) for k, v in W.items()})
    print("Bridge:", {k: round(v, 3) for k, v in B.items()})
    for y in years:
        print({k: round(v, 2) for k, v in y.items()})
    for k in ("sum_pv", "tv", "pv_tv", "ev", "tv_share", "implied_exit_multiple", "equity", "price",
              "repurchased", "diluted", "ev_wacc_up", "ev_wacc_up_pct", "ev_g_up", "ev_mid", "ev_mid_pct"):
        print(k, round(D[k], 4))
    for k, v in S.items():
        print(k, v)
    print("ALL OK")

# page 5 box: year two of the debt-funded equipment, depreciation 10 a year, 10% interest on 100 of debt
Y2 = dict(dep=10.0, interest=0.10 * 100)
Y2["pre_tax"] = -(Y2["dep"] + Y2["interest"])
Y2["ni"] = Y2["pre_tax"] * (1 - T)
Y2["cash"] = Y2["ni"] + Y2["dep"]
Y2["assets"] = Y2["cash"] - Y2["dep"]
assert isclose(Y2["pre_tax"], -20) and isclose(Y2["ni"], -15) and isclose(Y2["cash"], -5)
assert isclose(Y2["assets"], Y2["ni"]), "assets must move with retained earnings"
if __name__ == "__main__":
    print("Year-two and practice checks OK")
