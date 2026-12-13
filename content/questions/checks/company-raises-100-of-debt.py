from _bs import TAX, close, balance
debt, rate, repay = 100, 0.10, 20
# day one
assert close(balance({"cash": debt}, {"debt": debt}, {}, "raise"), 100)
# year one interest paid in cash
interest = debt * rate
ni = -interest * (1 - TAX)
assert close(interest, 10) and close(ni, -7.5) and close(interest * TAX, 2.5)
assert close(balance({"cash": ni}, {}, {"re": ni}, "interest"), -7.5)
# repayment
assert close(balance({"cash": -repay}, {"debt": -repay}, {}, "repay"), -20)
# cumulative
cash = debt + ni - repay
assert close(cash, 72.5)
assert close(balance({"cash": cash}, {"debt": debt - repay}, {"re": ni}, "cumulative"), 72.5)
# PIK follow-up: non-cash interest, tax-deductible
pik_cash = ni + interest
assert close(pik_cash, 2.5)
assert close(balance({"cash": pik_cash}, {"debt": interest}, {"re": ni}, "pik"), 2.5)
print("company-raises-100-of-debt: OK")
