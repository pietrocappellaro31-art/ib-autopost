from _lbo import *
g = lambda m, y: pct(m ** (1 / y) - 1)
assert g(2, 3) == 26.0 and g(2, 5) == 14.9 and g(2.5, 5) == 20.1 and g(3, 3) == 44.2 and g(3, 5) == 24.6
assert close(72 / 5, 14.4)
assert round((2.28 - 2) / (2.5 - 2), 2) == 0.56
est = 14.9 + 0.56 * (20.1 - 14.9)
assert round(est, 1) == 17.8 and g(2.28, 5) == 17.9 and est < 2.28 ** 0.2 * 100 - 100
assert round(3 ** 0.25, 2) == 1.32 and round(g(3, 4)) == 32
assert close(2.28 - 1, 1.28)
print("how-do-you-estimate-irr-in-your-head: OK")
