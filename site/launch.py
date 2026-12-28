"""The launch gate. The site stays a private draft until every item in items() is done AND Pietro says go.
AFTER holds what can only be tried on the open site, or belongs to the start of sales; it never stops the build.

  python3 site/launch.py          list what is still open
  python3 site/gen.py             build the draft: a "private preview" mark and noindex on every page, robots.txt blocks crawlers
  python3 site/gen.py --launch    build the public site; refuses while anything is open

Automatic items read the site's own data. Manual items flip to True in DONE only when the thing has really happened."""
import sys
from datetime import date
from pathlib import Path

from content import NOT_IN_BUNDLE, PRODUCTS, SELLER

DONE = {  # each needs Pietro, an account, or a real test
    "Pietro has said yes to launching (28 Dec 2026)": True,
    "Single product prices approved ($24, $19, $29, $12; Pietro, 25 Dec 2026)": True,
    "30-day money-back guarantee approved (Pietro, 25 Dec 2026)": True,
    "Bundle price approved ($69 for the four products, $84 one by one; Pietro, 25 Dec 2026)": True,
    "Upgrade promise on the order page approved (what you paid comes off the bundle; Pietro, 25 Dec 2026)": True,
    "Upgrade Discounts set in Payhip for each product (35, 28, 43 and 18 percent off the bundle, set 28 Dec 2026)": True,
    "Group orders page approved (/clubs/; Pietro's full approval, 28 Dec 2026)": True,
    "Seller name, country and contact address confirmed for the legal pages (Pietro, 28 Dec 2026)": True,
    "Refund, withdrawal, terms, privacy and accessibility wording approved (Pietro, 28 Dec 2026: a lawyer has read and approved it)": True,
    "Online withdrawal form connected (docs/website/withdraw.md, 28 Dec 2026)": True,
    "Email open tracking: Kit has no account switch for it (seen 28 Dec 2026), so the privacy policy now explains it. A lawyer or Pietro has accepted that wording": True,
    "Kit's double confirmation is on for every form, and the emails show a postal address (seen in Kit on 28 Dec 2026)": True,
    "Payhip: every listing holds its real files and cover, no STAND-IN file left (checked 28 Dec 2026)": True,
    "Payhip receipt links to /thanks/order/, /cancel/ and /terms/ (set 28 Dec 2026; no redirect, since it takes away the instant download page)": True,
    "Latest weekly brief approved for the site (Pietro's full approval, 28 Dec 2026)": True,
}

AFTER = {  # tried on the open site, one by one
    "A test withdrawal sent on the open site arrived in the sheet and by email": False,
    "Payhip: all five listings set to visible (still invisible on 28 Dec 2026; first step of launch day)": False,
    "Payhip connected to Stripe or PayPal, and a test order bought and refunded": False,
    "Every Kit form tested with a real address, and each guide arrives": False,
    "Kit has the custom fields utm_source and utm_campaign (added 28 Dec 2026), and a test sign-up from a tagged link shows them": False,
    "Counting set up in Cloudflare (docs/website/numbers.md): database, password, Payhip webhook, and a test visit and test order show on /numbers": False,
}


def items(today=None):
    today = today or date.today()
    out = []
    import json
    pb = json.loads((Path(__file__).parent / "playbook.json").read_text())["chapters"]
    w, n = sum(c["written"] for c in pb), sum(c["planned"] for c in pb)
    out.append((f"Technical Interview Playbook finished ({w} of {n} questions)", w == n))
    for p in PRODUCTS:
        if p["key"] not in NOT_IN_BUNDLE:
            out.append((f"{p['title'].rstrip('.')}: a real Payhip listing", p["listing"].startswith("https://payhip.com/b/") and "TEST" not in p["listing"]))
    cal = json.loads((Path(__file__).resolve().parent.parent / "docs/growth/recruiting-calendar.json").read_text())
    age = (today - date.fromisoformat(cal["checked"])).days
    out.append((f"Recruiting calendar checked in the last 8 days (now {age})", age <= 8))
    out.append(("Seller address filled in (content.SELLER); no VAT number for now (Pietro, 28 Dec 2026)", bool(SELLER["address"])))
    import photos
    left = photos.unlicensed()
    out.append((f"Photo rights: source and license recorded in site/photos.py ({len(photos.PHOTOS) - len(left)} of {len(photos.PHOTOS)} photos)", not left))
    out.append(("Firm names in photos: none can be read, or Pietro approved them", not photos.NAMED))
    return out + list(DONE.items())


def open_items():
    return [t for t, ok in items() if not ok]


if __name__ == "__main__":
    o = items()
    for t, ok in o:
        print("[x]" if ok else "[ ]", t)
    print(f"\n{sum(ok for _, ok in o)} of {len(o)} done")
    print("\nAfter opening:")
    for t, ok in AFTER.items():
        print("[x]" if ok else "[ ]", t)
    sys.exit(1 if open_items() else 0)
