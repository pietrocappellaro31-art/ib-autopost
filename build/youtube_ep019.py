"""
YouTube #19 (2 Dec 2026), a what-if day (what-if films alternate with documentaries from 30 Nov; #18 on 1 Dec was the
documentary): Pietro's list, item 2, "What if you inherited $20 million tomorrow?" The size of it (years of a median
household's pay), the tax before you see a dollar (the US federal estate tax in 2026), what it earns at an assumed
rate, how fast it goes at three spending rates, the turn (a house costs twice; a perpetuity is payment over rate), and
three generations of splits. Made to docs/production/long-form-standard.md "FIRST" (no subtitles in the picture, at most
5 minutes, EMMA, spark-yellow thumbnails, library music). Visual plan: build/plans/ep019.md. Calculations:
build/plans/ep019_checks.py.

Point of view (ours, labelled): $20 million is not a pile of money but a rate; spend less than it earns and it lasts.
The 4% a year after inflation is an assumption named on screen and in the narration with a plain range (2% to 6%), not
a promise or a forecast. Our example: the $20M is the whole estate, left to one heir, no spouse, no deductions, no
state tax. Educational, not advice.

Every figure, sourced (only pages opened in this run, 2 Dec 2026):
  [IRS] IRS, "What's new: Estate and gift tax": basic exclusion amount for year of death 2026 "$15,000,000"; the law
        is "increasing the basic exclusion amount to $15,000,000 for calendar year 2026"; top rates "increasing to 40
        percent (in 2013)".
  [USC] 26 U.S.C. 2001(c) (Cornell LII): "Over $1,000,000 | $345,800, plus 40 percent of the excess of such amount
        over $1,000,000." So the tax on $20M less the tax on $15M is 40% of $5M = $2M (ep019_checks.py).
  [102] 26 U.S.C. 102 (uscode.house.gov): (a) "Gross income does not include the value of property acquired by gift,
        bequest, devise, or inheritance." (b) it "shall not exclude from gross income ... the income from any property
        referred to in subsection (a)."
  [TXF] Tax Foundation, "Estate and Inheritance Taxes by State, 2026" (Nicole Fox, 12 Oct 2026): "five states levy
        inheritance taxes": Kentucky, Maryland, Nebraska, New Jersey and Pennsylvania.
  [CEN] US Census Bureau press release, 15 Sept 2026: "real median household income was $87,460 in 2025".
  [MOR] Morningstar (Dow Jones), "10-Year Treasury Yield Rises to 4.982% -- Data Talk", 10 Nov 2026: "The 10-year
        yield rose 0.120 percentage point to 4.982% today."

Ours (labelled): every division and path (almost 230 years of pay, $2M of tax, about $18M received, $720,000 /
$360,000 / $1.08M a year, about 8 times the median, about 32 and 11 years, 9 without growth, $520,000 after a $5M
house, $720,000 / 4% = $18M, $9M / $4.5M / $2.25M and about $90,000), the 4% rate and its 2% to 6% range (an
assumption, after inflation, before income tax), the two children a generation, the filmed rooms and streets
(illustrations; nobody is a likeness; nobody speaks), the reading at the end. "Shirtsleeves to shirtsleeves in three
generations" is said as an old saying, nothing more. Shots: build/cine_20m.py.

    python build/youtube_ep019.py
"""

import cine_20m as F
from youtube import make

S = lambda art, txt="", lab="", hl=(), size=96, flip=False, **opts: dict(kind="sketch", art=art, opts=opts, label=lab, text=txt,
                                                                         hl=list(hl), size=size, flip=flip)
SC = lambda art, lab="", key=None, **opts: dict(kind="scene", art=art, opts=opts, label=lab, key=key)
CINE = lambda name: dict(kind="cine", shot=F.SHOTS[name])
N = lambda v, label, key=None, **kw: dict(kind="number", value=v, label=label, key=key, **kw)

EP = dict(
    slug="yt-019-what-if-20-million",
    title="What If You Inherited $20 Million Tomorrow?",
    score="light",
    hook_first=True,
    fx="action",
    held_life=True,
    text_life=True,
    thumb=dict(film_a=dict(shot=F.SHOTS["hook_20m"], dur=11.0, t=9.4, pos="50% 35%", label="Our illustration",
                           segs=[("Twenty million dollars.", .3, 1.6),
                                 ("Imagine someone leaves it to you, and it's yours tomorrow.", 1.8, 4.8),
                                 ("Would it last the rest of your life?", 5.0, 6.8),
                                 ("It depends on one number, and it isn't the twenty million.", 7.0, 10.0)]),
               film_b=dict(shot=F.SHOTS["runway"], dur=11.0, t=10.2, pos="45% 40%", label="Our illustration",
                           segs=[("About thirty two years.", .3, 1.8),
                                 ("Spend two million a year, and it's gone in about eleven.", 2.0, 5.2),
                                 ("Without the four percent, it would be nine.", 5.4, 8.0)]),
               big_a="<span style='color:#D93A12'>$20 MILLION</span>. Would it last?", size_a=100,
               big="<span style='color:#D93A12'>$20M</span>: gone in 11 years?", size=100,
               small="What if"),
    chapters=[
        dict(title="Twenty million", art=("coins", dict(stacks=(3, 6, 9))), beats=[
            dict(say="Twenty million dollars. Imagine someone leaves it to you, and it's yours tomorrow. Would it last the rest of your life? It depends on one number, and it isn't the twenty million.",
                 show=CINE("hook_20m")),
            dict(say="First, the size of it. In twenty twenty five, the median American household earned eighty seven thousand, four hundred and sixty dollars, the Census Bureau says. Twenty million is almost two hundred and thirty years of that pay.",
                 show=CINE("income")),
            dict(say="So, three questions. How much of it is really yours? What does it earn? And how fast can it go?",
                 shows=[dict(kind="list", title="Three questions", items=["How much is yours?", "What does it earn?", "How fast can it go?"])]),
        ]),
        dict(title="Is it all yours?", art=("document", dict(title="ESTATE", lines=4, stamp="2026")), beats=[
            dict(say="In the US, tax can come before you see a dollar. The federal estate tax is worked out on what's left behind, and in twenty twenty six, the first fifteen million dollars is excluded, the IRS says.",
                 shows=[SC("document", "The estate is taxed first", key="estate", title="ESTATE", lines=5, stamp="TAX"),
                        N(15, "excluded from the federal estate tax in 2026 · IRS", key="fifteen", pre="$", suf=" million")]),
            dict(say="Say the twenty million is the whole estate, and it all comes to you. About five million is above the line, taxed at forty percent. That's two million dollars. You'd receive about eighteen million.",
                 show=CINE("estate")),
            dict(say="That forty percent is the top rate today. In two thousand and one, the top rate was fifty five percent, the IRS notes.",
                 shows=[SC("stamp", "The top rate today: 40%", key="forty", text="40%"),
                        N(55, "the estate tax's top rate in 2001 · IRS", key="fifty five", suf="%")]),
            dict(say="The good news is that under federal law, an inheritance isn't counted as your income. What the money earns from then on is. And five states, including Pennsylvania and New Jersey, have an inheritance tax of their own.",
                 shows=[S("letter", "Not your income.", "26 U.S.C. 102", ["income."], 100, date="2026", sign="IRS"),
                        SC("coins", "What it earns from then on: taxable", key="earns", stacks=(2, 5, 8)),
                        SC("globe", "Five states have an inheritance tax (Tax Foundation)", key="five states")]),
        ]),
        dict(title="What the money earns", art=("bank", dict(label="4%")), beats=[
            dict(say="Now the number that matters. Say the eighteen million earns four percent a year after inflation. That's our assumption, not a promise. A plain range is two to six percent. In November, a ten year US Treasury paid close to five percent, before inflation.",
                 shows=[S("bulb", "The number that matters.", "", ["matters."], 104, text="!"),
                        SC("bank", "Say it earns 4% a year after inflation", key="four percent", label="4%"),
                        dict(kind="term", term="Our assumption", text="four percent a year, after inflation. Not a promise."),
                        dict(kind="compare", left=("A PLAIN RANGE: LOW", "2%"), right=("A PLAIN RANGE: HIGH", "6%"), note="a year, after inflation · our assumption"),
                        N(4.98, "the 10-year US Treasury yield, November 10, 2026, before inflation · Morningstar", key="five percent", dec=2, suf="%")]),
            dict(say="At four percent, it pays about seven hundred and twenty thousand dollars a year, before income tax. At two percent, three hundred and sixty thousand. At six, about one point oh eight million.",
                 show=CINE("earns")),
            dict(say="Seven hundred and twenty thousand is about eight times the median household's pay. Every year, while the eighteen million stays where it is. Over twenty five years, it pays out eighteen million dollars, and the eighteen million is still there.",
                 shows=[SC("figures", "About 8 median households' pay, every year", key="eight times", n=8, hi=7),
                        SC("bank", "Every year. The $18 million stays put", key="stays", label="$18M"),
                        N(18, "paid out over 25 years at 4%, before income tax · our assumption and arithmetic", key="still there", pre="$", suf=" million")]),
        ]),
        dict(title="How long it lasts", art=("clock", dict(time="11:00")), beats=[
            dict(say="So here's the puzzle. Spend seven hundred and twenty thousand a year, and in our example the money never runs out. Spend one million a year instead, and how long does it last?",
                 shows=[S("hourglass72", "Here's the puzzle.", "", ["puzzle."], 104, rate="4%", left="$18M", right="?"),
                        SC("perpetual", "Spend $720,000 a year: it never runs out", key="never", coupon="4%", title="$18M", due="∞"),
                        dict(kind="statement", text="Spend $1 million a year. How long?", hl=["long?"], size=100)]),
            dict(say="About thirty two years. Spend two million a year, and it's gone in about eleven. Without the four percent, it would be nine.",
                 show=CINE("runway")),
            dict(say="Notice the shape of that red line. At two million a year, about eleven million is left after five years. And it falls faster every year, because there's less left to earn on.",
                 shows=[SC("arrows", "Notice the shape of the red line", key="shape", up="SPENDING", down="WHAT'S LEFT"),
                        N(11.1, "left after 5 years, spending $2M a year · our assumption and arithmetic", key="five years", dec=1, pre="about $", suf=" million"),
                        SC("dominoes", "Less left to earn on: it falls faster", key="faster", labels=("$18M", "$16.7M", "$14.0M", "$11.1M"))]),
            dict(say="The difference between forever and eleven years isn't one big purchase. It's the gap between what you spend and what the money earns.",
                 shows=[SC("scale", "Spend, against earn", key="gap", left="SPEND", right="EARN", tip=1),
                        dict(kind="statement", text="It's the gap between spending and earning.", hl=["gap"], size=96)]),
        ]),
        dict(title="A house costs twice", art=("house", dict(price="$5M")), beats=[
            dict(say="Here's the turn. Buy a five million dollar house, and you don't just spend five million. You also lose what it would have earned. At four percent, your yearly income falls from seven hundred and twenty thousand to five hundred and twenty thousand.",
                 shows=[S("bulb", "The turn.", "", ["turn."], 110, text="?"),
                        SC("house", "A $5 million house", key="house", price="$5M"),
                        SC("coins", "You also lose what it would have earned", key="earned", stacks=(9, 5, 2)),
                        dict(kind="compare", left=("BEFORE THE HOUSE, A YEAR", "$720K"), right=("AFTER IT, A YEAR", "$520K"),
                             note="at our assumed 4% · our arithmetic")]),
            dict(say="In finance, this has a name. Money that pays a fixed amount every year, forever, is a perpetuity. Its value is the payment divided by the rate. Seven hundred and twenty thousand, divided by four percent, is eighteen million.",
                 shows=[S("book", "It has a name.", "Finance", ["name."], 104),
                        dict(kind="term", term="Perpetuity", text="a fixed payment every year, forever."),
                        dict(kind="statement", text="Value = payment ÷ rate.", hl=["rate."], size=110),
                        SC("perpetual", "$720,000 ÷ 4% = $18 million", key="eighteen", coupon="$720K", title="PERPETUITY", due="∞")]),
            dict(say="And a house has its own yearly costs, like upkeep and insurance, which we haven't even counted.",
                 shows=[SC("receipt", "Upkeep, insurance: not even counted", key="counted", total="+ ?")]),
        ]),
        dict(title="Three generations", art=("figures", dict(n=7, hi=0)), beats=[
            dict(say="There's an old saying: shirtsleeves to shirtsleeves in three generations. Here's some arithmetic behind it: say each generation has two children, and the money is split each time.",
                 shows=[dict(kind="quote", text="Shirtsleeves to shirtsleeves in three generations.", who="An old saying", hl=["three"], size=88),
                        SC("figures", "Two children each generation: our example", key="two children", n=3, hi=1)]),
            dict(say="Your two children get nine million each. Their children, four and a half. By your great grandchildren, each share is two and a quarter million, paying about ninety thousand dollars a year. That's close to what a median household earns.",
                 show=CINE("tree")),
            dict(say="And that's only if nobody along the way spends more than the four percent.",
                 shows=[SC("seesaw", "Only if nobody spends more than 4%", key="four percent", left="SPEND", right="4%", tip=1)]),
            dict(say="Our reading is that twenty million isn't a pile of money, it's a rate. Spend less than it earns, and it lasts. Spend more, and you're only choosing the year it ends.",
                 shows=[S("magnifier", "Not a pile. A rate.", "Our reading", ["rate."], 100, label="?"),
                        dict(kind="statement", text="Spend less than it earns, and it lasts.", hl=["lasts."], size=96),
                        SC("calendar", "Spend more, and you choose the year it ends", key="year it ends", day="?", month="YEAR", note="THE END")]),
            dict(say="This is education, not financial advice. Here's our question for you. Would you live on the seven hundred and twenty thousand a year, or spend the twenty million? Tell us in the comments.",
                 shows=[dict(kind="icon", icon="book", label="Education", text="Not financial advice.", hl=["advice."], size=110),
                        S("bulb", "Our question for you.", "", ["question"], 110, text="?"),
                        dict(kind="split", left=("coin", "LIVE ON IT", "$720K a year"), right=("doc", "SPEND IT", "$20M"), mid="or"),
                        dict(kind="icon", icon="pen", label="Your turn", text="Tell us in the comments.", hl=["comments."], size=100)]),
        ]),
    ],
    description=(
        "Twenty million dollars, left to you, yours tomorrow. Would it last the rest of your life? It depends on one number, and it isn't the twenty million.\n\n"
        'This is our second "what if" film. First the size of it: almost 230 years of a median US household\'s pay. Then the tax that can come before you see a dollar. '
        "In 2026 the federal estate tax excludes the first $15 million, so in our example (the whole estate, one heir) about $2 million goes in tax and about $18 million comes to you. "
        "Then what it earns, at a rate we assume and show as a range, how long it lasts at three spending rates, why a $5 million house costs you twice, "
        "and what happens when the money is split over three generations. The rate is our assumption, not a promise. Our question for you: would you live on the $720,000 a year, or spend the $20 million?"
    ),
    sources=[
        ("IRS, What's new: Estate and gift tax (basic exclusion amount, 2026)",
         "https://irs.gov/businesses/small-businesses-self-employed/whats-new-estate-and-gift-tax"),
        ("26 U.S.C. 2001, estate tax rate schedule (Cornell LII)", "https://www.law.cornell.edu/uscode/text/26/2001"),
        ("26 U.S.C. 102, gifts and inheritances (US House, Office of the Law Revision Counsel)",
         "https://uscode.house.gov/us/usc/119-120/t26/s102/"),
        ("Tax Foundation, Estate and Inheritance Taxes by State, 2026 (12 October 2026)",
         "https://taxfoundation.org/data/all/state/estate-inheritance-taxes/"),
        ("US Census Bureau, income, poverty and health insurance press release (15 September 2026)",
         "https://www.census.gov/newsroom/press-releases/2026/income-poverty-health-insurance-coverage.html"),
        ("Morningstar (Dow Jones), 10-Year Treasury Yield Rises to 4.982% (10 November 2026)",
         "https://www.morningstar.com/news/dow-jones/202611109496/10-year-treasury-yield-rises-to-4982-data-talk"),
    ],
    source_note="We drew the filmed scenes ourselves. The streets, offices, kitchen and boardroom and the screens in them "
                "are our illustrations. Nobody in them is a portrait or a likeness, and nobody speaks. The tax example "
                "assumes the $20 million is the whole estate, left to one heir, with no spouse, deductions or state tax. "
                "The 4% a year after inflation (range 2% to 6%) is an assumption, not a forecast or a promise; every "
                "division and path is our own arithmetic. This isn't tax advice: real estates differ. This channel is "
                "educational and isn't affiliated with, or endorsed by, any body named in it.",
    hashtags=["WhatIf", "Inheritance", "MoneyFacts"],
    tags=["what if you inherited 20 million", "inherit 20 million", "how long would 20 million last", "estate tax 2026",
          "estate tax exemption 15 million", "inheritance tax states", "is inheritance taxable income", "perpetuity",
          "what if", "generational wealth", "shirtsleeves to shirtsleeves", "personal finance",
          "investment banking interview"],
)

if __name__ == "__main__":
    make(EP)
