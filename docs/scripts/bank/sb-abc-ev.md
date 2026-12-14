# A, B or C? Three companies: which has the biggest enterprise value?

- Slug for the daily run: sb-abc-ev
- Kind: format trial, abc-quiz (slot D, 15:30 ET, a Trial Reel)
- Format: #24 "A, B or C?", 18 to 20 Feb 2027. Suggested: day 1 (18 Feb).
- Family: enterprise value (shares + debt - cash)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (60 to 95 words), plus a silent 3-second think beat after line 5 with the three cards up and a ticking bar
- Suggested set: three big option cards side by side, A, B, C, each with a small drawn building and three stacked bars (shares in blue, debt in grey, cash in green, the cash bar hanging below the line); the long beat; then C lights up and each card's bars collapse into one EV number
- Neighbours: the 15 Nov EV Reel, the 6 Dec #6 (raise $100M, EV up $0) and sb-ev-below-equity, sb-loop-negative-ev are cousins. This is the quiz version of the bridge, with three companies and no story. #6 is 74 days before 18 Feb.

## Hook (frame 0)

Spoken: "Three companies. Which one has the biggest enterprise value? Don't pick B."

On screen: `Biggest EV?` / `A, B or C` / cards with `$100M / $50M / $0`, `$120M / $0 / $10M`, `$90M / $70M / $5M`

Why this hook: the format's promise (one question, three letters) with the figures on the cards in frame 0, and a "don't" that makes the viewer want to know why. Hookscore 61.2 OK (14 Dec), up from 49.2 without "Don't pick B"; 12 spoken words. B is the obvious pick (the priciest shares) and the smallest EV, so the tease is honest.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three companies. Which one has the biggest enterprise value? Don't pick B. | Biggest EV? / A, B or C / A: $100M, $50M, $0 / B: $120M, $0, $10M / C: $90M, $70M, $5M | Three cards flip up; B's shares bar is the tallest |
| 2 | A: shares worth a hundred million, fifty million of debt, no cash. | A: shares $100M, debt $50M, cash $0 | Card A zooms; its three bars fill |
| 3 | B: shares worth a hundred twenty million, no debt, ten million of cash. | B: shares $120M, debt $0, cash $10M | Card B; a tall blue bar, a small green cash bar below the line |
| 4 | C: shares worth ninety million, seventy million of debt, five million of cash. | C: shares $90M, debt $70M, cash $5M | Card C; a short blue bar, a big grey bar |
| 5 | Comment your letter now. | Comment A, B or C (3 s) | All three cards up; a 3-second bar drains in silence (ticks only) |
| 6 | It's C. Enterprise value is shares plus debt minus cash. | EV = shares + debt - cash | C lights up gold; the formula writes across the top |
| 7 | A is a hundred fifty, B a hundred ten, C a hundred fifty five. | A $150M / B $110M / C $155M | Each card's bars collapse into one number; B, the tallest shares, ends smallest |
| 8 | Got it? Follow for a new interview question every day. | Got it? | follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: comment your letter (asked in line 5, answered in line 6).
- Bonus comment: B uses its $10M of cash to pay a dividend. What's B's enterprise value now? (Shares fall about $10M to $110M, cash goes to $0: 110 + 0 - 0 = $110M, unchanged.)

## Caption

```text
A, B or C? Three companies. Which one has the biggest enterprise value?

A: shares worth $100M, $50M of debt, no cash.
B: shares worth $120M, no debt, $10M of cash.
C: shares worth $90M, $70M of debt, $5M of cash.

Answer: C. Enterprise value = shares + debt - cash.
A: 100 + 50 - 0 = $150M.
B: 120 + 0 - 10 = $110M.
C: 90 + 70 - 5 = $155M.

B has the priciest shares and the smallest EV. That's the trap. The debt you take on is part of what you're buying, and the cash sitting in the account comes off the price, which is why the most "expensive" stock here is actually the cheapest business.

Did you get it before the reveal? Comment your letter.

Send this to a friend who always picks the biggest market cap.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: B pays its $10M of cash out as a dividend. What's B's enterprise value now?

## Sources (opened 14 Dec 2026)

- None needed beyond the arithmetic (worked in the check): EV = equity value + debt - cash, the house formula of the 15 Nov EV Reel. All three companies and their figures are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-abc-ev.py`
