"""Numbers check: sb-story-bear (Bear Stearns: $171 a share in 2007, offered $2 in March 2008)."""
from _common import house

old, new = 0.05473, 0.21753                              # JPMorgan shares per Bear share (8-K)
assert round(new / old, 1) == 4.0                         # the exchange ratio about quadrupled ($2 to $10 is five times: JPMorgan's price moved too)
jpm_px = 10 / new
assert 45 < jpm_px < 47                                   # implied JPMorgan price about $46 (PBS: $45.97 before the open)
assert round(old * 45.97, 2) == 2.52                      # PBS: 'about $2.50'; NPR: '$2 a share'
assert round(236e6 / 2 / 1e6) == 118                      # NPR's $236M at $2 implies about 118M shares (not on screen)
assert 29 + 1 == 30                                       # the Fed's $30B facility, JPMorgan the first $1B
assert round((1 - 2 / 60) * 100) == 97                    # bonus
house("sb-story-bear", "story-deal")
