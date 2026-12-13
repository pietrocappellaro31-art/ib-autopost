from _bs import close
eq, debt, cash = 1000, 300, 100
ev = lambda e, d, c: e + d - c
assert close(ev(eq, debt, cash), 1200)
assert close(ev(eq, debt + 100, cash + 100), 1200)        # hold the cash
assert close(ev(eq - 100, debt + 100, cash), 1200)        # buy back stock
assert close(ev(eq - 100, debt + 100, cash), 1200)        # pay a dividend
assert close(ev(eq, debt + 100, cash), 1300)              # buy an asset
print("company-raises-100-of-debt-effect-on-enterprise-value: OK")
