# A $150M sale, but $50M only if profit doubles: what's it worth?

- Slug for the daily run: sb-earnout
- Kind: main, "Superday in 40s" (slot A or B)
- Family: M&A, deal structure (the earnout, contingent consideration)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 117 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (a signing table, a cheque for $100M, a sealed envelope of $50M on a clock set three years ahead, a dice cup)

## Hook (frame 0)

Spoken: "You sell for a hundred and fifty million. But fifty only comes if profit doubles. Worth what?"

On screen: `$150M deal?` / `$50M only if profit doubles`

Why this hook: the seller's stake ("you sell") and a headline number the film then cuts down; 17 words. hookscore 58.0
OK (weakest: length). Startup and founder money topics drew the page's most shares (#7, 9 shares; #12 liquidation
preference had the same "who gets what" shape).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You sell for a hundred and fifty million. But fifty only comes if profit doubles. Worth what? | $150M deal? / $50M only if profit doubles | A founder signs; a $100M cheque slides over; a $50M envelope is locked in a box with a clock on it |
| 2 | The headline says one fifty, so most people say one fifty. | $150M? (struck) | A newspaper headline $150M flies past; the tag is struck |
| 3 | But that fifty is an earnout. It's paid only if profit doubles within three years. | Earnout: $50M if profit doubles in 3 years | The clock on the box spins to year three; a profit bar has to reach a line at 2x |
| 4 | Say the chance is forty percent. Forty percent of fifty is twenty million. | 40% x $50M = $20M | A dice cup rolls; 4 of 10 tokens light up; the envelope shrinks to $20M |
| 5 | And it arrives in three years. At ten percent a year, twenty then is about fifteen today. | $20M / 1.1^3 = $15M | The envelope travels back along the clock, shrinking at each tick to $15M |
| 6 | So it's worth about a hundred and fifteen million today. The earnout settles a fight about the future. | $100M + $15M = $115M | The cheque and the small envelope stack: $115M (the payoff circled); buyer and seller shake hands across the box |
| 7 | Your turn: a seventy percent chance, paid in two years. What's the earnout worth today? Comment below, and follow for a new interview question every day. | 70%, 2 years / Worth? | The dice cup again, the clock set to two; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: 0.7 x $50M / 1.1^2 = $35M / 1.21 = about $29M (so the deal is worth about $129M today).
- Bonus comment: why would a buyer offer an earnout at all, rather than just pay less? (Buyer and seller disagree about
  the future; the earnout pays the seller's price only if the seller's forecast comes true.)

## Caption

```text
Superday in 40s #N: you sell for $150M. But $50M only comes if profit doubles. What did you really get?

Not $150M.

That $50M is an earnout: paid only if profit doubles within three years. Say there's a 40% chance. That's $20M in expectation.

It also arrives three years from now. At 10% a year, $20M then is $20M / 1.1^3, about $15M today.

So the deal is worth about $100M + $15M = $115M, not the $150M in the headline.

Why do deals use them? The buyer doesn't believe the seller's forecast, the seller won't take less, and an earnout lets each side bet on its own view, so the gap gets bridged without anyone backing down.

This is a simple way to value one. A real model would map out the profit paths. The chance, the rate and the company here are made up.

Your turn: 70% chance, paid in two years. What's the earnout worth today?

Send this to a founder friend before they sign anything.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: why would a buyer offer an earnout at all, instead of just paying $115M?

(Answer: the two sides disagree about the future. The earnout pays the seller's price only if the seller's forecast
comes true, so both can sign.)

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "Earn-outs in M&A": an earnout (contingent consideration) promises the seller future payments, on
  top of the upfront payment, if milestones such as EBITDA targets are met; it helps close the gap between what the
  target wants and what the buyer will pay. https://www.wallstreetprep.com/knowledge/earn-outs-ma/
- Our numbers ($100M, $50M, 40%, 10%, three years, 70%) and the company are invented. Valuing it as probability x
  amount, discounted, is our simplification (said in the caption).

## Numbers check

`python3 docs/scripts/bank/checks/sb-earnout.py`
