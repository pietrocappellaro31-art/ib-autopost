# TPG pays $6B in cash for BILL: how does the buyer make money?

- Slug for the daily run: sb-d30-bill
- Kind: format trial, deal-in-30 (slot D, 15:30 ET, a Trial Reel)
- Format: #7 "Deal in 30 seconds", 29 to 31 Dec 2026. Suggested: day 3 (31 Dec).
- Family: LBO, a real take-private (premium to a 60-day average, the three ways a buyout pays)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 98 spoken words in 6 lines (see the check's output)
- Suggested set: a tower marked BILL leaving a stock-exchange board; a TPG briefcase and a smaller CORPAY briefcase; three levers on a machine labelled GROW, PAY DOWN, SELL
- Neighbours: The LBO levers are textbook (sb-irr-moic, sb-dividend-recap and the 19 and 24 Nov Reels worked them on made-up numbers); this one hangs them on a real deal, with no BILL figures beyond the release.

## Hook (frame 0)

Spoken: "Six billion dollars in cash for BILL. You'd have to explain how the buyer still makes money."

On screen: `$6B cash` / `$63.25 a share`

Why this hook: a real $6B cash number and 'you'd have to explain', which puts the viewer in the interview chair.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Six billion dollars in cash for BILL. You'd have to explain how the buyer still makes money. | $6B cash / $63.25 a share | The BILL tower lifts off a stock-exchange board; $6B in cash bricks stack beneath it |
| 2 | The buyer is private equity firm TPG, with payments company Corpay taking a minority stake. | TPG majority / Corpay minority | A big TPG briefcase and a smaller CORPAY briefcase open; the tower settles between them |
| 3 | Sixty three twenty five a share, thirty one percent over BILL's sixty day average price, about forty eight dollars. | $63.25 = 60-day average + 31% / average about $48 | A 60-day price ribbon averages into one line at $48; an arrow climbs 31% to $63.25 |
| 4 | Interview question: how does a buyout firm make money on a deal like this? | How does the buyer make money? | A machine with three levers rolls in |
| 5 | Grow the profit, pay down any debt with the business's own cash, then sell for more than it paid. | Grow / Pay down debt / Sell for more | Lever 1 lifts a profit bar; lever 2 shrinks a debt block; lever 3 raises a SOLD sign |
| 6 | Which one matters most? Comment, and follow for a new interview question every day. | Which lever matters most? | The three levers glow in turn; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which lever matters most.
- Bonus comment: TPG puts in $2B of equity and sells its stake for $5B five years later. Multiple of money? (2.5x.)

## Caption

```text
Deal in 30 seconds: TPG's taking BILL private for $63.25 a share in cash. About $6.0B.

Payments company Corpay's taking a minority stake; TPG holds the majority. BILL says the price is a 31% premium to its 60-day volume-weighted average to 16 Nov, the last full trading day before reports of talks. Work it back and that average is about $48.

The interview question: how does a buyout firm make money here?

You'll usually give three answers, and they work together. Grow the profit. Use the business's own cash to pay down whatever debt was borrowed, so more of the value ends up with the owners. Then sell later for more than you paid, ideally at a higher multiple too.

We won't guess the debt package. The release didn't give one. It says there are no financing conditions and it expects to close in the first half of 2027. (Source: BILL's release of 19 Nov 2026, filed with the SEC.)

Send this to a friend who wants to work in private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #lbo
```

## Bonus comment

Bonus: TPG puts in $2B of equity and sells its stake for $5B five years later. Multiple of money?

## Sources (opened 13 Dec 2026)

- BILL Holdings 8-K exhibit 99.1, 19 Nov 2026: "$63.25 per share in an all-cash transaction", "approximately $6.0 billion" fully diluted equity value, "a 31% premium to the 60-day volume-weighted average price ending on November 16"; TPG majority, Corpay a minority interest; no financing conditions; closing expected in the first half of 2027. https://www.sec.gov/Archives/edgar/data/0001786352/000119312526469396/d176726dex991.htm
- The $48 average is our arithmetic. The three ways a buyout makes money are the standard interview answer; no BILL plan or debt figure is claimed.

## Numbers check

`python3 docs/scripts/bank/checks/sb-d30-bill.py`

Hook score (ig-reel hookscore.py, 13 Dec): 61.6 OK.
