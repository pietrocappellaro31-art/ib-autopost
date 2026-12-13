from _ma import *
debt = stock = PRICE / 2
adv, fin_rate, term = 15, 0.02, 5
fin = debt * fin_rate
assert close(fin, 5.2)
amort = fin / term
assert close(amort, 1.04) and close(amort * (1 - TAX), 0.78)
lost = adv * R_CASH * (1 - TAX)
assert close(lost, 0.45)
ni, sh, eps = pro_forma(stock=stock, debt=debt, extra_ni=-amort * (1 - TAX) - lost)
assert close(ni, 277.07) and close(sh, 105.2) and r1(accretion(eps)) == 5.3
assert r1(accretion(pro_forma(stock=stock, debt=debt)[2])) == 5.8
assert round(eps, 2) == 2.63
print("how-are-transaction-fees-treated-in-a-merger-model: OK")
