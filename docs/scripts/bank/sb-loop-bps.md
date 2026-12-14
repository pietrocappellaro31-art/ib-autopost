# 50 basis points on $1B: how much a year?

- Slug for the daily run: sb-loop-bps
- Kind: format trial, loop-7 (slot D, 15:30 ET, a Trial Reel)
- Format: #18 "The 7-second loop", 31 Jan to 2 Feb 2027. Suggested: day 3 (2 Feb).
- Family: debt, basis points (1 bp = 0.01%)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (14 to 30 words; about 9 s with the follow ask)
- Suggested set: One shot, the trading floor: a $1B loan slip with "+50 bps" stamped on it; 50 bps turns into 0.5%, then into a $5M bill; the last frame is frame 0 again
- Loop: the last spoken words repeat the opening ("fifty basis points on a billion"), and the last frame matches frame 0.
- Neighbours: The 26 Nov Reel (percentage points vs percent, 100 basis points) is 68 days before 2 Feb; this one turns basis points into dollars.

## Hook (frame 0)

Spoken: "Fifty basis points on a billion. How much do you pay a year?"

On screen: `50 bps on $1B` / `= ? a year`

Why this hook: one number everyone hears in banking and few turn into dollars; 57.1 OK on hookscore (short and plain; the loop needs the question bare).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Fifty basis points on a billion. How much do you pay a year? | 50 bps on $1B / = ? a year | The loan slip and the +50 bps stamp |
| 2 | Half a percent: five million. Follow, and again: fifty basis points on a billion. | 1 bp = 0.01% / 50 bps = 0.5% / 0.5% x $1B = $5M | 50 bps folds into 0.5%, then a $5M bill prints; follow_ask() for 1.7 s; back to frame 0 |

## Close and bonus (asked, not answered on screen)

- Close: the loop is the close.
- Bonus comment: and 25 basis points on $400M? (0.25% x 400 = $1M a year.)

## Caption

```text
7 seconds: 50 basis points on a $1B loan. How much a year?

$5M.

A basis point is one hundredth of one percent, or 0.01%. That's the definition you'll find in Cornell's Legal Information Institute. So 50 basis points is 0.5%, and 0.5% of $1B is $5M a year. When a lender adds 50 bps to your loan's spread, that's the bill you're signing up for, every year, until it's repaid.

Your turn: 25 bps on $400M?

(Our example loan; simple yearly interest.)

Send this to a friend who nods along every time someone says "bps."

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #finance #bonds
```

## Bonus comment

Bonus: 25 basis points on $400M. How much a year?

## Sources (opened 14 Dec 2026)

- Cornell Law School, Legal Information Institute (Wex), Basis point: a basis point "is a unit of measurement that denotes a change in the interest rate", equal to one-hundredth of one percent (0.01%); commonly used for the spread between two rates. https://www.law.cornell.edu/wex/basis_point
- $1B and 50 bps are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-loop-bps.py`
