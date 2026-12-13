# No debt, a $200M pension hole: is EV $500M or $700M?

- Slug for the daily run: sb-pension-ev
- Kind: main, "Superday in 40s" (slot A or B)
- Family: enterprise value, debt-like items (an unfunded pension)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 118 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: factory (a works gate, retired workers' portraits on a wall, a pension pot with a hole in it, a buyer with a clipboard)
- Near neighbours: the 15 Nov EV vs equity Reel and #6 (EV after a share issue) use the bridge with debt and cash only;
  sb-ev-below-equity is cash above debt. This one adds a debt-like item none of them had.

## Hook (frame 0)

Spoken: "No debt, but a two hundred million pension hole. Is your EV five hundred, or seven hundred?"

On screen: `Shares $500M, no debt` / `Pension hole $200M` / `EV: $500M or $700M?`

Why this hook: the two-amount choice (the page's best hold) on a question the EV Reels left open. 17 words; hookscore
65.2 OK (weakest: length).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | No debt, but a two hundred million pension hole. Is your EV five hundred, or seven hundred? | Shares $500M, no debt / Pension hole $200M / EV: $500M or $700M? | A factory gate; a buyer reads a sheet: SHARES $500M, DEBT $0; behind him a pension pot leaks coins through a hole marked $200M |
| 2 | Most say five hundred. No debt, nothing to add. | $500M? (struck) | The buyer writes 500 and underlines it; the tag is struck |
| 3 | But a pension hole is money already promised to retirees, and the business has to pay it. | Promised to retirees: $200M | The retirees' portraits on the wall turn to face the buyer; IOU slips flutter from the pot |
| 4 | Buy the whole company, and that bill comes with it, just like a loan. | Comes with the company | The buyer takes the gate key; the IOU slips stick to his clipboard |
| 5 | So it goes in the bridge like debt. Five hundred plus two hundred: seven hundred million. | 500 + 200 = $700M | A bridge of blocks builds on the gate: 500, then 200, the total 700 |
| 6 | With seventy million of EBITDA, that's ten times, not about seven. It looked thirty percent cheaper than it is. | $700M / $70M = 10x (not 7.1x) | Two multiple tags swing, 7.1x struck and 10x circled (the payoff) |
| 7 | Your turn: shares three hundred, debt one hundred, cash fifty, pension hole eighty. What's EV? Comment below, and follow for a new interview question every day. | 300 + 100 - 50 + 80 = ? | A new bridge with an empty last block; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 300 + 100 - 50 + 80 = $430M.
- Bonus comment: if pension contributions are tax-deductible at 25%, some add the hole after tax. EV then? (500 + 200 x
  0.75 = $650M, about 9.3x.)

## Caption

```text
Superday in 40s #N: no debt, but a $200M pension hole. Is the company's EV $500M, or $700M?

The shares are worth $500M and there's no debt, so you'd say $500M. Nope.

But an unfunded pension is money the company has already promised its retirees, and whoever buys the whole business takes that bill along with the factory, the brand and everything else, the way they'd take on a loan.

So it goes in the bridge like debt: $500M + $200M = $700M.

With $70M of EBITDA that's 10x, not 7.1x, and if you'd stopped at $500M you'd have told your MD the company was almost 30% cheaper than it really is. Ouch.

Two refinements.

If the pension contributions are tax-deductible, you can add the hole after tax: at 25%, $150M, and EV is $650M. And once you add it, check that your EBITDA is consistent with it.

Made-up company. Made-up numbers.

Your turn. Shares $300M, debt $100M, cash $50M, pension hole $80M. EV?

Send this to a friend who thinks EV is just equity plus debt minus cash.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: pension contributions are tax-deductible at 25%. Add the hole after tax. What's EV now, and the multiple?

(Worked: $200M x (1 - 25%) = $150M; EV = $500M + $150M = $650M; $650M / $70M = about 9.3x.)

## Sources (opened 13 Dec 2026)

- Breaking Into Wall Street, Enterprise Value calculations: "If a defined-benefit pension plan is unfunded or
  underfunded, it counts as a Debt-like Liability in the TEV bridge"; "multiply by (1 - Tax Rate) if contributions into
  the pension plan are tax-deductible"; "you may need to adjust financial metrics when adding this line item".
  https://breakingintowallstreet.com/kb/equity-value-enterprise-value/enterprise-value-calculations
- Our numbers ($500M, $200M, $70M, 25%) and the company are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pension-ev.py`
