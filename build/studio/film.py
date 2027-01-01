"""Studio film driver (18 Dec 2026, Pietro's "Million-View Content Studio" protocol v2.0).

A real-time 3D scene (three.js, rendered headless in Chrome with software WebGL) filmed frame by frame. This module
does everything around the picture: narration (locked narrator HEART), word-timed events, the page clock, frame
capture to ffmpeg, the sound design (synthesised, one sound per physical event, impacts from the page's own physics),
the mix and the checks.

    python3 build/studio/film.py goodwill [--stills '{"name": t}'] [--from s --to s]
"""
import argparse, base64, functools, http.server, json, math, pathlib, re, subprocess, sys, threading, time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE.parent
sys.path.insert(0, str(BUILD))
from kinetic import engine as E          # noqa: E402  narration, word timing, wav helpers, loudness

SR = E.SR
FPS = 30


# ---------------------------------------------------------------- the film's words
FILMS = {
    "waccweights": dict(
        # 2 Jan 2027 slot A (built 1 Jan 13:49 ET run; Gazette constitution v1.0): WACC weights, book vs market value
        # (build/studio/waccweights.py). Pillar C, corporate finance. People hook `nontarget`, first use.
        slug="studio-wacc-weights", page=None, tail=.8,
        music=dict(id="chestnutmusicstudios-03-the-numbers-602989", start=3.0),
        lines=[
            dict(key="HK", say="Not at a target school? Then you can't miss this one.", pause=.05),
            dict(key="L1", say="Equity is two hundred million on the books, eight hundred on the market. The WACC: seven percent, or eight point eight?", pause=1.0),
            dict(key="L2", say="Think of the WACC as a balance. Each block is a hundred million of capital. Debt sits at four percent after tax, equity at ten.", pause=.15),
            dict(key="L3", say="On book values: two blocks of debt, two of equity. It balances at seven percent.", pause=.2),
            dict(key="L4", say="Seven? That's the trap. Book equity is an accounting number: what was paid in and kept over the years. The market says it's worth eight hundred million.", pause=.2),
            dict(key="L5", say="Now it's eight blocks of equity and two of debt. The balance point slides to eight point eight percent.", pause=.25),
            dict(key="L6", say="Shareholders want ten percent on what their stake is worth today, so weight by market value. Debt at book is a fair stand-in when it trades near par.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("two hundred million", "$200 million"), ("eight hundred million", "$800 million"), ("eight hundred", "$800 million"),
                 ("a hundred million", "$100 million"), ("seven percent", "7%"), ("eight point eight percent", "8.8%"),
                 ("eight point eight", "8.8%"), ("four percent", "4%"), ("ten percent", "10%")],
    ),
    "pricecut": dict(
        # 1 Jan 2027 slot B (built 31 Dec 21:49 ET run; Gazette constitution v1.0): a price cut and the volume needed to
        # keep profit (build/studio/pricecut.py). Pillar D, consulting case. People hook `rejection`, first use.
        slug="studio-price-cut", page=None, tail=.8,
        music=dict(id="leberch-suspense-cinematic-248035", start=3.0),
        lines=[
            dict(key="HK", say="Got rejected after the interview? It might be this question.", pause=.05),
            dict(key="L1", say="Cut the price ten percent. How much more volume keeps profit the same? Ten percent, or sixty seven?", pause=1.0),
            dict(key="L2", say="One unit sells for eighty dollars and costs sixty to make: twenty of margin, five chips of four dollars.", pause=.15),
            dict(key="L3", say="Sell twelve units: two hundred forty of profit before fixed costs.", pause=.2),
            dict(key="L4", say="Now cut the price ten percent. That's eight dollars, and all of it comes out of the margin. Two of the five chips, on every unit.", pause=.2),
            dict(key="L5", say="Twelve units now make one forty four. Ten percent more volume is thirteen point two units: about one fifty eight. That's the trap.", pause=.25),
            dict(key="L6", say="To earn two forty at a twelve dollar margin, you need twenty units. Eight more. Sixty seven percent.", pause=.25),
            dict(key="L7", say="Fixed costs don't move, so only the margin matters. New volume over old volume equals old margin over new margin.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("two hundred forty", "$240"), ("one forty four", "$144"), ("one fifty eight", "$158"), ("two forty", "$240"),
                 ("sixty seven percent", "67%"), ("ten percent", "10%"), ("sixty seven", "67%"), ("eighty dollars", "$80"),
                 ("four dollars", "$4"), ("eight dollars", "$8"), ("twelve dollars", "$12")],
    ),
    "wcpeg": dict(
        # 1 Jan 2027 slot A (built 31 Dec 13:49 ET run; Gazette constitution v1.0): cash-free, debt-free with a working
        # capital peg (build/studio/wcpeg.py). Pillar A, investment banking (M&A). People hook `night`, first use.
        slug="studio-wc-peg", page=None, tail=.8,
        music=dict(id="leberch-interstellar-589820", start=4.0),
        lines=[
            dict(key="HK", say="Your interview is tomorrow. Can you answer this?", pause=.05),
            dict(key="L1", say="Five hundred million, cash-free, debt-free. Sellers get four twenty, or four ten?", pause=1.1),
            dict(key="L2", say="Cash-free, debt-free means the price assumes no debt and no cash. So the sellers repay the debt: minus a hundred.", pause=.15),
            dict(key="L3", say="And they keep the cash: plus twenty. Four twenty? That's the trap.", pause=.25),
            dict(key="L4", say="The price also assumes normal working capital: fifty million. They deliver forty. Ten short: minus ten. Four ten.", pause=.3),
            dict(key="L5", say="Why a peg? Say they collect ten million from customers early. Cash up ten, working capital down ten.", pause=.15),
            dict(key="L6", say="With the peg: plus ten, minus ten. Still four ten. Without a peg, they'd get four thirty, and the buyer refills the gap.", pause=.15),
            dict(key="L7", say="Price, minus debt, plus cash, minus any shortfall to the peg.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("five hundred million", "$500 million"), ("four twenty", "$420 million"), ("four ten", "$410 million"), ("four thirty", "$430 million"),
                 ("a hundred", "$100 million"), ("fifty million", "$50 million"), ("ten million", "$10 million"),
                 ("twenty", "$20 million"), ("forty", "$40 million"), ("ten", "$10 million")],
    ),
    "ratematch": dict(
        # 31 Dec 2026 slot B (built 30 Dec 21:49 ET run; Gazette constitution v1.0): match the cash flow to the discount
        # rate (build/studio/ratematch.py). Pillar F, complement to slot A's unlevered beta. People hook `goldman`.
        slug="studio-rate-match", page=None, tail=.8,
        music=dict(id="draganov89-cinematic-piano-orchestral-553806", start=3.0),
        lines=[
            dict(key="HK", say="Wanna get into Goldman Sachs? Try this one.", pause=.05),
            dict(key="L1", say="Ten million a year of levered cash flow, forever. Equity worth a hundred million, or one twenty five?", pause=.25),
            dict(key="L2", say="Forever, value is cash over rate. Pour a year of cash into a slot as wide as the rate: the height is the value.", pause=.1),
            dict(key="L3", say="Levered cash is what shareholders get, so use their rate: ten percent. Ten over ten percent: a hundred million.", pause=.15),
            dict(key="L4", say="One twenty five is the trap. The WACC blends in cheaper debt. Pour shareholders' cash into that narrower slot, and you invent twenty five million.", pause=.7),
            dict(key="L5", say="The WACC goes with unlevered cash: add back two million of interest after tax. Twelve over eight percent: one fifty. Minus fifty of debt: a hundred.", pause=.15),
            dict(key="L6", say="Levered cash with the cost of equity, unlevered with the WACC. Both roads land on a hundred.", pause=.1),
            dict(key="L7", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("ten million", "$10 million"), ("a hundred million", "$100 million"), ("one twenty five", "$125 million"),
                 ("ten percent", "10%"), ("eight percent", "8%"), ("twenty five million", "$25 million"),
                 ("two million", "$2 million"), ("one fifty", "$150 million"), ("twelve", "$12 million"), ("fifty", "$50 million"),
                 ("a hundred", "$100 million")],
    ),
    "unlever": dict(
        # 31 Dec 2026 slot A (built 30 Dec 13:49 ET run; Gazette constitution v1.0): unlevering beta, where the debt
        # counts after tax (build/studio/unlever.py). Pillar C. First people hook: `clock` (docs/production/reel-hooks.md).
        slug="studio-unlever-beta", page=None, tail=.8,
        music=dict(id="sergepavkinmusic-time-151115", start=6.0),
        lines=[
            dict(key="HK", say="You have five seconds. What's the unlevered beta?", pause=.05),
            dict(key="L1", say="Zero point nine three is the trap. Each chip is a tenth of beta.", pause=3.1),
            dict(key="L2", say="Levered beta one point four: on average, when the market moves ten percent, this stock moves fourteen.", pause=.1),
            dict(key="L3", say="Equity, a hundred million. Debt, fifty. Debt gets a fixed payment, so equity takes every swing.", pause=.1),
            dict(key="L4", say="Spread that risk over all one fifty, and you get zero point nine three. But interest cuts tax. At twenty percent, count forty of the fifty.", pause=.1),
            dict(key="L5", say="With no debt, in theory, the business is worth one forty. One point four, times a hundred over one forty: one point zero.", pause=.15),
            dict(key="L6", say="Unlever to compare companies with different debt. Then relever at your target's: at a quarter debt to equity, one point two.", pause=.1),
            dict(key="L7", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("zero point nine three", "0.93"), ("one point four", "1.4"), ("one point zero", "1.0"), ("one point two", "1.2"), ("a quarter", "0.25"),
                 ("ten percent", "10%"), ("twenty percent", "20%"), ("a hundred million", "$100 million"),
                 ("one fifty", "$150 million"), ("one forty", "$140 million"), ("fourteen", "14%"), ("fifty", "$50 million"),
                 ("forty", "$40 million"), ("a hundred", "100"), ("five", "5")],
    ),
    "synergyrisk": dict(
        # 30 Dec 2026 slot B (built 29 Dec 21:49 ET run; Gazette constitution v1.0): who carries the synergy risk in a
        # stock deal vs a cash deal (build/studio/synergyrisk.py). Pillar A, complement to slot A's goodwill in a stock deal.
        slug="studio-synergy-risk", page=None, tail=.8,
        music=dict(id="mickeyscat-business-promotion-background-music-n", start=7.0),
        lines=[
            dict(key="L1", say="Three hundred million, paid in stock. A hundred million of synergies vanish. Do the sellers lose nothing, or thirty million?", pause=.1),
            dict(key="L2", say="Buyer seven hundred, target two hundred, synergies a hundred. A billion dollar company, ten million a square.", pause=.1),
            dict(key="L3", say="The sellers got three hundred million of new shares: thirty percent. Three columns are theirs, including three squares of the synergies.", pause=.1),
            dict(key="L4", say="Now the synergies vanish. Three squares were the sellers': thirty million. Seven were the buyer's: seventy.", pause=.15),
            dict(key="L5", say="Nothing is the cash answer. Paid in cash at closing, the sellers keep it all, and the buyer loses the whole hundred.", pause=.1),
            dict(key="L6", say="Pay in stock, and the sellers share the synergy risk, in proportion to what they own. Unsure of the synergies? Pay in stock. And sellers prefer cash.", pause=.1),
            dict(key="L7", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("three hundred million", "$300 million"), ("a hundred million", "$100 million"), ("thirty million", "$30 million"),
                 ("seven hundred", "$700 million"), ("two hundred", "$200 million"), ("a billion dollar", "$1 billion"),
                 ("ten million", "$10 million"), ("thirty percent", "30%"), ("a hundred", "$100 million"), ("hundred", "$100 million"),
                 ("seventy", "$70 million"), ("three", "3"), ("seven", "7")],
    ),
    "goodwillppa": dict(
        # 30 Dec 2026 slot A (built 29 Dec 13:49 ET run; Gazette constitution v1.0): goodwill in a stock deal, where the
        # asset write-up creates a new deferred tax liability (build/studio/goodwillppa.py). Pillar A. CTA on screen.
        slug="studio-goodwill-dtl", page=None, tail=.8,
        music=dict(id="alex-morgan-corporate-business-background-568143", start=15.0),
        lines=[
            dict(key="L1", say="Pay five hundred million. Book equity three hundred, write-up a hundred, twenty five percent tax. Goodwill: a hundred million, or a hundred twenty five?", pause=.1),
            dict(key="L2", say="Book equity plus the write-up: four hundred million of net assets.", pause=.1),
            dict(key="L3", say="Five hundred minus four hundred, a hundred. That's the trap.", pause=.15),
            dict(key="L4", say="In a plain stock deal, the tax basis doesn't step up. So the write-up creates a new deferred tax liability: twenty five percent of a hundred, twenty five million.", pause=.1),
            dict(key="L5", say="That liability pulls net assets down to three hundred seventy five.", pause=.1),
            dict(key="L6", say="Goodwill fills the gap: five hundred minus three seventy five, a hundred twenty five million.", pause=.15),
            dict(key="L7", say="Goodwill is the price minus net assets, after the new deferred tax.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("five hundred million", "$500 million"), ("four hundred million", "$400 million"),
                 ("a hundred twenty five million", "$125 million"), ("a hundred twenty five", "$125 million"),
                 ("a hundred million", "$100 million"), ("twenty five million", "$25 million"), ("twenty five percent", "25%"),
                 ("three hundred seventy five", "$375 million"), ("three seventy five", "$375 million"),
                 ("five hundred", "$500 million"), ("four hundred", "$400 million"), ("three hundred", "$300 million"),
                 ("a hundred", "$100 million")],
    ),
    "fundreturn": dict(
        # 29 Dec 2026 slot B (built 28 Dec 21:49 ET run; Gazette constitution v1.0): the exit that returns a VC fund is
        # the fund size over the stake AT EXIT, not at entry (build/studio/fundreturn.py). Pillar E. CTA on screen.
        slug="studio-return-the-fund", page=None, tail=.8,
        music=dict(id="paulyudin-motivation-motivation-music-573993", start=22.0),
        lines=[
            dict(key="L1", say="A hundred million dollar venture fund buys twenty percent of a startup. By the exit, it owns ten percent. Which exit returns the fund: five hundred million, or a billion?", pause=.1),
            dict(key="L2", say="Each floor of the exit is a hundred million. Twenty percent of it sends twenty million to the fund.", pause=.1),
            dict(key="L3", say="Five floors, five hundred million, and it looks full. That's the trap.", pause=.15),
            dict(key="L4", say="At the exit you own ten percent. Half of every floor's share went to later investors.", pause=.1),
            dict(key="L5", say="Ten million a floor. Six, seven, eight, nine, ten. A billion dollar exit returns the fund.", pause=.15),
            dict(key="L6", say="Divide the fund by your stake at exit: a hundred million divided by ten percent, one billion.", pause=.1),
            dict(key="L7", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("a hundred million dollar", "$100 million"), ("a hundred million", "$100 million"), ("twenty percent", "20%"),
                 ("ten percent", "10%"), ("five hundred million", "$500 million"), ("a billion dollar", "$1 billion"),
                 ("a billion", "$1 billion"), ("one billion", "$1 billion"), ("twenty million", "$20 million"),
                 ("ten million", "$10 million"), ("twenty", "20%"), ("ten", "10"), ("five", "5"), ("six", "6"), ("seven", "7"),
                 ("eight", "8"), ("nine", "9")],
    ),
    "catchup": dict(
        # 29 Dec 2026 slot A (built 28 Dec 13:49 ET run; Gazette constitution v1.0): a PE fund's hurdle and full GP
        # catch-up, carry as 20% of ALL the profit (build/studio/catchup.py). Pillar B. CTA on screen.
        slug="studio-catch-up", page=None, tail=.8,
        music=dict(id="atlasaudio-motivation-631931", start=18.0),
        lines=[
            dict(key="L1", say="Eight percent hurdle, full catch-up, twenty percent carry. Four point four million, or six?", pause=.1),
            dict(key="L2", say="First, investors get their money back, plus the hurdle: eight percent, eight million. The manager has nothing yet.", pause=.1),
            dict(key="L3", say="Then the catch-up: the next two million go all to the manager. Two of the first ten: twenty percent. Caught up.", pause=.1),
            dict(key="L4", say="After that, every five million splits four to investors, one to the manager.", pause=.1),
            dict(key="L5", say="Every row of ten holds two for the manager. Six million: twenty percent of all thirty.", pause=.15),
            dict(key="L6", say="Four point four is twenty percent of only the twenty two million above the hurdle. That's a fund with no catch-up.", pause=.1),
            dict(key="L7", say="So check the catch-up first: here it moves one point six million to the manager. A full one, once cleared, makes carry twenty percent of all the profit.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("a hundred million", "$100 million"), ("a hundred thirty", "$130 million"), ("thirty million", "$30 million"),
                 ("eight percent", "8%"), ("twenty percent", "20%"), ("four point four million", "$4.4 million"),
                 ("four point four", "$4.4 million"), ("eight million", "$8 million"), ("two million", "$2 million"),
                 ("five million", "$5 million"), ("six million", "$6 million"), ("twenty two million", "$22 million"),
                 ("one point six million", "$1.6 million"), ("six", "$6 million"), ("thirty", "30"), ("two", "2"), ("ten", "10"), ("four", "4"), ("one", "1")],
    ),
    "dtl": dict(
        # 28 Dec 2026 slot A (built 27 Dec 13:49 ET run; Gazette constitution v1.0): the deferred tax liability as the
        # gap between book value and tax value, times the tax rate (build/studio/dtl.py). Pillar C. CTA on screen.
        slug="studio-dtl", page=None, tail=.8,
        music=dict(id="paulyudin-finance-finance-music-632476", start=5.0),
        lines=[
            dict(key="L1", say="Deferred tax liability after year one: two and a half million, or five? A forty million dollar machine. The books depreciate ten a year, over four years. The tax return, twenty a year, over two. Tax rate, twenty five percent.", pause=.1),
            dict(key="L3", say="After year one: books, thirty. Tax, twenty. A ten million gap.", pause=.1),
            dict(key="L4", say="A quarter of that gap is tax you skip today: two and a half million. Not saved, owed later, so it sits on the balance sheet as a liability. Two and a half, not five.", pause=.15),
            dict(key="L5", say="Year two, the gap is twenty. Five million owed.", pause=.1),
            dict(key="L6", say="Then the tax deductions stop. The books keep going, the gap closes, and the tax is paid back. Zero.", pause=.15),
            dict(key="L7", say="So the liability is the gap between book value and tax basis, times the tax rate. Same tax in total, just later.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("two and a half million", "$2.5 million"), ("forty million dollar", "$40 million"), ("ten million", "$10 million"),
                 ("twenty five percent", "25%"), ("ten", "$10 million"), ("two and a half", "$2.5 million"), ("five million", "$5 million"),
                 ("thirty", "$30 million"), ("twenty", "$20 million"), ("five", "$5 million"), ("four", "4"), ("two", "2"), ("one", "1")],
    ),
    "premium": dict(
        # 28 Dec 2026 slot B (built 27 Dec 21:49 ET run; Gazette constitution v1.0): the takeover premium is measured
        # from the unaffected price, before the leak (build/studio/premium.py). Pillar A. CTA on screen.
        slug="studio-unaffected-premium", page=None, tail=.7,
        music=dict(id="the-mountain-finance-background-449885", start=35.0),
        lines=[
            dict(key="L1", say="The stock traded at twenty four. A leak pushed it to twenty seven. Then a bidder offered thirty dollars a share. What premium is that: eleven percent, or twenty five?", pause=.1),
            dict(key="L2", say="Start at twenty seven: the offer is three dollars higher. Three fits into twenty seven nine times. About eleven percent.", pause=.15),
            dict(key="L3", say="But twenty seven already has part of the bid in it. So the headline premium is measured from the unaffected price, before the leak.", pause=.1),
            dict(key="L4", say="From twenty four, the offer is six dollars higher. Six fits into twenty four four times. A quarter: twenty five percent.", pause=.15),
            dict(key="L5", say="So the premium is the offer over the unaffected price, minus one.", pause=.1),
            dict(key="L6", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("thirty dollars", "$30"), ("twenty four", "$24"), ("twenty seven", "$27"), ("eleven percent", "11%"),
                 ("twenty five percent", "25%"), ("twenty five", "25%"), ("three dollars", "$3"), ("six dollars", "$6"),
                 ("three", "$3"), ("six", "$6"), ("nine", "9"), ("four", "4")],
    ),
    "sotp": dict(
        # 27 Dec 2026 slot A (built 26 Dec 13:49 ET run; Gazette constitution v1.0): sum of the parts, value each part
        # at its own multiple (build/studio/sotp.py). Pillar A (investment banking). CTA on screen.
        slug="studio-sotp", page=None, tail=.8,
        music=dict(id="mondamusic-finance-money-trading-investment-4992", start=15.0),
        lines=[
            dict(key="L1", say="Steel: eighty million of EBITDA, at six times. Software: twenty million, at fifteen. Worth seven hundred eighty million, or a billion fifty?", pause=.1),
            dict(key="L2", say="Read each business as a block. Width is EBITDA, height is the multiple, so area is value.", pause=.1),
            dict(key="L3", say="The shortcut averages the multiples: ten and a half times, on all hundred million. A billion fifty.", pause=.1),
            dict(key="L4", say="But steel trades at six. Its lid drops: three hundred sixty million vanishes.", pause=.1),
            dict(key="L5", say="Software trades at fifteen. Its lid rises: ninety million more.", pause=.15),
            dict(key="L6", say="Add the parts: seven hundred eighty million. The shortcut was two hundred seventy million too high.", pause=.15),
            dict(key="L7", say="The real blended multiple is seven point eight times. Value each part, then add.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("eighty million", "$80 million"), ("six times", "6x"), ("twenty million", "$20 million"), ("fifteen times", "15x"),
                 ("seven hundred eighty million", "$780 million"), ("a billion fifty", "$1.05 billion"),
                 ("ten and a half times", "10.5x"), ("hundred million", "$100 million"),
                 ("three hundred sixty million", "$360 million"), ("four hundred eighty", "$480 million"), ("fifteen", "15x"),
                 ("ninety million", "$90 million"), ("three hundred", "$300 million"),
                 ("two hundred seventy million", "$270 million"), ("seven point eight times", "7.8x")],
    ),
    "nci": dict(
        # 27 Dec 2026 slot B (built 26 Dec 21:49 ET run; Gazette constitution v1.0): why minority (noncontrolling)
        # interest is added to EV (build/studio/nci.py). Pillar C (accounting and corporate finance). CTA on screen.
        slug="studio-nci", page=None, tail=.8,
        music=dict(id="chestnutmusicstudios-04-paper-wealth-602981", start=3.0),
        lines=[
            dict(key="L1", say="Enterprise value over EBITDA: eight times, or eight point eight? Market cap six hundred million, net debt two hundred, EBITDA a hundred, and you own sixty percent of one subsidiary.", pause=.1),
            dict(key="L2", say="Consolidation counts all of that subsidiary's EBITDA, even the forty percent you don't own.", pause=.1),
            dict(key="L3", say="But your market cap prices only your sixty percent. Say the subsidiary is worth two hundred million: the other forty percent, eighty million, is missing up top.", pause=.1),
            dict(key="L4", say="So eight times puts sixty percent of its value over all of its EBITDA. Too cheap.", pause=.1),
            dict(key="L5", say="Add their stake, the minority interest: eighty million.", pause=.15),
            dict(key="L6", say="Eight hundred eighty over a hundred. Eight point eight times.", pause=.15),
            dict(key="L7", say="That's why it goes into enterprise value. If the EBITDA includes it, the enterprise value must too.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("six hundred million", "$600 million"), ("two hundred million", "$200 million"), ("two hundred", "$200 million"), ("a hundred", "$100 million"),
                 ("sixty percent", "60%"), ("forty percent", "40%"), ("eight times", "8x"), ("eight point eight times", "8.8x"),
                 ("eight point eight", "8.8x"), ("twenty million", "$20 million"), ("eighty million", "$80 million"),
                 ("eight hundred eighty", "$880 million"), ("hundred", "$100 million")],
    ),
    "breakeven": dict(
        # RESERVE (built 26 Dec 05:49 ET run; Gazette constitution v1.0): breakeven units in a consulting case
        # (build/studio/breakeven.py). Pillar D (consulting). CTA on screen.
        slug="studio-breakeven", page=None, tail=.8,
        music=dict(id="joyinsound-finance-vision-386026", start=19.0),
        lines=[
            dict(key="L1", say="Fixed costs, six hundred thousand. Price fifty, variable cost thirty. Breakeven: twelve thousand units, or thirty thousand?", pause=.1),
            dict(key="L2", say="Each unit sells for fifty dollars. Thirty goes straight to suppliers. Twenty is left: the contribution.", pause=.1),
            dict(key="L3", say="Only that twenty pays the fixed costs. A thousand units fill one slot of twenty thousand dollars.", pause=.1),
            dict(key="L4", say="At twelve thousand units, revenue is six hundred thousand. But only two hundred forty thousand of the fixed costs is covered.", pause=.15),
            dict(key="L5", say="Keep selling. Thirty thousand units fill all thirty slots. Breakeven.", pause=.15),
            dict(key="L6", say="Fixed costs, divided by contribution per unit. Not by price.", pause=.1),
            dict(key="L7", say="Raise the price to sixty, and each unit contributes thirty. Breakeven falls to twenty thousand.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("six hundred thousand dollars", "$600,000"), ("six hundred thousand", "$600,000"), ("fifty dollars", "$50"),
                 ("fifty", "$50"), ("thirty", "$30"), ("twelve thousand", "12,000"), ("thirty thousand", "30,000"),
                 ("twenty", "$20"), ("a thousand", "1,000"), ("twenty thousand dollars", "$20,000"),
                 ("two hundred forty thousand", "$240,000"), ("sixty", "$60"), ("twenty thousand", "20,000")],
    ),
    "dilution": dict(
        # 26 Dec 2026 slot B (built 25 Dec 21:49 ET run; Gazette constitution v1.0): dilution across funding rounds
        # (build/studio/dilution.py). Pillar E (venture capital). Complement to slot A's gross vs net. CTA on screen.
        slug="studio-dilution-rounds", page=None, tail=.8,
        music=dict(id="nastelbom-epic-motivation-635957", start=9.0),
        lines=[
            dict(key="L1", say="You own fifty percent. Two rounds each sell twenty percent of the company. Thirty percent left, or thirty two?", pause=.1),
            dict(key="L2", say="Sixteen million shares, eight million yours. To sell twenty percent, round one issues four million new shares.", pause=.1),
            dict(key="L3", say="You still hold eight million. But the company is bigger: eight of twenty is forty percent.", pause=.1),
            dict(key="L4", say="Round two issues five million more. Eight of twenty five: thirty two percent.", pause=.15),
            dict(key="L5", say="Why not thirty? Round one cost you ten points, so adding says round two costs ten too. But round two takes twenty percent of your forty: eight points, not ten.", pause=.1),
            dict(key="L6", say="So multiply, don't add. Fifty, times point eight, times point eight: thirty two. Each round, you keep eighty percent of what you had.", pause=.15),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("fifty percent", "50%"), ("twenty percent", "20%"), ("thirty percent", "30%"), ("thirty two percent", "32%"),
                 ("thirty two", "32%"), ("sixteen million", "16 million"), ("eight million", "8 million"), ("four million", "4 million"),
                 ("five million", "5 million"), ("forty percent", "40%"), ("eight points", "8 points"), ("point eight", "0.8"),
                 ("ten points", "10 points"), ("eighty percent", "80%")],
    ),
    "grossnet": dict(
        # 26 Dec 2026 slot A (built 25 Dec 13:49 ET run; Gazette constitution v1.0): gross vs net in a PE fund, the
        # distribution waterfall (build/studio/grossnet.py). Pillar B. CTA on screen.
        slug="studio-gross-net", page=None, tail=.5,
        music=dict(id="eliveta-corporate-491206", start=3.0),
        lines=[
            dict(key="L1", say="A hundred million into a PE fund. The deals make two times. Do you get one point eight, or one point six four?", pause=.05),
            dict(key="L2", say="First, the fees: two percent a year, for five years. Ten million.", pause=.1),
            dict(key="L3", say="So ninety million is invested, and the deals double it. A hundred and eighty.", pause=.1),
            dict(key="L4", say="Step one of the waterfall: investors get their hundred million back first, fees included.", pause=.1),
            dict(key="L5", say="Step two: the eighty million of profit splits eighty, twenty. Sixty four to investors, sixteen of carry to the manager.", pause=.15),
            dict(key="L6", say="A hundred and sixty four: one point six four times, net. One point eight takes the carry, but forgets the management fees.", pause=.1),
            dict(key="L7", say="Gross is what the deals make. Net is what investors keep. Always ask which one.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("two times", "2x"), ("one point eight times", "1.8x"), ("one point six four", "1.64x"), ("a hundred million", "$100 million"),
                 ("two percent", "2%"), ("five years", "5 years"), ("ten million", "$10 million"), ("ninety million", "$90 million"),
                 ("a hundred and eighty", "$180 million"), ("eighty million", "$80 million"), ("eighty, twenty", "80/20"),
                 ("sixty four", "$64 million"), ("sixteen", "$16 million"), ("a hundred and sixty four", "$164 million"),
                 ("one point six four times", "1.64x"), ("one point eight", "1.8x"), ("hundred million", "$100 million")],
    ),
    "midyear": dict(
        # RESERVE (built 25 Dec 05:49 ET run; Gazette constitution v1.0): the mid-year convention (build/studio/midyear.py).
        slug="studio-mid-year", page=None, tail=.8,
        music=dict(id="penguinmusic-inspiring-minimal-434823", start=60.0),
        lines=[
            dict(key="L1", say="A hundred million of cash this year, at ten percent. Present value: ninety point nine, or ninety five point three?", pause=.1),
            dict(key="L2", say="Year-end discounting puts every dollar on December thirty first. One full year: ninety point nine.", pause=.1),
            dict(key="L3", say="But cash comes in all year, month by month. Balance the twelve months, and the middle is mid-year.", pause=.1),
            dict(key="L4", say="So discount half a year, not a full one. Ninety five point three.", pause=.15),
            dict(key="L5", say="Five years of a hundred, year-end: three seventy nine. Move each year back half a year: three ninety eight.", pause=.1),
            dict(key="L6", say="That's the mid-year convention. At ten percent, about five percent more value.", pause=.1),
            dict(key="L7", say="Interview trap: a growing perpetuity terminal value moves back half a year too. An exit multiple one usually doesn't.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("a hundred million", "$100 million"), ("ten percent", "10%"), ("ninety point nine", "$90.9 million"),
                 ("ninety five point three", "$95.3 million"), ("three seventy nine", "$379 million"), ("three ninety eight", "$398 million"),
                 ("five percent", "5%"), ("a hundred", "$100 million")],
    ),
    "fwdtiles": dict(
        # 25 Dec 2026 slot B (built 24 Dec 21:49 ET run; Gazette constitution v1.0): forward vs trailing multiples
        # (build/studio/fwdtiles.py). Complement to slot A's LTM window. CTA on screen.
        slug="studio-forward-multiple", page=None, tail=.8,
        music=dict(id="mickeyscat-business-promotion-background-music-n", start=7.0),
        lines=[
            dict(key="L1", say="Twelve times trailing EBITDA, and EBITDA is growing fifty percent. Is the forward multiple higher, or lower?", pause=.1),
            dict(key="L2", say="One point two billion of enterprise value, over a hundred million: twelve fit.", pause=.1),
            dict(key="L3", say="Forward uses the next twelve months: a forecast of a hundred and fifty. Only eight fit. Lower.", pause=.15),
            dict(key="L4", say="Same price. Growth pulls it down.", pause=.1),
            dict(key="L5", say="Now a slower peer: ten times trailing, about nine and a half forward.", pause=.1),
            dict(key="L6", say="Our eight forward against its ten trailing looks cheap. On the same basis: twelve against ten, eight against nine and a half.", pause=.15),
            dict(key="L7", say="Pricier on the last twelve months, cheaper on the next twelve, because we grow fifty percent and the peer grows five.", pause=.1),
            dict(key="L8", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("fifty percent", "50%"), ("twelve times", "12x"), ("one point two billion", "$1.2 billion"), ("a hundred million", "$100 million"),
                 ("a hundred and fifty", "$150 million"), ("one billion", "$1 billion"), ("a hundred and five", "$105 million"),
                 ("a hundred", "$100 million"), ("ten times", "10x"), ("nine and a half", "9.5x")],
    ),
    "ltmwindow": dict(
        # 25 Dec 2026 slot A (built 24 Dec, rebuilt 24 Dec 21:49 ET run as v2; Gazette constitution v1.0): the LTM window
        # (build/studio/ltmwindow.py). Question first, then the premise; CTA on screen.
        slug="studio-ltm-window", page=None, tail=.7,
        music=dict(id="paulyudin-motivation-motivation-music-573993", start=22.0),
        lines=[
            dict(key="L1", say="LTM EBITDA: a hundred and ten million, or a hundred and thirty?", pause=.1),
            dict(key="L2", say="Last fiscal year earned a hundred. The newest quarter earned thirty.", pause=.1),
            dict(key="L3", say="LTM means the last twelve months. Four quarters, never five.", pause=.1),
            dict(key="L4", say="So roll the window forward. In comes the new thirty. Out goes the old twenty.", pause=.1),
            dict(key="L5", say="A hundred and ten. Last fiscal year, plus year to date, minus the same period a year earlier.", pause=.15),
            dict(key="L6", say="Now value it. One point one billion of enterprise value, over a hundred and ten, is ten times. Over the stale hundred, eleven. Over five quarters, about eight and a half.", pause=.15),
            dict(key="L8", say="Send this to a friend who would say a hundred and thirty.", pause=.05),
        ],
        display=[("a hundred and ten million", "$110 million"), ("a hundred and thirty", "$130 million"), ("a hundred", "$100 million"),
                 ("thirty", "$30 million"), ("twenty", "$20 million"), ("a hundred and ten", "$110 million"),
                 ("one point one billion", "$1.1 billion"), ("ten times", "10x"), ("eleven", "11x"), ("eight and a half", "8.5x")],
    ),
    "gapgrowth": dict(
        # 24 Dec 2026 slot B (rescue, Gazette constitution v1.0): the growth gap (build/studio/gapgrowth.py). CTA on screen.
        slug="studio-growth-gap", page=None, tail=4.0,
        music=dict(id="alex-morgan-corporate-business-background-568143", start=15.0),
        lines=[
            dict(key="L1", say="Growth doubles, from four percent to eight. Does terminal value double, or triple?", pause=.05),
            dict(key="L2", say="Terminal value is next year's cash flow, divided by the gap between the discount rate and growth.", pause=.05),
            dict(key="L3", say="Twelve million, over ten minus four. Two hundred million.", pause=.1),
            dict(key="L4a", say="At five percent, two hundred forty.", pause=.0),
            dict(key="L4b", say="Six, three hundred.", pause=.0),
            dict(key="L4c", say="Seven, four hundred.", pause=.0),
            dict(key="L4d", say="Eight, six hundred.", pause=.1),
            dict(key="L5", say="It triples, because the gap fell from six to two.", pause=.1),
            dict(key="L6", say="At nine, it doubles again. At ten, the formula breaks.", pause=.1),
            dict(key="L7", say="Interview check: divide terminal value by EBITDA. With twenty five million, four percent growth implies eight times. Eight percent, twenty four times.", pause=.05),
        ],
        display=[("four percent", "4%"), ("twelve million", "$12 million"), ("two hundred million", "$200 million"), ("five percent", "5%"),
                 ("two hundred forty", "$240 million"), ("three hundred", "$300 million"), ("four hundred", "$400 million"),
                 ("six hundred", "$600 million")],
    ),
    "tvglass": dict(
        # 24 Dec 2026 slot A (Gazette constitution v1.0): the terminal value glass (build/studio/tvglass.py). CTA on screen.
        slug="studio-tv-glass", page=None, tail=2.0,
        music=dict(id="joyinsound-finance-vision-386026", start=24.0),   # 24 Dec re-render: Time was not in this workspace
        lines=[
            dict(key="L1", say="This company is worth a hundred million dollars. How much comes from the next five years? More than half, or under forty percent?", pause=.05),
            dict(key="L2", say="It makes ten million a year, forever. But with a ten percent discount rate, later cash is worth less today. Year one, nine point one. Year five, six point two.", pause=.05),
            dict(key="L3", say="Everything after year five is the terminal value. Today, it's worth sixty two million.", pause=.05),
            dict(key="L4", say="In a DCF, most of the value often sits after the forecast.", pause=.05),
            dict(key="L5", say="Add just two percent growth after year five, and the same company is worth a hundred and seventeen million.", pause=.05),
        ],
        display=[("a hundred million dollars", "$100 million"), ("thirty eight million", "$38 million"), ("ten million", "$10 million"),
                 ("ten percent", "10%"), ("nine point one", "$9.1 million"), ("six point two", "$6.2 million"),
                 ("sixty two million", "$62 million"), ("two percent", "2%"), ("forty percent", "40%"),
                 ("a hundred and seventeen million", "$117 million")],
    ),
    "goodwill": dict(
        slug="studio-goodwill",
        page="goodwill.html",
        music=dict(id="leberch-suspense-cinematic-248035", start=3.0),
        lines=[
            dict(key="L1", say="Your company just lost a hundred dollars of profit. Not one dollar left the bank. How?"),
            dict(key="L2", say="Rewind. You paid five hundred for a company whose net assets are worth four hundred. "
                               "The extra hundred is goodwill.", pause=.25),
            dict(key="L3", say="Now goodwill is impaired by a hundred. No tax deduction, so net income falls a hundred.",
                 pause=.15),
            dict(key="L4", say="But no cash moved. The cash flow statement adds the hundred back.", pause=.2),
            dict(key="L4b", say="Cash: unchanged.", pause=.5),
            dict(key="L5", say="On the balance sheet, goodwill falls a hundred. So do retained earnings. Still balanced.",
                 pause=.2),
            dict(key="L6", say="An accounting loss isn't always a cash loss.", pause=.6),
            dict(key="L7", say="Share this with a friend who has a superday coming up. Follow for more videos like this.",
                 pause=.3),
        ],
        # caption display: spoken number phrases shown as figures
        display=[("a hundred dollars", "$100"), ("five hundred", "$500"), ("four hundred", "$400"),
                 ("a hundred", "$100"), ("hundred", "$100")],
    ),
    "microsoft": dict(
        # Sources (opened 18 Dec 2026): Microsoft FY15 Q4 earnings release, 21 Jul 2015 (operating loss $(2.1) billion;
        # "$7.5 billion non-cash impairment charge related to assets associated with the acquisition of the Nokia
        # Devices and Services (NDS) business"; "returned $6.7 billion to shareholders in the form of share repurchases
        # and dividends" during the quarter); Microsoft, 3 Sep 2013: "a total transaction price of EUR 5.44 billion in
        # cash". The $100 mechanism is our own illustrative example (no tax deduction assumed).
        slug="studio-microsoft",
        page="microsoft.html",
        music=dict(id="leberch-suspense-cinematic-248035", start=3.0),
        lines=[
            dict(key="L1", say="Microsoft once posted a two point one billion dollar operating loss. "
                               "Same quarter, it paid shareholders six point seven billion."),
            dict(key="L2", say="The loss? A seven point five billion write-down on its Nokia deal. Non-cash.", pause=.15),
            dict(key="L3", say="Shrink it to a hundred. No tax deduction: net income, minus a hundred.", pause=.2),
            dict(key="L4", say="Cash flow adds it back. Cash: zero change.", pause=.1),
            dict(key="L5", say="Goodwill and retained earnings both fall. Still balanced.", pause=.15),
            dict(key="L6", say="The cash left when Microsoft paid for the deal. The write-down just admits it.", pause=.55),
            dict(key="L7", say="Send this to a friend with a superday coming up.", pause=.25),
        ],
        display=[("two point one billion dollar", "$2.1 billion"), ("six point seven billion", "$6.7 billion"),
                 ("seven point five billion", "$7.5 billion"), ("minus a hundred", "minus $100"), ("a hundred", "$100")],
    ),
    "figma40": dict(
        # V4.0 (21 Dec 2026): the spiral of certificates (fig40.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma40", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma50": dict(
        # V5.0 (22 Dec 2026): the puzzle pieces (fig50.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma50", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "lbo6s": dict(
        # LBO V6 (23 Dec 2026): publication master candidate (lbo6.py), V5 script and timing. CTA on screen.
        slug="studio-lbo-double-v6-safe", page=None, tail=3.3,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for what they paid. Still doubled their money.", pause=.05),
            dict(key="L2", say="Half was debt, and every year the company's cash paid off ten million of it.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("ten million", "$10 million")],
    ),
    "lbo6": dict(
        # LBO V6 (23 Dec 2026): publication master candidate (lbo6.py), V5 script and timing. CTA on screen.
        slug="studio-lbo-double-v6", page=None, tail=3.3,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for what they paid. Still doubled their money.", pause=.05),
            dict(key="L2", say="Half was debt, and every year the company's cash paid off ten million of it.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("ten million", "$10 million")],
    ),
    "lbo5": dict(
        # LBO V5 (23 Dec 2026): release master candidate (lbo5.py). Shorter script so cash starts at ~3 s. CTA on screen.
        slug="studio-lbo-double-v5", page=None, tail=3.3,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for what they paid. Still doubled their money.", pause=.05),
            dict(key="L2", say="Half was debt, and every year the company's cash paid off ten million of it.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("ten million", "$10 million")],
    ),
    "lbo4": dict(
        # LBO V4 (22 Dec 2026): one committed state per year, bigger workshop/bank, doubling close (lbo4.py). CTA on screen.
        slug="studio-lbo-double-v4", page=None, tail=2.6,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for exactly what they paid, and still doubled their money. Half equity, half debt.", pause=.05),
            dict(key="L2", say="Each year, the business makes ten million in cash, and all of it repays debt.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("ten million", "$10 million")],
    ),
    "lbo3": dict(
        # LBO V3 (22 Dec 2026): the medallion, the workshop and the bank (lbo3.py). Model locked in lbo3.MODEL. CTA on screen.
        slug="studio-lbo-double-v3", page=None, tail=2.0,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for exactly what they paid, and still doubled their money. Half equity, half debt.", pause=.05),
            dict(key="L2", say="Each year, the business makes ten million in cash, and all of it repays debt.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("ten million", "$10 million")],
    ),
    "lbo2": dict(
        # LBO V2 (22 Dec 2026): the EV medallion (lbo2.py). Hypothetical model locked in lbo2.MODEL. CTA on screen only.
        slug="studio-lbo-double-v2", page=None, tail=2.3,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Sold for exactly what they paid. Still doubled their money.", pause=.05),
            dict(key="L2", say="Half equity, half debt. Each year, the company's cash repays ten million of debt.", pause=.05),
            dict(key="L3", say="Same enterprise value. Zero debt. Equity doubled.", pause=.05),
        ],
        display=[("a hundred million", "$100 million"), ("ten million", "$10 million")],
    ),
    "lbo1": dict(
        # LBO 1 (22 Dec 2026): double the money without raising enterprise value (lbo1.py). Hypothetical, simplified model:
        # EV 100 -> 100, debt 50 -> 0 repaid from the company's cash, equity 50 -> 100, gross 2.0x. CTA on screen only.
        slug="studio-lbo-double", page=None, tail=1.6,
        music=dict(id="atlasaudio-motivation-631931", start=0.0),
        lines=[
            dict(key="L1", say="Bought for a hundred million. Sold for a hundred million. The investors still doubled their money.", pause=.05),
            dict(key="L2", say="Fifty million in, fifty borrowed. The company's own cash paid the debt down.", pause=.05),
            dict(key="L3", say="Same value. Zero debt. Fifty became a hundred.", pause=.05),
        ],
        display=[("a hundred million", "$100 million"), ("fifty million", "$50 million")],
    ),
    "figma100": dict(
        # V10.0 (22 Dec 2026): the engraved deal machine (fig100.py), V9.0 script. CTA on screen only.
        slug="studio-figma100", page=None, tail=1.6,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars. It offered about twenty billion, plus a conditional billion dollar fee.", pause=.1),
            dict(key="L3", say="Regulators raised concerns. The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma90": dict(
        # V9.0 (22 Dec 2026): the agreement and the coin on an executive desk (fig90.py), three acts, shorter script. CTA on screen only.
        slug="studio-figma90", page=None, tail=1.6,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars. It offered about twenty billion, plus a conditional billion dollar fee.", pause=.1),
            dict(key="L3", say="Regulators raised concerns. The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma80": dict(
        # V8.0 (22 Dec 2026): the unfinished bridge at dusk (fig80.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma80", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma60": dict(
        # V6.0 (22 Dec 2026): the newspaper that becomes a paper world (fig60.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma60", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma70": dict(
        # V7.0 (22 Dec 2026): the newspaper world, engraved architecture (fig70.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma70", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma60": dict(
        # V6.0 (22 Dec 2026): the newspaper that becomes a paper world (fig60.py), V3.9 script, sources as figma3. CTA on screen only.
        slug="studio-figma60", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma39": dict(
        # V3.9 (21 Dec 2026): kinetic type, the $20B that comes apart (fig39.py); script cut to ~15 s, sources as figma3. CTA on screen only.
        slug="studio-figma39", page=None, tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It offered about twenty billion.", pause=.05),
            dict(key="L3", say="Plus a conditional billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off.", pause=.2),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma38": dict(
        # V3.8 (21 Dec 2026): the zipper (fig38.py), sources as figma3. CTA on screen only.
        slug="studio-figma38", page=None, tail=1.15,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion.", pause=.05),
            dict(key="L3", say="The contract included a conditional one billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma37": dict(
        # V3.7 (21 Dec 2026): the agreement as a world (fig37.py), sources as figma3. CTA on screen only.
        slug="studio-figma37", page=None, tail=1.15,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion.", pause=.05),
            dict(key="L3", say="The contract included a conditional one billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma36": dict(
        # V3.6 (21 Dec 2026): the living merger agreement (fig36.py), sources as figma3. CTA on screen only.
        slug="studio-figma36", page=None, tail=1.15,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe never bought Figma. It still paid one billion dollars.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion.", pause=.05),
            dict(key="L3", say="The contract included a conditional one billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma35": dict(
        # V3.5 (21 Dec 2026): vertical 2.5D animation (fig35.py), sources as figma3. CTA on screen only.
        slug="studio-figma35", page=None, tail=1.15,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion.", pause=.05),
            dict(key="L3", say="The contract included a conditional one billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma34": dict(
        # V3.4 (21 Dec 2026): 2D editorial reconstruction (fig34.py), sources as figma3. CTA on screen only.
        slug="studio-figma34", page=None, tail=1.15,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion.", pause=.05),
            dict(key="L3", say="The contract included a conditional one billion dollar termination fee.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma33": dict(
        # V3.3 (21 Dec 2026), sources as figma3. CTA on screen only.
        slug="studio-figma33", page="deal33.html", tail=1.25,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for twenty billion.", pause=.05),
            dict(key="L3", say="The contract set a billion dollar fee, owed only under specified conditions.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.08),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("billion dollar", "$1 billion"), ("twenty billion", "$20 billion")],
    ),
    "figma32": dict(
        # V3.2 (21 Dec 2026), sources as figma3. CTA on screen only.
        slug="studio-figma32", page="deal32.html", tail=1.45,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.05),
            dict(key="L2", say="It agreed to buy Figma for twenty billion.", pause=.05),
            dict(key="L3", say="The contract set a one billion dollar fee, owed only under specified conditions.", pause=.05),
            dict(key="L4", say="Regulators raised concerns. The deal was called off, and the fee came due.", pause=.1),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("one billion dollar", "$1 billion"), ("twenty twenty two", "2022"),
                 ("twenty billion", "$20 billion")],
    ),
    "figma3": dict(
        # V3 (21 Dec 2026). Sources: Adobe release 15 Sep 2022; Adobe 8-K 15 Sep 2022 (reverse termination fee on specified
        # antitrust conditions); mutual termination agreement dated 17 Dec 2023, Section 5 (Parent shall pay ... within three
        # Business Days ... One Billion Dollars ... the Termination Fee, in cash by wire); Adobe and Figma 18 Dec 2023; Adobe
        # 10-K FY2023 Note 3 (paid 20 Dec 2023); UK CMA case page (provisional concerns 28 Nov 2023); EC SO 17 Nov 2023.
        # The CTA is on screen only (identical narration and duration across the three variants).
        slug="studio-figma3", page="deal.html", tail=1.9,
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.05),
            dict(key="L2", say="In twenty twenty two, it agreed to buy Figma for twenty billion dollars.", pause=.05),
            dict(key="L3", say="But the contract included a fee, owed only under specified conditions.", pause=.05),
            dict(key="L4", say="European and UK regulators raised concerns. The companies called off the deal, and the fee came due.",
                 pause=.1),
            dict(key="L5", say="The deal died. The payment obligation survived.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion"), ("twenty twenty two", "2022")],
    ),
    "figma2": dict(
        # Sources (opened 20 Dec 2026): Adobe 8-K 15 Sep 2022 (reverse termination fee of $1 billion in cash on antitrust
        # failure); Adobe 15 Sep 2022 (approximately $20 billion in cash and stock); Adobe 10-K FY2023 Note 3 (approximately
        # half cash and half stock; mutual termination agreement 17 Dec 2023; paid Figma a $1 billion termination fee on
        # 20 Dec 2023); Adobe and Figma 18 Dec 2023 (no clear path to EC and UK CMA approvals); UK CMA case page
        # (provisional findings of competition concerns 28 Nov 2023); European Commission Statement of Objections 17 Nov 2023.
        slug="studio-figma2", page="deal.html", tail=0.5, cta_text="Send this to someone who thinks failed deals cost nothing.",
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.1),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion dollars.",
                 pause=.1),
            dict(key="L3", say="But the contract held a separate promise. If antitrust approval failed, Adobe would owe Figma "
                               "a billion dollars.", pause=.1),
            dict(key="L4", say="Europe and the UK raised competition concerns. The companies walked away.", pause=.15),
            dict(key="L5", say="The deal died. The promise survived. Adobe paid.", pause=.15),
            dict(key="L6", say="Even when a deal dies, its obligations can survive.", pause=.2),
            dict(key="L7", say="Send this to someone who thinks failed deals cost nothing.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion"), ("twenty twenty two", "2022")],
    ),
    "figma2_ib": dict(
        # Sources (opened 20 Dec 2026): Adobe 8-K 15 Sep 2022 (reverse termination fee of $1 billion in cash on antitrust
        # failure); Adobe 15 Sep 2022 (approximately $20 billion in cash and stock); Adobe 10-K FY2023 Note 3 (approximately
        # half cash and half stock; mutual termination agreement 17 Dec 2023; paid Figma a $1 billion termination fee on
        # 20 Dec 2023); Adobe and Figma 18 Dec 2023 (no clear path to EC and UK CMA approvals); UK CMA case page
        # (provisional findings of competition concerns 28 Nov 2023); European Commission Statement of Objections 17 Nov 2023.
        slug="studio-figma2-ib", page="deal.html", tail=0.5, cta_text="Send this to someone preparing for an IB interview.",
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.1),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion dollars.",
                 pause=.1),
            dict(key="L3", say="But the contract held a separate promise. If antitrust approval failed, Adobe would owe Figma "
                               "a billion dollars.", pause=.1),
            dict(key="L4", say="Europe and the UK raised competition concerns. The companies walked away.", pause=.15),
            dict(key="L5", say="The deal died. The promise survived. Adobe paid.", pause=.15),
            dict(key="L6", say="Even when a deal dies, its obligations can survive.", pause=.2),
            dict(key="L7", say="Send this to someone preparing for an investment banking interview.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion"), ("twenty twenty two", "2022")],
    ),
    "figma2_nocta": dict(
        # Sources (opened 20 Dec 2026): Adobe 8-K 15 Sep 2022 (reverse termination fee of $1 billion in cash on antitrust
        # failure); Adobe 15 Sep 2022 (approximately $20 billion in cash and stock); Adobe 10-K FY2023 Note 3 (approximately
        # half cash and half stock; mutual termination agreement 17 Dec 2023; paid Figma a $1 billion termination fee on
        # 20 Dec 2023); Adobe and Figma 18 Dec 2023 (no clear path to EC and UK CMA approvals); UK CMA case page
        # (provisional findings of competition concerns 28 Nov 2023); European Commission Statement of Objections 17 Nov 2023.
        slug="studio-figma2-nocta", page="deal.html", tail=1.2, cta_text="",
        music=dict(id="leberch-suspense-cinematic-248035", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought.", pause=.1),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion dollars.",
                 pause=.1),
            dict(key="L3", say="But the contract held a separate promise. If antitrust approval failed, Adobe would owe Figma "
                               "a billion dollars.", pause=.1),
            dict(key="L4", say="Europe and the UK raised competition concerns. The companies walked away.", pause=.15),
            dict(key="L5", say="The deal died. The promise survived. Adobe paid.", pause=.15),
            dict(key="L6", say="Even when a deal dies, its obligations can survive.", pause=.2),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion"), ("twenty twenty two", "2022")],
    ),
    "breakfee": dict(
        # Sources (opened 20 Dec 2026): Adobe Form 8-K, 15 Sep 2022 (merger agreement: "a reverse termination fee of
        # $1 billion in cash" if antitrust approvals fail); Adobe, 15 Sep 2022 ("for approximately $20 billion in cash
        # and stock"); Adobe and Figma, 18 Dec 2023 (agreed to terminate: "no clear path to receive necessary regulatory
        # approvals from the European Commission and the UK Competition and Markets Authority"); Adobe 10-Q for the
        # quarter to 31 May 2024 ("approximately half cash and half stock"; "we paid Figma a termination fee of
        # $1 billion"). 15 Sep 2022 to 17 Dec 2023 = 15 months.
        slug="studio-breakfee", page="bar.html", tail=.3,
        music=dict(id="joyinsound-finance-vision-386026", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought. Why?"),
            dict(key="L2", say="In twenty twenty two, Adobe agreed to buy Figma for about twenty billion dollars.",
                 pause=.1),
            dict(key="L3", say="The contract had a reverse termination fee. If antitrust approvals fail, the buyer pays "
                               "one billion dollars, in cash.", pause=.1),
            dict(key="L4", say="Europe and the UK pushed back. Fifteen months later, the deal was dead, and Adobe paid.", pause=.1),
            dict(key="L5", say="A reverse break fee is the buyer insuring the seller against regulators.", pause=.15),
            dict(key="L6", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion"),
                 ("twenty twenty two", "2022"), ("fifteen months", "15 months")],
    ),
    "breakfee_short": dict(
        slug="studio-breakfee-short", page="bar.html", tail=.3,
        music=dict(id="joyinsound-finance-vision-386026", start=0.0),
        lines=[
            dict(key="L1", say="Adobe paid one billion dollars for a company it never bought. Why?"),
            dict(key="L2", say="It agreed to buy Figma for about twenty billion dollars.", pause=.1),
            dict(key="L3", say="The contract said: if antitrust approvals fail, the buyer pays the seller one billion dollars.",
                 pause=.1),
            dict(key="L4", say="The deal died, and Adobe paid.", pause=.1),
            dict(key="L5", say="A reverse break fee: the buyer insures the seller against regulators.", pause=.15),
            dict(key="L6", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("one billion dollars", "$1 billion"), ("twenty billion dollars", "$20 billion")],
    ),
    "twoclocks": dict(
        # Sources (opened 18 Dec 2026): Microsoft FY15 Q4 earnings release, 21 Jul 2015 ("$7.5 billion non-cash
        # impairment charge related to assets associated with the acquisition of the Nokia Devices and Services
        # business"); Microsoft, 25 Apr 2014 ("completed its acquisition of the Nokia Devices and Services business");
        # Microsoft, 3 Sep 2013 ("a total transaction price of EUR 5.44 billion in cash"; the 2014 release notes
        # adjustments to the deal before closing, so the film shows 5.44bn only as the price agreed in 2013).
        slug="studio-twoclocks", page="phone.html", tail=.6,
        music=dict(id="atlasaudio-motivation-631931", start=3.0),
        lines=[
            dict(key="L1", say="Microsoft wrote off seven point five billion dollars on its Nokia phones. "
                               "So when did Microsoft's cash actually go?"),
            dict(key="L2", say="Not in twenty fifteen. It went in twenty fourteen, when Microsoft paid for the deal, in cash.",
                 pause=.1),
            dict(key="L3", say="Buying moved the cash. The write-down moved only profit, so the cash flow statement adds it "
                               "back, and cash doesn't move.", pause=.15),
            dict(key="L4", say="Cash pays when you buy. Profit pays when you admit it.", pause=.3),
            dict(key="L5", say="Send this to a friend with a superday coming up.", pause=.05),
        ],
        display=[("seven point five billion dollars", "$7.5 billion"), ("twenty fifteen", "2015"), ("twenty fourteen", "2014")],
    ),
    "twoclocks_short": dict(
        slug="studio-twoclocks-short", page="phone.html",
        music=dict(id="atlasaudio-motivation-631931", start=3.0),
        lines=[
            dict(key="L1", say="Microsoft wrote off seven point five billion dollars on its Nokia phones. When did the cash go?"),
            dict(key="L2", say="In twenty fourteen, when it paid for the deal, in cash.", pause=.1),
            dict(key="L3", say="The write-down moved profit, not cash.", pause=.1),
            dict(key="L4", say="Cash pays when you buy. Profit pays when you admit it.", pause=.25),
            dict(key="L5", say="Send this to a friend with a superday coming up.", pause=.2),
        ],
        display=[("seven point five billion dollars", "$7.5 billion"), ("twenty fifteen", "2015"), ("twenty fourteen", "2014")],
    ),
}


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def timeline(film, work):
    # 18 Dec: the narrator (Kokoro through voice.py) SKIPS digits silently ("Not in 2015" was spoken "Not in").
    # Every number in a say line must be written as words; the captions show figures through film["display"].
    for l in film["lines"]:
        if re.search(r"\d", l["say"]):
            raise SystemExit(f"NARRATION: write numbers as words (the voice skips digits): {l['say']!r}")
    lines = [dict(say=l["say"]) for l in film["lines"]]
    voice = E.narrate(lines, work, E.BRAND["narrator"]["name"])
    starts, times = E.word_times(voice, [l.get("pause", 0) for l in film["lines"]])
    ends = [ws[-1][2] for ws in times]
    words = {}
    for i, (l, ws) in enumerate(zip(film["lines"], times)):
        words[l["key"]] = [dict(w=w, n=norm(w), a=round(a, 3), b=round(b, 3)) for w, a, b in ws]
    # captions: number phrases kept whole and shown as figures; sentences split into balanced chunks of <= 7 words,
    # breaking after a comma where one sits near the middle
    toks = []
    for ws in times:
        line = [[w, a, b] for w, a, b in ws]
        for phrase, fig in sorted(film["display"], key=lambda d: -len(d[0].split())):
            pw = phrase.split()
            q = 0
            while q <= len(line) - len(pw):
                if [norm(x[0]) for x in line[q:q + len(pw)]] == [norm(x) for x in pw]:
                    tail = re.sub(r"^[\w']+", "", line[q + len(pw) - 1][0])          # keep the punctuation
                    head = fig if not line[q][0][0].isupper() else fig[0].upper() + fig[1:]
                    line[q:q + len(pw)] = [[head + tail, line[q][1], line[q + len(pw) - 1][2]]]
                q += 1
        toks.append(line)
    def split(sent):
        if len(sent) <= 7:
            return [sent]
        commas = [i + 1 for i, x in enumerate(sent[:-1]) if x[0].endswith((",", ":", ";"))]
        mid = len(sent) / 2
        cut = min(commas, key=lambda c: abs(c - mid)) if commas and min(abs(c - mid) for c in commas) <= 2.5 else math.ceil(mid)
        return split(sent[:cut]) + split(sent[cut:])
    caps = []
    for line in toks:
        sent = []
        for w in line:
            sent.append(w)
            if w[0].endswith((".", "?", "!")):
                caps += split(sent)
                sent = []
        if sent:
            caps += split(sent)
    cap_out = [dict(text=" ".join(w[0] for w in c), a=round(c[0][1], 3), b=round(c[-1][2], 3)) for c in caps]
    for i in range(len(cap_out) - 1):                       # each caption holds until the next one starts
        cap_out[i]["b"] = max(cap_out[i]["b"], min(cap_out[i + 1]["a"] - .05, cap_out[i]["b"] + .6))
    total = round(ends[-1] + film.get("tail", 1.2), 3)
    tl = dict(lines={l["key"]: dict(a=round(s, 3), b=round(e, 3)) for l, s, e in zip(film["lines"], starts, ends)},
              words=words, captions=cap_out, total=total)
    return voice, starts, tl


# ---------------------------------------------------------------- the page
class Page:
    def __init__(self, film, tl):
        import os
        from playwright.sync_api import sync_playwright
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(BUILD))
        h.log_message = lambda *a: None
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        self.b = self.pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=[
            "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist",
            "--disable-background-networking", "--disable-component-update", "--no-first-run"])
        self.p = self.b.new_page(viewport=dict(width=1080, height=1920))
        self.log = []
        self.p.on("console", lambda m: self.log.append(m.text))
        self.p.on("pageerror", lambda e: self.log.append("PAGEERROR " + str(e)))
        port = self.srv.server_address[1]
        self.p.goto(f"http://127.0.0.1:{port}/studio/{film['page']}")
        self.p.evaluate(f"window.TL = {json.dumps(tl)}")
        self.p.evaluate("window.boot()")
        self.p.wait_for_function("window.ready === true", timeout=120000)

    def frame(self, t, cover=False):
        url = self.p.evaluate(f"renderAt({t:.5f}, {{cover: {str(cover).lower()}, q: .95}})")
        return base64.b64decode(url.split(",", 1)[1])

    def events(self):
        return self.p.evaluate("window.EVENTS")

    def close(self):
        self.b.close()
        self.pw.stop()
        self.srv.shutdown()


# ---------------------------------------------------------------- sound design
rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _bp(x, lo, hi):
    """Band-pass by FFT masking (cheap, phase-clean)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)


def snd(name, g=1.0):
    if name == "crack":                      # glass fracture: a sharp transient, bright noise, a body thud
        t = _t(.5)
        n = _bp(rng.standard_normal(len(t)), 2500, 9000) * np.exp(-t / .045)
        click = np.exp(-t / .004) * np.sin(2 * np.pi * 3200 * t)
        thud = .5 * np.sin(2 * np.pi * 95 * t) * np.exp(-t / .09)
        x = .7 * n / (abs(n).max() + 1e-9) + .6 * click + thud
    elif name == "shard":                    # one shard landing: small inharmonic glass partials
        t = _t(.25)
        f0 = rng.uniform(2600, 5200)
        x = sum(np.sin(2 * np.pi * f0 * k * t) * np.exp(-t / rng.uniform(.03, .08)) / k for k in (1, 2.31, 3.9))
        x = x + .3 * _bp(rng.standard_normal(len(t)), 3000, 8000) * np.exp(-t / .01)
    elif name == "rewind":                   # reverse swell: noise and glints played backwards into the moment
        t = _t(1.0)
        n = _bp(rng.standard_normal(len(t)), 800, 7000) * (t / t[-1]) ** 2.2
        gl = sum(np.sin(2 * np.pi * rng.uniform(2500, 6000) * t) * np.exp(-((t - rng.uniform(.4, .98)) / .02) ** 2)
                 for _ in range(10))
        x = .5 * n / (abs(n).max() + 1e-9) + .25 * gl
    elif name == "glow":                     # a slab lighting up: soft low tone
        t = _t(.9)
        x = (np.sin(2 * np.pi * 196 * t) + .5 * np.sin(2 * np.pi * 294 * t)) * np.minimum(1, t / .08) * np.exp(-t / .35) * .4
    elif name == "type":                     # a ledger line set in ink
        t = _t(.12)
        x = _bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t / .012) * .8 + .3 * np.sin(2 * np.pi * 900 * t) * np.exp(-t / .02)
    elif name == "slide":                    # a coin sliding across paper
        t = _t(.45)
        env = np.sin(np.pi * t / t[-1]) ** .7
        x = _bp(rng.standard_normal(len(t)), 1200, 4500) * env * .5
    elif name == "clink":                    # two coins meeting: metallic partials and a soft body
        t = _t(1.2)
        x = sum(np.sin(2 * np.pi * 1850 * k * t) * np.exp(-t / (.5 / k)) / k for k in (1, 2.76, 5.4, 8.9))
        x = x * .5 + .5 * np.sin(2 * np.pi * 120 * t) * np.exp(-t / .08)
    elif name == "zero":                     # the resolution: a warm fifth that blooms
        t = _t(1.6)
        x = sum(np.sin(2 * np.pi * f * t) for f in (523.25, 784.0, 1046.5)) * np.minimum(1, t / .03) * np.exp(-t / .6) * .35
    elif name == "creak":                    # the scale beam tilting
        t = _t(.7)
        x = _bp(rng.standard_normal(len(t)), 180, 650) * np.sin(np.pi * t / t[-1]) * .6
    elif name == "settle":                   # pans settling level
        t = _t(.6)
        x = np.sin(2 * np.pi * 70 * t) * np.exp(-t / .12) * .8
    elif name == "paper":                    # a page turning: crisp onset, airy rustle
        t = _t(.32)
        x = _bp(rng.standard_normal(len(t)), 1800, 9000) * np.exp(-t / .06) * np.minimum(1, t / .006)
        x = x + .4 * _bp(rng.standard_normal(len(t)), 400, 1600) * np.sin(np.pi * t / t[-1]) ** 2
    elif name == "stamp":                    # a rubber stamp hitting paper on a desk
        t = _t(.5)
        x = .9 * np.sin(2 * np.pi * 82 * t) * np.exp(-t / .07) + .5 * _bp(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t / .03)
    elif name == "lock":
        x = E.sfx("lock")
    elif name == "dissolve":                 # the equity slice leaving: an airy fall
        t = _t(.8)
        x = _bp(rng.standard_normal(len(t)), 400, 3000) * np.exp(-t / .25) * np.minimum(1, t / .05) * .4
    elif name == "light":                    # the world turning to daylight
        t = _t(1.8)
        x = sum(np.sin(2 * np.pi * f * t) for f in (261.6, 392.0, 523.3, 659.3)) * (np.minimum(1, t / .7)) * np.exp(-np.maximum(0, t - .7) / .5) * .18
    else:
        raise KeyError(name)
    x = np.asarray(x, np.float32)
    return x / (abs(x).max() + 1e-9) * .9 * g


def mix(work, voice, starts, events, total, music, silence):
    n = int((total + .5) * SR)
    v = np.zeros(n, np.float32)
    for m, s in zip(voice, starts):
        x = E.read_wav_mono(m["wav"])
        i = int(s * SR)
        v[i:i + len(x)] += x[:max(0, n - i)]
    fx = np.zeros(n, np.float32)
    for t, name, g in events:
        x = snd(name, g)
        i = int(max(0, t) * SR)
        fx[i:i + len(x)] += x[:max(0, n - i)]
    win = int(.05 * SR)
    env = np.sqrt(np.convolve(v * v, np.ones(win, np.float32) / win, mode="same"))
    speaking = np.convolve((env > .01).astype(np.float32), np.ones(int(.15 * SR), np.float32) / int(.15 * SR), mode="same")
    fx *= 1 - .45 * np.clip(speaking, 0, 1)
    E.write_wav(work / "voice.wav", v)
    E.write_wav(work / "sfx.wav", fx * .5)
    vf = "volume=%.2fdB" % (-16 - E.measure_i(work / "voice.wav"))
    mus = work / "music_norm.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(music["start"]), "-i", music["file"], "-t", str(total + .5),
                    "-af", "dynaudnorm,loudnorm=I=-12:TP=-2,afade=t=in:d=0.4,afade=t=out:st=%.2f:d=1.2" % (total - .9),
                    "-ar", str(SR), "-ac", "2", str(mus)], check=True)
    # deliberate silence: the music drops out before the payoff line and returns under it (studio protocol §17)
    a, b = silence
    vol = ("volume='if(between(t,%.2f,%.2f),max(0,1-(t-%.2f)/0.35),if(between(t,%.2f,%.2f),(t-%.2f)/0.9,1))':eval=frame"
           % (a, b, a, b, b + .9, b))
    fc = ("[0:a]%s,asplit=2[vo][sc];[1:a]%s,volume=-16dB[mb];[mb][sc]sidechaincompress=threshold=0.06:ratio=2.5:"
          "attack=30:release=400[duck];[vo][duck][2:a]amix=inputs=3:normalize=0:duration=longest[m]" % (vf, vol))
    out = work / "mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "voice.wav"), "-i", str(mus), "-i", str(work / "sfx.wav"),
                    "-filter_complex", fc, "-map", "[m]", "-ar", str(SR), str(out)], check=True)
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
    final = work / "mix_norm.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-af",
                    "volume=%.2fdB,alimiter=limit=0.78:attack=1:release=60:level=false" % (-14 - float(j["input_i"])),
                    "-ar", str(SR), str(final)], check=True)
    return final


# ---------------------------------------------------------------- checks
def check(final, work, film, tl):
    res = {}
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)],
                                   capture_output=True, text=True).stdout)
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    au = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
    res["specs"] = dict(ok=vs["width"] == 1080 and vs["height"] == 1920 and vs["r_frame_rate"] == "30/1"
                        and vs["codec_name"] == "h264" and au["codec_name"] == "aac" and au["sample_rate"] == "48000",
                        detail=f'{vs["width"]}x{vs["height"]} {vs["r_frame_rate"]} {vs["codec_name"]} / {au["codec_name"]} {au["sample_rate"]}')
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(p[p.rindex("{"):p.rindex("}") + 1])
    res["loudness"] = dict(ok=abs(float(j["input_i"]) + 14) <= 1 and float(j["input_tp"]) <= -1.0,
                           detail=f'{float(j["input_i"]):.1f} LUFS, TP {float(j["input_tp"]):.1f} dBTP')
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(final), "-f", "f32le", "-ac", "2", "-"],
                                     capture_output=True).stdout, np.float32)
    res["clipping"] = dict(ok=int((abs(x) >= .999).sum()) == 0, detail=f"peak {abs(x).max():.3f}")
    from voice_check import transcribe, wer
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-ac", "1", "-ar", "16000", str(work / "heard.wav")], check=True)
    heard = transcribe(str(work / "heard.wav"))
    said = " ".join(l["say"] for l in film["lines"])
    def plain(s):
        s = s.lower().replace("re-lever", "relever").replace("'s ", "s ").replace("'s.", "s.").replace("super day", "superday").replace("whack", "wacc").replace("poor ", "pour ").replace("break even", "breakeven").replace("$", " $").replace("%", " percent")  # 30 Dec: WACC is said "wack"; pour/poor; recogniser spelling; 24 Dec: "10%" heard for "ten percent"; 31 Dec: the chain after the first comment had never run
        nums = {"a", "and", "point", "dollar", "dollars", "hundred", "thousand", "million", "billion", "zero", "one", "two",
                "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
                "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty",
                "sixty", "seventy", "eighty", "ninety", "half"}   # 26 Dec: tens above fifty were counted as word errors; 27 Dec: "two and a half" heard as "2.5"
        return " ".join(t for t in re.findall(r"[a-z']+", s) if t not in nums)     # numbers: digits vs words
    w = float(wer(plain(said), plain(heard)))
    units = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9)
    teens = dict(ten=10, eleven=11, twelve=12, thirteen=13, fourteen=14, fifteen=15, sixteen=16, seventeen=17, eighteen=18, nineteen=19)
    years = []
    for m in re.finditer(r"twenty (twenty(?: (?:one|two|three|four|five|six|seven|eight|nine))?|ten|eleven|twelve|thirteen|"
                         r"fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)\b", said.lower()):
        p_ = m.group(1).split()
        years.append(str(2000 + (teens[p_[0]] if p_[0] in teens else 20 + (units[p_[1]] if len(p_) > 1 else 0))))
    missing = [y for y in years if y not in heard]
    res["narration"] = dict(ok=w <= .03 and not missing,
                            detail=f"recogniser WER {w:.3f} on words (numbers excluded); years missing: {missing or 'none'}; heard: {heard}")
    return res


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--stills")
    ap.add_argument("--from", dest="t0", type=float)
    ap.add_argument("--to", dest="t1", type=float)
    ap.add_argument("--tag", default="")
    ap.add_argument("--cover", type=float)
    ap.add_argument("--remix", action="store_true", help="rebuild the sound and re-mux onto the rendered picture")
    a = ap.parse_args()
    film = FILMS[a.film]
    work = BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = timeline(film, work)
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    page = Page(film, tl)
    try:
        if a.remix:
            events = page.events()
            vid = work / "video.mp4"
        elif a.cover is not None:
            (work / "cover.jpg").write_bytes(page.frame(a.cover, cover=True))
            print(work / "cover.jpg")
            return
        if a.stills:
            for name, t in json.loads(a.stills).items():
                (work / f"style_{name}.jpg").write_bytes(page.frame(t))
            print(json.dumps(dict(total=tl["total"], lines=tl["lines"], log=page.log[-8:]), indent=1))
            return
        if not a.remix:
            t0 = a.t0 or 0.0
            t1 = min(a.t1 or tl["total"], tl["total"])
            vid = work / f"video{a.tag}.mp4"
            enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                                    "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                                    str(vid)], stdin=subprocess.PIPE)
            clock = time.time()
            n = int(round((t1 - t0) * FPS))
            for i in range(n):
                enc.stdin.write(page.frame(t0 + i / FPS))
                if i % 150 == 0:
                    print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
            enc.stdin.close()
            enc.wait()
            events = page.events()
    finally:
        page.close()
    if a.t0 is not None or a.t1 is not None:
        print(json.dumps(dict(video=str(vid), log=[l for l in page.log if "GPU stall" not in l][-8:])))
        return
    music = dict(film["music"])
    lib = json.load(open(BUILD / "music_library" / "library.json"))
    tr = next(t for t in lib["tracks"] if t["id"] == music["id"])
    music["file"] = str(BUILD / "music_library" / "audio" / tr["file"])
    six = tl["lines"]["L6"]["a"]
    audio = mix(work, voice, starts, [(e["t"], e["s"], e.get("g", 1.0)) for e in events], tl["total"], music, (six - .75, six))
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    srt = []
    def ts(x):
        ms = int(round(x * 1000))
        return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)
    for k, c in enumerate(tl["captions"], 1):
        srt.append(f"{k}\n{ts(c['a'])} --> {ts(c['b'] + .15)}\n{c['text']}\n")
    (work / f"{film['slug']}.srt").write_text("\n".join(srt))
    res = check(final, work, film, tl)
    credit = re.search(r'"(Music: [^"]+)"', tr.get("note", ""))
    res["music"] = dict(ok=True, detail=credit.group(1) if credit else tr["title"])
    json.dump(res, open(work / "checks.json", "w"), indent=1)
    print(json.dumps(dict(final=str(final), checks=res, log=[l for l in page.log if "GPU stall" not in l][-5:]), indent=1))


if __name__ == "__main__":
    main()
