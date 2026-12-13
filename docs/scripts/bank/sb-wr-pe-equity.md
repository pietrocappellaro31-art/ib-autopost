# $50M of profit at 20x earnings, $200M of debt: equity $800M or $1B?

- Slug for the daily run: sb-wr-pe-equity
- Kind: format trial, wrong-vs-right (slot D, 15:30 ET, a Trial Reel)
- Format: #2 "Wrong answer vs right answer", 14 to 16 Dec 2026. Suggested: day 1 (14 Dec), the cleanest split of the
  three (one subtraction too many).
- Family: valuation, equity value vs enterprise value multiples
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (85 to 115 words, about 40 s)
- Suggested set: split screen, the wrong candidate on the left in a red-lit half, the right one on the right in green;
  a shared board in the middle for the numbers

## Hook (frame 0)

Spoken: "Fifty million of profit, peers at twenty times earnings, two hundred million of debt. What's the equity worth?"

On screen: `Profit $50M` / `20x earnings` / `Debt $200M` / `Equity: $800M or $1B?`

Why this hook: three givens and two candidate answers on screen, the two-amount shape that holds our viewers longest
(NOL 21.4 s, perpetuity 18.4 s). The wrong answer is the one most people reach for, which is what the format tests:
does the urge to correct it lift comments and shares?

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Fifty million of profit, peers at twenty times earnings, two hundred million of debt. What's the equity worth? | Profit $50M / 20x earnings / Debt $200M / Equity: $800M or $1B? | The split opens: two candidates at two desks, one board between them with the three givens inked as said |
| 2 | The wrong answer: twenty times fifty is a billion. Minus the debt, eight hundred million. | Left: $1B - $200M = $800M | Left half: the red candidate writes 20 x 50 = $1B, then "- $200M = $800M" |
| 3 | Buzzer. That takes the lenders out twice. | (buzzer) | A buzzer; the left half's $800M is struck in red |
| 4 | The right answer: a billion. Profit is what's left after interest, so it already belongs to shareholders. | Right: 20 x $50M = $1B equity | Right half: the green candidate writes $1B; a small "after interest" tag hangs on the $50M |
| 5 | A P/E multiple gives equity value straight away. No debt to take off. | P/E gives equity value | The word EQUITY stamps onto the $1B |
| 6 | The debt goes the other way: add it to get enterprise value. A billion plus two hundred million, minus any cash. | EV = $1B + $200M - cash | An arrow from $1B up to EV; the $200M block is added on top; a "- cash" slot stays empty |
| 7 | Your turn: the company has fifty million of cash. What's enterprise value? Comment below, and follow for a new interview question every day. | Cash $50M? EV? | The empty cash slot blinks; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: EV = $1,000M + $200M - $50M = $1,150M.
- Bonus comment: the company has 100M shares. What's the price per share at 20x earnings? ($1B / 100M = $10.)

## Caption

```text
Wrong answer vs right answer: $50M of profit, peers trade at 20x earnings, and there's $200M of debt. What's the equity worth?

Wrong: 20 x $50M = $1B, minus $200M of debt = $800M.

Right: $1B.

Why? Profit is what's left after the lenders have been paid their interest, so the $50M already belongs to shareholders, and a P/E multiple gives you equity value straight away. Subtracting the debt takes the lenders out a second time.

The debt goes the other way. Add it to get enterprise value: $1B + $200M, minus any cash.

(Our example: an invented company and invented peers. CFI: price multiples "focus on equity investors only and use metrics after interest expense (like net income)," while EV multiples "usually use operating metrics before interest expense.")

Your turn: the company also has $50M of cash. What's its enterprise value?

Send this to a friend who mixes up P/E and EV/EBITDA.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: the company has 100M shares. At 20x earnings, what's one share worth?

## Sources (opened 13 Dec 2026)

- CFI, "Price Multiples": price multiples "focus on equity investors only and use metrics after interest expense (like
  net income)"; EV multiples "reflect the value of the whole business, independent of capital structure" and "usually
  use operating metrics before interest expense"; EV = "Market Cap + Market Value of Debt - Cash and Equivalents".
  https://corporatefinanceinstitute.com/resources/valuation/price-multiples
- The company, its peers and every amount are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-wr-pe-equity.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Net income fifty million. Peers trade at twenty times earnings. Debt two
hundred million. What's the equity worth?" 41.2 (no stake word); "Fifty million profit at twenty times. Two hundred
million of debt. Is the equity eight hundred million? No." 48.0. Chosen for the house's two-amount data (the on-screen
"$800M or $1B?"), 18 spoken words.
