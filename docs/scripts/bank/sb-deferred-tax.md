# $10M of depreciation in the report, $30M on the tax return: fraud, or not?

- Slug for the daily run: sb-deferred-tax
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting, book vs tax (deferred tax liability)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 112 spoken words in 7 lines, about 43 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (two ledgers on the desk, one marked REPORT and one marked TAX RETURN)

## Hook (frame 0)

Spoken: "Your report says ten million of depreciation. Your tax return says thirty. Fraud, or not?"

On screen: `Report: $10M` / `Tax return: $30M` / `Fraud?`

Why this hook: two amounts that look like they can't both be true, a one-word accusation, 14 words. The "tax rule most
candidates miss" family is our strongest (#14 NOL, 1,512 reach and 21.4 s; #17 asset vs stock deal followed
it on 12 Dec, not measured yet).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your report says ten million of depreciation. Your tax return says thirty. Fraud, or not? | Report: $10M / Tax return: $30M / Fraud? | Two ledgers on a desk, REPORT and TAX RETURN; a hand inks $10M in one, $30M in the other; a red FRAUD? stamp hovers |
| 2 | Most people say fraud. It's normal, and it's allowed. | FRAUD (struck) | The FRAUD? stamp swings down, misses, and is struck through in red |
| 3 | The report spreads a hundred million machine over ten years. Ten million a year. | $100M / 10 years = $10M a year | A machine on a pallet; ten year-blocks slide out under it, each labelled $10M |
| 4 | Tax rules often let you deduct it faster. In this example, thirty million in year one. | Tax return, year 1: $30M | The TAX RETURN ledger: a bigger first block, $30M, stamped "example" |
| 5 | Twenty million more deducted, at a twenty five percent rate: five million less tax paid now. | $20M x 25% = $5M | $20M gap shaded between the two ledgers; five coins drop back into the company's jar, $5M |
| 6 | It isn't saved, it's delayed: later the tax deductions run out first. So the five million is a liability. Deferred tax. | Deferred tax liability: $5M | The five coins get a tag on a string, IOU TAX; they move onto the balance sheet board under LIABILITIES (the payoff) |
| 7 | Your turn: what if the tax rate was forty percent? Comment below, and follow for a new interview question every day. | Tax rate 40%? | The 25% sign flips to 40%?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: at 40%, $20M x 40% = $8M deferred tax liability.
- Bonus comment: over all ten years, how much more tax does the company pay in total because of the faster
  deductions? ($0: both books deduct the same $100M; only the timing moves.)

## Caption

```text
Superday in 40s #N: Your report says $10M of depreciation. Your tax return says $30M. Fraud, or not?

Most people say fraud. It's normal, and it's allowed.

The annual report spreads a $100M machine over 10 years: $10M a year. Tax rules often let you deduct it faster. In this example, $30M in year 1.

That's $20M more deducted. At a 25% rate you pay $5M less tax now.

But it isn't saved, it's delayed. Later the tax deductions run out before the report's do, and you pay it back. So the $5M sits on the balance sheet as a liability: a deferred tax liability.

(Our example: an invented company, a 25% rate, $30M of tax depreciation in year 1. CFI: "Many tax authorities allow and/or require accelerated depreciation on newly acquired property, plant and equipment," and that temporary difference creates a deferred tax liability.)

Your turn: what if the tax rate was 40%? Tell me below.

Send this to a friend who gets lost when an interviewer says "deferred taxes".

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: over the full 10 years, how much more tax does the company pay in total because of the faster deductions?

## Sources (opened 13 Dec 2026)

- CFI, "Deferred Tax Liability": "Many tax authorities allow and/or require accelerated depreciation on newly acquired
  property, plant and equipment", which "allows for a higher depreciation expense early in an asset's useful life" and
  creates "a deferred tax liability" because "this is a temporary difference".
  https://corporatefinanceinstitute.com/resources/accounting/deferred-tax-liability/
- The $30M year-1 tax deduction, the 25% rate and the company are our example, not a statement of any country's rules
  (the line says "In this example"). No specific tax code is cited on screen.

## Numbers check

`python3 docs/scripts/bank/checks/sb-deferred-tax.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 69.4 OK (weakest: length); first draft "Ten million of
depreciation in your report. Thirty million on your tax return. Fraud, or normal?" 51.7 OK (no stake word).
