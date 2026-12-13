"""Hypothetical deal on the page: $50 offer, $40 undisturbed, 100m shares, $1.0bn net debt, $500m EBITDA, $30 cash + $20 stock."""
from _dcf import rd

offer, undisturbed, shares_m, net_debt_m, ebitda_m, cash_ps, stock_ps = 50, 40, 100, 1000, 500, 30, 20
assert cash_ps + stock_ps == offer
rd((offer / undisturbed - 1) * 100, 0, 25)
eq = offer * shares_m
rd(eq / 1000, 1, 5.0)
ev = eq + net_debt_m
rd(ev / 1000, 1, 6.0)
rd(ev / ebitda_m, 1, 12.0)
rd(cash_ps / offer * 100, 0, 60); rd(stock_ps / offer * 100, 0, 40)
print("deal you followed: OK")
