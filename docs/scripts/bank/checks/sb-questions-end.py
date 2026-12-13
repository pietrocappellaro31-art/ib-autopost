"""Numbers check: sb-questions-end (a fit script: the counts said on screen match the questions in the script)."""
import re
from _common import BANK, house, section

md = open(f"{BANK}/sb-questions-end.md", encoding="utf-8").read()
cap = section(md, "Caption")
assert len(re.findall(r"^\d\. ", cap, re.M)) == 2          # "two that land": exactly two numbered questions
assert cap.count("The one that costs you") == 1             # "one that costs you"
assert "first deal you were staffed on" in cap and "not everyone shares" in cap   # the two from the source
house("sb-questions-end")
