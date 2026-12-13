"""Numbers check: sb-wb-sources-uses (A $1B buyout: how much does the fund actually put in?)."""
from _common import house

equity_purchase, refinance, fees, new_debt = 800, 200, 20, 600
uses = equity_purchase + refinance + fees
assert uses == 1020                                       # line 4
assert equity_purchase + refinance == 1000                # the $1B buyout
assert fees == 0.02 * 1000                                # 2% of the $1B
plug = uses - new_debt
assert plug == 420                                        # line 6
assert plug < 1000 / 2                                    # 'less than half the price'
assert uses - 700 == 320                                  # the close
assert equity_purchase + refinance + 30 - new_debt == 430 # bonus
house("sb-wb-sources-uses", "whiteboard")
