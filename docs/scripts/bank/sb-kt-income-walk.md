# $100M of sales, $9M of profit: where did $91M go?

- Slug for the daily run: sb-kt-income-walk
- Kind: format trial, kinetic-text (slot D, 15:30 ET, a Trial Reel)
- Format: #9 "Kinetic type, no character", 4 to 6 Jan 2027. Suggested: day 1 (4 Jan).
- Family: accounting, the income statement from revenue to net income
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 95 spoken words in 7 lines (see the check's output)
- Suggested set: Type only, no characters; type only: one big number at the top that is cut line by line; each cost slams in red, each subtotal in white
- Neighbours: New as a whole walk; the 4 Dec #2 Reel went the other way (net income above EBITDA).

## Hook (frame 0)

Spoken: "You sell a hundred million, but keep only nine. Where did ninety one million go?"

On screen: `$100M sold` / `$9M kept`

Why this hook: 'you' and a contrast ('but keep only nine'); 73.0 STRONG on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You sell a hundred million, but keep only nine. Where did ninety one million go? | $100M sold / $9M kept | $100M slams in; it shrinks to $9M; a big ? on the $91M |
| 2 | Sixty million to make what you sold. Forty left: gross profit. | -$60M / $40M gross profit | -60 drops in red; 40 counts down; 'GROSS PROFIT' types under it |
| 3 | Twenty million to run the business: people, rent, marketing. Twenty left: EBITDA. | -$20M / $20M EBITDA | The three words flick past; -20 in red; 20 and 'EBITDA' |
| 4 | Five million of depreciation and amortization. Fifteen left: operating profit, EBIT. | -$5M D&A / $15M EBIT | -5 in red; 15; 'EBIT' in the key colour |
| 5 | Three million of interest to the lenders. Twelve left before tax. | -$3M interest / $12M pre-tax | -3 in red; 12 |
| 6 | A quarter of that goes in tax, three million. Nine million of net income. | 25% tax = -$3M / $9M net income | 25% slams; -3 in red; 9 lands in the key colour |
| 7 | Nine cents on the dollar. Which line would you cut first? Comment, and follow for a new interview question every day. | 9 cents of every $1 | The whole ladder on screen at once; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment the line they'd cut.
- Bonus comment: Cut the running costs by $4M. What's net income now? ($12M (EBT 16, tax 4).)

## Caption

```text
Just the numbers: you sell $100M and keep $9M. Here's where the other $91M goes.

$100M of sales.
Take off $60M for what you sold and you've got $40M of gross profit.
Then $20M to run the place: people, rent, marketing. $20M of EBITDA left.
$5M of depreciation and amortization. EBIT: $15M.
$3M of interest. $12M before tax.
Tax at 25% is $3M, so you're left with $9M of net income.

9 cents on the dollar.

In an interview you'll want every subtotal's name ready, because they'll ask which one a multiple uses and you don't want to guess.

Which line would you cut first? Comment it.

(All figures are our example. The 25% tax rate's an example rate, not a real one.)

Send this to a friend learning to read an income statement.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: Cut the running costs by $4M. What's net income now?

## Sources (opened 13 Dec 2026)

- Definitions only (gross profit, EBITDA, EBIT, pre-tax income, net income); every figure is our example and worked in the check.

## Numbers check

`python3 docs/scripts/bank/checks/sb-kt-income-walk.py`

Hook score (ig-reel hookscore.py, 13 Dec): 73.0 STRONG.
