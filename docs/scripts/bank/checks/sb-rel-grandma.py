"""Numbers check: sb-rel-grandma (Grandma asks what you actually do: the 15-second answer)."""
from _common import house

seconds = 15
plain = "Companies call a bank when they want to buy another company, sell themselves, or raise money. We work out what it's worth and help run the deal."
words = len(plain.split())
assert words / 2.6 <= seconds, words       # the plain answer fits in 15 s at our narrator's 2.6 words a second
house("sb-rel-grandma", "relatable")
