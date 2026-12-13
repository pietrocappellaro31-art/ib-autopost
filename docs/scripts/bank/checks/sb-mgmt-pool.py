"""Numbers check: sb-mgmt-pool (fund 100M shares at $3; 10M options at $3; exit $9: $60M to management, fund 2.8x)."""
from _common import house

fund_shares, entry, options, exit_px, years = 100, 3, 10, 9, 5
fund_in = fund_shares * entry
exit_equity = fund_shares * exit_px
assert fund_in == 300 and exit_equity == 900
assert options * 10 == fund_shares                         # one option for every ten fund shares
mgmt = options * (exit_px - entry)
assert mgmt == 60
fund_out = exit_equity - mgmt
assert fund_out == 840 and fund_out / fund_in == 2.8       # the payoff
irr = lambda m: m ** (1 / years) - 1
assert round(irr(3.0) * 100) == 25 and round(irr(2.8) * 100) == 23     # "about 23%, not 25%" (24.6% and 22.9%)
assert (exit_equity - 15 * (exit_px - entry)) / fund_in == 2.7          # close
assert options * exit_px == 90 and options * entry == 30                # bonus
house("sb-mgmt-pool")
