# A, B or C? $10M each: which one cuts net income but costs no cash?

- Slug for the daily run: sb-abc-net-income
- Kind: format trial, abc-quiz (slot D, 15:30 ET, a Trial Reel)
- Format: #24 "A, B or C?", 18 to 20 Feb 2027. Suggested: day 3 (20 Feb).
- Family: accounting (income statement vs cash: capex, depreciation, debt repayment)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (60 to 95 words), plus a silent 3-second think beat after line 5
- Suggested set: three option cards (A: a machine on a forklift, B: the same machine with a wear gauge ticking down, C: a loan document being torn up), each with two small meters on it, NET INCOME and CASH; on the reveal only B's net income meter drops while its cash meter stays still; A and C show the reverse
- Neighbours: the 27 Nov depreciation Reel (85 days before 20 Feb), the 16 Nov loan-through-the-statements Reel and the 20 Nov capitalise-vs-expense Reel are cousins; sb-rf-technical (9 Feb) uses depreciation as its example, so if both run, they are 11 days apart with different questions.

## Hook (frame 0)

Spoken: "Ten million each. Which one cuts your net income but costs no cash? A, B or C?"

On screen: `$10M each` / `Net income down, cash untouched?` / `A, B or C`

Why this hook: one clean accounting trap, the number up front, and the three letters. Hookscore 65.2 OK (14 Dec), up from 34.1 for the first version (no number, no "your"); 16 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Ten million each. Which one cuts your net income but costs no cash? A, B or C? | $10M each / Net income down, cash untouched? / A, B or C | Three cards flip up, each with a NET INCOME and a CASH meter |
| 2 | A: buying a ten million dollar machine. | A: buy a $10M machine | Card A: a machine rolls off a forklift |
| 3 | B: ten million of depreciation. | B: $10M of depreciation | Card B: the same machine's wear gauge ticks down |
| 4 | C: repaying ten million of debt. | C: repay $10M of debt | Card C: a loan document tears in half |
| 5 | Comment your letter now. | Comment A, B or C (3 s) | All three cards up; a 3-second bar drains in silence (ticks only) |
| 6 | It's B. Depreciation is an expense, but the cash left when the machine was bought. | B: net income down, cash 0 | B lights up; its net income meter drops, its cash meter stays still |
| 7 | A and C move cash, but neither touches net income. The machine sits on the balance sheet, and repaying principal isn't an expense. | A, C: cash down, net income 0 | A and C: the cash meters drop, the net income meters don't move; the machine slides onto a balance sheet shelf |
| 8 | Got it? Follow for a new interview question every day. | Got it? | follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: comment your letter (asked in line 5, answered in line 6).
- Bonus comment: add a 25% tax rate. What does B's $10M of depreciation do to cash now? (Cash goes up $2.5M: the expense cuts taxable income by $10M, so tax falls by $2.5M.)

## Caption

```text
A, B or C? $10M each. Which one cuts net income but takes no cash out?

A: buying a $10M machine.
B: $10M of depreciation.
C: repaying $10M of debt.

Answer: B. Depreciation is an expense, so it lowers net income, but the cash already left on the day the machine was bought.

A and C are the mirror image. They both drain $10M of cash and don't touch net income at all: the machine goes on the balance sheet as an asset, and paying back principal isn't an expense (only the interest is).

That's before tax. Add tax and depreciation actually saves you cash, which is the bonus question in the comments.

Which letter did you pick?

Send this to a friend who still thinks profit and cash are the same thing.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: add a 25% tax rate. What does B's $10M of depreciation do to cash now?

## Sources (opened 14 Dec 2026)

- None needed beyond the accounting worked in the check: capex is capitalised (an asset, then depreciated), principal repayment is a financing cash flow and not an expense, depreciation is a non-cash expense. The same rules were sourced for the 16 Nov (loan through the statements), 20 Nov (capitalise vs expense) and 27 Nov (depreciation) Reels.

## Numbers check

`python3 docs/scripts/bank/checks/sb-abc-net-income.py`
