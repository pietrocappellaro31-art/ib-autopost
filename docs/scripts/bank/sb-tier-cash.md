# Tier list: 5 numbers bankers quote, ranked by how close they are to cash

- Slug for the daily run: sb-tier-cash
- Kind: format trial, tier-list (slot D, 15:30 ET, a Trial Reel)
- Format: #16 "Tier list", 25 to 27 Jan 2027. Suggested: day 2 (26 Jan).
- Family: accounting, profit vs cash (revenue, net income, EBITDA, cash from operations, free cash flow)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (95 to 125 words)
- Suggested set: The tier board again (S, A, B, C), five number tiles from one invented company (revenue $500M, net income $40M, EBITDA $100M, cash from operations $70M, free cash flow $40M); each tile flips to show what it leaves out
- Neighbours: sb-3m-cash-flow (27 Dec) and sb-adjusted-ebitda touch the same family; the 23 Nov profit vs cash Reel is 64 days before. This one ranks five metrics side by side.

## Hook (frame 0)

Spoken: "You think EBITDA is cash? Five numbers, ranked S to C by how close they actually are."

On screen: `EBITDA = cash?` / `5 numbers, S to C`

Why this hook: picks a fight with a common shortcut; 54.4 OK on hookscore (the lowest of the batch: watch its 3-second hold).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You think EBITDA is cash? Five numbers, ranked S to C by how close they actually are. | EBITDA = cash? / 5 numbers, S to C | The empty board; five face-down tiles shuffle |
| 2 | S tier: free cash flow. Cash from operations, minus capex. Forty million here. | S: Free cash flow $40M = $70M - $30M | The FCF tile drops into S; 70 minus 30 types under it |
| 3 | A tier: cash from operations. Real cash, seventy million, but it hasn't paid for capex yet. | A: Cash from operations $70M | The CFO tile drops into A; a factory icon with "capex not paid" |
| 4 | B tier: EBITDA, a hundred million. No capex, no working capital, no tax, no interest. | B: EBITDA $100M | The EBITDA tile drops into B; four small "not counted" stamps fly off it |
| 5 | C tier: net income, forty million. It's full of accruals, like depreciation and sales not yet collected. | C: Net income $40M | The net income tile drops into C; a depreciation chip and an unpaid invoice hang off it |
| 6 | And revenue, five hundred million, is below C. Nothing's been paid yet. | Below C: Revenue $500M | The revenue tile lands under the board, the biggest number and the furthest from cash |
| 7 | Notice net income and free cash flow are both forty here. That's a coincidence, not a rule. | NI $40M = FCF $40M? Coincidence | The two 40s line up side by side, then one wobbles |
| 8 | Would you swap any two? Comment, and follow for a new interview question every day. | Swap two? | The board shakes; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers debate the order (the expected debate is EBITDA vs net income).
- Bonus comment: capex doubles to $60M, nothing else changes. What's free cash flow? ($70M - $60M = $10M.)

## Caption

```text
Tier list: 5 numbers bankers quote, ranked S to C by how close they are to cash. Our invented company:

S: free cash flow, $40M. Cash from operations ($70M) minus capex ($30M).
A: cash from operations, $70M. Real cash, but capex isn't paid for yet.
B: EBITDA, $100M. Wall Street Prep notes it doesn't subtract capex or count changes in working capital, and as EBIT plus D&A it's before interest and tax.
C: net income, $40M. Full of accruals.
Below C: revenue, $500M. Nothing's been paid for yet.

Net income and free cash flow both land on $40M here, and that's a coincidence, not a rule.

Would you swap any two?

(The figures are our example; the tiers are our ranking.)

Send this to a friend who says "EBITDA is basically cash."

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: capex doubles to $60M and nothing else changes. Free cash flow?

## Sources (opened 14 Dec 2026)

- Wall Street Prep, EBITDA vs. Cash Flow from Operations vs. Free Cash Flows: EBITDA "does not subtract capital expenditures" and ignores "changes in working capital"; EBITDA = EBIT + D&A; CFO "tells you exactly how much cash a company generated from operating activities"; free cash flow "subtracts capital expenditures from CFO"; EBITDA "gets you a bit closer to actual cash" than accounting profit (the reason it sits above net income). https://www.wallstreetprep.com/knowledge/ebitda-v-cash-flows-from-operations-vs-free-cash-flows/
- Simplification, said in the caption by "free cash flow = cash from operations minus capex": WSP's own FCFF formula starts from EBIT x (1 - t); the CFO-minus-capex form is the common shortcut.
- All figures are our example; the tiers are our ranking.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tier-cash.py`
