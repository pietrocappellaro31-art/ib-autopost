# $300M becomes $900M, the fund gets 2.8x, not 3x: why?

- Slug for the daily run: sb-mgmt-pool
- Kind: main, "Superday in 40s" (slot A or B)
- Family: LBO, returns (the management option pool)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 115 spoken words in 7 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (the fund's pile of share certificates, a CEO and her team at a side table with a smaller stack of option slips, an exit door five years down a corridor)
- Near neighbours: sb-irr-moic and sb-dividend-recap (fund returns); #4 (the paper LBO price). This one is the first
  script where someone else takes a slice of the fund's gain.

## Hook (frame 0)

Spoken: "You turn three hundred million into nine hundred, but only get two point eight times. Why?"

On screen: `$300M in, $900M out` / `You get 2.8x, not 3x?`

Why this hook: the page's LBO Reels hold and get saved (#4, 16 saves, 5 shares); a missing slice of money with a "why?"
16 words; hookscore 67.3 OK (weakest: address; "you" is the fund).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You turn three hundred million into nine hundred, but only get two point eight times. Why? | $300M in, $900M out / You get 2.8x, not 3x? | A fund partner pushes a $300M crate into the vault; five years on it comes out as $900M; his counter reads 2.8x and blinks |
| 2 | Fees? Taxes? That's where most people look. | Fees? Taxes? (struck) | He searches an invoice and a tax form; both tags are struck |
| 3 | But the CEO's team got options: one for every ten shares the fund holds. | Fund 100M shares / Team 10M options | At a side table the CEO and her team hold a stack of option slips, one for every ten certificates in the fund's pile |
| 4 | Their strike price is the fund's own price, three dollars. So they only win if the fund wins. | Strike $3 = the fund's price | A price tag of $3 is pinned on both piles at once |
| 5 | At exit, each share is worth nine. Ten million options, six dollars each: sixty million to management. | ($9 - $3) x 10M = $60M | The exit door opens; the share price board reads $9; the team's slips turn into $60M |
| 6 | Nine hundred minus sixty: eight forty, two point eight times. Over five years, about twenty three percent a year, not twenty five. | $840M / $300M = 2.8x / IRR ~23%, not ~25% | The $900M crate gives up $60M; the counter settles on 2.8x and 23% (the payoff circled) |
| 7 | Your turn: what if the pool were fifteen million options? Comment below, and follow for a new interview question every day. | 15M options? | The team's stack grows; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 15M x $6 = $90M; $900M - $90M = $810M; 2.7x.
- Bonus comment: why set the strike at the fund's own price rather than at $0? (At $0 the team would get $30M even if the
  share price never moved; at $3 they gain only when the fund does.)

## Caption

```text
Superday in 40s #N: you turn $300M into $900M, but only get 2.8x, not 3x. Where did $60M go?

To the CEO and her team.

At the deal you bought 100M shares at $3. Management got options on 10M shares, one for every ten you hold, with a strike price of $3, the same price you paid. So they don't gain unless you do.

Five years later? $9 a share.

Options: 10M x ($9 - $3) = $60M to management.
You: $900M - $60M = $840M, or 2.8x.
Return: about 23% a year over five years instead of about 25%.

Why would a fund hand over $60M? Because the people running your company now get rich only if you do, and that's how you get a CEO to think like an owner for five long years.

We've simplified: the options are paid out at the exit price. The pool size and numbers are made up.

Your turn: what if the pool were 15M options?

Send this to a friend who's recruiting for private equity.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #privateequity #ibinterview #finance
```

## Bonus comment

Bonus: why give management a $3 strike instead of free shares?

(Worked: 10M free shares would pay 10M x $9 = $90M at this exit, and 10M x $3 = $30M even if the price never moved;
with a $3 strike they get $60M here and $0 unless the value rises.)

## Sources (opened 13 Dec 2026)

- Breaking Into Wall Street, "Management Rollover vs. Management Option Pool in Leveraged Buyouts": management "does not
  get any shares in the upfront deal"; the exercise price is "typically set equal to the offer price per share in the
  initial deal"; management's gain at exit is deducted from the sponsor's proceeds and the sponsor's IRR falls (their
  example uses a 10% pool as an assumption).
  https://breakingintowallstreet.com/kb/leveraged-buyouts-and-lbo-models/management-rollover-vs-management-option-pool/
- Our numbers ($300M, 100M shares at $3, 10M options, $9, five years) are invented; options settled for their gain at
  the exit price is our simplification (said in the caption).

## Numbers check

`python3 docs/scripts/bank/checks/sb-mgmt-pool.py`
