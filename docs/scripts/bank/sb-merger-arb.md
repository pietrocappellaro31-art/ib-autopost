# A $50 cash offer, and the stock only goes to $48. Why not $50?

- Slug for the daily run: sb-merger-arb
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A, the deal spread after an announced cash offer (merger arbitrage)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 120 spoken words in 7 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor (a ticker board that jumps on the news and stops two dollars short)

## Hook (frame 0)

Spoken: "A buyer offers fifty dollars cash. The stock only jumps to forty eight. Why not fifty?"

On screen: `Offer: $50 cash` / `Stock: $48` / `Why not $50?`

Why this hook: free money that looks left on the table, three numbers in frame 0 and a "why not", 16 words; hookscore
59.5 OK. The payoff (an 80% chance read straight off the price) is the kind of number people send on. New to the page:
the 1 Dec Reel was the premium the buyer pays; this is what the market does after the offer.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A buyer offers fifty dollars cash. The stock only jumps to forty eight. Why not fifty? | Offer: $50 cash / Stock: $48 / Why not $50? | A trading floor; a headline ticker runs OFFER $50 CASH; the stock board jumps from $40 and stops at $48; a $2 gap glows between the two |
| 2 | The easy answer: the market's slow. It isn't. That two dollar gap is a price. | Market's slow? (struck) / The gap: $2 | A snail drawn on the board is struck out; the $2 gap gets a price tag |
| 3 | The deal can still die. Regulators can block it. Shareholders can vote it down. | Regulators / Shareholder vote | A regulator's stamp hovers over the deal papers; a row of shareholder hands, some raised, some not |
| 4 | Before the offer the stock was forty. Buy at forty eight, and if the deal closes, you make two. | Closes: $48 to $50 = +$2 | A trader buys at $48; a green arrow to $50, +$2 |
| 5 | If it breaks and the stock drops back to forty, you lose eight. | Breaks: $48 to $40 = -$8 | The deal papers tear; a red arrow drops to $40, -$8 |
| 6 | Two up, eight down. Ignore the wait, and forty eight means about an eighty percent chance it closes. | 0.8 x $2 = 0.2 x $8 / 80% | A balance: $2 on one pan, $8 on the other; the pivot slides until they level at 80% / 20% (the payoff circled) |
| 7 | Your turn: the stock trades at forty five instead. What are the odds now? Comment below, and follow for a new interview question every day. | Stock: $45 / Odds? | The board ticks down to $45; the balance wobbles; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: at $45, up $5 if it closes, down $5 if it breaks: p x 5 = (1 - p) x 5, so 50%.
- Bonus comment: the stock trades at $49.50. Up 50 cents, down $9.50: p = 9.5 / 10 = 95%.
- The wait: the 80% reading leaves out time. Money tied up for months also wants a return, so part of any real gap is
  time, and the implied odds are a little higher than 80%. Said in the caption.

## Caption

```text
Superday in 40s #N: A buyer offers $50 a share in cash. The stock only jumps to $48. Why not $50?

The market isn't slow. That $2 gap is the price of a deal that might not close.

Regulators can block it. Shareholders can vote it down.

Say the stock was $40 before the offer.
Buy at $48. If the deal closes, you make $2.
If it breaks and the stock falls back to $40, you lose $8.

$2 up against $8 down balances at about an 80% chance it closes: 0.8 x $2 = 0.2 x $8.

We've left out the wait. Your money sits there for months until the deal closes, and that time costs something too, so part of a real gap is just the time value of money.

Our deal is invented. Traders who buy into this gap are doing merger arbitrage.

Your turn: the stock trades at $45 instead. What are the odds now? Tell me below.

Send this to a friend who thinks the spread is free money.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergers #ibinterview #finance
```

## Bonus comment

Bonus: the stock trades at $49.50. What chance of closing is the market pricing?

(Answer: up $0.50, down $9.50, so about 95%.)

## Sources (opened 13 Dec 2026)

- Wikipedia, "Risk arbitrage": after a cash offer the target "will remain below the offer value"; the main risk is the
  deal not closing (a failed shareholder vote, antitrust or regulatory refusal); "An unexpected extension to the deal
  completion timeframe lowers the expected annualized return"; their example: $40 stock, $80 cash offer, stock to $70,
  gain $10 or lose $30, a market-implied 75% (0.75 x $10 = 0.25 x $30). https://en.wikipedia.org/wiki/Risk_arbitrage
- Our deal ($40, $50, $48, $45) is invented; the probability read leaves out time and assumes the stock goes back to
  $40 if the deal breaks, both said in the caption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-merger-arb.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 59.5 OK (weakest: nobody addressed); drafts "A buyer offers fifty
dollars a share, cash. The stock jumps to forty eight. Why not fifty?" 53.8 OK; with "offers you" and "only" 50.1 OK
(too long).
