# A, B or C? Rates go from 5% to 6%: which bond loses the most?

- Slug for the daily run: sb-abc-bond
- Kind: format trial, abc-quiz (slot D, 15:30 ET, a Trial Reel)
- Format: #24 "A, B or C?", 18 to 20 Feb 2027. Suggested: day 2 (19 Feb).
- Family: fixed income (bond prices and rates; maturity and coupons, the idea behind duration)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (60 to 95 words), plus a silent 3-second think beat after line 5
- Suggested set: three option cards, each a drawn bond certificate with a timeline of coins under it (A: two coin drops, the last one big; B: ten coin drops, the last one big; C: nothing until one huge coin at year 10); a rate dial turns from 5% to 6%; on the reveal, each certificate shrinks by its loss and C shrinks most
- Neighbours: the 20 Nov bond price Reel (91 days before 19 Feb) and the 24 Nov zero coupon Reel (87 days) are cousins; this one compares three bonds at once and adds the coupon effect. sb-dd-ytm (yield to maturity) is a bank cousin.

## Hook (frame 0)

Spoken: "Rates go from five to six percent. Which bond costs you the most? A, B or C?"

On screen: `Rates: 5% to 6%` / `Which bond loses most?` / `A, B or C`

Why this hook: a rate move and a choice in the first second, with "costs you" as the stake. Hookscore 61.6 OK (14 Dec), up from 45.2 for "Which bond falls most?"; 17 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Rates go from five to six percent. Which bond costs you the most? A, B or C? | Rates: 5% to 6% / Which bond loses most? / A, B or C | A rate dial clicks from 5% to 6%; three certificates flip up |
| 2 | A: a two year bond paying five percent a year. | A: 2 years, 5% a year | Card A: two coin drops on its timeline |
| 3 | B: a ten year bond paying five percent a year. | B: 10 years, 5% a year | Card B: ten coin drops |
| 4 | C: a ten year bond that pays nothing until the end. | C: 10 years, pays only at the end | Card C: an empty timeline, one huge coin at year 10 |
| 5 | Comment your letter now. | Comment A, B or C (3 s) | All three cards up; a 3-second bar drains in silence (ticks only) |
| 6 | It's C. A loses under two percent, B about seven, C about nine. | A -1.8% / B -7.4% / C -9.0% | C lights up; each certificate shrinks by its loss |
| 7 | The longer you wait for the money, the harder a higher rate hits. C waits for all of it. | Longer wait = bigger hit | The coins on each timeline slide right; C's single coin is furthest away |
| 8 | Got it? Follow for a new interview question every day. | Got it? | follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: comment your letter (asked in line 5, answered in line 6).
- Bonus comment: rates fall back from 6% to 5%. Which bond gains the most? (C again, by the most in percent: the same logic in reverse.)

## Caption

```text
A, B or C? Rates go from 5% to 6%. Which bond loses the most?

A: 2 years, pays 5% a year.
B: 10 years, pays 5% a year.
C: 10 years, pays nothing until the end (a zero coupon bond).

Answer: C. It's not even close to A.
A drops about 1.8% (from $100 to about $98.17).
B drops about 7.4% (from $100 to about $92.64).
C drops about 9.0% (from about $61.39 to about $55.84).

Why? The longer you wait for your money, the harder a higher rate hits it, and C makes you wait the full 10 years for every single dollar it'll ever pay you. B at least hands you some back along the way.

(It's our example: all three priced to yield 5% before the move, annual payments, no default.)

Send this to a friend who thinks every 10-year bond moves the same.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #bonds #ibinterview #finance
```

## Bonus comment

Bonus: rates fall back from 6% to 5%. Which bond gains the most now?

## Sources (opened 14 Dec 2026)

- None needed beyond the arithmetic (worked in the check): each bond's price is its payments discounted at the market rate, the same method as the 20 Nov and 24 Nov Reels. The three bonds are invented; the assumptions are in the caption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-abc-bond.py`
