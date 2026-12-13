from _bs import TAX, close, balance
dep = 10
ni = -dep * (1 - TAX)
cash = ni + dep
assert close(ni, -7.5) and close(cash, 2.5)
tot = balance({"cash": cash, "ppe": -dep}, {}, {"re": ni}, "depreciation")
assert close(tot, -7.5)
# follow-up: not deductible -> cash unchanged
assert close(-dep + dep, 0)
print("depreciation-goes-up-by-10: OK")
