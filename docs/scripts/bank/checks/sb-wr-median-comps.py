"""Numbers check: sb-wr-median-comps (6x 7x 8x 9x 30x: mean 12x, median 8x; $600M vs $400M on $50M of EBITDA)."""
from statistics import mean, median

from _common import house

peers, ebitda = [6, 7, 8, 9, 30], 50            # our example
assert sum(peers) == 60 and mean(peers) == 12   # the wrong answer
assert median(peers) == 8                       # the right answer
assert ebitda * 12 == 600 and ebitda * 8 == 400 and 600 - 400 == 200
assert mean(peers) / median(peers) == 1.5       # caption: "drags the average up by half"
rest = [p for p in peers if p != 30]
assert mean(rest) == 7.5                        # the close
assert median(rest) == 7.5                      # the bonus
house("sb-wr-median-comps", "wrong-vs-right")
