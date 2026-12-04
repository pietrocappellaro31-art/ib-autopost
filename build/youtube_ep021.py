"""
YouTube #21 (4 Dec 2026), a what-if day (what-if films alternate with documentaries from 30 Nov; #20 on 3 Dec was the
documentary): Pietro's list, item 3, "What if you invested $10 a day for 30 years?" What $10 a day adds up to, what a
savings account does with it, what it becomes at an assumed growth rate (shown as a range), how much of that is growth
and when it arrives, what really happened to $10 a day in the S&P 500 from 1996 to 2025 (under water twice, then about
$731,000), the range over every 30-year stretch since 1928, the turn (starting ten years later at twice the amount still
ends with less; a 1% fee), and our reading: the thirty years do the work, not the ten dollars. Made to
docs/production/long-form-standard.md "FIRST" (no subtitles in the picture, at most 5 minutes, EMMA, spark-yellow
thumbnails, library music). Visual plan: build/plans/ep021.md. Calculations: build/plans/ep021_checks.py.

Point of view (ours, labelled): the money is small, the time is not. The 7% a year after inflation is an assumption,
named on screen and in the narration with a plain range (4% to 10%), not a promise or a forecast; the 1996 to 2025 run
and the 1928 to 2025 stretches are history, not a promise. No taxes, fees (except the 1% example) or account rules are
modelled. Educational, not advice.

Every figure, sourced (only pages opened in this run, 4 Dec 2026):
  [DAM] Aswath Damodaran, NYU Stern, "Historical Returns on Stocks, Bonds and Bills: 1928-2024" (histretSP.html,
        "Updated: January 5, 2026"): S&P 500 (includes dividends), a year, 1990 to 2025 (e.g. 2002 -21.97%, 2008 -36.55%,
        2025 17.78%); and the same author's histretSPX.html (updated 5 Jan 2019) for 1928 to 2018, equal to the 2026 page
        on every year both show (1928 to 1935 and 1990 to 2018 checked).
  [CPI] Federal Reserve Bank of Minneapolis, "Consumer Price Index, 1913-": annual average CPI-U 1927 to 2025
        (1995 152.4, 2025 321.9: prices x2.11).
  [FDIC] FRED series SNDR, "National Rate: Savings", source FDIC: November 2026, 0.39 percent.

Ours (labelled, ep021_checks.py): $3,650 a year, $109,500 in 30 years, 10,950 days; $115,924 at 0.39%; the S&P 500's
1928 to 2025 growth, about 10.0% a year before inflation and about 6.8% after (annual-average CPI, so approximate); at
4%, 7%, 10% after inflation, deposits at each year end: $204,710, $344,782, $600,403; growth $235,282 (68%); after 10
and 20 years $50,430 and $149,634, the last ten years add $195,148 (57%); the real run (deposits at the start of each
year 1996 to 2025, nominal, no fees or taxes): end 2002 $24,449 against $25,550 put in, end 2008 $46,220 against
$47,450, end 2025 $730,833; the 69 stretches of 30 years from 1928 to 2025 with $3,650 a year in today's money (rising
with prices, annual-average CPI): lowest $173,003 (1952 to 1981), highest $803,261 (1970 to 1999), none below $109,500;
$20 a day for 20 years: $146,000 in, $299,267; a 1% fee: $288,562, $56,219 less. The filmed rooms and streets are
illustrations; nobody is a likeness; nobody speaks. Shots: build/cine_10aday.py.

    python build/youtube_ep021.py
"""

import cine_10aday as F
from youtube import make

S = lambda art, txt="", lab="", hl=(), size=96, flip=False, **opts: dict(kind="sketch", art=art, opts=opts, label=lab, text=txt,
                                                                         hl=list(hl), size=size, flip=flip)
SC = lambda art, lab="", key=None, **opts: dict(kind="scene", art=art, opts=opts, label=lab, key=key)
CINE = lambda name: dict(kind="cine", shot=F.SHOTS[name])
N = lambda v, label, key=None, **kw: dict(kind="number", value=v, label=label, key=key, **kw)

EP = dict(
    slug="yt-021-what-if-10-a-day",
    title="What If You Invested $10 a Day for 30 Years?",
    score="light",
    hook_first=True,
    fx="action",
    held_life=True,
    text_life=True,
    thumb=dict(film_a=dict(shot=F.SHOTS["hook_10"], dur=11.0, t=9.4, pos="50% 35%", label="Our illustration",
                           segs=[("Ten dollars a day.", .3, 1.4),
                                 ("Every day, for thirty years.", 1.6, 3.4),
                                 ("That's a hundred and nine thousand, five hundred dollars of your own money.", 3.6, 7.0),
                                 ("Put it in the stock market, and what does it become?", 7.2, 9.6)]),
               film_b=dict(shot=F.SHOTS["history"], dur=13.0, t=12.2, pos="88% 40%", label="Our illustration",
                           segs=[("Seven years in, at the end of two thousand and two, you had less than you'd put in.", .3, 4.0),
                                 ("Thirteen years in, after two thousand and eight, less again.", 4.2, 7.4),
                                 ("By the end of twenty twenty five, it was worth about seven hundred and thirty one thousand dollars.", 7.6, 12.0)]),
               big_a="<span style='color:#D93A12'>$10 A DAY</span> for 30 years?", size_a=100,
               big="<span style='color:#D93A12'>$10</span> a day became this", size=100,
               small="What if"),
    chapters=[
        dict(title="Ten dollars a day", art=("coins", dict(stacks=(2, 4, 7))), beats=[
            dict(say="Ten dollars a day. Every day, for thirty years. That's a hundred and nine thousand, five hundred dollars of your own money. Put it in the stock market, and what does it become?",
                 show=CINE("hook_10")),
            dict(say="Ten dollars a day is three thousand, six hundred and fifty dollars a year. In a savings account at the national average rate, zero point three nine percent in November, the FDIC says, thirty years of it comes to about a hundred and sixteen thousand.",
                 show=CINE("savings")),
            dict(say="And money loses value while it waits. Over the last thirty years, prices in the US more than doubled, by the Minneapolis Fed's figures.",
                 shows=[SC("shrink", "Money loses value while it waits", key="waits", years=("1995", "", "", "2025"), label="$10", last="$4.73"),
                        N(2.11, "US prices, 1995 to 2025 (annual average CPI) · Minneapolis Fed", dec=2, pre="×", start=1, count_d="sentence")]),
        ]),
        dict(title="The growth we assume", art=("bank", dict(label="7%")), beats=[
            dict(say="Now the stock market. Nobody knows its next thirty years. So say it grows seven percent a year after inflation. That's our assumption, not a promise.",
                 shows=[SC("bank", "Now the stock market", key="stock market", label="S&P"),
                        S("magnifier", "Nobody knows.", "The next 30 years", ["knows."], 104, label="?"),
                        SC("rateboard", "Say 7% a year, after inflation", key="seven percent", rate="7%", sub="AFTER INFLATION"),
                        dict(kind="term", term="Our assumption", text="seven percent a year, after inflation. Not a promise.")]),
            dict(say="It's close to history. From nineteen twenty eight to twenty twenty five, the S and P five hundred, with dividends, grew about six point eight percent a year after inflation, by our arithmetic on NYU Stern's historical returns data. Before inflation, it was about ten percent.",
                 shows=[S("book", "Close to history.", "1928 to 2025", ["history."], 104),
                        N(6.8, "a year after inflation, S&P 500 with dividends, 1928 to 2025 · our arithmetic on NYU Stern (Damodaran) and Minneapolis Fed data, approximate",
                          key="six point eight", dec=1, pre="about ", suf="%"),
                        dict(kind="compare", left=("AFTER INFLATION", "6.8%"), right=("BEFORE INFLATION", "10.0%"),
                             note="a year, 1928 to 2025 · our arithmetic, approximate", key="ten percent")]),
            dict(say="At seven percent, thirty years of ten dollars a day comes to about three hundred and forty five thousand dollars, in today's money. At four percent, about two hundred and five thousand. At ten, about six hundred thousand.",
                 show=CINE("grow")),
            dict(say="That's before taxes and fees. Hold on to the three hundred and forty five thousand.",
                 shows=[SC("receipt", "Before taxes and fees", key="fees", total="+ ?"),
                        dict(kind="statement", text="Hold on to $345,000.", hl=["$345,000."], size=110)]),
        ]),
        dict(title="Where it comes from", art=("coin_stacks", dict(values=("$10", "$3,650", "?"), labels=("A DAY", "A YEAR", "30 YEARS"))), beats=[
            dict(say="So here's the puzzle. Of that three hundred and forty five thousand, how much is money you put in? Take a guess before the answer.",
                 shows=[S("hourglass72", "Here's the puzzle.", "", ["puzzle."], 104, rate="7%", left="$10", right="?"),
                        dict(kind="compare", left=("THE POT, AT 7%", "$345K"), right=("YOU PUT IN", "?"), note="today's money · our assumption",
                             key="put in"),
                        SC("magnifier", "Take a guess", key="guess", label="?")]),
            dict(say="A hundred and nine thousand, five hundred. The other two hundred and thirty five thousand is growth. That's more than two thirds of it.",
                 show=CINE("split")),
            dict(say="And look at when it arrives. After ten years, about fifty thousand, and after twenty, about a hundred and fifty thousand. The last ten years add about a hundred and ninety five thousand, more than half of the total.",
                 shows=[SC("coin_stacks", "Look at when it arrives", key="arrives", values=("$50K", "$150K", "$345K"), labels=("YEAR 10", "YEAR 20", "YEAR 30")),
                        N(150, "after 20 years at 7%, today's money · our assumption and arithmetic", key="hundred and fifty", pre="about $", suf="K"),
                        dict(kind="compare", left=("THE FIRST 20 YEARS", "$150K"), right=("THE LAST 10 YEARS", "$195K"), note="at our assumed 7% · our arithmetic",
                             key="ninety five")]),
            dict(say="That's compounding. The growth earns growth of its own, so it needs time more than it needs money.",
                 shows=[dict(kind="term", term="Compounding", text="growth that earns growth of its own."),
                        SC("calendar", "It needs time more than money", key="time", day="30", month="YEARS", note="TIME")]),
        ]),
        dict(title="What really happened", art=("calendar", dict(day="30", month="YEARS", note="1996-2025")), beats=[
            dict(say="An assumption is smooth. Real markets aren't. Here's what really happened to ten dollars a day put into the S and P five hundred from nineteen ninety six to twenty twenty five, with dividends, in dollars of each year, with no fees or taxes.",
                 shows=[dict(kind="statement", text="An assumption is smooth.", hl=["smooth."], size=110),
                        S("seesaw", "Real markets aren't.", "", ["aren't."], 104, left="UP", right="DOWN", tip=1),
                        SC("calendar", "1996 to 2025: what really happened", key=["really happened", "nineteen ninety six", "dividends", "taxes"], day="30", month="YEARS", note="1996-2025")]),
            dict(say="Seven years in, at the end of two thousand and two, you had less than you'd put in. Thirteen years in, after two thousand and eight, less again. By the end of twenty twenty five, it was worth about seven hundred and thirty one thousand dollars.",
                 show=CINE("history")),
            dict(say="In two thousand and eight alone, the S and P five hundred fell about thirty six and a half percent, with dividends. Selling then would have locked that loss in.",
                 shows=[N(36.55, "the S&P 500 with dividends, 2008 · Damodaran, NYU Stern", key="thirty six", dec=2, pre="−", suf="%"),
                        SC("dominoes", "Selling then locks the loss in", key="locked", labels=("2008", "−37%", "SELL", "LOCKED"))]),
            dict(say="That was a good stretch, and prices doubled along the way. So we checked every thirty year stretch since nineteen twenty eight, in today's money, with the ten dollars rising with prices. The worst ended at about a hundred and seventy three thousand, and the best at about eight hundred and three thousand.",
                 shows=[SC("pricetag", "Prices doubled along the way", key="doubled", value="$10", tag="×2.1"),
                        N(69, "thirty-year stretches, 1928 to 2025, in today's money · our arithmetic on NYU Stern and Minneapolis Fed data", key="nineteen twenty eight"),
                        dict(kind="compare", left=("THE WORST, 1952 TO 1981", "$173K"), right=("THE BEST, 1970 TO 1999", "$803K"),
                             note="$10 a day rising with prices · today's money · our arithmetic", key="eight hundred")]),
            dict(say="In this data, none of them ended below the hundred and nine thousand, five hundred put in. That's history, not a promise.",
                 shows=[SC("scale", "None ended below what was put in", key="none", left="PUT IN", right="ENDED", tip=1),
                        dict(kind="verdict", text="History, not a promise.", stamp="HISTORY", size=104)]),
        ]),
        dict(title="The cost of waiting", art=("hourglass72", dict(rate="7%", left="NOW", right="LATER")), beats=[
            dict(say="Here's the turn. Start ten years later, with twenty years instead of thirty, and you put in two thirds as much. But you end up with less than half, about a hundred and fifty thousand.",
                 shows=[S("bulb", "The turn.", "", ["turn."], 110, text="?"),
                        SC("calendar", "Start ten years later", key=["ten years later", "two thirds"], day="+10", month="YEARS", note="LATER"),
                        dict(kind="compare", left=("START NOW, 30 YEARS", "$345K"), right=("START 10 YEARS LATER", "$150K"),
                             note="$10 a day at our assumed 7% · our arithmetic", key="hundred and fifty")]),
            dict(say="Even doubling it to twenty dollars a day doesn't catch up. Twenty years of that puts in a hundred and forty six thousand, more than the first saver, and ends at about two hundred and ninety nine thousand. Less.",
                 show=CINE("late")),
            dict(say="Fees work the same way, in reverse. A one percent yearly fee turns seven percent into six, and costs about fifty six thousand dollars over thirty years. On a three hundred and forty five thousand dollar pot, that's about one dollar in six.",
                 shows=[SC("receipt", "Fees work in reverse", key="reverse", total="1%"),
                        N(56, "a 1% yearly fee over 30 years, at our assumed 7% · our arithmetic", key="fifty six", pre="about $", suf="K"),
                        SC("figures", "About one dollar in six", key=["pot", "one dollar in six"], n=6, hi=5)]),
        ]),
        dict(title="Time, not money", art=("clock", dict(time="12:00")), beats=[
            dict(say="Our reading is that the ten dollars isn't what does the work. The thirty years are. Most of the growing happens at the end, so the start is what you can't buy back.",
                 shows=[S("magnifier", "Not the ten dollars.", "Our reading", ["dollars."], 100, label="$10"),
                        dict(kind="statement", text="The thirty years are.", hl=["years"], size=110),
                        SC("hourglass72", "The start is what you can't buy back", key="buy back", rate="7%", left="START", right="END")]),
            dict(say="This is education, not financial advice. Our question for you: if you put away ten dollars a day starting today, how many years would you give it? Tell us in the comments.",
                 shows=[dict(kind="icon", icon="book", label="Education", text="Not financial advice.", hl=["advice."], size=110),
                        S("bulb", "Our question for you.", "", ["question"], 110, text="?"),
                        dict(kind="icon", icon="pen", label="Your turn", text="Tell us in the comments.", hl=["comments."], size=100)]),
        ]),
    ],
    description=(
        "Ten dollars a day, every day, for thirty years. That's $109,500 of your own money. Put it in the stock market, and what does it become?\n\n"
        'This is our third "what if" film. First what a savings account does with it at the national average rate, and how much prices rose over the last thirty years. '
        "Then the stock market, at a growth rate we assume and show as a range (7% a year after inflation, with 4% and 10% beside it), close to the S&P 500's "
        "long-run record since 1928 by our arithmetic. How much of the result is growth, and why most of it arrives in the last ten years. "
        "Then what really happened to $10 a day in the S&P 500 from 1996 to 2025: under water twice, then about $731,000. "
        "Every thirty-year stretch since 1928, the worst and the best. And the turn: start ten years later at twice the amount, and you still end with less. "
        "The rate is our assumption and the history is history, not a promise. Our question for you: if you put away $10 a day starting today, how many years would you give it?"
    ),
    sources=[
        ("Aswath Damodaran, NYU Stern, Historical Returns on Stocks, Bonds and Bills (updated 5 January 2026)",
         "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html"),
        ("Aswath Damodaran, NYU Stern, Annual Returns on Stock, T.Bonds and T.Bills: 1928 to 2018",
         "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSPX.html"),
        ("Federal Reserve Bank of Minneapolis, Consumer Price Index, 1913-",
         "https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-"),
        ("FRED, National Rate: Savings (SNDR), source FDIC (November 2026)", "https://fred.stlouisfed.org/series/SNDR"),
    ],
    source_note="We drew the filmed scenes ourselves. The streets, offices, kitchen and boardroom and the screens in them "
                "are our illustrations. Nobody in them is a portrait or a likeness, and nobody speaks. The 7% a year after "
                "inflation (range 4% to 10%) is an assumption, not a forecast or a promise, with $3,650 added at the end of "
                "each year. The 1996 to 2025 run adds $3,650 at the start of each year to the S&P 500 with dividends, in "
                "dollars of each year. The thirty-year stretches since 1928 use $3,650 a year in today's money, rising with "
                "prices (annual average CPI, so approximate). None of it models taxes, fees (except the 1% example) or "
                "account rules, and past returns don't promise future ones. Every division and path is our own arithmetic. "
                "This channel is educational and isn't affiliated with, or endorsed by, any body named in it.",
    hashtags=["WhatIf", "Investing", "CompoundInterest"],
    tags=["what if you invested 10 dollars a day", "10 dollars a day for 30 years", "invest 10 a day", "compound interest",
          "S&P 500 historical returns", "S&P 500 1996 to 2025", "dollar cost averaging", "cost of waiting to invest",
          "savings account vs stock market", "investment fees", "what if", "personal finance", "investment banking interview"],
)

if __name__ == "__main__":
    make(EP)
