"""Regular deck 2 (3 Jan 2027): your DCF says $50, the stock trades at $40. Numbers from the checked bank deck c4-dcf-vs-price."""
import products

SLUG, SERIES, KIND, PRODUCT = "c3d-dcf-vs-price", "Technical of the Day", "regular", "tech-400"
FCF, WACC, G, SHARES, PRICE = 80, 8, 4, 40, 40          # $M, %, %, M shares, $
VALUE = FCF * 100 // (WACC - G)                          # $M, a growing perpetuity, no debt
DCF = VALUE // SHARES
MKT = PRICE * SHARES
YIELD = FCF * 100 / MKT
IMPLIED = WACC - YIELD
assert (VALUE, DCF, MKT, YIELD, IMPLIED) == (2000, 50, 1600, 5, 3)
assert FCF * 100 / (WACC + 1 - G) == MKT                 # a 9% WACC gets to the market's price too
assert (DCF - PRICE) / PRICE == .25
S = .066                                                 # height of $1 a share


def s1(k):
    L, R, top = (-2.05, 0, 3.55), (2.05, 0, 4.25), (0, 0, 3.9)
    k.coin((0, .1, 0), 1.0, .22, "slate")
    k.rod((0, .1, .2), (0, .1, 4.05), .11, "gold")
    k.rod(L, R, .09, "gold")
    k.coin((0, -.02, 3.9), .26, .3, "gold", stand=True)
    for (x, y, z), pan, c, name, v, h in ((L, .62, "mint", "Your DCF", DCF, DCF * .0285), (R, 1.32, "blue", "The stock", PRICE, PRICE * .0285)):
        for dx in (-1.08, 1.08):
            k.rod((x, y, z), (x + dx, y, pan + h + .5), .025, "white")
            k.rod((x + dx, y, pan + h + .5), (x + dx, y, pan + .1), .025, "white")
        k.rod((x - 1.12, y, pan + h + .5), (x + 1.12, y, pan + h + .5), .045, "gold")
        k.coin((x, y, pan), 1.22, .11, "gold")
        k.block(1.66, h, (x, y, pan + .12), c, name, f"${v}", d=1.15, size=.44)


def s2(k):
    k.block(2.2, PRICE * S, (-1.5, 0, 0), "blue", "The stock", f"${PRICE}", size=.52)
    k.block(2.2, DCF * S, (1.5, 0, 0), "mint", "Your DCF", f"${DCF}", size=.52)
    k.ghost(2.2, (DCF - PRICE) * S + .1, (-1.5, -.5, PRICE * S + .08), d=.45, col="coral")
    k.text(f"+${DCF-PRICE}", (-1.44, -.8, PRICE * S + .57), .46, "white", glow=1)


def s3(k):
    k.block(1.55, .95, (0, -.1, 0), "gold", "Growth", f"{G}%", size=.46, d=1.1)
    k.block(4.3, 2.3, (0, 0, .98), "mint", "Your DCF", f"${DCF} a share", size=.64, d=1.3)
    for x in (-2.55, 2.55):
        k.ghost(.95, .92, (x, 0, 0), d=.9, col="coral")


def s4(k):
    k.block(4.6, 1.15, (0, 0, 2.95), "gold", "Cash flow next year", f"${FCF}M", size=.46, d=1.0)
    k.box(5.6, .5, .13, (0, 0, 2.62), "ivory", bevel=.03)
    k.block(2.3, 1.15, (-1.5, 0, 1.28), "blue", "WACC", f"{WACC}%", size=.46, d=1.0)
    k.box(.42, .2, .12, (0, 0, 1.8), "white", bevel=.02)
    k.block(2.3, 1.15, (1.5, 0, 1.28), "mint", "Growth", f"{G}%", size=.46, d=1.0)
    k.block(5.6, .98, (0, -.1, 0), "slate", None, f"= ${VALUE:,}M", size=.6, d=1.0)


def s5(k):
    rows = ((f"${PRICE} x {SHARES}M", f"${MKT:,}M", "blue", 2.75), (f"${FCF}M / ${MKT:,}M", f"{YIELD:.0f}%", "gold", 1.55), (f"{WACC}% - {YIELD:.0f}%", f"{IMPLIED:.0f}% growth", "coral", .35))
    for i, (a, b, c, h) in enumerate(rows):
        x = -2.12 + i * 2.12
        k.box(2.0, 1.6, h, (x, .2, 0), "slate", bevel=.07)
        k.block(1.9, 1.25, (x, .2, h + .03), c, a, b, d=1.2, size=.46, ink="ink")


def s6(k):
    for x, n, c, who in ((-1.6, 3, "blue", "The market"), (1.6, 4, "mint", "You")):
        for i in range(n):
            last = i == 3
            k.block(2.3, .78, (x, .2, .72 + i * .82), "gold" if last else c, None, "+1% = $10" if last else "1%", size=.42, d=1.2)
        k.block(2.6, .66, (x, .1, 0), "slate", None, f"{who}: {n}%", size=.38, d=1.5)


def s7(k):
    for x, w, v, c in ((-1.65, WACC, DCF, "mint"), (1.65, WACC + 1, PRICE, "coral")):
        k.ring((x, .6, 2.75), 1.2, w / 12, c, tube=.11)
        k.text(f"{w}%", (x, .5, 2.86), .95, "white", depth=.08)
        k.text("WACC", (x, .5, 2.2), .32, "white")
        k.block(2.5, 1.05, (x, -.2, 0), c, None, f"${v} a share", size=.44, d=1.0, ink="ink")


def s8(k):
    k.coin((0, .5, 0), .9, .18, "gold")
    k.rod((0, .5, .1), (0, .5, 4.35), .12, "gold")
    for z, t, c, r in ((3.0, f"${PRICE} prices in {IMPLIED:.0f}% growth", "blue", 5), (1.72, f"My ${DCF} needs {G}%", "mint", -4), (.44, f"I buy if I can defend {G}%", "gold", 4)):
        k.block(5.9, 1.06, (0, .1, z), c, None, t, size=.5, d=.5, rot=r)


SLIDES = [
    dict(head=f"Your DCF says ${DCF}.", accent=f"The stock is ${PRICE}. Buy?", size=86, scene=s1, cam=dict(across=7.7, drop=.12)),
    dict(head="Most people say:", accent="25% upside, so buy.", col="coral", sub="Too quick. That assumes the market is wrong.", scene=s2),
    dict(head=f"Your ${DCF} stands", accent="on one guess.", sub=f"That cash flow grows {G}% a year, forever.", scene=s3),
    dict(head="Here's where", accent=f"${DCF} comes from.", col="mint", sub=f"Our example, no debt. ${VALUE:,}M over {SHARES}M shares is ${DCF}.", scene=s4),
    dict(head="Now start from $40", accent="and go backwards.", col="blue", sub="Ask what growth the market's price needs.", scene=s5),
    dict(head="You and the market", accent="disagree by 1 point.", sub="That single point of growth is the whole $10.", scene=s6),
    dict(head="Or you agree on growth", accent="but not on risk.", col="coral", size=80, sub=f"Keep {G}% growth, add 1 point of WACC: same $10 gap.", scene=s7),
    dict(head="Say it like this", accent="in the interview.", col="gold", scene=s8, save=True, note="Then give one reason for your extra point of growth."),
    products.slide(PRODUCT, "Would you have", "said that out loud?"),
]
CAPTION = """Your DCF says $50 a share. The stock trades at $40. Do you buy?

"Yes, it's 25% upside" is too quick. The share price is a forecast too, so turn it around and ask what it assumes.

Our example: 40M shares, no debt, $80M of free cash flow next year, 8% WACC. With 4% growth forever, $80M / (8% - 4%) = $2,000M, or $50 a share.

At $40 the company is worth $1,600M. $80M / $1,600M is 5%, so the market is pricing in 8% - 5% = 3% growth.

One point of growth. That's the whole gap. Or keep 4% and use a 9% WACC, and you land on $40 just the same.

What to say in the room: $40 prices in about 3% growth, my $50 needs 4%, and I'd buy only if I can defend the 4%.

Simplified example, invented company. Not investment advice.

650 questions with model answers are in our Technical Interview Playbook, $24. Link in bio.

Send this to a friend who trusts their DCF a little too much.

#investmentbanking #ibinterview #dcf #valuation"""
