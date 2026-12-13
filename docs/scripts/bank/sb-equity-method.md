# $30M of profit, $0 of cash: you own 30%. How?

- Slug for the daily run: sb-equity-method
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting, equity method investments (income vs cash)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 117 spoken words in 8 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (your vault, and the partner's vault across the street with the profit locked inside)

## Hook (frame 0)

Spoken: "Thirty million of profit, but not one dollar of cash. You own thirty percent. How?"

On screen: `Profit: +$30M` / `Cash: +$0` / `How?`

Why this hook: profit and cash pulling apart, the shape of the best-watched series Reels (#14, the NOL Reel: 21.4 s
average watch, 1,512 reach; #2, net income above EBITDA). 15 words; hookscore 76.6 STRONG. Not a used topic: the 23
Nov profit-vs-cash Reel was a receivable, this is a stake in another company.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Thirty million of profit, but not one dollar of cash. You own thirty percent. How? | Profit: +$30M / Cash: +$0 / How? | Your office: a profit board ticks up to +$30M while the cash drawer beside it stays empty (+$0); a "30%" key hangs on the wall |
| 2 | Profit is cash? Not here. | Profit = cash? (struck) | An equals sign between PROFIT and CASH cracks and falls |
| 3 | You own thirty percent of a partner. No control, but a real say. | 30% stake / A say, not control | The camera crosses the street to the partner's building; a seat with your name at their board table, one of several |
| 4 | It makes a hundred million this year and keeps every dollar. No dividend. | Partner profit: $100M / Dividend: $0 | The partner's vault fills with $100M; the door shuts and a sign flips: DIVIDEND $0 |
| 5 | The equity method books your share as income. Thirty percent of a hundred: thirty million. | 30% x $100M = $30M income | A slice of the partner's $100M pile is outlined (30%) and the number $30M is written on your income board |
| 6 | But that cash stays inside their company, so your cash flow statement takes the thirty back out. | Cash flow: -$30M / Cash: +$0 | Your cash flow sheet: +$30M at the top, then a red line -$30M below it; the cash drawer is still empty |
| 7 | Profit up thirty, cash up zero. Your stake on the balance sheet grows thirty instead. | Investment: +$30M | Your balance sheet: the INVESTMENT line grows by $30M (the payoff circled: profit +30, cash +0) |
| 8 | Your turn: they pay out forty million in dividends. What hits your cash? Comment below, and follow for a new interview question every day. | Dividend: $40M / Your cash? | The partner's vault opens a crack, $40M rolls toward the street; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 30% x $40M = $12M of cash in. Your income stays $30M (the dividend is not new income, it's cash coming out of
  the stake), and the investment grows 30 - 12 = $18M.
- Bonus comment: the partner loses $50M instead. Your income: 30% x -50 = -$15M. Your cash: $0 (added back on the cash
  flow statement). Investment down $15M.

## Caption

```text
Superday in 40s #N: $30M of profit, but not one dollar of cash. You own 30%. How?

You own 30% of a partner company. Not control, but a real say. That usually means the equity method.

The partner makes $100M this year and keeps all of it.

Your share, 30% x $100M = $30M, goes into your income. But you didn't get a cent. So your cash flow statement subtracts the $30M again, and the investment on your balance sheet grows by $30M instead.

Profit +$30M. Cash +$0.

If the partner had paid you a dividend, that's when cash would show up, and it wouldn't count as income a second time, because you've already booked your share of the profit.

Our numbers are an invented company.

Your turn: they pay out $40M in dividends. What hits your cash? Tell me below.

Send this to the friend who still thinks profit and cash are the same thing.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: the partner loses $50M instead. What happens to your income, and to your cash?

(Answer: income -$15M, cash $0; the investment falls by $15M.)

## Sources (opened 13 Dec 2026)

- Financial Edge, "Equity Method Investments": "Usually, but not always, a stake between 20% and 50%", "significant
  influence but not control"; the share of income is one line on the income statement; "the equity income of 1,044MM is
  subtracted in the cash flow from operations" (Nestle example); dividends received raise cash and reduce the
  investment, and are not booked as income again. Their worked example: 20% of 60.0 of net income = 12.0 booked; 20% of
  30.0 of dividends = 6.0 of cash. https://www.fe.training/free-resources/accounting/equity-method-investments
- Our numbers (30%, $100M, $40M, -$50M) are an invented partner company.

## Numbers check

`python3 docs/scripts/bank/checks/sb-equity-method.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 76.6 STRONG (weakest: length); drafts "You own thirty percent of a
company that made a hundred million. Your cash: thirty million, or zero?" 45.4 WEAK (no stake word); "You own thirty
percent. It made a hundred million. But is your cash up thirty million, or zero?" 52.2 OK.
