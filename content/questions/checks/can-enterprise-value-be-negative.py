from _bs import close
mcap, debt, cash = 80, 0, 120
ev = mcap + debt - cash
assert close(ev, -40)
print("can-enterprise-value-be-negative: OK")
