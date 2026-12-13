from _lbo import *
m = 570 / 250
assert close(m, 2.28) and pct(m ** (1 / 5) - 1) == 17.9 and pct(m ** (1 / 3) - 1) == 31.6
assert pct(2 ** 0.5 - 1) == 41.4 and pct(3 ** (1 / 6) - 1) == 20.1 and round(1.2 ** 2 - 1, 9) == 0.44
assert close(irr([-250, 0, 0, 0, 0, 570]), m ** 0.2 - 1, 1e-9)
print("irr-vs-moic: OK")
