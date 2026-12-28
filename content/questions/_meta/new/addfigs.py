"""Puts the drawings and everyday examples in d.py into the question files. Safe to run again."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
from d import F  # noqa: E402

OUT = HERE.parents[1]
for slug, (fig, day) in F.items():
    f = OUT / f"{slug}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    d["figure"], d["everyday"] = fig, day
    if not d.get("checked_by") and re.search(r"\d", json.dumps([fig, day])):
        d["checked_by"] = "content/questions/checks/_drawn.py"
    f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
left = [p.stem for p in OUT.glob("*.json") if "figure" not in json.loads(p.read_text())]
print(len(F), "drawings added; without one:", left or "none")
