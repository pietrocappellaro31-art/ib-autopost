"""Numbers check: sb-merger-arb ($50 cash offer, stock $40 before, $48 after: +$2 or -$8, about 80% to close)."""
from _common import house


def implied_p(price, offer, fallback):
    """Ignoring time: p x (offer - price) = (1 - p) x (price - fallback)."""
    up, down = offer - price, price - fallback
    return down / (up + down)


assert (50 - 48, 48 - 40) == (2, 8)
p = implied_p(48, 50, 40)
assert round(p, 6) == 0.8                                      # the payoff
assert round(p * 2, 6) == round((1 - p) * 8, 6) == 1.6         # the balance on screen
assert round(implied_p(45, 50, 40), 6) == 0.5                  # close
assert round(implied_p(49.5, 50, 40), 6) == 0.95               # bonus
assert round(implied_p(70, 80, 40), 6) == 0.75                 # Wikipedia's example
house("sb-merger-arb")
