"""Numbers check: sb-story-rjr (1988: RJR Nabisco's board says no to $112 a share and takes $109)."""
from _common import house

ceo, kkr_tender, kkr_final, mgmt_final = 75, 90, 109, 112     # $ a share (Wikipedia)
assert mgmt_final - kkr_final == 3                        # the close
assert ceo < kkr_tender < kkr_final < mgmt_final          # the bid board's order
assert round((kkr_final / ceo - 1) * 100) == 45           # bonus
house("sb-story-rjr", "story-deal")
