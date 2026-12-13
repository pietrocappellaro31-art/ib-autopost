"""Numbers check: sb-wb-football-field ($40 to $60 a share from three methods: what does the banker show?)."""
from _common import house

bars = {"comps": (40, 50), "precedents": (48, 60), "dcf": (45, 58)}
lo = max(b[0] for b in bars.values()); hi = min(b[1] for b in bars.values())
assert (lo, hi) == (48, 50)                               # line 6
assert min(b[0] for b in bars.values()) == 40 and max(b[1] for b in bars.values()) == 60   # the hook
inside = [k for k, (a, b) in bars.items() if a <= 55 <= b]
assert inside == ["precedents", "dcf"]                    # the close: $55 inside two bars
bars["lbo"] = (42, 49)
assert (max(b[0] for b in bars.values()), min(b[1] for b in bars.values())) == (48, 49)   # bonus
house("sb-wb-football-field", "whiteboard")
