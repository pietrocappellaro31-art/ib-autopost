# Margin from 20% to 25%: is the company worth only 5% more?

- Slug for the daily run: sb-pov-margin
- Kind: format trial, pov-interview (slot D, 15:30 ET, a Trial Reel)
- Format: #1 "POV: the interview room", 11 to 13 Dec 2026. A spare for day 3 (13 Dec), else for the day-91 remix
  (format 30) should POV be one of the two best.
- Family: valuation, margins and multiples
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (85 to 115 words; about 42 s plus the 0.8 s silence)
- Suggested set: the POV interview room

## Hook (frame 0)

Spoken (the interviewer, to camera): "Your margin goes from twenty to twenty five percent. Is the company worth only
five percent more?"

On screen: `Margin: 20% to 25%` / `Worth 5% more?`

Why this hook: the wrong answer is sitting in the question (5 points looks like 5%), so the viewer commits before the
silence ends. Percent against percentage-of-profit is a trap interviewers like, and the answer (25%) is a surprise.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your margin goes from twenty to twenty five percent. Is the company worth only five percent more? | Margin: 20% to 25% / Worth 5% more? | She turns a small dial on the desk from 20% to 25%; hold 0.8 s of silence |
| 2 | Most say five percent. Here's the answer that wins, with sales of a hundred million and ten times EBITDA. | 5% (struck) / Sales $100M, 10x EBITDA | Your hand writes "5%"; a red line strikes it; she writes the two givens on a card |
| 3 | Step one: EBITDA. Twenty percent of a hundred million is twenty million. Now it's twenty five. | Step 1: EBITDA $20M to $25M | Notepad close: a bar of $20M grows to $25M as it is said |
| 4 | Step two: at ten times, two hundred million becomes two hundred fifty. | Step 2: 10 x $25M = $250M | A tower of ten blocks of $25M stacks up beside the old tower of $200M |
| 5 | Step three: fifty million more on two hundred. That's twenty five percent, not five. | Step 3: $50M / $200M = 25% | "$50M / $200M" written, "25%" circled in green |
| 6 | Five points of margin is a quarter more profit, and the multiple values all of it. | +5 points = +25% profit | The extra $5M slice on the bar glows; she taps it |
| 7 | Your turn: margin goes to thirty percent. How much more? Comment below, and follow for a new interview question every day. | Margin 30%? | She turns the dial to 30%; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: margin 30%: EBITDA $30M, value $300M, +$100M on $200M = +50%.
- Bonus comment: same move (20% to 25%) at 8x EBITDA: value $160M to $200M, +$40M, still +25%.

## Caption

```text
POV: your interviewer asks, "Your margin goes from 20% to 25%. Is the company worth only 5% more?"

Most people say 5%. It's 25%.

Here's the answer that wins, with sales of $100M and a value of 10x EBITDA.

1. EBITDA: 20% of $100M is $20M. At 25% it's $25M.

2. At 10x, the company goes from $200M to $250M.

3. That's $50M more on $200M: +25%.

Five points of margin sounds small, but on a 20% margin it's a quarter more profit, and the multiple values every dollar of it.

(Our example: an invented company, sales flat at $100M, the multiple held at 10x. CFI: enterprise value multiples "reflect the value of the whole business" and "usually use operating metrics before interest expense," such as EBITDA.)

Your turn: margin goes to 30%. How much more is it worth?

Send this to a friend who thinks 5 points means 5%.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: same move, 20% to 25%, but the company trades at 8x EBITDA. How much more is it worth, in dollars and in percent?

## Sources (opened 13 Dec 2026)

- CFI, "Price Multiples": enterprise value multiples "reflect the value of the whole business, independent of capital
  structure" and "usually use operating metrics before interest expense" such as EBITDA.
  https://corporatefinanceinstitute.com/resources/valuation/price-multiples
- The company, the sales, the margins and the 10x are our example; the multiple is held constant.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pov-margin.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Margin up five points, twenty to twenty five percent. Is the company worth
only five percent more?" 53.8 OK; "Margin goes from twenty to twenty five percent. Is the company worth five percent
more?" 41.2 (no stake word). Chosen: "your" plus "only", 17 spoken words.
