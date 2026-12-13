from _bs import close
from _val import per_share
dcf = (per_share(460), per_share(620))
assert close(dcf[0], 18.0) and close(dcf[1], 26.0)
bars = [(16.0, 24.0), (per_share(450), per_share(550)), (per_share(500), per_share(600)), dcf]
assert bars[1] == (17.5, 22.5) and bars[2] == (20.0, 25.0)
lo, hi = max(b[0] for b in bars), min(b[1] for b in bars)
assert close(lo, 20.0) and close(hi, 22.5)
print("football field: OK")
