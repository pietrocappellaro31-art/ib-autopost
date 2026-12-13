"""Validate every content/questions/*.json against the schema in docs/website/question-bank-plan.md.
Run from the repo root: python3 content/questions/checks/_validate.py"""
import json, glob, os, re, subprocess, sys

ROOT = "content/questions"
CATS = {"accounting", "ev", "valuation", "dcf", "ma", "lbo", "fit", "markets"}
GUIDES = {"dcf", "statements", "why"}
REQ = ["slug", "category", "question", "short_answer", "full_answer", "follow_ups", "mistakes", "related", "guide",
       "checked_by", "seo_title", "meta_description"]
PLANNED = {"walk-me-through-a-dcf"}  # slugs announced for later runs (Q4 must use this slug); add here if a page links ahead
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
print(f"{len(files)} files")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("all valid")
