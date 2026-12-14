"""Question bank (W6, 13 Dec 2026): /questions/, one page per topic and one page per question.
Content is data written by the "Question bank writer" task in content/questions/*.json, with the index and topic copy
in content/questions/_meta/index.json. check() runs the writer's validator and every check script before a page is
written, so a figure that no longer checks out stops the build. Counts on the pages are computed here, never typed."""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

E = html.escape
REPO = Path(__file__).resolve().parent.parent
QDIR = REPO / "content" / "questions"
META_F = QDIR / "_meta" / "index.json"
WPM = 150  # speaking pace used for the "about N seconds out loud" estimate
EM = {"dcf": "clean", "statements": "without", "why": "first"}  # the one italic word in each guide's closing headline
_cache = {}


def load():
    if not _cache:
        qs = {}
        for f in sorted(QDIR.glob("*.json")):
            q = json.loads(f.read_text())
            qs[q["slug"]] = q
        meta = json.loads(META_F.read_text()) if META_F.exists() else None
        if meta is None:  # the writer has not produced index copy yet: one plain group per category, in file order
            cats = sorted({q["category"] for q in qs.values()})
            meta = {"page": {"path": "/questions/", "seo_title": "Investment Banking Interview Questions", "meta_description": "Investment banking interview questions with answers.",
                             "eyebrow": "Question bank", "h1": "Interview questions, answered.", "h1_emphasis": "answered", "intro": [], "how_to_use": {"heading": "", "steps": []},
                             "start_here": [], "notes": [], "closing": {"heading": "", "line": "", "guide": "dcf"}},
                    "categories": [{"key": c, "name": c.upper(), "anchor": c, "heading": c.upper(), "intro": [], "guide": "dcf", "start_here": "",
                                    "order": [s for s, q in qs.items() if q["category"] == c], "seo_title": c, "meta_description": c} for c in cats],
                    "guides": {}}
        # a question the index does not list yet still gets a page: append it to its category
        listed = {s for c in meta["categories"] for s in c["order"]}
        for s, q in qs.items():
            if s not in listed:
                next(c for c in meta["categories"] if c["key"] == q["category"])["order"].append(s)
        cat_of = {s: c for c in meta["categories"] for s in c["order"] if s in qs}
        for c in meta["categories"]:
            c["order"] = [s for s in c["order"] if s in qs]
        _cache.update(qs=qs, meta=meta, cat_of=cat_of)
    return _cache


def check():
    """Fail the build unless the writer's validator and every check script run clean and the routes are sound."""
    d = load()
    r = subprocess.run([sys.executable, str(QDIR / "checks" / "_validate.py")], cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, "question validator failed:\n" + r.stdout + r.stderr
    scripts = sorted({q["checked_by"] for q in d["qs"].values() if q.get("checked_by")})
    for s in scripts:
        r = subprocess.run([sys.executable, s], cwd=REPO, capture_output=True, text=True)
        assert r.returncode == 0, f"check script failed: {s}\n{r.stdout}{r.stderr}"
    anchors = [c["anchor"] for c in d["meta"]["categories"]]
    assert len(set(anchors)) == len(anchors) and not set(anchors) & set(d["qs"]), anchors
    for q in d["qs"].values():
        assert q["guide"] in ("dcf", "statements", "why"), q["slug"]
        for s in q["related"]:
            assert s in d["qs"], (q["slug"], s)
        blob = json.dumps(q, ensure_ascii=False)
        assert "—" not in blob, q["slug"] + " has an em dash"
    assert sum(len(c["order"]) for c in d["meta"]["categories"]) == len(d["qs"])
    return dict(pages=len(d["qs"]), scripts=len(scripts))


# ---------- helpers ----------
def href(slug):
    return f"/questions/{slug}/"


def cat_href(c):
    return f"/questions/{c['anchor']}/"


def cats():
    return [c for c in load()["meta"]["categories"] if c["order"]]


def stats():
    d = load()
    qs = d["qs"].values()
    return dict(questions=len(d["qs"]), topics=len(cats()), worked=sum(1 for q in qs if q.get("worked_example")),
                checked=sum(1 for q in qs if q.get("checked_by")), follow=sum(len(q["follow_ups"]) for q in qs))


def guide_of(G, key):
    return next(g for g in G.GUIDES if g["form"] == key)


def secs(text):
    n = len(text.split())
    return max(10, int(round(n / WPM * 60 / 5.0)) * 5)


def end_dot(text):
    """Escape a question and colour its closing mark: the red full stop of the design system."""
    t = E(text.strip())
    if t and t[-1] in ".?":
        return t[:-1] + f'<span class="dot">{t[-1]}</span>'
    return t + '<span class="dot">.</span>'


def em_last(text):
    words = E(text.rstrip(".")).split(" ")
    return " ".join(words[:-1] + [f"<em>{words[-1]}</em>"]) if len(words) > 1 else words[0]


def em_word(text, word):
    t = E(text.rstrip("."))
    return t.replace(word, f"<em>{word}</em>", 1) if word and word in t else t


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def crumbs_ld(G, trail):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList",
               "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": G.SITE + h} for i, (n, h) in enumerate(trail, 1)]})


def bar(n, label):
    return f'<p class="qb__bar"><span class="idx">[{n:02d}]</span><span class="idx">{E(label)}</span></p>'


def cover(G, key):
    g = guide_of(G, key)
    no = f"No. {G.GUIDES.index(g) + 1:02d}"
    tone, word = {"dcf": ("red", "DCF"), "statements": ("ink", "link"), "why": ("paper", "banking")}[key]
    import products
    return products._cover(g["title"], g["kind"], no, dict(g["meta"])["LENGTH"] + " · PDF", tone, word), no


def guide_card(G, key, toc=""):
    """The panel beside every question: the matching free guide, its form and the page's contents."""
    gm = load()["meta"].get("guides", {}).get(key, {})
    g = guide_of(G, key)
    cv, no = cover(G, key)
    head = gm.get("heading") or g["headline"]
    line = gm.get("line") or g["blurb"]
    pages = dict(g["meta"])["LENGTH"]
    form = G.kit_form(key, G.CTA_LABEL, "Your email also joins our weekly interview-prep email. We never sell it.")
    assure = "".join(f"<li>{E(x)}</li>" for x in [f"Free {pages.replace(' pages', '-page')} PDF", "No card", "Unsubscribe any time"])
    return (f'<div class="qp__card"><div class="qp__gh"><div class="qp__cv" aria-hidden="true">{cv}</div><div><p class="label"><span class="tag free">Free guide</span></p>'
            f'<p class="qp__gt">{em_word(head, EM.get(key, ""))}<span class="dot">.</span></p></div></div><p class="qp__gl">{E(line)}</p>{form}'
            f'<ul class="assure">{assure}</ul><p class="qp__alt"><a class="link" href="/guides/{g["slug"]}/">Look inside the guide</a></p></div>{toc}')


def band(G, key, idx=None, heading=None, line=None):
    gm = load()["meta"].get("guides", {}).get(key, {})
    g = guide_of(G, key)
    pages = dict(g["meta"])["LENGTH"]
    head = heading or gm.get("heading") or g["headline"]
    assure = "".join(f"<li>{E(x)}</li>" for x in [f"Free PDF, {pages}", "Weekly prep email", "Unsubscribe any time"])
    ix = f'<p class="label">[{idx:02d}] The first step</p>' if idx else '<p class="label">The first step</p>'
    return (f'<section class="s s--night cta-band" data-noreveal><span class="glow" aria-hidden="true"></span><div class="wrap">{ix}'
            f'<h2 data-split>{em_word(head, EM.get(key, ""))}<span class="dot">.</span></h2>'
            f'<p class="lead">{E(line or gm.get("line") or g["blurb"])}</p>{G.kit_form(key)}<ul class="assure">{assure}</ul></div></section>')


def sticky(G, key):
    g = guide_of(G, key)
    return (f'<div class="sticky"><span><b>Free guide</b>{E(g["title"].rstrip(".?"))}</span>'
            f'<a class="btn btn--plain" href="/go/{g["go"][3:]}/">{G.CTA_LABEL}</a></div>')


def row(q, i, show_cat=False):
    d = load()
    c = d["cat_of"][q["slug"]]
    tags = [E(c["name"])] if show_cat else (["Worked example"] if q.get("worked_example") else [])
    m = "".join(f"<span>{t}</span>" for t in tags)
    return (f'<li><a href="{href(q["slug"])}"><span class="idx">[{i:02d}]</span>'
            f'<span class="t">{E(q["question"])}</span><span class="m">{m}</span></a></li>')


# ---------- question page ----------
def question_body(G, q):
    d = load()
    c = d["cat_of"][q["slug"]]
    order = c["order"]
    pos = order.index(q["slug"])
    s = secs(q["short_answer"])

    top = (f'<div class="crumbs"><a href="/questions/">Questions</a> / <a href="{cat_href(c)}">{E(c["name"])}</a></div>'
           f'<p class="label qp__top"><span>{E(c["name"])}</span><span>Question {pos + 1:02d} / {len(order):02d}</span></p>'
           f'<h1 data-split>{end_dot(q["question"])}</h1>')
    answer = (f'<div class="qp__ans" id="answer" data-practice><div class="qp__ansbar"><p class="label">The answer to say in the room</p>'
              f'<p class="label qp__secs">About {s} seconds out loud</p></div>'
              f'<div class="qp__say"><p>{E(q["short_answer"])}</p><div class="qp__veil" aria-hidden="true"><p>Say your answer out loud first.</p>'
              f'<button class="btn" type="button" data-practice-show>Show the answer</button></div></div>'
              f'<p class="qp__try"><button class="link" type="button" data-practice-hide>Cover it and try first</button></p></div>')

    blocks, toc, n = [], [("answer", "The answer")], 0
    n += 1
    paras = "".join(f"<p>{E(p)}</p>" for p in q["full_answer"])
    blocks.append(f'<div class="qp__b" id="why">{bar(n, "The full answer")}<h2>Why it <em>works</em>.</h2><div class="qp__prose">{paras}</div></div>')
    toc.append(("why", "Why it works"))
    we = q.get("worked_example")
    if we:
        n += 1
        ins = "".join(f"<li>{typo(x)}</li>" for x in we["inputs"])
        st = "".join(f'<li><span class="idx">{i:02d}</span><span>{typo(x)}</span></li>' for i, x in enumerate(we["steps"], 1))
        stamp = ('<p class="qp__stamp"><span class="qp__seal" aria-hidden="true"></span>Every figure here is recomputed by a script each time the site is built. '
                 'If one stops adding up, the page does not publish.</p>') if q.get("checked_by") else ""
        num = bool(q.get("checked_by"))
        h2, lead, l1, l2, l3 = (("Work it on <em>paper</em>.", "Small round numbers on purpose, so you can redo it with someone watching.", "Inputs", "Steps", "Result") if num else
                                ("See it <em>built</em>.", "One example candidate, so you can watch the structure work. Then build yours the same way, from your own story.", "The candidate", "The answer, part by part", "How it lands"))
        blocks.append(f'<div class="qp__b" id="example">{bar(n, "Worked example")}<h2>{h2}</h2>'
                      f'<p class="qp__lead">{lead}</p>'
                      f'<div class="sheet{"" if num else " sheet--words"}"><div class="sheet__in"><p class="label">{l1}</p><ul>{ins}</ul></div>'
                      f'<div class="sheet__st"><p class="label">{l2}</p><ol>{st}</ol></div>'
                      f'<div class="sheet__res"><p class="label">{l3}</p><p class="sheet__r">{E(we["result"])}</p></div></div>{stamp}</div>')
        toc.append(("example", "Worked example"))
    n += 1
    fu = "".join(f'<details class="qp__fu"><summary>{E(f["question"])}</summary><p>{E(f["answer"])}</p></details>' for f in q["follow_ups"])
    blocks.append(f'<div class="qp__b" id="next">{bar(n, "Follow-ups")}<h2>What they ask <em>next</em>.</h2>'
                  f'<p class="qp__lead">Answer each one out loud before you open it.</p><div class="qp__fus">{fu}</div></div>')
    toc.append(("next", "Follow-ups"))
    if q.get("mistakes"):
        n += 1
        mk = "".join(f"<li>{E(m)}</li>" for m in q["mistakes"])
        blocks.append(f'<div class="qp__b" id="mistakes">{bar(n, "Common mistakes")}<h2>Where answers <em>slip</em>.</h2><ul class="qp__mk">{mk}</ul></div>')
        toc.append(("mistakes", "Common mistakes"))
    n += 1
    rel = "".join(row(d["qs"][r], i, True) for i, r in enumerate(q["related"], 1))
    pn = ""
    prv = d["qs"][order[pos - 1]] if pos > 0 else None
    nxt = d["qs"][order[pos + 1]] if pos + 1 < len(order) else None
    if prv or nxt:
        def pnl(x, lab, cls):
            return (f'<a class="qp__pn {cls}" href="{href(x["slug"])}"><span class="label">{lab}</span><span class="t">{E(x["question"])}</span></a>') if x else '<span></span>'
        pn = f'<nav class="qp__pns" aria-label="{E(c["name"])} questions">{pnl(prv, "Previous in " + E(c["name"]), "is-prev")}{pnl(nxt, "Next in " + E(c["name"]), "is-next")}</nav>'
    blocks.append(f'<div class="qp__b" id="related">{bar(n, "Related questions")}<h2>Keep <em>going</em>.</h2><ul class="qx qx--sm">{rel}</ul>{pn}</div>')
    toc.append(("related", "Related questions"))

    toc_html = ('<nav class="qp__toc" aria-label="On this page"><p class="label">On this page</p><ol>' +
                "".join(f'<li><a href="#{a}" data-toc="{a}">{E(t)}</a></li>' for a, t in toc) + "</ol></nav>")
    grid = (f'<section class="qp" data-noreveal><div class="wrap"><div class="qp__grid"><div class="qp__head">{top}{answer}</div>'
            f'<aside class="qp__panel" aria-label="Free guide">{guide_card(G, q["guide"], toc_html)}</aside>'
            f'<div class="qp__rest">{"".join(blocks)}</div></div></div></section>')

    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q["question"], "acceptedAnswer": {"@type": "Answer", "text": q["short_answer"]}}] +
                         [{"@type": "Question", "name": f["question"], "acceptedAnswer": {"@type": "Answer", "text": f["answer"]}} for f in q["follow_ups"]]}
    trail = [("Home", "/"), ("Interview questions", "/questions/"), (c["name"], cat_href(c)), (q["question"], href(q["slug"]))]
    return grid + band(G, q["guide"]) + ld(faq) + crumbs_ld(G, trail)


# ---------- topic page ----------
def category_body(G, c):
    d = load()
    qs = [d["qs"][s] for s in c["order"]]
    worked = sum(1 for q in qs if q.get("worked_example"))
    intro = "".join(f'<p class="{"lead" if i == 0 else "qc__p"}">{E(p)}</p>' for i, p in enumerate(c["intro"]))
    ci = cats().index(c) + 1
    st = d["qs"].get(c.get("start_here")) or qs[0]
    feat = (f'<a class="qc__feat" href="{href(st["slug"])}"><p class="label"><span>Start here</span><span>{secs(st["short_answer"])} seconds out loud</span></p>'
            f'<p class="qc__fq">{end_dot(st["question"])}</p><p class="qc__fa">{E(st["short_answer"])}</p><span class="link">Read the full answer</span></a>')
    stats = (f'<div class="stats qc__stats"><div class="stat"><span class="num" data-count="{len(qs)}">{len(qs)}</span><p class="label">Questions</p></div>'
             f'<div class="stat"><span class="num" data-count="{worked}">{worked}</span><p class="label">Worked examples</p></div>'
             f'<div class="stat"><span class="num" data-count="{sum(len(q["follow_ups"]) for q in qs)}">{sum(len(q["follow_ups"]) for q in qs)}</span><p class="label">Follow-ups answered</p></div></div>')
    hero = (f'<section class="qc"><div class="wrap"><div class="crumbs"><a href="/questions/">Questions</a> / Topic {ci:02d} of {len(cats()):02d}</div>'
            f'<div class="qc__grid"><div><p class="label qp__top"><span>Topic {ci:02d}</span><span>{E(c["name"])}</span></p><h1 data-split>{em_last(c["heading"])}<span class="dot">.</span></h1>{intro}</div>'
            f'<div>{feat}</div></div>{stats}</div></section>')
    lst = "".join(row(q, i) for i, q in enumerate(qs, 1))
    body = (f'<section class="alt"><div class="wrap">{G.s_head(1, "In the order to <em>learn</em> them.", "Each answer leans on the ones above it. Work down the list.", "Every question")}'
            f'<ul class="qx">{lst}</ul></div></section>')
    others = "".join(f'<li><a href="{cat_href(o)}"><span class="idx">[{k:02d}]</span><span class="t">{E(o["heading"])}</span><span class="m"><span>{len(o["order"])} questions</span></span></a></li>'
                     for k, o in enumerate(cats(), 1) if o is not c)
    more = f'<section><div class="wrap">{G.s_head(2, "Other <em>topics</em>.", "", "The question bank")}<ul class="qx qx--sm">{others}</ul><p class="qc__all"><a class="link" href="/questions/">All {len(d["qs"])} questions</a></p></div></section>'
    trail = [("Home", "/"), ("Interview questions", "/questions/"), (c["name"], cat_href(c))]
    lst_ld = ld({"@context": "https://schema.org", "@type": "ItemList", "name": c["heading"],
                 "itemListElement": [{"@type": "ListItem", "position": i, "url": G.SITE + href(q["slug"]), "name": q["question"]} for i, q in enumerate(qs, 1)]})
    return hero + body + more + band(G, c["guide"], 3) + lst_ld + crumbs_ld(G, trail)


# ---------- index ----------
def index_body(G):
    d = load()
    m = d["meta"]["page"]
    sx = stats()
    h1 = E(m["h1"].rstrip("."))
    if m.get("h1_emphasis"):
        h1 = h1.replace(E(m["h1_emphasis"]), f'<em>{E(m["h1_emphasis"])}</em>', 1)
    intro = "".join(f'<p class="{"lead" if i == 0 else "qc__p"}">{E(p)}</p>' for i, p in enumerate(m["intro"]))
    nums = [(sx["questions"], "Questions answered"), (sx["topics"], "Topics"), (sx["worked"], "Worked examples"), (sx["follow"], "Follow-ups answered")]
    stats_html = "".join(f'<div class="stat"><span class="num" data-count="{v}">{v}</span><p class="label">{E(k)}</p></div>' for v, k in nums)
    hero = (f'<section class="qi"><div class="wrap"><p class="label qp__top"><span>[00] {E(m["eyebrow"])}</span><span>Free, no sign-up</span></p>'
            f'<h1 data-split>{h1}<span class="dot">.</span></h1><div class="qi__intro">{intro}</div>'
            f'<div class="stats qc__stats">{stats_html}</div></div></section>')

    topics = "".join(f'<li><a href="{cat_href(c)}"><span class="idx">[{i:02d}]</span><span class="qi__tn">{E(c["name"])}</span>'
                     f'{th(c)}<span class="qi__tc"><b>{len(c["order"])}</b> questions</span></a></li>'
                     for i, c in enumerate(cats(), 1))
    s1 = f'<section><div class="wrap">{G.s_head(1, NUMW.get(len(cats()), str(len(cats()))).capitalize() + " <em>topics</em>.", "From the three statements to the market questions. Each topic page lists its questions in the order to learn them.", "Topics")}<ul class="qi__topics">{topics}</ul></div></section>'

    picks = [d["qs"][s] for s in m.get("start_here", []) if s in d["qs"]]
    pk = "".join(f'<a class="qi__pick" href="{href(q["slug"])}"><p class="label"><span>{i:02d}</span><span>{E(d["cat_of"][q["slug"]]["name"])}</span></p>'
                 f'<p class="qi__pq">{end_dot(q["question"])}</p><p class="qi__pa">{E(first_sentence(q["short_answer"]))}</p><span class="link">The answer</span></a>'
                 for i, q in enumerate(picks, 1))
    s2 = f'<section class="alt"><div class="wrap">{G.s_head(2, "Start <em>here</em>.", "Four answers to get tight first. Most of the others build on them.", "Start here")}<div class="qi__picks">{pk}</div></div></section>' if picks else ""

    groups = ""
    for i, c in enumerate(cats(), 1):
        lst = "".join(row(d["qs"][s], k) for k, s in enumerate(c["order"], 1))
        groups += (f'<div class="qi__g" id="{E(c["anchor"])}" data-qg="{E(c["name"].lower())}"><div class="qi__gh"><p class="label"><span>[{i:02d}]</span> {E(c["name"])}</p>'
                   f'<h3><a href="{cat_href(c)}">{E(c["heading"])}</a></h3><p>{E(c["intro"][0]) if c["intro"] else ""}</p>'
                   f'<a class="link" href="{cat_href(c)}">The {E(c["name"]) if c["name"] in ("DCF", "LBO", "M&A") else E(c["name"].lower())} page</a></div><ul class="qx qx--sm">{lst}</ul></div>')
    chips = "".join(f'<a href="#{E(c["anchor"])}">{E(c["name"])}</a>' for c in cats())
    search = (f'<div class="qs" data-qs><label class="vh" for="qs-in">Search the questions</label>'
              f'<input id="qs-in" type="search" placeholder="Search {sx["questions"]} questions" autocomplete="off" data-qs-in>'
              f'<p class="qs__n idx" aria-live="polite" data-qs-n>{sx["questions"]} questions</p></div>'
              f'<nav class="qs__chips" aria-label="Topics">{chips}</nav><p class="qs__none" data-qs-none data-noreveal hidden>No question matches that. Try one word, like <i>goodwill</i> or <i>beta</i>.</p>')
    s3 = f'<section><div class="wrap">{G.s_head(3, "Every <em>question</em>.", "Grouped by topic, in the order to learn them. Type to filter.", "The full bank")}{search}<div class="qi__gs">{groups}</div></div></section>'

    hu = m.get("how_to_use", {})
    steps = "".join(f'<li><span class="num">{k:02d}</span><p>{E(t)}</p></li>' for k, t in enumerate(hu.get("steps", []), 1))
    notes = "".join(f"<li>{E(x)}</li>" for x in m.get("notes", []))
    s4 = (f'<section class="s--paper2"><div class="wrap">{G.s_head(4, em_last(hu.get("heading", "How to use the bank")) + ".", "", "Method")}'
          f'<ol class="qi__how">{steps}</ol><ul class="qi__notes">{notes}</ul></div></section>') if steps else ""
    cl = m.get("closing", {})
    lst_ld = ld({"@context": "https://schema.org", "@type": "ItemList", "name": m["h1"],
                 "itemListElement": [{"@type": "ListItem", "position": i, "url": G.SITE + cat_href(c), "name": c["heading"]} for i, c in enumerate(cats(), 1)]})
    return (hero + s1 + s2 + s3 + s4 + band(G, cl.get("guide", "dcf"), 5, heading=None, line=cl.get("line")) + lst_ld +
            crumbs_ld(G, [("Home", "/"), ("Interview questions", "/questions/")]))


def th(c):
    """A topic's long heading under its name, only when it adds something."""
    h = c["heading"]
    return "" if h.lower().replace("the ", "") == c["name"].lower() else f'<span class="qi__th">{E(h)}</span>'


def typo(x):
    """Sheet typography: a real times sign and minus sign between figures (display only, the data is unchanged)."""
    t = E(x)
    t = re.sub(r"(?<=[\w)%]) x (?=[\w($])", " &times; ", t)
    t = re.sub(r"(?<=[\w)%]) - (?=[\w($])", " &minus; ", t)
    return t


NUMW = {5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def first_sentence(t):
    m = re.match(r"(.+?[.?!])(\s|$)", t)
    return m.group(1) if m else t


def routes():
    d = load()
    return ["/questions/"] + [cat_href(c) for c in cats()] + [href(s) for c in cats() for s in c["order"]]


def build(G):
    """Write every question-bank page. Returns the routes for the sitemap."""
    d = load()
    m = d["meta"]["page"]
    G.page("/questions/", None, index_body(G), m["meta_description"], css="bank.css", full_title=m["seo_title"])
    for c in cats():
        G.page(cat_href(c), None, category_body(G, c), c["meta_description"], css="bank.css", full_title=c["seo_title"],
               sticky_html=sticky(G, c["guide"]))
    for c in cats():
        for s in c["order"]:
            q = d["qs"][s]
            G.page(href(s), None, question_body(G, q), q["meta_description"], css="bank.css", full_title=q["seo_title"],
                   sticky_html=sticky(G, q["guide"]), progress=True)
    return routes()
