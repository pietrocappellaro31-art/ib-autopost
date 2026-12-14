"""
Carousel bank C5 (docs/carousels-bank/plan.md): four Technical of the Day decks, one each for working capital, deferred
tax, stock comp and dividends, ready for the 08:00 ET slot and NOT queued (Backup Creator and Pietro decide).

posts.json already covers the sign of a change in NWC and the cash cycle (w1-12), collection days (reel-trial-pov-cash-
days), the deferred tax liability from faster tax depreciation (n1-05), NOLs (n2-17, reel-w7-nol-tax), whether stock
comp is a real expense and counting it once in a DCF (n1-20), the treasury stock method, and a dividend on the three
statements, the share price and EV (n1-14, reel-w2-dividend-myth, reel-w2-levels-16). The Reel script bank
(docs/scripts/bank/) holds the write-up DTL in a deal (sb-dd-goodwill), book vs tax ledgers (sb-deferred-tax), seller
add-backs (sb-adjusted-ebitda), payout ratio to P/E (sb-pause-payout-pe), the cash cycle (sb-kt-cash-cycle) and the
dividend recap (sb-dividend-recap). C5 takes the parts none of those covers (checked 14 Dec 2026 UTC against every
caption in posts.json, the C1 to C4 decks and the script bank):
  c5-nwc-growth      working capital  Sales up $100M. How much cash?       (forecast NWC as % of sales, the change)
  c5-dtl-terminal    deferred tax     Deferred tax in the DCF. Forever?    (add back in the forecast, zero in the TV)
  c5-sbc-comps       stock comp       Paid in stock. Looks cheaper?        (adjusted EBITDA and comps multiples)
  c5-payout-growth   dividends        Bigger dividend. Worth more?          (payout, growth, ROE vs cost of equity)

Every number is worked in numbers() and asserted in checks() (written to docs/carousels-bank/c5-checks.json); the decks
print the figures from there. All companies and amounts are invented (illustrative), assumptions stated on the slides.

    python3 build/bank_c5.py            render all four, check, write contact sheets and captions
    python3 build/bank_c5.py <slug>     one deck
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from bank_c1 import ST, cta, plain, recap, stake, step, svg  # noqa: E402
from bank_c2 import board_text, two_cards  # noqa: E402
from bank_c3 import board_rows, tline  # noqa: E402
from bank_c4 import make_art  # noqa: E402
from bank_lib import DECKS, INK, OUT, RED, TEAL, T, Deck, caption_check, contact_sheet  # noqa: E402
from bank_c1 import cover_bubble  # noqa: E402
from reel_film import GREEN, MUSTARD, _r, deal_room, factory, trading_floor, vault  # noqa: E402

SERIES = "Technical of the Day"
MUTE_INK = "#666"
BOARD = (560, 170, 800, 470)          # the same board position as deal_room / vault / factory


def money(x):
    """$50 or $33.33."""
    return f"${x:,.0f}" if abs(x - round(x)) < 1e-9 else f"${x:,.2f}"


# ------------------------------------------------------------------------------------------------ numbers

def numbers():
    n = {}
    # working capital: NWC held at 15% of revenue; revenue $1,000M to $1,100M; year-1 FCF pieces; $M
    n["rev0"], n["rev1"], n["nwc_pct"] = 1000, 1100, 15
    n["nwc0"] = n["rev0"] * n["nwc_pct"] // 100
    n["nwc1"] = n["rev1"] * n["nwc_pct"] // 100
    n["d_nwc"] = n["nwc1"] - n["nwc0"]
    n["ebit"], n["tax"] = 120, 25
    n["nopat"] = n["ebit"] * (100 - n["tax"]) // 100
    n["da"], n["capex"] = 40, 50
    n["ufcf"] = n["nopat"] + n["da"] - n["capex"] - n["d_nwc"]
    n["ufcf_wrong"] = n["nopat"] + n["da"] - n["capex"] - n["nwc1"]
    n["level_x"] = n["nwc1"] / n["d_nwc"]
    n["grow"] = {g: n["rev0"] * g // 100 * n["nwc_pct"] // 100 for g in (0, 10, 30)}   # cash used at 0%, 10%, 30% growth
    # deferred tax: EBIT $200M, 25% book tax, cash tax $40M (faster tax depreciation); terminal WACC 9%, growth 2%
    n["ebit2"] = 200
    n["book_tax"] = n["ebit2"] * n["tax"] // 100
    n["nopat2"] = n["ebit2"] - n["book_tax"]
    n["cash_tax"] = 40
    n["d_dtl"] = n["book_tax"] - n["cash_tax"]
    n["da2"], n["capex2"], n["dnwc2"] = 60, 80, 10
    n["ufcf2"] = n["nopat2"] + n["da2"] - n["capex2"] - n["dnwc2"] + n["d_dtl"]
    n["ufcf2_no"] = n["ufcf2"] - n["d_dtl"]
    n["wacc"], n["g"] = 9, 2
    n["tv_extra"] = n["d_dtl"] / ((n["wacc"] - n["g"]) / 100)
    # one $100M machine: books 10 years straight line, tax 5 years straight line (illustrative); DTL = gap x 25%
    n["book_dep"] = [10] * 10
    n["tax_dep"] = [20] * 5 + [0] * 5
    dtl, path = 0.0, []
    for b, t in zip(n["book_dep"], n["tax_dep"]):
        dtl += (t - b) * n["tax"] / 100
        path.append(dtl)
    n["dtl_path"] = path
    # stock comp: two invented companies, same business, EV $1,300M each, $130M of EBITDA before $30M of staff pay
    n["ev"], n["pre"], n["pay"] = 1300, 130, 30
    n["a_ebitda"] = n["pre"] - n["pay"]                    # pays in cash
    n["b_adj"] = n["pre"]                                  # pays in shares, adjusted EBITDA adds the stock comp back
    n["b_after"] = n["pre"] - n["pay"]                     # B's EBITDA after stock comp
    n["a_mult"] = n["ev"] / n["a_ebitda"]
    n["b_adj_mult"] = n["ev"] / n["b_adj"]
    n["b_after_mult"] = n["ev"] / n["b_after"]
    n["turns"] = n["a_mult"] - n["b_adj_mult"]
    n["mixed"] = n["a_mult"] * n["b_adj"]
    n["over"] = n["mixed"] - n["ev"]
    n["over_pct"] = n["over"] / n["ev"]
    # dividends: EPS next year $4, cost of equity 10%; growth = ROE x share kept; price = next dividend / (COE - g)
    n["eps"], n["coe"] = 4, 10
    n["ddm"] = {}
    for roe in (12, 10, 8):
        for payout in (50, 100):
            g = roe * (100 - payout) / 100
            dps = n["eps"] * payout / 100
            n["ddm"][f"{roe}-{payout}"] = dict(g=g, dps=dps, price=dps / ((n["coe"] - g) / 100))
    return n


N = numbers()


def checks():
    """Every figure the slides and captions print, asserted from the sums (a wrong figure stops the build)."""
    assert (N["nwc0"], N["nwc1"], N["d_nwc"]) == (150, 165, 15)
    assert N["nopat"] == 90 and N["ufcf"] == 65 and N["ufcf_wrong"] == -85 and N["level_x"] == 11
    assert N["grow"] == {0: 0, 10: 15, 30: 45}
    assert N["book_tax"] == 50 and N["nopat2"] == 150 and N["d_dtl"] == 10
    assert N["ufcf2"] == 130 and N["ufcf2_no"] == 120 and round(N["tv_extra"]) == 143
    assert sum(N["book_dep"]) == sum(N["tax_dep"]) == 100
    assert abs(N["dtl_path"][4] - 12.5) < 1e-9 and abs(N["dtl_path"][-1]) < 1e-9 and max(N["dtl_path"]) == 12.5
    assert N["a_ebitda"] == 100 and N["b_adj"] == 130 and N["b_after"] == 100
    assert N["a_mult"] == 13.0 and N["b_adj_mult"] == 10.0 and N["b_after_mult"] == 13.0 and N["turns"] == 3.0
    assert N["mixed"] == 1690 and N["over"] == 390 and round(N["over_pct"], 2) == .30
    p = {k: round(v["price"], 2) for k, v in N["ddm"].items()}
    assert p == {"12-50": 50.0, "12-100": 40.0, "10-50": 40.0, "10-100": 40.0, "8-50": 33.33, "8-100": 40.0}, p
    assert N["ddm"]["12-50"]["g"] == 6 and N["ddm"]["12-100"]["g"] == 0 and N["ddm"]["12-50"]["dps"] == 2
    c = {}
    for k, v in N.items():
        c[k] = v
    c["ddm"] = {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in N["ddm"].items()}
    c["tv_extra"] = round(N["tv_extra"], 4)
    c["over_pct"] = round(N["over_pct"], 4)
    c["grow"] = {str(k): v for k, v in N["grow"].items()}
    return c


CHECKS = checks()


def bar_v(x, base, w, v, px, col, top_label, bottom_label, bold=True):
    """A vertical bar with its value above and its label below."""
    h = v * px
    s = _r(x, base - h, w, max(h, 0.01), col, rx=4, sw=3) if v else f'<path d="M{x},{base} L{x + w},{base}" stroke="{col}" stroke-width="8"/>'
    s += T(x + w / 2, base - h - 16, top_label, 38, INK, "middle")
    s += ST(x + w / 2, base + 42, bottom_label, 28, INK, "middle", 700 if bold else 500)
    return s


# ------------------------------------------------------------------------------------------------ deck 1: NWC and growth

def deck_nwc_growth():
    slug = "c5-nwc-growth"
    SET, A = factory(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "REVENUE, $M")
        s += board_rows(MX, MY, MW, [("This year", f'{N["rev0"]:,}', INK), ("Next year", f'{N["rev1"]:,}', TEAL),
                                     ("NWC, % of sales", f'{N["nwc_pct"]}%', INK)], y0=150, dy=60)
        if show:
            s += f'<path d="M{MX + 50},{MY + 300} L{MX + MW - 50},{MY + 300}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 50, MY + 365, "Cash used", 46, INK, family="Sans", weight=600)
            s += T(MX + MW - 50, MY + 368, f'${N["d_nwc"]}M', 60, RED, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("How much", 46, INK), ("cash?", 56, RED)], 320)
    keys = ["wall", "board", "line", "floor", "bench"]
    art, st = make_art(slug, SET, keys, sheet, "modern_navy", "concern", think, MX, MY, MW, MH, "nw", head=8)

    d = Deck(slug, SERIES, 8, "NWC and growth")
    d.cover(art, "Sales up $100M. How much cash?", "Working capital")
    stake(d, "Growth needs cash first.",
          'Sell more and you carry more receivables and inventory before customers pay. The DCF charges the '
          '<span style="color:#5EC8B4">change in NWC</span>.', st)

    # slide 3: NWC as a % of sales, two years
    s = ST(30, 46, "NWC AT 15% OF REVENUE, $M (AN INVENTED COMPANY)", 22, RED)
    s += ST(600, 104, "YEAR 0", 24, MUTE_INK, "end") + ST(860, 104, "YEAR 1", 24, MUTE_INK, "end")
    s += ST(30, 170, "Revenue", 32, INK, weight=500) + T(600, 170, f'{N["rev0"]:,}', 44, INK, "end") + T(860, 170, f'{N["rev1"]:,}', 44, INK, "end")
    s += tline(196)
    s += ST(30, 256, "NWC (15% of revenue)", 32, INK, weight=500) + T(600, 256, f'{N["nwc0"]}', 44, INK, "end") + T(860, 256, f'{N["nwc1"]}', 44, TEAL, "end")
    s += f'<path d="M30,290 L890,290" stroke="{INK}" stroke-width="3"/>'
    s += ST(30, 360, "Change in NWC", 34, INK, weight=700) + T(860, 362, f'{N["d_nwc"]}', 60, RED, "end")
    s += ST(30, 400, f'{N["nwc1"]} - {N["nwc0"]}: cash tied up this year', 26, MUTE_INK, weight=500)
    step(d, "Forecast NWC as a % of sales.", svg(920, 430, s),
         f'Hold the {N["nwc_pct"]}% steady and NWC grows with revenue: {N["nwc0"]} to {N["nwc1"]}. The cash used is the '
         f'difference, ${N["d_nwc"]}M.', 70)

    # slide 4: change vs level in the FCF
    step(d, "Subtract the change, not the level.",
         two_cards(("THE CHANGE", [f'NOPAT {N["nopat"]} + D&amp;A {N["da"]}', f'- capex {N["capex"]}',
                                   f'- NWC change {N["d_nwc"]}', f'= FCF ${N["ufcf"]}M'], "#E9F1EF", TEAL),
                   ("THE LEVEL", [f'NOPAT {N["nopat"]} + D&amp;A {N["da"]}', f'- capex {N["capex"]}',
                                  f'- NWC balance {N["nwc1"]}', f'= FCF -${-N["ufcf_wrong"]}M'], "#F1ECE4", RED), h=290),
         f'The ${N["nwc0"]}M already in the business was paid for in earlier years. Only this year\'s increase is new cash.', 70)

    # slide 5: faster growth eats more cash
    base, px, w = 330, 5, 200
    s = ST(30, 46, "CASH TIED UP IN NWC NEXT YEAR, $M", 24, RED)
    for i, g in enumerate((0, 10, 30)):
        x = 70 + i * 290
        s += bar_v(x, base, w, N["grow"][g], px, [MUTE_INK, TEAL, RED][i], f'{N["grow"][g]}',
                   "Flat" if g == 0 else f"+{g}% sales")
    s += f'<path d="M40,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>'
    step(d, "Faster growth eats more cash.", svg(920, 400, f'<g transform="translate(0,6)">{s}</g>'),
         f'Same {N["nwc_pct"]}% of sales. Every extra dollar of revenue ties up {N["nwc_pct"]} cents before it comes back.', 74)
    plain(d, "Where the 15% comes from.",
          "NWC over revenue in the company's own past years. If it's steady, hold it. If you move it, have a reason.",
          mistake=f'Subtracting the whole ${N["nwc1"]}M balance. That\'s {N["level_x"]:.0f} times the real cash used, '
                  f'and ${N["ufcf"]}M of FCF becomes -${-N["ufcf_wrong"]}M.', size=74)
    recap(d, [f'Forecast NWC as a % of revenue: {N["nwc_pct"]}% of ${N["rev1"]:,}M = ${N["nwc1"]}M.',
              f'Subtract the change: ${N["nwc1"]}M - ${N["nwc0"]}M = ${N["d_nwc"]}M used.',
              f'FCF: {N["nopat"]} + {N["da"]} - {N["capex"]} - {N["d_nwc"]} = ${N["ufcf"]}M.',
              f'Grow 30% instead of 10% and NWC takes ${N["grow"][30]}M, not ${N["grow"][10]}M.'])
    cta(d, "The change, not the level.", "NWC as a % of sales, then subtract only this year's increase.",
        "Save this for your DCF round.")
    cap = f"""Sales go up $100M next year. How much cash does working capital eat? Not $165M. $15M.

Here's an invented company. Revenue grows from $1,000M to $1,100M, and net working capital (receivables and inventory, less payables) runs at 15% of revenue.

So NWC goes from $150M to $165M. You subtract the change, $15M, because the first $150M was paid for in earlier years. It's already sitting there.

Free cash flow that year: NOPAT $90M + D&A $40M - capex $50M - $15M = $65M. Take off the whole $165M balance by mistake and you've got -$85M.

Growth is what drives it. Flat sales? Nothing tied up. Grow 30% and the same company needs $45M.

You'll get a version of this in the DCF part of an investment banking interview, and it's an easy one to fumble.

Save it for your DCF round.

Send this to a friend who's building their first DCF.

#investmentbanking #ibinterview #financialmodeling #valuation"""
    alt = ("Drawn cover: a banker in a factory looks up at a board, revenue 1,000 this year and 1,100 next year, NWC "
           "15% of sales, thinking 'How much cash?'. The title asks: Sales up $100M. How much cash?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 2: DTL in the DCF

def deck_dtl_terminal():
    slug = "c5-dtl-terminal"
    SET, A = vault(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "FREE CASH FLOW, $M")
        s += board_rows(MX, MY, MW, [("NOPAT", f'{N["nopat2"]}', INK),
                                     ("D&amp;A, capex, NWC", f'{N["da2"] - N["capex2"] - N["dnwc2"]}', INK),
                                     ("Deferred tax", f'+{N["d_dtl"]}', TEAL)], y0=150, dy=60)
        if show:
            s += f'<path d="M{MX + 50},{MY + 300} L{MX + MW - 50},{MY + 300}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 50, MY + 365, "Terminal year", 44, INK, family="Sans", weight=600)
            s += T(MX + MW - 50, MY + 368, "+0", 60, RED, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("Every", 46, INK), ("year?", 56, RED)], 300)
    keys = ["wall", "board", "floor", "table"]
    art, st = make_art(slug, SET, keys, sheet, "modern_suit_f", "concern", think, MX, MY, MW, MH, "dt", head=6)

    d = Deck(slug, SERIES, 8, "Deferred tax in the DCF")
    d.cover(art, "Deferred tax in the DCF. Forever?", "DCF")
    stake(d, "Cash tax is lower, for now.",
          'When tax depreciation runs faster than the books\', the company pays less tax today. The DCF adds back the '
          '<span style="color:#5EC8B4">increase in deferred tax</span>.', st)

    rows = [("EBIT", f'{N["ebit2"]}', INK), (f'Tax at {N["tax"]}%', f'-{N["book_tax"]}', INK), ("NOPAT", f'{N["nopat2"]}', INK),
            ("+ D&amp;A", f'+{N["da2"]}', INK), ("- Capex", f'-{N["capex2"]}', INK), ("- Increase in NWC", f'-{N["dnwc2"]}', INK),
            ("+ Increase in deferred tax", f'+{N["d_dtl"]}', TEAL), ("Unlevered FCF", f'{N["ufcf2"]}', RED)]
    tb, y = ST(30, 44, "FORECAST YEAR, $M (AN INVENTED COMPANY)", 22, RED), 98
    for lab, val, col in rows:
        last = lab == "Unlevered FCF"
        if last:
            tb += f'<path d="M30,{y - 36} L890,{y - 36}" stroke="{INK}" stroke-width="3"/>'
        tb += ST(30, y, lab, 30, INK, weight=700 if last or col == TEAL else 500) + T(890, y, val, 38, col, "end")
        if not last:
            tb += tline(y + 14)
        y += 46
    step(d, "Add it back in the forecast.", svg(920, y - 10, tb),
         f'Tax at {N["tax"]}% is ${N["book_tax"]}M; cash tax is ${N["cash_tax"]}M. The ${N["d_dtl"]}M add-back gets FCF to the '
         'cash the company keeps.', 70)

    # slide 4: one machine, the gap reverses
    s = ST(30, 44, "ONE $100M MACHINE: DEPRECIATION, $M A YEAR", 22, RED)
    base, px = 240, 6
    for i, (b, t) in enumerate(zip(N["book_dep"], N["tax_dep"])):
        x = 70 + i * 82
        s += _r(x, base - b * px, 30, b * px, "#B9B2A6", rx=3, sw=2.4)
        if t:
            s += _r(x + 34, base - t * px, 30, t * px, TEAL, rx=3, sw=2.4)
        s += ST(x + 32, base + 32, str(i + 1), 24, INK, "middle", 600)
    s += f'<path d="M50,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>'
    s += _r(520, 62, 26, 26, "#B9B2A6", rx=3, sw=2.4) + ST(556, 84, "Books: 10", 24, INK, weight=600)
    s += _r(700, 62, 26, 26, TEAL, rx=3, sw=2.4) + ST(736, 84, "Tax: 20, then 0", 24, INK, weight=600)
    s += ST(30, base + 66, "YEAR", 20, MUTE_INK, weight=600)
    # the DTL balance
    top, k = 330, 7
    pts = " ".join(f'{70 + i * 82 + 32},{top + 100 - v * k:.1f}' for i, v in enumerate(N["dtl_path"]))
    s += ST(30, top, "DEFERRED TAX LIABILITY", 22, RED)
    s += f'<path d="M50,{top + 100} L890,{top + 100}" stroke="{INK}" stroke-width="2"/>'
    s += f'<polyline points="62,{top + 100} {pts}" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
    s += T(70 + 4 * 82 + 32, top + 100 - 12.5 * k - 16, "12.5", 32, RED, "middle")
    s += T(70 + 9 * 82 + 32, top + 100 - 14, "0", 32, RED, "middle")
    step(d, "But the gap reverses.", svg(920, top + 130, s),
         "Faster deductions now leave none later. Both books deduct $100M over the life; only the timing moves.", 76)

    # slide 5: the terminal value
    step(d, "In the terminal value, zero it.",
         two_cards(("CARRIED FOREVER", [f'+${N["d_dtl"]}M every year', "in the terminal year",
                                        f'${N["d_dtl"]}M / ({N["wacc"]}% - {N["g"]}%)', f'= +${N["tv_extra"]:.0f}M of value'],
                    "#F1ECE4", RED),
                   ("NORMALISED", [f'Tax at the full {N["tax"]}%', "deferred tax line: $0", "no value from", "a timing gap"],
                    "#E9F1EF", TEAL), h=290),
         "The terminal value is a steady state that runs forever. A timing gap doesn't, so tax it at the full rate.", 70)
    plain(d, "What to say.",
          "One line for each period, and why.",
          answer='"In the forecast I add back the increase in deferred tax. In the terminal year I tax at the full rate, '
                 'because the timing gap doesn\'t last forever."',
          mistake=f'Copying year 5\'s +${N["d_dtl"]}M into the terminal year: ${N["tv_extra"]:.0f}M of value from tax '
                  'that\'s only delayed.', size=80)
    recap(d, [f'Forecast: cash tax ${N["cash_tax"]}M vs ${N["book_tax"]}M at {N["tax"]}%, so add back ${N["d_dtl"]}M.',
              f'FCF: {N["nopat2"]} + {N["da2"]} - {N["capex2"]} - {N["dnwc2"]} + {N["d_dtl"]} = ${N["ufcf2"]}M.',
              "The gap reverses: faster tax deductions now, none later.",
              f'Terminal year: tax at {N["tax"]}%, deferred tax at $0. Not +${N["tv_extra"]:.0f}M.'])
    cta(d, "Delayed, not saved.", "Add the deferred tax back in the forecast. Tax the terminal year at the full rate.",
        "Save this for your DCF round.")
    cap = f"""Your DCF adds back deferred tax every year. Should the terminal value get it too? No, and here's the $143M reason.

An invented company: EBIT $200M, a 25% tax rate, so $50M of tax on paper. Tax depreciation runs faster than the books, so it pays $40M in cash this year.

In the forecast you add the $10M back: NOPAT $150M + D&A $60M - capex $80M - $10M more NWC + $10M deferred tax = $130M of free cash flow.

But the gap reverses. A machine deducted faster for tax has nothing left to deduct later, and then cash tax runs above book tax.

The terminal value assumes a steady state forever. Leave the +$10M in and, at a 9% WACC and 2% growth, it adds $10M / 7% = $143M of value from tax that's only delayed. Tax the terminal year at the full 25%.

You'll get this as a DCF follow-up in an investment banking interview.

Save it for your DCF round.

Send this to a friend who's prepping DCF questions.

#investmentbanking #ibinterview #dcf #accounting"""
    alt = ("Drawn cover: a banker in a vault looks up at a board of free cash flow, NOPAT 150, D&A, capex and NWC -30, "
           "deferred tax +10, thinking 'Every year?'. The title asks: Deferred tax in the DCF. Forever?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 3: SBC in comps

def deck_sbc_comps():
    slug = "c5-sbc-comps"
    SET, A = deal_room(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "SAME BUSINESS, EV $1,300M")
        s += board_rows(MX, MY, MW, [("A pays staff in cash", f'{N["a_mult"]:.1f}x', INK),
                                     ("B pays in shares", f'{N["b_adj_mult"]:.1f}x', TEAL)], y0=160, dy=66)
        if show:
            s += f'<path d="M{MX + 50},{MY + 260} L{MX + MW - 50},{MY + 260}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 50, MY + 330, "B after stock comp", 42, INK, family="Sans", weight=600)
            s += T(MX + MW - 50, MY + 334, f'{N["b_after_mult"]:.1f}x', 60, RED, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("B is", 46, INK), ("cheaper?", 56, RED)], 320)
    keys = ["wall", "board", "chairs", "floor", "table"]
    art, st = make_art(slug, SET, keys, sheet, "modern_grey", "concern", think, MX, MY, MW, MH, "sc", head=8)

    d = Deck(slug, SERIES, 8, "Stock comp in comps")
    d.cover(art, "Paid in stock. Looks cheaper?", "Comps")
    stake(d, "Stock comp is still pay.",
          'A company that pays staff in shares still pays them. If its adjusted EBITDA adds that back, the '
          '<span style="color:#5EC8B4">multiple looks lower</span>.', st)

    step(d, "Same business, two pay slips.",
         two_cards(("A PAYS IN CASH", [f'${N["pre"]}M before the pay', f'- ${N["pay"]}M in cash', f'EBITDA ${N["a_ebitda"]}M'],
                    "#F1ECE4", RED),
                   ("B PAYS IN SHARES", [f'${N["pre"]}M before the pay', f'- ${N["pay"]}M in shares',
                                         f'Adjusted EBITDA ${N["b_adj"]}M'], "#E9F1EF", TEAL), h=250),
         f'Two invented companies, same staff, same ${N["pay"]}M of pay. B\'s adjusted EBITDA adds its stock comp back.', 72)

    # slide 4: three bars of multiples
    s = ST(30, 46, f'EV / EBITDA, BOTH AT EV ${N["ev"]:,}M', 24, RED)
    sc, x0 = 42, 330
    for i, (lab, sub, v, col) in enumerate((("A", "cash pay", N["a_mult"], INK), ("B", "adjusted", N["b_adj_mult"], TEAL),
                                            ("B", "after stock comp", N["b_after_mult"], RED))):
        y = 90 + i * 104
        s += ST(30, y + 40, lab, 36, INK, weight=700) + ST(70, y + 40, sub, 28, INK, weight=500)
        s += _r(x0, y, v * sc, 64, col, rx=6, sw=3) + T(x0 + v * sc - 16, y + 46, f'{v:.1f}x', 38, "#fff", "end")
    step(d, "One looks 3 turns cheaper.", svg(920, 420, s),
         "Same business, same price. B only looks cheaper because one of its costs left the EBITDA line.", 76)

    s = (ST(30, 50, "A'S MULTIPLE ON B'S ADJUSTED EBITDA", 24, RED)
         + T(240, 170, f'{N["a_mult"]:.1f}x', 66, INK, "middle") + ST(240, 218, "A's multiple", 26, INK, "middle", 500)
         + T(450, 170, "x", 60, INK, "middle")
         + T(660, 170, f'${N["b_adj"]}M', 66, INK, "middle") + ST(660, 218, "B, adjusted", 26, INK, "middle", 500)
         + f'<path d="M30,250 L890,250" stroke="{INK}" stroke-width="3"/>'
         + T(300, 340, f'${N["mixed"]:,.0f}M', 80, RED, "middle")
         + T(660, 340, f'vs ${N["ev"]:,}M', 50, INK, "middle")
         + ST(460, 390, f'+${N["over"]:,.0f}M, {N["over_pct"] * 100:.0f}% too high', 30, RED, "middle", 700))
    step(d, "Mix them and you're $390M off.", svg(920, 420, s),
         "A multiple on EBITDA after stock comp, applied to an EBITDA that adds it back, values B 30% too high.", 72)
    plain(d, "One definition, every company.",
          "Take stock comp out of every company's EBITDA. Or add it back for all of them and count the dilution in "
          "diluted shares.",
          mistake="Taking each company's adjusted EBITDA as reported. Companies choose their own add-backs, so check "
                  "what's in each one.", size=74)
    recap(d, [f'Stock comp is pay: ${N["pay"]}M in shares costs what ${N["pay"]}M in cash does.',
              f'Adding it back: B at {N["b_adj_mult"]:.1f}x vs A at {N["a_mult"]:.1f}x. Same business.',
              f'After stock comp both are {N["a_mult"]:.1f}x.',
              f'Mixing definitions: {N["a_mult"]:.1f}x x ${N["b_adj"]}M = ${N["mixed"]:,.0f}M, ${N["over"]:,.0f}M too high.'])
    cta(d, "Pay is pay.", "Treat stock comp the same way for every company in the comp set.",
        "Save this for your comps round.")
    cap = f"""Two companies, same business, same price. One pays staff in stock and looks 3 turns cheaper. Is it?

No. An invented example: both earn $130M before $30M of staff pay, and both have an enterprise value of $1,300M.

A pays in cash, so EBITDA is $100M and the multiple is 13.0x. B pays in shares, and its adjusted EBITDA adds the stock comp back to $130M, which makes it 10.0x.

Take the stock comp out and B is 13.0x too, because $30M of shares costs B's owners what $30M of cash costs A's.

Mix the two definitions, A's 13.0x on B's $130M, and you value B at $1,690M. That's $390M (30%) too high.

The fix in a comp set is one rule for every company: EBITDA after stock comp, or add it back everywhere and count the dilution in diluted shares. It's a valuation question in investment banking interviews, and it matters most where stock comp is big.

Save it for your comps round.

Send this to a friend who's building a tech comp set.

#investmentbanking #ibinterview #valuation #financeinterview"""
    alt = ("Drawn cover: a banker in a deal room looks up at a board, same business, EV $1,300M, A pays staff in cash "
           "13.0x, B pays in shares 10.0x, thinking 'B is cheaper?'. The title asks: Paid in stock. Looks cheaper?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 4: payout and growth

def deck_payout_growth():
    slug = "c5-payout-growth"
    SET, A = trading_floor(hero_x=1000, board=BOARD)
    MX, MY, MW, MH = A["screen"]
    D = N["ddm"]

    def sheet(show):
        s = _r(MX + 20, MY + 20, MW - 40, MH - 40, "#FBF7EE", rx=10, sw=4)
        s += board_text(MX, MY, MW, "PAY OUT 50% OR 100%?")
        s += board_rows(MX, MY, MW, [("EPS next year", f'${N["eps"]:.2f}', INK), ("Cost of equity", f'{N["coe"]}%', INK),
                                     ("ROE", "12%", TEAL)], y0=150, dy=58, size=40, vsize=44)
        if show:
            s += f'<path d="M{MX + 50},{MY + 290} L{MX + MW - 50},{MY + 290}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 50, MY + 360, "Share price", 42, INK, family="Sans", weight=600)
            s += T(MX + MW - 50, MY + 362, f'{money(D["12-50"]["price"])} vs {money(D["12-100"]["price"])}', 54, RED, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("Worth", 46, INK), ("more?", 56, RED)], 300)
    keys = ["wall", "row", "board", "floor"]
    art, st = make_art(slug, SET, keys, sheet, "modern_suit_f2", "shrug", think, MX, MY, MW, MH, "pg", head=6, brow=1)

    d = Deck(slug, SERIES, 8, "Payout and growth")
    d.cover(art, "Bigger dividend. Worth more?", "Dividends")
    stake(d, "A dividend is profit not reinvested.",
          'Every dollar paid out stops growing the business. So it depends on what the company earns on what it keeps: '
          '<span style="color:#5EC8B4">its ROE</span>.', st)

    # slide 3: growth from what you keep
    s = ST(30, 46, "GROWTH = ROE x SHARE OF EARNINGS KEPT", 24, RED)
    for i, (payout, lab) in enumerate(((50, "Pay out 50%"), (100, "Pay out 100%"))):
        y = 90 + i * 150
        g = D[f"12-{payout}"]["g"]
        s += ST(30, y + 4, lab, 28, INK, weight=700)
        paid = 400 * payout / 100
        s += _r(30, y + 24, paid, 70, RED, rx=6, sw=3) + ST(30 + paid / 2, y + 70, f'${N["eps"] * payout / 100:.0f} paid', 28, "#fff", "middle", 700)
        if payout < 100:
            s += _r(30 + paid, y + 24, 400 - paid, 70, TEAL, rx=6, sw=3)
            s += ST(30 + paid + (400 - paid) / 2, y + 70, f'${N["eps"] * (100 - payout) / 100:.0f} kept', 28, "#fff", "middle", 700)
        s += T(890, y + 72, f'12% x {100 - payout}% = {g:.0f}%', 40, TEAL if g else RED, "end")
    s += ST(30, 400, f'Of ${N["eps"]:.2f} of earnings per share next year (invented)', 24, MUTE_INK, weight=500)
    step(d, "Growth comes from what you keep.", svg(920, 430, s),
         "Earnings kept and reinvested at a 12% return grow the next year's earnings. Pay everything out and growth stops.", 70)

    # slide 4: the dividend discount model
    a, b = D["12-50"], D["12-100"]
    s = (ST(30, 50, "PRICE = NEXT DIVIDEND / (COST OF EQUITY - GROWTH)", 22, RED)
         + ST(30, 140, "Pay out 50%", 32, INK, weight=600) + T(520, 140, f'${a["dps"]:.0f} / (10% - {a["g"]:.0f}%)', 42, INK, "middle")
         + T(890, 140, money(a["price"]), 50, TEAL, "end") + tline(170)
         + ST(30, 240, "Pay out 100%", 32, INK, weight=600) + T(520, 240, f'${b["dps"]:.0f} / (10% - {b["g"]:.0f}%)', 42, INK, "middle")
         + T(890, 240, money(b["price"]), 50, RED, "end") + tline(270))
    step(d, "Value it on its dividends.", svg(920, 300, s),
         f'With a 12% ROE, the bigger dividend cuts the share price from {money(a["price"])} to {money(b["price"])}. '
         'Invented numbers, steady growth forever.', 76)

    # slide 5: it flips with ROE
    s = (ST(30, 50, "SHARE PRICE, COST OF EQUITY 10%", 24, RED)
         + ST(60, 110, "ROE", 24, MUTE_INK, weight=700) + ST(520, 110, "PAY OUT 50%", 24, MUTE_INK, "middle", 700)
         + ST(790, 110, "PAY OUT 100%", 24, MUTE_INK, "middle", 700)
         + f'<path d="M30,128 L890,128" stroke="{INK}" stroke-width="3"/>')
    for i, roe in enumerate((12, 10, 8)):
        y = 200 + i * 86
        p50, p100 = D[f"{roe}-50"]["price"], D[f"{roe}-100"]["price"]
        c50 = TEAL if p50 > p100 + 1e-9 else MUTE_INK if abs(p50 - p100) < 1e-9 else INK
        c100 = TEAL if p100 > p50 + 1e-9 else MUTE_INK if abs(p50 - p100) < 1e-9 else INK
        s += T(60, y, f"{roe}%", 46, INK) + T(520, y, money(p50), 46, c50, "middle") + T(790, y, money(p100), 46, c100, "middle")
        s += ST(170, y - 4, ["above", "equal", "below"][i], 26, MUTE_INK, weight=500)
        if i < 2:
            s += tline(y + 30)
    s += f'<path d="M30,{200 + 2 * 86 + 30} L890,{200 + 2 * 86 + 30}" stroke="{INK}" stroke-width="3"/>'
    step(d, "It flips with ROE.", svg(920, 440, s),
         "Keep the cash only if it earns more than shareholders ask for, the 10% cost of equity. Higher price in teal.", 80)
    plain(d, "What to say.", "It depends, and you can say on what in one breath.",
          answer='"It depends on ROE against the cost of equity. If the company earns more than that on what it keeps, '
                 'a bigger dividend lowers the value. If less, it raises it."',
          mistake='"Bigger dividend, higher price." Cash paid out is cash that would have earned the ROE.', size=80)
    recap(d, [f'Growth = ROE x share kept: 12% x 50% = 6%.',
              f'Price = next dividend / (cost of equity - growth): ${a["dps"]:.0f} / 4% = {money(a["price"])}.',
              f'Pay out 100%: ${b["dps"]:.0f} / 10% = {money(b["price"])}.',
              "ROE above the cost of equity: keep more. Below: pay more. Equal: it doesn't matter."])
    cta(d, "Keep it if it earns more.", "Compare ROE with the cost of equity before you call a dividend good news.",
        "Save this for your valuation round.")
    cap = f"""A company doubles its dividend. Is the stock worth more? Only if its ROE is below its cost of equity.

Let's say (invented numbers) it'll earn $4 a share next year, its shareholders want 10% a year, and it earns 12% on whatever profit it keeps. That 12% is the ROE.

Pay out 50%: it keeps $2, so earnings grow 12% x 50% = 6% a year. The dividend discount model gives you $2 / (10% - 6%) = $50.

Pay out 100%: nothing reinvested, no growth. $4 / 10% = $40.

So here the bigger dividend costs you $10 a share. The cash it keeps earns 12%, and you only asked for 10%.

Drop the ROE to 8% and the answer flips: $33.33 at 50%, $40 at 100%. At exactly 10%? Both come to $40.

It's a good valuation follow-up in an investment banking interview, and worth knowing cold if FIG is on your list.

Save it for your valuation round.

Send this to a friend who's prepping for valuation questions.

#investmentbanking #ibinterview #valuation #dividends"""
    alt = ("Drawn cover: a banker on a trading floor shrugs at a board, pay out 50% or 100%?, EPS next year $4.00, cost "
           "of equity 10%, ROE 12%, thinking 'Worth more?'. The title asks: Bigger dividend. Worth more?")
    return d, cap, alt


BUILDERS = {"c5-nwc-growth": deck_nwc_growth, "c5-dtl-terminal": deck_dtl_terminal,
            "c5-sbc-comps": deck_sbc_comps, "c5-payout-growth": deck_payout_growth}


def run(slugs):
    report = {}
    for slug in slugs:
        d, cap, alt = BUILDERS[slug]()
        paths, problems = d.render()
        problems += [f"caption: {p}" for p in caption_check(cap)]
        out = DECKS / slug
        (out / "caption.txt").write_text(cap + "\n")
        (out / "alt.txt").write_text(alt + "\n")
        contact_sheet(paths, OUT / slug / "contact.jpg")
        report[slug] = dict(slides=len(paths), drawn=sorted(set(d.drawn)), problems=problems,
                            hook_chars=len(cap.split("\n")[0]))
        print(slug, json.dumps(report[slug]))
    return report


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a in BUILDERS] or list(BUILDERS)
    rep = run(args)
    path = DECKS.parent / "c5-checks.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    old.update(dict(checks=CHECKS, decks={**old.get("decks", {}), **rep}))
    path.write_text(json.dumps(old, indent=1) + "\n")
