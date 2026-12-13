"""Numbers check: sb-equity-method (30% of a $100M profit, no dividend: income +$30M, cash +$0)."""
from _common import house


def equity_method(stake, net_income, dividends):
    income = stake * net_income
    cash = stake * dividends
    cfo_adjustment = -income + cash               # equity income out, dividends received in
    investment_change = income - cash
    return income, cash, cfo_adjustment, investment_change


inc, cash, adj, inv = equity_method(0.30, 100, 0)
assert (round(inc), round(cash), round(adj), round(inv)) == (30, 0, -30, 30)         # the payoff
inc, cash, adj, inv = equity_method(0.30, 100, 40)
assert (round(inc), round(cash), round(inv)) == (30, 12, 18)                          # close
inc, cash, adj, inv = equity_method(0.30, -50, 0)
assert (round(inc), round(cash), round(inv)) == (-15, 0, -15)                         # bonus
inc, cash, adj, inv = equity_method(0.20, 60, 30)
assert (round(inc, 1), round(cash, 1), round(100 + inv, 1)) == (12.0, 6.0, 106.0)     # Financial Edge's example
house("sb-equity-method")
