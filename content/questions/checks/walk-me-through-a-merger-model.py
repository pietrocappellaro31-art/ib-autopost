from _ma import *
assert close(B_EPS, 2.5) and close(PRICE, 520) and close(OFFER / T_PX - 1, 0.30)
stock = debt = PRICE / 2
assert close(stock / B_PX, 5.2)
assert close(debt * R_DEBT * (1 - TAX), 11.7)
ni, sh, eps = pro_forma(stock=stock, debt=debt)
assert close(ni, 278.3) and close(sh, 105.2)
assert round(eps, 2) == 2.65 and r1(accretion(eps)) == 5.8
print("walk-me-through-a-merger-model: OK")
