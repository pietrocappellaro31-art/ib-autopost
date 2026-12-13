"""Library, free-guide and product pages (W5, 13 Dec 2026).
Every item is presented as an object in a vitrine (a drawn cover, sheet, letter set, screen or set of spines), with a
sticky panel for price and the notify form, real preview pages where they exist, expandable "what's inside" tiles,
a comparison table and the bundle's value framed by arithmetic, never by an invented saving.

Proof comes only from real data: the Playbook's production counter is read from the question files that the
Product studio task writes (products/technical-interview-playbook/questions/chNN.py), and check() fails the build
if a chapter count, a price or the bundle sum disagrees with content.py."""
import html, importlib.util, re
from pathlib import Path

from content import GUIDES, PRODUCTS

E = html.escape
ROOT = Path(__file__).parent
REPO = ROOT.parent
PV = ROOT / "static" / "img" / "pv"
PB_DIR = REPO / "products" / "technical-interview-playbook" / "questions"

GUIDE_BY = {g["slug"]: g for g in GUIDES}
PROD_BY = {p["key"]: p for p in PRODUCTS}
PAID = [p for p in PRODUCTS if p["key"] != "all-access"]

# headline per item: one word in italics (the design principle), sentence case, no em dashes
HEAD = {
    "tech-400": "Six hundred and five questions, every one <em>answered</em>.",
    "behavioral": "The fit questions that decide <em>close</em> calls.",
    "lbo": "An LBO you can rebuild from a <em>blank</em> sheet.",
    "resume": "One page, nine emails, written to be <em>answered</em>.",
    "crash-course": "Accounting to LBOs in one <em>sitting</em>.",
    "all-access": "The whole library in one <em>purchase</em>.",
}
# the object each item is drawn as, and its tone
ART = {"tech-400": ("cover", "ink", "Playbook"), "behavioral": ("cover", "paper", "behavioral"), "lbo": ("sheet", "", ""),
       "resume": ("letters", "", ""), "crash-course": ("screen", "", ""), "all-access": ("spines", "", ""),
       "dcf": ("cover", "red", "DCF"), "three-statements": ("cover", "ink", "link"), "why-ib": ("cover", "paper", "banking")}

# one line per "what's inside" item (same order as content.py). Planned contents, said as planned.
DESC = {
    "behavioral": ["Walk me through your resume, why banking, why this firm and why now: the questions that open every interview.",
                   "Working in a team, handling a disagreement and dealing with a difficult colleague, each told in four beats.",
                   "Times you led, took the initiative or changed how something was done, with a structure that keeps them short.",
                   "Failure, pressure, criticism and mistakes: how to answer honestly without talking yourself out of the room.",
                   "What to ask at the end, by interviewer, and the questions to avoid."],
    "lbo": ["Purchase price, leverage, fees and exit assumptions on one tab, with a transaction summary that reads like a deal memo.",
            "Where the money comes from and where it goes, balanced to the dollar.",
            "Revenue to free cash flow for the holding period, driven by the assumptions tab.",
            "Each tranche, mandatory repayment and a cash sweep, linked back to the cash flow.",
            "IRR and multiple of money at exit, calculated two ways so you can check them.",
            "Returns against entry and exit multiples and leverage, the tables interviewers ask you to read."],
    "resume": ["A one-page template in the US banking format, ready to fill in.",
               "How to turn jobs outside finance into bullets a banker reads: action, scale, result.",
               "Three first-contact emails: to an analyst you have never met, to an alumnus, and the follow-up when nobody replies.",
               "Short notes for after a networking call and after an interview.",
               "Three emails that ask for a referral by asking for advice first."],
    "crash-course": ["How the income statement, balance sheet and cash flow statement link, and the walk-throughs.",
                     "What each value measures, the bridge between them and which multiples go with which.",
                     "Picking peers and deals, spreading multiples and reading the range.",
                     "Free cash flow, WACC, terminal value and the walk-through answer.",
                     "Accretion and dilution, how deals are paid for and why the mix matters.",
                     "How a sponsor buys with debt and where the returns come from."],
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


# ---------- the Playbook's production counter, read from the Product studio's own files ----------
def playbook():
    p = PROD_BY["tech-400"]
    chapters = []
    for n, (title, cnt) in enumerate(p["inside"], 1):
        planned = int(cnt.split()[0])
        f = PB_DIR / f"ch{n:02d}.py"
        written, parts, samples, intro = 0, [], [], ""
        if f.exists():
            spec = importlib.util.spec_from_file_location(f"pb_ch{n:02d}", f)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            assert mod.CHAPTER["planned"] == planned, (n, mod.CHAPTER["planned"], planned)
            written, intro = len(mod.Q), mod.CHAPTER.get("intro", "")
            for q in mod.Q:
                if q["part"] not in parts:
                    parts.append(q["part"])
            seen = set()
            for q in mod.Q:  # three short prompts from different parts, in book order
                if len(q["q"]) <= 92 and q["part"] not in seen and len(samples) < 3:
                    samples.append((q["id"], q["lvl"], q["q"]))
                    seen.add(q["part"])
        assert written <= planned, (n, written, planned)
        chapters.append(dict(n=n, title=title, planned=planned, written=written, parts=parts, samples=samples, intro=intro))
    return dict(chapters=chapters, written=sum(c["written"] for c in chapters), planned=sum(c["planned"] for c in chapters),
                done=[c["n"] for c in chapters if c["written"] == c["planned"]])


def check():
    pb = playbook()
    assert pb["planned"] == 605 and "605" in PROD_BY["tech-400"]["blurb"], pb["planned"]
    for p in PAID:
        assert money(p["price"]), p["price"]
        assert p["key"] in HEAD and HEAD[p["key"]].count("<em>") == 1
        if DESC.get(p["key"]):
            assert len(DESC[p["key"]]) == len(p["inside"]), p["key"]
    b = PROD_BY["all-access"]
    assert [t for t, _ in b["inside"]] == [p["title"].rstrip(".") for p in PAID], "bundle contents must list every paid product"
    assert bundle_sum() == sum(money(p["price"]) for p in PAID) == 143
    for slug in ("dcf", "three-statements", "why-ib", "technical-interview-playbook"):
        assert previews(slug), slug
    for s in list(HEAD.values()) + list(FOR.values()) + [x for v in DESC.values() if v for x in v]:
        assert "—" not in s
    return True


def bundle_sum():
    return sum(money(p["price"]) for p in PAID)


def previews(slug):
    return sorted(int(m.group(1)) for f in PV.glob(f"{slug}-*.webp") if (m := re.fullmatch(re.escape(slug) + r"-(\d+)\.webp", f.name)))


# ---------- objects ----------
def _cover(title, kind, no, foot, tone, word):
    t = E(title.rstrip(".?"))
    t = t.replace(word, f"<em>{word}</em>", 1) if word else t
    end = "<b>?</b>" if title.endswith("?") else "<b>.</b>"
    return (f'<div class="cover cover--{tone}"><span class="cover__sheet"></span><span class="cover__sheet"></span><div class="cover__page">'
            f'<p class="cover__top"><span>{E(kind)}</span><span>{E(no)}</span></p><p class="cover__title">{t}{end}</p>'
            f'<p class="cover__foot"><span>Investment Banking <em>Interviews</em><b>.</b></span><span>{E(foot)}</span></p></div></div>')


def art(item, no):
    key = item.get("key") or item["slug"]
    kind, tone, word = ART[key]
    if kind == "cover":
        foot = dict(item["meta"])["LENGTH"] + " · PDF" if "key" not in item else ("605 questions" if key == "tech-400" else "120 questions")
        inner = _cover(item["title"], item["kind"], no, foot, tone, word)
    elif kind == "sheet":
        tabs = ["Assumptions", "Sources and uses", "Operating model", "Debt", "Returns", "Sensitivity"]
        heads = "".join(f"<i>{c.strip()}</i>" for c in " ABCDE")
        rows = ""
        widths = [(0, 0, 0, 0), (62, 0, 54, 70), (48, 66, 40, 58), (0, 0, 0, 0), (70, 52, 64, 44), (56, 40, 72, 60), (44, 68, 50, 66), (0, 0, 0, 0), (66, 58, 46, 74)]
        labels = ["Transaction summary", "Entry multiple", "Purchase price", "Sources", "Senior debt", "Sponsor equity", "Fees", "Uses", "Exit multiple"]
        for r, (lab, ws) in enumerate(zip(labels, widths), 1):
            cells = "".join(f'<i class="{"is-sel" if (r, c) == (5, 2) else ""}"><u style="width:{w}%"></u></i>' if w else "<i></i>" for c, w in enumerate(ws))
            cls = ' class="is-h"' if not any(ws) else ""
            rows += f'<span{cls}><i>{r}</i><i>{E(lab)}</i>{cells}</span>'
        tabs_h = "".join(f'<i class="{"is-on" if i == 1 else ""}">{E(t)}</i>' for i, t in enumerate(tabs))
        inner = (f'<div class="sheet"><p class="sheet__bar"><span>LBO model template</span><span>.xlsx</span></p>'
                 f'<div class="sheet__grid"><span class="is-c">{heads}</span>{rows}</div><p class="sheet__tabs">{tabs_h}</p></div>')
    elif kind == "letters":
        s = PROD_BY["resume"]["sample"]
        inner = (f'<div class="letters"><div class="letters__cv"><b></b><i>Education</i><u></u><u></u><i>Experience</i><u></u><u></u><u></u><i>Skills</i><u></u></div>'
                 f'<div class="letters__mail"><p class="letters__h"><span>New message</span><span>01 / 09</span></p>'
                 f'<p class="letters__f"><span>To</span>[First name]</p><p class="letters__f"><span>Subject</span>{E(s[0].split(": ", 1)[1])}</p>'
                 f'<p class="letters__b">{E(s[1])}</p><p class="letters__b">{E(s[2][:74])}&hellip;</p><p class="letters__send">Send</p></div></div>')
    elif kind == "screen":
        les = "".join(f'<i class="{"is-on" if i == 3 else ""}"></i>' for i in range(6))
        inner = (f'<div class="screen"><div class="screen__notes"></div><div class="screen__tv"><p class="screen__top"><span>Lesson 04 / 06</span><span>Technicals crash course</span></p>'
                 f'<p class="screen__t">DCF<b>.</b></p><span class="screen__play" aria-hidden="true"></span><p class="screen__segs">{les}</p></div></div>')
    else:  # spines: the five paid products standing together
        tones = ["ink", "paper", "white", "paper2", "night"]
        short = {"tech-400": "The Playbook", "behavioral": "Behavioral bank", "lbo": "LBO model", "resume": "Resume and emails", "crash-course": "Crash course"}
        sp = "".join(f'<span class="spine spine--{t}"><b>{E(short[p["key"]])}</b><i>{E(p["kind"])}</i></span>' for t, p in zip(tones, PAID))
        inner = f'<div class="spines">{sp}<p class="spines__band">All-access<b>.</b></p></div>'
    return f'<div class="art art--{kind}" aria-hidden="true">{inner}</div>'


def status(item):
    if "key" not in item:
        return '<span class="tag free">Free</span>'
    if item.get("buy"):
        return '<span class="tag free">Available</span>'
    return '<span class="tag soon">Coming soon</span>'


def price_of(item):
    return "Free" if "key" not in item else item["price"]


def href(item):
    return f"/guides/{item['slug']}/" if "key" not in item else f"/products/{item['slug']}/"


def vitrine(item, no):
    pages = dict(item["meta"])["LENGTH"]
    sub = f"{item['kind']} · {pages}" if "key" not in item else item["kind"]
    return (f'<a class="vit" href="{href(item)}"><div class="vit__stage">{art(item, no)}</div>'
            f'<div class="vit__meta"><span class="idx">{E(no)}</span>{status(item)}</div>'
            f'<h3>{E(item["title"])}</h3><p>{E(item["blurb"])}</p>'
            f'<div class="vit__foot"><span>{E(sub)}</span><span>{E(price_of(item))}</span></div></a>')


def guide_no(g):
    return f"No. {GUIDES.index(g) + 1:02d}"


def prod_no(p):
    return f"No. {PRODUCTS.index(p) + 4:02d}"


# ---------- library and free guides ----------
def compare_table():
    head = ["Product", "What it is", "Size", "Best for", "Region", "Price", "Status"]
    rows = ""
    for p in PRODUCTS:
        m = dict(p["meta"])
        st = "Coming soon" if not p.get("buy") else "Available"
        cells = [(f'<a href="{href(p)}">{E(p["title"].rstrip("."))}</a>', "Product"), (E(p["kind"]), "What it is"), (E(m["LENGTH"]), "Size"),
                 (E(m["STAGE"]), "Best for"), (E(p["region"]), "Region"), (f'<b>{E(p["price"])}</b>', "Price"), (E(st), "Status")]
        rows += "<tr>" + "".join(f'<td data-l="{l}">{c}</td>' for c, l in cells) + "</tr>"
    th = "".join(f"<th>{h}</th>" for h in head)
    return f'<div class="cmp"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'


def receipt():
    rows = "".join(f'<li><span class="idx">[{i:02d}]</span><a href="{href(p)}">{E(p["title"].rstrip("."))}</a><span>{E(p["price"])}</span></li>' for i, p in enumerate(PAID, 1))
    return (f'<div class="rcpt"><p class="rcpt__top"><span>The paid library</span><span>Planned prices</span></p><ul>{rows}</ul>'
            f'<p class="rcpt__sum"><span>Bought one by one</span><b>${bundle_sum()}</b></p>'
            f'<p class="rcpt__b"><span>All-access bundle</span><b>Less than ${bundle_sum()}</b></p>'
            f'<p class="fine">The bundle price is set at launch and will be lower than the five bought separately. Prices are planned and may change.</p></div>')


def library_body(G):
    pb = playbook()
    free = "".join(vitrine(g, guide_no(g)) for g in GUIDES)
    paid = "".join(vitrine(p, prod_no(p)) for p in PRODUCTS)
    stats = (f'<div class="stats lib2__stats"><div class="stat"><span class="num" data-count="{len(GUIDES)}">{len(GUIDES)}</span><p class="label">Free starters, yours today</p></div>'
             f'<div class="stat"><span class="num" data-count="{len(PRODUCTS)}">{len(PRODUCTS)}</span><p class="label">Paid tools, coming soon</p></div>'
             f'<div class="stat"><span class="num" data-count="{pb["written"]}">{pb["written"]}</span><p class="label">Playbook questions written so far, of {pb["planned"]}</p></div></div>')
    hero = f"""<section class="lib2" data-noreveal><div class="wrap"><p class="label lib2__top"><span>[00] The library</span><span>{len(GUIDES) + len(PRODUCTS)} objects</span></p>
<h1 data-split>Everything for the interview, on one <em>shelf</em><span class="dot">.</span></h1>
<div class="lib2__lead"><p class="lead">Three free starters for an email address. Six paid tools in the making. None is on sale yet, and the weekly email hears first.</p>
<div class="actions"><a class="btn" href="{G.CTA_HREF}">{G.CTA_LABEL}</a><a class="link" href="#compare">Compare them all</a></div></div>{stats}</div></section>"""
    s1 = f"""<section class="alt"><div class="wrap">{G.s_head(1, "Free, for an <em>email</em>.", "Short starters on one topic each. Confirm your address and the PDF is yours.", "Free starters")}
<div class="vits">{free}</div></div></section>"""
    s2 = f"""<section><div class="wrap">{G.s_head(2, "The <em>collection</em>.", "Question banks, a model, templates and a course. Contents and prices are planned and may change before launch.", "Paid, coming soon")}
<div class="vits">{paid}</div></div></section>"""
    s3 = f"""<section class="alt" id="compare"><div class="wrap">{G.s_head(3, "Side by <em>side</em>.", "What each one is, how big it is and the stage it is built for.", "Compare")}
{compare_table()}</div></section>"""
    b = PROD_BY["all-access"]
    s4 = f"""<section class="s--paper2"><div class="wrap">{G.s_head(4, "Or all of it at <em>once</em>.", "", "The bundle")}
<div class="two bnd"><div class="bnd__obj">{art(b, prod_no(b))}</div><div>{receipt()}<div class="actions" style="margin-top:28px"><a class="btn ghost" href="{href(b)}">About the bundle</a></div></div></div></div></section>"""
    return hero + s1 + s2 + s3 + s4 + G.cta_band()


def free_guides_body(G):
    free = "".join(vitrine(g, guide_no(g)) for g in GUIDES)
    return f"""<section class="lib2" data-noreveal><div class="wrap"><p class="label lib2__top"><span>[00] Free guides</span><span>{len(GUIDES)} starters</span></p>
<h1 data-split>Three starters, <em>free</em><span class="dot">.</span></h1>
<div class="lib2__lead"><p class="lead">Short PDFs on the three questions that open most interviews. Free for an email address; confirm it and the guide is yours.</p>
<div class="actions"><a class="link" href="/library/">The whole library</a></div></div></div></section>
<section class="alt"><div class="wrap"><div class="vits">{free}</div></div></section>{G.cta_band()}"""


# ---------- the product page ----------
def gallery(slug, title):
    ns = previews(slug)
    label = "Free sample, page" if slug == "technical-interview-playbook" else "Preview, page"
    items = "".join(f'<a class="gal__i" href="/img/pv/{slug}-{n}-l.webp" data-lb><img src="/img/pv/{slug}-{n}.webp" width="480" height="680" loading="lazy" decoding="async" '
                    f'alt="{E(title)}: {label.lower()} {n} of {len(ns)}"><span class="idx">{n:02d}</span></a>' for n in ns)
    return (f'<div class="gal" data-gal><div class="gal__track">{items}</div><div class="gal__nav"><span class="counter"><b data-gal-n>01</b> / {len(ns):02d}</span>'
            f'<span class="gal__btns"><button type="button" data-gal-prev aria-label="Previous page">&larr;</button><button type="button" data-gal-next aria-label="Next page">&rarr;</button></span></div>'
            f'<p class="fine">Tap a page to read it full size.</p></div>')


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
            state = "Written and checked" if c["written"] == c["planned"] else ("In writing" if c["written"] else "Planned")
            body = f'<p>{E(c["intro"])}</p>' if c["intro"] else ""
            if c["parts"]:
                body += '<p class="tile__k">Parts</p><p class="tile__parts">' + " · ".join(E(x) for x in c["parts"]) + "</p>"
            if c["samples"]:
                body += '<p class="tile__k">From the chapter</p><ul class="tile__qs">' + "".join(
                    f'<li><span class="idx">{E(i)}</span><span>{E(q)}</span><span class="tile__lvl">{E(l.title())}</span></li>' for i, l, q in c["samples"]) + "</ul>"
            body += f'<p class="tile__bar"><span style="--p:{c["written"] / c["planned"]:.3f}"></span></p><p class="tile__st">{state}: {c["written"]} of {c["planned"]} questions</p>'
            out += f'<details class="tile"{" open" if c["n"] == 1 else ""}><summary><span class="idx">[{c["n"]:02d}]</span><span class="tile__t">{E(c["title"])}</span><span class="tile__m">{c["planned"]} questions</span></summary>{body}</details>'
        return out
    if key == "all-access":
        for i, p in enumerate(PAID, 1):
            body = f'<p>{E(p["blurb"])}</p><p class="tile__st">{E(p["kind"])} · {E(p["fmt"])} · planned price {E(p["price"])}</p><p><a class="link" href="{href(p)}">See {E(p["title"].rstrip("."))}</a></p>'
            out += f'<details class="tile"{" open" if i == 1 else ""}><summary><span class="idx">[{i:02d}]</span><span class="tile__t">{E(p["title"].rstrip("."))}</span><span class="tile__m">{E(p["price"])}</span></summary>{body}</details>'
        return out
    descs = DESC.get(key) if key else None
    for i, (a, b) in enumerate(item["inside"], 1):
        body = f"<p>{E(descs[i - 1])}</p>" if descs else ""
        if not descs:  # free guide: the page it sits on
            body = f'<p class="tile__st">{E(b)} of the PDF</p>'
            out += f'<div class="tile tile--flat"><span class="idx">[{i:02d}]</span><span class="tile__t">{E(a)}</span><span class="tile__m">{E(b)}</span></div>'
            continue
        out += f'<details class="tile"{" open" if i == 1 else ""}><summary><span class="idx">[{i:02d}]</span><span class="tile__t">{E(a)}</span><span class="tile__m">{E(b)}</span></summary>{body}</details>'
    return out


def panel(G, item):
    is_guide = "key" not in item
    if is_guide:
        pages = dict(item["meta"])["LENGTH"]
        label = G.CTA_LABEL if item["form"] == "dcf" else "Send me the guide"
        form = G.kit_form(item["form"], label, "Your email also joins our weekly interview-prep email. We never sell it.")
        assure = ["Free, no card", "Confirm by email, then download", "Unsubscribe any time"]
        price = f'<p class="pd__price"><span class="num">Free</span><span class="label">{E(pages)} · PDF</span></p>'
        state = ""
        extra = f'<p class="pd__alt"><a class="link" href="/go/{item["go"][3:]}/">The one-page version</a></p>'
    else:
        note = ("You'll get one email when it's out, plus our weekly interview-prep email. Unsubscribe any time." if item["form"] == "crash"
                else "You'll get our weekly interview-prep email, which announces every launch. Unsubscribe any time.")
        if item.get("buy"):
            form = f'<p><a class="btn" href="{E(item["buy"])}">Buy now · {E(item["price"])}</a></p><p class="fine">Secure checkout through Payhip. Instant download.</p>'
            assure = ["Secure checkout", "Instant download", "Refund policy"]
        else:
            form = G.kit_form(item["form"], "Tell me when it's out", note)
            assure = ["No payment today", "One email at launch", "Unsubscribe any time"]
        lab = "Planned price" if money(item["price"]) else f"Less than ${bundle_sum()} for all five"
        price = f'<p class="pd__price"><span class="num">{E(item["price"].replace("Price at launch", "At launch"))}</span><span class="label">{lab}</span></p>'
        if item["key"] == "tech-400":
            pb = playbook()
            done = pb["done"]
            ch = f"Chapters {done[0]} to {done[-1]}" if len(done) > 1 else (f"Chapter {done[0]}" if done else "")
            state = (f'<div class="pd__prod"><p class="label"><span>In production</span><span>{pb["written"]} / {pb["planned"]}</span></p>'
                     f'<p class="tile__bar"><span style="--p:{pb["written"] / pb["planned"]:.3f}"></span></p>'
                     f'<p class="fine">{pb["written"]} of {pb["planned"]} questions written, every number checked by a script.{" " + ch + " complete." if ch else ""}</p></div>')
        else:
            state = '<p class="fine pd__plan">Planned. Contents and price may change before launch.</p>'
        extra = ""
        if item.get("free_sample"):
            extra = f'<p class="pd__alt"><a class="link" href="{E(item["free_sample"])}" download>Free sample, 10 questions (PDF)</a></p>'
    assure_h = "".join(f"<li>{E(x)}</li>" for x in assure)
    return (f'<aside class="pd__panel" id="notify" aria-label="Price and sign-up"><div class="pd__card"><p class="pd__st">{status(item)}<span class="idx">{E(item["kind"])}</span></p>'
            f'<p class="pd__name">{E(item["title"])}</p>{price}{state}{form}<ul class="assure">{assure_h}</ul>{extra}</div></aside>')


def sticky_bar(item):
    if "key" not in item:
        top, cta = f"Free · {dict(item['meta'])['LENGTH']}", "Get it free"
    else:
        top, cta = f"{item['price']} · {'Available' if item.get('buy') else 'Coming soon'}", ("Buy now" if item.get("buy") else "Notify me")
    return (f'<div class="sticky"><span><b>{E(top)}</b>{E(item["title"].rstrip(".?"))}</span>'
            f'<a class="btn btn--plain" href="#notify">{E(cta)}</a></div>')


def item_body(G, item):
    is_guide = "key" not in item
    no = guide_no(item) if is_guide else prod_no(item)
    slug = item["slug"]
    h = item["headline"] if is_guide else HEAD[item["key"]]
    head_bar = f'<p class="label pd__top"><span>{E(no)}</span><span>{E(item["tag"])}</span></p>'
    hero = (f'<div class="pd__hero">{head_bar}<h1 data-split>{h.rstrip(".")}<span class="dot">.</span></h1><p class="lead">{E(item["blurb"])}</p>'
            f'<div class="pd__stage">{art(item, no)}</div></div>')

    # [01] preview
    if previews(slug):
        pv = gallery(slug, item["title"].rstrip(".?"))
        pv_lead = "Real pages from the free sample." if slug == "technical-interview-playbook" else "Real pages from the guide."
    elif item.get("sample_q"):
        pv, pv_lead = text_page(item), "A sample answer, as it is planned to read."
    else:
        pv, pv_lead = "", ""
    blocks, n = [], 0
    if pv:
        n += 1
        blocks.append(f'<div class="pd__b">{blk(n, "Preview", "Look <em>inside</em>.", pv_lead)}{pv}</div>')
    n += 1
    inside_lead = {"tech-400": "Ten chapters. Tap one for its parts, a few of its questions and how far the writing has got.",
                   "all-access": "Five products. Tap one for what it is."}.get(item.get("key"), "Tap a line for what it covers." if not is_guide else "Every section, and the page it starts on.")
    blocks.append(f'<div class="pd__b">{blk(n, "What is inside", "What you <em>get</em>.", inside_lead)}<div class="tiles">{tiles(item)}</div></div>')
    if item.get("key") == "all-access":
        n += 1
        blocks.append(f'<div class="pd__b">{blk(n, "The value", "Five tools, one <em>price</em>.", "")}{receipt()}</div>')
    n += 1
    specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in item["meta"])
    who = FOR.get(item.get("key"), "") if not is_guide else "For anyone preparing for investment banking interviews, " + ("whatever the stage." if "Final round" in dict(item["meta"])["STAGE"] else "before the first round.")
    blocks.append(f'<div class="pd__b">{blk(n, "The details", "Who it is <em>for</em>.", who)}<dl class="specs">{specs}</dl></div>')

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
    return grid + after + shelf + G.cta_band()


def blk(n, label, title, lead):
    ld = f'<p class="pd__lead">{lead}</p>' if lead else ""
    return f'<div class="pd__h"><p class="pd__bar"><span class="idx">[{n:02d}]</span><span class="idx">{E(label)}</span></p><h2>{title}</h2>{ld}</div>'
