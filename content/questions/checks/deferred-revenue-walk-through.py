from _bs import TAX, close, balance
pre, months = 120, 12
monthly = pre / months
assert close(monthly, 10)
# day one
assert close(balance({"cash": pre}, {"deferred_revenue": pre}, {}, "receipt"), 120)
# one month
ni = monthly * (1 - TAX)
cash = ni - monthly
assert close(ni, 7.5) and close(cash, -2.5) and close(monthly * TAX, 2.5)
assert close(balance({"cash": cash}, {"deferred_revenue": -monthly}, {"re": ni}, "month"), -2.5)
# full year
ni_year = pre * (1 - TAX)
cash_year = pre - pre * TAX
assert close(ni_year, 90) and close(cash_year, 90) and close(pre * TAX, 30)
assert close(pre + months * cash, 90)
print("deferred-revenue-walk-through: OK")
