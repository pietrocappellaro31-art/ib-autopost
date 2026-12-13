from _bs import TAX, close, balance
wd = 10
ni = -wd * (1 - TAX)
cash = ni + wd
assert close(ni, -7.5) and close(cash, 2.5)
assert close(balance({"cash": cash, "asset": -wd}, {}, {"re": ni}, "deductible"), -7.5)
# no tax benefit at all
assert close(balance({"cash": 0, "asset": -wd}, {}, {"re": -wd}, "no tax"), -10)
print("asset-write-down-of-10: OK")
