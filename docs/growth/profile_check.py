"""Checks for docs/growth/profile.md (G5, 13 Dec 2026). Recomputes every number the file quotes and enforces the house
rules. Run: python3 docs/growth/profile_check.py  (writes docs/growth/profile-numbers.txt; exit 1 on any error)"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
G = ROOT / "docs" / "growth"
DOC = (G / "profile.md").read_text()
N6 = (ROOT / "docs/email/instagram-profile-copy.md").read_text()
PERF = json.loads((ROOT / "docs/daily/performance.json").read_text())
POSTS = json.loads((ROOT / "posts.json").read_text())
CAL = json.loads((G / "recruiting-calendar.json").read_text())
CONTENT = (ROOT / "site/content.py").read_text()
GEN = (ROOT / "site/gen.py").read_text()
JS = (ROOT / "site/static/site.js").read_text().splitlines()
COVER = (ROOT / "build/reel_cover.py").read_text()
REELS_LOG = (ROOT / "docs/daily/ig-reels.md").read_text()
QLOG = (ROOT / "docs/daily/quality-log.md").read_text()
out, errors = [], []


def ok(cond, msg):
    out.append(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        errors.append(msg)


def has(phrase, src=DOC, label="profile.md"):
    ok(phrase in src, f"{label} contains {phrase[:70]!r}")


# ---- name field and bio ----
names = {"A": "Investment Banking Interviews", "B": "IB Interview Prep | DCF, LBO", "C": "Investment Banking Prep | DCF"}
for k, v in names.items():
    ok(len(v) <= 30, f"name {k} {v!r}: {len(v)} chars (limit 30)")
    has(f"| {len(v)} |")
blocks = re.findall(r"```\n(.*?)\n```", DOC, re.S)
bio, alt = blocks[0], blocks[1]
ok(len(bio) == 142 and "(142 characters)" in DOC, f"recommended bio {len(bio)} chars (limit 150)")
ok(len(alt) == 134 and "(134 characters)" in DOC, f"alternative bio {len(alt)} chars (limit 150)")
ok(bio.endswith("Free DCF guide below") and alt.endswith("Free DCF guide below"), "both bios end on the link line")
ok("One technical question a day" in N6, "N6 bio A says 'One technical question a day' (the line this file corrects)")
ok("Two questions a day" in (ROOT / "docs/brand-system.md").read_text(), "brand-system bio still says 'Two questions a day'")

# ---- pinned three, from performance.json ----
media = PERF["media"]
reels = [m for m in media if m["kind"] != "carousel_album"]
by = {m["permalink"].rstrip("/").split("/")[-1]: m for m in media}
nol, perp, pre = by["DgySuD_hKJs"], by["DgjTYvkguOd"], by["Dgp-exbueeq"]
ok(len(reels) == 30, f"{len(reels)} Reels in performance.json")
ok(PERF["updated_utc"].startswith("2026-12-13T13:05"), f"performance.json updated {PERF['updated_utc']}")
ok(nol["reach"] == max(m["reach"] for m in reels) == 1522, f"#14 NOL reach {nol['reach']} = max")
wt = [m["ig_reels_avg_watch_time"] or 0 for m in reels]
ok(nol["ig_reels_avg_watch_time"] == max(wt) and round(nol["ig_reels_avg_watch_time"] / 1000, 1) == 21.2, "#14 avg watch 21.2 s = max")
ok(perp["reach"] == 1348 and round(perp["ig_reels_avg_watch_time"] / 1000, 1) == 13.8, "perpetuity 1,348 / 13.8 s")
ok(pre["shares"] == max(m["shares"] for m in media) == 9 and pre["reach"] == 1216, "#7 9 shares (max) from 1,216")
for s in ("(1,522)", "(21.2 s)", "1,348 reached, 13.8 s", "(9 from 1,216 reached)", "(30 Reels, updated 13 Dec 13:05 UTC)"):
    has(s)
trials = {p["id"].replace("reel-", "") for p in POSTS["posts"] if p.get("trial")}
for slug in ("w7-nol-tax", "w3-perpetuity", "w7-pre-post"):
    ok(slug not in trials, f"pin {slug} is not a Trial Reel")
cd = [p for p in POSTS["posts"] if p.get("type") == "reel" and p.get("slot") in ("C", "D") and p["scheduled_utc"] >= "2026-12-04"]
ok(cd and all(p.get("trial") for p in cd), f"all {len(cd)} slot C and D Reels since 4 Dec are Trial Reels")

# ---- score table ----
before = [10, 4, 3, 0, 0, 0, 6, 5, 5, 4, 7, 6]
after = [10, 10, 7, 9, 8, 7, 7, 5, 5, 4, 7, 6]
pts = [12, 12, 8, 10, 8, 8, 8, 6, 6, 6, 10, 6]
ok(sum(pts) == 100, "rubric points sum to 100")
rubric = next((ROOT / "..").glob("does-not-exist"), None)
rows = re.findall(r"^\| ([A-Z][^|]+?) \| (\d+) \| (\d+)[^|]*\| (\d+) \|", DOC, re.M)
ok([int(r[1]) for r in rows] == pts, f"table points column {[int(r[1]) for r in rows]}")
ok([int(r[2]) for r in rows] == before, "table before column matches")
ok([int(r[3]) for r in rows] == after, "table after column matches")
ok(all(a <= p and b <= p for a, b, p in zip(after, before, pts)), "no score above its points")
ok(sum(before) == 50 and sum(after) == 85, f"totals before {sum(before)}, after {sum(after)}")
has("**50 (floor)** | **85**")
ok(sum(after) + 2 + 1 == 88, "with the two habits: 88")
lost = sorted(((p - b, n) for p, b, n in zip(pts, before, range(12))), reverse=True)
ok([x[0] for x in lost[:5]] == [10, 8, 8, 8, 5], f"largest losses {[x[0] for x in lost[:5]]}")

# ---- grid: stories, cadence, cover sizes ----
stories = sorted(p["published_at_utc"][:10] for p in POSTS["posts"] if p.get("type") == "story" and p.get("published_id"))
ok(len(stories) == 37, f"{len(stories)} Stories published")
ok(stories[-7:] == [f"2026-12-{d:02d}" for d in range(6, 13)], f"Stories on each of the last 7 days {stories[-7:]}")
has("37 published, last 7 days all present")
ok("132 if n <= 40 else 116 if n <= 56" in COVER and "size * .82" in COVER, "reel_cover sizes 132/116 px, x0.82 over art")
tile = (390 - 2) / 3
scale = tile / 1080
s40, s56 = 132 * .82 * scale, 116 * .82 * scale
ok(round(tile) == 129 and round(s40, 1) == 13.0 and round(s56, 1) == 11.4, f"tile {tile:.1f} pt, type {s40:.1f} / {s56:.1f} pt")
titles = ["Lost $100M, made $100M. Tax: $0 or $21M?", "Paid $10M in stock. Cost: $0 or $10M?",
          "Your startup: $80M. Your stake: $80M or $70M?", "Unpaid 5 years: $150M or $161M?"]
for t in titles:
    ok(t in QLOG + REELS_LOG, f"cover title on record: {t!r} ({len(t)} chars)")
over = [t for t in titles if len(t) > 40]
ok(over == ["Your startup: $80M. Your stake: $80M or $70M?"] and len(over[0]) == 45, "one of four over 40 chars (45)")
ok("a title length check in reel_cover" in QLOG, "quality log open item on cover title length")
lens = [float(x) for x in re.findall(r"\| (\d\d\.\d) s \|", REELS_LOG)[-12:]]
ok(lens and min(lens) == 38.4 and max(lens) == 46.2, f"last 12 logged Reel lengths {min(lens)} to {max(lens)} s")
has("38.4 to 46.2 s")

# ---- link and flow ----
has("`https://ib-interviews.pages.dev/go/dcf/?utm_source=instagram&utm_medium=social&utm_campaign=bio`")
ok('"/dcf /go/dcf/ 301"' in GEN and 'CTA_HREF = "/go/dcf/"' in GEN, "site: /dcf is a 301 to /go/dcf/")
ok('"dcf": 10238361' in CONTENT, "Kit form 10238361 for the DCF guide")
fetch = [i + 1 for i, l in enumerate(JS) if "w.fetch(f.action" in l]
ok(fetch == [440] and "new FormData(f)" in JS[439], "site.js line 440 posts only the form data")
ok(not any("referrer" in l.lower() for l in JS) and "referrer" not in GEN.lower(), "no referrer policy or referrer field in the site")
ok('CALENDAR_CHECKED = "5 December 2026"' in CONTENT, "site calendar checked 5 Dec")
gs = next(f for f in CAL["firms"] if f["firm"] == "Goldman Sachs")
gs28 = next(p for p in gs["programmes"] if p["name"] == "2028 Summer Analyst Program")
ok(gs28["opens_iso"] == "2027-01-01" and "Goldman Sachs" in CONTENT and "Summer 2028 dates: not announced" in CONTENT,
   "site says GS 2028 not announced; G3 has opens 1 Jan 2027")
ok((ROOT / "docs/email/email-calendar.md").exists(), "docs/email/email-calendar.md exists")

# ---- Deadlines frames against recruiting-calendar.json ----
want = {("Perella Weinberg Partners", "2027-01-05", "closes_iso"), ("Deutsche Bank", "2027-01-16", "closes_iso"),
        ("Goldman Sachs", "2027-01-01", "opens_iso"), ("Wells Fargo", "2027-01-24", "closes_iso"),
        ("Citi", "2027-02-01", "closes_iso")}
for firm, iso, key in want:
    f = next(x for x in CAL["firms"] if x["firm"] == firm)
    hit = [p for p in f["programmes"] if p.get(key) == iso and p["timing"] == "dated" and not p["verify"]
           and p["status"] in ("open", "upcoming")]
    ok(bool(hit), f"Deadlines row {firm} {key}={iso}: dated, verify=false, {hit[0]['status'] if hit else '?'}")
db = next(p for f in CAL["firms"] if f["firm"] == "Deutsche Bank" for p in f["programmes"] if p.get("closes_iso") == "2027-01-16")
ok(db["opens"] == "15 December 2026", "DB early recruitment opens 15 December 2026")
ok(CAL["checked"] == "2026-12-13", "calendar checked 13 Dec 2026")
for s in ("deadline 5 Jan 2027", "15 Dec 2026 to 16 Jan 2027", "opens 1 Jan 2027", "ends\n   24 Jan 2027", "anticipated close 1 Feb 2027"):
    has(s)

# ---- followers ----
f = PERF["followers_by_day_et"]
ok(f == {"2026-12-11": 491, "2026-12-12": 494, "2026-12-13": 506}, f"followers {f}")
ok(f["2026-12-12"] - f["2026-12-11"] == 3 and f["2026-12-13"] - f["2026-12-12"] == 12, "+3 and +12")

# ---- highlight covers ----
covers = sorted((G / "profile").glob("highlight-*.png"))
ok(len(covers) == 6, f"{len(covers)} highlight covers")
from PIL import Image
for c in covers:
    ok(Image.open(c).size == (1080, 1920), f"{c.name} is 1080 x 1920")
ok((G / "profile" / "highlights-preview.png").exists(), "highlights preview exists")

# ---- sources and house rules ----
src = list(csv.DictReader(open(G / "profile-sources.csv")))
ok(len(src) == 8, f"{len(src)} sources")
for r in src:
    ok(f"({r['id']})" in DOC or f"{r['id']}," in DOC or f"{r['id']})" in DOC or f" {r['id']}" in DOC, f"source {r['id']} cited")
    ok(r["opened"] == "2026-12-13", f"source {r['id']} opened this run")
for name in ("profile.md", "profile-sources.csv", "profile_covers.py", "profile_check.py"):
    t = (G / name).read_text()
    ok(chr(0x2014) not in t and chr(0x2013) not in t, f"{name}: no em or en dashes")
ok(not re.search(r"(Pietro|we|I)\s+(is|am|are|was)\s+an?\s+(investment )?banker", DOC, re.I), "never presents Pietro as a banker")
for slop in ("delve", "leverage the", "game-changer", "unlock", "seamless", "elevate"):
    ok(slop not in DOC.lower(), f"no '{slop}'")

text = "\n".join(out) + f"\n\n{len(out)} checks, {len(errors)} errors\n"
(G / "profile-numbers.txt").write_text(text)
print(text)
sys.exit(1 if errors else 0)
