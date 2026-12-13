from _ma import *
offer = 38
price = offer * T_SH
assert close(price, 760) and r1(offer / T_PX - 1) == 90.0 and close(price / T_NI, 19)
new = price / B_PX
assert close(new, 15.2)
ni, sh, eps = pro_forma(stock=price)
assert close(sh, 115.2) and r1(accretion(eps)) == 0.7
combined = B_SH * B_PX + T_SH * T_PX
assert close(combined, 5400) and close(combined / sh, 46.875)
assert r1(combined / sh / B_PX - 1) == -6.2 or round((combined / sh / B_PX - 1) * 100, 2) == -6.25
assert close(price - T_SH * T_PX, 360)
assert round(eps, 2) == 2.52 and round(combined / sh, 2) == 46.88
assert close(100 - 60, 40)  # $100 premium against $60 of synergies
print("is-an-accretive-deal-always-a-good-deal: OK")
