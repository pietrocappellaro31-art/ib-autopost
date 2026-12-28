"""Library, free-guide and product pages (W5, 13 Dec 2026).
Every item is presented as an object in a vitrine (its real cover in front of a real page), with a
sticky panel for price and the notify form, real preview pages where they exist, expandable "what's inside" tiles,
a comparison table and the bundle's value framed by arithmetic, never by an invented saving.

Proof comes only from real data: the Playbook's production counter is read from site/playbook.json (counts and the few
sample prompts only; the questions live in a private repository), and check() fails the build if a chapter count, a
price or the bundle sum disagrees with content.py."""
import html, json, re
from pathlib import Path

from content import BUNDLE_KEY, GUARANTEE_DAYS, GUIDES, NOT_IN_BUNDLE, PAIR, PRODUCTS

E = html.escape
ROOT = Path(__file__).parent
REPO = ROOT.parent
PV = ROOT / "static" / "img" / "pv"
PB_FILE = ROOT / "playbook.json"

GUIDE_BY = {g["slug"]: g for g in GUIDES}
PROD_BY = {p["key"]: p for p in PRODUCTS}
PAID = [p for p in PRODUCTS if p["key"] != BUNDLE_KEY]
IN_BUNDLE = [p for p in PAID if p["key"] not in NOT_IN_BUNDLE]
ON_SALE = any(p.get("buy") for p in PRODUCTS)

# headline per item: one word in italics (the design principle), sentence case, no em dashes
HEAD = {
    "tech-400": "Six hundred and fifty questions, every one <em>answered</em>.",
    "behavioral": "The fit questions that decide <em>close</em> calls.",
    "lbo": "Three LBOs you can rebuild from a <em>blank</em> sheet.",
    "resume": "One page, twenty emails, written to be <em>answered</em>.",
    "crash-course": "Twelve lessons, one company, start to <em>finish</em>.",
    "all-access": "All four products, in one <em>purchase</em>.",
}
# one line per "what's inside" item (same order as content.py).
DESC = {
    "behavioral": ["Walk me through your resume, why banking, why this firm and why now: the questions that open every interview.",
                   "Working in a team, handling a disagreement and dealing with a difficult colleague, each told in four beats.",
                   "Times you led, took the initiative or changed how something was done, with a structure that keeps them short.",
                   "Failure, pressure, criticism and mistakes: how to answer honestly without talking yourself out of the room.",
                   "What to ask at the end, by interviewer, and the questions to avoid.",
                   "Recorded interviews: how to sound like a person when nobody is there to react.",
                   "Situations at work with no perfect answer, and how to think them through out loud.",
                   "What the job is, how a bank earns its fees and what you follow in the news."],
    "lbo": ["Purchase price, leverage, fees and exit assumptions on one tab, with a transaction summary that reads like a deal memo.",
            "Where the money comes from and where it goes, balanced to the dollar.",
            "Revenue to free cash flow for the holding period, driven by the assumptions tab.",
            "Each tranche, mandatory repayment and a cash sweep, linked back to the cash flow.",
            "IRR and multiple of money at exit, calculated two ways so you can check them.",
            "Returns against entry and exit multiples and leverage, the tables interviewers ask you to read."],
    "resume": ["The one-page US banking format, and an A4 version for the UK and Europe.",
               "A student, an engineer, an auditor who is moving across and a UK CV, each written by someone invented.",
               "How to turn any job into a line a banker reads: from barista to research assistant.",
               "From the first message to a stranger to accepting an offer. Each one comes as a template, a finished example and the reason it works.",
               "A student with no finance job, a move from audit and a UK application question, plus the lines to take out.",
               "A profile you can finish in one evening, one call written out word for word, and what to do each day for a month.",
               "Contacts and applications in one file. It works out follow-up dates and shows what is late."],
    "crash-course": ["How the income statement, balance sheet and cash flow statement link, and the walk-throughs.",
                     "What each value measures, the bridge between them and which multiples go with which.",
                     "Picking peers and deals, spreading multiples and reading the range.",
                     "Free cash flow, WACC, terminal value and the walk-through answer.",
                     "Accretion and dilution, how deals are paid for and why the mix matters.",
                     "How a sponsor buys with debt and where the returns come from.",
                     "Inventory nobody wants, money paid in advance, pay in shares: one method for every walk-through.",
                     "Where the discount rate comes from, and how to test the answer when someone asks why they should believe it.",
                     "What a premium buys, what savings are worth and why accretive doesn't mean good.",
                     "Who gets paid first when debt is too high, and how bonds become shares.",
                     "Routes for mental math, estimates and what to say when your mind goes blank.",
                     "Ten questions. You answer out loud, then hear one good answer and mark your own."],
    "all-access": None,  # the tiles link to the products themselves
}
FOR = {
    "tech-400": "For anyone with a technical round coming: first-round screens, Superdays and final rounds.",
    "behavioral": "For the fit half of every interview, from the first phone screen to the final round.",
    "lbo": "For private equity recruiting and banking final rounds that include a modeling test.",
    "resume": "For the application stage: before the first call, the first email and the first interview.",
    "crash-course": "For the week before a first round, when there is no time to read a whole book.",
    "all-access": "For a full recruiting season, from the resume to the final round.",
}


def money(s):
    m = re.fullmatch(r"\$(\d+)", s)
    return int(m.group(1)) if m else None


# ---------- the Playbook's production counter ----------
def playbook():
    chapters = json.loads(PB_FILE.read_text())["chapters"]
    inside = PROD_BY["tech-400"]["inside"]
    assert len(chapters) == len(inside)
    for c, (title, cnt) in zip(chapters, inside):
        assert c["title"] == title and c["planned"] == int(cnt.split()[0]) and 0 <= c["written"] <= c["planned"], c["n"]
    return dict(chapters=chapters, written=sum(c["written"] for c in chapters), planned=sum(c["planned"] for c in chapters),
                done=[c["n"] for c in chapters if c["written"] == c["planned"]])


def check():
    pb = playbook()
    assert pb["planned"] == 650 and "650" in PROD_BY["tech-400"]["blurb"], pb["planned"]
    for p in PAID:
        assert money(p["price"]), p["price"]
        assert p["key"] in HEAD and HEAD[p["key"]].count("<em>") == 1
        if DESC.get(p["key"]):
            assert len(DESC[p["key"]]) == len(p["inside"]), p["key"]
    b = PROD_BY["all-access"]
    assert [t for t, _ in b["inside"]] == [p["title"].rstrip(".") for p in IN_BUNDLE], "bundle contents must match NOT_IN_BUNDLE"
    assert money(b["price"]) < sum(money(PROD_BY[k]["price"]) for k in ("tech-400", "behavioral", "lbo")), "the comparison line on product pages says this"
    assert money(b["price"]) < bundle_sum(), "the bundle must cost less than its parts"
    for slug in ("dcf", "three-statements", "why-ib", "technical-interview-playbook"):
        assert previews(slug), slug
    for s in list(HEAD.values()) + list(FOR.values()) + [x for v in DESC.values() if v for x in v]:
        assert "—" not in s
    return True


def bundle_sum():
    return sum(money(p["price"]) for p in IN_BUNDLE)


def bundle_saving():
    return bundle_sum() - money(PROD_BY[BUNDLE_KEY]["price"])


def previews(slug):
    return sorted(int(m.group(1)) for f in PV.glob(f"{slug}-*.webp") if (m := re.fullmatch(re.escape(slug) + r"-(\d+)\.webp", f.name)))


# ---------- objects: the real cover in front of a real page ----------
FRONT = {"tech-400": "cover"}   # page 1 of the Playbook's preview is the free sample, so its own cover is a separate file


def _img(src, cls, w=480, h=680):
    return f'<img class="{cls}" src="/img/pv/{src}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="">'


def front(item):
    return f'{item["slug"]}-{FRONT.get(item.get("key"), 1)}'


def small_cover(item):
    """The cover on its own, with two sheets behind it: beside questions, in the plan and at the end of the DCF."""
    return (f'<div class="cover cover--img" aria-hidden="true"><i class="cover__sheet"></i><i class="cover__sheet"></i>{_img(front(item), "cover__im")}</div>')


def art(item):
    key = item.get("key")
    if key == BUNDLE_KEY:   # the products in the bundle, fanned out
        kind, inner = "fan", "".join(_img(front(p), "a-f") for p in IN_BUNDLE)
    elif item.get("videos"):   # a lesson on the screen, the workbook behind it
        kind = "course"
        inner = _img(front(item), "a-c") + f'<span class="a-v">{_img(item["slug"] + "-v4", "a-s", 640, 360)}<i></i></span>'
    else:
        kind, inner = "real", _img(f'{item["slug"]}-3', "a-p") + _img(front(item), "a-c")
    return f'<div class="art art--{kind}" aria-hidden="true">{inner}</div>'


READY = "On sale soon"  # finished, but no checkout link yet: never "Available" and no Buy button


def status(item):
    if "key" not in item:
        return '<span class="tag free">Free</span>'
    if item.get("buy"):
        return '<span class="tag free">Available</span>'
    return '<span class="tag soon">Finished, on sale soon</span>'


def price_of(item):
    return "Free" if "key" not in item else item["price"]


def href(item):
    return f"/guides/{item['slug']}/" if "key" not in item else f"/products/{item['slug']}/"


def vitrine(item, no):
    pages = dict(item["meta"])["Length"]
    sub = f"PDF · {pages}" if "key" not in item else item["kind"]
    return (f'<a class="vit" href="{href(item)}"><div class="vit__stage">{art(item)}</div>'
            f'<div class="vit__meta"><span class="idx">{E(no)}</span>{status(item)}</div>'
            f'<h3>{E(item["title"])}</h3><p>{E(item["blurb"])}</p>'
            f'<div class="vit__foot"><span>{E(sub)}</span><span>{E(price_of(item))}</span></div></a>')


def guide_no(g):
    return f"No. {GUIDES.index(g) + 1:02d}"


def prod_no(p):
    return f"No. {PRODUCTS.index(p) + 4:02d}"


# ---------- the paid product shown beside free content ----------
# topic -> (product, Playbook chapter whose question count leads the card)
TOPIC = {"accounting": ("tech-400", 1), "ev": ("tech-400", 2), "valuation": ("tech-400", 3), "dcf": ("tech-400", 3), "ma": ("tech-400", 4),
         "lbo": ("tech-400", 5), "markets": ("tech-400", 9), "fit": ("behavioral", 0)}
CHAPTER = {1: "accounting and the three statements", 2: "enterprise and equity value", 3: "valuation, DCF and WACC", 4: "mergers and acquisitions",
           5: "leveraged buyouts", 9: "capital markets"}
OFFER = {"tech-400": ("", ""),  # written per chapter in offer_card
         "behavioral": ("180 fit questions, with a way to answer each.", "Your story, teamwork, setbacks, recorded interviews and what you would do. With sample answers and three full interviews to learn from."),
         "lbo": ("Build the model, not only the answer.", "Three linked LBOs in Excel, blank copies to practice on, ten on paper and a written walk-through."),
         "resume": ("Your resume, on one page.", "A one-page banking resume in Word, four finished examples, twenty emails and a tracker for your contacts.")}


def rest_of_set(p):
    """(what the bundle adds to one product's price, what those others cost one by one)."""
    b = money(PROD_BY[BUNDLE_KEY]["price"])
    return b - money(p["price"]), bundle_sum() - money(p["price"])


def offer_card(key, chapter=0, tag="h2", label="When you want the full set"):
    p, b = PROD_BY[key], PROD_BY[BUNDLE_KEY]
    head, line = OFFER[key]
    if key == "tech-400":
        ch = next((c for c in playbook()["chapters"] if int(c["n"]) == chapter), None)
        head = f'{ch["planned"]} questions on {CHAPTER[chapter]}.' if ch else "650 questions, each one explained."
        line = ("That is one chapter of the Technical Interview Playbook. All eleven hold 650 questions, with model answers, pictures and plain examples." if ch
                else "The Technical Interview Playbook covers eleven chapters, from accounting to how sectors are valued, with model answers, pictures and plain examples.")
    more, worth = rest_of_set(p)
    n = previews(p["slug"])
    pic = f'<a class="of__pic" href="{href(p)}" tabindex="-1" aria-hidden="true"><img src="/img/pv/{p["slug"]}-{n[1]}.webp" width="480" height="680" loading="lazy" decoding="async" alt=""></a>' if n else ""
    cta = f"See inside · {p['price']}"
    sample = f'<a class="link" href="{E(p["free_sample"])}" download style="color:#fff">Free sample</a>' if p.get("free_sample") else ""
    return (f'<aside class="of" aria-label="{E(p["title"].rstrip("."))}">{pic}<div><p class="label">{E(label)}</p><{tag}>{E(head)}</{tag}><p>{E(line)}</p>'
            f'<div class="of__act"><a class="btn" href="{href(p)}">{E(cta)}</a>{sample}</div>'
            f'<a class="of__all" href="{href(b)}"><b>Or all {len(IN_BUNDLE)} for {E(b["price"])}.</b> ${more} more adds the other {NUM[len(IN_BUNDLE) - 1]}, which cost ${worth} one by one.</a></div></aside>')


def topic_offer(cat, tag="h2"):
    key, ch = TOPIC[cat]
    return offer_card(key, ch, tag)


def offer_section(key, chapter=0, cls="", label="When you want the full set"):
    return f'<section class="of-s {cls}"><div class="wrap">{offer_card(key, chapter, label=label)}</div></section>'


NUM = {2: "two", 3: "three", 4: "four", 5: "five"}
NEED = [("I'm still applying", "A clear one-page resume and emails you can adapt.", "resume"),
        ("I have a first round coming", "The technical questions, by topic, with answers you can say out loud.", "tech-400"),
        ("My stories are the weak part", "Fit questions with a structure to follow and sample answers.", "behavioral"),
        ("I have a modeling test", "An LBO to take apart, then rebuild from a blank sheet.", "lbo"),
        ("I have a whole season ahead", "All four, from the resume to the final round.", BUNDLE_KEY)]


def chooser():
    """Which one do I need: five situations, one product each. No script, same on every screen."""
    lis = ""
    for t, d, k in NEED:
        p = PROD_BY[k]
        lis += (f'<li><a class="nd{" nd--all" if k == BUNDLE_KEY else ""}" href="{href(p)}"><span class="nd__t">{E(t)}</span><span class="nd__d">{E(d)}</span>'
                f'<span class="nd__p"><b>{E(p["title"].rstrip("."))}</b><span>{E(p["price"])}</span></span></a></li>')
    return f'<ul class="nds">{lis}</ul>'


# ---------- library and free guides ----------
def compare_table():
    head = ["Product", "What it is", "Size", "Best for", "Region", "Price", "Status"]
    rows = ""
    for p in PRODUCTS:
        m = dict(p["meta"])
        st = READY if not p.get("buy") else "Available"
        cells = [(f'<a href="{href(p)}">{E(p["title"].rstrip("."))}</a>', "Product"), (E(p["kind"]), "What it is"), (E(m["Length"]), "Size"),
                 (E(m["Stage"]), "Best for"), (E(p["region"]), "Region"), (f'<b>{E(p["price"])}</b>', "Price"), (E(st), "Status")]
        rows += "<tr>" + "".join(f'<td data-l="{l}">{c}</td>' for c, l in cells) + "</tr>"
    th = "".join(f"<th>{h}</th>" for h in head)
    return f'<div class="cmp"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'


def receipt():
    b = PROD_BY[BUNDLE_KEY]
    rows = "".join(f'<li><span class="idx">{i}</span><a href="{href(p)}">{E(p["title"].rstrip("."))}</a><span>{E(p["price"])}</span></li>' for i, p in enumerate(IN_BUNDLE, 1))
    note = "Prices are in US dollars, before any sales tax or VAT."
    return (f'<div class="rcpt"><p class="rcpt__top"><span>In the bundle</span><span>Price</span></p><ul>{rows}</ul>'
            f'<p class="rcpt__sum"><span>Bought one by one</span><b>${bundle_sum()}</b></p>'
            f'<p class="rcpt__b"><span>All-access bundle</span><b>{E(b["price"])}</b></p>'
            f'<p class="rcpt__save">${bundle_saving()} less than one by one.</p><p class="fine">{note}</p></div>')


def library_body(G):
    pb = playbook()
    free = "".join(vitrine(g, guide_no(g)) for g in GUIDES)
    paid = "".join(vitrine(p, prod_no(p)) for p in PRODUCTS)
    state = "on sale" if ON_SALE else "on sale soon"
    hero = f"""<section class="lib2" data-noreveal><div class="wrap"><p class="label lib2__top"><span>The library</span><span>{len(GUIDES)} free, {len(PRODUCTS)} paid</span></p>
<h1 data-split>Interview prep, on one <em>shelf</em><span class="dot">.</span></h1>
<div class="lib2__lead"><p class="lead">Three free starters for an email address, and paid tools for when you need the full set.{"" if ON_SALE else " All of them are finished and go on sale soon. The weekly email hears first."}</p>
<div class="actions"><a class="btn" href="{G.CTA_HREF}">{G.CTA_LABEL}</a><a class="link" href="#which">Which one do I need?</a></div></div></div></section>"""
    s0 = f"""<section id="which"><div class="wrap">{G.s_head(1, "Which one do you <em>need</em>?", "Pick the line that sounds like you.", "Start with your situation")}{chooser()}</div></section>"""
    s1 = f"""<section class="alt"><div class="wrap">{G.s_head(1, "Free, for an <em>email</em>.", "Short starters on one topic each. Confirm your address and the PDF is yours.", "Free starters")}
<div class="vits">{free}</div></div></section>"""
    s2 = f"""<section><div class="wrap">{G.s_head(2, "The <em>collection</em>.", "Two question banks, a model and a set of templates." + ("" if ON_SALE else " Every one is finished and goes on sale soon."), f"Paid, {state}")}
<div class="vits">{paid}</div></div></section>"""
    b = PROD_BY["all-access"]
    s4 = f"""<section class="alt" id="bundle"><div class="wrap">{G.s_head(4, "All of it at <em>once</em>.", "Less than buying the four one by one.", "The bundle")}
<div class="two bnd"><div class="bnd__obj">{art(b)}</div><div>{receipt()}<div class="actions" style="margin-top:28px"><a class="btn" href="{href(b)}">{"Get all four" if b.get("buy") else "See the bundle"} · {E(b["price"])}</a></div></div></div></div></section>"""
    return hero + s0 + s1 + s4 + s2


def free_guides_body(G):
    free = "".join(vitrine(g, guide_no(g)) for g in GUIDES)
    return f"""<section class="lib2" data-noreveal><div class="wrap"><p class="label lib2__top"><span>Free guides</span><span>{len(GUIDES)} starters</span></p>
<h1 data-split>Three starters, <em>free</em><span class="dot">.</span></h1>
<div class="lib2__lead"><p class="lead">Short PDFs on the three questions that open most interviews. Free for an email address; confirm it and the guide is yours.</p>
<div class="actions"><a class="link" href="/library/">The whole library</a></div></div></div></section>
<section class="alt"><div class="wrap"><h2 class="vh" data-noreveal>The three free guides</h2><div class="vits">{free}</div></div></section>"""


# ---------- the product page ----------
def gallery(slug, title):
    ns = previews(slug)
    label = "Preview, page"
    items = "".join(f'<a class="gal__i" href="/img/pv/{slug}-{n}-l.webp" data-lb><img src="/img/pv/{slug}-{n}.webp" width="480" height="680" loading="lazy" decoding="async" '
                    f'alt="{E(title)}: {label.lower()} {n} of {len(ns)}"><span class="idx">{n:02d}</span></a>' for n in ns)
    return (f'<div class="gal" data-gal><div class="gal__track">{items}</div><div class="gal__nav"><span class="counter"><b data-gal-n>01</b> / {len(ns):02d}</span>'
            f'<span class="gal__btns"><button type="button" data-gal-prev aria-label="Previous page">&larr;</button><button type="button" data-gal-next aria-label="Next page">&rarr;</button></span></div>'
            f'<p class="fine">Tap a page to read it full size.</p></div>')


def bundle_pages():
    """Two real pages from each product in the bundle."""
    pages = [(p, n) for p in IN_BUNDLE for n in (2, 3)]
    items = "".join(f'<figure class="gal__p"><a class="gal__i" href="/img/pv/{p["slug"]}-{n}-l.webp" data-lb><img src="/img/pv/{p["slug"]}-{n}.webp" width="480" height="680" loading="lazy" decoding="async" '
                    f'alt="A page from {E(p["title"].rstrip("."))}"></a><figcaption>{E(p["title"].rstrip("."))}</figcaption></figure>' for p, n in pages)
    return (f'<div class="gal" data-gal><div class="gal__track">{items}</div><div class="gal__nav"><span class="counter"><b data-gal-n>01</b> / {len(pages):02d}</span>'
            f'<span class="gal__btns"><button type="button" data-gal-prev aria-label="Previous page">&larr;</button><button type="button" data-gal-next aria-label="Next page">&rarr;</button></span></div>'
            f'<p class="fine">Tap a page to read it full size.</p></div>')


def stills(item):
    """One still from each video lesson, with its length."""
    slug, title, n = item["slug"], E(item["title"].rstrip(".")), len(item["videos"])
    items = "".join(f'<figure class="gal__v"><a class="gal__i" href="/img/pv/{slug}-v{i}-l.webp" data-lb><img src="/img/pv/{slug}-v{i}.webp" width="640" height="360" loading="lazy" decoding="async" '
                    f'alt="{title}: a still from lesson {i}, {E(name)}"></a><figcaption><b>{i}. {E(name)}</b><span>{E(t)}</span></figcaption></figure>'
                    for i, ((name, _), (t, _)) in enumerate(zip(item["inside"], item["videos"]), 1))
    return (f'<div class="gal gal--v" data-gal><div class="gal__track">{items}</div><div class="gal__nav"><span class="counter"><b data-gal-n>01</b> / {n:02d}</span>'
            f'<span class="gal__btns"><button type="button" data-gal-prev aria-label="Previous lesson">&larr;</button><button type="button" data-gal-next aria-label="Next lesson">&rarr;</button></span></div></div>')


def included(item):
    rows = "".join(f"<li><b>{E(a)}</b><span>{E(b)}</span></li>" for a, b in item["included"])
    n = f'<p class="incl__n">{E(item["narration"])}</p>' if item.get("narration") else ""
    return f'<ul class="incl">{rows}</ul>{n}'


def text_page(item):
    sample = "".join(f"<p>{E(x)}</p>" for x in item["sample"])
    return (f'<div class="tpage"><p class="tpage__pg"><span>{E(item["title"].rstrip("."))}</span><span>Sample</span></p>'
            f'<p class="tpage__q">{E(item["sample_q"])}</p><div class="tpage__txt">{sample}</div>'
            f'<p class="tpage__ft"><span>Investment Banking <em>Interviews</em><b>.</b></span><span>Preview</span></p></div>')


def tiles(item):
    key = item.get("key")
    out = ""
    if key == "tech-400":
        pb = playbook()
        for c in pb["chapters"]:
            body = f'<p>{E(c["intro"])}</p>' if c["intro"] else ""
            if c["parts"]:
                body += '<p class="tile__k">Parts</p><p class="tile__parts">' + " · ".join(E(x) for x in c["parts"]) + "</p>"
            if c["samples"]:
                body += '<p class="tile__k">From the chapter</p><ul class="tile__qs">' + "".join(
                    f'<li><span class="idx">{E(i)}</span><span>{E(q)}</span><span class="tile__lvl">{E(l.title())}</span></li>' for i, l, q in c["samples"]) + "</ul>"
            out += f'<details class="tile"{" open" if c["n"] == 1 else ""}><summary><span class="idx">{c["n"]}</span><span class="tile__t">{E(c["title"])}</span><span class="tile__m">{c["planned"]} questions</span></summary>{body}</details>'
        return out
    if key == "all-access":
        for i, p in enumerate(IN_BUNDLE, 1):
            body = f'<p>{E(p["blurb"])}</p><p class="tile__st">{E(p["kind"])} · {E(p["fmt"])} · {E(p["price"])} on its own</p><p><a class="link" href="{href(p)}">See {E(p["title"].rstrip("."))}</a></p>'
            out += f'<details class="tile"{" open" if i == 1 else ""}><summary><span class="idx">{i}</span><span class="tile__t">{E(p["title"].rstrip("."))}</span><span class="tile__m">{E(p["price"])}</span></summary>{body}</details>'
        return out
    descs = DESC.get(key) if key else None
    for i, (a, b) in enumerate(item["inside"], 1):
        body = f"<p>{E(descs[i - 1])}</p>" if descs else ""
        if not descs:  # free guide: the page it sits on
            body = f'<p class="tile__st">{E(b)} of the PDF</p>'
            out += f'<div class="tile tile--flat"><span class="idx">{i}</span><span class="tile__t">{E(a)}</span><span class="tile__m">{E(b)}</span></div>'
            continue
        out += f'<details class="tile"{" open" if i == 1 else ""}><summary><span class="idx">{i}</span><span class="tile__t">{E(a)}</span><span class="tile__m">{E(b)}</span></summary>{body}</details>'
    return out


def panel(G, item):
    is_guide = "key" not in item
    if is_guide:
        pages = dict(item["meta"])["Length"]
        label = G.CTA_LABEL if item["form"] == "dcf" else "Send me the guide"
        form = G.kit_form(item["form"], label, "You also get our weekly prep email. Some emails mention our paid guides. We never sell your address.")
        assure = ["Free, no card", "Confirm by email, then download", "Unsubscribe any time"]
        price = f'<p class="pd__price"><span class="num">Free</span><span class="label">{E(pages)} · PDF</span></p>'
        state = ""
        extra = f'<p class="pd__alt"><a class="link" href="/go/{item["go"][3:]}/">The one-page version</a></p>'
    else:
        note = ("You'll get one email the day it goes on sale, plus our weekly interview-prep email. Unsubscribe any time." if item["form"] == "crash"
                else "You'll get our weekly interview-prep email, which announces every new product. Unsubscribe any time.")
        if item.get("buy"):
            form = f'<p class="pd__buy"><a class="btn" href="{E(item["buy"])}">Buy now · {E(item["price"])}</a></p><p class="fine">You pay on Payhip, our checkout partner. Tax is added there if it applies. <a href="/refunds/">How to cancel and get a refund</a>.</p>'
            assure = ["Download right after you pay", f"{GUARANTEE_DAYS}-day money-back guarantee", "One payment, no subscription"]
        else:
            form = G.kit_form(item["form"], "Tell me when it's on sale", note)
            assure = ["No payment today", f"{GUARANTEE_DAYS}-day money-back guarantee", "Unsubscribe any time"]
        lab = "One payment, US dollars" if item.get("buy") else "Price in US dollars"
        if item["key"] == BUNDLE_KEY:
            lab += f" · ${bundle_sum()} one by one"
        price = f'<p class="pd__price"><span class="num">{E(item["price"])}</span><span class="label">{lab}</span></p>'
        if item.get("buy"):
            state = ""
        else:
            state = '<p class="fine pd__plan">Finished, and on sale soon.</p>'
        if item.get("narration"):
            state = f'<p class="pd__ai">Narrated by an AI voice, with captions.</p>' + state
        extra = ""
        if item.get("free_sample"):
            extra = f'<p class="pd__alt"><a class="link" href="{E(item["free_sample"])}" download>Free sample, 10 questions (PDF)</a></p>'
            if item.get("free_sample_phone"):
                extra += f'<p class="pd__alt"><a class="link" href="{E(item["free_sample_phone"])}" download>The sample, phone edition</a></p>'
        if item["key"] not in NOT_IN_BUNDLE | {BUNDLE_KEY}:
            b = PROD_BY[BUNDLE_KEY]
            extra += f'<p class="pd__up"><a href="{href(b)}"><b>Or get all {len(IN_BUNDLE)} for {E(b["price"])}</b><span>${rest_of_set(item)[0]} more adds the other {NUM[len(IN_BUNDLE) - 1]}, which cost ${rest_of_set(item)[1]} one by one.</span></a></p>'
    assure_h = "".join(f"<li>{E(x)}</li>" for x in assure)
    return (f'<aside class="pd__panel" id="notify" aria-label="Price and sign-up"><div class="pd__card"><p class="pd__st">{status(item)}<span class="idx">{E(item["kind"])}</span></p>'
            f'<p class="pd__name">{E(item["title"])}</p>{price}{state}{form}<ul class="assure">{assure_h}</ul>{extra}</div></aside>')


def sticky_bar(item):
    if "key" not in item:
        top, cta = f"Free · {dict(item['meta'])['Length']}", "Get it free"
    else:
        top, cta = f"{item['price']} · {'Available' if item.get('buy') else READY}", ("Buy now" if item.get("buy") else "Notify me")
    return (f'<aside class="sticky" aria-label="Offer"><span><b>{E(top)}</b>{E(item["title"].rstrip(".?"))}</span>'
            f'<a class="btn btn--plain" href="#notify">{E(cta)}</a></aside>')


def item_body(G, item):
    is_guide = "key" not in item
    no = guide_no(item) if is_guide else prod_no(item)
    slug = item["slug"]
    h = item["headline"] if is_guide else HEAD[item["key"]]
    hero = (f'<div class="pd__hero"><h1 data-split>{h.rstrip(".")}<span class="dot">.</span></h1><p class="lead">{E(item["blurb"])}</p>'
            f'<div class="pd__stage">{art(item)}</div></div>')

    # [01] preview
    if previews(slug):
        pv = gallery(slug, item["title"].rstrip(".?"))
        pv_lead = "Real pages. The first five are in the free sample." if slug == "technical-interview-playbook" else "Real pages from the guide."
        if item.get("videos"):
            pv = f'{stills(item)}<h3 class="pd__sub">And the workbook.</h3>{pv}'
            pv_lead = "A still from each lesson. Tap one to see it larger."
    elif item.get("key") == BUNDLE_KEY:
        pv, pv_lead = bundle_pages(), "Real pages from all four products."
    elif item.get("sample_q"):
        pv, pv_lead = text_page(item), "A sample answer."
    else:
        pv, pv_lead = "", ""
    blocks, n = [], 0
    if pv:
        n += 1
        blocks.append(f'<div class="pd__b">{blk(n, "Preview", "Look <em>inside</em>.", pv_lead)}{pv}</div>')
    n += 1
    incl = included(item) if item.get("included") else ""
    after = f'<h3 class="pd__sub">Also in the pack.</h3>{incl}' if incl and not item.get("videos") else ""
    inside_lead = {"tech-400": "Eleven chapters. Tap one for its parts and a few of its questions.",
                   "all-access": "Tap a product for what it is."}.get(item.get("key"), "Tap a line for what it covers." if not is_guide else "Every section, and the page it starts on.")
    blocks.append(f'<div class="pd__b">{blk(n, "What is inside", "What you <em>get</em>.", "" if item.get("videos") else inside_lead)}{incl if item.get("videos") else ""}<div class="tiles">{tiles(item)}</div>{after}</div>')
    if item.get("key") == "all-access":
        n += 1
        blocks.append(f'<div class="pd__b">{blk(n, "The value", "One <em>price</em> for the set.", "")}{receipt()}</div>')
    n += 1
    specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in item["meta"])
    who = FOR.get(item.get("key"), "") if not is_guide else "For anyone preparing for investment banking interviews, " + ("whatever the stage." if "Final round" in dict(item["meta"])["Stage"] else "before the first round.")
    blocks.append(f'<div class="pd__b">{blk(n, "The details", "Who it is <em>for</em>.", who)}<dl class="specs">{specs}</dl></div>')

    if not is_guide:
        if item["key"] != BUNDLE_KEY:
            n += 1
            blocks.append(f'<div class="pd__b" id="compare">{blk(n, "Which one", "Pick the <em>right</em> size.", "Buy what your next round tests. The bundle costs less than the Playbook, the behavioral bank and the LBO model together.")}{choices(item)}</div>')
        n += 1
        blocks.append(f'<div class="pd__b">{blk(n, "Before you buy", "Your <em>questions</em>.", "")}<div class="tiles">{buy_faq(item)}</div></div>')

    grid = f"""<section class="pd" data-noreveal><div class="wrap"><div class="crumbs"><a href="/library/">Library</a> / {E(item['kind'])}</div>
<div class="pd__grid">{hero}{panel(G, item)}<div class="pd__rest">{''.join(blocks)}</div></div></div></section>"""

    # after the grid: the next step, then the rest of the shelf
    if is_guide:
        nxt = PROD_BY[item["next"]]
        after = f"""<section class="alt"><div class="wrap">{G.s_head(n + 1, "Then go <em>deeper</em>.", "When the starter feels easy, this is the next step.", "Next")}
<div class="vits vits--one">{vitrine(nxt, prod_no(nxt))}</div></div></section>"""
    else:
        fg = GUIDE_BY[item["free"]]
        after = f"""<section class="alt"><div class="wrap"><div class="two pd__free"><div>{blk(n + 1, "Free first", "Not ready? Start <em>free</em>.", "The free starter that leads into this one. Read it tonight, decide about the rest later.")}
<a class="btn" href="/go/{fg['go'][3:]}/">Get it free</a></div>
<div class="vits vits--one">{vitrine(fg, guide_no(fg))}</div></div></div></section>"""
    others = [x for x in GUIDES + PRODUCTS if x is not item]
    ix = "".join(f'<li><a href="{href(x)}"><span class="idx">{E(guide_no(x) if "key" not in x else prod_no(x))}</span><span class="t">{E(x["title"].rstrip("."))}</span>'
                 f'<span class="m">{E(price_of(x))}</span></a></li>' for x in others)
    shelf = f"""<section><div class="wrap">{G.s_head(n + 2, "The rest of the <em>shelf</em>.", "", "The library")}<ul class="ix ix--sm">{ix}</ul></div></section>"""
    import questions
    trail = [("Home", "/")] + ([("Free guides", "/free-guides/")] if is_guide else [("Library", "/library/")]) + [(item["title"].rstrip(".?"), href(item))]
    data = questions.crumbs_ld(G, trail) + ("" if is_guide or not item.get("buy") else questions.ld(product_ld(G, item)))
    return grid + after + shelf + data


def choices(item):
    """The product, its closest companion and the bundle, side by side."""
    b = PROD_BY[BUNDLE_KEY]
    cols = [item, PROD_BY[PAIR[item["key"]]], b]
    out = ""
    for p in cols:
        here = p is item
        what = "".join(f"<li>{E(t)}</li>" for t, _ in p["inside"][:4])
        more = f"<li>and {len(p['inside']) - 4} more</li>" if len(p["inside"]) > 4 else ""
        cta = '<span class="ch__here">This page</span>' if here else f'<a class="link" href="{href(p)}">See it</a>'
        out += (f'<div class="ch{" is-here" if here else ""}"><p class="ch__t">{E(p["title"].rstrip("."))}</p><p class="ch__p">{E(p["price"])}</p>'
                f'<p class="ch__f">{E(FOR[p["key"]])}</p><ul>{what}{more}</ul>{cta}</div>')
    return f'<div class="chs">{out}</div>'


def buy_faq(item):
    from content import HOW_MADE
    qs = [("When do I get it?", "Right after you pay. Payhip shows a download page and sends the same link to your email. The PDFs open in any PDF reader. Excel and Word files need Microsoft Office or a compatible app. There is no copy protection."),
          ("How is the material made?", HOW_MADE),
          ("What if it isn't for me?", f'Write to us within {GUARANTEE_DAYS} days and we refund you in full, no reason needed. The details are in the <a href="/refunds/">refund policy</a>.'),
          ("Can I read it on my phone?", "Yes. Every PDF comes twice: an A4 edition to print and a phone edition with large type."),
          ("Is it a subscription?", "No. You pay once and keep the files."),
          ("What will it do for me?", "It helps you prepare: what gets asked, how to answer it and how to check your numbers. It can't promise an interview or an offer.")]
    if item.get("videos"):
        qs[2] = ("Can I use it on my phone?", "Yes. The lessons are ordinary video files, and the workbook comes twice: an A4 edition to print and a phone edition with large type.")
        qs.insert(0, ("Who narrates the lessons?", "An AI voice. The same voice reads all twelve lessons, and every lesson has English captions, so you can also follow with the sound off."))
    return "".join(f'<details class="tile"><summary><span class="idx">{i}</span><span class="tile__t">{E(q)}</span><span class="tile__m"></span></summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs, 1))


def product_ld(G, p):
    """Product data for search engines. An offer appears only once the product can really be bought."""
    d = {"@context": "https://schema.org", "@type": "Product", "name": p["title"].rstrip("."), "description": p["blurb"], "category": p["kind"],
         "image": G.SITE + f"/og/{p['slug']}.png", "brand": {"@type": "Brand", "name": "Investment Banking Interviews"}, "url": G.SITE + href(p)}
    if p.get("buy"):
        d["offers"] = {"@type": "Offer", "price": str(money(p["price"])), "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": G.SITE + href(p)}
    return d


def blk(n, label, title, lead):
    ld = f'<p class="pd__lead">{lead}</p>' if lead else ""
    return f'<div class="pd__h"><p class="label">{E(label)}</p><h2>{title}</h2>{ld}</div>'
