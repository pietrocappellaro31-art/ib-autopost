"""
Carousel bank C1 (docs/carousels-bank/plan.md): four Technical of the Day decks, one each for accounting, EV, DCF and
LBO, ready for the 08:00 ET slot and NOT queued (Backup Creator and Pietro decide).

Topics, none of them a carousel or caption topic in posts.json (checked 13 Dec 2026 against all 69 carousels and 64
Reels; w1-12 lists prepaid expenses only as one NWC line, n1-07 is about terminal value methods):
  c1-prepaid-expense   accounting  You prepay $120 of insurance. What's today's expense?
  c1-negative-ev       EV          Can enterprise value be negative?
  c1-wacc-or-growth    DCF         Cut WACC 1% or add 1% to growth: which adds more value?
  c1-lbo-leverage      LBO         More debt: a better LBO?

Every number is worked in numbers() and asserted in _check(); the decks print the figures from there. All companies
and amounts are invented (illustrative). Assumptions are stated on the slides.

    python3 build/bank_c1.py            render all four, check, write contact sheets and captions
    python3 build/bank_c1.py <slug>     one deck
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from bank_lib import (ARROW, BOOKMARK, DECKS, INK, OUT, PAPER, RED, TEAL, TEAL_ON_INK, WHITE, Deck, T, bubble,  # noqa: E402
                      caption_check, contact_sheet, crop, headline, person, still)
from reel_film import GREEN, MUSTARD, _r, cafe, cam_x, cam_y, deal_room, factory, lay, vault  # noqa: E402

SERIES = "Technical of the Day"


# ------------------------------------------------------------------------------------------------ numbers

def numbers():
    n = {}
    # prepaid: $120 for 12 months of insurance, paid on 1 Jan; 25% tax, tax assumed to follow the books
    n["pp_month"] = 120 / 12
    n["pp_tax"] = n["pp_month"] * .25
    n["pp_ni"] = -(n["pp_month"] - n["pp_tax"])
    n["pp_cfo_m1"] = n["pp_ni"] + n["pp_month"]            # NI plus the fall in the prepaid asset
    n["pp_assets_m1"] = n["pp_cfo_m1"] - n["pp_month"]     # cash up, prepaid down
    n["pp_year_ni"] = n["pp_ni"] * 12
    n["pp_year_cash"] = -120 + n["pp_tax"] * 12
    # negative EV: 10M shares at $5, debt $20M, cash $100M (preferred, NCI: none)
    n["ev_equity"] = 10 * 5
    n["ev"] = n["ev_equity"] + 20 - 100
    n["ev_netcash"] = 100 - 20
    # DCF: FCF $100 a year, years 1 to 5, then growing at g forever (Gordon growth on year 5 FCF)

    def dcf(w, g):
        pv = sum(100 / (1 + w) ** t for t in range(1, 6))
        tv = 100 * (1 + g) / (w - g)
        pv_tv = tv / (1 + w) ** 5
        return dict(pv=pv, tv=tv, pv_tv=pv_tv, ev=pv + pv_tv, df5=1 / (1 + w) ** 5)
    n["base"], n["lowwacc"], n["highg"] = dcf(.10, .02), dcf(.09, .02), dcf(.10, .03)
    # LBO: buy for $1,000; debt not repaid, interest paid from the company's cash, no fees; sold after 5 years
    for k, debt in (("a", 500), ("b", 700)):
        eq = 1000 - debt
        for case, exit_ in (("up", 1500), ("down", 800)):
            moic = (exit_ - debt) / eq
            n[f"lbo_{k}_{case}"] = dict(eq=eq, debt=debt, exit_eq=exit_ - debt, moic=moic, irr=moic ** (1 / 5) - 1)
    return n


N = numbers()


def _check():
    assert N["pp_month"] == 10 and N["pp_tax"] == 2.5 and N["pp_ni"] == -7.5 and N["pp_cfo_m1"] == 2.5
    assert N["pp_assets_m1"] == -7.5                       # = the fall in equity (retained earnings): balanced
    assert N["pp_year_ni"] == -90 and N["pp_year_cash"] == -90
    assert N["ev_equity"] == 50 and N["ev"] == -30 and N["ev_netcash"] == 80
    b, a, g = N["base"], N["lowwacc"], N["highg"]
    assert round(b["ev"]) == 1171 and round(b["tv"]) == 1275 and round(b["pv"]) == 379 and round(b["pv_tv"]) == 792
    assert round(a["ev"]) == 1336 and round(a["tv"]) == 1457 and round(a["pv"]) == 389 and round(a["pv_tv"]) == 947
    assert round(g["ev"]) == 1293 and round(g["tv"]) == 1471 and round(g["pv"]) == 379 and round(g["pv_tv"]) == 914
    assert round(a["ev"] - b["ev"]) == 165 and round(g["ev"] - b["ev"]) == 122
    assert round((a["ev"] / b["ev"] - 1) * 100, 1) == 14.1 and round((g["ev"] / b["ev"] - 1) * 100, 1) == 10.4
    assert g["tv"] > a["tv"]                               # growth gives the bigger terminal value, and still loses
    assert round(b["df5"], 3) == .621 and round(a["df5"], 3) == .650
    L = {k: (round(v["moic"], 2), round(v["irr"] * 100, 1)) for k, v in N.items() if k.startswith("lbo_")}
    assert L == {"lbo_a_up": (2.0, 14.9), "lbo_a_down": (.6, -9.7), "lbo_b_up": (2.67, 21.7), "lbo_b_down": (.33, -19.7)}, L
    assert N["lbo_a_up"]["exit_eq"] == 1000 and N["lbo_b_up"]["exit_eq"] == 800
    assert N["lbo_a_down"]["exit_eq"] == 300 and N["lbo_b_down"]["exit_eq"] == 100


_check()


COVER_ZOOM, COVER_DY, PX, PSCALE, PDROP = .6, 120, 60, 1.8, 190   # the whole board; the character large, head
# and shoulders along the board's lower left edge (dropped PDROP behind the counter), clear of the numbers
COVER_BOX = (0, 465, 1080, 1185)                       # 1080 x 720 of the 1080 x 1920 frame: board top to bubble


def cover_cam(MX, MY, MW, MH):
    return cam_x(MX + MW / 2, .5), cam_y(MY + MH / 2 + COVER_DY, .5), COVER_ZOOM


def cover_bubble(MX, MY, MW, MH, lines, w):
    """The thought bubble on the board layer (so it lines up with the board), over the board's lower right."""
    return bubble(MX + MW - w / 2 - 20, MY + MH - 40, lines, w=w, h=170, tail=(-w / 2 - 10, 120))
STAKE_BOX = (40, 650, 1040, 1270)                      # the whole board, centred (1000 x 620)


def stake_cam(MX, MY, MW, MH):
    """The board in full (as the Reels' board_cam: .40 fills about 840 screen px)."""
    return cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2, .5), .40


def m(x):
    """$1,171 style."""
    return f"${x:,.0f}"


# ------------------------------------------------------------------------------------------------ shared slide bits

def pic(png, h=None):
    return f'<img class="pic" src="{pathlib.Path(png).resolve().as_uri()}"' + (f' style="height:{h}px;object-fit:cover"' if h else '') + '>'


def stake(d, head, body, png):
    return d.slide(INK, WHITE, drawn=True, inner=(
        f'{headline(head, 76)}<div class="body" style="font-size:36px;font-weight:500">{body}</div>{pic(png, 570)}'))


def step(d, head, diagram, body, size=70, mistake=None):
    inner = headline(head, size) + diagram + f'<div class="body">{body}</div>'
    if mistake:
        inner += (f'<div><span class="pill" style="background:{RED}">Common mistake</span>'
                  f'<div class="body" style="margin-top:10px;font-size:31px">{mistake}</div></div>')
    return d.slide(PAPER, INK, drawn=True, inner=inner)


def plain(d, head, body, mistake=None, answer=None, size=72):
    inner = headline(head, size) + f'<div class="body">{body}</div>'
    if answer:
        inner += (f'<div><span class="pill" style="background:{TEAL}">Say this</span>'
                  f'<div class="body" style="margin-top:10px">{answer}</div></div>')
    if mistake:
        inner += (f'<div><span class="pill" style="background:{RED}">Common mistake</span>'
                  f'<div class="body" style="margin-top:10px;font-size:31px">{mistake}</div></div>')
    return d.slide(PAPER, INK, inner=inner)


def recap(d, items):
    rows = "".join(
        f'<div style="display:flex;gap:22px;align-items:flex-start;padding:15px 0;border-top:1px solid rgba(255,255,255,.22)">'
        f'<span style="font-family:Serif,serif;font-weight:700;font-size:38px;color:{RED};width:34px;flex:none">{i}</span>'
        f'<div style="font-size:33px;line-height:1.28;font-weight:500">{t}</div></div>' for i, t in enumerate(items, 1))
    return d.slide(INK, WHITE, cue="Save", icon=BOOKMARK, inner=(
        headline("The whole thing.", 80) + f'<div>{rows}<div style="border-top:1px solid rgba(255,255,255,.22)"></div></div>'))


def cta(d, head, line, ask):
    return d.slide(RED, WHITE, accent=WHITE, cue="Save", icon=BOOKMARK, inner=(
        f'<h1 style="font-size:104px">{head}</h1>'
        f'<div style="background:#fff;color:{INK};border-radius:16px;padding:30px 34px;font-size:34px;line-height:1.35">{line}</div>'
        f'<div class="body" style="font-size:38px;font-weight:600">{ask}</div>'))


def svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" style="display:block;background:#fff;border:3px solid {INK};'
            f'border-radius:18px">{body}</svg>')


def ST(x, y, text, size, fill=INK, anchor="start", weight=600, family="Sans"):
    return T(x, y, text, size, fill, anchor, weight, family)


def board_layers(SET, keys, board="", person_svg="", thought="", front=""):
    z = {k: v[0] for k, v in SET.items()}
    out = []
    for k in keys:
        extra = board + thought if k in ("board",) else front if k in ("table", "counter", "bench") else ""
        out.append(lay(z[k], SET[k][1] + extra))
        if k == "floor":
            out.append(lay(.8, person_svg))
    return out


# ------------------------------------------------------------------------------------------------ deck 1: prepaid

def deck_prepaid():
    slug = "c1-prepaid-expense"
    SET, A = cafe(hero_x=960)
    MX, MY, MW, MH = A["menu"]
    # the menu board becomes the café's insurance bill
    bill = (_r(MX + 30, MY + 30, MW - 60, MH - 60, "#FBF7EE", rx=10, sw=4)
            + T(MX + 70, MY + 100, "SHOP INSURANCE", 36, INK, family="Sans", weight=700, extra='letter-spacing="3"')
            + T(MX + 70, MY + 148, "12 months from 1 Jan", 28, INK, family="Sans", weight=500)
            + T(MX + 70, MY + 268, "$120", 110, INK)
            + f'<g transform="rotate(-7 {MX + 190} {MY + 345})">'
            + f'<rect x="{MX + 75}" y="{MY + 300}" width="230" height="86" rx="10" fill="none" stroke="{RED}" stroke-width="8"/>'
            + T(MX + 190, MY + 365, "PAID", 60, RED, anchor="middle", family="Sans", weight=700) + '</g>')
    owner = person("pp1", "lady_red", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="point", head=-6, brow=.6)
    think = cover_bubble(MX, MY, MW, MH, [("Expense", 54, INK), ("today?", 54, RED)], 360)
    keys = ["wall", "board", "back", "floor", "counter"]
    art = still(slug, "cover", board_layers(SET, keys, bill, owner["svg"], think), [owner],
                cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    # the stake still: the year as 12 boxes on the board, January used
    cal = _r(MX + 30, MY + 30, MW - 60, MH - 60, "#FBF7EE", rx=10, sw=4)
    for i, mo in enumerate("JFMAMJJASOND"):
        x, y = MX + 62 + (i % 6) * 103, MY + 70 + (i // 6) * 170
        cal += _r(x, y, 90, 140, RED if i == 0 else "#E9F1EF", rx=8, sw=3)
        cal += T(x + 45, y + 48, mo, 38, "#fff" if i == 0 else INK, anchor="middle", family="Sans", weight=700)
        cal += T(x + 45, y + 110, "$10", 34, "#fff" if i == 0 else TEAL, anchor="middle")
    owner2 = person("pp2", "lady_red", 690, "hold_up", head=-8, brow=.8, mouth=1)
    st = still(slug, "stake", board_layers(SET, keys, cal, owner2["svg"]), [owner2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "Prepaid expenses")
    d.cover(art, "$120 prepaid. Expense today?", "Accounting")
    stake(d, "Paying isn't the same as using.",
          'The cash leaves on day 1. The <span style="color:#5EC8B4">expense</span> arrives a month at a time.', st)

    bs = svg(920, 330,
             ST(40, 60, "ASSETS", 26, RED) + ST(620, 60, "LIABILITIES + EQUITY", 22, RED)
             + f'<path d="M590,30 L590,300" stroke="{INK}" stroke-width="3"/><path d="M30,80 L890,80" stroke="{INK}" stroke-width="3"/>'
             + ST(40, 145, "Cash", 36, INK, weight=500) + T(560, 145, "-$120", 44, RED, "end")
             + ST(40, 225, "Prepaid expense", 36, INK, weight=500) + T(560, 225, "+$120", 44, TEAL, "end")
             + f'<path d="M30,262 L570,262" stroke="{INK}" stroke-width="3"/>'
             + ST(40, 305, "Total", 32, INK) + T(560, 305, "$0", 40, INK, "end")
             + ST(620, 145, "No change", 36, INK, weight=500) + T(880, 305, "$0", 40, INK, "end"))
    step(d, "Day 1: one asset becomes another.", bs,
         'Cash becomes a <b class="k">prepaid expense</b>, an asset. The income statement doesn\'t move. Cash flow from '
         'operations shows -$120.', 66)

    boxes = ""
    for i, mo in enumerate("JFMAMJJASOND"):
        x = 30 + i * 72
        boxes += (f'<rect x="{x}" y="60" width="62" height="120" rx="8" fill="{RED if i == 0 else "#E9F1EF"}" stroke="{INK}" stroke-width="3"/>'
                  + ST(x + 31, 105, mo, 28, "#fff" if i == 0 else INK, "middle", 700)
                  + T(x + 31, 160, "10", 30, "#fff" if i == 0 else TEAL, "middle"))
    boxes += (ST(30, 40, "$120 / 12 MONTHS = $10 A MONTH", 26, RED)
              + ST(30, 240, "Prepaid left after January", 32, INK, weight=500) + T(890, 240, "$110", 46, TEAL, "end")
              + ST(30, 300, "Insurance expense in January", 32, INK, weight=500) + T(890, 300, "$10", 46, RED, "end"))
    step(d, "Each month, $10 gets used up.", svg(920, 330, boxes),
         "Every month, $10 moves from the asset to the income statement as insurance expense. By December the asset is $0.", 70)

    rows = [("Income statement", None), ("Insurance expense", "-$10.0"), ("Tax saved (25%)", "+$2.5"), ("Net income", "-$7.5"),
            ("Cash flow statement", None), ("Net income", "-$7.5"), ("Prepaid expense down", "+$10.0"), ("Cash", "+$2.5"),
            ("Balance sheet", None), ("Cash +$2.5, prepaid -$10", "-$7.5"), ("Retained earnings", "-$7.5")]
    tbl = ""
    y = 40
    for label, val in rows:
        if val is None:
            tbl += ST(30, y + 4, label.upper(), 24, RED)
            y += 40
        else:
            col = TEAL if val.startswith("+") else RED if val.startswith("-") else INK
            tbl += ST(30, y, label, 30, INK, weight=500) + T(890, y, val, 34, col, "end")
            tbl += f'<path d="M30,{y + 14} L890,{y + 14}" stroke="#DDD" stroke-width="1.5"/>'
            y += 46
    assert y - 30 < 560
    step(d, "January, all three statements.", svg(920, y - 10, tbl),
         "Assets fall $7.5, equity falls $7.5. It balances. (Illustrative; tax assumed to follow the books.)", 62)

    plain(d, "Flip it and you get deferred revenue.",
          "Pay before you use it: an asset, a prepaid expense. Get paid before you deliver: a liability, deferred revenue. "
          "Same timing gap, opposite sides.",
          mistake="Expensing the whole $120 on day 1. Profit is understated in January and overstated for the next 11 months.",
          size=66)
    recap(d, ["Pay $120 upfront: cash down, prepaid expense up. No expense yet.",
              "Each month, $10 moves to the income statement.",
              "January: net income -$7.5, cash +$2.5, both sides -$7.5.",
              "Over the year: $120 of expense, $90 lower profit after tax."])
    cta(d, "Paid isn't spent.", "Cash leaves when you pay. The expense lands when you use what you paid for.",
        "Save this for your accounting round.")
    cap = """You prepay $120 for a year of insurance. What's the expense today? $0.

Paying for something and using it up are different events. On day 1 cash falls $120 and a prepaid expense, an asset, rises $120. The income statement doesn't move.

Each month $10 of it gets used, so $10 of insurance expense lands on the income statement and the asset falls $10. At a 25% tax rate January's net income is $7.5 lower, cash is $2.5 higher, and the balance sheet still balances.

It's the mirror image of deferred revenue, and it's a common accounting question in an investment banking interview because it tests whether you know when an expense is recognised.

(Illustrative numbers; tax assumed to follow the books.)

Save it for your next accounting round.

Send this to a friend who's learning the three statements.

#investmentbanking #ibinterview #accounting #financeinterview"""
    alt = ("Drawn cover: a café owner points at her shop insurance bill, $120 stamped PAID, and thinks 'Expense today?'. "
           "The title asks: $120 prepaid. Expense today?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 2: negative EV

def deck_negative_ev():
    slug = "c1-negative-ev"
    SET, A = vault(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def sheet(show_ev):
        s = T(MX + 50, MY + 70, "THE COMPANY", 34, INK, family="Sans", weight=700, extra='letter-spacing="4"')
        s += f'<path d="M{MX + 50},{MY + 90} L{MX + MW - 50},{MY + 90}" stroke="{INK}" stroke-width="3"/>'
        for i, (k, v, c) in enumerate((("Equity value", "$50M", INK), ("+ Debt", "$20M", INK), ("- Cash", "$100M", TEAL))):
            y = MY + 150 + i * 58
            s += T(MX + 50, y, k, 42, INK, family="Sans", weight=500) + T(MX + MW - 50, y, v, 48, c, anchor="end")
        if show_ev:      # the result sits mid-board, clear of the character (lower left) and the bubble (lower right)
            s += f'<path d="M{MX + 50},{MY + 290} L{MX + MW - 50},{MY + 290}" stroke="{INK}" stroke-width="5"/>'
            s += T(MX + 170, MY + 360, "EV =", 60, INK) + T(MX + 330, MY + 360, "-$30M", 72, RED)
        return s
    # cash bundles on the counting table
    bundles = "".join(_r(330 + (k % 4) * 190, 880 - 26 * (k // 4 + 1), 170, 24, GREEN, rx=3, sw=2.6)
                      + f'<rect x="{400 + (k % 4) * 190}" y="{880 - 26 * (k // 4 + 1)}" width="30" height="24" fill="#F2E6C8" stroke="{INK}" stroke-width="2"/>'
                      for k in range(16))
    man = person("ev1", "modern_navy", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="concern", head=8)
    think = cover_bubble(MX, MY, MW, MH, [("Below", 54, INK), ("zero?", 58, RED)], 320)
    keys = ["wall", "board", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, sheet(True), man["svg"], think, bundles), [man],
                cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("ev2", "modern_navy", 640, "point", head=-6, brow=.8)
    st = still(slug, "stake", board_layers(SET, keys, sheet(False), man2["svg"], "", bundles), [man2],
               stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "Negative enterprise value")
    d.cover(art, "Can EV go below zero?", "Enterprise value")
    stake(d, "It sounds like a trick. It isn't.",
          'If EV means "what the company is worth", below zero sounds impossible. It\'s a <span style="color:#5EC8B4">bridge</span>, '
          'and bridges can go negative.', st)
    formula = svg(920, 260,
                  T(460, 110, "EV = equity value", 58, INK, "middle") + T(460, 190, "+ debt  - cash", 58, INK, "middle")
                  + ST(460, 240, "(plus preferred and minority interest; none here)", 24, "#666", "middle", 500))
    step(d, "Start from the bridge.", formula,
         'Equity value can\'t go below zero: a share price can\'t. <b class="k">Cash is subtracted</b>, so EV can.', 72)
    base = 300
    px = 2.2
    wf = (f'<path d="M40,{base} L880,{base}" stroke="{INK}" stroke-width="3"/>'
          + _r(70, base - 50 * px, 150, 50 * px, INK, rx=4, sw=3) + T(145, base - 50 * px - 14, "$50M", 34, INK, "middle")
          + ST(145, base + 40, "Equity", 26, INK, "middle")
          + _r(270, base - 70 * px, 150, 20 * px, MUSTARD, rx=4, sw=3) + T(345, base - 70 * px - 14, "+$20M", 34, INK, "middle")
          + ST(345, base + 40, "Debt", 26, INK, "middle")
          + _r(470, base - 70 * px, 150, 100 * px, TEAL, rx=4, sw=3) + T(545, base - 20 * px + 12, "-$100M", 34, "#fff", "middle")
          + ST(545, base - 70 * px - 14, "Cash", 26, INK, "middle")
          + _r(690, base, 150, 30 * px, RED, rx=4, sw=3) + T(765, base + 30 * px + 44, "-$30M", 40, RED, "middle")
          + ST(765, base - 14, "EV", 30, INK, "middle", 700))
    step(d, "Cash bigger than everything else.", svg(920, 450, f'<g transform="translate(0,20)">{wf}</g>'),
         "10M shares at $5 is $50M. Add $20M of debt, subtract $100M of cash: EV is -$30M. (An invented company.)", 66)
    split = svg(920, 300,
                _r(30, 40, 400, 220, "#F1ECE4", rx=14, sw=3) + ST(230, 100, "YOU PAY", 26, RED, "middle")
                + T(230, 190, "$50M", 80, INK, "middle") + ST(230, 235, "for every share", 26, INK, "middle", 500)
                + _r(490, 40, 400, 220, "#E9F1EF", rx=14, sw=3) + ST(690, 100, "YOU GET", 26, RED, "middle")
                + T(690, 190, "$80M", 80, TEAL, "middle") + ST(690, 235, "net cash, plus the business", 26, INK, "middle", 500)
                + T(460, 170, "<", 70, INK, "middle"))
    step(d, "What the market is saying.", split,
         "The business itself is priced at -$30M. The market expects it to burn cash, or doubts the cash will ever reach "
         "shareholders.", 72)
    plain(d, "Then skip the EV multiples.",
          "EV / EBITDA of -3x tells you nothing. Look at the cash, how fast it's being spent, and who can get at it.",
          mistake="Saying EV can't be negative because a company can't be worth less than zero. Equity value can't. EV can.",
          size=72)
    recap(d, ["EV = equity value + debt - cash (+ preferred, minority interest).",
              "Equity value can't go below zero. EV can.",
              "$50M + $20M - $100M = -$30M.",
              "It means the market prices the business below its net cash."])
    cta(d, "Yes, it can.", "When cash is bigger than equity value plus debt, enterprise value goes below zero.",
        "Save this for your valuation round.")
    cap = """Can enterprise value be negative? Yes. Interviewers like this one because it sounds impossible.

EV is a bridge: equity value plus debt minus cash. A share price can't fall below zero, so equity value can't either. But cash gets subtracted. That's where it turns.

Take an invented company. 10M shares at $5 makes $50M of equity value. It has $20M of debt and $100M of cash. So $50M + $20M - $100M = -$30M.

Think about what that means. You'd pay $50M for every share and walk away with $80M of net cash, plus the business thrown in. The market's pricing the business itself below zero, because it expects the cash to be burned or doubts shareholders will ever see it.

EV multiples stop meaning anything here. Expect it in the valuation part of an investment banking interview.

Save it for your valuation round.

Send this to a friend who's prepping enterprise value questions.

#investmentbanking #ibinterview #valuation #enterprisevalue"""
    alt = ("Drawn cover: a banker in a vault looks worried at a board that reads equity value $50M, plus debt $20M, minus "
           "cash $100M, EV -$30M, and thinks 'Below zero?'. The title asks: Can EV (enterprise value) go below zero?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 3: WACC or growth

def deck_wacc_or_growth():
    slug = "c1-wacc-or-growth"
    SET, A = deal_room(hero_x=1000)
    MX, MY, MW, MH = A["screen"]
    b, a, g = N["base"], N["lowwacc"], N["highg"]

    def cards(reveal):
        s = ""
        for i, (lab, frm, to, col) in enumerate((("WACC", "10%", "9%", TEAL), ("GROWTH", "2%", "3%", INK))):
            x = MX + 50 + i * 370
            s += _r(x, MY + 60, 330, 300, "#FBF7EE", rx=14, sw=4)
            s += T(x + 165, MY + 130, lab, 40, INK, anchor="middle", family="Sans", weight=700, extra='letter-spacing="3"')
            s += T(x + 165, MY + 245, f"{frm} → {to}", 54, col, anchor="middle")
            if reveal:
                val = m(a["ev"]) if i == 0 else m(g["ev"])
                s += T(x + 165, MY + 330, val, 46, RED if i else GREEN, anchor="middle")
        return s
    wm = person("wg1", "modern_suit_f2", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="hold_up", head=-8, brow=.9)
    think = cover_bubble(MX, MY, MW, MH, [("Which adds", 46, INK), ("more?", 56, RED)], 360)
    keys = ["wall", "board", "chairs", "floor", "table"]
    art = still(slug, "cover", board_layers(SET, keys, cards(False), wm["svg"], think), [wm], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    wm2 = person("wg2", "modern_suit_f2", 670, "point", head=-4, brow=.5)
    st = still(slug, "stake", board_layers(SET, keys, cards(True), wm2["svg"]), [wm2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")

    d = Deck(slug, SERIES, 8, "WACC or growth")
    d.cover(art, "Cut WACC 1% or add 1% growth?", "DCF")
    stake(d, "Both close the same gap.",
          'In the terminal value formula, WACC minus g goes from 8% to 7% either way. The answer still isn\'t a '
          '<span style="color:#5EC8B4">tie</span>.', st)
    px = .16
    bars = ""
    for i in range(5):
        x = 60 + i * 110
        pv = 100 / 1.1 ** (i + 1)
        bars += _r(x, 330 - pv * px * 10 / 4, 80, pv * px * 10 / 4, TEAL, rx=4, sw=3) + ST(x + 40, 370, f"Y{i + 1}", 26, INK, "middle")
    bars += _r(640, 330 - b["pv_tv"] * px, 200, b["pv_tv"] * px, RED, rx=4, sw=3) + ST(740, 370, "Terminal", 26, INK, "middle")
    bars += T(740, 330 - b["pv_tv"] * px - 16, m(b["pv_tv"]), 36, RED, "middle") + T(280, 200, f'Years 1 to 5: {m(b["pv"])}', 32, TEAL, "middle")
    bars += f'<path d="M40,330 L880,330" stroke="{INK}" stroke-width="3"/>'
    step(d, "The base case.", svg(920, 400, bars),
         f'$100 of free cash flow a year for 5 years, then growing 2% forever. WACC 10%. Value: <b>{m(b["ev"])}</b> '
         '(present values; an invented company).', 76)
    rows = [("Base: WACC 10%, g 2%", b, INK), ("WACC 9%, g 2%", a, TEAL), ("WACC 10%, g 3%", g, INK)]
    tb = ST(30, 50, "", 1) + ST(380, 50, "TERMINAL VALUE", 22, RED) + ST(650, 50, "TOTAL VALUE", 22, RED)
    for i, (lab, v, col) in enumerate(rows):
        y = 120 + i * 80
        tb += ST(30, y, lab, 30, INK, weight=500) + T(560, y, m(v["tv"]), 38, INK, "end") + T(890, y, m(v["ev"]), 42, col if i else INK, "end")
        tb += f'<path d="M30,{y + 22} L890,{y + 22}" stroke="#DDD" stroke-width="1.5"/>'
    tb += ST(30, 360, f'Lower WACC: +{m(a["ev"] - b["ev"])} (+14.1%)', 32, TEAL, weight=700)
    tb += ST(30, 410, f'Higher growth: +{m(g["ev"] - b["ev"])} (+10.4%)', 32, INK, weight=700)
    step(d, "Lower WACC wins.", svg(920, 440, tb),
         "Growth even gives the bigger terminal value. It still loses on total value.", 76)
    df = svg(920, 300,
             _r(30, 40, 400, 220, "#E9F1EF", rx=14, sw=3) + ST(230, 100, "JOB 1", 26, RED, "middle")
             + ST(230, 160, "the terminal", 34, INK, "middle", 600) + ST(230, 205, "value formula", 34, INK, "middle", 600)
             + _r(490, 40, 400, 220, "#E9F1EF", rx=14, sw=3) + ST(690, 100, "JOB 2", 26, RED, "middle")
             + ST(690, 160, "discounting", 34, INK, "middle", 600) + ST(690, 205, "every dollar", 34, INK, "middle", 600))
    step(d, "WACC does two jobs.", df,
         f'g only touches the terminal value. WACC also discounts everything: the year 5 factor goes from '
         f'{b["df5"]:.3f} to {a["df5"]:.3f}.', 76)
    plain(d, "Then show the sensitivity table.",
          "One point on either input moved value 10% to 14% here. That's why a DCF comes with a WACC against growth table.",
          mistake="Calling it a tie because WACC minus g is 7% in both cases.", size=70)
    recap(d, ["Both moves shrink WACC minus g from 8% to 7%.",
              f'Lower WACC: {m(a["ev"])}. Higher growth: {m(g["ev"])}. Base: {m(b["ev"])}.',
              "WACC also discounts every cash flow, so it wins.",
              "Show a WACC against growth sensitivity table."])
    cta(d, "WACC works twice.", "It sits in the terminal value formula and it discounts every dollar. Growth only does the first.",
        "Save this for your DCF round.")
    cap = """Cut WACC by 1% or add 1% to terminal growth: which adds more value to a DCF? Most people say it's a tie.

Both shrink WACC minus g from 8% to 7%, so the terminal value formula looks the same. It isn't a tie.

Invented company: $100 of free cash flow a year for 5 years, then 2% growth forever, WACC 10%. Value $1,171.
WACC 9%: $1,336.
Growth 3%: $1,293.

Growth even gives the bigger terminal value, $1,471 against $1,457. It still loses, because WACC does two jobs: it sits in the terminal value formula and it discounts every cash flow, terminal value included.

This is a classic DCF question in investment banking interviews, and the follow-up is the sensitivity table.

Save it for your DCF round.

Send this to a friend who's building their first DCF.

#investmentbanking #ibinterview #dcf #valuation"""
    alt = ("Drawn cover: a woman in a deal room holds up her hand in front of two cards, WACC 10% to 9% and growth 2% to "
           "3%, thinking 'Which adds more?'. The title asks: Cut WACC 1% or add 1% growth?")
    return d, cap, alt


# ------------------------------------------------------------------------------------------------ deck 4: LBO leverage

def deck_lbo_leverage():
    slug = "c1-lbo-leverage"
    SET, A = factory(hero_x=1000)
    MX, MY, MW, MH = A["screen"]

    def funding(labels=True):
        s = T(MX + 50, MY + 60, "BUY FOR $1,000", 34, INK, family="Sans", weight=700, extra='letter-spacing="3"')
        base, px = MY + 390, .25
        for i, (lab, debt) in enumerate((("50% debt", 500), ("70% debt", 700))):
            x = MX + 140 + i * 330
            s += _r(x, base - debt * px, 180, debt * px, RED, rx=4, sw=3)
            s += _r(x, base - 1000 * px, 180, (1000 - debt) * px, TEAL, rx=4, sw=3)
            s += T(x + 90, base - debt * px / 2 + 14, f"${debt}", 38, "#fff", anchor="middle")
            s += T(x + 90, base - 1000 * px + (1000 - debt) * px / 2 + 14, f"${1000 - debt}", 38, "#fff", anchor="middle")
            if labels:   # above the bars, clear of the character and the bubble along the bottom
                s += T(x + 90, base - 1000 * px - 14, lab, 30, INK, anchor="middle", family="Sans", weight=700)
        return s
    man = person("lv1", "modern_grey", MX + PX, scale=PSCALE, ground=1060 + PDROP, pose_name="shrug", head=6, brow=1)
    think = cover_bubble(MX, MY, MW, MH, [("More", 52, INK), ("debt?", 58, RED)], 300)
    keys = ["wall", "board", "line", "floor", "bench"]
    art = still(slug, "cover", board_layers(SET, keys, funding(), man["svg"], think), [man], cover_cam(MX, MY, MW, MH))
    art = crop(art, COVER_BOX, 1080, 720, "cover-art")
    man2 = person("lv2", "modern_grey", 650, "point", head=-6, brow=.6)
    st = still(slug, "stake", board_layers(SET, keys, funding(), man2["svg"]), [man2], stake_cam(MX, MY, MW, MH))
    st = crop(st, STAKE_BOX, 920, 570, "stake-art")
    L = {k: v for k, v in N.items() if k.startswith("lbo_")}

    d = Deck(slug, SERIES, 8, "LBO leverage")
    d.cover(art, "More debt, better LBO?", "LBO")
    stake(d, "Debt is a lever with two ends.",
          'It lifts the return when the deal works and deepens the loss when it doesn\'t. Give the interviewer '
          '<span style="color:#5EC8B4">both halves</span>.', st)

    def pair(case, exit_):
        base, px = 330, .17
        s = ST(30, 46, f"SOLD FOR ${exit_:,} AFTER 5 YEARS", 26, RED)
        for i, k in enumerate(("a", "b")):
            v = L[f"lbo_{k}_{case}"]
            x = 60 + i * 440
            s += _r(x, base - v["debt"] * px, 150, v["debt"] * px, RED, rx=4, sw=3)
            s += _r(x, base - exit_ * px, 150, v["exit_eq"] * px, TEAL, rx=4, sw=3)
            s += T(x + 75, base - v["debt"] * px / 2 + 12, f'${v["debt"]}', 32, "#fff", "middle")
            s += T(x + 75, base - exit_ * px + v["exit_eq"] * px / 2 + 12, f'${v["exit_eq"]:,}', 32, "#fff", "middle")
            s += ST(x + 75, base + 40, ("50% debt", "70% debt")[i], 26, INK, "middle", 700)
            col = TEAL if v["moic"] >= 1 else RED
            s += T(x + 265, base - 150, f'{v["moic"]:.2f}x'.replace(".00x", ".0x").replace("0.60x", "0.6x"), 52, col, "middle")
            s += ST(x + 265, base - 95, f'IRR {v["irr"] * 100:.1f}%', 30, col, "middle", 700)
            s += ST(x + 265, base - 55, f'${v["eq"]:,} in, ${v["exit_eq"]:,} out', 24, INK, "middle", 500)
        return s + f'<path d="M30,{base} L890,{base}" stroke="{INK}" stroke-width="3"/>'
    setup = svg(920, 300,
                ST(30, 50, "SAME COMPANY, BOUGHT FOR $1,000", 26, RED)
                + _r(30, 80, 400, 190, "#F1ECE4", rx=14, sw=3) + T(230, 160, "$500 + $500", 48, INK, "middle")
                + ST(230, 220, "debt + fund's equity", 26, INK, "middle", 500)
                + _r(490, 80, 400, 190, "#F1ECE4", rx=14, sw=3) + T(690, 160, "$700 + $300", 48, INK, "middle")
                + ST(690, 220, "debt + fund's equity", 26, INK, "middle", 500))
    step(d, "Two ways to fund it.", setup,
         "Debt not repaid, interest paid from the company's cash, no fees, sold after 5 years. Invented numbers.", 76)
    step(d, "If it sells for $1,500.", svg(920, 400, pair("up", 1500)),
         "Debt is paid back first. The fund keeps the rest. With 70% debt it more than doubles its money.", 76)
    step(d, "If it sells for $800.", svg(920, 400, pair("down", 800)),
         "Same $200 fall in value. With 70% debt the fund loses two thirds of its money instead of 40%.", 76)
    plain(d, "So why not 90% debt?",
          "More debt means more interest. A small slip in cash flow can break a covenant or miss a payment, and the "
          "lenders can end up owning the company.",
          mistake="Saying more debt always means a higher IRR. Only when the deal goes well.", size=72)
    recap(d, ["Debt is repaid first. The fund keeps what's left.",
              "Up case: 2.0x (14.9% IRR) at 50% debt, 2.67x (21.7%) at 70%.",
              "Down case: 0.6x (-9.7%) at 50% debt, 0.33x (-19.7%) at 70%.",
              "More debt means more interest and less room for error."])
    cta(d, "Both ways.", "Leverage multiplies the gain and the loss. Say the downside before they ask.",
        "Save this for your LBO round.")
    cap = """More debt in an LBO means a higher return, right? Only if the deal goes well.

Here's an invented example. A fund buys a company for $1,000, once with 50% debt and once with 70%. We'll keep it simple: no debt repaid, interest paid from the company's cash, no fees, sold after 5 years.

It sells for $1,500. The 50% deal turns $500 into $1,000, so 2.0x and a 14.9% IRR. The 70% deal turns $300 into $800: 2.67x, 21.7%.

Now it sells for $800. The 50% deal gets $300 back (0.6x, -9.7% IRR). The 70% deal? $100 back. That's 0.33x and -19.7%.

Debt multiplies the gain and the loss. It also brings more interest and less room for error, and you'll get marked up for saying both halves in an LBO question, whether it's a private equity or an investment banking interview.

Save it for your LBO round.

Send this to a friend who's prepping for PE interviews.

#investmentbanking #ibinterview #lbo #privateequity"""
    alt = ("Drawn cover: a man in a factory shrugs in front of a board showing a $1,000 purchase funded two ways, 50% debt "
           "and 70% debt, thinking 'More debt?'. The title asks: More debt, better LBO?")
    return d, cap, alt


BUILDERS = {"c1-prepaid-expense": deck_prepaid, "c1-negative-ev": deck_negative_ev,
            "c1-wacc-or-growth": deck_wacc_or_growth, "c1-lbo-leverage": deck_lbo_leverage}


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
    json.dump(dict(numbers={k: v for k, v in N.items()}, decks=rep), open(OUT / "c1-report.json", "w"), indent=1, default=str)
