# Market cap $150M, no debt, $200M of cash: enterprise value?

- Slug for the daily run: sb-loop-negative-ev
- Kind: format trial, loop-7 (slot D, 15:30 ET, a Trial Reel)
- Format: #18 "The 7-second loop", 31 Jan to 2 Feb 2027. Suggested: day 2 (1 Feb).
- Family: enterprise value (EV can be negative)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (14 to 30 words; about 9 s with the follow ask)
- Suggested set: One shot, the vault: three blocks (a $150M share block, an empty debt slot, a $200M cash pile); the cash is lifted off and the EV counter drops below zero to -50; the last frame is frame 0 again
- Loop: the last spoken words repeat the opening ("market cap one fifty"), and the last frame matches frame 0.
- Neighbours: sb-ev-below-equity (EV below equity value because of cash) is the bank cousin: this is the extreme case of the same bridge. If the daily run has used sb-ev-below-equity within the week before, swap this day with sb-loop-bps.

## Hook (frame 0)

Spoken: "Market cap one fifty, no debt, two hundred of cash. Your enterprise value?"

On screen: `Market cap $150M` / `Debt $0` / `Cash $200M` / `EV = ?`

Why this hook: three numbers, one question; 81.6 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Market cap one fifty, no debt, two hundred of cash. Your enterprise value? | Market cap $150M / Debt $0 / Cash $200M / EV = ? | The three blocks in the vault; the counter reads "?" |
| 2 | Minus fifty. Yes, it can go negative. Follow, and again: market cap one fifty. | 150 + 0 - 200 = -50 | The cash pile lifts off, the counter runs down through 0 to -$50M; follow_ask() for 1.7 s; back to frame 0 |

## Close and bonus (asked, not answered on screen)

- Close: the loop is the close.
- Bonus comment: what is the market telling you when EV is negative? (Per BIWS: it expects the core business to burn cash, so owning it costs you something.)

## Caption

```text
7 seconds: market cap $150M, no debt, $200M of cash. What's the enterprise value?

$150M + $0 - $200M = -$50M. Yes, EV can be negative.

Breaking Into Wall Street works the same case with a $30M market cap, no debt and $35M of cash, and gets -$5M. Their reading: the market expects the business itself to burn cash, so owning it actually costs you something. They also say it's rare and usually doesn't last.

What would you say if your interviewer asked why the market would ever do that?

(Our example numbers.)

Send this to a friend who swears EV can't go below zero.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #valuation #finance
```

## Bonus comment

Bonus: EV is negative. What is the market telling you about the business?

## Sources (opened 14 Dec 2026)

- Breaking Into Wall Street, Can Enterprise Value Be Negative?: "Yes, Enterprise Value can be negative"; their example: $30M market cap, no debt, $35M of cash, EV -$5M; the market expects the core business to "generate negative cash flow in the future", so "owning the company actually costs you something"; such cases are rare and usually short-lived. https://breakingintowallstreet.com/kb/equity-value-enterprise-value/negative-enterprise-value
- $150M and $200M are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-loop-negative-ev.py`
