from _bs import close
house, mortgage = 500, 300
assert close(house - mortgage, 200)
price, shares, debt, cash = 8, 100, 300, 100
eq = price * shares
ev = eq + debt - cash
assert close(eq, 800) and close(ev, 1000)
print("enterprise-value-vs-equity-value: OK")
