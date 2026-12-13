"""Validate every content/questions/*.json against the schema in docs/website/question-bank-plan.md.
Run from the repo root: python3 content/questions/checks/_validate.py"""
import json, glob, os, re, subprocess, sys

ROOT = "content/questions"
CATS = {"accounting", "ev", "valuation", "dcf", "ma", "lbo", "fit", "markets"}
GUIDES = {"dcf", "statements", "why"}
REQ = ["slug", "category", "question", "short_answer", "full_answer", "follow_ups", "mistakes", "related", "guide",
       "checked_by", "seo_title", "meta_description"]
PLANNED = set()  # slugs announced for later runs; add here if a page links ahead
BAD = ["—", "–", "“", "”", "‘", "’", "​"]

files = sorted(glob.glob(f"{ROOT}/*.json"))
slugs = {os.path.basename(f)[:-5] for f in files}
errors, questions = [], {}
for f in files:
    raw = open(f, encoding="utf-8").read()
    try:
        d = json.loads(raw)
    except Exception as e:
        errors.append(f"{f}: invalid JSON {e}"); continue
    s = os.path.basename(f)[:-5]
    e = lambda m: errors.append(f"{s}: {m}")
    for k in REQ:
        if k not in d: e(f"missing {k}")
    if d.get("slug") != s: e("slug != filename")
    if d.get("category") not in CATS: e("bad category")
    if d.get("guide") not in GUIDES: e("bad guide")
    n = len(re.findall(r"(?<=[.!?])\s+(?=[A-Z$])", d.get("short_answer", "").strip())) + 1
    if not 2 <= n <= 3: e(f"short_answer has {n} sentences")
    if not d.get("full_answer") or not all(isinstance(p, str) and p for p in d["full_answer"]): e("full_answer")
    fu = d.get("follow_ups", [])
    if not 2 <= len(fu) <= 4 or not all(x.get("question") and x.get("answer") for x in fu): e("follow_ups")
    if not 1 <= len(d.get("mistakes", [])) <= 3: e("mistakes count")
    we = d.get("worked_example")
    if we is not None and not all(k in we for k in ("inputs", "steps", "result")): e("worked_example shape")
    if len(d.get("seo_title", "")) >= 60: e(f"seo_title {len(d['seo_title'])} chars")
    if len(d.get("meta_description", "")) >= 155: e(f"meta_description {len(d['meta_description'])} chars")
    for r in d.get("related", []):
        if r not in slugs and r not in PLANNED: e(f"related slug {r} neither exists nor planned")
        if r == s: e("relates to itself")
    for ch in BAD:
        if ch in raw: e(f"forbidden character {ch!r}")
    if "--" in raw: e("double hyphen")
    has_num = bool(re.search(r"\d", json.dumps({k: v for k, v in d.items() if k not in ("slug", "checked_by", "related")})))
    cb = d.get("checked_by")
    if has_num and not cb: e("has numbers but no checked_by")
    if cb:
        if not os.path.exists(cb): e(f"missing check {cb}")
        else:
            r = subprocess.run([sys.executable, os.path.basename(cb)], cwd=os.path.dirname(cb), capture_output=True, text=True)
            if r.returncode: e(f"check failed: {r.stderr.strip()[-200:]}")
    q = d.get("question", "").lower().strip()
    if q in questions: e(f"duplicate question of {questions[q]}")
    questions[q] = s

# ---- internal links (Q8): every page 3 to 6 related links, at least 2 inbound, no orphans ----
data = {}
for f in files:
    try: data[os.path.basename(f)[:-5]] = json.load(open(f, encoding="utf-8"))
    except Exception: pass
inbound = {s: 0 for s in data}
for s, d in data.items():
    rel = d.get("related", [])
    if not 3 <= len(rel) <= 6: errors.append(f"{s}: {len(rel)} related links (want 3 to 6)")
    if len(set(rel)) != len(rel): errors.append(f"{s}: duplicate related link")
    for r in rel:
        if r in inbound: inbound[r] += 1
for s, n in inbound.items():
    if n < 2: errors.append(f"{s}: only {n} inbound related links (want 2+)")

# ---- index page and category copy (content/questions/_meta/index.json) ----
IDX = f"{ROOT}/_meta/index.json"
if not os.path.exists(IDX):
    errors.append("missing _meta/index.json")
else:
    raw = open(IDX, encoding="utf-8").read()
    idx = json.loads(raw)
    for ch in BAD:
        if ch in raw: errors.append(f"index: forbidden character {ch!r}")
    if "--" in raw: errors.append("index: double hyphen")
    copy = json.dumps([idx["page"][k] for k in ("seo_title", "meta_description", "h1", "intro", "how_to_use", "notes", "closing")]
                      + [{k: v for k, v in c.items() if k not in ("order", "start_here")} for c in idx["categories"]] + [idx["guides"]])
    if re.search(r"\d", copy): errors.append("index: digits in copy (counts come from the renderer)")
    seen = []
    for blk in [idx["page"]] + idx["categories"]:
        if len(blk["seo_title"]) >= 60: errors.append(f"index {blk.get('key', 'page')}: seo_title {len(blk['seo_title'])}")
        if len(blk["meta_description"]) >= 155: errors.append(f"index {blk.get('key', 'page')}: meta_description {len(blk['meta_description'])}")
    for s in idx["page"]["start_here"]:
        if s not in slugs: errors.append(f"index start_here {s} missing")
    if idx["page"]["closing"]["guide"] not in GUIDES: errors.append("index closing guide")
    if set(idx["guides"]) != GUIDES: errors.append("index guides != GUIDES")
    if [c["key"] for c in idx["categories"]] != [c for c in ("accounting", "ev", "valuation", "dcf", "ma", "lbo", "fit", "markets")]:
        errors.append("index category order")
    for c in idx["categories"]:
        if c["guide"] not in GUIDES: errors.append(f"index {c['key']}: bad guide")
        if c["start_here"] not in c["order"]: errors.append(f"index {c['key']}: start_here not in order")
        for s in c["order"]:
            if s not in data: errors.append(f"index {c['key']}: {s} missing")
            elif data[s]["category"] != c["key"]: errors.append(f"index {c['key']}: {s} is {data[s]['category']}")
            seen.append(s)
    if sorted(seen) != sorted(slugs): errors.append(f"index order lists do not cover every page once: {sorted(set(slugs) ^ set(seen))}")

print(f"{len(files)} files")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("all valid")
