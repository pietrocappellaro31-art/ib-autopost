# Sold for $500M, you get $420M: where did $80M go?

- Slug for the daily run: sb-cash-free-debt-free
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A, the seller's proceeds in a cash-free, debt-free deal (enterprise value to the equity check)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 119 spoken words in 8 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (a closing table: a big $500M check that gets cut down as the lender and the cash drawer act)

## Hook (frame 0)

Spoken: "You sell for five hundred million but only get four twenty. Where did your eighty go?"

On screen: `Sold: $500M` / `You get: $420M` / `Where's $80M?`

Why this hook: the viewer as the seller, two amounts that should match and don't, and a missing sum to find, 16
words; hookscore 67.3 OK (first draft 44.5). The bridge itself is familiar from #6 and the S1 script sb-ev-below-equity;
the story here is the seller's check at closing, which neither tells, and the close flips it (a check bigger than the
price).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You sell for five hundred million but only get four twenty. Where did your eighty go? | Sold: $500M / You get: $420M / Where's $80M? | A closing table; a giant check for $500M slides toward the seller (invented founder) and shrinks to $420M as it arrives; an $80M hole glows |
| 2 | The easy answer: fees. Not here. It's a cash free, debt free deal. | Fees? (struck) / Cash free, debt free | A stack of fee invoices is swept off the table and struck; a stamp lands on the contract: CASH FREE, DEBT FREE |
| 3 | The buyer pays five hundred for the business alone, no debt, no cash. | Price = enterprise value: $500M | The buyer slides a $500M tag onto a model of the company with no chains and an empty drawer |
| 4 | Your company owes a hundred million. That's paid off at closing, from your money. | Debt repaid: -$100M | A lender at the end of the table takes $100M off the check; the loan chain drops off the company |
| 5 | It also holds twenty million of cash. That comes back to you. | Cash: +$20M | The company's cash drawer opens; $20M slides back onto the seller's side |
| 6 | Five hundred, minus a hundred, plus twenty. Four hundred and twenty million to the owners. | 500 - 100 + 20 = $420M | The sum is inked on the check; $420M circled (the payoff) |
| 7 | The price buys the business. Your check is for the shares. | Price: EV / Check: equity value | Two labels pin themselves on: the $500M tag (EV) on the company, the $420M check (EQUITY) in the seller's hand |
| 8 | Your turn: a hundred and fifty of cash, fifty of debt. What's your check? Comment below, and follow for a new interview question every day. | Cash $150M, debt $50M / Your check? | The drawer swells to $150M, the chain shrinks to $50M; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 500 - 50 + 150 = $600M. Sold for $500M, check for $600M.
- Bonus comment: debt $200M, cash $50M: 500 - 200 + 50 = $350M.
- Left out on purpose: deal fees, working-capital adjustments and the minimum cash a buyer may ask the company to keep.
  Said in the caption.

## Caption

```text
Superday in 40s #N: You sell your company for $500M but only get $420M. Where did the $80M go?

Not fees. It's a cash-free, debt-free deal.

The buyer pays $500M for the business alone, as if it had no debt and no cash. That's the enterprise value.

At closing, your company's $100M loan is paid off out of the proceeds. Its $20M of cash comes back to you.

$500M - $100M + $20M = $420M for the shares.

The price buys the business. Your check is for the equity.

Our deal is invented and leaves out the rest of a real closing statement (fees, working-capital adjustments, and the minimum cash a buyer can ask the company to keep), but the bridge you'd use in an interview is exactly this one.

Your turn: $150M of cash and $50M of debt. What's your check? Tell me below.

Send this to a friend who thinks the headline price is what the founders get.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergers #ibinterview #finance
```

## Bonus comment

Bonus: debt $200M, cash $50M, same $500M price. What do the owners get?

(Answer: 500 - 200 + 50 = $350M.)

## Sources (opened 13 Dec 2026)

- Breaking Into Wall Street, "Cash-Free Debt-Free Basis": "In a cash-free debt-free deal, the Seller's existing Cash
  and Debt both go to $0 when the deal closes"; "the deal price is based on Purchase Enterprise Value"; leftover cash "is
  distributed to the shareholders", and "the remaining Debt repayment is deducted from the proceeds that go to the
  shareholders", so they receive Enterprise Value - Debt + Cash; the new cash is "typically the company's Minimum Cash
  required for operations".
  https://breakingintowallstreet.com/kb/leveraged-buyouts-and-lbo-models/cash-free-debt-free-basis
- Our deal ($500M, $100M, $20M, $150M, $50M) is invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-cash-free-debt-free.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 67.3 OK (weakest: length); drafts "You sell your company for five
hundred million. You get four twenty. Where did eighty go?" 44.5 WEAK (no stake word); "You sell for five hundred
million. You get four twenty. Where did your eighty million go?" 48.1 WEAK.
