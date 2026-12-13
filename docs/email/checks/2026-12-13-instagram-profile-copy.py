"""Checks for docs/email/instagram-profile-copy.md (backlog N6, 13 Dec 2026).
Recomputes every number quoted (performance data behind the pin choice, the worked examples in captions and Story
frames), the field lengths (name, bio, captions, highlight titles), the one-ask rule per caption and per highlight,
that the kept caption parts match the posted captions word for word, the link plumbing in site/, and the house rules
(no em or en dashes, no banker claim).
Run: python3 docs/email/checks/2026-12-13-instagram-profile-copy.py"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEXT = (ROOT / "docs/email/instagram-profile-copy.md").read_text()
GEN = (ROOT / "site/gen.py").read_text()
CONTENT = (ROOT / "site/content.py").read_text()
PERF = json.loads((ROOT / "docs/daily/performance.json").read_text())
STD = (ROOT / "docs/production/reel-film-standard.md").read_text()


def has(*phrases, src=TEXT):
    for p in phrases:
        assert p in src, f"missing: {p!r}"


def close(a, b):
    assert abs(a - b) < 1e-9, (a, b)


blocks = re.findall(r"```\n(.*?)\n```", TEXT, re.S)
bios, captions = blocks[:3], blocks[3:6]
assert len(blocks) == 6, len(blocks)

# ---- name field and bio ----
assert len("Investment Banking Interviews") == 29
has("It is 29 characters")
for b in bios:
    assert len(b) <= 150, (len(b), b)
assert bios[0].endswith("Free DCF guide below")

# ---- link plumbing ----
has('CTA_HREF = "/go/dcf/"', '"/dcf /go/dcf/ 301"', src=GEN)
has("KIT_LANDING_DCF = \"https://investment-banking-interviews.kit.com/c67cc65695\"", '"dcf": 10238361',
    '("LENGTH", "9 pages")', "Eight follow-up questions with answers", "The ninety-second answer", src=CONTENT)
has("https://investment-banking-interviews.kit.com/c67cc65695", "Kit form 10238361", "9 pages")
assert "30 to 45 s" in STD
has("30 to 45\nseconds")

# ---- the numbers behind the pins ----
media = PERF["media"]
reels = [m for m in media if m["kind"] != "carousel_album"]
assert len(reels) == 30
by = {m["permalink"].rstrip("/").split("/")[-1]: m for m in media}
nol, perp, pre, conv = by["DgySuD_hKJs"], by["DgjTYvkguOd"], by["Dgp-exbueeq"], by["DgtJCjrBZeW"]
assert nol["reach"] == 1522 == max(m["reach"] for m in reels)
assert nol["ig_reels_avg_watch_time"] == max(m["ig_reels_avg_watch_time"] or 0 for m in reels)
assert round(nol["ig_reels_avg_watch_time"] / 1000, 1) == 21.2
assert perp["reach"] == 1348 and round(perp["ig_reels_avg_watch_time"] / 1000, 1) == 13.8
assert pre["shares"] == 9 == max(m["shares"] for m in media) and pre["reach"] == 1216
assert conv["saved"] == 20 == max(m["saved"] for m in media)
assert PERF["updated_utc"].startswith("2026-12-13T13:05")
has("(1,522)", "(21.2 s)", "1,348 reached, 13.8 s", "9 shares from 1,216 reached", "saved 20 times", "30 Reels on record",
    "updated 13 Dec 13:05 UTC")

# ---- caption maths ----
close(0.80 * 100, 80); close(100 - 80, 20); close(0.21 * 20, 4.2)
close(2.5e6 * 0.05, 125_000); close(125_000 - 100_000, 25_000); close(100_000 / 0.05, 2e6); close(2.5e6 - 2e6, 500_000)
close(20 / 0.20, 100); close(100 - 20, 80); close(20 / 100, 0.20); close(80 / 100, 0.80)

# ---- captions: kept parts match what was posted, one ask, lengths ----
orig = {0: "w7-nol-tax", 1: "w3-perpetuity-hk1", 2: "w7-pre-post"}
for i, cap in enumerate(captions):
    src = (ROOT / f"build/captions/{orig[i]}.txt").read_text()
    paras = src.strip().split("\n\n")
    first = paras[0]
    assert cap.startswith(first) and len(first) <= 125, first
    for p in paras:
        if p.startswith(("Music:", "#", "(Our example")):
            assert p in cap, p[:40]
    assert cap.count("link in our bio") == 1
    for bait in ("Tell me below", "Follow @", "Your turn"):
        assert bait not in cap, bait
    assert len(cap) <= 2200
# the worked lines are unchanged too
for line in ("21% x $20M = $4.2M of tax.", "$100,000 / 5% = $2 million.", "$100M - $20M = $80M"):
    assert sum(line in c for c in captions) == 1, line

# ---- highlights ----
sec = TEXT.split("## 5. Story highlights")[1].split("## 6.")[0]
titles = re.findall(r"^\| \d \| ([^|]+?) \|", sec, re.M)
assert titles == ["Start here", "Free guide", "Accounting", "Valuation", "Fit"], titles
assert all(len(t) <= 10 for t in titles)
groups = re.split(r"^### \d\. ", sec, flags=re.M)[1:]
assert len(groups) == 5
frames = 0
for g in groups:
    fr = re.findall(r"^\d\. (.*)$", g, re.M)
    frames += len(fr)
    assert "[link sticker]" in fr[-1] and all("[link sticker]" not in f for f in fr[:-1]), g[:30]
assert frames == 19
has("post the 19 frames")
# frame maths
close(10 * 0.25, 2.5); close(10 - 2.5, 7.5); assert 800 + 300 - 100 == 1000
has("tax down $2.50, net income down $7.50", "cash up $2.50", "800 + 300 - 100 = 1,000")

# ---- scores add up ----
assert 12 + 12 + 8 + 10 + 8 + 8 == 58
assert 9 + 10 + 7 + 9 + 8 + 7 == 50
has("| **Copy items** | **58** | | **50** |")

# ---- house rules ----
assert "—" not in TEXT and "–" not in TEXT, "dash found"
low = TEXT.lower()
for claim in ("i'm a banker", "i am a banker", "as a banker", "ex-banker", "former banker", "our bankers", "pietro, a banker"):
    assert claim not in low, claim

print("PASS: instagram-profile-copy (bio lengths", [len(b) for b in bios], "captions", [len(c) for c in captions],
      "frames", frames, ")")
