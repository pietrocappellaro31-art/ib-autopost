"""Numbers check: sb-wb-tsm (100M shares plus 10M options: 110M diluted shares? (the treasury stock method))."""
from _common import house

basic, n, k, p = 100, 10, 20, 50                       # millions of shares, $
proceeds = n * k
assert proceeds == 200                                    # line 3
bought = proceeds / p
assert bought == 4                                        # line 4
assert n - bought == 6 == n * (1 - k / p)                 # line 5 and the formula
assert basic + n - bought == 106                          # line 6
def diluted(px): return basic + (n * (1 - k / px) if px > k else 0)
assert diluted(15) == 100                                 # the close
assert diluted(40) == 105                                 # bonus
house("sb-wb-tsm", "whiteboard")
