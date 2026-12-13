"""Numbers check: sb-d30-lumentum (Marvell buys Lumentum for $115B in shares: what if Marvell's stock falls 10%?)."""
from _common import house

ratio, implied, prem = 4.5, 1132, 0.239                 # release
marvell_px = implied / ratio
assert round(marvell_px, 2) == 251.56                    # implied Marvell price (not on screen)
after = ratio * marvell_px * 0.9
assert round(after) == 1019, after                       # line 5
assert round(prem * 100) == 24                           # caption, 'about 24%'
assert round(implied / (1 + prem)) == 914                # unaffected Lumentum price (not on screen)
assert 67 + 33 == 100                                    # ownership split (release)
assert round(implied * 1.1) == 1245                      # bonus
house("sb-d30-lumentum", "deal-in-30")
