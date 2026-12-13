# Speed round: 5 accounting questions, 2 seconds each

- Slug for the daily run: sb-speed-accounting
- Kind: format trial, speed-round (slot D, 15:30 ET, a Trial Reel)
- Format: #3 "Speed round: 5 questions in 30 seconds", 17 to 19 Dec 2026. Suggested: day 1 (17 Dec), the easiest set
  first, so a non-follower scores 4 or 5 and comments it.
- Family: accounting basics (statements, working capital, margin, capex, the balance sheet equation)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (50 to 72 words); about 27 s of voice plus five timer beats of 1.5 s, about 35 s. If
  the render runs long, cut the think beats to 1.2 s, never the questions.
- Suggested set: no characters needed; a big number 1 to 5 per question, a timer bar that drains in 1.5 s, the answer
  flashes in green. Keep the camera moving (a slow push per question).

## Hook (frame 0)

Spoken: "Five accounting questions. Two seconds each. Miss one, you're not ready."

On screen: `5 questions` / `2 seconds each` / `Keep score`

Why this hook: a clear game with a score, the format's point (does fast pacing lift completion and replays?). The
answer to each question comes within 3 seconds, so the payoff never waits.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five accounting questions. Two seconds each. Miss one, you're not ready. | 5 questions / 2 seconds each / Keep score | A big 5 spins in; a score counter 0/5 sits top left |
| 2 | One. Where does debt sit? The balance sheet. | 1. Where does debt sit? / Balance sheet | Number 1 slams in; timer bar drains 1.5 s between the question and the answer; three statement sheets, the balance sheet lifts out |
| 3 | Two. Inventory up twenty million. Cash? Down twenty. | 2. Inventory +$20M. Cash? / -$20M | Number 2; boxes stack on a pallet; timer; a cash jar drains $20M |
| 4 | Three. Sales two hundred, cost of goods one twenty. Gross margin? Forty percent. | 3. Sales $200M, COGS $120M. Gross margin? / 40% | Number 3; a $200M bar with $120M shaded; timer; the $80M left over lights up, 40% |
| 5 | Four. Cash buys a fifty million machine. Net income today? Same. | 4. $50M machine, cash. Net income today? / No change | Number 4; a machine rolls in, the cash jar drops $50M; timer; the income statement stays still, NO CHANGE |
| 6 | Five. Assets five hundred, liabilities three hundred. Equity? Two hundred. | 5. Assets $500M, liabilities $300M. Equity? / $200M | Number 5; a scale with $500M on one side; timer; $300M + $200M balance it |
| 7 | Your score? Comment it, and follow for one every day. | How many? /5 | The score counter blinks ?/5; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment their score out of 5.
- Bonus comment: the $50M machine lasts 10 years, straight line. What does it do to next year's pre-tax income? (-$5M of
  depreciation.)

## Caption

```text
Speed round: 5 accounting questions in 30 seconds. How many did you get?

1. Where does debt sit? The balance sheet.

2. Inventory goes up $20M. Cash? Down $20M, because you paid for stock you haven't sold yet.

3. Sales $200M, cost of goods $120M. Gross margin? 40%. ($80M / $200M)

4. A $50M machine, paid in cash. Net income today? No change. It's an asset now and gets expensed bit by bit as depreciation.

5. Assets $500M, liabilities $300M. Equity? $200M. Assets = liabilities + equity, always.

Comment your score out of 5. Honest ones only.

Send this to a friend who says accounting is the easy part.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: that $50M machine lasts 10 years, straight line. What does it do to next year's pre-tax income?

## Sources (opened 13 Dec 2026)

- CFI, "Cash Flow from Operations": operating cash flow "begins with net income", "adds back any non-cash items" such
  as depreciation, and "adjusts for changes in net working capital" (an inventory build uses cash).
  https://corporatefinanceinstitute.com/resources/accounting/cash-flow-from-operations
- Every amount is our example; questions 3 and 5 are definitions worked in the check.

## Numbers check

`python3 docs/scripts/bank/checks/sb-speed-accounting.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Five accounting questions, two seconds each. Miss one and you're not ready.
Count yours." 78.7 STRONG; shortened to 11 spoken words for the format's 30 seconds.
