# A stock drops from $60 to $40 and you make $20: short selling, like you're 5, then like a VP

- Slug for the daily run: sb-eli5-short
- Kind: format trial, eli5-then-vp (slot D, 15:30 ET, a Trial Reel)
- Format: #14 "Explain like I'm 5, then like a VP", 19 to 21 Jan 2027. Suggested: day 1 (19 Jan).
- Family: markets, short selling (borrow, sell, buy back; costs and unlimited loss)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (90 to 120 words)
- Suggested set: Look 1 crayon style: two kids and a trading card; look 2 the boardroom set: a share certificate, a price screen, a loan slip
- Neighbours: New: no Reel or bank script covers short selling.

## Hook (frame 0)

Spoken: "A stock drops from sixty to forty, and you actually make twenty. How?"

On screen: `$60 to $40` / `You make $20?`

Why this hook: the inversion (a fall that pays you), the two prices in frame 0; 78.0 STRONG.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A stock drops from sixty to forty, and you actually make twenty. How? | $60 to $40 / You make $20? | A price line falls from 60 to 40; a coin labelled +$20 drops into your hand |
| 2 | Like you're five. You borrow your friend's card, and sell it for sixty dollars. | LIKE YOU'RE 5 / Borrow. Sell: $60 | Crayon style: a kid hands over a trading card; another kid pays $60 |
| 3 | Next week the same card costs forty. You buy one, give it back, and keep twenty. | Buy back: $40 / Keep $20 | Crayon: the card is bought for $40 and handed back with a smile; $20 left in your pocket |
| 4 | Now like a VP. Your broker lends you shares, you sell at sixty and buy back at forty. | LIKE A VP / Sell $60, buy back $40 | Boardroom set: a loan slip "100 shares", a SELL ticket at 60, a BUY ticket at 40 |
| 5 | Twenty a share, before costs. You pay interest on the loan, and any dividend goes to the lender. | +$20 a share / - interest / - dividends | The $20 shrinks a little as two small bills peel off it |
| 6 | And if it climbs to eighty, you lose twenty. A price can keep rising, so the loss has no ceiling. | At $80: -$20 / Loss: no ceiling | The price line turns up and runs off the top of the frame |
| 7 | Same stock goes to a hundred. What did you lose? Comment, and follow for a new interview question every day. | $100? | The line stops at 100, the question hangs; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: the stock goes to $100: you lose $40 a share before costs (100 - 60), not answered on screen.
- Bonus comment: the stock pays a $1 dividend while you're short, and you close at $40. What's left? ($20 - $1 = $19 a share, before interest and commissions.)

## Caption

```text
Explain like I'm 5, then like a VP: a stock drops from $60 to $40, and you make $20. That's short selling.

Like you're 5: you borrow your friend's card, sell it for $60, buy the same card next week for $40, hand it back and keep $20.

Like a VP: your broker lends you the shares. You sell at $60 and buy back at $40, so you make $20 a share before costs. The SEC's investor site says you'll pay interest on that loan, you're subject to margin rules, and if the stock pays a dividend you pay it to the lender.

The catch? If it rises to $80, you lose $20. A stock can keep rising, so investor.gov says the possible loss is unlimited.

Your turn: it goes to $100. What did you lose?

($60, $40 and $80 follow the SEC's own example; this is not advice to short anything.)

Send this to a friend who still thinks you can only make money when prices go up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #finance #stockmarket #ibinterview
```

## Bonus comment

Bonus: the stock pays a $1 dividend while you're short, and you close at $40. What's left per share?

## Sources (opened 14 Dec 2026)

- SEC investor.gov, Investor Bulletin: An Introduction to Short Sales: "A short sale generally involves the sale of a stock you do not own (or that you will borrow for delivery)."; the Company A example: borrows at $60, profits $20 if it falls to $40, a $20 loss at $80, "minus transaction costs such as commissions and fees"; "shorting a stock leaves an investor open to the possibility of unlimited losses"; "your brokerage firm will charge you interest on the loan, and you are subject to the margin rules."; "If the stock you borrow pays a dividend, you must pay the dividend to the person or firm making the loan." https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales
- The trading-card version is ours.

## Numbers check

`python3 docs/scripts/bank/checks/sb-eli5-short.py`
