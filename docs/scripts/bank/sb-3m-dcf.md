# 3 mistakes that sink a DCF answer (number 1 is worth $379M)

- Slug for the daily run: sb-3m-dcf
- Kind: format trial, three-mistakes (slot D, 15:30 ET, a Trial Reel)
- Format: #6 "3 mistakes that sink candidates", 26 to 28 Dec 2026. Suggested: day 1 (26 Dec), the format's own example
  topic ("walking through a DCF").
- Family: DCF (equity bridge, discount rate, discounting the terminal value)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 44 s)
- Suggested set: a countdown 3, 2, 1 in huge numerals; each mistake drawn as a short scene on a DCF timeline (years 1
  to 5 and a terminal block); a red X for the mistake, the fix in green

## Hook (frame 0)

Spoken: "Three mistakes that sink a DCF answer. Number one costs you hundreds of millions."

On screen: `3 DCF mistakes` / `#1 costs $379M`

Why this hook: 82.3 STRONG on hookscore, a countdown that promises the worst one last (the format's test: does a list
countdown keep people to the end?), and the $379M is a number you only understand at the end.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three mistakes that sink a DCF answer. Number one costs you hundreds of millions. | 3 DCF mistakes / #1 costs $379M | A huge 3 slams down onto a DCF timeline; the terminal block at year 5 glows |
| 2 | Number three: stopping at enterprise value. Unlevered cash flows give you EV. Take off debt, add cash, to reach equity. | #3 Stopping at EV / EV - debt + cash = equity | The 3; a candidate's answer stops at an EV box (red X), then a bridge extends: - debt, + cash, EQUITY (green) |
| 3 | Number two: the wrong rate. Unlevered free cash flow is discounted at WACC, not the cost of equity. | #2 Wrong rate / Unlevered FCF at WACC | The 2; a dial marked COST OF EQUITY is struck; the needle moves to WACC |
| 4 | Number one, the worst: adding the terminal value without discounting it. | #1 Undiscounted terminal value | The 1, biggest of all; the terminal block is dragged straight to today without shrinking (red X) |
| 5 | A terminal value of one billion in year five, at ten percent, is worth about six hundred twenty one million today. | TV $1B in year 5 at 10% / $1B / 1.1^5 = $621M | The block slides back along the timeline, shrinking at each year: 909, 826, 751, 683, 621 |
| 6 | Skip that step and you've added three hundred seventy nine million that doesn't exist. | $1,000M - $621M = $379M of nothing | The $379M gap turns into smoke |
| 7 | Which one have you made? Comment below, and follow for a new interview question every day. | Which one have you made? | The three numerals line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which mistake they've made.
- Bonus comment: same $1B terminal value, discounted at 8% instead of 10%. Worth today? ($1,000M / 1.08^5 = about
  $681M.)

## Caption

```text
3 mistakes that sink candidates when they walk through a DCF. Number 1 is worth $379M.

3. Stopping at enterprise value. A DCF of unlevered free cash flow gives you EV. To get to equity value, take off the debt and add the cash.

2. The wrong discount rate. Unlevered free cash flow gets discounted at WACC, not at the cost of equity.

1. Adding the terminal value without discounting it.
A terminal value of $1B sits in year 5. At 10% it's worth $1B / 1.1^5, about $621M today. Leave it undiscounted and you've just invented $379M.

Which one have you made? No judgement. We've all seen number 2.

(Our example: a $1B terminal value in year 5, a 10% rate. CFI: "The discount rate is almost always equal to the company's weighted average cost of capital (WACC)," and you "discount the forecast period ... and the terminal value ... back to the present value.")

Send this to a friend who's building their first DCF.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #dcf #finance
```

## Bonus comment

Bonus: same $1B terminal value in year 5, but discounted at 8%. What's it worth today?

## Sources (opened 13 Dec 2026)

- CFI, "How to Ace a DCF Analysis in Your Investment Banking Interview": "The discount rate is almost always equal to
  the company's weighted average cost of capital (WACC)"; step 3 is to "discount the forecast period (from step 1) and
  the terminal value (from step 2) back to the present value"; equity value comes from "subtracting any debt and adding
  any cash on the balance sheet to the enterprise value."
  https://corporatefinanceinstitute.com/resources/careers/interviews/walk-me-through-a-dcf
- The $1B terminal value and the 10% rate are our example (end-of-year discounting).

## Numbers check

`python3 docs/scripts/bank/checks/sb-3m-dcf.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 82.3 STRONG (weakest: length).
