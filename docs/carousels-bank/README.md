# Carousel bank: index

20 ready-made carousel decks (160 slides) for the 08:00 ET carousel slot of @investmentbankinginterviews. None is queued: the weekly "Backup Creator" task and Pietro decide what goes into `posts.json`. Every deck is 8 slides at 1080x1350 with a drawn cover (the Reels' sets and characters), at least 5 of 8 slides drawn, every number worked and asserted in its batch builder, and a caption with the hook under 125 characters, one ask, one share line and 4 hashtags (ig-human PASS). Examples are invented and labelled; no outside facts.

This page is written by `python3 build/bank_index.py`, which re-checks every deck (slides, sizes, caption, batch checks, still unqueued) and stops on any problem. Re-run it after adding or using a deck.

![All 20 covers](covers.jpg)

## Decks

### C1: Technical of the Day (4 decks)

Builder `build/bank_c1.py` on `build/bank_lib.py`; numbers in [`c1-checks.json`](c1-checks.json).

| Cover | Deck | Topic | Caption hook |
|---|---|---|---|
| <img src="decks/c1-prepaid-expense/c1-prepaid-expense-01.jpg" width="140" alt="Drawn cover: a café owner points at her shop insurance bill, $120 stamped PAID, and thinks 'Expense today?'. The title a"> | [`c1-prepaid-expense`](decks/c1-prepaid-expense/) | **Accounting**: a prepaid expense: cash out today, expense spread over the year | You prepay $120 for a year of insurance. What's the expense today? $0. |
| <img src="decks/c1-negative-ev/c1-negative-ev-01.jpg" width="140" alt="Drawn cover: a banker in a vault looks worried at a board that reads equity value $50M, plus debt $20M, minus cash $100M"> | [`c1-negative-ev`](decks/c1-negative-ev/) | **Enterprise value**: how EV goes below zero when cash exceeds equity value plus debt | Can enterprise value be negative? Yes. Interviewers like this one because it sounds impossible. |
| <img src="decks/c1-wacc-or-growth/c1-wacc-or-growth-01.jpg" width="140" alt="Drawn cover: a woman in a deal room holds up her hand in front of two cards, WACC 10% to 9% and growth 2% to 3%, thinkin"> | [`c1-wacc-or-growth`](decks/c1-wacc-or-growth/) | **DCF**: 1% lower WACC vs 1% higher terminal growth, which adds more value | Cut WACC by 1% or add 1% to terminal growth: which adds more value to a DCF? Most people say it's a tie. |
| <img src="decks/c1-lbo-leverage/c1-lbo-leverage-01.jpg" width="140" alt="Drawn cover: a man in a factory shrugs in front of a board showing a $1,000 purchase funded two ways, 50% debt and 70% d"> | [`c1-lbo-leverage`](decks/c1-lbo-leverage/) | **LBO**: more leverage lifts the return when the deal goes well and sinks it when it doesn't | More debt in an LBO means a higher return, right? Only if the deal goes well. |

### C2: Recruiting Playbook (4 decks)

Builder `build/bank_c2.py` on `build/bank_lib.py`; numbers in [`c2-checks.json`](c2-checks.json).

| Cover | Deck | Topic | Caption hook |
|---|---|---|---|
| <img src="decks/c2-update-email/c2-update-email-01.jpg" width="140" alt="Drawn cover: a young man in a café looks unsure at a board showing a new email to Sam, 'the call, a month ago', subject "> | [`c2-update-email`](decks/c2-update-email/) | **Networking**: the update email to a banker weeks after the call | A banker gave you 20 minutes a month ago. You sent a thank-you within 24 hours. Now what? |
| <img src="decks/c2-resume-bullet/c2-resume-bullet-01.jpg" width="140" alt="Drawn cover: a woman in a deal room holds up her hand in front of a resume on the screen with one line circled in red, '"> | [`c2-resume-bullet`](decks/c2-resume-bullet/) | **Resume**: turning one resume line from a duty into a result | "Responsible for preparing financial reports." Every resume has a line like this, and it says nothing about you. |
| <img src="decks/c2-superday-day/c2-superday-day-01.jpg" width="140" alt="Drawn cover: a candidate in an interview room shrugs in front of a board with the day's schedule, rounds 1 to 4 and lunc"> | [`c2-superday-day`](decks/c2-superday-day/) | **Superday**: running the whole superday day, round 4 as much as round 1 | Your superday isn't 1 interview. It's a day of them, and round 4 counts as much as round 1. |
| <img src="decks/c2-rejection-reply/c2-rejection-reply-01.jpg" width="140" alt="Drawn cover: a woman in a bank vault looks worried at a board reading 'Re: your application. Unfortunately, we won't be "> | [`c2-rejection-reply`](decks/c2-rejection-reply/) | **Recruiting**: replying to a rejection email | You got the rejection email. Most people close it and never reply. Reply. |

### C3: Technical of the Day (4 decks)

Builder `build/bank_c3.py` on `build/bank_lib.py`; numbers in [`c3-checks.json`](c3-checks.json).

| Cover | Deck | Topic | Caption hook |
|---|---|---|---|
| <img src="decks/c3-ltm-ebitda/c3-ltm-ebitda-01.jpg" width="140" alt="Drawn cover: a banker on a trading floor looks up at a board of EBITDA figures, FY 2025 80, 9 months 2026 66, 9 months 2"> | [`c3-ltm-ebitda`](decks/c3-ltm-ebitda/) | **Comps**: LTM EBITDA from the annual and the two interim periods | How do you get LTM EBITDA? It's 1 line of arithmetic, and it changes the multiple you quote. |
| <img src="decks/c3-deal-multiple/c3-deal-multiple-01.jpg" width="140" alt="Drawn cover: a banker in a deal room looks at a board, offer $25 a share, 40M diluted shares, debt $400M, cash $100M, LT"> | [`c3-deal-multiple`](decks/c3-deal-multiple/) | **Precedents**: the multiple implied by a $25 a share offer, and 2 wrong shortcuts | A buyer offers $25 a share. What multiple did it pay? 3 steps, and 2 shortcuts that get it wrong. |
| <img src="decks/c3-breakeven-synergies/c3-breakeven-synergies-01.jpg" width="140" alt="Drawn cover: a banker in a factory shrugs at a board showing earnings per share $2.00 today and $1.92 after the deal, th"> | [`c3-breakeven-synergies`](decks/c3-breakeven-synergies/) | **M&A**: break-even synergies for a dilutive all-stock deal | The deal is dilutive. How much in synergies would fix it? Interviewers ask this right after accretion/dilution. |
| <img src="decks/c3-whose-wacc/c3-whose-wacc-01.jpg" width="140" alt="Drawn cover: a banker in a vault looks at a board, target free cash flow $50M growing 2% a year, buyer's WACC 7%, target"> | [`c3-whose-wacc`](decks/c3-whose-wacc/) | **WACC**: the buyer's or the target's WACC in the target's DCF | A safe buyer with a 7% WACC values a riskier target. Whose WACC goes in the DCF? The target's. |

### C4: Wrong vs Right (4 decks)

Builder `build/bank_c4.py` on `build/bank_lib.py`; numbers in [`c4-checks.json`](c4-checks.json).

| Cover | Deck | Topic | Caption hook |
|---|---|---|---|
| <img src="decks/c4-dcf-vs-price/c4-dcf-vs-price-01.jpg" width="140" alt="Drawn cover: a banker on a trading floor looks up at a board, your DCF $50 a share, market price $40, thinking 'Buy it?'"> | [`c4-dcf-vs-price`](decks/c4-dcf-vs-price/) | **DCF**: DCF says $50, stock trades at $40: solve for what the price implies | Your DCF says $50 a share. The stock trades at $40. Do you buy? "Yes, it's 25% undervalued" is the wrong answer. |
| <img src="decks/c4-negative-equity/c4-negative-equity-01.jpg" width="140" alt="Drawn cover: a banker in a vault looks at a board, assets 800, liabilities 1,000, book equity -200, thinking 'Worth less"> | [`c4-negative-equity`](decks/c4-negative-equity/) | **Accounting**: negative book equity vs market value | Book equity is negative. Is the company worth less than zero? Most people say yes. It isn't. |
| <img src="decks/c4-organic-growth/c4-organic-growth-01.jpg" width="140" alt="Drawn cover: a banker in a café shrugs at a chalkboard, revenue last year 1,000, this year 1,200, growth +20%, thinking "> | [`c4-organic-growth`](decks/c4-organic-growth/) | **Valuation**: reported vs organic growth after an acquisition | Revenue went from $1,000M to $1,200M. Is the company growing 20%? That's the answer most people give, and it's wrong. |
| <img src="decks/c4-anywhere-else/c4-anywhere-else-01.jpg" width="140" alt="Drawn cover: a candidate in an interview room looks at a board of interviewer's notes reading 'Q: Interviewing anywhere "> | [`c4-anywhere-else`](decks/c4-anywhere-else/) | **Fit**: answering "are you interviewing anywhere else?" | "Are you interviewing anywhere else?" 2 answers sink people: "no, only here" when it isn't true, and the full list. |

### C5: Technical of the Day (4 decks)

Builder `build/bank_c5.py` on `build/bank_lib.py`; numbers in [`c5-checks.json`](c5-checks.json).

| Cover | Deck | Topic | Caption hook |
|---|---|---|---|
| <img src="decks/c5-nwc-growth/c5-nwc-growth-01.jpg" width="140" alt="Drawn cover: a banker in a factory looks up at a board, revenue 1,000 this year and 1,100 next year, NWC 15% of sales, t"> | [`c5-nwc-growth`](decks/c5-nwc-growth/) | **Working capital**: NWC as % of sales: subtract the change, not the level | Sales go up $100M next year. How much cash does working capital eat? Not $165M. $15M. |
| <img src="decks/c5-dtl-terminal/c5-dtl-terminal-01.jpg" width="140" alt="Drawn cover: a banker in a vault looks up at a board of free cash flow, NOPAT 150, D&A, capex and NWC -30, deferred tax "> | [`c5-dtl-terminal`](decks/c5-dtl-terminal/) | **Deferred tax**: deferred tax add-back in the forecast, full tax in the terminal year | Your DCF adds back deferred tax every year. Should the terminal value get it too? No, and here's the $143M reason. |
| <img src="decks/c5-sbc-comps/c5-sbc-comps-01.jpg" width="140" alt="Drawn cover: a banker in a deal room looks up at a board, same business, EV $1,300M, A pays staff in cash 13.0x, B pays "> | [`c5-sbc-comps`](decks/c5-sbc-comps/) | **Stock comp**: stock comp and adjusted EBITDA make a comp look cheaper | Two companies, same business, same price. One pays staff in stock and looks 3 turns cheaper. Is it? |
| <img src="decks/c5-payout-growth/c5-payout-growth-01.jpg" width="140" alt="Drawn cover: a banker on a trading floor shrugs at a board, pay out 50% or 100%?, EPS next year $4.00, cost of equity 10"> | [`c5-payout-growth`](decks/c5-payout-growth/) | **Dividends**: a bigger payout vs growth: ROE against the cost of equity | A company doubles its dividend. Is the stock worth more? Only if its ROE is below its cost of equity. |

## Using a deck (for Backup Creator)

1. Pick a deck whose topic has not been posted since this index was written: search the `posts.json` captions for its topic before using it.
2. Copy its slides into the folder `build/schedule.py` reads: `mkdir -p build/out/<slug> && cp docs/carousels-bank/decks/<slug>/<slug>-0*.jpg build/out/<slug>/`.
3. Copy the caption to `build/captions/<key>.clean.txt`, where the key is the slug's first two parts (`c1-negative-ev` becomes `c1-negative`).
4. `python3 build/schedule.py <slug> <scheduled_utc>` (08:00 ET is 13:00 UTC while Eastern is UTC-5), then set the entry's `series` if it is not Technical of the Day (C2 Recruiting Playbook, C4 Wrong vs Right).
5. `alt.txt` holds the cover's alt text; `publish.py` does not send alt text, so it is for adding by hand in the app.
6. Run `python3 build/bank_index.py` again: a used deck is reported as already in `posts.json`, so move its folder out of `decks/` (or delete it) and regenerate this page.
