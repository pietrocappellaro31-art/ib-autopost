"""Numbers check: sb-tier-funding (tier list: 5 ways to fund a $1B buyout, cheapest to most expensive)."""
from _common import house

queue = ["senior secured loans", "high yield bonds", "mezzanine", "preferred stock", "common equity"]  # paid first to last
tiers = ["S", "A", "B", "C", "bottom"]
assert len(queue) == len(tiers) == 5
hy_coupon, mezz_lo, mezz_hi = 8, 10, 20            # % (Wall Street Prep's examples)
assert hy_coupon < mezz_lo < mezz_hi               # lines 3 and 4: cost rises down the queue
assert mezz_lo <= 20 and 20 <= mezz_hi             # bonus: the fund's 20% sits at the top of mezzanine's range
house("sb-tier-funding", "tier-list")
