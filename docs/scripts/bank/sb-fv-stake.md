# Made $30M, net income $80M, no extra cash: how?

- Slug for the daily run: sb-fv-stake
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting, equity investments at fair value (US GAAP since 2018, ASU 2016-01)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 119 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (a safe holding a share certificate for 5% of another company, a stock ticker over the door, a cash drawer that never opens)
- Near neighbour: sb-equity-method (a 30% stake booked by the equity method). This one is a small stake with no
  influence, marked to market; told as a different rule and a different trap (paper gains in net income).

## Hook (frame 0)

Spoken: "Your business made thirty million. Net income says eighty, but no extra cash came in. How?"

On screen: `Made $30M` / `Net income $80M` / `Cash in: $0`

Why this hook: the "how?" paradox of the page's #2 (EBITDA $50M, net income $60M, 16.3 s average watch, 4 shares) with
three numbers on screen in frame 0. 16 words; hookscore 67.3 OK (weakest: address; "Your business" keeps the viewer
in it).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your business made thirty million. Net income says eighty, but no extra cash came in. How? | Made $30M / Net income $80M / Cash in: $0 | A vault; a ledger writes 30 then jumps to 80; the cash drawer stays shut |
| 2 | First guess: fraud. Wrong. It's the rulebook. | Fraud? (struck) | An auditor's stamp reads FRAUD?, then is struck; a thick rulebook thumps on the desk |
| 3 | You own five percent of another listed company. You paid a hundred million for it. | 5% stake, cost $100M | The safe opens on a share certificate marked 5% and a price tag of $100M |
| 4 | This year its shares rose, so your stake is worth a hundred and fifty. You sold nothing. | Worth $150M / Sold: nothing | The ticker over the door climbs; the certificate's tag flips to $150M; it stays in the safe |
| 5 | Since 2018, US rules put a stake like that at market value, and the change goes straight into net income. | Gain of $50M to net income | The rulebook opens at 2018; a $50M slip flies from the safe to the ledger |
| 6 | Thirty from the business, plus fifty on paper: eighty. Cash from the stake: zero. | 30 + 50 = 80 / Cash: $0 | The ledger totals 80 (the payoff circled); the cash drawer rattles and stays empty |
| 7 | Your turn: next year the stake drops back to a hundred, and the business makes thirty again. Net income? Comment below, and follow for a new interview question every day. | Stake back to $100M / Net income? | The ticker slides down; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 30 - 50 = a $20M loss. The business did exactly as well as the year before.
- Bonus comment: where does the $50M go on the cash flow statement? (Subtracted in cash from operations as a non-cash
  gain, so cash from the stake stays $0.)

## Caption

```text
Superday in 40s #N: your business made $30M. Net income says $80M, and no extra cash came in. How?

You own 5% of another listed company, bought for $100M. This year its shares rose and the stake is worth $150M. You sold nothing.

Since 2018, US GAAP has carried a small stake like that at market value, and the change goes straight into net income (ASU 2016-01).

$30M from the business + $50M on paper = $80M.

Cash from the stake: $0. The cash flow statement takes the $50M back out of operating cash flow.

Stakes big enough for the equity method, or for consolidation, follow other rules.

It cuts both ways. Berkshire Hathaway's own release for 2018 says it must now include "the changes in unrealized gains/losses of our equity security investments", and calls a quarter's investment gains or losses "usually meaningless".

Our company and numbers are made up, before tax.

Your turn: next year the stake falls back to $100M and the business makes $30M again. Net income?

Send this to a friend who reads net income and stops there.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: where does that $50M show up on the cash flow statement?

(Worked: net income includes the $50M gain, so cash from operations subtracts it as a non-cash item; nothing appears
in investing because nothing was bought or sold. Cash from the stake: $0.)

## Sources (opened 13 Dec 2026)

- Deloitte Heads Up (Jan 2016), FASB amends guidance on classification and measurement of financial instruments
  (ASU 2016-01): equity securities carried at fair value through net income, except investments under the equity
  method, consolidated investees and the practicability exception; public business entities from fiscal years
  beginning after 15 December 2017.
  https://dart.deloitte.com/USDART/home/publications/archive/deloitte-publications/heads-up/2016/fasb-amends-guidance-classification-measurement-financial
- KPMG, FASB changes accounting for equity investments and financial liabilities: changes recognised in net income;
  effective for public business entities in fiscal years beginning after 15 December 2017.
  https://kpmg.com/us/en/frv/reference-library/2016/fasb-changes-accounting-for-equity-investments-and-financial-liabilities.html
- Berkshire Hathaway, fourth quarter and full year 2018 earnings release (8-K exhibit 99.1): "we are now required to
  include the changes in unrealized gains/losses of our equity security investments"; "The amount of investment
  gains/losses in any given quarter is usually meaningless". No Berkshire figure is used.
  https://www.sec.gov/Archives/edgar/data/1067983/000119312519049879/d701919dex991.htm
- Our numbers (5%, $100M, $150M, $30M) and the company are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-fv-stake.py`
