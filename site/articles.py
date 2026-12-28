"""Articles (W12a): /guides/articles/ and one page per content/articles/*.md, written by the "Article writer" task.
check() runs every article's own check script first, so a figure that no longer adds up stops the build.
The Markdown converter below covers what the articles use (headings, paragraphs, lists, checklists, tables, bold,
italics, code and links) and nothing else; anything it does not know fails check() instead of printing raw."""
import html
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import figs
import photos
import questions as Q

E = html.escape
REPO = Path(__file__).resolve().parent.parent
ADIR = REPO / "content" / "articles"
WPM = 220  # silent reading pace for "N minute read"
CATS = {"interview questions": "Interviews", "interview process": "Interviews", "networking": "Networking", "fit": "Fit",
        "bank types": "Banks", "cities": "Cities", "accounting": "Accounting", "valuation": "Valuation", "ma": "M&A", "lbo": "LBO"}
# reading order on the index: the map first, then technicals from the ground up, then the people side
ORDER = ["investment-banking-interview-questions", "three-financial-statements", "enterprise-value-vs-equity-value", "walk-me-through-a-dcf",
         "accretion-dilution", "paper-lbo", "why-investment-banking", "investment-banking-networking-emails", "investment-banking-superday",
         "bulge-bracket-vs-boutique-banks", "bulge-bracket-interviews", "elite-boutique-interviews", "middle-market-investment-banking-interviews",
         "london-vs-new-york-investment-banking", "investment-banking-in-new-york", "investment-banking-in-london", "investment-banking-paris-frankfurt-milan", "investment-banking-hong-kong-singapore"]
# the paid tool that goes further than each article
NEXT = {"fit": "behavioral", "networking": "resume", "lbo": "lbo", "interview process": "behavioral", "cities": "resume"}
PLACES = ("bank types", "cities")  # these live on the hub /banks-and-cities/ (hub_body), each with a photo
_cache = {}


def href(slug):
    return f"/guides/articles/{slug}/"


def inline(t):
    t = E(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    def link(m):
        u = m.group(2)
        ext = "" if u.startswith("/") else ' rel="noopener"'
        return f'<a href="{E(u)}"{ext}>{m.group(1)}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|&\w+;", "", t.lower())).strip("-")


def blocks(md):
    """Markdown text to HTML."""
    out, lines, i = [], md.strip("\n").split("\n"), 0
    item = re.compile(r"^(\d+\.|[-*])\s+(.*)")
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:])}</h3>")
            i += 1
        elif ln.startswith("{{figure: "):  # one drawing, in the format of site/figs.py
            out.append(figs.render(json.loads(ln[10:-2])))
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            th = "".join(f'<th scope="col">{inline(c)}</th>' if c else '<th scope="col"><span class="vh">What</span></th>' for c in head)
            wide, name = " ar__tbl--w" if len(head) > 4 else "", f"Table {sum('ar__tbl' in x for x in out) + 1}: {E(head[0] or head[1])}"
            tr = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="ar__tbl{wide}" tabindex="0" role="region" aria-label="{name}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
        elif item.match(ln):
            tag = "ol" if ln[0].isdigit() else "ul"
            items = []
            while i < len(lines):
                m = item.match(lines[i])
                if m:
                    items.append(m.group(2))
                elif lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                elif not lines[i].strip() and i + 1 < len(lines) and item.match(lines[i + 1]) and (lines[i + 1][0].isdigit()) == (tag == "ol"):
                    pass
                else:
                    break
                i += 1
            chk = all(re.match(r"\[[ x]\] ", x) for x in items)
            lis = "".join(f"<li>{inline(re.sub(r'^\[[ x]\] ', '', x))}</li>" for x in items)
            out.append(f'<{tag}{" class=ar__check" if chk else ""}>{lis}</{tag}>')
        elif ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i][1:].strip())
                i += 1
            out.append("<blockquote>" + "".join(f"<p>{inline(x)}</p>" for x in "\n".join(q).replace("\n\n", "\0").replace("\n", " ").split("\0")) + "</blockquote>")
        else:
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|\{\{|\d+\.\s|[-*]\s)", lines[i]):
                p.append(lines[i].strip())
                i += 1
            assert p, f"unknown Markdown: {ln[:80]}"
            out.append(f"<p>{inline(' '.join(p))}</p>")
    return "".join(out)


def load():
    if _cache:
        return _cache["a"]
    arts = {}
    for f in sorted(ADIR.glob("[a-z]*.md")):
        _, fm, body = f.read_text().split("---\n", 2)
        meta = {k.strip(): v.strip().strip("'\"") for k, v in (x.split(":", 1) for x in fm.strip().splitlines())}
        assert meta["slug"] == f.stem and meta["guide"] in ("dcf", "statements", "why"), f.name
        h1, rest = re.match(r"\s*# (.+?)\n(.*)", body, re.S).groups()
        parts = re.split(r"^## (.+)$", rest, flags=re.M)
        secs = [(h.strip(), t) for h, t in zip(parts[1::2], parts[2::2])]
        lead = parts[0].strip()
        m = re.match(r"\*\*Short answer:\*\*\s*(.+?)(?:\n\n|\Z)", lead, re.S)
        assert m, f"{f.name}: no short answer"
        short = " ".join(m.group(1).split())
        meta.update(h1=h1.strip(), short=short[0].upper() + short[1:], intro=lead[m.end():], secs=secs, words=len(body.split()), updated=date.fromisoformat(meta["updated"]))
        arts[meta["slug"]] = meta
    order = [s for s in ORDER if s in arts] + [s for s in arts if s not in ORDER]
    _cache["a"] = [arts[s] for s in order]
    return _cache["a"]


def check():
    arts = load()
    def run(a):
        r = subprocess.run([sys.executable, a["checked_by"]], cwd=REPO, capture_output=True, text=True)
        assert r.returncode == 0, f"{a['checked_by']} failed:\n{r.stdout}{r.stderr}"
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, arts))
    for a in arts:
        assert "\u2014" not in a["h1"] + a["short"] + a["title"], a["slug"]
        assert a["category"] in CATS, a["category"]
        page = article_text(a)
        assert not re.search(r"\]\(|\*\*|^#|\n\|", page), f"{a['slug']}: Markdown left in the page"
    return len(arts)


def article_text(a):
    return blocks(a["intro"]) + "".join(f"<h2>{inline(h)}</h2>{blocks(t)}" for h, t in a["secs"])


def mins(a):
    return max(1, round(a["words"] / WPM))


def day(d):
    return f"{d.day} {d:%B %Y}"


def faqs(text):
    """The **Question?** then answer pairs of an FAQ section."""
    return [(q.strip(), re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", " ".join(a.split())).replace("**", ""))
            for q, a in re.findall(r"^\*\*(.+?\?)\*\*\s*\n(.+?)(?=\n\s*\n|\Z)", text, re.S | re.M)]


def body(G, a):
    import products
    up, upt = ("/banks-and-cities/", "Banks and cities") if a["category"] in PLACES else ("/guides/articles/", "Articles")
    top = (f'<div class="crumbs"><a href="{up}">{upt}</a> / {E(CATS[a["category"]])}</div>'
           f'<p class="label qp__top"><span>{E(CATS[a["category"]])}</span><span>{mins(a)} minute read</span></p><h1 data-split>{Q.end_dot(a["h1"])}</h1>')
    answer = (f'<div class="qp__ans" id="answer"><div class="qp__ansbar"><p class="label">The short answer</p><p class="label qp__secs">Updated {day(a["updated"])}</p></div>'
              f'<div class="qp__say"><p>{inline(a["short"])}</p></div></div>')
    toc, secs, ld_faq = [("answer", "The short answer")], "", []
    for h, t in a["secs"]:
        sid = slugify(h)
        pairs = faqs(t) if re.match(r"(FAQ|Frequently|Common questions|Questions)", h) else []
        ld_faq += pairs
        if h != "Sources":
            toc.append((sid, h))
        secs += f'<section class="ar__s{" ar__src" if h == "Sources" else ""}" id="{sid}"><h2>{inline(h)}</h2>{blocks(t)}</section>'
    toc_html = ('<nav class="qp__toc" aria-label="On this page"><p class="label">On this page</p><ol>' +
                "".join(f'<li><a href="#{i}" data-toc="{i}">{E(t)}</a></li>' for i, t in toc) + "</ol></nav>")
    key = NEXT.get(a["category"], "tech-400")
    ch = {"accounting": 1, "valuation": 3, "ma": 4}.get(a["category"], 0)
    offer = f'<div class="qp__b">{products.offer_card(key, ch)}</div>'
    if a["category"] in ("valuation", "ma", "lbo"):
        offer += '<p class="fine">Months to go and want to learn modeling properly? See the <a href="/recommended/">courses we would consider</a>, and who should skip them.</p>'
    ph = a.get("photo")
    if ph:
        ps = ph.split(", ")
        intro_pic = f'<div class="ar__ph ar__ph--{len(ps)}">{"".join(photos.pic(n) for n in ps)}</div>'
        if any(n in photos.NAMED for n in ps):
            intro_pic += f'<p class="fine ar__phn">{E(photos.PICTURED)}</p>'
    else:
        intro_pic = ""
    arts = [x for x in load() if (x["category"] in PLACES) == (a["category"] in PLACES)]
    i = arts.index(a)
    more = "".join(f'<li><a href="{href(x["slug"])}"><span class="idx">{k}</span><span class="t">{E(x["h1"])}</span><span class="m"><span>{mins(x)} min</span></span></a></li>'
                   for k, x in enumerate((arts[i + 1:] + arts[:i])[:4], 1))
    grid = (f'<section class="qp" data-noreveal><div class="wrap"><div class="qp__grid"><div class="qp__head">{top}{answer}</div>'
            f'<aside class="qp__panel" aria-label="Free guide">{Q.guide_card(G, a["guide"], toc_html)}</aside>'
            f'<div class="qp__rest"><article class="ar">{intro_pic}{blocks(a["intro"])}{secs}</article>{offer}'
            f'<div class="qp__b">{Q.bar(1, "More articles")}<h2>Read <em>next</em>.</h2><ul class="qx qx--sm">{more}</ul></div></div></div></div></section>')
    ld = Q.ld({"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"], "dateModified": a["updated"].isoformat(),
               "mainEntityOfPage": G.SITE + href(a["slug"]), "image": f"{G.SITE}/og/{a['slug']}.png",
               "author": {"@type": "Organization", "name": "Investment Banking Interviews", "url": G.SITE + "/"},
               "publisher": {"@type": "Organization", "name": "Investment Banking Interviews", "url": G.SITE + "/"}})
    if ld_faq:
        ld += Q.ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in ld_faq]})
    return grid + Q.band(G, a["guide"]) + ld + Q.crumbs_ld(G, [("Home", "/"), (upt, up), (a["h1"], href(a["slug"]))])


def index_body(G):
    arts = [a for a in load() if a["category"] not in PLACES]
    f = arts[0]
    rows = "".join(f'<a class="arx" href="{href(a["slug"])}"><span class="idx">{i}</span><span class="arx__b"><span class="label">{E(CATS[a["category"]])} · {mins(a)} min</span>'
                   f'<span class="arx__t">{E(a["h1"])}</span><span class="arx__d">{E(a["description"])}</span></span></a>' for i, a in enumerate(arts[1:], 2))
    hero = (f'<section class="qc"><div class="wrap"><p class="label qp__top"><span>Articles</span><span>{len(arts)} long reads, free</span></p><div class="qc__grid"><div>'
            f'<h1 data-split>The long <em>answers</em><span class="dot">.</span></h1><p class="lead">One topic at a time, with the numbers worked in full and the sources named. Every figure is checked by a script before the page is published.</p></div>'
            f'<div><a class="qc__feat" href="{href(f["slug"])}"><p class="label"><span>Start here</span><span>{mins(f)} minute read</span></p><p class="qc__fq">{Q.end_dot(f["h1"])}</p>'
            f'<p class="qc__fa">{E(f["description"])}</p><span class="link">Read the article</span></a></div></div></div></section>')
    lst = f'<section class="alt"><div class="wrap">{G.s_head(1, "From the ground <em>up</em>.", "Technicals first, then your story, your emails and the final round.", "Every article")}<div class="arxs">{rows}</div></div></section>'
    ld = Q.ld({"@context": "https://schema.org", "@type": "ItemList", "name": "Articles", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": G.SITE + href(a["slug"]), "name": a["h1"]} for i, a in enumerate(arts, 1)]})
    lst += f'<section><div class="wrap">{G.s_head(2, "By bank and by <em>city</em>.", "Big banks or boutiques, London or New York: how hiring differs and what to prepare.", "Where to apply")}{places("/banks-and-cities/")}</div></section>'
    return hero + lst + Q.band(G, "dcf", 2) + ld + Q.crumbs_ld(G, [("Home", "/"), ("Articles", "/guides/articles/")])


TILE = {  # hub and home tiles: a short name and what the guide answers
    "bulge-bracket-vs-boutique-banks": ("Big bank or boutique?", "Three kinds of bank, and which one fits you"),
    "bulge-bracket-interviews": ("Big banks", "The market questions people forget"),
    "elite-boutique-interviews": ("Elite boutiques", "Mergers, one level deeper"),
    "middle-market-investment-banking-interviews": ("Middle market", "Founders, funds and smaller deals"),
    "london-vs-new-york-investment-banking": ("London or New York?", "Dates, visas and interviews side by side"),
    "investment-banking-in-new-york": ("New York", "Why the job is won 18 months early"),
    "investment-banking-in-london": ("London", "Four doors, and when each one opens"),
    "investment-banking-paris-frankfurt-milan": ("Paris, Frankfurt, Milan", "Off-cycle jobs and the language you need"),
    "investment-banking-hong-kong-singapore": ("Hong Kong, Singapore", "Two cities, two very different jobs")}
HOME = ("bulge-bracket-vs-boutique-banks", "london-vs-new-york-investment-banking", "investment-banking-in-new-york", "investment-banking-in-london")


def tiles(slugs, cls=""):
    """Photo tiles. Pictures with a firm's name need photos.PICTURED on the same page, and no price beside them."""
    by = {a["slug"]: a for a in load()}
    out = ""
    for s in slugs:
        t, d = TILE[s]
        out += f'<li><a class="pt-l" href="{href(s)}">{photos.pic(by[s]["photo"].split(", ")[0], False)}<span class="pt-l__b"><b>{E(t)}</b><span>{E(d)}</span></span></a></li>'
    named = any(by[s]["photo"].split(", ")[0] in photos.NAMED for s in slugs)
    return f'<ul class="pts {cls}">{out}</ul>' + (f'<p class="fine pts__n">{E(photos.PICTURED)}</p>' if named else "")


def places(more=""):
    return tiles(HOME, "pts--4") + (f'<div class="actions"><a class="link" href="{more}">All nine guides</a></div>' if more else "")


def hub_body(G):
    """/banks-and-cities/: the nine guides, by kind of bank and by city."""
    arts = load()
    banks, cities = ([a["slug"] for a in arts if a["category"] == k] for k in PLACES)
    assert len(banks) == 4 and len(cities) == 5 and set(banks + cities) == set(TILE), (banks, cities)
    hero = (f'<section class="phb s--night" data-noreveal>{photos.back("earth", "phb__i--earth")}<div class="wrap"><p class="label">Banks and cities · Free to read</p>'
            f'<h1 data-split>Where do you want to <em>work</em><span class="dot">?</span></h1><p class="lead">A big bank in New York and a boutique in Paris ask similar questions. They hire at different times, in different ways. Nine guides, with dates from the banks\' own pages.</p></div></section>')
    s1 = f'<section class="alt"><div class="wrap">{G.s_head(1, "Which kind of <em>bank</em>?", "What each one sells, and what that means for your interview.", "By bank")}{tiles(banks, "pts--4")}</div></section>'
    s2 = f'<section><div class="wrap">{G.s_head(2, "Which <em>city</em>?", "When to apply, how the final round works and what to know about visas and languages.", "By city")}{tiles(cities, "pts--5")}</div></section>'
    nx = (f'<section class="alt"><div class="wrap">{G.s_head(3, "Then the <em>dates</em> and the questions.", "", "Next")}<ul class="ix ix--sm">'
          + "".join(f'<li><a href="{h}"><span class="idx">{i}</span><span class="t">{E(t)}</span><span class="m"><span>{E(m)}</span></span></a></li>' for i, (h, t, m) in enumerate(
              [("/calendar/", "Application dates from the banks", "Calendar"), ("/practice/", "Practice the questions as flashcards", "10 cards a round"), ("/who-does-what/", "Who does what in a deal", "5 minutes")], 1)) + "</ul></div></section>")
    ld = Q.ld({"@context": "https://schema.org", "@type": "ItemList", "name": "Investment banking guides by bank type and city", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": G.SITE + href(s), "name": TILE[s][0]} for i, s in enumerate(banks + cities, 1)]})
    return hero + s1 + s2 + nx + Q.band(G, "why", 4) + ld + Q.crumbs_ld(G, [("Home", "/"), ("Banks and cities", "/banks-and-cities/")])


def build(G):
    G.page("/banks-and-cities/", "Investment banking interviews by bank and city", hub_body(G),
           "Big banks or boutiques, London or New York: nine free guides to how investment banks hire, when to apply and what each one asks.", css="bank.css pages.css", og="banks-and-cities")
    G.page("/guides/articles/", "Investment banking interview articles", index_body(G),
           "Long, worked guides to investment banking interviews: the three statements, enterprise value, DCF, mergers, LBOs, fit and networking.", css="bank.css pages.css", og="articles")
    for a in load():
        G.page(href(a["slug"]), a["title"], body(G, a), a["description"], sticky_html=Q.sticky(G, a["guide"]), css="bank.css pages.css move.css", js="move.js", progress=True, og=a["slug"], og_type="article")
    return ["/guides/articles/", "/banks-and-cities/"] + [href(a["slug"]) for a in load()]
