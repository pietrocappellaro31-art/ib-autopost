from _bs import close
from _dcf import *
a, b = ev_gordon(0.10), ev_gordon(0.11)
rd(a, 1, 466.3); rd(b, 1, 406.3); rd(per_share(a), 2, 18.32); rd(per_share(b), 2, 15.32)
rd((b / a - 1) * 100, 1, -12.9); rd((per_share(b) / per_share(a) - 1) * 100, 1, -16.4)
print("discount rate up: OK")
