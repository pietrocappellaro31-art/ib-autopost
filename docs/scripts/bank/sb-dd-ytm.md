# A 6% bond bought at $95: your yield isn't 6%

- Slug for the daily run: sb-dd-ytm
- Kind: format trial, deep-dive-60 (slot D, 15:30 ET, a Trial Reel)
- Format: #17 "One question, 60 seconds", 28 to 30 Jan 2027. Suggested: day 2 (29 Jan).
- Family: debt, bond yields (coupon rate, current yield, yield to maturity and its shortcut)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (150 to 195 words; 60 to 75 s)
- Suggested set: A bond certificate ($100 face, 6% coupon, 3 years) on the trading floor desk; three yield dials (6%, 6.3%, about 7.9%) that light up in turn; a price line climbing from 95 to 100 over three drawn years; a recap card at the end
- Neighbours: The 20 Nov bond price Reel (rates up, prices down) and the 24 Nov zero coupon Reel are 70 and 66 days before; this one goes the other way (price to yield) and adds the shortcut. sb-pov-oid (a loan bought below par) is the bank cousin: keep a week apart.

## Hook (frame 0)

Spoken: "You buy a six percent bond at ninety five. Your yield's not six percent."

On screen: `6% bond` / `Bought at $95` / `Yield: 6%?` (struck out)

Why this hook: the number everyone says first is ruled out; 75.1 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You buy a six percent bond at ninety five. Your yield's not six percent. | 6% bond / Bought at $95 / Yield: 6%? | A bond certificate slides across the desk with a $95 price tag; the 6% dial is struck |
| 2 | Here's the setup. A hundred dollars face value, a six dollar coupon each year, three years left. | $100 face / $6 a year / 3 years | Three yearly coupons drop onto a timeline, and $100 at the end |
| 3 | First answer people try: six over ninety five. That's the current yield, six point three percent. | Current yield = 6 / 95 = 6.3% | The second dial lights at 6.3% |
| 4 | But it misses something. You paid ninety five, and you'll get a hundred back. | Pay $95 / Get $100 | The price line climbs from 95 to 100 across the three years |
| 5 | That five dollar gain, spread over three years, is about one sixty seven a year. | $5 / 3 = $1.67 a year | Five coins split into three small piles |
| 6 | So each year you earn six plus one sixty seven: about seven sixty seven. | $6 + $1.67 = $7.67 | Coupon and gain stack into one block |
| 7 | Divide by the average price, halfway between ninety five and a hundred: ninety seven and a half. | 7.67 / 97.5 = 7.9% | The block is divided by a 97.5 bar; the third dial swings to 7.9% |
| 8 | That's the shortcut. Solve it exactly and you get seven point nine four percent. That's the yield to maturity. | Exact YTM: 7.94% | A calculator icon confirms 7.94%; the shortcut's 7.86% sits beside it |
| 9 | Recap: coupon rate six, current yield six point three, yield to maturity almost eight. | 6% / 6.3% / 7.9% | Recap card: three dials, three formulas |
| 10 | Your turn: same bond at a hundred and five. Above or below six percent? Comment, and follow for a new interview question every day. | At $105? | The price tag flips to $105, the dials blank; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: at $105 the yield is below 6% (the shortcut: (6 - 5/3) / 102.5 = about 4.2%; exact about 4.2%). Not answered on screen.
- Bonus comment: at what price is the yield to maturity exactly 6%? ($100: at par the coupon rate, the current yield and the YTM are all the same.)

## Caption

```text
One question, 60 seconds: you buy a 6% bond at $95. What's your yield?

Setup: $100 face value, a $6 coupon a year, 3 years left. Annual coupons, held to the end, paid in full.

6% is the coupon rate. 6 / 95 = 6.3% is the current yield. Neither counts the $5 you gain when the $95 bond pays back $100.

The shortcut: the $5 over 3 years is about $1.67 a year. 6 + 1.67 = $7.67 a year, divided by the average price (95 + 100) / 2 = 97.5, gives about 7.9%.

Solve it exactly and you get 7.94%. That's the yield to maturity, the rate CFI describes as your return if you buy at today's price, hold to maturity and every payment arrives on time.

Your turn: same bond at $105. Above or below 6%?

(Our example bond; the shortcut is an approximation, and a Pace University note says it's exact only at par.)

Send this to a friend who's got a leveraged finance interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #bonds #finance
```

## Bonus comment

Bonus: at what price would the yield to maturity be exactly 6%?

## Sources (opened 14 Dec 2026)

- CFI, Yield to Maturity (YTM): YTM is the rate of return assuming the investor buys at the current market price, holds until maturity and receives all payments on time; the approximate formula "gives only an approximation", the true YTM needs trial and error or Excel. https://corporatefinanceinstitute.com/resources/fixed-income/yield-to-maturity-ytm/
- Pace University (P. Viswanath), investments notes, "Approximate formula for yield-to-maturity": the approximation is exact when a bond sells at par. https://webpage.pace.edu/pviswanath/notes/investments/bond_intro_files/slide0023.htm (the formula itself is an image on both pages; the version used here, (C + (F - P) / n) / ((F + P) / 2), is checked against the exact yield by the script below).
- The bond is our example; the exact yield is solved in the check.

## Numbers check

`python3 docs/scripts/bank/checks/sb-dd-ytm.py`
