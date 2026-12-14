# Glossary sprint: 5 loan words in 20 seconds (revolver, term loan, covenant, spread, covenant-lite)

- Slug for the daily run: sb-gs-loans
- Kind: format trial, glossary-sprint (slot D, 15:30 ET, a Trial Reel)
- Format: #23 "Glossary sprint", 15 to 17 Feb 2027. Suggested: day 3 (17 Feb).
- Family: leveraged finance (loan terms)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (50 to 80 words): the five terms take about 20 s, the whole Reel about 31 s
- Suggested set: type-led as sb-gs-five; one icon per term (a company card swiping in and out, a staircase of repayments, a fence line at "6x" around a debt bar, a base-rate bar with a 3.5% block stacked on top, a tripwire that only lights when a hand reaches for more debt); the 20-second bar and the 1/5 to 5/5 counter
- Neighbours: the 7 Dec covenant Reel (#8, 72 days before 17 Feb) and sb-tier-funding are cousins; here covenant is one line among five. sb-loop-bps covers basis points.

## Hook (frame 0)

Spoken: "Five loan words in twenty seconds. Can you define them first?"

On screen: `5 loan terms` / `20 seconds` / `Beat the voice?`

Why this hook: turns the sprint into a race the viewer can join, with the count and the clock. Hookscore 83.0 STRONG (14 Dec), the best of all 18 hooks tried in this run; 11 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five loan words in twenty seconds. Can you define them first? | 5 loan terms / 20 seconds / Beat the voice? | The 20-second bar appears; the counter reads 0/5 |
| 2 | Revolver: a company credit card. Draw, repay, redraw. | REVOLVER / Draw, repay, redraw | A company card swipes out, back in, out again; 1/5 |
| 3 | Term loan: borrowed once, repaid on a schedule. | TERM LOAN / Borrowed once, repaid on a schedule | A staircase of repayments steps down; 2/5 |
| 4 | Covenant: a promise to the lender, like capping debt at a multiple of EBITDA. | COVENANT / A promise to the lender (e.g. debt < 6x EBITDA) | A fence at 6x around a debt bar; 3/5 |
| 5 | Spread: interest over the base rate. Three fifty means three and a half percent. | SPREAD / Base + 350 bps = base + 3.5% | A 3.5% block lands on top of a base-rate bar; 4/5 |
| 6 | Covenant lite: tests that apply only when the borrower acts. | COVENANT-LITE / Tested only when the borrower acts | A tripwire stays dark until a hand reaches for more debt, then lights; 5/5 |
| 7 | Which one did you miss? Comment, and follow for a new interview question every day. | Which one did you miss? | The five terms stack; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: which one did you miss?
- Bonus comment: base rate 4%, spread 350 basis points, $100M drawn for a year. What's the interest? ($7.5M: 4% + 3.5% = 7.5%.)

## Caption

```text
Glossary sprint: 5 loan words in 20 seconds. Did you beat the voice?

Revolver: a company credit card. Draw it, repay it, draw again.
Term loan: borrowed once, then repaid on a schedule (or in one lump at maturity).
Covenant: a promise the borrower makes to the lender. A classic one caps debt at a multiple of EBITDA, say 6x.
Spread: the interest on top of the base rate. "Base + 350" means 350 basis points, so 3.5% more.
Covenant-lite: the tests only kick in when the borrower does something, like borrowing more or paying a dividend, instead of being checked every quarter whether it acts or not.

Which one did you miss? No shame.

Sources: PitchBook's leveraged loan glossary; Wall Street Prep's guide to debt and leveraged finance.

Send this to a friend who's heading into leveraged finance.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #leveragedfinance #ibinterview #finance
```

## Bonus comment

Bonus: base rate 4%, spread 350 basis points, $100M drawn for a full year. What's the interest bill?

## Sources (opened 14 Dec 2026)

- Wall Street Prep, The Ultimate Guide to Debt and Leveraged Finance: "Revolving credit lines are like a corporate card, allowing companies to draw from it or pay it down"; leveraged loans traditionally carry "maintenance covenants which require regular compliance with various ratios"; covenant-lite loans have "'incurrence' covenants, which require compliance with certain credit ratios only when taking a specified action". https://www.wallstreetprep.com/knowledge/ultimate-guide-to-debt-leveraged-finance/
- PitchBook, Leveraged loan glossary: a term loan is repaid on a scheduled series of payments or in one lump sum at maturity; a covenant is the borrower's assurance to do, or not do, certain things over the life of the credit; maintenance covenants are tested every quarter whether or not the issuer acts, incurrence covenants only when it takes an action such as paying a dividend, making an acquisition or issuing more debt; spread is the amount over the base rate (base+350 is a spread of 350 basis points); covenant-lite loans have bond-like incurrence covenants instead of maintenance covenants. https://pitchbook.com/blog/leveraged-loan-glossary
- The 6x cap is our example of a leverage covenant (the 7 Dec Reel's example loan rule), not a market statistic.

## Numbers check

`python3 docs/scripts/bank/checks/sb-gs-loans.py`
