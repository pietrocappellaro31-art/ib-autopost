"""Regular deck 1 (1 Jan 2027): enterprise value below zero. Numbers from the checked bank deck c1-negative-ev."""
import products

SLUG, SERIES, KIND, PRODUCT = "c3d-ev-below-zero", "Technical of the Day", "regular", "tech-400"
EQ, DEBT, CASH = 10 * 5, 20, 100
EV = EQ + DEBT - CASH
assert EV == -30 and CASH - DEBT == 80
S = .042                                   # height of $1M


def s1(k):
    k.ring((0, 1.0, 2.95), 1.42, .78, "gold", tube=.13)
    k.text("5", (0, .9, 2.95), 2.1, "white", depth=.12)
    k.block(1.95, 1.25, (-2.2, -.6, 0), "mint", "Equity value", f"${EQ}M", rot=-8)
    k.block(1.95, 1.25, (0, -.85, 0), "blue", "Debt", f"${DEBT}M")
    k.block(1.95, 1.25, (2.2, -.6, 0), "gold", "Cash", f"${CASH}M", rot=8)


def s2(k):
    for i in range(10):
        x, y = -1.95 + (i % 5) * .97, (.55 if i < 5 else -.55)
        k.coins((x, y, 0), 5, .42, .13, "mint", seed=i)
    k.card(4.2, 1.9, [("10M shares x $5", None, .8), (f"= ${EQ}M", "mint", 1.35)], (0, 1.7, 1.0), "slate", size=.5, d=.3)


def s3(k):
    k.block(2.9, EQ * S, (0, 0, 0), "mint", "Equity value", f"${EQ}M")
    k.block(2.9, DEBT * S, (0, 0, EQ * S + .05), "blue", None, f"Debt  ${DEBT}M", size=.4)
    k.arrow((-2.7, 0, 0), (-2.7, 0, (EQ + DEBT) * S + .05), .05, "white")
    k.text(f"${EQ+DEBT}M", (2.5, -.1, 1.5), .68, "white")


def two(k, cash_label=True):
    k.block(2.3, EQ * S, (-1.5, 0, 0), "mint", "Equity", f"${EQ}M")
    k.block(2.3, DEBT * S, (-1.5, 0, EQ * S + .04), "blue", None, f"Debt  ${DEBT}M", size=.36)
    k.block(2.3, CASH * S, (1.5, 0, 0), "gold", "Cash", f"${CASH}M")


def s4(k):
    two(k)


def s5(k):
    two(k)
    k.ghost(2.3, -EV * S - .06, (-1.5, -.42, (EQ + DEBT) * S + .08), d=.6, col="coral")
    k.text(f"-${-EV}M", (-1.42, -.78, (EQ + DEBT) * S + .7), .54, "coral", glow=1)


def s6(k):
    for x, r, c, base, top, v, end, vc in ((-1.62, 8, "slate", "All the shares", "You pay", f"${EQ}M", "today", "coral"),
                                           (1.62, -4, "blue", "+ the business", "You get", f"${CASH-DEBT}M", "of net cash", "mint")):
        k.block(2.95, .85, (x, 0, 0), c, None, base, rot=r, size=.36)
        k.card(2.8, 2.7, [(top, None, .85), (v, vc, 1.75), (end, None, .75)], (x, .1, .87), "ink", r, d=.4, size=.5)


def s7(k):
    for i, n in enumerate((26, 17, 9, 3)):
        x = -2.4 + i * 1.6
        k.coins((x, .3, 0), n, .62, .13, "gold", seed=i + 2)
        k.block(1.3, .42, (x, -.95, 0), "slate", None, ("Today", "Year 1", "Year 2", "Year 3")[i], size=.28, d=.4)
    k.arrow((-1.6, .1, 3.95), (2.4, .1, 1.05), .06, "coral")


def s8(k):
    for i, (a, b, c) in enumerate((("1", "EV = equity + debt - cash", "mint"), ("2", "Equity value can't go below 0", "blue"), ("3", "Cash can push EV there", "gold"))):
        z = 3.02 - i * 1.5
        k.box(6.4, .8, 1.36, (0, .2, z), "slate", bevel=.12)
        k.block(1.15, 1.36, (-2.65, .1, z), c, None, a, d=1.1, size=.8)
        k.text(b, (.55, -.24, z + .68), .44, "white", width=4.8)


SLIDES = [
    dict(head="You have 5 seconds.", accent="What's the EV?", size=88, scene=s1, cam=dict(across=7.9, drop=.13)),
    dict(head="Start with the shares:", accent=f"${EQ}M.", col="mint", sub="Equity value is what it costs to buy every share.", scene=s2),
    dict(head="Add what it owes:", accent=f"${EQ+DEBT}M.", col="blue", sub="Lenders have a claim on the business too.", scene=s3),
    dict(head="Now take away", accent=f"${CASH}M of cash.", sub="Buy the company and that cash is yours.", scene=s4),
    dict(head="The answer is", accent="below zero.", col="coral", sub=f"{EQ} + {DEBT} - {CASH} = -{-EV}. Yes, EV can be negative.", scene=s5),
    dict(head="Sounds like", accent="free money?", col="mint", sub="On paper you get back more than you pay.", scene=s6),
    dict(head="Here's the catch:", accent="cash gets spent.", col="coral", sub="The market may expect losses to burn it before shareholders see any.", scene=s7),
    dict(head="Say it like this", accent="in the interview.", col="gold", scene=s8, save=True, note="Then add: EV multiples mean nothing here."),
    products.slide(PRODUCT, "That was one.", "Here are 650."),
]
CAPTION = """Can enterprise value be negative? You have 5 seconds.

Equity value $50M. Debt $20M. Cash $100M.

EV is equity value plus debt minus cash, so 50 + 20 - 100 = -$30M. A share price can't fall below zero, but cash gets subtracted, and that's where it turns.

What does it mean? You'd pay $50M for every share and hold $80M of net cash, with the business on top. The market isn't being silly. It may expect losses to burn that cash before shareholders ever see it.

One more line that scores in the room: EV multiples stop meaning anything when EV is negative.

Simplified example, invented company. Not investment advice.

650 questions with model answers are in our Technical Interview Playbook, $24. Link in bio.

Save this for the night before your interview.

#investmentbanking #ibinterview #enterprisevalue #valuation"""
