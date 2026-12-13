"""Numbers check: sb-dividend-recap ($100M in, $250M out in year 5: 2.5x, 20.1%; a $50M recap in year 2: 2.5x, 24.2%)."""
from _common import house


def npv(r, flows):
    return sum(cf / (1 + r) ** t for t, cf in flows)


def irr(flows):
    lo, hi = -0.9, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if npv(mid, flows) > 0 else (lo, mid)
    return mid


moic = lambda flows: sum(cf for t, cf in flows if cf > 0) / -sum(cf for t, cf in flows if cf < 0)

base = [(0, -100), (5, 250)]
recap = [(0, -100), (2, 50), (5, 250 - 50)]                    # the extra $50M of debt is repaid at the exit
assert moic(base) == moic(recap) == 2.5                        # same multiple
assert round(irr(base) * 100, 1) == 20.1 == round((2.5 ** 0.2 - 1) * 100, 1)
assert round(irr(recap) * 100, 1) == 24.2                      # the payoff
assert 5 - 2 == 3                                              # "three years early"
close = [(0, -100), (2, 100), (5, 150)]
assert moic(close) == 2.5 and round(irr(close) * 100, 1) == 29.8   # close
bonus = [(0, -100), (1, 50), (5, 200)]
assert moic(bonus) == 2.5 and round(irr(bonus) * 100, 1) == 27.0   # bonus
house("sb-dividend-recap")
