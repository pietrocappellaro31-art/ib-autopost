"""Numbers check: sb-bank-pb (book $100B, ROE 12%, cost of equity 10%, no growth: $120B, 1.2x book)."""
from _common import house


def pb(roe, r, g=0.0):
    """Damodaran's stable-growth price to book: (ROE - g) / (r - g)."""
    return (roe - g) / (r - g)


book = 100
assert round(book * 0.12, 6) == 12                         # $12B a year
assert round(12 / 0.10, 6) == 120                          # no growth: a perpetuity of $12B at 10%
assert round(pb(0.12, 0.10), 6) == 1.2                      # the payoff, same as 120 / 100
assert round(pb(0.08, 0.10), 6) == 0.8                      # close: below book, $80B
assert round(pb(0.10, 0.10), 6) == 1.0                      # bonus: ROE = cost of equity, price = book
assert round(pb(0.1552, 0.11375, 0.05), 2) == 1.65          # Damodaran's Jenapharm example
house("sb-bank-pb")
