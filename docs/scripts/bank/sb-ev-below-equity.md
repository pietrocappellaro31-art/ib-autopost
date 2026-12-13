# Shares worth $500M, the business only $300M: how?

- Slug for the daily run: sb-ev-below-equity
- Kind: main, "Superday in 40s" (slot A or B)
- Family: enterprise value (equity value to EV, cash)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 118 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (a safe full of cash behind the company's front door)

## Hook (frame 0)

Spoken: "Your shares are worth five hundred million. But your business is only worth three hundred. How?"

On screen: `Shares: $500M` / `Business: $300M` / `How?`

Why this hook: two amounts that look impossible together and a one-word question, 16 words; the same shape as #6
("A company raises $100M. Enterprise value goes up $0. Why?", 1,410 reach, 13 saves). Different mechanism from #6
(that one was new cash from a share issue; this one is cash already on the balance sheet) and the close goes to
negative EV, a favourite follow-up.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your shares are worth five hundred million. But your business is only worth three hundred. How? | Shares: $500M / Business: $300M / How? | A shop front with a big price board: SHARES $500M; behind it a second board, BUSINESS $300M, swings down on chains |
| 2 | Most people say that's impossible. The business can't be worth less than its shares. It can. | Impossible? (struck) | The word IMPOSSIBLE stamped on the board, then crossed out |
| 3 | Enterprise value is the business alone: shares, plus debt, minus cash. | EV = shares + debt - cash | The formula inked across the board, each term lighting as it's said |
| 4 | This company has no debt, and two hundred million of cash sitting in the bank. | Debt: $0 / Cash: $200M | The camera dollies into the back room: an open vault stacked with cash bundles, a tag $200M; an empty hook labelled DEBT $0 |
| 5 | Buy every share for five hundred, and you get that two hundred back. So the business costs you three hundred. | $500M - $200M = $300M | A buyer pays $500M across the counter; the vault door opens and $200M rolls back to the buyer on a cart |
| 6 | Five hundred, plus zero debt, minus two hundred cash. Enterprise value: three hundred million. Less than the shares. | EV = 500 + 0 - 200 = $300M | The formula fills in with the numbers; $300M circled (the payoff) |
| 7 | Your turn: what if it held six hundred million of cash? Comment below, and follow for a new interview question every day. | Cash: $600M? | The vault's tag flips to $600M?; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: cash $600M gives EV = 500 + 0 - 600 = -$100M. Negative enterprise value: the cash alone is worth more than the
  shares.
- Bonus comment: the same company also owes $100M of debt, cash still $200M, shares still $500M. EV = 500 + 100 - 200
  = $400M. (Not "it borrows $100M": borrowing adds the same $100M to cash, so EV would not move. Keep the wording below.)

## Caption

```text
Superday in 40s #N: Your shares are worth $500M. But your business is only worth $300M. How?

Most people say that's impossible. It isn't.

Enterprise value is what the business alone is worth: shares, plus debt, minus cash (the simple version, before preferred stock, minority interest and the rest).

This company has no debt and $200M of cash in the bank. Buy every share for $500M and that $200M comes with it, so the business itself costs you $300M.

$500M + $0 - $200M = $300M of enterprise value. Less than the shares.

(Our example: an invented company. Breaking Into Wall Street works the same idea with a $30M market cap, no debt and $35M of cash: "Its Enterprise Value is, therefore, negative $5 million.")

Your turn: what if it held $600M of cash? Tell me below.

Send this to the friend who says EV is always bigger than the market cap.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: same company, but it also owes $100M of debt (cash still $200M). What's the enterprise value?

(Answer: 500 + 100 - 200 = $400M.)

## Sources (opened 13 Dec 2026)

- Breaking Into Wall Street, "Can Enterprise Value Be Negative?": "Suppose a company has a market cap (Current Equity
  Value) of $30 million, no Debt, and Cash of $35 million ... Its Enterprise Value is, therefore, negative $5 million."
  https://breakingintowallstreet.com/kb/equity-value-enterprise-value/negative-enterprise-value
- Our numbers ($500M, $200M, $600M) are an invented company; the formula is the simplified bridge (equity + debt -
  cash), said as such in the caption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-ev-below-equity.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 62.1 OK (weakest: frontload); first draft "Your shares are worth
five hundred million. Your whole business, three hundred million. How?" 47.1 WEAK (no stake word).
