from _ma import *
book, ppe_up, intang_up = 300, 40, 60
dtl = (ppe_up + intang_up) * TAX
assert close(dtl, 25)
fv = book + ppe_up + intang_up - dtl
assert close(fv, 375)
gw = PRICE - fv
assert close(gw, 145)
extra_da = ppe_up / 10 + intang_up / 5
assert close(extra_da, 16) and close(extra_da * (1 - TAX), 12)
ni, sh, eps = pro_forma(stock=PRICE, extra_ni=-extra_da * (1 - TAX))
assert close(ni, 278) and r1(accretion(eps)) == 0.7
assert round(eps, 2) == 2.52
print("walk-me-through-purchase-price-allocation: OK")
