# The Fed raises rates a quarter point: how much value does your DCF lose?

- Slug for the daily run: sb-hl-fed-hike
- Kind: format trial, headline-reaction (slot D, 15:30 ET, a Trial Reel)
- Format: #19 "Headline reaction", 3 to 5 Feb 2027. Suggested: day 1 (3 Feb).
- Family: DCF, discount rate and rates (a growing perpetuity at 9% and 9.25%)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (85 to 120 words)
- Suggested set: a drawn phone screen with the headline paraphrased (never a copied news headline), source line "federalreserve.gov, 9 Dec 2026"; then a valuation dial and a fraction (cash flow over rate minus growth) whose bottom grows as the rate ticks up
- Freshness: the headline is the FOMC decision of 9 Dec 2026, about 8 weeks old on 3 Feb. The FOMC meets again before then (late January 2027). Before rendering, the daily run opens federalreserve.gov: if a newer decision exists, swap the headline (lines 1 and 2, the caption's first lines) and the size of the move, and rerun the check with the new step (the worked example stays; the arithmetic is in the check). If the Fed held, the angle becomes "rates unchanged: why does your DCF still care?" and this script waits for the next move.
- Neighbours: the 10 Nov WACC Reel and sb-growth-sensitivity (growth 2% to 3%) are cousins: this one moves the rate, not the growth, and starts from the news.

## Hook (frame 0)

Spoken: "The Fed raised rates a quarter point. Your DCF just lost value. How much?"

On screen: `Fed: +0.25 points` / `Your DCF: -?%`

Why this hook: a real headline plus a stake for the viewer ("your DCF lost value") and a number to wait for. Hookscore 61.1 OK (14 Dec), the best of four tried; 14 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | The Fed raised rates a quarter point. Your DCF just lost value. How much? | Fed: +0.25 points / Your DCF: -?% | A phone buzzes with the paraphrased headline; a valuation dial beside it twitches down |
| 2 | On December ninth, the Fed lifted its range to four to four and a quarter percent. | 9 Dec 2026: 4% to 4.25% / Vote 12-0 | The phone screen fills the frame: "Fed raises its rate range to 4% to 4.25%" (paraphrased), source line federalreserve.gov |
| 3 | A DCF discounts future cash, and when rates rise, the discount rate usually does too. | Safe rate up = discount rate up | A conveyor brings coins from the future; a toll gate labelled "discount rate" lifts its price |
| 4 | Say ten million next year, growing two percent forever, at nine percent. | $10M, +2% a year, at 9% | A factory prints a $10M note with a small +2% arrow; the rate dial sits on 9% |
| 5 | Ten over seven percent: about one hundred forty three million. | 10 / (9% - 2%) = $142.9M | The fraction builds; the dial reads $142.9M |
| 6 | Add the quarter point. Ten over seven and a quarter: about one hundred thirty eight. | 10 / (9.25% - 2%) = $137.9M | The rate dial clicks to 9.25%; the bottom of the fraction grows; the value slides to $137.9M |
| 7 | About three and a half percent gone. And the faster the growth, the bigger the hit. | -3.4% / Faster growth = bigger hit | A red -3.4% stamp; a second, faster-growing factory loses a bigger slice |
| 8 | So what does a hike do to an LBO? Comment, and follow for a new interview question every day. | Rate hike + LBO = ? | A buyout vault with a floating-rate loan tag; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: what does a hike do to an LBO? (Floating-rate loans cost more interest, so less cash repays debt, and the fund can pay less for the same return; for the replies.)
- Bonus comment: same company, but growing 5% a year. How much does the quarter point take off now? (10 / 4% = $250M; 10 / 4.25% = about $235.3M; about 5.9% less.)

## Caption

```text
Headline: the Fed raised its rate range a quarter point, to 4% to 4.25% (9 Dec 2026, a 12-0 vote). Your interviewer asks what that does to a DCF.

A DCF pulls future cash back to today at a discount rate, and when safe rates rise, that rate usually rises with them.

Our example: $10M of cash next year, growing 2% a year forever.
At 9%: 10 / (9% - 2%) = about $142.9M.
At 9.25%: 10 / (9.25% - 2%) = about $137.9M.
A quarter point. About 3.4% of your value, gone. Sounds small? On a $5B company that's roughly $170M you just lost on paper, and it gets worse the faster the company grows: at 5% growth it's about 5.9%.

(We assume the whole quarter point lands on the discount rate. In real life a company's cost of capital doesn't always move one for one with the Fed.)

So what does a hike do to an LBO?

Source: Federal Reserve press release, 9 Dec 2026.

Send this to a friend who still thinks rate news doesn't touch valuation.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #dcf #ibinterview #finance
```

## Bonus comment

Bonus: same company, but growing 5% a year. How much value does the quarter point take off now?

## Sources (opened 14 Dec 2026)

- Federal Reserve, FOMC statement, 9 Dec 2026: "The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 4 to 4-1/4 percent."; voting 12-0. https://federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
- Builder (10 Dec 2026) reports it as the Fed's second hike of 2026, the first being in September; not used on screen or in the caption (not the Fed's own page).
- The DCF arithmetic is a textbook growing perpetuity (value = next year's cash / (rate - growth)), worked in the check. "Usually rises too" and the caption's caveat are our framing, said as an assumption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-hl-fed-hike.py`
