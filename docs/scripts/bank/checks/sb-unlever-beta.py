"""Numbers check: sb-unlever-beta (peer 1.5 at D/E 1.0, tax 25%: unlevered about 0.86; cost of equity 11.5% vs 8.3%)."""
from _common import house

unlever = lambda b, t, de: b / (1 + (1 - t) * de)
relever = lambda bu, t, de: bu * (1 + (1 - t) * de)

assert 1 + 0.75 * 1 == 1.75
bu = unlever(1.5, 0.25, 1.0)
assert round(bu, 2) == 0.86                                  # the payoff (0.857)
assert round(0.04 + 1.5 * 0.05, 4) == 0.115                  # cost of equity with the peer's beta
assert round(0.04 + bu * 0.05, 3) == 0.083                   # with the unlevered beta (8.29%)
assert 0.115 - 0.083 > 0.03                                  # caption: "three points too high"
assert round(relever(bu, 0.25, 0.5), 2) == 1.18              # close
assert unlever(1.5, 0.0, 1.0) == 0.75                        # bonus
assert round(unlever(0.80, 0.35, 0.5), 2) == 0.60            # Wall Street Prep's Company C
assert round(relever(unlever(1.2, 0.35, 0.1), 0.35, 0.1), 6) == 1.2   # unlever then relever gets back
house("sb-unlever-beta")
