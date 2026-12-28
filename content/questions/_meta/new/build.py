"""Writes the 50 questions added on 25 Dec 2026 from a.py, b.py and c.py into content/questions/*.json.
Adds related links both ways and puts the new slugs in _meta/index.json. Safe to run again.
Run: python3 content/questions/_meta/new/build.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
from a import Q  # noqa: E402
import b, c  # noqa: E402,F401

OUT = HERE.parents[1]
CHECK = "content/questions/checks/_drawn.py"
new = {x["slug"]: x for x in Q}
assert len(new) == len(Q) == 50, len(Q)

for x in Q:  # two more links inside the topic, so every new page has at least two pages pointing at it
    same = [y["slug"] for y in Q if y["category"] == x["category"]]
    i = same.index(x["slug"])
    for k in (1, 2):
        s = same[(i + k) % len(same)]
        if s not in x["related"] and s != x["slug"]:
            x["related"].append(s)

for x in Q:
    x = {k: v for k, v in x.items() if v is not None}
    x["checked_by"] = CHECK
    (OUT / f"{x['slug']}.json").write_text(json.dumps(x, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

for x in Q:  # older pages link back
    for r in x["related"]:
        if r in new:
            continue
        f = OUT / f"{r}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        if x["slug"] not in d["related"] and len(d["related"]) < 6:
            d["related"].append(x["slug"])
            f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

idx_f = OUT / "_meta" / "index.json"
idx = json.loads(idx_f.read_text(encoding="utf-8"))
for cat in idx["categories"]:
    for x in Q:
        if x["category"] == cat["key"] and x["slug"] not in cat["order"]:
            cat["order"].append(x["slug"])
idx_f.write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(Q), "questions written")
