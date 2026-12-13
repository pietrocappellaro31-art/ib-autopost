from _ma import *
px = 25
assert close(px * B_SH / B_NI, 10)
ni, sh, eps = pro_forma(stock=PRICE, b_px=px)
assert close(PRICE / px, 20.8) and close(sh, 120.8) and close(ni, 290)
assert round(eps, 2) == 2.40 and r1(accretion(eps)) == -4.0
need = B_EPS * sh
assert close(need, 302)
gap = need - ni
pretax = gap / (1 - TAX)
assert close(gap, 12) and close(pretax, 16)
assert close(pro_forma(stock=PRICE, b_px=px, extra_ni=pretax * (1 - TAX))[2], B_EPS)
print("how-much-synergy-is-needed-to-break-even: OK")
