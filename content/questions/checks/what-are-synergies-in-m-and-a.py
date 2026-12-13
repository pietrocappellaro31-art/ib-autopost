from _ma import *
base = pro_forma(stock=PRICE)[2]
assert r1(accretion(base)) == 5.1
syn = 20
ni, sh, eps = pro_forma(stock=PRICE, extra_ni=syn * (1 - TAX))
assert close(syn * (1 - TAX), 15) and close(ni, 305) and r1(accretion(eps)) == 10.5
ni, sh, eps = pro_forma(stock=PRICE, extra_ni=syn / 2 * (1 - TAX))
assert close(ni, 297.5) and r1(accretion(eps)) == 7.8
assert round(pro_forma(stock=PRICE, extra_ni=15)[2], 2) == 2.76
print("what-are-synergies-in-m-and-a: OK")
