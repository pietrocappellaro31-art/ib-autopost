"""Numbers check: sb-pov-oid ($100M at 10%, $98M paid out: about 12.2% for one year)."""
from _common import house

face, rate = 100, 0.10                         # $M, our example, interest on face, one year
back = face * (1 + rate)
assert round(back, 9) == 110                    # step 2


def ret(out):
    return (back - out) / out


assert round(back - 98, 9) == 12 and round(ret(98) * 100, 1) == 12.2      # step 3, the payoff
assert face - 98 == 2                                                     # the OID
assert round(ret(95) * 100, 1) == 15.8                                    # the close
assert round(ret(99) * 100, 1) == 11.1                                    # the bonus
assert abs(ret(100) - rate) < 1e-12                                                 # at par it is the coupon
house("sb-pov-oid", "pov-interview")
