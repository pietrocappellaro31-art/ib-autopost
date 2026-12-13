"""Check: sb-3m-why-bank (a countdown of exactly 3, 2, 1; the fix has 2 people + 1 group fact; no real bank named)."""
import os

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-3m-why-bank.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
order = [w for l in lines for w in ("three", "two", "one") if l.startswith(f"Number {w}")]
assert order == ["three", "two", "one"], order                  # the countdown, worst last
assert "two people" in lines[5] and "one thing" in lines[5]     # the fix: 2 + 1
real = ["Goldman", "Morgan Stanley", "J.P. Morgan", "JPMorgan", "Evercore", "Lazard", "Citi", "Barclays", "Centerview",
        "Moelis", "PJT", "Jefferies", "Bank of America", "UBS", "Deutsche", "Rothschild", "Perella", "Guggenheim"]
assert not any(r in md for r in real), "no real bank in this script"
house("sb-3m-why-bank", "three-mistakes")
