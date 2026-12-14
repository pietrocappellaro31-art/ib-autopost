"""Numbers check: sb-dd-goodwill (pay $500M for $300M of book value: why goodwill isn't $200M)."""
from _common import house

price, book, writeup, t = 500, 300, 100, 0.25
assert price - book == 200                                  # line 1: the wrong answer
dtl = writeup * t
assert dtl == 25                                            # line 6
net_assets = book + writeup - dtl
assert net_assets == 375                                    # line 7
goodwill = price - net_assets
assert goodwill == 125 == price - book - writeup + dtl      # lines 8 and 9 (WSP's formula)
assert round(100 - 50 - 10 + 10 * 0.20, 6) == 42            # WSP's own example, quoted in the caption
assert price - book - 200 + 200 * t == 50                   # the close: write-up $200M
assert price - book - writeup == 100                        # bonus: step-up, no DTL
house("sb-dd-goodwill", "deep-dive-60")
