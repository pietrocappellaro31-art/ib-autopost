from _bs import close
from _dcf import *
table = {0.09: [19.12, 22.32, 26.81], 0.10: [16.00, 18.32, 21.41], 0.11: [13.58, 15.32, 17.55]}
for r, row in table.items():
    for g, shown in zip((0.02, 0.03, 0.04), row): rd(per_share(ev_gordon(r, g)), 2, shown)
lo, hi = per_share(ev_gordon(0.11, 0.02)), per_share(ev_gordon(0.09, 0.04))
assert 1.9 < hi / lo < 2.0  # "nearly double"
print("sensitivity: OK")
