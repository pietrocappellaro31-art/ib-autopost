"""Builds the three free starter guides (DCF, three statements, why IB) as A4 PDFs in the brand system.
Every figure comes from guide_numbers.py (which asserts it). Run from the repo root:
    python3 products/_guides/build.py
Outputs: products/<slug>/<file>.pdf, products/<slug>/source.html, products/<slug>/preview-1..3.jpg"""

import html
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import guide_numbers as _n  # noqa: E402

D, W, B, S, UF, T, DIV = _n.D, _n.W, _n.B, _n.S, _n.UFCF_LINE, _n.T, _n.DIV
FONTS = (ROOT / "build" / "fonts").as_uri()
E = html.escape
INK, PAPER, RED, TEAL = "#0A0A0A", "#F7F5F2", "#D93A12", "#0F766E"
EDITION = "Edition 1, December 2026"


def m(x, dp=1, sign=False):
    """money in $m, minus sign for negatives"""
    s = f"{abs(x):,.{dp}f}"
    if x < -1e-9:
        return "−" + s
    return ("+" if sign and x > 1e-9 else "") + s


def pct(x, dp=1):
    return f"{x * 100:.{dp}f}%"


CSS = f"""
@font-face{{font-family:'Serif';src:url('{FONTS}/serif700.woff2') format('woff2');font-weight:700}}
@font-face{{font-family:'Serif';src:url('{FONTS}/serif400i.woff2') format('woff2');font-weight:400;font-style:italic}}
@font-face{{font-family:'Serif';src:url('{FONTS}/serif600i.woff2') format('woff2');font-weight:600;font-style:italic}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans400.woff2') format('woff2');font-weight:400}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans500.woff2') format('woff2');font-weight:500}}
@font-face{{font-family:'Sans';src:url('{FONTS}/sans600.woff2') format('woff2');font-weight:600}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:{PAPER}}}
body{{font-family:'Sans',sans-serif;color:{INK};font-size:10pt;line-height:1.48;font-variant-numeric:tabular-nums;
     -webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:{PAPER};
      padding:25mm 18mm 22mm}}
.page:last-child{{page-break-after:auto}}
.hdr{{position:absolute;top:9mm;left:18mm;right:18mm;display:flex;align-items:center;gap:3mm;font-size:7.5pt;
     letter-spacing:.08em;text-transform:uppercase;font-weight:500;color:#555}}
.mark{{width:7mm;height:7mm;background:{RED};color:#fff;font-family:'Serif';font-weight:700;font-size:8.5pt;
      display:flex;align-items:center;justify-content:center;letter-spacing:0}}
.mark b{{color:{INK}}}
.hdr .pn{{margin-left:auto;color:{RED};font-weight:600}}
.ftr{{position:absolute;bottom:9mm;left:18mm;right:18mm;display:flex;justify-content:space-between;font-size:7.5pt;color:#666;
     border-top:0.3mm solid #d8d4ce;padding-top:2.5mm}}
.kick{{font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;font-weight:600;color:{RED};margin-bottom:2mm}}
h1{{font-family:'Serif';font-weight:700;font-size:25pt;line-height:1.08;margin-bottom:4mm;letter-spacing:-.01em}}
h1 .d,.d{{color:{RED}}}
h2{{font-family:'Serif';font-weight:700;font-size:13pt;line-height:1.2;margin:5mm 0 2mm}}
h3{{font-family:'Sans';font-weight:600;font-size:10pt;margin:3.5mm 0 1mm}}
p{{margin-bottom:2.4mm}}
.lead{{font-size:11.5pt;line-height:1.45;color:#222;margin-bottom:4mm}}
ul,ol{{margin:0 0 2.5mm 5mm}} li{{margin-bottom:1.2mm;padding-left:1mm}}
.t{{color:{TEAL};font-weight:600}} .r{{color:{RED};font-weight:600}}
.pill{{display:inline-block;font-size:7pt;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#fff;
      padding:.8mm 2.4mm;border-radius:10mm;margin-bottom:2mm}}
.pill.t{{background:{TEAL}}} .pill.r{{background:{RED}}} .pill.i{{background:{INK}}}
.box{{border:0.35mm solid {INK};padding:4mm 5mm;margin:3mm 0 4mm;background:#fff}}
.box.t{{border-color:{TEAL};border-left:2mm solid {TEAL}}}
.box.r{{border-color:{RED};border-left:2mm solid {RED};background:#fff}}
.box.r,.box.t{{color:{INK};font-weight:400}}
.box p:last-child,.box ul:last-child,.box ol:last-child{{margin-bottom:0}}
.script{{font-family:'Serif';font-style:italic;font-weight:400;font-size:11.5pt;line-height:1.5}}
.script li{{margin-bottom:1.8mm}}
table{{width:100%;border-collapse:collapse;margin:2mm 0 4mm;font-size:9pt}}
th{{text-align:left;font-weight:600;font-size:7.5pt;letter-spacing:.06em;text-transform:uppercase;color:#555;
    border-bottom:0.4mm solid {INK};padding:1.5mm 2mm}}
td{{padding:1.5mm 2mm;border-bottom:0.2mm solid #ddd8d0;vertical-align:top}}
td.n,th.n{{text-align:right;white-space:nowrap}}
tr.tot td{{font-weight:600;border-top:0.4mm solid {INK};border-bottom:none}}
tr.hl td{{background:#eaf3f1}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:6mm}}
.three{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm}}
.card{{background:#fff;border:0.25mm solid #d8d4ce;padding:3.5mm 4mm}}
.card h3{{margin-top:0}}
.qa{{margin-bottom:3.2mm;break-inside:avoid}}
.qa .q{{font-weight:600;margin-bottom:.8mm}}
.qa .q span{{color:{RED};font-family:'Serif';font-weight:700;margin-right:1.5mm}}
.qa .a{{color:#222}}
.fine{{font-size:7.5pt;color:#666;line-height:1.4}}
.formula{{font-family:'Serif';font-weight:700;font-size:13pt;text-align:center;padding:3mm 0;letter-spacing:.01em}}
.step{{display:grid;grid-template-columns:9mm 1fr;gap:2mm;margin-bottom:2.6mm}}
.step .no{{font-family:'Serif';font-weight:700;font-size:16pt;color:{RED};line-height:1}}
.walk{{background:#fff;border:0.25mm solid #d8d4ce;padding:3mm 4mm;margin-bottom:3.4mm;break-inside:avoid}}
.walk h3{{margin:0 0 1.5mm;font-size:10pt}}
.walk .row{{display:grid;grid-template-columns:30mm 1fr;gap:3mm;font-size:9.5pt;padding:1.1mm 0;border-top:0.2mm solid #eee9e2}}
.walk .row b{{font-weight:600;font-size:7.5pt;letter-spacing:.06em;text-transform:uppercase;color:#555;padding-top:.4mm}}
.walk .chk{{color:{TEAL};font-weight:600}}
.lines{{border-bottom:0.25mm solid #bbb;height:8mm}}
.ws{{background:#fff;border:0.25mm solid #d8d4ce;padding:3mm 4mm;margin-bottom:3.5mm}}
.ws h3{{margin-top:0}}
.sum h2{{font-size:11pt;margin:3.2mm 0 1.2mm}}
.sum p,.sum li{{font-size:9pt;margin-bottom:1mm}}
/* cover */
.cover{{background:{INK};color:#fff;padding:0}}
.cover .bar{{height:6mm;background:{RED}}}
.cover .in{{padding:30mm 20mm 0}}
.cover .mk{{width:22mm;height:22mm;background:{RED};font-family:'Serif';font-weight:700;font-size:26pt;display:flex;
           align-items:center;justify-content:center;margin-bottom:38mm}}
.cover .mk b{{color:{INK}}}
.cover .k{{font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:{RED};margin-bottom:5mm}}
.cover h1{{font-size:44pt;line-height:1.02;color:#fff;margin-bottom:8mm}}
.cover .bl{{font-size:13pt;line-height:1.45;color:#d6d2cc;max-width:140mm}}
.cover .toc{{position:absolute;left:20mm;right:20mm;bottom:34mm;font-size:8.5pt;color:#bdb8b0;columns:2;column-gap:10mm}}
.cover .toc div{{padding:1.2mm 0;border-top:0.2mm solid #333;break-inside:avoid}}
.cover .toc span{{color:{RED};font-weight:600;margin-right:2mm}}
.cover .foot{{position:absolute;left:20mm;right:20mm;bottom:14mm;display:flex;justify-content:space-between;font-size:8pt;color:#8f8a83}}
"""


def page(n, total, name, body, wide=False):
    return f"""<section class="page"><div class="hdr"><div class="mark">IB<b>.</b></div><div>{E(name)}</div>
<div class="pn">{n:02d} / {total:02d}</div></div>{body}
<div class="ftr"><span>@investmentbankinginterviews</span><span>ib-interviews.pages.dev</span></div></section>"""


def cover(kicker, title, blurb, toc):
    t = E(title.rstrip(".?")) + f'<span class="d">{title[-1]}</span>'
    items = "".join(f'<div><span>{E(p)}</span>{E(x)}</div>' for x, p in toc)
    return f"""<section class="page cover"><div class="bar"></div><div class="in"><div class="mk">IB<b>.</b></div>
<div class="k">{E(kicker)}</div><h1>{t}</h1><p class="bl">{E(blurb)}</p></div>
<div class="toc">{items}</div>
<div class="foot"><span>@investmentbankinginterviews</span><span>{EDITION}</span></div></section>"""


def h1(text):
    return f'<h1>{text[:-1]}<span class="d">{text[-1]}</span></h1>'


def qa(i, q, a):
    return f'<div class="qa"><div class="q"><span>{i}</span>{q}</div><div class="a">{a}</div></div>'


DISCLAIMER = ("For education only. Not investment, legal or career advice. Every company, person and figure in this "
              "guide is illustrative unless it says otherwise. Written by the team behind @investmentbankinginterviews.")

# =====================================================================================================================
# DCF
# =====================================================================================================================


def dcf_pages():
    name, N = "Walk me through a DCF", 9
    y = D["years"]
    P = []
    P.append(cover("Free starter guide · Valuation", "Walk me through a DCF.",
                   "The five-step answer interviewers expect, a worked example, and the follow-ups that come next.",
                   [("The ninety-second answer", "02"), ("Unlevered free cash flow, line by line", "03"),
                    ("Terminal value: two methods", "04"), ("The discount rate, a worked WACC", "05"),
                    ("Enterprise value to a share price", "06"), ("A full worked example", "07"),
                    ("Eight follow-up questions", "08"), ("The whole thing on one page", "09")]))

    P.append(page(2, N, name, f"""<div class="kick">The answer</div>{h1("The ninety-second answer.")}
<p class="lead">Interviewers ask this to hear whether you understand what a company is worth and why. They want
the steps in the right order, the right cash flow paired with the right discount rate, and a clean bridge to a share price.</p>
<span class="pill t">Say it like this</span>
<div class="box t"><ol class="script">
<li>Project the company's unlevered free cash flow for five to ten years.</li>
<li>Estimate a terminal value for every year after that, using a perpetuity growth rate or an exit multiple.</li>
<li>Discount the projected cash flows and the terminal value back to today at the weighted average cost of capital.</li>
<li>Add them up. That is enterprise value.</li>
<li>Subtract net debt and other non-equity claims to get equity value, then divide by diluted shares for a value per share.</li>
</ol></div>
<h2>What they are listening for</h2>
<ul>
<li><b>Unlevered</b> cash flow, not net income. It is the cash available to every provider of capital.</li>
<li><b>WACC</b> as the discount rate, because it blends the returns those same providers require.</li>
<li><b>Terminal value</b> named as its own step. It is usually most of the value, so they expect you to know that.</li>
<li><b>The bridge.</b> Enterprise value is not the equity value. Saying "net debt and diluted shares" shows you know the difference.</li>
</ul>
<h2>Timing</h2>
<p>Each step takes one or two sentences. Five steps at fifteen to twenty seconds each lands you between seventy-five and
ninety seconds, which leaves the interviewer room to pick the follow-up. If they want more detail they will ask; page 8
covers the eight they ask most.</p>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Pairing the wrong cash flow with the wrong rate. Unlevered free cash flow goes with WACC and gives
enterprise value. Levered free cash flow goes with the cost of equity and gives equity value. Mixing them double counts
or ignores the debt.</p></div>"""))

    P.append(page(3, N, name, f"""<div class="kick">Step 1</div>{h1("Unlevered free cash flow, line by line.")}
<p class="lead">Unlevered free cash flow is the cash the business produces before any payment to lenders or shareholders.
Build it from operating profit, one line at a time. Illustrative numbers, $ in millions.</p>
<table><tr><th>Line</th><th class="n">$m</th><th>Why it is there</th></tr>
<tr><td>EBIT (operating profit)</td><td class="n">{m(UF['ebit'])}</td><td>Profit before interest, so it belongs to debt and equity holders alike.</td></tr>
<tr><td>Less: taxes on EBIT at {pct(UF['tax'],0)}</td><td class="n">{m(-UF['ebit']*UF['tax'])}</td><td>Tax as if the company had no debt. The tax saving on interest is captured in WACC instead.</td></tr>
<tr class="hl"><td><b>= NOPAT</b></td><td class="n"><b>{m(UF['nopat'])}</b></td><td>Net operating profit after tax.</td></tr>
<tr><td>Plus: depreciation and amortisation</td><td class="n">{m(UF['da'],sign=True)}</td><td>An expense on the income statement that uses no cash this year.</td></tr>
<tr><td>Less: capital expenditure</td><td class="n">{m(-UF['capex'])}</td><td>Cash spent on equipment and other long-lived assets.</td></tr>
<tr><td>Less: increase in net working capital</td><td class="n">{m(-UF['d_nwc'])}</td><td>A growing business ties up cash in receivables and inventory.</td></tr>
<tr class="tot"><td>= Unlevered free cash flow</td><td class="n">{m(UF['ufcf'])}</td><td></td></tr></table>
<h2>Three lines that trip people up</h2>
<h3>Interest is missing on purpose</h3>
<p>The cash flow is the same whoever funds the company. The cost of debt shows up in the discount rate, so counting interest
here as well would count it twice.</p>
<h3>Working capital changes sign</h3>
<p>An <i>increase</i> in working capital is a use of cash and is subtracted. A decrease, for example when customers start paying
faster, releases cash and is added.</p>
<h3>Stock-based compensation is a judgement call</h3>
<p>It uses no cash, so many models add it back. A stricter view treats it as a real cost because it dilutes shareholders.
Either is defensible in an interview. Say which one you use and keep the share count consistent with it.</p>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Starting from net income and stopping there. If you begin from net income you must add back
after-tax interest: UFCF = net income + after-tax interest + D&amp;A &minus; capex &minus; increase in working capital.</p></div>"""))

    P.append(page(4, N, name, f"""<div class="kick">Step 2</div>{h1("Terminal value: two methods.")}
<p class="lead">You cannot project cash flows forever, so the terminal value stands in for every year after the forecast.
There are two ways to estimate it, and good answers mention both.</p>
<div class="two"><div class="card"><span class="pill i">Perpetuity growth</span>
<div class="formula">TV = UFCF<sub>N</sub> &times; (1 + g) / (WACC &minus; g)</div>
<p>Assumes cash flow grows at a constant rate <i>g</i> forever after year N. The rate should sit at or below the economy's
long-run nominal growth; many models use 2 to 3 percent.</p>
<p><b>Use it when</b> the business is mature and stable, or when there are too few comparable companies to trust a multiple.</p></div>
<div class="card"><span class="pill i">Exit multiple</span>
<div class="formula">TV = EBITDA<sub>N</sub> &times; multiple</div>
<p>Assumes the business is sold at the end of the forecast for a multiple that comparable companies trade at today.</p>
<p><b>Use it when</b> there is a good set of comparables, or when the buyer thinks in exit terms, as private equity does.</p></div></div>
<h2>Cross-check one with the other</h2>
<p>Each method implies a value for the other's key input. Working it out is the quickest sanity check in the model. From the
worked example on page 7 (year-5 UFCF ${m(y[-1]['ufcf'])}m, EBITDA ${m(y[-1]['ebitda'])}m, WACC {pct(D['wacc'])}):</p>
<table><tr><th>Start from</th><th>Terminal value</th><th>Implies</th></tr>
<tr><td>Growth of {pct(D['g'])}</td><td class="n">${m(D['tv'])}m</td><td>An exit multiple of <b>{D['implied_exit_multiple']:.1f}x</b> EBITDA</td></tr>
<tr><td>An exit multiple of {D['alt_multiple']:.1f}x</td><td class="n">${m(D['alt_tv'])}m</td><td>Perpetual growth of <b>{pct(D['implied_g'])}</b></td></tr></table>
<p class="fine">Implied growth = (TV &times; WACC &minus; UFCF<sub>N</sub>) / (TV + UFCF<sub>N</sub>). Implied multiple = TV / EBITDA<sub>N</sub>.</p>
<p>If the multiple implies growth above the economy's, or the growth rate implies a multiple far from where peers trade,
one of the two inputs is wrong.</p>
<span class="pill r">Common mistakes</span>
<div class="box r"><ul><li>A growth rate at or above WACC. The formula divides by WACC minus g, so the value explodes or turns negative.</li>
<li>Discounting the terminal value by N + 1 years. It is a value as at the end of year N, so it is discounted N years, like the year-N cash flow.</li></ul></div>"""))

    P.append(page(5, N, name, f"""<div class="kick">Step 3</div>{h1("The discount rate, a worked WACC.")}
<p class="lead">WACC is the return the company's debt and equity holders require, weighted by how much of each the
company uses. It is the right rate for unlevered cash flow because that cash flow belongs to both groups.</p>
<div class="formula">WACC = E/(D+E) &times; cost of equity + D/(D+E) &times; cost of debt &times; (1 &minus; tax rate)</div>
<div class="two"><div><h2>Inputs (illustrative)</h2>
<table><tr><th>Input</th><th class="n">Value</th></tr>
<tr><td>Risk-free rate</td><td class="n">{pct(W['rf'])}</td></tr><tr><td>Levered beta</td><td class="n">{W['beta']:.2f}</td></tr>
<tr><td>Equity risk premium</td><td class="n">{pct(W['erp'])}</td></tr><tr><td>Pre-tax cost of debt</td><td class="n">{pct(W['kd_pre'])}</td></tr>
<tr><td>Tax rate</td><td class="n">{pct(W['tax'],0)}</td></tr><tr><td>Equity, market value</td><td class="n">${m(W['E'],0)}m</td></tr>
<tr><td>Debt</td><td class="n">${m(W['D'],0)}m</td></tr></table></div>
<div><h2>Four steps</h2>
<div class="step"><div class="no">1</div><div><b>Cost of equity (CAPM)</b><br>{pct(W['rf'])} + {W['beta']:.2f} &times; {pct(W['erp'])} = <span class="t">{pct(W['ke'])}</span></div></div>
<div class="step"><div class="no">2</div><div><b>After-tax cost of debt</b><br>{pct(W['kd_pre'])} &times; (1 &minus; {pct(W['tax'],0)}) = <span class="t">{pct(W['kd_post'])}</span></div></div>
<div class="step"><div class="no">3</div><div><b>Weights at market value</b><br>{m(W['E'],0)} / {m(W['E']+W['D'],0)} = {pct(W['we'],0)} equity, {pct(W['wd'],0)} debt</div></div>
<div class="step"><div class="no">4</div><div><b>Blend</b><br>{pct(W['we'],0)} &times; {pct(W['ke'])} + {pct(W['wd'],0)} &times; {pct(W['kd_post'])} = <span class="t">{pct(W['wacc'])}</span></div></div></div></div>
<h2>Where beta comes from for a private company</h2>
<p>A private company has no share price, so it has no beta of its own. Take the levered betas of comparable public companies,
strip out each one's debt, take the median, then put back the debt of the company you are valuing.</p>
<div class="formula" style="font-size:11.5pt">Unlevered beta = levered beta / (1 + (1 &minus; t) &times; D/E)</div>
<p>With the inputs above: {W['beta']:.2f} / (1 + {1-W['tax']:.2f} &times; {W['D']/W['E']:.2f}) = {W['beta_u']:.2f}. Relevering at a
different debt-to-equity ratio runs the same formula the other way.</p>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Weighting equity at book value. Use the market value of equity (share price &times; diluted shares).
Book value of debt is usually an acceptable stand-in for its market value unless the debt trades far from par.</p></div>"""))

    P.append(page(6, N, name, f"""<div class="kick">Steps 4 and 5</div>{h1("From enterprise value to a share price.")}
<p class="lead">The DCF gives enterprise value: the value of the operations to every capital provider. To reach what
shareholders own, take away every claim that ranks ahead of them and add back anything valuable that the cash flows left out.</p>
<div class="two"><div><h2>The bridge (illustrative, $m)</h2>
<table><tr><td>Enterprise value</td><td class="n">{m(B['ev'])}</td></tr>
<tr><td>Less: debt</td><td class="n">{m(-B['debt'])}</td></tr><tr><td>Plus: cash</td><td class="n">{m(B['cash'],sign=True)}</td></tr>
<tr><td>Less: preferred stock</td><td class="n">{m(-B['pref'])}</td></tr><tr><td>Less: non-controlling interests</td><td class="n">{m(-B['nci'])}</td></tr>
<tr><td>Plus: equity investments</td><td class="n">{m(B['invest'],sign=True)}</td></tr>
<tr class="tot"><td>= Equity value</td><td class="n">{m(B['equity'])}</td></tr></table>
<p class="fine">Cash and equity investments are added back because the operating cash flows do not include the income they earn.</p></div>
<div><h2>Diluted shares (treasury stock method)</h2>
<p>{m(B['basic'],0)}m basic shares; {m(B['opts'],0)}m options with a ${B['strike']:.0f} strike; share price ${B['price']:.0f}.</p>
<table><tr><td>Exercise proceeds: {m(B['opts'],0)}m &times; ${B['strike']:.0f}</td><td class="n">${m(B['proceeds'],0)}m</td></tr>
<tr><td>Shares bought back: ${m(B['proceeds'],0)}m / ${B['price']:.0f}</td><td class="n">{m(B['repurchased'],0)}m</td></tr>
<tr><td>Net new shares: {m(B['opts'],0)}m &minus; {m(B['repurchased'],0)}m</td><td class="n">{m(B['net_new'],0)}m</td></tr>
<tr class="tot"><td>Diluted shares</td><td class="n">{m(B['diluted'],0)}m</td></tr></table>
<p>Value per share = ${m(B['equity'],0)}m / {m(B['diluted'],0)}m = <span class="t">${B['per_share']:.2f}</span></p></div></div>
<h2>Three rules for the share count</h2>
<ul><li><b>Options and warrants</b> count only if they are in the money, net of the shares the exercise money buys back.</li>
<li><b>Restricted stock units</b> have no strike price, so they count in full.</li>
<li><b>Convertible bonds</b> that are in the money count as shares, and then the bond is not subtracted as debt. Count one or the other, never both.</li></ul>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Dividing by basic shares. It overstates the value per share whenever there are in-the-money options,
RSUs or convertibles, and interviewers check for it.</p></div>"""))

    rows = "".join(
        f"<tr><td>{lab}</td>" + "".join(f'<td class="n">{f(yy)}</td>' for yy in y) + "</tr>"
        for lab, f in [("Revenue", lambda r: m(r['rev'])), ("Growth", lambda r: pct(D['growth'][r['y'] - 1], 0)),
                       ("EBIT (20% margin)", lambda r: m(r['ebit'])), ("Less tax at 25%", lambda r: m(-(r['ebit'] - r['nopat']))),
                       ("NOPAT", lambda r: m(r['nopat'])), ("Plus D&amp;A (4%)", lambda r: m(r['da'], sign=True)),
                       ("Less capex (5%)", lambda r: m(-r['capex'])), ("Less increase in NWC", lambda r: m(-r['dnwc']))])
    rows += '<tr class="tot"><td>Unlevered FCF</td>' + "".join(f'<td class="n">{m(r["ufcf"])}</td>' for r in y) + "</tr>"
    rows += "<tr><td>Discount factor at 8.5%</td>" + "".join(f'<td class="n">{r["df"]:.3f}</td>' for r in y) + "</tr>"
    rows += '<tr class="hl"><td><b>Present value</b></td>' + "".join(f'<td class="n"><b>{m(r["pv"])}</b></td>' for r in y) + "</tr>"
    P.append(page(7, N, name, f"""<div class="kick">Putting it together</div>{h1("A full worked example.")}
<p class="lead">Northfield Instruments is a fictional maker of lab equipment with ${m(D['rev0'],0)}m of revenue last year.
Every input below is illustrative, and every figure was computed and checked by script. $ in millions.</p>
<table><tr><th>Year</th>{''.join(f'<th class="n">{r["y"]}</th>' for r in y)}</tr>{rows}</table>
<div class="two"><div><h2>Terminal value and enterprise value</h2>
<table><tr><td>Sum of PV, years 1 to 5</td><td class="n">{m(D['sum_pv'])}</td></tr>
<tr><td>Terminal value: {m(y[-1]['ufcf'])} &times; 1.025 / (8.5% &minus; 2.5%)</td><td class="n">{m(D['tv'])}</td></tr>
<tr><td>PV of terminal value (&times; {y[-1]['df']:.3f})</td><td class="n">{m(D['pv_tv'])}</td></tr>
<tr class="tot"><td>Enterprise value</td><td class="n">{m(D['ev'])}</td></tr></table>
<p class="fine">Terminal value is {pct(D['tv_share'],0)} of enterprise value, and implies {D['implied_exit_multiple']:.1f}x year-5 EBITDA.</p></div>
<div><h2>Equity value and price</h2>
<table><tr><td>Enterprise value</td><td class="n">{m(D['ev'])}</td></tr>
<tr><td>Less net debt ({m(D['debt'],0)} debt &minus; {m(D['cash'],0)} cash)</td><td class="n">{m(-D['net_debt'])}</td></tr>
<tr class="tot"><td>Equity value</td><td class="n">{m(D['equity'])}</td></tr>
<tr><td>Diluted shares (m)</td><td class="n">{D['diluted']:.2f}</td></tr>
<tr class="tot"><td>Value per share</td><td class="n">${D['price']:.2f}</td></tr></table>
<p class="fine">{m(D['basic'],0)}m basic shares plus {m(D['opts'],0)}m options at a ${D['strike']:.0f} strike, by the treasury stock
method at the implied price. Solving price &times; ({m(D['basic'],0)} + {m(D['opts'],0)}) &minus; {m(D['opts'],0)} &times; {D['strike']:.0f} = equity value
avoids the circularity.</p></div></div>
<p class="fine">Assumptions: WACC {pct(D['wacc'])} (page 5), terminal growth {pct(D['g'])}, end-of-year discounting, working
capital at 10% of each year's revenue increase.</p>"""))

    P.append(page(8, N, name, f"""<div class="kick">What comes next</div>{h1("Eight follow-up questions.")}
<div class="two"><div>
{qa(1, "Why use unlevered free cash flow and WACC?", "The cash flow is available to all capital providers, so it is discounted at the blended return all of them require. The result is enterprise value, which is independent of how the company is financed.")}
{qa(2, "Why not just discount net income?", "Net income includes non-cash items, ignores capex and working capital, and is after interest, so it belongs to equity holders only. It is not cash and it mixes up the capital structure.")}
{qa(3, "How would a levered DCF differ?", "Use levered free cash flow (after interest and debt repayments) and discount at the cost of equity. The answer is equity value directly, so there is no net debt bridge.")}
{qa(4, "Which terminal value method is better?", "Neither on its own. Perpetuity growth rests on a long-run assumption; the exit multiple imports today's market mood. Run both and check each against the other's implied input, as on page 4.")}
</div><div>
{qa(5, "What happens if WACC rises by one point?", f"Value falls, and the terminal value falls most because it is furthest away and the WACC minus g denominator shrinks the gap. In the page 7 example, enterprise value drops from ${m(D['ev'],0)}m to ${m(D['ev_wacc_up'],0)}m, about {pct(-D['ev_wacc_up_pct'],0)}.")}
{qa(6, "Why is terminal value so large a share of the total?", f"It captures every year after the forecast, which is most of the company's life. In the example it is {pct(D['tv_share'],0)} of enterprise value. That is why the growth rate and the multiple deserve the most scrutiny.")}
{qa(7, "What is the mid-year convention?", f"It assumes cash arrives through the year rather than on the last day, so each flow is discounted half a year less. It raises value modestly: about {pct(D['ev_mid_pct'],0)} in the example.")}
{qa(8, "When would you not use a DCF?", "When cash flows cannot be forecast with any confidence (early-stage or deeply cyclical companies) and for banks and insurers, where debt is part of operations; there a dividend discount model or price to book is the usual tool.")}
</div></div>
<div class="box t"><p><b>How to handle a follow-up you do not know.</b> Say what you do know, reason out loud from the definition
(cash flow, risk, timing) and give a direction even if you cannot give a number. Interviewers mark the reasoning.</p></div>"""))

    P.append(page(9, N, name, f"""<div class="kick">Keep this page</div>{h1("The whole thing on one page.")}
<div class="sum two"><div>
<h2>The answer</h2><ol><li>Project unlevered FCF for five to ten years.</li><li>Terminal value: perpetuity growth or exit multiple.</li>
<li>Discount both at WACC.</li><li>Sum = enterprise value.</li><li>Less net debt and other claims, divide by diluted shares.</li></ol>
<h2>Unlevered free cash flow</h2><p>EBIT &times; (1 &minus; t) + D&amp;A &minus; capex &minus; increase in NWC</p>
<h2>Terminal value</h2><p>UFCF<sub>N</sub> &times; (1 + g) / (WACC &minus; g), or EBITDA<sub>N</sub> &times; multiple. Discount N years. Cross-check each against the other.</p>
<h2>WACC</h2><p>E/V &times; (r<sub>f</sub> + &beta; &times; ERP) + D/V &times; r<sub>d</sub> &times; (1 &minus; t), market-value weights.</p>
<p>Unlevered &beta; = &beta;<sub>L</sub> / (1 + (1 &minus; t) D/E)</p>
</div><div>
<h2>The bridge</h2><p>EV &minus; debt + cash &minus; preferred &minus; NCI + equity investments = equity value</p>
<h2>Diluted shares</h2><p>Treasury stock method for in-the-money options; RSUs in full; in-the-money converts as shares, not debt.</p>
<h2>Numbers to remember from the example</h2><ul><li>Terminal value {pct(D['tv_share'],0)} of EV</li>
<li>WACC +1 point: EV about {pct(D['ev_wacc_up_pct'],0).replace('-','&minus;')}</li><li>Mid-year convention: EV about +{pct(D['ev_mid_pct'],0)}</li></ul>
<h2>Red flags</h2><ul><li>Unlevered cash flow at the cost of equity</li><li>g at or above WACC</li><li>Book-value equity weights</li><li>Basic share count</li></ul>
</div></div>
<div class="box"><p><b>Next step.</b> The Technical Interview Playbook has the full DCF and valuation chapters with model answers.
Details at ib-interviews.pages.dev.</p></div>
<p class="fine">{DISCLAIMER} {EDITION}.</p>"""))
    return P


# =====================================================================================================================
# THREE STATEMENTS
# =====================================================================================================================


def walk_card(title, s, lines):
    rows = "".join(f'<div class="row"><b>{k}</b><div>{v}</div></div>' for k, v in lines)
    return f'<div class="walk"><h3>{title}</h3>{rows}</div>'


def statements_pages():
    name, N = "How the three statements link", 7
    P = []
    P.append(cover("Free starter guide · Accounting", "How the three statements link.",
                   "Trace one change through the income statement, cash flow statement and balance sheet without losing the thread.",
                   [("The sixty-second answer", "02"), ("The four links, and a method", "03"),
                    ("Six “what happens if” walk-throughs", "04"), ("Six follow-up questions", "06"),
                    ("The whole thing on one page", "07")]))

    svg = f"""<svg viewBox="0 0 520 170" width="100%" style="margin:2mm 0 3mm" font-family="Sans" font-size="11">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="{RED}"/></marker></defs>
<rect x="5" y="40" width="140" height="90" fill="#fff" stroke="{INK}" stroke-width="1.3"/>
<rect x="190" y="40" width="140" height="90" fill="#fff" stroke="{INK}" stroke-width="1.3"/>
<rect x="375" y="40" width="140" height="90" fill="#fff" stroke="{INK}" stroke-width="1.3"/>
<text x="75" y="62" text-anchor="middle" font-weight="600">Income statement</text>
<text x="260" y="62" text-anchor="middle" font-weight="600">Cash flow statement</text>
<text x="445" y="62" text-anchor="middle" font-weight="600">Balance sheet</text>
<text x="75" y="118" text-anchor="middle" fill="#555">Net income</text>
<text x="260" y="84" text-anchor="middle" fill="#555">Net income (top line)</text>
<text x="260" y="101" text-anchor="middle" fill="#555">Adjustments</text>
<text x="260" y="118" text-anchor="middle" fill="#555">Net change in cash</text>
<text x="445" y="84" text-anchor="middle" fill="#555">Cash</text>
<text x="445" y="101" text-anchor="middle" fill="#555">Other accounts</text>
<text x="445" y="118" text-anchor="middle" fill="#555">Retained earnings</text>
<path d="M146,114 C168,114 168,80 188,80" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#a)"/>
<path d="M331,114 C352,114 352,80 373,80" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#a)"/>
<path d="M331,97 L373,97" fill="none" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#a)"/>
<path d="M75,130 C75,165 445,165 445,124" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#a)"/>
<text x="260" y="22" text-anchor="middle" font-size="10" fill="#555">Four links: net income, adjustments, cash, retained earnings</text></svg>"""
    P.append(page(2, N, name, f"""<div class="kick">The answer</div>{h1("The sixty-second answer.")}
<p class="lead">"How do the three statements link?" is a first-round staple because every other accounting question
builds on it. The interviewer wants the links named in order, and a sense that you could trace any change through them.</p>
<span class="pill t">Say it like this</span>
<div class="box t"><p class="script">Net income at the bottom of the income statement is the first line of the cash flow
statement. The cash flow statement adjusts it for non-cash items such as depreciation and for changes in working capital,
then adds cash from investing and financing. The net change in cash flows into cash on the balance sheet. Net income, less
any dividends, also flows into retained earnings in shareholders' equity. And every adjustment on the cash flow statement
mirrors a change in a balance sheet account, so assets still equal liabilities plus equity.</p></div>
{svg}
<h2>Why it matters</h2>
<p>Every "what happens if" question on the next pages is the same four links applied to one event. Learn them once and you
can answer questions you have never seen.</p>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Saying "net income goes to the balance sheet" without naming retained earnings, or forgetting tax.
A $10 expense does not cut net income by $10; at a 25% tax rate it cuts it by $7.50.</p></div>"""))

    P.append(page(3, N, name, f"""<div class="kick">The mechanics</div>{h1("The four links, and a method.")}
<div class="two"><div>
<div class="step"><div class="no">1</div><div><b>Net income to the cash flow statement.</b> It is the starting line of cash from operations.</div></div>
<div class="step"><div class="no">2</div><div><b>Adjustments to the balance sheet.</b> Each non-cash item and working capital change on the cash flow statement matches a balance sheet account: depreciation reduces PP&amp;E, a rise in receivables increases receivables.</div></div>
<div class="step"><div class="no">3</div><div><b>Net change in cash to the balance sheet.</b> Ending cash on the cash flow statement is the cash line on the balance sheet.</div></div>
<div class="step"><div class="no">4</div><div><b>Net income to retained earnings.</b> Retained earnings rise by net income and fall by dividends.</div></div>
</div><div class="card"><span class="pill i">A method for any question</span>
<h3>1. Income statement</h3><p>Does the event touch revenue or an expense? If so, change pre-tax income, then multiply by (1 &minus; tax rate) for net income.</p>
<h3>2. Cash flow statement</h3><p>Start with the change in net income. Reverse anything non-cash. Adjust for working capital. Then add investing and financing flows. Total them for the change in cash.</p>
<h3>3. Balance sheet</h3><p>Cash moves by the cash flow total. Move the asset or liability the event touched. Retained earnings move by net income.</p>
<h3>4. Check</h3><p>Change in assets equals change in liabilities plus equity. If it does not, a link is missing; it is almost always tax or working capital.</p></div></div>
<h2>Working capital, the sign that catches people</h2>
<table><tr><th>Balance sheet change</th><th>Cash flow effect</th><th>Why</th></tr>
<tr><td>Asset up (receivables, inventory)</td><td class="r">Cash down</td><td>Cash went into the asset, or was never received.</td></tr>
<tr><td>Asset down</td><td class="t">Cash up</td><td>The asset turned into cash.</td></tr>
<tr><td>Liability up (payables, accrued expenses, deferred revenue)</td><td class="t">Cash up</td><td>You kept cash you owe, or were paid early.</td></tr>
<tr><td>Liability down</td><td class="r">Cash down</td><td>You paid what you owed.</td></tr></table>
<p class="fine">Assumptions on the next pages: tax at {pct(T,0)} (illustrative) and paid in cash in the same period; no dividends.
Every walk-through was checked by script to balance.</p>"""))

    s = S
    cards1 = [
        walk_card("1. Depreciation goes up by $10", s["dep"], [
            ("Income", f"Pre-tax income {m(-10,2)}; net income {m(s['dep']['ni'],2)}"),
            ("Cash flow", f"Net income {m(s['dep']['ni'],2)}, add back depreciation +10.00: cash <span class='chk'>{m(s['dep']['cash'],2,True)}</span>"),
            ("Balance sheet", f"Assets: PP&amp;E {m(-10,2)}, cash {m(s['dep']['cash'],2,True)} = {m(s['dep']['assets'],2)}. Equity: retained earnings {m(s['dep']['re'],2)}. <span class='chk'>Balances.</span>")]),
        walk_card("2. Buy $100 of inventory with cash", s["inv_buy"], [
            ("Income", "Nothing. Inventory is expensed only when it is sold."),
            ("Cash flow", "Increase in inventory: cash from operations <span class='chk'>&minus;100</span>"),
            ("Balance sheet", "Inventory +100, cash &minus;100. Total assets unchanged. <span class='chk'>Balances.</span>")]),
        walk_card("3. Inventory is written down by $20", s["writedown"], [
            ("Income", f"Pre-tax income &minus;20; net income {m(s['writedown']['ni'],0)}"),
            ("Cash flow", f"Net income {m(s['writedown']['ni'],0)}, add back the non-cash write-down +20: cash <span class='chk'>{m(s['writedown']['cash'],0,True)}</span>"),
            ("Balance sheet", f"Inventory &minus;20, cash +5 = assets {m(s['writedown']['assets'],0)}. Retained earnings {m(s['writedown']['re'],0)}. <span class='chk'>Balances.</span>")]),
    ]
    cards2 = [
        walk_card("4. $100 of revenue on credit", s["credit_sale"], [
            ("Income", f"Revenue +100; net income {m(s['credit_sale']['ni'],0,True)} after tax"),
            ("Cash flow", f"Net income +75, increase in receivables &minus;100: cash <span class='chk'>{m(s['credit_sale']['cash'],0)}</span> (the tax was paid, the customer has not)"),
            ("Balance sheet", f"Receivables +100, cash &minus;25 = assets +75. Retained earnings +75. <span class='chk'>Balances.</span>")]),
        walk_card("5. $10 of wages accrued but not yet paid", s["accrued"], [
            ("Income", f"Pre-tax income &minus;10; net income {m(s['accrued']['ni'],2)}"),
            ("Cash flow", f"Net income {m(s['accrued']['ni'],2)}, increase in accrued expenses +10.00: cash <span class='chk'>{m(s['accrued']['cash'],2,True)}</span>"),
            ("Balance sheet", f"Assets: cash +2.50. Liabilities: accrued expenses +10.00. Equity: retained earnings {m(s['accrued']['re'],2)}. Both sides +2.50. <span class='chk'>Balances.</span>")]),
        walk_card("6. Borrow $100 to buy equipment", s["debt_ppe"], [
            ("Income", "Nothing yet. Interest and depreciation start in later periods."),
            ("Cash flow", "Investing: capex &minus;100. Financing: new debt +100. Net change in cash <span class='chk'>0</span>"),
            ("Balance sheet", "PP&amp;E +100. Debt +100. <span class='chk'>Balances.</span>")]),
    ]
    P.append(page(4, N, name, f"""<div class="kick">Practice</div>{h1("Six walk-throughs, part one.")}
<p class="lead">Use the same order every time: income statement, cash flow statement, balance sheet, check. Tax at {pct(T,0)}.</p>
{''.join(cards1)}
<span class="pill t">Try it before you turn the page</span>
<div class="box t"><p><b>Depreciation goes up by $10, but the tax rate is {pct(_n.TRY['t'],0)}.</b> Work it through, then check:
net income falls by ${_n.TRY['ni']:.2f}, cash rises by ${_n.TRY['cash']:.2f} (the tax saving), PP&amp;E falls by $10, so assets fall by
${-_n.TRY['assets']:.2f}, and retained earnings fall by ${_n.TRY['ni']:.2f}. The only thing that changed is the tax rate, and it moved
every line except PP&amp;E.</p></div>"""))
    P.append(page(5, N, name, f"""<div class="kick">Practice</div>{h1("Six walk-throughs, part two.")}
<p class="lead">The last three involve working capital and financing, where the sign of each line matters most.</p>
{''.join(cards2)}
<div class="box t"><p><b>Year two of question 6.</b> Interviewers often continue: "Now the equipment depreciates by $10 a year
and the debt carries 10% interest." Pre-tax income falls by $20 (depreciation plus $10 of interest), net income by $15,
cash rises by $10 &minus; $15 = &minus;$5 after the depreciation add-back, PP&amp;E falls by $10, and retained earnings fall by $15.
Assets &minus;15, equity &minus;15.</p></div>"""))

    P.append(page(6, N, name, f"""<div class="kick">What comes next</div>{h1("Six follow-up questions.")}
{qa(1, "If you could see only one statement to judge a company, which would you pick?", "The cash flow statement. It shows whether the business actually produces cash, which accounting choices on the income statement can hide. Some interviewers prefer the balance sheet; either works if you give the reason.")}
{qa(2, "If you could see two, which two?", "The income statement and the balance sheet, from this year and last. With both balance sheets you can rebuild the cash flow statement from the changes in each account.")}
{qa(3, f"How does a ${DIV:.0f} dividend move through the statements?", f"Not on the income statement. Financing cash flow &minus;{DIV:.0f}, so cash &minus;{DIV:.0f}. On the balance sheet, cash &minus;{DIV:.0f} and retained earnings &minus;{DIV:.0f}. It balances.")}
{qa(4, "Why does more depreciation increase cash?", f"Depreciation is non-cash, but it is tax-deductible. A higher expense lowers the tax bill, so cash rises by the tax rate times the depreciation: {pct(T,0)} of $10 is ${s['dep']['cash']:.2f}.")}
{qa(5, "Can a profitable company run out of cash?", "Yes. Growth ties cash up in receivables and inventory, capex can exceed depreciation for years, and debt repayments are not on the income statement. Profit and cash part ways most in fast-growing businesses.")}
{qa(6, "Where does an impairment or write-down show up?", "As a non-cash expense on the income statement, added back on the cash flow statement, and as a lower asset on the balance sheet. Cash rises only by the tax saving, if the write-down is tax-deductible.")}
<div class="box r"><p><b>Common mistake on question 6.</b> Saying a write-down "has no cash impact" without qualification.
If it is deductible for tax, the tax saving is real cash. If it is not, say so; that is a strong answer.</p></div>"""))

    P.append(page(7, N, name, f"""<div class="kick">Keep this page</div>{h1("The whole thing on one page.")}
<div class="sum two"><div>
<h2>The four links</h2><ol><li>Net income starts the cash flow statement.</li><li>Every cash flow adjustment mirrors a balance sheet account.</li>
<li>Net change in cash goes to balance sheet cash.</li><li>Net income less dividends goes to retained earnings.</li></ol>
<h2>The method</h2><p>Income statement (after tax), then cash flow statement (reverse non-cash, adjust working capital, investing, financing), then balance sheet, then check that it balances.</p>
<h2>Working capital</h2><p>Asset up = cash down. Liability up = cash up.</p>
<h2>The tax shortcut</h2><p>A pre-tax change of X moves net income by X &times; (1 &minus; t). A non-cash expense of X raises cash by X &times; t.</p>
</div><div>
<h2>The six walk-throughs (t = 25%)</h2>
<table><tr><th>Event</th><th class="n">NI</th><th class="n">Cash</th></tr>
<tr><td>Depreciation +10</td><td class="n">{m(s['dep']['ni'],2)}</td><td class="n">{m(s['dep']['cash'],2,True)}</td></tr>
<tr><td>Buy inventory 100</td><td class="n">0</td><td class="n">{m(s['inv_buy']['cash'],0)}</td></tr>
<tr><td>Write-down 20</td><td class="n">{m(s['writedown']['ni'],0)}</td><td class="n">{m(s['writedown']['cash'],0,True)}</td></tr>
<tr><td>Credit sale 100</td><td class="n">{m(s['credit_sale']['ni'],0,True)}</td><td class="n">{m(s['credit_sale']['cash'],0)}</td></tr>
<tr><td>Accrued wages 10</td><td class="n">{m(s['accrued']['ni'],2)}</td><td class="n">{m(s['accrued']['cash'],2,True)}</td></tr>
<tr><td>Debt-funded capex 100</td><td class="n">0</td><td class="n">0</td></tr></table>
<h2>Red flags</h2><ul><li>Forgetting tax</li><li>Working capital with the wrong sign</li><li>Putting capex or debt on the income statement</li></ul>
</div></div>
<div class="box"><p><b>Next step.</b> The Technicals crash course takes these links into enterprise value, DCF, merger math and LBOs.
Details at ib-interviews.pages.dev.</p></div>
<p class="fine">{DISCLAIMER} {EDITION}.</p>"""))
    return P


# =====================================================================================================================
# WHY IB
# =====================================================================================================================


def why_pages():
    name, N = "Why investment banking?", 6
    P = []
    P.append(cover("Free fit starter · Fit", "Why investment banking?",
                   "A three-part structure for the question every interview opens with, plus what weak answers have in common.",
                   [("What the question is testing", "02"), ("Origin, fit, proof", "03"), ("Two worked examples", "04"),
                    ("Six follow-up questions", "05"), ("A worksheet for your own answer", "06")]))

    P.append(page(2, N, name, f"""<div class="kick">Before you answer</div>{h1("What the question is testing.")}
<p class="lead">It sounds like small talk. It is the first filter. In about a minute the interviewer decides whether you know
what the job is, whether you want it for reasons that will last, and whether you can tell a clear story under pressure.</p>
<div class="two">
<div class="card"><h3><span class="t">1.</span> A real reason</h3><p>Something specific happened that pointed you here. Not a general love of finance.</p></div>
<div class="card"><h3><span class="t">2.</span> You know the job</h3><p>Analysts build models, write materials and run processes on live deals. You can say that in plain words.</p></div>
<div class="card"><h3><span class="t">3.</span> Staying power</h3><p>The hours and the pace are known. They want evidence you have thought about that and still want in.</p></div>
<div class="card"><h3><span class="t">4.</span> A clear story</h3><p>Sixty to ninety seconds, three parts, one thread. The structure is itself a test of how you will present to a client.</p></div>
</div>
<h2>What weak answers have in common</h2>
<span class="pill r">Avoid</span>
<div class="box r"><ul>
<li><b>Money or prestige as the reason.</b> Both are true for many candidates and neither tells the interviewer anything about you.</li>
<li><b>"I love finance" with nothing behind it.</b> A claim without a moment or an action is the same answer every other candidate gives.</li>
<li><b>"The steep learning curve" as the whole answer.</b> Fine as one point, weak as the only one. Every demanding job has one.</li>
<li><b>A tour of your CV.</b> They have it. Pick the one or two moments that explain the choice.</li>
<li><b>Running past two minutes.</b> Length reads as a lack of judgement about what matters.</li>
<li><b>Flattering the firm.</b> Praise for the bank belongs in "why us", a different question (page 5).</li>
</ul></div>"""))

    P.append(page(3, N, name, f"""<div class="kick">The structure</div>{h1("Origin, fit, proof.")}
<p class="lead">Three parts, in this order, about a minute in total. Each part answers one thing the interviewer is testing.</p>
<div class="step"><div class="no">1</div><div><h3 style="margin-top:0">Origin <span class="fine">(about 15 seconds)</span></h3>
<p>One specific moment that pointed you at finance: a course, a job, a family business, a deal you read about and could not stop
reading about. Name it. Specific beats impressive.</p><p class="fine">Starter: "I first got interested when ..."</p></div></div>
<div class="step"><div class="no">2</div><div><h3 style="margin-top:0">Fit <span class="fine">(about 25 seconds)</span></h3>
<p>Why banking in particular, not finance in general. Connect what the job actually involves (building the analysis behind a
transaction, working with clients, learning fast across many companies) to what you have found you enjoy and do well.</p>
<p class="fine">Starter: "What draws me to banking specifically is ..."</p></div></div>
<div class="step"><div class="no">3</div><div><h3 style="margin-top:0">Proof <span class="fine">(about 20 seconds)</span></h3>
<p>What you have already done about it. Courses, a model you built, a society you ran, conversations with analysts, an internship.
This is what separates interest from intent.</p><p class="fine">Starter: "So I have ..." Then close in one line on where it leads: this role.</p></div></div>
<h2>Four rules that make the structure work</h2>
<div class="two"><ul><li><b>One thread.</b> The origin, the fit and the proof should be about the same thing.</li>
<li><b>Verbs, not adjectives.</b> "I built", "I asked", "I led", not "I am passionate".</li></ul>
<ul><li><b>About 150 words.</b> Write it out, then say it aloud with a timer.</li>
<li><b>Your own story.</b> The examples on the next page show the shape. Do not borrow their content.</li></ul></div>
<span class="pill t">Why this order works</span>
<div class="box t"><p>It mirrors how a good pitch is built: a hook, the argument, the evidence. Ending on proof leaves the
interviewer with your strongest fact, and it hands them an easy next question about something you have done.</p></div>"""))

    P.append(page(4, N, name, f"""<div class="kick">Worked examples</div>{h1("Two worked examples.")}
<p class="lead">Two fictional candidates with different routes in. Both answers are original and illustrative. Read them for
the shape, then write your own.</p>
<div class="card" style="margin-bottom:4mm"><span class="pill i">Example A: engineering student, no finance internship</span>
<p class="script" style="font-size:10.5pt">"I got interested in finance in my second year, when our design team had to justify a
budget to the faculty and I ended up building the cost model. I liked that the numbers decided the argument. What draws me to
banking specifically is that it is that work at full scale: you build the analysis behind a decision a company will live with
for years, and you do it across many companies, so you learn faster than almost anywhere. So I have taken corporate finance as
an elective, built a DCF of a listed industrial company that I talked through with two analysts at alumni events, and I run
the valuation sessions for our investment society. This role is the next step on that path."</p>
<p class="fine"><span class="t">Origin:</span> the cost model. <span class="t">Fit:</span> analysis behind decisions, breadth.
<span class="t">Proof:</span> elective, own DCF, analyst conversations, society. About 125 words.</p></div>
<div class="card"><span class="pill i">Example B: two years in audit, moving across</span>
<p class="script" style="font-size:10.5pt">"Two years into audit I worked on the year-end of a client that was being sold, and I
spent a month answering the buyer's due diligence questions. I realised I wanted to be on the other side of that table, asking
the questions and shaping the deal, not checking it after the fact. Banking is where that happens. My audit work gives me a
head start on reading accounts, and what I want now is the transaction work and the pace. So I have passed the first level of
a finance qualification, rebuilt the buyer's likely model of that deal from public information to test myself, and spoken with
four bankers who made the same move. I am ready to make it too."</p>
<p class="fine"><span class="t">Origin:</span> the sale process. <span class="t">Fit:</span> other side of the table.
<span class="t">Proof:</span> qualification, practice model, conversations. About 125 words.</p></div>
<span class="pill r">Common mistake</span>
<div class="box r"><p>Memorising an answer word for word. It sounds recited. Learn the three beats and the facts in each,
then say it slightly differently every time you practise.</p></div>"""))

    P.append(page(5, N, name, f"""<div class="kick">What comes next</div>{h1("Six follow-up questions.")}
<div class="two"><div>
{qa(1, "Why not consulting?", "Name the difference you care about, not a flaw in consulting. Banking is transaction work with a clear outcome and a financial core; consulting is broader operational advice. Tie it back to your origin.")}
{qa(2, "Why not go straight to private equity?", "Banking is where most people learn the modelling, the deal process and the sectors that the buy side hires for. Say you want that foundation and the breadth of seeing many deals, rather than investing on day one.")}
{qa(3, "Why our firm?", "Two or three specifics you could not say about every bank: a deal or sector focus that matches your story, the size of analyst classes, what people you spoke to told you. Never rankings alone.")}
</div><div>
{qa(4, "Why this group?", "For a coverage group, the sector and why it interests you. For a product group (M&amp;A, leveraged finance, restructuring), the type of work. Link it to your proof: something you built or followed.")}
{qa(5, "The hours are long. How do you feel about that?", "Acknowledge them plainly, then give evidence you have sustained heavy workloads before: exams, a job alongside study, a sport. Do not claim you will enjoy every late night; say why the work is worth it to you.")}
{qa(6, "Where do you see yourself in five years?", "Honest and in banking or close to it: an associate, or still learning on deals in a sector you care about. Avoid announcing an exit plan; it answers a question they did not ask.")}
</div></div>
<div class="box t"><p><b>The pattern behind all six.</b> Each follow-up tests whether your first answer was real. If your origin,
fit and proof are genuine and specific, every follow-up has an answer already inside them.</p></div>"""))

    lines = lambda n: "".join('<div class="lines"></div>' for _ in range(n))
    P.append(page(6, N, name, f"""<div class="kick">Your turn</div>{h1("A worksheet for your own answer.")}
<p class="lead">Print this page. Fill in each box in plain sentences, then read the whole thing aloud with a timer.</p>
<div class="ws"><h3>1. Origin: the moment that pointed you at finance</h3><p class="fine">What happened, when, and what you noticed.</p>{lines(2)}</div>
<div class="ws"><h3>2. Fit: why banking, not finance in general</h3><p class="fine">What part of the job connects to what you enjoy and do well.</p>{lines(3)}</div>
<div class="ws"><h3>3. Proof: what you have already done about it</h3><p class="fine">Two or three actions, each with a verb.</p>{lines(3)}</div>
<div class="ws"><h3>Check before you use it</h3>
<div class="two" style="gap:3mm"><ul style="margin-bottom:0"><li>Under 90 seconds out loud</li><li>One named, specific moment</li><li>No money or prestige as a reason</li></ul>
<ul style="margin-bottom:0"><li>Ends on proof, then this role</li><li>Same thread from start to end</li><li>Practised aloud at least five times</li></ul></div></div>
<div class="box"><p><b>Next step.</b> The behavioral question bank covers 120 fit questions with a structure and a worked example for each.
Details at ib-interviews.pages.dev.</p></div>
<p class="fine">{DISCLAIMER} {EDITION}.</p>"""))
    return P


GUIDES = [
    ("dcf", "walk-me-through-a-dcf.pdf", "Walk me through a DCF", dcf_pages),
    ("three-statements", "how-the-three-statements-link.pdf", "How the three statements link", statements_pages),
    ("why-ib", "why-investment-banking.pdf", "Why investment banking?", why_pages),
]


def build(only=None):
    from playwright.sync_api import sync_playwright
    results = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for slug, fname, title, fn in GUIDES:
            if only and slug not in only:
                continue
            out = ROOT / "products" / slug
            out.mkdir(parents=True, exist_ok=True)
            doc = f"<!doctype html><html><head><meta charset='utf-8'><title>{E(title)}</title><style>{CSS}</style></head><body>{''.join(fn())}</body></html>"
            assert "—" not in doc, f"em dash in {slug}"
            src = out / "source.html"
            src.write_text(doc)
            pg = br.new_page()
            pg.goto(src.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            # overflow check: no page's content may spill past its box or into the footer
            over = pg.evaluate("""() => [...document.querySelectorAll('.page')].map((p,i)=>{
                const f=p.querySelector('.ftr'); const lim=f?f.getBoundingClientRect().top:p.getBoundingClientRect().bottom;
                let maxb=0; p.querySelectorAll(':scope > *:not(.ftr):not(.hdr):not(.toc):not(.foot)').forEach(c=>{
                  const b=c.getBoundingClientRect().bottom; if(b>maxb) maxb=b;});
                return {i:i+1, spare: Math.round(lim-maxb)};})""")
            fonts = pg.evaluate("() => [...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style)")
            pdf = out / fname
            pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            results[slug] = dict(pdf=pdf, overflow=over, fonts=fonts)
        br.close()
    return results


if __name__ == "__main__":
    res = build(sys.argv[1:] or None)
    bad = False
    for slug, r in res.items():
        print(slug, r["pdf"].stat().st_size // 1024, "KB; fonts:", len(r["fonts"]))
        for o in r["overflow"]:
            flag = "  OVERFLOW" if o["spare"] < 4 else ""
            bad |= bool(flag)
            print(f"   page {o['i']}: {o['spare']}px spare{flag}")
    print("LAYOUT FAIL" if bad else "LAYOUT OK")
