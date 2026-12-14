# Pay $500M for $300M of book value: why goodwill isn't $200M

- Slug for the daily run: sb-dd-goodwill
- Kind: format trial, deep-dive-60 (slot D, 15:30 ET, a Trial Reel)
- Format: #17 "One question, 60 seconds", 28 to 30 Jan 2027. Suggested: day 1 (28 Jan).
- Family: M&A accounting, purchase price allocation (write-up, deferred tax liability, goodwill)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (150 to 195 words; 60 to 75 s)
- Suggested set: A whiteboard bar chart that builds left to right (price $500M; book value $300M; write-up $100M; DTL $25M back on; goodwill $125M), the deal room behind it; a recap card at the end with the formula and the four numbers
- Neighbours: The 8 Nov balance sheet Reel mentioned goodwill (81 days before); sb-story-aol and sb-myth-deals are about goodwill write-downs, not how goodwill is built. sb-tvt-* and the 12 Dec asset vs stock deal Reel are the tax cousins.

## Hook (frame 0)

Spoken: "You pay five hundred million, book value's three hundred. Goodwill's not two hundred."

On screen: `Pay $500M` / `Book value $300M` / `Goodwill $200M?` (the 200 struck out as it is said)

Why this hook: the obvious subtraction, ruled out up front; 78.0 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You pay five hundred million, book value's three hundred. Goodwill's not two hundred. | Pay $500M / Book value $300M / Goodwill $200M? | Two bars: 500 and 300; a "200" label appears in the gap and is struck out |
| 2 | Here's the full answer, step by step. Goodwill is what's left after you've valued everything you can name. | Goodwill = what's left | The 200 gap is shaded grey: "not yet goodwill" |
| 3 | Step one: write the assets up to fair value. Say the factories are worth a hundred million more than their book value. | Step 1: PP&E write-up +$100M | A factory icon on the 300 bar grows; the bar becomes 400 |
| 4 | That hundred isn't goodwill. It's a real asset, and it'll be depreciated. | $100M = PP&E, not goodwill | The write-up block turns factory-blue |
| 5 | Step two: tax. If the deal gives no tax step up, the extra depreciation isn't deductible. | Step 2: no tax deduction on the write-up | A tax form slides in; the extra depreciation line is crossed out on it |
| 6 | So you book a deferred tax liability: a hundred times twenty five percent, twenty five million. | DTL = $100M x 25% = $25M | A $25M liability block appears and pushes back up into the gap |
| 7 | Step three: net assets are three hundred plus a hundred minus twenty five. Three seventy five. | Net assets: 300 + 100 - 25 = $375M | The bar settles at 375 |
| 8 | Goodwill is five hundred minus three seventy five: a hundred twenty five million. Not two hundred. | Goodwill = 500 - 375 = $125M | The remaining gap fills green: $125M |
| 9 | Recap: price, minus book value, minus the write-up, plus the deferred tax liability. | 500 - 300 - 100 + 25 = 125 | Recap card: the formula and the four numbers, Wall Street Prep's form |
| 10 | Your turn: same deal, write-up two hundred million. What's goodwill? Comment, and follow for a new interview question every day. | Write-up $200M? | The factory block doubles, the goodwill box empty; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: write-up $200M, DTL $50M: 500 - 300 - 200 + 50 = $50M of goodwill. Not answered on screen.
- Bonus comment: the deal is structured so the buyer DOES get a tax step-up. What's goodwill with the $100M write-up? (No DTL: 500 - 300 - 100 = $100M.)

## Caption

```text
One question, 60 seconds: you pay $500M for a company with $300M of book value. Goodwill isn't $200M.

Goodwill is what's left after you've valued everything you can name.

1. Write the assets up to fair value. Say the factories are worth $100M more than book. That's PP&E, not goodwill.
2. If the deal gives no tax step-up, the extra depreciation isn't tax deductible, so you book a deferred tax liability: $100M x 25% = $25M.
3. Net assets: 300 + 100 - 25 = $375M.
4. Goodwill: 500 - 375 = $125M.

The shortcut is the one Wall Street Prep writes out: goodwill = price - book value - write-up + DTL. Their own example runs the same steps on $100M, $50M, $10M and a 20% tax rate and lands on $42M.

Your turn: same deal, but the write-up is $200M. What's goodwill?

(Our example numbers; a 25% tax rate.)

Send this to the friend who answers every goodwill question with one subtraction.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #mergersandacquisitions
```

## Bonus comment

Bonus: this time the deal gives the buyer a tax step-up. Goodwill with the $100M write-up?

## Sources (opened 14 Dec 2026)

- Wall Street Prep, Purchase Price Allocation (PPA): "Goodwill Created = Purchase Price - Net Tangible Book Value - Fair Value Write-Up + Deferred Tax Liability (DTL)"; "deferred tax liabilities (DTLs) are created from the PP&E being written up"; the incremental depreciation is "NOT deductible for tax reporting purposes"; their example: $100M price, $50M book value, $10M write-up, 20% tax, DTL $2M, goodwill $42M. https://wallstreetprep.com/knowledge/purchase-price-allocation-ppa
- "If the deal gives no tax step up" is our condition: WSP's page does not discuss stock vs asset deals; the 12 Dec asset vs stock deal Reel (IRS Form 8594 instructions) is where the step-up was sourced. The bonus (no DTL with a step-up) follows from WSP's reason for the DTL (non-deductible depreciation).
- Simplification: "book value" here is net tangible book value, as in WSP's formula (no existing goodwill or intangibles on the target).
- $500M, $300M, $100M and 25% are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-dd-goodwill.py`
