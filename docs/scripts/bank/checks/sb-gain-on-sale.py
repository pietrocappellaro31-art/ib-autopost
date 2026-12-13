"""Numbers check: sb-gain-on-sale (sold a machine for $50M, $20M gain; operating cash flow +$0)."""
from _common import house

cost, dep, price = 100, 70, 50                      # $M, invented company, before tax
book = cost - dep
assert book == 30                                   # bonus: book value $30M
gain = price - book
assert gain == 20                                   # the $20M gain
ni_change = gain                                    # before tax
cfo = ni_change - gain                              # indirect method: the gain is deducted from net income
cfi = price                                         # proceeds in investing
assert (ni_change, cfo, cfi) == (20, 0, 50)
assert cfo + cfi == price                           # total cash = what was paid
# close: sold for $20M -> loss of $10M added back, operating still 0, investing +20
p2 = 20
loss = p2 - book
assert loss == -10 and (loss - loss) == 0 and p2 == 20
house("sb-gain-on-sale")
