from _ma import *
ty = T_NI / PRICE
assert round(ty * 100, 1) == 7.7 and close(PRICE / T_NI, 13)
cost_stock = B_NI / (B_SH * B_PX)
cost_debt = R_DEBT * (1 - TAX)
cost_cash = R_CASH * (1 - TAX)
assert close(cost_stock, 0.05) and close(cost_debt, 0.045) and close(cost_cash, 0.03)
blend = 0.5 * cost_stock + 0.5 * cost_debt
assert close(blend, 0.0475) and blend < ty
# the rule is exact: accretive iff weighted cost < target earnings yield; check it against the model
for s, d, c in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0.5, 0.5, 0)]:
    w = s * cost_stock + d * cost_debt + c * cost_cash
    eps = pro_forma(stock=s * PRICE, debt=d * PRICE, cash=c * PRICE)[2]
    assert (w < ty) == (eps > B_EPS)
# low P/E buyer ($25, P/E 10x) paying in stock: cost 10% > 7.7%, dilutive
assert close(B_NI / (B_SH * 25), 0.10)
assert pro_forma(stock=PRICE, b_px=25)[2] < B_EPS
print("what-makes-a-deal-accretive-or-dilutive: OK")
