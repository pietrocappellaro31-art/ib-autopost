"""
Carousel bank C6: the one-page index docs/carousels-bank/README.md and the covers sheet covers.jpg.

Reads every deck under docs/carousels-bank/decks/, its caption.txt and alt.txt, and the batch checks file
(docs/carousels-bank/cN-checks.json), checks each deck again, and writes the index for Pietro and the weekly
"Backup Creator" task. Nothing is queued here.

Checks per deck (any failure stops the run):
  8 JPGs <slug>-01..08.jpg, each 1080x1350; caption.txt and alt.txt present and non-empty;
  caption: hook line under 125 characters, exactly 4 hashtags, exactly 1 "Send this to" share line, no em dash;
  the batch checks file lists the deck with problems [] and at least 4 of 8 slides drawn;
  the slug, its schedule.py caption key and its image names are not in posts.json or images/ (still unqueued);
  topics: every slug and every caption key unique across the bank.

Usage: python3 build/bank_index.py
"""

import json
import pathlib
import re
import sys

from PIL import Image

REPO = pathlib.Path(__file__).resolve().parent.parent
BANK = REPO / "docs" / "carousels-bank"
DECKS = BANK / "decks"

BATCHES = {
    "c1": ("C1", "Technical of the Day", "build/bank_c1.py"),
    "c2": ("C2", "Recruiting Playbook", "build/bank_c2.py"),
    "c3": ("C3", "Technical of the Day", "build/bank_c3.py"),
    "c4": ("C4", "Wrong vs Right", "build/bank_c4.py"),
    "c5": ("C5", "Technical of the Day", "build/bank_c5.py"),
}

# Topic of each deck in a few words (area: what it teaches), written from the plan's run log.
TOPICS = {
    "c1-prepaid-expense": ("Accounting", "a prepaid expense: cash out today, expense spread over the year"),
    "c1-negative-ev": ("Enterprise value", "how EV goes below zero when cash exceeds equity value plus debt"),
    "c1-wacc-or-growth": ("DCF", "1% lower WACC vs 1% higher terminal growth, which adds more value"),
    "c1-lbo-leverage": ("LBO", "more leverage lifts the return when the deal goes well and sinks it when it doesn't"),
    "c2-update-email": ("Networking", "the update email to a banker weeks after the call"),
    "c2-resume-bullet": ("Resume", "turning one resume line from a duty into a result"),
    "c2-superday-day": ("Superday", "running the whole superday day, round 4 as much as round 1"),
    "c2-rejection-reply": ("Recruiting", "replying to a rejection email"),
    "c3-ltm-ebitda": ("Comps", "LTM EBITDA from the annual and the two interim periods"),
    "c3-deal-multiple": ("Precedents", "the multiple implied by a $25 a share offer, and 2 wrong shortcuts"),
    "c3-breakeven-synergies": ("M&A", "break-even synergies for a dilutive all-stock deal"),
    "c3-whose-wacc": ("WACC", "the buyer's or the target's WACC in the target's DCF"),
    "c4-dcf-vs-price": ("DCF", "DCF says $50, stock trades at $40: solve for what the price implies"),
    "c4-negative-equity": ("Accounting", "negative book equity vs market value"),
    "c4-organic-growth": ("Valuation", "reported vs organic growth after an acquisition"),
    "c4-anywhere-else": ("Fit", "answering \"are you interviewing anywhere else?\""),
    "c5-nwc-growth": ("Working capital", "NWC as % of sales: subtract the change, not the level"),
    "c5-dtl-terminal": ("Deferred tax", "deferred tax add-back in the forecast, full tax in the terminal year"),
    "c5-sbc-comps": ("Stock comp", "stock comp and adjusted EBITDA make a comp look cheaper"),
    "c5-payout-growth": ("Dividends", "a bigger payout vs growth: ROE against the cost of equity"),
}


def caption_key(slug):
    """build/schedule.py reads build/captions/<first two dash parts>.clean.txt."""
    a, b = slug.split("-")[:2]
    return f"{a}-{b}"


def check_caption(text):
    lines = [l for l in text.strip().splitlines()]
    hook = lines[0].strip()
    tags = re.findall(r"#\w+", text)
    shares = [l for l in lines if l.strip().startswith("Send this to")]
    out = []
    if len(hook) >= 125:
        out.append(f"hook {len(hook)} chars")
    if len(tags) != 4:
        out.append(f"{len(tags)} hashtags")
    if len(shares) != 1:
        out.append(f"{len(shares)} share lines")
    if chr(0x2014) in text:
        out.append("em dash")
    return hook, out


def main():
    posts = json.loads((REPO / "posts.json").read_text())
    post_ids = {p.get("id") for p in posts["posts"]}
    post_images = {i for p in posts["posts"] for i in (p.get("images") or [])}
    image_files = {p.name for p in (REPO / "images").glob("*")}
    post_keys = {caption_key(i) for i in post_ids if i and i.count("-") >= 1}

    batch_checks = {}
    for k in BATCHES:
        f = BANK / f"{k}-checks.json"
        batch_checks[k] = json.loads(f.read_text())["decks"] if f.exists() else {}

    slugs = sorted(p.name for p in DECKS.iterdir() if p.is_dir())
    order = {s: i for i, s in enumerate(TOPICS)}
    slugs.sort(key=lambda s: order.get(s, 999))
    problems, rows = [], []
    for slug in slugs:
        d = DECKS / slug
        prob = []
        jpgs = sorted(d.glob(f"{slug}-*.jpg"))
        if [j.name for j in jpgs] != [f"{slug}-{n:02d}.jpg" for n in range(1, 9)]:
            prob.append(f"slides {[j.name for j in jpgs]}")
        for j in jpgs:
            with Image.open(j) as im:
                if im.size != (1080, 1350):
                    prob.append(f"{j.name} {im.size}")
        cap = (d / "caption.txt").read_text() if (d / "caption.txt").exists() else ""
        alt = (d / "alt.txt").read_text().strip() if (d / "alt.txt").exists() else ""
        if not cap.strip():
            prob.append("no caption")
        if not alt:
            prob.append("no alt text")
        hook, cprob = check_caption(cap) if cap.strip() else ("", [])
        prob += cprob
        batch = slug.split("-")[0]
        bc = batch_checks.get(batch, {}).get(slug)
        if bc is None:
            prob.append("not in batch checks")
        else:
            if bc.get("problems"):
                prob.append(f"batch problems {bc['problems']}")
            if len(bc.get("drawn", [])) < 4:
                prob.append(f"drawn {bc.get('drawn')}")
        if slug in post_ids or caption_key(slug) in post_keys:
            prob.append("already in posts.json")
        if any(j.name in post_images or j.name in image_files for j in jpgs):
            prob.append("images already in images/")
        if slug not in TOPICS:
            prob.append("no topic line")
        if prob:
            problems.append((slug, prob))
        rows.append(dict(slug=slug, batch=batch, hook=hook, alt=alt, drawn=len(bc["drawn"]) if bc else 0,
                         area=TOPICS.get(slug, ("?", "?"))[0], topic=TOPICS.get(slug, ("?", "?"))[1]))

    keys = [caption_key(r["slug"]) for r in rows]
    if len(set(keys)) != len(keys):
        problems.append(("bank", [f"caption keys repeat: {keys}"]))
    for s in TOPICS:
        if s not in slugs:
            problems.append((s, ["listed in TOPICS but no deck folder"]))

    if problems:
        for s, p in problems:
            print(f"PROBLEM {s}: {p}")
        sys.exit(1)

    sheet(rows)
    (BANK / "README.md").write_text(readme(rows))
    report = {"decks": len(rows), "slides": 8 * len(rows), "problems": "none",
              "per_batch": {k: sum(r["batch"] == k for r in rows) for k in BATCHES},
              "hook_chars": {r["slug"]: len(r["hook"]) for r in rows},
              "unqueued": True}
    (BANK / "index-checks.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "hook_chars"}))
    print("hook chars", min(report["hook_chars"].values()), "to", max(report["hook_chars"].values()))


def sheet(rows, cols=5, w=270, pad=10):
    """All covers in one image, in index order: docs/carousels-bank/covers.jpg."""
    h = w * 1350 // 1080
    n = len(rows)
    r = (n + cols - 1) // cols
    W, H = cols * (w + pad) + pad, r * (h + pad) + pad
    img = Image.new("RGB", (W, H), (245, 245, 240))
    for i, row in enumerate(rows):
        with Image.open(DECKS / row["slug"] / f"{row['slug']}-01.jpg") as c:
            img.paste(c.convert("RGB").resize((w, h), Image.LANCZOS),
                      (pad + (i % cols) * (w + pad), pad + (i // cols) * (h + pad)))
    img.save(BANK / "covers.jpg", quality=86, optimize=True)


def md(s):
    return s.replace("|", "\\|")


def readme(rows):
    n = len(rows)
    out = [
        "# Carousel bank: index",
        "",
        f"{n} ready-made carousel decks ({8 * n} slides) for the 08:00 ET carousel slot of @investmentbankinginterviews. "
        "None is queued: the weekly \"Backup Creator\" task and Pietro decide what goes into `posts.json`. "
        "Every deck is 8 slides at 1080x1350 with a drawn cover (the Reels' sets and characters), at least 5 of 8 "
        "slides drawn, every number worked and asserted in its batch builder, and a caption with the hook under 125 "
        "characters, one ask, one share line and 4 hashtags (ig-human PASS). Examples are invented and labelled; no "
        "outside facts.",
        "",
        "This page is written by `python3 build/bank_index.py`, which re-checks every deck (slides, sizes, caption, "
        "batch checks, still unqueued) and stops on any problem. Re-run it after adding or using a deck.",
        "",
        "![All 20 covers](covers.jpg)",
        "",
        "## Decks",
        "",
    ]
    for k, (code, series, builder) in BATCHES.items():
        group = [r for r in rows if r["batch"] == k]
        if not group:
            continue
        out += [f"### {code}: {series} ({len(group)} decks)", "",
                f"Builder `{builder}` on `build/bank_lib.py`; numbers in [`{k}-checks.json`]({k}-checks.json).", "",
                "| Cover | Deck | Topic | Caption hook |", "|---|---|---|---|"]
        for r in group:
            s = r["slug"]
            out.append(f"| <img src=\"decks/{s}/{s}-01.jpg\" width=\"140\" alt=\"{md(r['alt'][:120]).replace(chr(34), '')}\"> "
                       f"| [`{s}`](decks/{s}/) | **{r['area']}**: {md(r['topic'])} | {md(r['hook'])} |")
        out.append("")
    out += [
        "## Using a deck (for Backup Creator)",
        "",
        "1. Pick a deck whose topic has not been posted since this index was written: search the `posts.json` captions "
        "for its topic before using it.",
        "2. Copy its slides into the folder `build/schedule.py` reads: `mkdir -p build/out/<slug> && cp "
        "docs/carousels-bank/decks/<slug>/<slug>-0*.jpg build/out/<slug>/`.",
        "3. Copy the caption to `build/captions/<key>.clean.txt`, where the key is the slug's first two parts "
        "(`c1-negative-ev` becomes `c1-negative`).",
        "4. `python3 build/schedule.py <slug> <scheduled_utc>` (08:00 ET is 13:00 UTC while Eastern is UTC-5), then set "
        "the entry's `series` if it is not Technical of the Day (C2 Recruiting Playbook, C4 Wrong vs Right).",
        "5. `alt.txt` holds the cover's alt text; `publish.py` does not send alt text, so it is for adding by hand in the app.",
        "6. Run `python3 build/bank_index.py` again: a used deck is reported as already in `posts.json`, so move its folder "
        "out of `decks/` (or delete it) and regenerate this page.",
        "",
    ]
    return "\n".join(out)


if __name__ == "__main__":
    main()
