"""Builds The Technical Interview Playbook (A4 PDF) from questions/chNN.py in the brand system.
Run from anywhere:  python3 products/technical-interview-playbook/build.py
Outputs: products/technical-interview-playbook/source.html and technical-interview-playbook.pdf.
While the book is incomplete the cover and contents say which questions exist (draft edition)."""
import html
import importlib.util
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = (ROOT / "build" / "fonts").as_uri()
E = html.escape
INK, PAPER, RED, TEAL = "#0A0A0A", "#F7F5F2", "#D93A12", "#0F766E"
TITLE = "The Technical Interview Playbook"
EDITION = "Edition 1, December 2026"

# the ten chapters the site promises (site/content.py PRODUCTS[0]["inside"])
PLAN = [(1, "Accounting and the three statements", 97), (2, "Enterprise value and equity value", 50),
        (3, "Valuation: comps, precedents, DCF and WACC", 88), (4, "Mergers and acquisitions", 69),
        (5, "Leveraged buyouts", 61), (6, "Brain teasers and mental maths", 50), (7, "Restructuring basics", 47),
        (8, "Fit and behavioural questions", 42), (9, "Capital markets", 40), (10, "Rapid-fire round", 61)]
TOTAL = sum(n for *_, n in PLAN)
assert TOTAL == 605


def load(n):
    p = HERE / "questions" / f"ch{n:02d}.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CSS = f"""
@font-face{{font-family:'Serif';src:url('{FONTS}/serif700.woff2') format('woff2');font-weight:700}}
@font-face{{font-family:'Serif';src:url('{FONTS}/serif400i.woff2') format('woff2');font-weight:400;font-style:italic}}
@font-face{{font-family:'Serif';src:url('{FONTS}/serif600i.woff2') format('woff2');font-weight:600;font-style:italic}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans400.woff2') format('woff2');font-weight:400}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans500.woff2') format('woff2');font-weight:500}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans600.woff2') format('woff2');font-weight:600}}
@page{{size:A4;margin:21mm 18mm 19mm;background:{PAPER};
  @top-left{{content:"IB.  {TITLE}";font-family:'Sans';font-size:7pt;letter-spacing:.08em;text-transform:uppercase;
             color:#666;font-weight:500;vertical-align:bottom;padding-bottom:3mm}}
  @top-right{{content:counter(page);font-family:'Sans';font-size:8pt;color:{RED};font-weight:600;vertical-align:bottom;
              padding-bottom:3mm}}
  @bottom-left{{content:"@investmentbankinginterviews";font-family:'Sans';font-size:7pt;color:#777;vertical-align:top;
                padding-top:3mm}}
  @bottom-right{{content:"ib-interviews.pages.dev";font-family:'Sans';font-size:7pt;color:#777;vertical-align:top;
                 padding-top:3mm}}}}
@page cover{{margin:0;background:{INK};@top-left{{content:none}}@top-right{{content:none}}@bottom-left{{content:none}}
            @bottom-right{{content:none}}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:{PAPER}}}
body{{font-family:'Sans',sans-serif;color:{INK};font-size:9.6pt;line-height:1.47;font-variant-numeric:tabular-nums;
     -webkit-print-color-adjust:exact;print-color-adjust:exact;hyphens:manual}}
.cover{{page:cover;height:297mm;width:210mm;background:{INK};color:#fff;position:relative;break-after:page;overflow:hidden}}
.cover .bar{{height:6mm;background:{RED}}}
.cover .in{{padding:28mm 20mm 0}}
.cover .mk{{width:22mm;height:22mm;background:{RED};font-family:'Serif';font-weight:700;font-size:26pt;display:flex;
           align-items:center;justify-content:center;margin-bottom:34mm}}
.cover .mk b,.mk b{{color:{INK}}}
.cover .k{{font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:{RED};margin-bottom:5mm}}
.cover h1{{font-family:'Serif';font-weight:700;font-size:46pt;line-height:1.02;margin-bottom:8mm;letter-spacing:-.01em}}
.cover h1 span{{color:{RED}}}
.cover .bl{{font-size:13pt;line-height:1.45;color:#d6d2cc;max-width:150mm}}
.cover .stats{{display:flex;gap:12mm;margin-top:12mm}}
.cover .stats div{{border-top:0.4mm solid {RED};padding-top:2.5mm;min-width:30mm}}
.cover .stats b{{display:block;font-family:'Serif';font-size:22pt;font-weight:700}}
.cover .stats span{{font-size:7.5pt;letter-spacing:.1em;text-transform:uppercase;color:#bdb8b0}}
.cover .draft{{position:absolute;right:20mm;top:34mm;border:0.4mm solid {RED};color:{RED};font-size:8pt;font-weight:600;
              letter-spacing:.12em;text-transform:uppercase;padding:1.5mm 3mm}}
.cover .foot{{position:absolute;left:20mm;right:20mm;bottom:14mm;display:flex;justify-content:space-between;font-size:8pt;color:#8f8a83}}
h1.sec{{font-family:'Serif';font-weight:700;font-size:24pt;line-height:1.1;margin:0 0 4mm;letter-spacing:-.01em}}
h1.sec span{{color:{RED}}}
h2{{font-family:'Serif';font-weight:700;font-size:12.5pt;line-height:1.2;margin:5mm 0 2mm}}
p{{margin-bottom:2.3mm}}
.kick{{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:{RED};margin-bottom:2mm}}
.front{{break-after:page}}
.box{{border-left:1.6mm solid {TEAL};background:#fff;padding:3.5mm 4.5mm;margin:3mm 0 4mm}}
.toc{{width:100%;border-collapse:collapse;margin-top:2mm}}
.toc td{{padding:2.2mm 1mm;border-bottom:0.25mm solid #d8d4ce;vertical-align:baseline}}
.toc td.n{{font-family:'Serif';font-weight:700;color:{RED};width:10mm;font-size:12pt}}
.toc td.c{{text-align:right;white-space:nowrap;color:#555;font-size:8.5pt}}
.toc tr.todo td{{color:#9a958d}} .toc tr.todo td.n{{color:#d9b3a6}}
.tags{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;margin:2mm 0 4mm}}
.tags div{{background:#fff;border:0.25mm solid #d8d4ce;padding:3mm 3.5mm;font-size:8.8pt}}
.chap{{break-before:page}}
.chop{{border-top:1.4mm solid {RED};padding-top:5mm;margin-bottom:5mm}}
.chop .no{{font-family:'Serif';font-weight:700;font-size:40pt;line-height:1;color:{RED}}}
.chop h1{{font-family:'Serif';font-weight:700;font-size:24pt;line-height:1.1;margin:2mm 0 3mm}}
.chop .lead{{font-size:11pt;line-height:1.45;color:#222;max-width:160mm}}
.chop .meta{{font-size:8pt;letter-spacing:.08em;text-transform:uppercase;color:#666;margin-top:3mm;font-weight:500}}
.part{{font-size:8pt;letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:{TEAL};border-bottom:0.3mm solid {TEAL};
      padding-bottom:1.2mm;margin:5mm 0 3mm;break-after:avoid}}
.qa{{break-inside:avoid;padding:0 0 3.2mm;margin-bottom:3.2mm;border-bottom:0.2mm solid #e2ded7}}
.qa .top{{display:flex;align-items:center;gap:2.5mm;margin-bottom:1mm}}
.qa .id{{font-family:'Serif';font-weight:700;color:{RED};font-size:11pt}}
.lv{{font-size:6.5pt;font-weight:600;letter-spacing:.1em;padding:.5mm 1.8mm;border-radius:8mm;border:0.25mm solid #999;color:#555}}
.lv.INTERMEDIATE{{border-color:{INK};color:{INK}}}
.lv.ADVANCED{{background:{INK};border-color:{INK};color:#fff}}
.qa .q{{font-weight:600;font-size:10.2pt;line-height:1.38;margin-bottom:1.4mm}}
.qa .a{{margin-bottom:1.4mm}}
.walk{{width:100%;border-collapse:collapse;margin:0.5mm 0 1.8mm;background:#fff;font-size:9.1pt}}
.walk td{{padding:1.3mm 2.2mm;border:0.2mm solid #e2ded7;vertical-align:top;line-height:1.4}}
.walk td.l{{width:27mm;font-size:6.8pt;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:#555;padding-top:1.7mm}}
.x{{margin-top:1mm;font-size:9.1pt;line-height:1.42}}
.x b{{font-size:6.8pt;letter-spacing:.1em;text-transform:uppercase;font-weight:600;margin-right:1.5mm}}
.x.fu b{{color:{TEAL}}} .x.trap b{{color:{RED}}} .x.note b{{color:#666}} .x.note{{color:#444}}
.end{{margin-top:6mm;font-size:8.5pt;color:#555}}
"""


def esc(s):
    """escape, set powers (^n and ^(1/n)) as superscripts, keep the typographic minus and multiplication signs; numbers stay on one line"""
    s = E(s)
    s = re.sub(r"(\$[\d,.]+)", r'<span style="white-space:nowrap">\1</span>', s)
    s = re.sub(r"\^\(([^)]+)\)", r'<sup style="font-size:.68em;line-height:0">(\1)</sup>', s)   # 3^(1/5) -> superscript
    s = re.sub(r"\^([\d.]+)", r'<sup style="font-size:.68em;line-height:0">\1</sup>', s)   # 1.08^5 -> superscript
    return s


def qa_html(q):
    out = [f'<div class="qa" id="q{q["id"]}"><div class="top"><span class="id">{q["id"]}</span>'
           f'<span class="lv {q["lvl"]}">{q["lvl"]}</span></div>',
           f'<div class="q">{esc(q["q"])}</div>', f'<div class="a">{esc(q["a"])}</div>']
    if q.get("walk"):
        rows = "".join(f'<tr><td class="l">{E(a)}</td><td>{esc(b)}</td></tr>' for a, b in q["walk"])
        out.append(f'<table class="walk">{rows}</table>')
    for k, lab in (("fu", "Follow-up"), ("trap", "Trap"), ("note", "Note")):
        if q.get(k):
            out.append(f'<div class="x {k}"><b>{lab}</b>{esc(q[k])}</div>')
    out.append("</div>")
    return "".join(out)


def chapter_html(mod, planned):
    c = mod.CHAPTER
    n_written = len(mod.Q)
    parts = []
    for q in mod.Q:
        if q["part"] not in parts:
            parts.append(q["part"])
    meta = f"{planned} questions" + ("" if n_written >= planned else f" · {n_written} written in this draft")
    body = [f'<section class="chap"><div class="chop"><div class="no">{c["n"]:02d}</div><h1>{E(c["title"])}</h1>'
            f'<p class="lead">{esc(c["intro"])}</p><div class="meta">{meta} · Parts: {E(", ".join(parts))}</div></div>']
    cur = None
    for q in mod.Q:
        if q["part"] != cur:
            cur = q["part"]
            body.append(f'<div class="part">{E(cur)}</div>')
        body.append(qa_html(q))
    body.append("</section>")
    return "".join(body)


def front(written):
    complete = written >= TOTAL
    draft = "" if complete else f'<div class="draft">Draft · {written} of {TOTAL} questions</div>'
    cover = f"""<section class="cover"><div class="bar"></div>{draft}<div class="in"><div class="mk">IB<b>.</b></div>
<div class="k">Question bank · Investment banking technicals</div>
<h1>The Technical<br>Interview Playbook<span>.</span></h1>
<p class="bl">{TOTAL} original questions with model answers, across ten chapters, from accounting to restructuring and a
rapid-fire round. Every calculation checked.</p>
<div class="stats"><div><b>{TOTAL}</b><span>Questions</span></div><div><b>10</b><span>Chapters</span></div>
<div><b>3</b><span>Levels</span></div></div></div>
<div class="foot"><span>@investmentbankinginterviews</span><span>{EDITION}</span></div></section>"""
    intro = f"""<section class="front"><div class="kick">Before you start</div><h1 class="sec">How to use this book<span>.</span></h1>
<p>This is an educational study aid for investment banking technical and fit interviews. It is independent and is not
affiliated with, endorsed by or sponsored by any bank, financial institution or training provider.</p>
<p>Reading it does not guarantee an interview, an offer or any other outcome. Firms test different things and practices
differ between banks, regions and teams; where practitioners disagree, the book says so and gives the standard
interview answer.</p>
<div class="box"><p><b>Conventions.</b> A 25% tax rate unless a question says otherwise, with tax paid in cash in the
same period. Dollar figures are illustrative. Every calculation has been checked with a script. Nothing here is
investment, legal, tax or accounting advice.</p></div>
<h2>How the answers are written</h2>
<p>Each answer starts with what you would say out loud, then the reasoning. Walk-throughs are laid out statement by
statement: income statement, cash flow statement, balance sheet, ending with the check that the balance sheet balances.
Many answers end with a <b style="color:{TEAL}">Follow-up</b>, the question an interviewer is likely to ask next, a
<b style="color:{RED}">Trap</b>, the mistake that catches candidates out, or a <b>Note</b> on where US and UK or
European practice differ. Treat all three as part of the answer. Numbers such as 4.15 point to other questions.</p>
<h2>What the levels mean</h2>
<div class="tags"><div><span class="lv BASIC">BASIC</span><p style="margin-top:2mm">Answer these cold in any technical
interview.</p></div><div><span class="lv INTERMEDIATE">INTERMEDIATE</span><p style="margin-top:2mm">What a good
candidate is expected to handle at a superday.</p></div><div><span class="lv ADVANCED">ADVANCED</span><p
style="margin-top:2mm">These separate strong candidates: later rounds, lateral interviews and more technical
groups.</p></div></div>
<h2>How to practise</h2>
<p>Cover the answer and say yours out loud before you read on. Then explain the model answer in your own words, without
looking. Mark any question you could not answer cleanly and come back to it two days later. The rapid-fire round in
Chapter 10 is for the final days before an interview.</p>
</section>"""
    return cover, intro


def toc(mods):
    rows = []
    for n, title, planned in PLAN:
        m = mods.get(n)
        w = len(m.Q) if m else 0
        cnt = f"{planned} questions" if w >= planned else (f"{w} of {planned} written" if w else f"{planned} questions, to come")
        rows.append(f'<tr class="{"" if w else "todo"}"><td class="n">{n:02d}</td><td>{E(title)}</td><td class="c">{cnt}</td></tr>')
    return (f'<section class="front"><div class="kick">Contents</div><h1 class="sec">Ten chapters<span>.</span></h1>'
            f'<table class="toc">{"".join(rows)}</table></section>')


def build():
    mods = {n: load(n) for n, *_ in PLAN}
    mods = {k: v for k, v in mods.items() if v}
    written = sum(len(m.Q) for m in mods.values())
    cover, intro = front(written)
    chapters = "".join(chapter_html(mods[n], planned) for n, _, planned in PLAN if n in mods)
    doc = (f"<!doctype html><html><head><meta charset='utf-8'><title>{TITLE}</title><style>{CSS}</style></head>"
           f"<body>{cover}{intro}{toc(mods)}{chapters}</body></html>")
    assert "—" not in doc and "–" not in doc, "em or en dash in the book"
    src = HERE / "source.html"
    src.write_text(doc)
    from playwright.sync_api import sync_playwright
    pdf = HERE / "technical-interview-playbook.pdf"
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page()
        pg.goto(src.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        fonts = pg.evaluate("() => [...document.fonts].filter(f=>f.status==='loaded').length")
        pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True)
        br.close()
    return pdf, written, fonts


if __name__ == "__main__":
    pdf, written, fonts = build()
    from pypdf import PdfReader
    r = PdfReader(str(pdf))
    print(f"{pdf.name}: {len(r.pages)} pages, {pdf.stat().st_size // 1024} KB, {written} questions, {fonts} fonts loaded")
    sys.exit(0 if fonts >= 4 else 1)
