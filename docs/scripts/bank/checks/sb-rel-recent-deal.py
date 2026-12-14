"""Numbers check: sb-rel-recent-deal (400 technicals memorized, and question one is a recent deal)."""
from _common import house

cards, deals, months = 400, 1, 6          # the skit's tower; M&I's "past ~6 months"
assert deals < cards                       # line 6: 1 deal beats 400 cards (a claim of focus, no arithmetic)
assert months == 6                         # line 4 and the caption say "about 6 months", as M&I does
house("sb-rel-recent-deal", "relatable")
