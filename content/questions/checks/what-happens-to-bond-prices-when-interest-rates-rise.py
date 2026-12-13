"""10-year $1,000 bond, 5% annual coupon, yields 5% -> 6% (and 4%); 10-year zero for comparison."""
from _dcf import rd

F, C, N = 1000, 50, 10
price = lambda y, c=C: sum(c / (1 + y) ** t for t in range(1, N + 1)) + F / (1 + y) ** N
p5, p6, p4 = price(0.05), price(0.06), price(0.04)
rd(p5, 2, 1000.00)
rd(p6, 2, 926.40); rd((p6 / p5 - 1) * 100, 1, -7.4)
rd(p4, 2, 1081.11); rd((p4 / p5 - 1) * 100, 1, 8.1)
mac = sum(t * C / 1.05 ** t for t in range(1, N + 1)) / p5 + N * F / 1.05 ** N / p5
mod = mac / 1.05
rd(mod, 1, 7.7)
assert mod * 1 > -(p6 / p5 - 1) * 100  # duration overstates the fall (convexity)
assert (p4 / p5 - 1) > -(p6 / p5 - 1)  # rise beats the fall
z5, z6 = price(0.05, 0), price(0.06, 0)
rd(z5, 2, 613.91); rd(z6, 2, 558.39); rd((z6 / z5 - 1) * 100, 1, -9.0)
print("bond prices: OK")
