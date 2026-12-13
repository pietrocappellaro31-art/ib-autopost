# Exit at 15x EBITDA: growth forever of 2%, or almost 6%?

- Slug for the daily run: sb-exit-growth
- Kind: main, "Superday in 40s" (slot A or B)
- Family: DCF, terminal value (the growth an exit multiple implies)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 118 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (a five-year corridor of doors, the last one opening onto an endless hallway labelled FOREVER)
- Near neighbour: the 13 Nov terminal value Reel (what terminal value is, and its share of a DCF; 31 days before this
  run). This is a different interview question, the cross-check of an exit multiple, so it is kept; the daily run should
  not post it before 12 Jan 2027 if it reads the 60-day rule as the whole terminal value family.

## Hook (frame 0)

Spoken: "Fifteen times EBITDA at exit. You just assumed growth forever, but how much? Two percent, or almost six?"

On screen: `Exit at 15x EBITDA` / `Growth forever: 2% or 6%?`

Why this hook: a hidden assumption plus a two-amount choice; 18 words (the limit). hookscore 55.8 OK (weakest: length; 61.6 with "or six",
but the answer is 5.8%, so "almost six" stays); the shorter "Your exit at fifteen times assumes growth forever. Two percent, or almost six?" scored 52.0 (no stake word).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Fifteen times EBITDA at exit. You just assumed growth forever, but how much? Two percent, or almost six? | Exit at 15x EBITDA / Growth forever: 2% or 6%? | A banker walks a corridor of five doors; at door five a 15x sign; beyond it an endless hallway marked FOREVER |
| 2 | Most people say neither. A multiple has no growth rate typed in. | No growth typed in? (struck) | The banker taps a spreadsheet cell: blank; the tag is struck |
| 3 | But any price is cash flow over discount rate minus growth. So growth hides inside. | Price = cash flow / (rate - growth) | The formula chalks itself on the vault wall; "growth" glows inside the 15x sign |
| 4 | Say year five: a hundred million of EBITDA, sixty of free cash flow, and a ten percent discount rate. | EBITDA $100M / FCF $60M / Rate 10% | Three tags drop at door five |
| 5 | Fifteen times is one point five billion. Work the formula backwards: about five point eight percent growth, forever. | $1.5B / implied growth 5.8% | The 15x sign turns into $1.5B; a dial in the FOREVER hallway spins to 5.8% (the payoff circled) |
| 6 | At ten times it's about three point eight. If the growth looks silly, so does the multiple. | 10x: 3.8% | The sign flips to 10x, the dial settles at 3.8% |
| 7 | Your turn: what growth does twenty times assume? Comment below, and follow for a new interview question every day. | 20x: growth? | The sign reads 20x, the dial blank; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: TV $2.0B; g = (2,000 x 10% - 60) / (2,000 + 60) = about 6.8%.
- Bonus comment: what exit multiple matches 2% growth forever? (TV = 60 x 1.02 / (10% - 2%) = $765M, about 7.7x.)

## Caption

```text
Superday in 40s #N: you exit at 15x EBITDA. You just assumed growth forever. 2%, or almost 6%?

An exit multiple feels safe because you never typed a growth rate into the model, and you'd think that means you didn't assume one. You did.

A perpetuity is worth cash flow x (1 + g) / (r - g). Run it backwards and the growth an exit multiple implies is:

g = (TV x r - FCF) / (TV + FCF)

Year 5 here: $100M of EBITDA, $60M of free cash flow, a 10% discount rate.

15x: TV $1.5B, g = (150 - 60) / 1,560 = about 5.8% a year, forever.
10x: TV $1.0B, g = (100 - 60) / 1,060 = about 3.8%.

So put the implied growth next to your exit multiple, the way bankers do when they sanity-check a DCF, and ask yourself whether you'd really bet on a company growing almost 6% a year for the rest of time. If one looks silly, so does the other.

We made the company up.

Your turn: what growth does 20x assume?

Send this to a friend who just hardcoded an exit multiple.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #dcf #ibinterview #finance
```

## Bonus comment

Bonus: what exit multiple would match 2% growth forever, with the same $60M of cash flow and a 10% rate?

(Worked: TV = 60 x 1.02 / (0.10 - 0.02) = $765M; $765M / $100M = about 7.7x EBITDA.)

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "Terminal Growth Rate": Implied Terminal Growth Rate = [Discount Rate - (Final Year Free Cash Flow /
  Terminal Value)] / [1 + (Final Year Free Cash Flow / Terminal Value)] (the same as (TV x r - FCF) / (TV + FCF)); it is
  common practice to show the implied growth rate and implied multiple side by side as a "sanity check".
  https://wallstreetprep.com/knowledge/terminal-growth-rate
- Our numbers ($100M, $60M, 10%, 10x, 15x, 20x) are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-exit-growth.py`
