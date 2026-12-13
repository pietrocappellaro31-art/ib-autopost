"""Numbers check: sb-story-aol (AOL Time Warner: a $98.7B loss in 2002, and most of it never was cash)."""
from _common import house

q1, q4, aol_part, loss = 54.2, 45.5, 33.5, 98.7         # $B (CNN)
assert round(q1 + q4, 1) == 99.7 > loss                   # bonus: the write-downs exceed the loss
assert aol_part / q4 > 0.5                                # 'mostly for AOL'
assert round(loss) == 99                                  # the hook says 'ninety nine billion'
house("sb-story-aol", "story-deal")
