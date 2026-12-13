"""Numbers check: sb-debt-deal-accretion ($200M at 6%, 25% tax, target $20M: EPS $1.00 to $1.11)."""
from _common import house

ni, shares, price, target_ni, r, tax = 100, 100, 200, 20, .06, .25
eps0 = ni / shares
assert eps0 == 1.00
interest = price * r
after_tax = interest * (1 - tax)
assert round(interest, 6) == 12 and round(after_tax, 6) == 9
pro = ni + target_ni - after_tax
eps1 = pro / shares
assert round(pro, 6) == 111 and round(eps1, 2) == 1.11
assert round(eps1 / eps0 - 1, 4) == 0.11                              # WSP formula: +11%
assert target_ni / price == .10 and round(r * (1 - tax), 4) == .045   # 10% earnings yield beats 4.5%
# close: 14% -> EPS 0.99
pro14 = ni + target_ni - price * .14 * (1 - tax)
assert round(pro14, 6) == 99 and round(pro14 / shares, 2) == 0.99
# bonus: break-even rate
be = target_ni / (price * (1 - tax))
assert round(be * 100, 1) == 13.3
house("sb-debt-deal-accretion")
