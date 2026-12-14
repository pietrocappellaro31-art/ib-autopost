"""Numbers check: sb-mm-times-25 ($36M of earnings at 25 times: 5 seconds, no calculator)."""
from _common import house

assert 25 == 100 / 4                                   # line 3
assert 36 * 100 == 3600 and 3600 / 2 == 1800 and 1800 / 2 == 900   # line 4: halve twice
assert 36 * 25 == 900                                  # line 5: $900M
assert 44 * 25 == 1100                                 # the close
assert 36 * 75 == 3 * 900 == 2700                      # bonus
house("sb-mm-times-25", "mental-math")
