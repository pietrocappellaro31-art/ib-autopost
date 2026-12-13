# $12M for a year of insurance: is this month's expense $12M, or $1M?

- Slug for the daily run: sb-pov-prepaid
- Kind: format trial, pov-interview (slot D, 15:30 ET, a Trial Reel)
- Format: #1 "POV: the interview room", 11 to 13 Dec 2026. Written for day 3 (13 Dec); if that day is already built,
  it stays here as a spare for the day-91 remix (format 30) should POV be one of the two best.
- Family: accounting, prepaid expenses (accruals)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: 109 spoken words in 7 lines, about 43 s at our narrator's pace plus the 0.8 s silence after the question
- Suggested set: the POV interview room of days 1 and 2 (she asks to camera, your notepad in the close shots)

## Hook (frame 0)

Spoken (the interviewer, to camera): "You pay twelve million today for a year of insurance. Is this month's expense
twelve million, or one?"

On screen: `Insurance: $12M` / `1 year` / `Expense: $12M or $1M?`

Why this hook: the two-amount choice, the house's strongest shape (perpetuity 18.4 s average watch, NOL 21.4 s), asked
straight to you, which is the format's point. 18 spoken words. Then 0.8 s of silence (day 2's value).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You pay twelve million today for a year of insurance. Is this month's expense twelve million, or one? | Insurance: $12M / 1 year / Expense: $12M or $1M? | She faces you across the desk and slides a policy sheet over, "12 MONTHS" stamped on it; hold 0.8 s of silence |
| 2 | Most candidates say twelve million: the cash is gone. Here's the answer that wins. | $12M (struck) | Your hand writes "$12M" on the notepad; a red line strikes it |
| 3 | Step one: cash goes down twelve million today. That part is true. | Step 1: Cash -$12M | Notepad close: a cash jar drains, "-$12M" inked beside it |
| 4 | Step two: you haven't used the cover yet, so the twelve million becomes an asset. Prepaid insurance. | Step 2: Prepaid asset +$12M | The policy sheet slides onto a balance-sheet board under ASSETS, labelled PREPAID INSURANCE $12M |
| 5 | Step three: each month you use one twelfth. One million moves from the asset to expense. | Step 3: $12M / 12 = $1M a month | A 12-box calendar strip; box 1 tears off and drops onto the income statement as EXPENSE $1M; the asset reads $11M |
| 6 | So profit falls one million a month, not twelve million today. | $1M a month | Boxes 2 and 3 tear off in quick beats; she nods and leans in |
| 7 | Your turn: after three months, how much prepaid is left? Comment below, and follow for a new interview question every day. | 3 months? | She taps the strip at month 3; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: after 3 months, $12M - 3 x $1M = $9M of prepaid insurance left.
- Bonus comment: after 8 months? ($4M.)

## Caption

```text
POV: your interviewer asks, "You pay $12M today for a year of insurance. Is this month's expense $12M, or $1M?"

Most candidates say $12M, because the cash is gone. Not quite.

1. Cash goes down $12M today. True.

2. But on day one you haven't used a single day of the cover you bought, so the $12M sits on the balance sheet as an asset called prepaid insurance.

3. Each month you use 1/12 of it, and $1M moves from that asset to the income statement as an expense.

Profit falls $1M a month. Not $12M on day one. The expense follows the cover you actually use, while the cash left on day one.

(Our example: an invented company, a 12-month policy paid upfront. CFI: prepaid expenses are "initially recorded as assets" and "expensed when those benefits are realized.")

Would you have said $12M? And your turn: after 3 months, how much prepaid is left?

Send this to a friend who still thinks expenses are whatever cash went out.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: after 8 months, how much prepaid insurance is still on the balance sheet?

## Sources (opened 13 Dec 2026)

- CFI, "Prepaid Expenses": prepaid expenses are "initially recorded as assets" and "expensed when those benefits are
  realized"; its insurance example pays $24,000 upfront for a 12-month policy and expenses $2,000 a month.
  https://corporatefinanceinstitute.com/resources/knowledge/accounting/prepaid-expenses
- The $12M policy and the company are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pov-prepaid.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "You paid twelve million for a year of insurance. Is profit down twelve
million, or only one?" 61.6 OK (weakest: length); the chosen two-amount form keeps the house shape and the "you".
