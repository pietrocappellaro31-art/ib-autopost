"""Check: sb-rf-model-test (a hard-coded growth rate does not update; an input cell does; a plug only hides a gap)."""
from _common import house

b4 = 100.0                                      # revenue in the cell above (example)
hard_coded = b4 * 1.05                          # =B4*1.05
for c2 in (0.05, 0.07):                         # the grader changes growth from 5% to 7%
    linked = b4 * (1 + c2)                      # =B4*(1+$C$2)
    if c2 == 0.05:
        assert round(linked, 6) == round(hard_coded, 6)   # same answer at 5%
    else:
        assert linked != hard_coded             # line 3: only the linked formula moves
gap = 0.5                                       # balance check before the plug
plug = -0.5
assert gap + plug == 0                          # line 4: "balanced"
assert gap != 0                                 # line 5: the error is still there under the plug
house("sb-rf-model-test", "red-flags")
