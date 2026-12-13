# Two buyouts both double the money, in 3 years and in 6: same return?

- Slug for the daily run: sb-irr-moic
- Kind: main, "Superday in 40s" (slot A or B)
- Family: LBO / private equity returns, MOIC vs IRR
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 115 spoken words in 7 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: factory (two identical factories on two conveyor clocks running at different speeds)

## Hook (frame 0)

Spoken: "Two buyouts both double your money. Three years, or six. Same return? Not even close."

On screen: `Both 2x` / `3 years vs 6 years` / `Same return?`

Why this hook: two numbers and a yes or no in 15 words, with a stake ("not even close") that makes the viewer wait for
the size of the gap. Different from the 19 Nov debt paydown Reel (which used one 5-year IRR as a side note): this one
is about time itself.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Two buyouts both double your money. Three years, or six. Same return? Not even close. | Both 2x / 3 years vs 6 years / Same return? | Two identical factories side by side, each with a big wall clock; a $100M bag goes into each and comes back as $200M, one fast, one slow |
| 2 | Most people say same multiple, same return. Wrong. Or they halve the yearly return for six years. Also wrong. | Same? (struck) / Half? (struck) | "Same" stamped and struck; then "/ 2" chalked and struck |
| 3 | MOIC counts the money. IRR counts the time too. | MOIC: money / IRR: money and time | Two gauges on the wall: MOIC (a scale) and IRR (a scale with a clock face) |
| 4 | Doubling in three years: one point two six, three times over, makes two. Twenty six percent a year. | 1.26 x 1.26 x 1.26 = 2 / 26% a year | The fast factory's bag grows in three visible steps, each step x1.26 |
| 5 | Doubling in six years: about twelve point two percent a year. Not thirteen, because it compounds. | 1.122 ^ 6 = about 2 / 12.2% a year | The slow factory's bag grows in six smaller steps; "13%" chalked and struck |
| 6 | Same two times. Twenty six percent a year against twelve. Time is part of the return. | 2x and 2x / 26% vs 12.2% | Both gauges: MOIC level at 2x on both; IRR 26% vs 12.2% (the payoff circled) |
| 7 | Your turn: three times in five years. What's the yearly return? Comment below, and follow for a new interview question every day. | 3x in 5 years? | A third clock appears, marked 5 YEARS, 3x; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 3x in 5 years: 3^(1/5) - 1 = 24.6% a year.
- Bonus comment: at 15% a year, how long does doubling take? (ln 2 / ln 1.15 = 4.96, about 5 years.)

## Caption

```text
Superday in 40s #N: Two buyouts both double your money. One takes 3 years, one takes 6. Same return?

Not even close.

Most people say same multiple, same return. Others halve the yearly return for the 6-year deal. Both wrong.

MOIC (the multiple) counts the money. IRR (the yearly return) counts the time too.

2x in 3 years: 1.26 x 1.26 x 1.26 = 2, so about 26% a year.
2x in 6 years: about 12.2% a year. Not 13%, because each year's gain earns a return of its own.

Same 2x, but 26% a year against 12.2%. Time is part of the return, and you'll want both numbers ready when a private equity interviewer asks about a deal.

(Our example: one cash flow in, one out, no fees or dividends in between. CFI: IRR accounts for the time value of money and the timing of cash flows; MOIC compares proceeds to invested capital.)

Your turn: 3x in 5 years. What's the yearly return? Tell me below.

Send this to a friend recruiting for private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#privateequity #investmentbanking #ibinterview #finance
```

## Bonus comment

Bonus: at 15% a year, roughly how many years does it take to double your money?

## Sources (opened 13 Dec 2026)

- CFI, "MOIC (Multiple on Invested Capital)": IRR accounts for the time value of money and the timing of cash flows and
  is annualised; MOIC compares realised proceeds with invested capital and does not weigh when they arrive (CFI's own
  words not quoted: the page paraphrases, so the caption paraphrases too).
  https://corporatefinanceinstitute.com/resources/wealth-management/moic-private-equity
- The two deals are our example; IRR with one cash flow in and one out is (multiple)^(1/years) - 1 (check file).

## Numbers check

`python3 docs/scripts/bank/checks/sb-irr-moic.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 73.0 STRONG (weakest: length); first draft "Two buyouts both double
your money. One takes three years, one takes six. Same return?" 53.0 OK.
