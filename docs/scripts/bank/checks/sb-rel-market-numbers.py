"""Numbers check: sb-rel-market-numbers (10 technicals nailed, then "where's the 10-year Treasury?")."""
from _common import house

note = ["10-year Treasury yield", "Dow Jones Industrial Average", "US dollar vs euro"]
assert len(note) == 3                      # line 4: three numbers, all named on Northeastern's list
assert 10 + 1 == 11                        # line 6: the scoreboard goes from 10/10 to 11/11
house("sb-rel-market-numbers", "relatable")
