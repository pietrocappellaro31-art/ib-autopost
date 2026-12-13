# 3 cash flow statement mistakes that sink candidates (number 1 sounds right)

- Slug for the daily run: sb-3m-cash-flow
- Kind: format trial, three-mistakes (slot D, 15:30 ET, a Trial Reel)
- Format: #6 "3 mistakes that sink candidates", 26 to 28 Dec 2026. Suggested: day 2 (27 Dec).
- Family: accounting, cash flow from operations and free cash flow
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 46 s)
- Suggested set: countdown 3, 2, 1; one cash flow statement on a board that fills line by line (net income 30, + D&A
  10, - receivables 5, = CFO 35, - capex 20, = FCF 15), each mistake shown as a wrong entry struck in red

## Hook (frame 0)

Spoken: "Three cash flow mistakes that sink candidates. Number one sounds right, and it isn't."

On screen: `3 cash flow mistakes` / `#1 sounds right`

Why this hook: a countdown with a teaser for the last one, 14 words; the numbers arrive in line 2 as one small company
the viewer can follow all the way down the statement.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three cash flow mistakes that sink candidates. Number one sounds right, and it isn't. | 3 cash flow mistakes / #1 sounds right | A huge 3 slams down beside a blank cash flow statement |
| 2 | Our company: net income thirty million, depreciation ten, receivables up five, capex twenty. | NI $30M / D&A $10M / Receivables +$5M / Capex $20M | Four tiles drop onto the desk as they are said |
| 3 | Number three: forgetting to add back depreciation. It's not a cash cost. Cash from operations isn't twenty five. | #3 No D&A add-back / Not $25M | The 3; a candidate writes 30 - 5 = 25 (red X); the D&A tile slides in: + $10M |
| 4 | Number two: the wrong sign. Receivables up five means customers owe you more. That's cash you don't have. Minus five, not plus. | #2 Wrong sign / Receivables up = cash down | The 2; "+5" flips to "-5"; an IOU slip from a customer goes into a drawer, not the cash jar |
| 5 | So cash from operations is thirty plus ten minus five. Thirty five million. | CFO = 30 + 10 - 5 = $35M | The statement totals: $35M in a box |
| 6 | Number one, the worst: calling that the cash the company keeps. Capex comes next. Thirty five minus twenty: free cash flow is fifteen. | #1 CFO is not the cash you keep / 35 - 20 = FCF $15M | The 1, biggest of all; a machine rolls in and takes $20M from the $35M box; $15M left, FREE CASH FLOW |
| 7 | Which one have you made? Comment below, and follow for a new interview question every day. | Which one have you made? | The three numerals line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which mistake they've made.
- Bonus comment: receivables FALL by $5M instead. What's free cash flow? (30 + 10 + 5 - 20 = $25M.)

## Caption

```text
3 mistakes that sink candidates on the cash flow statement. Number 1 sounds right.

Our company: net income $30M, depreciation $10M, receivables up $5M, capex $20M.

3. Forgetting to add back depreciation. It's an expense, but no cash left the building for it this year. Cash from operations isn't $25M.

2. The wrong sign on working capital. Receivables up $5M means customers owe you $5M more. That's cash you haven't got. Minus $5M, not plus.

So cash from operations = $30M + $10M - $5M = $35M.

1. Calling that $35M the cash the company keeps. Capex hasn't been paid yet. $35M - $20M = $15M of free cash flow.

Which one have you made?

(Our example: an invented company. CFI: operating cash flow "begins with net income", "adds back any non-cash items", and "when accounts receivable increases, it also creates a reduction of cash"; "Free Cash Flow = Operating Cash Flow - Capital Expenditures.")

Send this to a friend who's learning the three statements.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: same company, but receivables FALL by $5M instead of rising. What's free cash flow now?

## Sources (opened 13 Dec 2026)

- CFI, "Cash Flow from Operations": operating cash flow "begins with net income", then "adds back any non-cash items"
  (depreciation among them) and "adjusts for changes in net working capital"; "When accounts receivable increases, it
  also creates a reduction of cash"; "Free Cash Flow = Operating Cash Flow - Capital Expenditures."
  https://corporatefinanceinstitute.com/resources/accounting/cash-flow-from-operations
- The company and its numbers are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-3m-cash-flow.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Three cash flow mistakes. Number one costs you the offer, and everyone makes it."
82.3 STRONG, not used: "everyone makes it" can't be shown true. "Three cash flow mistakes that sink candidates. Number
one is the one everyone makes." 58.5 OK (same problem). Chosen: 14 words, no unproven claim.
