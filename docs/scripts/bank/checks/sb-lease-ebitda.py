"""Numbers check: sb-lease-ebitda (same shops, $20M rent: EBITDA $100M under US GAAP, $120M under IFRS 16)."""
from _common import house

before_rent, rent = 120, 20
us_gaap = before_rent - rent                     # operating lease: rent is an operating cost, above EBITDA
ifrs16 = before_rent                             # IFRS 16: depreciation and interest, both below EBITDA
assert (us_gaap, ifrs16) == (100, 120)
assert ifrs16 - us_gaap == 20                    # the hook's "twenty million more EBITDA"
assert round(1000 / ifrs16, 1) == 8.3            # close: IFRS looks cheaper
assert round(1000 / us_gaap, 1) == 10.0
assert round((1000 + 150) / ifrs16, 1) == 9.6    # bonus: add the $150M lease liability to EV
house("sb-lease-ebitda")
