"""
Carousel bank C3 (docs/carousels-bank/plan.md): four Technical of the Day decks, one each for comps, precedents, M&A
and WACC, ready for the 08:00 ET slot and NOT queued (Backup Creator and Pietro decide).

posts.json already covers the comp set (w1-09), WACC term by term (w1-03), the cost of debt (n2-11), beta (n1-08), the
premium (w1-10), accretion in an all-stock deal (n1-04, reel-w2-accretion-dilution), the merger model walk (n2-19),
synergy types (n1-17), cash or stock (n3-11) and comps against deals (reel-w6-comps-deals). C3 takes the parts no
caption covers (checked 13 Dec 2026 against every caption in posts.json: no LTM, no offer-to-multiple, no break-even
synergies, no buyer's-or-target's WACC):
  c3-ltm-ebitda           comps        How do you get LTM EBITDA?
  c3-deal-multiple        precedents   Offer $25 a share. What's the multiple?
  c3-breakeven-synergies  M&A          Dilutive deal. How much synergy fixes it?
  c3-whose-wacc           WACC         Buyer's WACC or the target's?

Every number is worked in numbers() and asserted in checks() (written to docs/carousels-bank/c3-checks.json); the decks
print the figures from there. All companies and amounts are invented (illustrative), assumptions stated on the slides.

    python3 build/bank_c3.py            render all four, check, write contact sheets and captions
    python3 build/bank_c3.py <slug>     one deck
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from bank_c1 import (COVER_BOX, PDROP, PSCALE, PX, STAKE_BOX, ST, board_layers, cover_bubble, cover_cam, cta,  # noqa: E402
                     plain, recap, stake, stake_cam, step, svg)
from bank_c2 import board_text, boxes_row, two_cards  # noqa: E402
from bank_lib import (DECKS, INK, OUT, RED, TEAL, T, Deck, caption_check, contact_sheet, crop, person, still)  # noqa: E402
from reel_film import GREEN, MUSTARD, _r, deal_room, factory, trading_floor, vault  # noqa: E402

SERIES = "Technical of the Day"
MUTE_INK = "#666"
BOARD = (560, 170, 800, 470)          # the same board position as deal_room / vault / factory


# ------------------------------------------------------------------------------------------------ numbers

def numbers():
    n = {}
    # LTM: fiscal year = calendar year; latest filing is the third quarter (nine months to 30 Sep 2026); $M
    n["fy25"], n["ytd26"], n["ytd25"] = 80, 66, 60
    n["ltm"] = n["fy25"] + n["ytd26"] - n["ytd25"]
    n["ltm_ev"] = 860
    n["mult_fy"] = n["ltm_ev"] / n["fy25"]
    n["mult_ltm"] = n["ltm_ev"] / n["ltm"]
    n["ltm_months"] = 12 - 9 + 9                     # Oct to Dec 2025 left after taking off Jan to Sep 2025, plus Jan to Sep 2026
    n["wrong_months"] = 12 + 9                       # full year plus year to date, nothing taken off
    # precedent: offer $25 a share, 40M diluted shares, debt $400M, cash $100M, target LTM EBITDA $100M, price before
    # the offer $20 (the undisturbed price); $M
    n["offer"], n["shares"], n["debt"], n["cash"], n["t_ebitda"], n["undisturbed"] = 25, 40, 400, 100, 100, 20
    n["offer_eq"] = n["offer"] * n["shares"]
    n["deal_ev"] = n["offer_eq"] + n["debt"] - n["cash"]
    n["deal_mult"] = n["deal_ev"] / n["t_ebitda"]
    n["wrong_eq_mult"] = n["offer_eq"] / n["t_ebitda"]
    n["wrong_old_ev"] = n["undisturbed"] * n["shares"] + n["debt"] - n["cash"]
    n["wrong_old_mult"] = n["wrong_old_ev"] / n["t_ebitda"]
    n["premium"] = n["offer"] / n["undisturbed"] - 1
    # break-even synergies: buyer NI $200M, 100M shares at $30; target NI $30M bought for $600M, all stock at $30,
    # no fees, no new D&A; tax 25%; $M and M shares
    n["b_ni"], n["b_sh"], n["b_px"], n["t_ni"], n["price"], n["tax"] = 200, 100, 30, 30, 600, .25
    n["b_eps"] = n["b_ni"] / n["b_sh"]
    n["new_sh"] = n["price"] / n["b_px"]
    n["pf_sh"] = n["b_sh"] + n["new_sh"]
    n["pf_ni"] = n["b_ni"] + n["t_ni"]
    n["pf_eps"] = n["pf_ni"] / n["pf_sh"]
    n["dilution"] = n["pf_eps"] / n["b_eps"] - 1
    n["need_ni"] = n["b_eps"] * n["pf_sh"]
    n["syn_after"] = n["need_ni"] - n["pf_ni"]
    n["syn_pre"] = n["syn_after"] / (1 - n["tax"])
    n["pf_eps_syn"] = (n["pf_ni"] + n["syn_pre"] * (1 - n["tax"])) / n["pf_sh"]
    n["syn_naive_after"] = n["syn_after"] * (1 - n["tax"])   # $10M pre-tax only adds $7.5M
    # whose WACC: target FCF next year $50M, growing 2% forever; buyer WACC 7%, target WACC 10%; $M
    n["fcf1"], n["g"], n["w_buyer"], n["w_target"] = 50, .02, .07, .10
    n["v_buyer"] = n["fcf1"] / (n["w_buyer"] - n["g"])
    n["v_target"] = n["fcf1"] / (n["w_target"] - n["g"])
    n["v_gap"] = n["v_buyer"] - n["v_target"]
    n["v_gap_pct"] = n["v_buyer"] / n["v_target"] - 1
    return n


N = numbers()


def checks():
    """Every figure the slides and captions print, asserted from the sums (a wrong figure stops the build)."""
    c = {}
    assert N["ltm"] == 86 and N["ltm_months"] == 12 and N["wrong_months"] == 21
    assert round(N["mult_fy"], 2) == 10.75 and round(N["mult_ltm"], 1) == 10.0
    assert N["offer_eq"] == 1000 and N["deal_ev"] == 1300 and N["deal_mult"] == 13.0
    assert N["wrong_eq_mult"] == 10.0 and N["wrong_old_ev"] == 1100 and N["wrong_old_mult"] == 11.0
    assert round(N["premium"], 2) == .25
    assert N["b_eps"] == 2.0 and N["new_sh"] == 20 and N["pf_sh"] == 120 and N["pf_ni"] == 230
    assert round(N["pf_eps"], 2) == 1.92 and round(N["dilution"] * 100, 1) == -4.2
    assert N["need_ni"] == 240 and N["syn_after"] == 10 and round(N["syn_pre"], 1) == 13.3
    assert abs(N["pf_eps_syn"] - 2.0) < 1e-9 and N["syn_naive_after"] == 7.5
    assert round(N["v_buyer"]) == 1000 and round(N["v_target"]) == 625
    assert round(N["v_gap"]) == 375 and round(N["v_gap_pct"] * 100) == 60
    for k, v in N.items():
        c[k] = round(v, 4) if isinstance(v, float) else v
    return c


CHECKS = checks()


# ------------------------------------------------------------------------------------------------ shared bits

def board_rows(MX, MY, MW, rows, y0=150, dy=58, size=42, vsize=46):
    """Label left, value right, on a cream board: [(label, value, colour)]."""
    s = ""
    for i, (k, v, c) in enumerate(rows):
        y = MY + y0 + i * dy
        s += T(MX + 50, y, k, size, INK, family="Sans", weight=500) + T(MX + MW - 50, y, v, vsize, c, anchor="end")
    return s


def arrow(x0, y, x1, col=INK):
    return (f'<path d="M{x0},{y} L{x1 - 4},{y}" stroke="{col}" stroke-width="5"/>'
            f'<path d="M{x1 - 18},{y - 12} L{x1 - 4},{y} L{x1 - 18},{y + 12}" fill="none" stroke="{col}" stroke-width="5"/>')


def tline(y):
    return f'<path d="M30,{y} L890,{y}" stroke="#DDD" stroke-width="1.5"/>'


# ------------------------------------------------------------------------------------------------ deck 1: LTM EBITDA

def deck_ltm():
    slug = "c3-ltm-ebitda"
    SET, A = trading_floor(hero_x=1000, board=BOARD)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = _r(MX + 20, MY + 20, MW - 40, MH - 40, "#FBF7EE", rx=10, sw=4)
        s += board_text(MX, MY, MW, "EBITDA, $M")
        s += board_rows(MX, MY, MW, [("FY 2025", f'{N["fy25"]}', INK), ("9 months 2026", f'{N["ytd26"]}', TEAL),
                                     ("9 months 2025", f'{N["ytd25"]}', MUTE_INK)])
        if show:
            s += f'<path d="M{MX + 50},{MY + 290} L{MX + MW - 50},{MY + 290}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 50, MY + 350, "LTM =", 52, INK) + T(MX + MW - 50, MY + 350, f'{N["ltm"]}', 60, RED, anchor="end")
        return s
    wm = person("lt1", "modern_suit_f", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=6)
    think = cover_bubble(MX, MY, MW, MH, [("Last 12", 50, INK), ("months?", 54, RED)], 330)
    keys = ["wall", "row", "board", "floor"]   # no hero desk: its monitor (z .86) would cover the bubble
    art = still(slug, "cover", board_layers(SET, keys, sheet(False), wm["svg"], think), [wm], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    wm2 = person("lt2", "modern_suit_f", 650, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, sheet(True), wm2["svg"]), [wm2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "LTM EBITDA")
    d.cover(art, "How do you get LTM EBITDA?", "Comps")
    stake(d, "The annual number goes stale.",
          'By the time a company files its third quarter, its last full year ended 9 months ago. Comps use the '
          '<span style="color:#5EC8B4">last twelve months</span>.', st)

    # slide 3: the formula as three bars
    rows = [("FY 2025", "Jan to Dec 2025", N["fy25"], INK, ""), ("+ 9 months 2026", "Jan to Sep 2026", N["ytd26"], TEAL, "+"),
            ("- 9 months 2025", "Jan to Sep 2025", N["ytd25"], RED, "-")]
    s = ST(30, 46, "EBITDA, $M (AN INVENTED COMPANY)", 24, RED)
    for i, (lab, when, v, col, sign) in enumerate(rows):
        y = 80 + i * 92
        s += ST(30, y + 38, lab, 30, INK, weight=700) + ST(30, y + 70, when, 22, MUTE_INK, weight=500)
        s += _r(330, y + 10, v * 5.2, 56, col, rx=6, sw=3) + T(330 + v * 5.2 + 16, y + 52, f"{sign}{v}", 36, col if col != INK else INK)
    y = 80 + 3 * 92
    s += f'<path d="M30,{y} L890,{y}" stroke="{INK}" stroke-width="3"/>'
    s += ST(30, y + 50, "= LTM", 32, INK, weight=700) + ST(30, y + 82, "Oct 2025 to Sep 2026", 22, MUTE_INK, weight=500)
    s += _r(330, y + 22, N["ltm"] * 5.2, 56, MUSTARD, rx=6, sw=3) + T(330 + N["ltm"] * 5.2 + 16, y + 64, f'{N["ltm"]}', 40, INK)
    step(d, "Add the new, take off the old.", svg(920, y + 110, s),
         "Last full year, plus this year to date, minus the same months last year.", 70)

    # slide 4: why it works, months on a strip
    s = ST(30, 46, "TAKE OFF JAN TO SEP 2025, ADD JAN TO SEP 2026", 22, RED)
    months = "JFMAMJJASOND"
    for i in range(21):
        x = 30 + i * 41
        yr25 = i < 12
        kept = (9 <= i < 12) or i >= 12
        fill = "#E9F1EF" if kept else "#F1ECE4"
        s += _r(x, 120, 36, 70, fill, rx=5, sw=2.4)
        s += ST(x + 18, 165, months[i % 12], 24, INK if kept else "#AAA", "middle", 700)
        if not kept:
            s += f'<path d="M{x + 4},{124} L{x + 32},{186}" stroke="{RED}" stroke-width="4"/>'
        if i in (0, 12):
            s += ST(x, 104, "2025" if yr25 else "2026", 24, INK, weight=700)
    s += f'<path d="M{30 + 9 * 41},{215} L{30 + 21 * 41 - 5},{215}" stroke="{TEAL}" stroke-width="6"/>'
    s += ST(30 + 9 * 41 + (12 * 41 - 5) / 2, 258, "12 months in a row", 30, TEAL, "middle", 700)
    s += ST(30, 318, "Struck out: counted in FY 2025, but older than 12 months", 24, MUTE_INK, weight=500)
    step(d, "Why that adds up to 12 months.", svg(920, 345, s),
         "Taking off January to September 2025 leaves October to December. Add 2026 so far and the year runs to the latest quarter.", 66)

    # slide 5: it moves the multiple
    step(d, "It moves the multiple.",
         two_cards(("ON THE OLD YEAR", [f'EV ${N["ltm_ev"]}M', f'/ FY EBITDA ${N["fy25"]}M', f'= {N["mult_fy"]:.1f}x'], "#F1ECE4", RED),
                   ("ON LTM", [f'EV ${N["ltm_ev"]}M', f'/ LTM EBITDA ${N["ltm"]}M', f'= {N["mult_ltm"]:.1f}x'], "#E9F1EF", TEAL),
                   h=200),
         "Same company, same day. On the stale year it looks three quarters of a turn more expensive than it is.", 76)
    plain(d, "Same window for every comp.",
          "Each company gets its own LTM from its own latest filing. Take one-off items out of every period before you add.",
          mistake="Adding this year's 9 months to last year's full year. That's 21 months of EBITDA, not 12.", size=72)
    recap(d, ["LTM = last full year + year to date - same months last year.",
              f'${N["fy25"]}M + ${N["ytd26"]}M - ${N["ytd25"]}M = ${N["ltm"]}M.',
              f'EV / LTM EBITDA: {N["mult_ltm"]:.1f}x, not {N["mult_fy"]:.1f}x on the old year.',
              "Same window for every comp, one-offs out."])
    cta(d, "Latest 12 months.", "Last year, plus this year so far, minus the same months last year.",
        "Save this for your comps round.")
    cap = f"""How do you get LTM EBITDA? It's 1 line of arithmetic, and it changes the multiple you quote.

LTM means last twelve months. Comps use it because a company's last annual number goes stale: by the time it files its third quarter, that year ended 9 months ago.

The formula is last full year, plus this year to date, minus the same months last year.

An invented company: FY 2025 EBITDA $80M, the first 9 months of 2026 $66M, the first 9 months of 2025 $60M. LTM is $80M + $66M - $60M = $86M, the 12 months from October 2025 to September 2026.

With an enterprise value of $860M that's 10.0x LTM EBITDA. On the old year it would look like 10.8x.

Do it for every company in the comp set, each from its own latest filing, with one-off items taken out. It's a standard comps question in an investment banking interview.

Save it for your comps round.

Send this to a friend who's building their first comp set.

#investmentbanking #ibinterview #valuation #financeinterview"""
    alt = ("Drawn cover: a banker on a trading floor looks up at a board of EBITDA figures, FY 2025 80, 9 months 2026 66, "
           "9 months 2025 60, thinking 'Last 12 months?'. The title asks: How do you get LTM EBITDA?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 2: deal multiple

def deck_deal_multiple():
    slug = "c3-deal-multiple"
    SET, A = deal_room(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "OFFER: $25 A SHARE")
        s += board_rows(MX, MY, MW, [("Diluted shares", f'{N["shares"]}M', INK), ("Debt", f'${N["debt"]}M', INK),
                                     ("Cash", f'${N["cash"]}M', TEAL), ("LTM EBITDA", f'${N["t_ebitda"]}M', INK)],
                        y0=145, dy=54, size=38, vsize=42)
        if show:
            s += T(MX + MW / 2, MY + 420, f'= {N["deal_mult"]:.1f}x', 64, RED, anchor="middle")
        return s
    man = person("dm1", "modern_navy", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=8)
    think = cover_bubble(MX, MY, MW, MH, [("What", 50, INK), ("multiple?", 54, RED)], 320)
    keys = ["wall", "board", "chairs", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, sheet(False), man["svg"], think), [man], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("dm2", "modern_navy", 640, "point", head=-6, brow=.8)
    st = still(slug, "stake", board_layers(SET, keys, sheet(True), man2["svg"]), [man2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "The deal multiple")
    d.cover(art, "$25 a share. What multiple?", "Precedents")
    stake(d, "A precedent is a price someone paid.",
          'To use a past deal, turn the offer into a multiple: the deal\'s EV over the target\'s '
          '<span style="color:#5EC8B4">LTM EBITDA</span>.', st)

    s = (ST(30, 50, "STEP 1: OFFER EQUITY VALUE", 24, RED)
         + _r(30, 80, 250, 150, "#F1ECE4", rx=14, sw=3) + T(155, 170, f'${N["offer"]}', 64, INK, "middle")
         + ST(155, 212, "offer per share", 24, INK, "middle", 500)
         + T(320, 172, "x", 52, INK, "middle")
         + _r(360, 80, 250, 150, "#F1ECE4", rx=14, sw=3) + T(485, 170, f'{N["shares"]}M', 64, INK, "middle")
         + ST(485, 212, "diluted shares", 24, INK, "middle", 500)
         + T(650, 172, "=", 52, INK, "middle")
         + _r(690, 80, 200, 150, "#E9F1EF", rx=14, sw=3) + T(790, 168, f'${N["offer_eq"]:,}M', 38, TEAL, "middle")
         + ST(790, 212, "equity value", 24, INK, "middle", 500))
    step(d, "First, the equity the buyer pays for.", svg(920, 260, s),
         "Offer price times diluted shares, with options counted at the offer price, not the old share price.", 66)

    base, px = 340, .2
    wf = (ST(30, 46, "STEP 2: THE BRIDGE, $M", 24, RED)
          + _r(70, base - N["offer_eq"] * px, 170, N["offer_eq"] * px, TEAL, rx=4, sw=3)
          + T(155, base - N["offer_eq"] * px - 14, f'{N["offer_eq"]:,}', 34, INK, "middle") + ST(155, base + 40, "Equity", 26, INK, "middle")
          + _r(290, base - (N["offer_eq"] + N["debt"]) * px, 170, N["debt"] * px, MUSTARD, rx=4, sw=3)
          + T(375, base - (N["offer_eq"] + N["debt"]) * px - 14, f'+{N["debt"]}', 34, INK, "middle") + ST(375, base + 40, "Debt", 26, INK, "middle")
          + _r(510, base - (N["offer_eq"] + N["debt"]) * px, 170, N["cash"] * px, RED, rx=4, sw=3)
          + T(595, base - (N["offer_eq"] + N["debt"]) * px - 14, f'-{N["cash"]}', 34, RED, "middle") + ST(595, base + 40, "Cash", 26, INK, "middle")
          + _r(730, base - N["deal_ev"] * px, 170, N["deal_ev"] * px, INK, rx=4, sw=3)
          + T(815, base - N["deal_ev"] * px - 14, f'{N["deal_ev"]:,}', 34, INK, "middle") + ST(815, base + 40, "Deal EV", 26, INK, "middle", 700)
          + f'<path d="M40,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>')
    step(d, "Then add debt, take off cash.", svg(920, 400, f'<g transform="translate(0,6)">{wf}</g>'),
         f'The buyer takes on the debt and gets the cash. The deal\'s enterprise value: ${N["deal_ev"]:,}M.', 72)

    s = (ST(30, 50, "STEP 3: DIVIDE", 24, RED)
         + T(240, 170, f'${N["deal_ev"]:,}M', 66, INK, "middle") + ST(240, 218, "deal EV", 26, INK, "middle", 500)
         + T(450, 170, "/", 66, INK, "middle")
         + T(640, 170, f'${N["t_ebitda"]}M', 66, INK, "middle") + ST(640, 218, "target LTM EBITDA", 26, INK, "middle", 500)
         + f'<path d="M30,250 L890,250" stroke="{INK}" stroke-width="3"/>'
         + T(460, 345, f'{N["deal_mult"]:.1f}x', 92, RED, "middle"))
    step(d, "Last, divide by LTM EBITDA.", svg(920, 380, s),
         "The target's EBITDA for the 12 months before the deal was announced. That's the precedent multiple.", 72)
    plain(d, "Two shortcuts, two wrong answers.",
          f'Equity value over EBITDA gives {N["wrong_eq_mult"]:.1f}x: it mixes equity and enterprise value. The share '
          f'price before the offer, ${N["undisturbed"]}, gives {N["wrong_old_mult"]:.1f}x: that\'s the market\'s price, not the buyer\'s.',
          mistake="Leaving out the premium. A precedent exists to show what a buyer paid for control.", size=68)
    recap(d, [f'Equity: ${N["offer"]} x {N["shares"]}M diluted shares = ${N["offer_eq"]:,}M.',
              f'Deal EV: + ${N["debt"]}M debt - ${N["cash"]}M cash = ${N["deal_ev"]:,}M.',
              f'Multiple: ${N["deal_ev"]:,}M / ${N["t_ebitda"]}M LTM EBITDA = {N["deal_mult"]:.1f}x.',
              f'Not {N["wrong_eq_mult"]:.1f}x (equity over EBITDA), not {N["wrong_old_mult"]:.1f}x (the old price).'])
    cta(d, "Offer, bridge, divide.", "Offer per share, to equity value, to enterprise value, over the target's LTM EBITDA.",
        "Save this for your valuation round.")
    cap = f"""A buyer offers $25 a share. What multiple did it pay? 3 steps, and 2 shortcuts that get it wrong.

Precedents are prices someone actually paid. You turn each one into a multiple.

Step 1: offer price times diluted shares. $25 x 40M = $1,000M of equity value.
Step 2: add the target's debt and take off its cash, because whoever buys the shares takes on both, so $1,000M + $400M - $100M = $1,300M.
Step 3: divide by the target's LTM EBITDA at announcement. 13.0x.

(An invented deal.)

Now the shortcuts. Equity value over EBITDA gives 10.0x, which mixes equity with enterprise value. Wrong. Use the $20 share price from before the offer and you get 11.0x, and you've quietly left out the premium the buyer paid for control, the one thing a precedent is there to show.

You'll get this in the valuation part of an investment banking interview.

Save it for your valuation round.

Send this to a friend who's learning precedent transactions.

#investmentbanking #ibinterview #valuation #mergersandacquisitions"""
    alt = ("Drawn cover: a banker in a deal room looks at a board, offer $25 a share, 40M diluted shares, debt $400M, cash "
           "$100M, LTM EBITDA $100M, thinking 'What multiple?'. The title asks: $25 a share. What multiple?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 3: synergies

def deck_breakeven():
    slug = "c3-breakeven-synergies"
    SET, A = factory(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "EARNINGS PER SHARE")
        s += board_rows(MX, MY, MW, [("Buyer today", f'${N["b_eps"]:.2f}', INK),
                                     ("After the deal", f'${N["pf_eps"]:.2f}', RED)], y0=160, dy=70, size=42, vsize=54)
        if show:
            s += f'<path d="M{MX + 50},{MY + 260} L{MX + MW - 50},{MY + 260}" stroke="{INK}" stroke-width="4"/>'
            s += T(MX + 50, MY + 330, "Synergies", 42, INK, family="Sans", weight=500)
            s += T(MX + MW - 50, MY + 330, f'+${N["syn_pre"]:.1f}M', 54, TEAL, anchor="end")
            s += T(MX + MW / 2, MY + 410, f'back to ${N["b_eps"]:.2f}', 50, GREEN, anchor="middle")
        return s
    wm = person("bs1", "modern_suit_f2", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="shrug", head=6, brow=1)
    think = cover_bubble(MX, MY, MW, MH, [("How much", 46, INK), ("synergy?", 54, RED)], 360)
    keys = ["wall", "board", "line", "floor", "bench"]
    art = still(slug, "cover", board_layers(SET, keys, sheet(False), wm["svg"], think), [wm], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    wm2 = person("bs2", "modern_suit_f2", 650, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, sheet(True), wm2["svg"]), [wm2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "Break-even synergies")
    d.cover(art, "Dilutive. What synergy fixes it?", "M&amp;A")
    stake(d, "Dilutive isn't the end of the answer.",
          'Next they ask how much the deal must save to stop cutting earnings per share: '
          '<span style="color:#5EC8B4">break-even synergies</span>.', st)

    rows = [("BUYER", None), ("Net income", f'${N["b_ni"]}M'), ("Shares", f'{N["b_sh"]}M'), ("EPS", f'${N["b_eps"]:.2f}'),
            ("THE DEAL", None), ("Target net income", f'+${N["t_ni"]}M'),
            (f'${N["price"]}M in stock at ${N["b_px"]}', f'+{N["new_sh"]:.0f}M shares'),
            ("PRO FORMA", None), (f'${N["pf_ni"]}M / {N["pf_sh"]:.0f}M shares', f'${N["pf_eps"]:.2f}')]
    tb, y = "", 40
    for lab, val in rows:
        if val is None:
            tb += ST(30, y + 4, lab, 24, RED)
            y += 40
        else:
            col = RED if lab.startswith("$" + str(N["pf_ni"])) else TEAL if val.startswith("+") else INK
            tb += ST(30, y, lab, 30, INK, weight=500) + T(890, y, val, 36, col, "end") + tline(y + 14)
            y += 48
    step(d, "The deal, before synergies.", svg(920, y - 6, tb),
         f'EPS falls from ${N["b_eps"]:.2f} to ${N["pf_eps"]:.2f}: {abs(N["dilution"]) * 100:.1f}% dilutive. All stock, '
         'no fees, invented numbers.', 72)

    s = (ST(30, 50, "WORK BACK FROM THE EPS YOU NEED", 24, RED)
         + boxes_row([("KEEP EPS AT", [f'${N["b_eps"]:.2f}']), ("ON NEW SHARES", [f'{N["pf_sh"]:.0f}M']),
                      ("NEEDS", [f'${N["need_ni"]:.0f}M', "net income"])], y=80, h=200)
         + ST(30, 340, f'${N["need_ni"]:.0f}M needed - ${N["pf_ni"]}M combined', 32, INK, weight=500)
         + T(890, 340, f'= ${N["syn_after"]:.0f}M', 46, TEAL, "end"))
    step(d, "Work back from the EPS you need.", svg(920, 380, s),
         f'To keep EPS at ${N["b_eps"]:.2f}, the company must earn that on every share, the new ones included.', 70)

    s = (ST(30, 50, "SYNERGIES ARE TAXED LIKE ANY PROFIT", 24, RED)
         + T(460, 160, f'${N["syn_after"]:.0f}M / (1 - 25%)', 64, INK, "middle")
         + f'<path d="M30,200 L890,200" stroke="{INK}" stroke-width="3"/>'
         + T(460, 290, f'= ${N["syn_pre"]:.1f}M', 84, RED, "middle")
         + ST(460, 340, "of pre-tax savings a year", 28, INK, "middle", 500))
    step(d, "Then gross it up for tax.", svg(920, 370, s),
         f'${N["syn_pre"]:.1f}M of savings leaves ${N["syn_after"]:.0f}M after 25% tax, and EPS is back at ${N["b_eps"]:.2f}.', 76)
    plain(d, "Then ask if it's believable.",
          f'Set ${N["syn_pre"]:.1f}M a year against the target\'s cost base, how soon it can be saved, and what it costs '
          'to get there.',
          mistake=f'Forgetting the tax. ${N["syn_after"]:.0f}M of pre-tax savings adds only ${N["syn_naive_after"]}M to net income.',
          size=72)
    recap(d, [f'Pro forma EPS: ${N["pf_ni"]}M / {N["pf_sh"]:.0f}M = ${N["pf_eps"]:.2f}, {abs(N["dilution"]) * 100:.1f}% dilutive.',
              f'Needed: ${N["b_eps"]:.2f} x {N["pf_sh"]:.0f}M = ${N["need_ni"]:.0f}M, so ${N["syn_after"]:.0f}M more.',
              f'Pre-tax: ${N["syn_after"]:.0f}M / 0.75 = ${N["syn_pre"]:.1f}M of synergies.',
              "Then judge whether that saving is believable."])
    cta(d, "Work it backwards.", "EPS you need, times the new share count, minus what you have. Then gross it up for tax.",
        "Save this for your M&A round.")
    cap = f"""The deal is dilutive. How much in synergies would fix it? Interviewers ask this right after accretion/dilution.

An invented deal. The buyer earns $200M on 100M shares, so EPS is $2.00, and its stock is $30. It buys a target earning $30M for $600M, all in stock, so it issues 20M new shares. No fees.

Combined: $230M on 120M shares, EPS $1.92. That's 4.2% dilutive.

Work backwards. To keep EPS at $2.00 on 120M shares you need $240M of net income, $10M more than you have.

Synergies are taxed, so at 25% you need $10M / 0.75 = $13.3M of pre-tax savings a year. That's the break-even number. The follow-up is whether $13.3M is believable.

A standard M&A question in an investment banking interview.

Save it for your M&A round.

Send this to a friend who's working through merger models.

#investmentbanking #ibinterview #mergersandacquisitions #financeinterview"""
    alt = ("Drawn cover: a banker in a factory shrugs at a board showing earnings per share $2.00 today and $1.92 after "
           "the deal, thinking 'How much synergy?'. The title asks: Dilutive. What synergy fixes it?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 4: whose WACC

def deck_whose_wacc():
    slug = "c3-whose-wacc"
    SET, A = vault(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "TARGET: FCF $50M, +2% A YEAR")
        for i, (lab, w, col) in enumerate((("BUYER'S WACC", "7%", MUTE_INK), ("TARGET'S WACC", "10%", TEAL))):
            x = MX + 50 + i * 360
            s += _r(x, MY + 120, 340, 200 if not show else 260, "#FBF7EE", rx=14, sw=4)
            s += T(x + 170, MY + 175, lab, 30, INK, anchor="middle", family="Sans", weight=700, extra='letter-spacing="2"')
            s += T(x + 170, MY + 270, w, 74, col, anchor="middle")
            if show:
                v = N["v_buyer"] if i == 0 else N["v_target"]
                s += T(x + 170, MY + 350, f'${v:,.0f}M', 46, RED if i == 0 else GREEN, anchor="middle")
        return s
    man = person("ww1", "modern_grey", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=8)
    think = cover_bubble(MX, MY, MW, MH, [("Whose", 50, INK), ("rate?", 56, RED)], 300)
    keys = ["wall", "board", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, sheet(False), man["svg"], think), [man], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("ww2", "modern_grey", 650, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, sheet(True), man2["svg"]), [man2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "Whose WACC")
    d.cover(art, "Buyer's WACC or the target's?", "WACC")
    stake(d, "The rate follows the cash flows.",
          'A discount rate prices the risk of the cash flows you discount. In an acquisition those are the '
          '<span style="color:#5EC8B4">target\'s</span>.', st)

    s = (ST(30, 50, "VALUE = NEXT YEAR'S FCF / (WACC - GROWTH)", 24, RED)
         + ST(30, 130, "Buyer's 7%", 32, INK, weight=600) + T(440, 130, "$50M / (7% - 2%)", 40, INK, "middle")
         + T(890, 130, f'${N["v_buyer"]:,.0f}M', 46, RED, "end") + tline(158)
         + ST(30, 220, "Target's 10%", 32, INK, weight=600) + T(440, 220, "$50M / (10% - 2%)", 40, INK, "middle")
         + T(890, 220, f'${N["v_target"]:,.0f}M', 46, GREEN, "end") + tline(248))
    step(d, "Same cash flows, two rates.", svg(920, 280, s),
         "$50M of free cash flow next year, growing 2% a year forever. Invented numbers.", 76)

    base, px = 360, .28
    s = (ST(30, 46, "VALUE OF THE SAME TARGET, $M", 24, RED)
         + _r(120, base - N["v_target"] * px, 220, N["v_target"] * px, GREEN, rx=4, sw=3)
         + T(230, base - N["v_target"] * px - 16, f'{N["v_target"]:,.0f}', 40, INK, "middle") + ST(230, base + 40, "at 10%", 28, INK, "middle", 700)
         + _r(520, base - N["v_buyer"] * px, 220, N["v_buyer"] * px, RED, rx=4, sw=3)
         + T(630, base - N["v_buyer"] * px - 16, f'{N["v_buyer"]:,.0f}', 40, INK, "middle") + ST(630, base + 40, "at 7%", 28, INK, "middle", 700)
         + f'<path d="M370,{base - N["v_target"] * px} L500,{base - N["v_target"] * px}" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>'
         + T(820, base - (N["v_target"] + N["v_gap"] / 2) * px + 14, f'+{N["v_gap"]:,.0f}', 40, RED, "middle")
         + f'<path d="M40,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>')
    step(d, "The cheap rate adds $375M.", svg(920, 420, f'<g transform="translate(0,10)">{s}</g>'),
         f'At the buyer\'s 7% the target looks {N["v_gap_pct"] * 100:.0f}% more valuable. Its risk hasn\'t changed; only the '
         'buyer has.', 76)

    s = (ST(30, 50, "BUILD THE TARGET'S OWN WACC", 24, RED)
         + boxes_row([("BETA", ["from the", "target's peers"]), ("WEIGHTS", ["the debt the", "target will carry"]),
                      ("DEBT COST", ["what lenders", "charge the target"])], y=80, h=210, arrows=False))
    step(d, "Build the target's WACC.", svg(920, 320, s),
         "Start from businesses like the target, at the capital structure it will have after the deal.", 76)
    plain(d, "The buyer's WACC still has a job.",
          "It's the buyer's hurdle for its own business. If the target, valued at its own rate, is worth more than the "
          "price, the deal adds value.",
          mistake="Using a big, safe buyer's low WACC because the buyer is paying. The buyer takes on the target's risk; it doesn't remove it.",
          size=70)
    recap(d, ["Discount at the risk of the cash flows: the target's.",
              f'$50M / (7% - 2%) = ${N["v_buyer"]:,.0f}M. $50M / (10% - 2%) = ${N["v_target"]:,.0f}M.',
              f'The buyer\'s rate overstates value by ${N["v_gap"]:,.0f}M ({N["v_gap_pct"] * 100:.0f}%).',
              "Build the target's WACC from its peers and its own debt."])
    cta(d, "Risk travels with the cash.", "Value a target at the target's WACC, whoever is buying it.",
        "Save this for your WACC round.")
    cap = f"""A safe buyer with a 7% WACC values a riskier target. Whose WACC goes in the DCF? The target's.

Why? A discount rate prices the risk of the cash flows you're discounting, and in an acquisition those cash flows belong to the target, which doesn't get any safer just because a bigger, steadier company is the one writing the cheque.

An invented example. The target makes $50M of free cash flow next year, growing 2% a year forever. Its own WACC is 10%.

At 10%: $50M / (10% - 2%) = $625M.
At the buyer's 7%: $1,000M.

That's $375M of value from a borrowed rate. It's also how buyers overpay.

So build the target's WACC from its peers' betas and the debt it will carry. The buyer's own WACC still matters. It's the hurdle the deal has to clear.

A classic WACC follow-up in an investment banking interview.

Save it for your WACC round.

Send this to a friend who's prepping DCF questions.

#investmentbanking #ibinterview #wacc #valuation"""
    alt = ("Drawn cover: a banker in a vault looks at a board, target free cash flow $50M growing 2% a year, buyer's WACC "
           "7%, target's WACC 10%, thinking 'Whose rate?'. The title asks: Buyer's WACC or the target's?")
    return d, cap, alt


BUILDERS = {"c3-ltm-ebitda": deck_ltm, "c3-deal-multiple": deck_deal_multiple,
            "c3-breakeven-synergies": deck_breakeven, "c3-whose-wacc": deck_whose_wacc}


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
    path = DECKS.parent / "c3-checks.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    old.update(dict(checks=CHECKS, decks={**old.get("decks", {}), **rep}))
    path.write_text(json.dumps(old, indent=1) + "\n")
