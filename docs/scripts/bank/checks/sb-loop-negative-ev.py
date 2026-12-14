"""Numbers check: sb-loop-negative-ev (market cap $150M, no debt, $200M of cash: EV?)."""
from _common import house

mcap, debt, cash = 150, 0, 200
assert mcap + debt - cash == -50                # line 2
assert 30 + 0 - 35 == -5                        # BIWS's example, quoted in the caption
house("sb-loop-negative-ev", "loop-7")
