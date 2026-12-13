"""Numbers check: sb-adjusted-ebitda ($40M + $6M + $4M = $50M adjusted; at 10x the $10M gap is $100M)."""
from _common import house

ebitda, lawsuit, owner, m = 40, 6, 4, 10
adj = ebitda + lawsuit + owner
assert adj == 50
assert (ebitda * m, adj * m) == (400, 500)
assert adj * m - ebitda * m == (lawsuit + owner) * m == 100      # the payoff, not $10M
assert (ebitda + lawsuit) * m == 460                              # close
assert 1 * 8 == 8                                                 # bonus: BD Emerson's 8x example
house("sb-adjusted-ebitda")
