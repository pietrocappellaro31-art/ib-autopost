from _bs import close
from _dcf import *
import statistics
peers = [(1.17, 0.40, 0.90), (1.15, 0.20, 1.00), (1.76, 0.80, 1.10)]
bu = []
for bl, de, shown in peers:
    u = bl / (1 + 0.75 * de); rd(u, 2, shown); bu.append(u)
m = statistics.median(bu); rd(m, 2, 1.00)
rd(m * (1 + 0.75 * 0.40), 2, 1.30)
print("beta: OK")
