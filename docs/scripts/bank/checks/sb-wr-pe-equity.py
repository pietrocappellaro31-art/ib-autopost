"""Numbers check: sb-wr-pe-equity ($50M of profit at 20x earnings = $1B of equity; the $200M of debt is not taken off)."""
from _common import house

profit, pe, debt = 50, 20, 200                 # $M, our example
equity = profit * pe
assert equity == 1000                          # the right answer
assert equity - debt == 800                    # the wrong answer
assert equity + debt == 1200                   # EV before cash (line 6)
assert equity + debt - 50 == 1150              # the close: $50M of cash
assert equity / 100 == 10                      # the bonus: 100M shares, $10 a share
house("sb-wr-pe-equity", "wrong-vs-right")
