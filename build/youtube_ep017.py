"""
YouTube #17 (30 Nov 2026), the first "what if" film (Pietro's list, 27 Nov, item 1): What could you buy with $1
billion? A sense of scale (seconds, a household's pay), then shopping with real prices (a garage of Ferraris, a football
team, a whole city's year), then the turn: buy nothing, and what the billion pays on its own at an assumed rate. Made
to docs/production/long-form-standard.md "FIRST" (no subtitles in the picture, at most 5 minutes, EMMA, spark-yellow
thumbnails, library music, a what-if day). Visual plan: build/plans/ep017.md. Calculations: build/plans/ep017_checks.py.

Point of view (ours, labelled): a million buys things; a billion, at an assumed rate, pays for them by itself. The rates
are an assumption named on screen and in the narration with a plain range (3% to 5%), not a promise. Educational, not
advice.

Every figure, sourced (only pages opened in this run, 30 Nov 2026):
  [CEN] US Census Bureau, "Income in the United States: 2025" (P60-289) and "Median Household Income in 2025 Surpassed
        Previous Highs...", both 15 Sept 2026: "In 2025, median household income was $87,460, an increase of 2.6
        percent from the 2024 estimate of $85,210".
  [MOT] Motor1, "2026 Ferrari Amalfi Revealed: New Face, Same Great V-8", 1 July 2025: "When the Roma coupe left
        production in 2024, it had a starting price of $247,308."
  [FER] Ferrari N.V., "2024 full year and fourth quarter financial results", Maranello, 4 Feb 2025: "Shipments totaled
        13,752 units in 2024, up 0.7% versus the prior year."
  [CNB] CNBC, "NFL owners approve sale of Washington Commanders", 20 July 2023: owners "unanimously approved the sale of
        the Washington Commanders franchise"; "Financial terms of the deal ... were not disclosed." "Several media
        reports said the deal was struck for an NFL-record price of $6.05 billion." (so: "media reports put the price at")
  [STK] Stocktonia, "Stockton City Council approves $1 billion budget", 9 June 2026: "The council voted 7-0 to adopt the
        city's fiscal year 2026-27 annual budget", effective July 1 to June 30, 2027; "citywide expenditures total about
        $1.05 billion"; Police (all funds) "totals about $202.2 million"; Fire "totals about $101.6 million".
  [MOR] Morningstar (Dow Jones), "10-Year Treasury Yield Rises to 4.982% -- Data Talk", 10 Nov 2026: "The 10-year
        yield rose 0.120 percentage point to 4.982% today."

Ours (labelled): every division (31.7 years of seconds, 11.6 days, 11,434 years of pay, 4,043 cars and about $134,000
left, almost 3 in 10 of 2024's shipments, about a sixth of the team, 348 days of Stockton, $82,192 / $109,589 /
$136,986 a day), the 3%, 4% and 5% rates (an assumption, before tax and inflation), the generic red coupes (no real
model), the filmed rooms and streets (illustrations; nobody is a likeness; nobody speaks), the reading at the end.

    python build/youtube_ep017.py
"""

import cine_billion as F
from youtube import make

S = lambda art, txt="", lab="", hl=(), size=96, flip=False, **opts: dict(kind="sketch", art=art, opts=opts, label=lab, text=txt,
                                                                         hl=list(hl), size=size, flip=flip)
SC = lambda art, lab="", key=None, **opts: dict(kind="scene", art=art, opts=opts, label=lab, key=key)
CINE = lambda name: dict(kind="cine", shot=F.SHOTS[name])

EP = dict(
    slug="yt-017-what-if-1-billion",
    title="What Could You Actually Buy With $1 Billion?",
    score="light",
    hook_first=True,
    fx="action",
    held_life=True,
    text_life=True,
    thumb=dict(film_a=dict(shot=F.SHOTS["hook_1bn"], dur=11.0, t=9.6, pos="50% 35%", label="Our illustration",
                           segs=[("One billion dollars.", .3, 1.6),
                                 ("Spend one dollar every second, day and night, and it lasts almost thirty two years.", 1.8, 6.6),
                                 ("So what could you actually buy with it?", 6.9, 9.0)]),
               film_b=dict(shot=F.SHOTS["garage"], dur=12.0, t=9.2, pos="45% 45%", label="Our illustration",
                           segs=[("A billion buys four thousand and forty three of them, before tax and delivery.", .3, 3.6),
                                 ("Ferrari shipped thirteen thousand, seven hundred and fifty two cars in all of twenty twenty four.", 3.8, 7.6),
                                 ("So you'd be buying almost three in every ten it made that year.", 7.8, 10.4)]),
               big_a="<span style='color:#D93A12'>$1 BILLION</span>. What can it buy?", size_a=104,
               big="<span style='color:#D93A12'>$1 BILLION</span> = 4,043 cars?", size=100,
               small="What if"),
    chapters=[
        dict(title="A billion dollars", art=("coins", dict(stacks=(2, 5, 9))), beats=[
            dict(say="One billion dollars. Spend one dollar every second, day and night, and it lasts almost thirty two years. So what could you actually buy with it?",
                 show=CINE("hook_1bn")),
            dict(say="A million seconds is about eleven and a half days. A billion seconds is almost thirty two years. That's the gap between a millionaire and a billionaire.",
                 show=CINE("seconds")),
            dict(say="And a trillion seconds, a thousand times more again, is more than thirty one thousand years.",
                 shows=[SC("clock", "A trillion seconds: more than 31,000 years", key=("trillion", "thirty one thousand"), time="11:59")]),
            dict(say="Another way to see it. In twenty twenty five, the median American household earned eighty seven thousand, four hundred and sixty dollars, the Census Bureau says. At that pay, a billion dollars takes about eleven thousand, four hundred years to earn.",
                 show=CINE("income")),
            dict(say="Even across a forty year career, at that pay, a household earns about three and a half million dollars. A billion is almost three hundred of those careers, back to back.",
                 shows=[SC("calendar", "Forty years of work, at today's median pay", key="forty", day="40", month="YEARS", note="CAREER"),
                        SC("figures", "A billion: almost 300 careers, back to back", key="three hundred", n=7, hi=6)]),
            dict(say="So let's go shopping, with real prices. A garage, a football team, and a whole city.",
                 shows=[SC("pricetag", "Real prices, every one sourced", key="shopping", value="$1BN", tag="?"),
                        dict(kind="list", title="Today's shopping list", items=["A garage", "A football team", "A whole city"])]),
        ]),
        dict(title="The garage", art=("car", dict()), beats=[
            dict(say="Our first stop is the car dealer. The motoring site Motor One says that when Ferrari's Roma coupe left production in twenty twenty four, it had a starting price of two hundred and forty seven thousand, three hundred and eight dollars. At a dollar a second, even the first car takes almost three days to pay for.",
                 shows=[SC("car", "First stop: a car dealer", key=("first stop", "dealer")),
                        dict(kind="number", value=247308, pre="$", label="the Roma's starting price when it left production in 2024 · Motor1, July 2025"),
                        SC("clock", "At $1 a second: almost 3 days for one car", key=("dollar a second", "three days"), time="2:52")]),
            dict(say="A billion buys four thousand and forty three of them, before tax and delivery. Ferrari shipped thirteen thousand, seven hundred and fifty two cars in all of twenty twenty four. So you'd be buying almost three in every ten it made that year.",
                 show=CINE("garage")),
            dict(say="Put another way, that's about three and a half months of everything Ferrari's factory sends out.",
                 shows=[dict(SC("factory", "About 3.5 months of 2024's shipments", key="three and a half", label="3.5 MONTHS"), cam="push")]),
            dict(say="You'd even have about a hundred and thirty four thousand dollars left over. Where would you park them?",
                 shows=[dict(kind="number", value=133756, pre="$", label="left over after 4,043 cars · our arithmetic"),
                        SC("house", "4,043 cars. One garage?", key="park", price="4,043")]),
        ]),
        dict(title="A football team", art=("handshake", dict(left="SELLER", right="BUYER")), beats=[
            dict(say="Next, a sports team. In July twenty twenty three, NFL owners approved the sale of the Washington Commanders. Media reports put the price at six point zero five billion dollars, a record for the league.",
                 shows=[SC("figures", "Next: a sports team", key="team", n=5, hi=2),
                        SC("handshake", "July 2023: the sale approved (CNBC)", key="Commanders", left="OWNERS", right="APPROVED"),
                        dict(kind="number", value=6.05, dec=2, pre="$", suf=" billion", label="the reported price, an NFL record · CNBC, July 20, 2023")]),
            dict(say="On its own, your billion is about one sixth of that price, so the team is out of reach.",
                 show=CINE("team")),
            dict(say="Even the buyers didn't do it alone. The team went to a group of investors led by Josh Harris.",
                 shows=[S("handshake", "Not alone.", "CNBC, 2023", ["alone."], 104, left="GROUP", right="TEAM"),
                        SC("figures", "A group of investors, led by Josh Harris", key="group", n=6, hi=0)]),
        ]),
        dict(title="A whole city", art=("bank", dict(label="CITY")), beats=[
            dict(say="So think bigger. In June twenty twenty six, the city council of Stockton, California, approved its budget for the year from July. Citywide spending comes to about one point zero five billion dollars.",
                 shows=[SC("bulb", "Think bigger", key="bigger", text="?"),
                        SC("calendar", "Stockton, California: a budget for July 2026 to June 2027", key="council", day="1", month="JUL", note="2026"),
                        dict(kind="number", value=1.05, dec=2, pre="about $", suf=" billion", label="citywide spending for the year · reported by Stocktonia, June 9, 2026")]),
            dict(say="That covers the police, about two hundred and two million dollars, the fire department, about a hundred and two million, and everything else the city runs. A billion pays for about three hundred and forty eight days of it. It runs out in the middle of June.",
                 show=CINE("city")),
            dict(say="And the part that pays for core services, the general fund, is about three hundred and forty five million dollars. Police and fire take about seventy seven percent of it.",
                 shows=[dict(kind="number", value=344.5, dec=1, pre="about $", suf="M", label="Stockton's general fund for the year: police, fire, parks, administration · Stocktonia"),
                        SC("cake", "Police and fire: about 77% of the general fund", key="seventy seven", slices=8, hi=6)]),
        ]),
        dict(title="What if you buy nothing?", art=("seesaw", dict(left="SPEND", right="KEEP", tip=1)), beats=[
            dict(say="Now the twist. What if you bought nothing at all? Say the billion earned four percent a year. That's our assumption, not a promise. In November twenty twenty six, a ten year US Treasury yielded close to five percent.",
                 shows=[S("bulb", "The twist.", "", ["twist."], 110, text="!"),
                        SC("seesaw", "Spend it, or keep it?", key="nothing", left="SPEND", right="KEEP", tip=1),
                        SC("bank", "Say it earns 4% a year", key="four", label="4%"),
                        dict(kind="term", term="Our assumption", text="four percent a year. Not a promise."),
                        dict(kind="number", value=4.98, dec=2, suf="%", label="the 10-year US Treasury yield, November 10, 2026 · Morningstar")]),
            dict(say="At four percent, it pays forty million dollars a year, about a hundred and ten thousand dollars a day. At three percent, about eighty two thousand a day. At five, about a hundred and thirty seven thousand. All before tax and inflation.",
                 show=CINE("interest")),
            dict(say="And there's a catch. When prices rise, a billion that never grows buys a little less each year. So to stay just as rich, you'd spend less than everything it earns.",
                 shows=[SC("tower", "The catch: prices rise", key="catch", floors=6, label="PRICES"),
                        SC("arrows", "A billion that never grows buys less each year", key="less", up="PRICES", down="WHAT $1BN BUYS"),
                        SC("scale", "Spend less than it earns", key="less", left="SPEND", right="EARNS", tip=1)]),
            dict(say="Here's another way to see it. In the almost thirty two years it takes to spend a billion at a dollar a second, four percent would pay out about one point two seven billion dollars, before tax. And the billion would still be there.",
                 shows=[S("clock", "Almost 32 years.", "Our arithmetic", ["32"], 104, time="12:00"),
                        dict(kind="number", value=1.27, dec=2, pre="about $", suf=" billion", label="paid out at 4% over 31.7 years, before tax · our assumption and arithmetic"),
                        SC("bank", "And the billion is still there", key="still", label="$1BN")]),
            dict(say="Still, at four percent, you could spend a hundred thousand dollars every day, and the billion would still be there. That's the real gap. A million buys things, but a billion, in our example, pays for them by itself.",
                 shows=[SC("coins", "At 4%: spend $100,000 a day, keep the billion", key="still", stacks=(9, 9, 9)),
                        S("magnifier", "The real gap.", "Our reading", ["gap."], 104, label="$"),
                        dict(kind="statement", text="A million buys things. A billion pays for them.", hl=["pays"], size=88)]),
            dict(say="This is education, not financial advice. Here's our question for you. Four thousand cars, a sixth of a football team, or a city for almost a year? Tell us in the comments.",
                 shows=[dict(kind="icon", icon="book", label="Education", text="Not financial advice.", hl=["advice."], size=110),
                        S("bulb", "Our question for you.", "", ["question"], 110, text="?"),
                        dict(kind="list", title="Which would you pick?", items=["4,043 cars", "A sixth of a team", "A city for 348 days"]),
                        dict(kind="icon", icon="pen", label="Your turn", text="Tell us in the comments.", hl=["comments."], size=100)]),
        ]),
    ],
    description=(
        "One billion dollars. Spend a dollar every second, day and night, and it'd last almost 32 years. So what could you actually buy with it?\n\n"
        'It\'s our first "what if" film, and we\'re going shopping with real, sourced prices. There\'s a garage of Ferraris (4,043 of them, almost 3 in every 10 cars Ferrari shipped in 2024). There\'s an NFL team, where your billion\'s only about a sixth of the record price reported for the Washington Commanders. And there\'s a whole city: Stockton, California\'s budget for a year, which you\'d run out of in mid June. Then the twist: what if you didn\'t buy anything, and let the billion earn? The rates in that part are our assumption, shown as a range. They aren\'t a promise. Our question for you: 4,043 cars, a sixth of a football team, or a city for almost a year? Tell us below.'
    ),
    sources=[
        ("US Census Bureau, Income in the United States: 2025 (P60-289), 15 September 2026",
         "https://www.census.gov/library/publications/2026/demo/p60-289.html"),
        ("US Census Bureau, Median Household Income in 2025 Surpassed Previous Highs, 15 September 2026",
         "https://www.census.gov/library/stories/2026/09/median-household-income.html"),
        ("Motor1, 2026 Ferrari Amalfi Revealed: New Face, Same Great V-8 (1 July 2025; the Roma's last starting price)",
         "https://www.motor1.com/news/764434/2026-ferrari-amalfi/"),
        ("Ferrari N.V., 2024 full year and fourth quarter financial results (4 February 2025)",
         "https://ferrari.com/en-EN/corporate/articles/2024-full-year-and-fourth-quarter-financial-results"),
        ("CNBC, NFL owners approve sale of Washington Commanders (20 July 2023)",
         "https://www.cnbc.com/2023/07/20/nfl-owners-approve-sale-of-washington-commanders-.html"),
        ("Stocktonia, Stockton City Council approves $1 billion budget (9 June 2026)",
         "https://stocktonia.org/news/local-government/2026/06/09/stockton-city-council-approves-1-billion-budget/"),
        ("Morningstar (Dow Jones), 10-Year Treasury Yield Rises to 4.982% (10 November 2026)",
         "https://www.morningstar.com/news/dow-jones/202611109496/10-year-treasury-yield-rises-to-4982-data-talk"),
    ],
    source_note="We drew the filmed scenes ourselves. The streets, offices, kitchen and boardroom, the cars (generic, not a "
                "real model) and the screens in them are our illustrations. Nobody in them is a portrait or a likeness, and "
                "nobody speaks. The divisions are our own arithmetic. The 3%, 4% and 5% rates are an assumption, before tax "
                "and inflation, not a forecast or a promise. This channel is educational and isn't affiliated with, or "
                "endorsed by, any company, team, city or government body named in it.",
    hashtags=["WhatIf", "Billionaire", "MoneyFacts"],
    tags=["what could you buy with 1 billion", "1 billion dollars", "how much is a billion", "billion vs million", "what if",
          "Ferrari Roma price", "Ferrari shipments 2024", "Washington Commanders sale", "Stockton budget", "city budget",
          "interest on a billion", "median household income 2025", "personal finance", "investment banking interview"],
)

if __name__ == "__main__":
    make(EP)
