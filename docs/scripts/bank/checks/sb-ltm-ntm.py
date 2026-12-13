"""Numbers check: sb-ltm-ntm ($40 on $2.00 trailing = 20x, on $2.50 forward = 16x; rival 18x forward)."""
from _common import house

price, eps_ltm, eps_ntm, rival_fwd = 40, 2.00, 2.50, 18
trailing, forward = price / eps_ltm, price / eps_ntm
assert trailing == 20 and forward == 16
assert trailing > rival_fwd > forward            # looks pricier on the mixed basis, cheaper like for like
assert 60 / 3 == 20 and 60 / 4 == 15             # close
assert price / 2.00 == 20                        # bonus: the estimate missed
house("sb-ltm-ntm")
