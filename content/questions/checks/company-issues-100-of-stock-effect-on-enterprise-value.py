from _bs import close
eq, debt, cash = 1000, 300, 100
ev = lambda e, d, c: e + d - c
assert close(ev(eq, debt, cash), 1200)
# issue $100 of stock at market price, hold cash
assert close(ev(eq + 100, debt, cash + 100), 1200)
# use the cash to buy a $100 asset
assert close(ev(eq + 100, debt, cash), 1300)
# use the cash to repay $100 of debt
assert close(ev(eq + 100, debt - 100, cash), 1200)
print("company-issues-100-of-stock-effect-on-enterprise-value: OK")
