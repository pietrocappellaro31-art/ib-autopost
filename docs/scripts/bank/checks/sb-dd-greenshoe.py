"""Numbers check: sb-dd-greenshoe (the IPO is 10M shares, the banks sell 11.5M: the greenshoe)."""
from _common import house

base, offer, shoe = 10.0, 20, 0.15            # millions of shares, $ a share, the 15% option
extra = base * shoe
assert round(extra, 6) == 1.5 and round(base + extra, 6) == 11.5    # lines 1 to 3
assert base * offer == 200                                          # line 6: price falls, $200M
assert round((base + extra) * offer, 6) == 230                      # line 8: price rises, $230M
assert 18 < offer < 25                                              # the two paths around the offer
assert round((offer - 18) * extra, 6) == 3                          # bonus: $3M before fees
house("sb-dd-greenshoe", "deep-dive-60")
