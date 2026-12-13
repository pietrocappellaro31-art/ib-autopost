# Cross 15% and your stake shrinks to 8%, without selling a share: how?

- Slug for the daily run: sb-poison-pill
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A, takeover defence (the shareholder rights plan, "poison pill", flip-in)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 116 spoken words in 7 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor (a raider at a terminal, a share register on the wall, a line at 15%, a boardroom door with a bottle marked PILL)

## Hook (frame 0)

Spoken: "Cross fifteen percent, and your stake shrinks to eight. You never sold a share. How?"

On screen: `Own 15%. Now 8%?` / `Shares sold: 0`

Why this hook: a loss with a "how?" (the #2 paradox shape) aimed at "you", numbers in frame 0. 15 words; hookscore 73.0
STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Cross fifteen percent, and your stake shrinks to eight. You never sold a share. How? | Own 15%. Now 8%? / Shares sold: 0 | A raider buys on a terminal; his slice of a share wheel hits the 15% line, then shrinks to 8% |
| 2 | Most guess a friendly buyer got new shares. Close, but no. | White knight? (struck) | A knight figure walks in and is waved off; the tag is struck |
| 3 | It's a poison pill. Cross the line without the board's okay, and every other holder can buy cheap shares. | Poison pill: everyone but you buys cheap | The boardroom door opens; the PILL bottle tips; coupons rain on every holder except the raider |
| 4 | A hundred million shares at twenty dollars. You hold fifteen million. | 100M shares x $20 / You: 15M | The register shows 100M shares; the raider's block of 15M glows |
| 5 | The other eighty five million each buy one new share at ten, half price. | 85M new shares at $10 | A queue of holders swaps coupons and $10 bills for new share certificates |
| 6 | Now a hundred and eighty five million shares. Your fifteen million is eight percent, worth about two thirty, not three hundred. | 15M / 185M = 8% / $300M to $231M | The wheel redraws with 185M; the raider's slice is 8%; his $300M tag drops to $231M (the payoff circled) |
| 7 | Your turn: what if the pill only gives one new share for every two? Comment below, and follow for a new interview question every day. | 1 new share per 2 held? | The coupons halve; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 42.5M new shares at $10; 142.5M shares; the raider holds about 10.5%, worth about $255M.
- Bonus comment: so what does a raider actually do when a pill is in place? (Negotiate with the board, or try to
  replace it; the pill is there to force that conversation.)

## Caption

```text
Superday in 40s #N: you cross 15% and your stake shrinks to 8%. You never sold a share. How?

A poison pill, or shareholder rights plan. In the "flip-in" kind, once someone buys past the trigger without the board's approval, every other shareholder gets the right to buy new shares at a big discount. The buyer is left out.

Our example: 100M shares at $20, a $2B company. You hold 15M.

The other 85M shares each buy one new share at $10, half price. That's 85M new shares and $850M of new cash.

Now: 185M shares, worth $2.85B in total, about $15.41 each.
Your stake: 15M / 185M = 8.1%, worth about $231M. You paid $300M.

The point isn't to hurt you. It's to make you sit down with the board.

Real pills differ in the details. Our company and numbers are made up, and we assume the market values the company at its old worth plus the new cash.

Your turn: one new share for every two held. Your stake and its value?

Send this to a friend who wants to work in M&A.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: a pill is in place. What does the would-be buyer actually do next?

(Answer: negotiate with the board for an agreed deal, or try to replace the board. The pill is there to force that
conversation.)

## Sources (opened 13 Dec 2026)

- Corporate Finance Institute, "Poison Pill": the flip-in "entitles existing shareholders to acquire shares of the
  company at a significant discount", effective "for all target shareholders, excluding the potential acquirer"; the
  acquirer's "ownership will be diluted to unacceptable levels"; pills are "used to force the acquirer to negotiate";
  examples of a 15% trigger and a 50% discount. https://corporatefinanceinstitute.com/resources/valuation/poison-pill/
- Our company and numbers (100M shares, $20, 15M, one share per share at $10) are invented; no real company's plan is
  described.

## Numbers check

`python3 docs/scripts/bank/checks/sb-poison-pill.py`
