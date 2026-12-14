"""Numbers check: sb-stop-duties (stop doing this: "Responsible for" bullets; Ladders 2018, 7.4 s)."""
from _common import house

skim_2018, skim_2012 = 7.4, 6.0                 # seconds (HR Dive on the Ladders studies)
assert round(skim_2018) == 7                    # hook: "about seven seconds"
assert skim_2018 > skim_2012
before, after = 3, 1                            # hours of prep in the invented example bullet
assert round(1 - after / before, 2) == 0.67     # the example claims a two-thirds cut, nothing more
blocks = ["verb", "number", "result"]
assert len(blocks) == 3                         # line 5
house("sb-stop-duties", "stop-doing")
