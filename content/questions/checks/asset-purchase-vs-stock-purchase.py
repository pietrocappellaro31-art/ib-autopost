from _ma import *
basis = 300
step = PRICE - basis
assert close(step, 220)
ded = step / 15
assert round(ded, 2) == 14.67
save = ded * TAX
assert round(save, 2) == 3.67 and close(save * 15, 55)
print("asset-purchase-vs-stock-purchase: OK")
