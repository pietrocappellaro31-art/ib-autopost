from _ma import *
ni, sh, eps = pro_forma(stock=PRICE)
assert close(sh, 110.4) and close(ni, 290) and r1(accretion(eps)) == 5.1 and round(eps, 2) == 2.63
assert r1(10.4 / 110.4) == 9.4
ni, sh, eps = pro_forma(debt=PRICE)
assert close(PRICE * R_DEBT * (1 - TAX), 23.4) and close(ni, 266.6) and r1(accretion(eps)) == 6.6
ni, sh, eps = pro_forma(cash=PRICE)
assert close(PRICE * R_CASH * (1 - TAX), 15.6) and close(ni, 274.4) and r1(accretion(eps)) == 9.8
ni, sh, eps = pro_forma(stock=PRICE, b_px=25)
assert close(sh, 120.8) and r1(accretion(eps)) == -4.0
assert round(pro_forma(debt=PRICE)[2], 2) == 2.67 and round(pro_forma(cash=PRICE)[2], 2) == 2.74 and round(pro_forma(stock=PRICE, b_px=25)[2], 2) == 2.40
print("cash-vs-stock-in-an-acquisition: OK")
