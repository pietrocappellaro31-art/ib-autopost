"""
Carousel bank C4 (docs/carousels-bank/plan.md): four "Wrong vs right answer" decks, ready for the 08:00 ET slot and NOT
queued (Backup Creator and Pietro decide).

Each deck takes one interview question, stamps the answer most people give WRONG, shows on drawn diagrams why, works
the right answer and gives the line to say. Topics (checked 14 Dec 2026 UTC against every caption in posts.json, the
C1 to C3 decks of this bank and the Reel script bank docs/scripts/bank/: no reverse DCF or market-implied growth, no
negative book equity, no organic growth, no "anywhere else" question; IRR vs MOIC (n1-13) and "accretive isn't good"
(n1-04, reel-w3-deal-premium) were candidates and dropped because posts cover them):
  c4-dcf-vs-price     DCF          Your DCF says $50. It trades at $40. Buy?
  c4-negative-equity  accounting   Equity below zero. Worthless?
  c4-organic-growth   comps        Revenue up 20%. Growing 20%?
  c4-anywhere-else    fit          Interviewing anywhere else?

Every number is worked in numbers() and asserted in checks() (written to docs/carousels-bank/c4-checks.json); the
decks print the figures from there. All companies, amounts and spoken answers are invented (illustrative), with the
assumptions on the slides. The fit deck is advice only: no outside facts or statistics.

    python3 build/bank_c4.py            render all four, check, write contact sheets and captions
    python3 build/bank_c4.py <slug>     one deck
"""

import json
import pathlib
import re
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from bank_c1 import (BOOKMARK, COVER_BOX, PDROP, PSCALE, PX, STAKE_BOX, ST, WHITE, board_layers, cover_bubble,  # noqa: E402
                     cover_cam, cta, headline, plain, stake, stake_cam, step, svg)
from bank_c2 import board_text, boxes_row  # noqa: E402
from bank_c3 import arrow, board_rows  # noqa: E402
from bank_lib import (DECKS, INK, OUT, RED, TEAL, T, Deck, caption_check, contact_sheet, crop, person, still)  # noqa: E402
from reel_film import GREEN, MUSTARD, _r, cafe, interview_room, trading_floor, vault  # noqa: E402

SERIES = "Wrong vs Right"
MUTE_INK = "#666"
BOARD = (560, 170, 800, 470)          # the same board position as deal_room / vault / factory

# the spoken answers (the "Say this" slides); word counts asserted in checks()
SAY = {
    "c4-dcf-vs-price": ("At $40 the market is pricing about 3% growth forever. My $50 needs 4%. I'd buy only if I can "
                        "show why 4% is right, after checking my WACC."),
    "c4-negative-equity": ("Book equity can go negative after buybacks or dividends paid with debt. The shares are worth "
                           "their market value, $2,000M here. What I'd check is the interest: EBIT covers it 5 times."),
    "c4-organic-growth": ("Reported growth is 20%, but organic growth is 5%. The other 15 points came from the "
                          "acquisition and currency. For comps I'd use the 5%."),
    "c4-anywhere-else": ("Yes, I'm talking with a few banks, all for M&A analyst roles, which fits what I've told you. "
                         "This group stands out for me because of [your real reason]."),
}


def words(s):
    return len(re.findall(r"[A-Za-z0-9$%,.']+", s.replace("[your real reason]", "reason")))


# ------------------------------------------------------------------------------------------------ numbers

def numbers():
    n = {}
    # 1. DCF vs price: no debt, no cash (EV = equity value); 40M shares; FCF next year $80M growing at g forever
    n["shares"], n["fcf1"], n["wacc"], n["g"], n["px"] = 40, 80, .08, .04, 40
    n["dcf_v"] = n["fcf1"] / (n["wacc"] - n["g"])
    n["dcf_ps"] = n["dcf_v"] / n["shares"]
    n["mkt_cap"] = n["px"] * n["shares"]
    n["fcf_yield"] = n["fcf1"] / n["mkt_cap"]
    n["implied_g"] = n["wacc"] - n["fcf_yield"]
    n["implied_wacc"] = n["fcf_yield"] + n["g"]
    n["gap"] = n["dcf_ps"] / n["px"] - 1
    n["grid"] = {f"{int(w * 100)}-{int(g * 100)}": n["fcf1"] / (w - g) / n["shares"] for w in (.08, .09) for g in (.03, .04)}
    # 2. negative equity: before, assets $800M, debt $500M (its only liability), book equity $300M; it borrows $500M
    # more and spends it all on buybacks. Market cap after (invented) $2,000M; EBIT $300M; debt costs 6%
    n["a0"], n["l0"] = 800, 500
    n["e0"] = n["a0"] - n["l0"]
    n["borrow"] = n["buyback"] = 500
    n["a1"] = n["a0"] + n["borrow"] - n["buyback"]
    n["l1"] = n["l0"] + n["borrow"]
    n["e1"] = n["a1"] - n["l1"]
    n["mcap2"], n["ebit"], n["rate"] = 2000, 300, .06
    n["interest"] = n["l1"] * n["rate"]
    n["cover"] = n["ebit"] / n["interest"]
    # 3. organic growth: an invented cafe chain; last year $1,000M, this year $1,200M reported, of which $140M from a
    # chain bought this year and $10M from currency
    n["rev0"], n["rev1"], n["acq"], n["fx"] = 1000, 1200, 140, 10
    n["reported"] = n["rev1"] / n["rev0"] - 1
    n["org_rev"] = n["rev1"] - n["acq"] - n["fx"]
    n["organic"] = n["org_rev"] / n["rev0"] - 1
    n["org_add"] = n["org_rev"] - n["rev0"]
    n["pts_acq"] = n["acq"] / n["rev0"] * 100
    n["pts_fx"] = n["fx"] / n["rev0"] * 100
    return n


N = numbers()


def checks():
    """Every figure the slides and captions print, asserted from the sums (a wrong figure stops the build)."""
    assert N["dcf_v"] == 2000 and N["dcf_ps"] == 50 and N["mkt_cap"] == 1600
    assert round(N["fcf_yield"], 4) == .05 and round(N["implied_g"], 4) == .03 and round(N["implied_wacc"], 4) == .09
    assert round(N["gap"], 4) == .25
    G = {k: round(v, 2) for k, v in N["grid"].items()}
    assert G == {"8-3": 40.0, "8-4": 50.0, "9-3": 33.33, "9-4": 40.0}, G
    assert N["e0"] == 300 and N["a1"] == 800 and N["l1"] == 1000 and N["e1"] == -200
    assert N["e1"] == N["e0"] - N["buyback"]                           # equity falls by the buyback
    assert round(N["interest"]) == 60 and round(N["cover"], 1) == 5.0
    assert round(N["reported"], 4) == .2 and N["org_rev"] == 1050 and round(N["organic"], 4) == .05
    assert N["org_add"] == 50 and N["org_add"] + N["acq"] + N["fx"] == N["rev1"] - N["rev0"]
    assert round(N["pts_acq"] + N["pts_fx"]) == 15
    c = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in N.items() if k != "grid"}
    c["grid_per_share"] = G
    c["say_words"] = {k: words(v) for k, v in SAY.items()}
    for k, w in c["say_words"].items():
        assert w <= 40, (k, w)                                          # a spoken answer of 15 seconds or less
    return c


CHECKS = checks()


# ------------------------------------------------------------------------------------------------ shared bits

def verdict(quotes, right=False, width=24, size=34):
    """The wrong-vs-right device: a drawn candidate, the answer in a speech bubble, and a rubber stamp
    (WRONG in red with a cross, or RIGHT in teal with a tick). quotes: one or two answers."""
    col = TEAL if right else RED
    s, y = "", 34
    for q in quotes:
        lines = textwrap.wrap(q, width)
        bh = 40 + len(lines) * size * 1.25
        s += (f'<circle cx="86" cy="{y + bh - 40}" r="34" fill="#E9BE9C" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M40,{y + bh + 30} Q86,{y + bh - 10} 132,{y + bh + 30}" fill="#2E4A5A" stroke="{INK}" stroke-width="4"/>'
              + _r(160, y, 470, bh, "#FFFFFF", rx=26, sw=4)
              + f'<path d="M172,{y + bh - 34} L140,{y + bh - 10} L184,{y + bh - 12}" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
              + f'<rect x="174" y="{y + bh - 34}" width="20" height="20" fill="#fff"/>')
        for k, ln in enumerate(lines):
            s += ST(186, y + 22 + (k + 1) * size * 1.18, ln, size, INK, weight=500)
        y += bh + 56
    h = max(y - 10, 300)
    cx, cy = 780, h / 2
    mark = (f'<path d="M{cx - 30},{cy - 58} L{cx + 30},{cy - 2} M{cx + 30},{cy - 58} L{cx - 30},{cy - 2}" stroke="{col}" '
            f'stroke-width="12" stroke-linecap="round"/>' if not right else
            f'<path d="M{cx - 34},{cy - 30} L{cx - 8},{cy - 4} L{cx + 36},{cy - 56}" fill="none" stroke="{col}" '
            f'stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    s += (f'<g transform="rotate(-12 {cx} {cy})"><circle cx="{cx}" cy="{cy}" r="112" fill="none" stroke="{col}" stroke-width="9"/>'
          f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{col}" stroke-width="3"/>{mark}'
          + T(cx, cy + 52, "RIGHT" if right else "WRONG", 44, col, "middle", extra='letter-spacing="3"') + '</g>')
    return svg(920, round(h), s)


def wr_recap(d, wrong, items):
    """The screenshot slide: the wrong answer struck through, then the right one as a numbered list."""
    rows = "".join(
        f'<div style="display:flex;gap:22px;align-items:flex-start;padding:13px 0;border-top:1px solid rgba(255,255,255,.22)">'
        f'<span style="font-family:Serif,serif;font-weight:700;font-size:38px;color:#5EC8B4;width:34px;flex:none">{i}</span>'
        f'<div style="font-size:32px;line-height:1.28;font-weight:500">{t}</div></div>' for i, t in enumerate(items, 1))
    return d.slide(INK, WHITE, cue="Save", icon=BOOKMARK, inner=(
        headline("The whole thing.", 80)
        + f'<div style="display:flex;flex-direction:column;gap:10px"><span class="pill" style="background:{RED};align-self:flex-start">Wrong</span>'
        f'<div style="font-size:32px;line-height:1.28;font-weight:500;color:rgba(255,255,255,.7);text-decoration:line-through;'
        f'text-decoration-color:{RED};text-decoration-thickness:3px">{wrong}</div></div>'
        + f'<div><span class="pill" style="background:{TEAL}">Right</span><div style="margin-top:12px">{rows}'
        f'<div style="border-top:1px solid rgba(255,255,255,.22)"></div></div></div>'))


def say(d, slug, mistake, head="The right answer."):
    return plain(d, head, "Short, calm, and it shows you know where the number comes from."
                 if slug != "c4-anywhere-else" else "Three short sentences, and every one of them true.",
                 answer=f'"{SAY[slug]}"', mistake=mistake, size=80)


def tick(x, y, col=TEAL, s=1.0):
    return (f'<path d="M{x},{y} L{x + 18 * s},{y + 18 * s} L{x + 50 * s},{y - 16 * s}" fill="none" stroke="{col}" '
            f'stroke-width="{9 * s}" stroke-linecap="round" stroke-linejoin="round"/>')


def make_art(slug, SET, keys, board_fn, look, pose, think, MX, MY, MW, MH, pid, stake_x=650, **over):
    p = person(f"{pid}1", look, MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name=pose, **over)
    art = still(slug, "cover", board_layers(SET, keys, board_fn(False), p["svg"], think), [p], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    p2 = person(f"{pid}2", look, stake_x, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, board_fn(True), p2["svg"]), [p2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")
    return art, st


# ------------------------------------------------------------------------------------------------ deck 1: DCF vs price

def deck_dcf_vs_price():
    slug = "c4-dcf-vs-price"
    SET, A = trading_floor(hero_x=1000, board=BOARD)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = _r(MX + 20, MY + 20, MW - 40, MH - 40, "#FBF7EE", rx=10, sw=4)
        s += board_text(MX, MY, MW, "ONE SHARE")
        s += board_rows(MX, MY, MW, [("Your DCF", f'${N["dcf_ps"]:.0f}', TEAL), ("Market price", f'${N["px"]}', RED)],
                        y0=165, dy=78, size=44, vsize=60)
        if show:
            s += f'<path d="M{MX + 50},{MY + 280} L{MX + MW - 50},{MY + 280}" stroke="{INK}" stroke-width="4"/>'
            s += T(MX + 50, MY + 350, "Price implies", 42, INK, family="Sans", weight=500)
            s += T(MX + MW - 50, MY + 350, f'{N["implied_g"] * 100:.0f}% growth', 50, RED, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("Buy", 52, INK), ("it?", 58, RED)], 260)
    keys = ["wall", "row", "board", "floor"]
    art, st = make_art(slug, SET, keys, sheet, "modern_suit_f", "concern", think, MX, MY, MW, MH, "dp", head=6)

    d = Deck(slug, SERIES, 8, "DCF vs the share price")
    d.cover(art, "DCF says $50. It trades at $40. Buy?", "DCF")
    stake(d, "The price is a forecast too.",
          'A $40 share price is the market\'s own DCF. The question is <span style="color:#5EC8B4">which assumption</span> '
          'you and the market disagree on.', st)
    step(d, "The answer most people give.", verdict(["Buy. It's 25% undervalued."]),
         "It sounds confident. It assumes your model is right and everyone pricing the stock is wrong.", 72)

    s = (ST(30, 50, "SOLVE FOR WHAT $40 ASSUMES", 24, RED)
         + T(460, 140, "Value = FCF / (WACC - g)", 46, INK, "middle")
         + f'<path d="M30,175 L890,175" stroke="#DDD" stroke-width="1.5"/>'
         + ST(30, 240, f'${N["mkt_cap"]:,}M = ${N["fcf1"]}M / (8% - g)', 38, INK, weight=600)
         + ST(30, 300, f'8% - g = ${N["fcf1"]}M / ${N["mkt_cap"]:,}M = {N["fcf_yield"] * 100:.0f}%', 38, INK, weight=600)
         + f'<path d="M30,335 L890,335" stroke="{INK}" stroke-width="3"/>'
         + ST(30, 405, "Growth the market prices", 34, INK, weight=500)
         + T(890, 410, f'g = {N["implied_g"] * 100:.0f}%', 64, RED, "end"))
    step(d, "Make the price give its answer.", svg(920, 440, s),
         f'Invented company: {N["shares"]}M shares, no debt, ${N["fcf1"]}M of free cash flow next year, 8% WACC. '
         f'Your $50 needs 4% growth forever.', 70)

    g = {k: round(v, 2) for k, v in N["grid"].items()}     # 80 / (9% - 4%) is 1600.0000000000002 in floating point
    cells = [("8-3", 0, 0), ("8-4", 1, 0), ("9-3", 0, 1), ("9-4", 1, 1)]
    s = (ST(30, 50, "VALUE PER SHARE", 24, RED) + ST(330, 108, "g 3%", 32, INK, "middle", 700)
         + ST(680, 108, "g 4%", 32, INK, "middle", 700) + ST(40, 200, "WACC 8%", 30, INK, weight=700)
         + ST(40, 330, "WACC 9%", 30, INK, weight=700))
    for k, cx, cy in cells:
        x, y = 190 + cx * 350, 130 + cy * 130
        fill = "#E9F1EF" if k == "8-4" else "#FDEBE5" if g[k] == 40 else "#F1ECE4"
        s += _r(x, y, 290, 110, fill, rx=12, sw=3)
        s += T(x + 145, y + 74, f'${g[k]:.2f}' if g[k] % 1 else f'${g[k]:.0f}', 50, TEAL if k == "8-4" else RED if g[k] == 40 else INK, "middle")
    s += ST(30, 420, "Teal: your DCF. Red: the share price today.", 26, MUTE_INK, weight=500)
    step(d, "One point moves it $10.", svg(920, 450, s),
         "Lower growth to 3%, or raise WACC to 9%, and your DCF lands on the market price.", 76)
    say(d, slug, "Treating the gap as profit. A 25% gap that one point of growth closes is a question, not an answer.")
    wr_recap(d, "Buy. It's 25% undervalued.",
             [f'Solve for what $40 assumes: {N["implied_g"] * 100:.0f}% growth forever.',
              "Your $50 needs 4%. That one point is the whole gap.",
              f'Or a {N["implied_wacc"] * 100:.0f}% WACC instead of 8%. Check both.',
              "Buy only if you can defend your 4%."])
    cta(d, "Ask what the price assumes.", "Run your DCF backwards from the share price, then argue the one assumption that differs.",
        "Save this for your valuation round.")
    cap = """Your DCF says $50 a share. The stock trades at $40. Do you buy? "Yes, it's 25% undervalued" is the wrong answer.

The share price is a forecast too. Turn it around and ask what it assumes.

An invented company: 40M shares, no debt, $80M of free cash flow next year, an 8% WACC. Your DCF assumes 4% growth forever, so $80M / (8% - 4%) = $2,000M, or $50 a share.

At $40 the company is worth $1,600M. $80M / $1,600M is 5%, so the market is pricing 8% - 5% = 3% growth forever.

That's the whole gap. One point of growth. Or a 9% WACC instead of 8%, which gets you to $40 just the same.

What to say in the investment banking interview: the market prices about 3% growth, my $50 needs 4%, and I'd buy only if I can defend the 4%.

Save it for your valuation round.

Send this to a friend who trusts their DCF a little too much.

#investmentbanking #ibinterview #dcf #valuation"""
    alt = ("Drawn cover: a banker on a trading floor looks up at a board, your DCF $50 a share, market price $40, "
           "thinking 'Buy it?'. The title asks: DCF says $50. It trades at $40. Buy?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 2: negative equity

def deck_negative_equity():
    slug = "c4-negative-equity"
    SET, A = vault(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show):
        s = board_text(MX, MY, MW, "BALANCE SHEET, $M")
        s += board_rows(MX, MY, MW, [("Assets", f'{N["a1"]:,}', INK), ("Liabilities", f'{N["l1"]:,}', INK),
                                     ("Book equity", f'{N["e1"]:,}', RED)], y0=150, dy=60, size=42, vsize=48)
        if show:
            s += f'<path d="M{MX + 50},{MY + 300} L{MX + MW - 50},{MY + 300}" stroke="{INK}" stroke-width="4"/>'
            s += T(MX + 50, MY + 370, "Market cap", 44, INK, family="Sans", weight=500)
            s += T(MX + MW - 50, MY + 372, f'{N["mcap2"]:,}', 58, GREEN, anchor="end")
        return s
    think = cover_bubble(MX, MY, MW, MH, [("Worth", 48, INK), ("less than 0?", 50, RED)], 380)
    keys = ["wall", "board", "floor", "table"]
    art, st = make_art(slug, SET, keys, sheet, "modern_navy", "concern", think, MX, MY, MW, MH, "ne", head=8)

    d = Deck(slug, SERIES, 8, "Negative equity")
    d.cover(art, "Equity below zero. Worthless?", "Accounting")
    stake(d, "Book equity isn't a price.",
          'It\'s assets at their accounting values minus liabilities. What the shares are worth is the '
          '<span style="color:#5EC8B4">market value of equity</span>.', st)
    step(d, "The answer most people give.", verdict(["It's worth less than nothing. It's going bust."]),
         "It sounds logical: it owes more than it owns. But book assets miss what the business earns.", 72)

    px = .22
    s = ST(30, 46, "BORROW $500M, BUY BACK $500M OF SHARES", 24, RED)
    for i, (lab, a, l, e) in enumerate((("BEFORE", N["a0"], N["l0"], N["e0"]), ("AFTER", N["a1"], N["l1"], N["e1"]))):
        x0, base = 60 + i * 440, 330
        s += ST(x0 + 170, 88, lab, 28, INK, "middle", 700)
        s += _r(x0, base - a * px, 150, a * px, "#E9F1EF", rx=4, sw=3) + ST(x0 + 75, base - a * px / 2 + 10, f'{a:,}', 30, INK, "middle", 700)
        s += ST(x0 + 75, base + 36, "Assets", 24, INK, "middle", 500)
        s += _r(x0 + 190, base - l * px, 150, l * px, MUSTARD, rx=4, sw=3) + ST(x0 + 265, base - l * px / 2 + 10, f'{l:,}', 30, INK, "middle", 700)
        s += ST(x0 + 265, base + 36, "Debt", 24, INK, "middle", 500)
        s += ST(x0 + 170, base + 82, f'Book equity {e:+,}', 30, TEAL if e > 0 else RED, "middle", 700)
        s += f'<path d="M{x0 - 20},{base} L{x0 + 360},{base}" stroke="{INK}" stroke-width="3"/>'
    s += arrow(400, 200, 480)
    step(d, "How equity goes below zero.", svg(920, 440, s),
         "Assets don't move: the cash comes in and goes straight out. Debt rises $500M, book equity falls $500M.", 74)

    s = (ST(30, 50, "SAME COMPANY, SAME DAY, $M", 24, RED)
         + _r(30, 80, 400, 190, "#FDEBE5", rx=14, sw=3) + ST(230, 130, "BOOK EQUITY", 24, RED, "middle")
         + T(230, 215, f'{N["e1"]:,}', 72, RED, "middle") + ST(230, 255, "no floor", 26, INK, "middle", 500)
         + _r(490, 80, 400, 190, "#E9F1EF", rx=14, sw=3) + ST(690, 130, "MARKET CAP", 24, TEAL, "middle")
         + T(690, 215, f'{N["mcap2"]:,}', 72, GREEN, "middle") + ST(690, 255, "can't fall below 0", 26, INK, "middle", 500)
         + ST(30, 340, f'Can it pay the interest? EBIT {N["ebit"]} / interest {N["interest"]:.0f}', 32, INK, weight=600)
         + T(890, 342, f'= {N["cover"]:.1f}x', 46, TEAL, "end")
         + ST(30, 390, f'Interest: ${N["l1"]:,}M of debt at {N["rate"] * 100:.0f}%. Invented numbers.', 26, MUTE_INK, weight=500))
    step(d, "Book says -$200M. Market says $2,000M.", svg(920, 420, s),
         "Shareholders can't lose more than they put in, so the market value of equity stops at zero.", 66)
    say(d, slug, "Using book equity to weight WACC or value the shares. Both use market values.")
    wr_recap(d, "Negative equity means it's worth less than zero.",
             ["Book equity is assets minus liabilities, at accounting values.",
              f'Debt-funded buybacks: ${N["e0"]}M - ${N["buyback"]}M = -${-N["e1"]}M of book equity.',
              f'The shares are worth their market cap: ${N["mcap2"]:,}M. Never below zero.',
              f'The real test: EBIT / interest = ${N["ebit"]}M / ${N["interest"]:.0f}M = {N["cover"]:.1f}x.'])
    cta(d, "Book isn't market.", "Negative book equity is an accounting result. Value comes from what the business earns.",
        "Save this for your accounting round.")
    cap = """Book equity is negative. Is the company worth less than zero? Most people say yes. It isn't.

Book equity is just assets minus liabilities, at accounting values. It isn't a price.

An invented company has $800M of assets and $500M of debt, so book equity is $300M. It borrows $500M more and spends all of it buying back shares. Assets don't move. Debt is now $1,000M. Book equity: $300M - $500M = -$200M.

Meanwhile the market values the shares at $2,000M, because the business still earns. Shareholders can't lose more than they put in, so that number never goes below zero.

The better question is whether it can pay the interest: $1,000M at 6% is $60M a year, and EBIT of $300M covers that 5 times.

A good accounting question to have ready for an investment banking interview.

Save it for your accounting round.

Send this to a friend who's revising balance sheet questions.

#investmentbanking #ibinterview #accounting #financeinterview"""
    alt = ("Drawn cover: a banker in a vault looks at a board, assets 800, liabilities 1,000, book equity -200, thinking "
           "'Worth less than 0?'. The title asks: Equity below zero. Worthless?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 3: organic growth

def deck_organic_growth():
    slug = "c4-organic-growth"
    SET, A = cafe(hero_x=960)
    MX, MY, MW, MH = A["menu"]

    def sheet(show):
        s = _r(MX + 30, MY + 30, MW - 60, MH - 60, "#FBF7EE", rx=10, sw=4)
        s += T(MX + 70, MY + 100, "REVENUE, $M", 34, INK, family="Sans", weight=700, extra='letter-spacing="4"')
        s += f'<path d="M{MX + 70},{MY + 120} L{MX + MW - 70},{MY + 120}" stroke="{INK}" stroke-width="3"/>'
        for i, (k, v, c) in enumerate((("Last year", f'{N["rev0"]:,}', INK), ("This year", f'{N["rev1"]:,}', INK),
                                       ("Growth", f'+{N["reported"] * 100:.0f}%', RED))):
            y = MY + 180 + i * 62
            s += T(MX + 70, y, k, 40, INK, family="Sans", weight=500) + T(MX + MW - 70, y, v, 48, c, anchor="end")
        if show:
            s += T(MX + 70, MY + 372, "Organic", 40, INK, family="Sans", weight=600)
            s += T(MX + MW - 70, MY + 374, f'+{N["organic"] * 100:.0f}%', 52, TEAL, anchor="end")
            s += f'<path d="M{MX + MW - 230},{MY + 290} L{MX + MW - 60},{MY + 290}" stroke="{RED}" stroke-width="6"/>'
        return s
    think = cover_bubble(MX, MY, MW, MH, [("Growing", 46, INK), ("20%?", 58, RED)], 300)
    keys = ["wall", "board", "back", "floor", "counter"]
    art, st = make_art(slug, SET, keys, sheet, "modern_suit_f2", "shrug", think, MX, MY, MW, MH, "og", stake_x=690,
                       head=6, brow=1)

    d = Deck(slug, SERIES, 8, "Organic growth")
    d.cover(art, "Revenue up 20%. Growing 20%?", "Comps")
    stake(d, "Some growth is bought.",
          'Interviewers want the growth the business made itself: <span style="color:#5EC8B4">organic growth</span>, '
          'without acquisitions or currency moves.', st)
    step(d, "The answer most people give.", verdict(["20%. Revenue went from $1,000M to $1,200M."]),
         "The arithmetic is right. The answer isn't: it counts a whole chain the company bought as growth.", 72)

    bars = [("Last year", 0, N["rev0"], INK), ("Organic", N["rev0"], N["org_add"], TEAL),
            ("Acquired", N["rev0"] + N["org_add"], N["acq"], MUSTARD),
            ("Currency", N["rev0"] + N["org_add"] + N["acq"], N["fx"], "#B9B2A6"), ("This year", 0, N["rev1"], INK)]
    s = ST(30, 46, "WHERE THE $200M CAME FROM, $M", 24, RED)
    lo, base, k = 900, 410, 1.0                                   # the axis starts at $900M so the steps show
    for i, (lab, start, v, col) in enumerate(bars):
        x = 40 + i * 172
        top = start + v
        hgt = (top - (start if start else lo)) * k
        ytop = base - (top - lo) * k
        s += _r(x, ytop, 140, hgt, col, rx=4, sw=3)
        val = f'{v:,}' if not start else f'+{v}'
        s += T(x + 70, ytop - 14, val, 32, INK, "middle")
        s += ST(x + 70, base + 38, lab, 24, INK, "middle", 600)
    s += f'<path d="M30,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>'
    s += ST(30, base + 80, "Axis starts at $900M.", 22, MUTE_INK, weight=500)
    step(d, "Split the $200M.", svg(920, 520, s),
         "An invented café chain. It bought a rival chain this year, and currency moves added $10M.", 80)

    s = (ST(30, 50, "TAKE OUT WHAT WAS BOUGHT, THEN CURRENCY", 24, RED)
         + T(460, 150, f'({N["rev1"]:,} - {N["acq"]} - {N["fx"]}) / {N["rev0"]:,}', 54, INK, "middle")
         + f'<path d="M30,195 L890,195" stroke="{INK}" stroke-width="3"/>'
         + T(460, 290, f'= {N["org_rev"]:,} / {N["rev0"]:,} = +{N["organic"] * 100:.0f}%', 66, TEAL, "middle")
         + ST(460, 350, f'Acquisition {N["pts_acq"]:.0f} points, currency {N["pts_fx"]:.0f} point', 30, INK, "middle", 500))
    step(d, "Organic growth: 5%.", svg(920, 380, s),
         "Same businesses, same exchange rates, both years. That's the number to compare across a comp set.", 80)
    say(d, slug, "Taking an acquisition out of this year but leaving a business it sold in last year's base. Both years need the same businesses.")
    wr_recap(d, "20% growth: revenue went from $1,000M to $1,200M.",
             [f'Take out the acquired chain: ${N["acq"]}M.', f'Take out currency: ${N["fx"]}M.',
              f'Organic: ${N["org_rev"]:,}M / ${N["rev0"]:,}M = +{N["organic"] * 100:.0f}%.',
              "Compare companies on organic growth."])
    cta(d, "Ask where growth came from.", "Reported growth, minus acquisitions, minus currency, is the growth the business made.",
        "Save this for your comps round.")
    cap = """Revenue went from $1,000M to $1,200M. Is the company growing 20%? That's the answer most people give, and it's wrong.

Interviewers want organic growth: what the business grew by itself, without acquisitions and currency moves.

An invented café chain. This year it bought a rival chain that added $140M of revenue, and currency moves added another $10M.

Take both out: $1,200M - $140M - $10M = $1,050M. Against last year's $1,000M, organic growth is 5%.

So reported growth is 20%, but 14 points of it were bought and 1 point came from exchange rates. When you compare companies in a comp set, use the 5%.

And if the company sold a business, take it out of last year's revenue too, so both years cover the same businesses.

A good one for the comps part of an investment banking interview.

Save it for your comps round.

Send this to a friend who's building a comp set this week.

#investmentbanking #ibinterview #valuation #financeinterview"""
    alt = ("Drawn cover: a banker in a café shrugs at a chalkboard, revenue last year 1,000, this year 1,200, growth "
           "+20%, thinking 'Growing 20%?'. The title asks: Revenue up 20%. Growing 20%?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 4: anywhere else

def deck_anywhere_else():
    slug = "c4-anywhere-else"
    SET, A = interview_room()
    # interview_room has no board; added on the z .5 layer at the other sets' screen position (as in bank_c2)
    MX, MY, MW, MH = BOARD
    SET = dict(SET)
    SET["board"] = (.5, _r(MX - 20, MY - 20, MW + 40, MH + 40, "#3F444F", rx=12, sw=4) + _r(MX, MY, MW, MH, "#F7F5F2", rx=6, sw=3))

    def sheet(show):
        s = board_text(MX, MY, MW, "INTERVIEWER'S NOTES")
        s += T(MX + 50, MY + 160, "Q: Interviewing", 46, INK) + T(MX + 50, MY + 220, "anywhere else?", 46, RED)
        if show:
            for i, lab in enumerate(("Honest", "Focused", "Timing")):
                x = MX + 50 + i * 245
                s += tick(x, MY + 300, TEAL, .9) + T(x + 60, MY + 310, lab, 36, INK, family="Sans", weight=600)
        return s
    think = cover_bubble(MX, MY, MW, MH, [("What do", 46, INK), ("I say?", 54, RED)], 300)
    keys = ["wall", "board", "floor", "chairs", "table"]
    art, st = make_art(slug, SET, keys, sheet, "modern_grey", "concern", think, MX, MY, MW, MH, "ae", head=8)

    d = Deck(slug, SERIES, 8, "Interviewing anywhere else?")
    d.cover(art, "Interviewing anywhere else?", "Fit")
    stake(d, "It isn't small talk.",
          'They\'re checking that you\'re <span style="color:#5EC8B4">honest</span>, that your story hangs together, and '
          'how soon they may need to decide.', st)
    step(d, "The two answers most people give.",
         verdict(["No, only here.", "Yes: three banks, a consulting firm and a tech job."], width=26, size=32),
         "The first is a fib they can catch. The second says you'd take anything.", 66)
    s = (ST(30, 50, "WHAT YOUR ANSWER HAS TO SHOW", 24, RED)
         + boxes_row([("HONEST", ["True, and", "easy to check"]), ("FOCUSED", ["The same", "kind of role"]),
                      ("TIMING", ["Any offer", "or deadline"])], y=80, h=220, arrows=False))
    step(d, "What they're really checking.", svg(920, 330, s),
         "A good answer passes all three in about 15 seconds.", 76)
    s = (ST(30, 50, "THREE SENTENCES", 24, RED)
         + boxes_row([("1  YES", ["If it's true.", "No names", "needed"]), ("2  FOCUS", ["The same", "kind of role"]),
                      ("3  WHY HERE", ["One real", "reason"])], y=80, h=230))
    step(d, "Yes, focus, why here.", svg(920, 340, s),
         "End on this firm, with a reason only this firm fits. Then stop talking.", 80)
    say(d, slug, "Hiding an offer deadline. If you have one, say so politely, so they can plan around it.")
    wr_recap(d, "\"No, only here.\" Or a list of every firm you've applied to.",
             ["Be honest: say yes if it's true.", "Keep it to the same kind of role.",
              "End on why this firm, with a real reason.", "Mention any offer deadline, politely."])
    cta(d, "True, short, consistent.", "One sentence of yes, one of focus, one of why them. Nothing you'd have to take back.",
        "Save this for your superday.")
    cap = """"Are you interviewing anywhere else?" 2 answers sink people: "no, only here" when it isn't true, and the full list.

It sounds like small talk. It isn't. They're checking 3 things: that you're honest, that your story hangs together, and how soon they may need to decide.

"No, only here" falls apart the day you get another offer. Reel off 3 banks, a consulting firm and a tech job and you sound like you'd take anything.

The answer that works takes about 15 seconds:
1. Yes, if it's true. No names needed.
2. All for the same kind of role, say M&A analyst, which fits what you've told them.
3. Why this group stands out, with 1 reason that's really yours.

Holding an offer that runs out in 2 weeks? Say so, politely. It helps them plan.

Worth rehearsing before any investment banking superday.

Save it for your superday.

Send this to a friend who's in the middle of recruiting.

#investmentbanking #ibinterview #ibrecruiting #superday"""
    alt = ("Drawn cover: a candidate in an interview room looks at a board of interviewer's notes reading 'Q: Interviewing "
           "anywhere else?', thinking 'What do I say?'. The title asks: Interviewing anywhere else?")
    return d, cap, alt


BUILDERS = {"c4-dcf-vs-price": deck_dcf_vs_price, "c4-negative-equity": deck_negative_equity,
            "c4-organic-growth": deck_organic_growth, "c4-anywhere-else": deck_anywhere_else}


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
    path = DECKS.parent / "c4-checks.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    old.update(dict(checks=CHECKS, decks={**old.get("decks", {}), **rep}))
    path.write_text(json.dumps(old, indent=1) + "\n")
