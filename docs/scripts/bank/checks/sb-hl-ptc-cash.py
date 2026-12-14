"""Numbers check: sb-hl-ptc-cash (headline reaction: Schneider Electric buys PTC for $205 a share in cash, 5 Oct 2026)."""
from _common import house

price = 205.0                                   # $ a share (release)
equity, ev = 22.6, 23.7                         # $B (release)
gap = ev - equity
assert round(gap, 1) == 1.1                     # line 4: implied net debt and other claims, about $1.1B

cash_total = 22.0                               # €B total cash consideration (release)
debt = (16.0, 17.0)                             # €B new debt (release)
shares = (5.0, 6.0)                             # €B new equity (release)
assert debt[0] + shares[0] <= cash_total <= debt[1] + shares[1]   # the two ranges cover the €22B
mid_debt_share = (sum(debt) / 2) / cash_total
assert 0.70 < mid_debt_share < 0.80             # caption: "roughly three quarters debt" (16.5 / 22 = 75%)
assert round(mid_debt_share, 2) == 0.75

prem = 0.423                                    # premium to the last close (release)
pre = price / (1 + prem)
assert round(pre) == 144                        # bonus: PTC traded around $144 before the news
house("sb-hl-ptc-cash", "headline-reaction")
