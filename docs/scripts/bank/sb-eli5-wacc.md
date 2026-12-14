# Mom lends at 5%, friends want 15%: WACC, like you're 5, then like a VP

- Slug for the daily run: sb-eli5-wacc
- Kind: format trial, eli5-then-vp (slot D, 15:30 ET, a Trial Reel)
- Format: #14 "Explain like I'm 5, then like a VP", 19 to 21 Jan 2027. Suggested: day 3 (21 Jan).
- Family: DCF, cost of capital (WACC: weights, after-tax cost of debt)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (90 to 120 words)
- Suggested set: Look 1 crayon: a lemonade stand with a $100 jar filled by Mom (40) and friends (60); look 2 boardroom: a pie chart 40/60 and a tax shield that trims the 5% bar
- Neighbours: The 10 Nov WACC Reel (8% debt, 60/40, 8.4%) is 72 days before 21 Jan, past the 60-day rule; this one is told differently (the kid version first, then the tax step as the VP's turn) with other numbers. sb-unlever-beta (cost of equity) is a bank cousin.

## Hook (frame 0)

Spoken: "Mom lends at five percent, friends want fifteen. What does your lemonade stand's money cost?"

On screen: `Mom: 5%` / `Friends: 15%` / `Your cost?`

Why this hook: two numbers and a question a kid could answer; 73.0 STRONG, the top of the first draft.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Mom lends at five percent, friends want fifteen. What does your lemonade stand's money cost? | Mom: 5% / Friends: 15% / Your cost? | Crayon: a lemonade stand with an empty jar marked $100 |
| 2 | Like you're five. Forty dollars from Mom, sixty from friends. | LIKE YOU'RE 5 / Mom $40 + friends $60 | Mom drops in 40 coins, friends drop in 60 |
| 3 | Friends get paid last, so they want more. Blend it: two plus nine, eleven percent. | 40% x 5% + 60% x 15% = 11% | Two small piles, 2 and 9, slide together into 11 |
| 4 | Now like a VP. That's WACC, weighted by market values. | LIKE A VP / WACC | Boardroom: the jar becomes a 40/60 pie chart |
| 5 | But interest is tax deductible. At a twenty five percent tax rate, five percent debt really costs three point seven five. | 5% x (1 - 25%) = 3.75% | A tax scissor trims the 5% bar to 3.75% |
| 6 | So forty percent times three point seven five, plus sixty times fifteen: ten and a half percent. | 1.5% + 9% = 10.5% | The two bars stack to 10.5%, which stamps on the pie |
| 7 | Flip it: sixty percent debt, forty equity, same costs. What's WACC? Comment, and follow for a new interview question every day. | 60/40? | The pie flips to 60/40, the answer box empty; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 60% debt at 3.75% and 40% equity at 15%: 2.25% + 6% = 8.25% (if the costs didn't move, which they would: more debt makes both lenders and shareholders ask for more). Not answered on screen.
- Bonus comment: back to 40/60, but the tax rate is 40%. WACC? (5% x 60% = 3%; 40% x 3% + 60% x 15% = 1.2% + 9% = 10.2%.)

## Caption

```text
Explain like I'm 5, then like a VP: Mom lends your lemonade stand money at 5%, and your friends want 15%. What does your money cost?

Like you're 5: $40 from Mom, $60 from friends. Friends get paid last, so they want more. Blend it: 40% x 5% + 60% x 15% = 2% + 9% = 11%.

Like a VP: that's WACC, the weighted average cost of capital, with weights at market value. The turn is tax. Interest is tax deductible, so at a 25% tax rate the 5% debt really costs 5% x 0.75 = 3.75%, the way Wall Street Prep's guide works the after-tax cost of debt.

40% x 3.75% + 60% x 15% = 1.5% + 9% = 10.5%.

Your turn: 60% debt and 40% equity, same costs. What's WACC? (In real life the costs would move too, and that's a good follow-up to bring up.)

(5%, 15%, 25% and the 40/60 split are our example.)

Send this to a friend who's got a DCF question coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: back to 40% debt and 60% equity, but the tax rate is 40%. What's WACC now?

## Sources (opened 14 Dec 2026)

- Wall Street Prep, WACC: WACC blends the cost of debt and the cost of equity weighted by each one's share of total capital, at market value; the cost of debt is taken after tax because interest is tax deductible (their example: 10% x (1 - 25%) = 7.5%); equity costs more because lenders get fixed payments and are paid first. https://wallstreetprep.com/knowledge/wacc
- 5%, 15%, 25% and the 40/60 split are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-eli5-wacc.py`
