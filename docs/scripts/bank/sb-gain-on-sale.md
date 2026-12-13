# Sold a machine for $50M: operating cash flow up $20M, or $0?

- Slug for the daily run: sb-gain-on-sale
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting, the cash flow statement (indirect method)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S1
- Length: 112 spoken words in 7 lines, about 43 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: factory (reel_film factory set: the machine is a prop that gets wheeled out)

## Hook (frame 0)

Spoken: "Your machine sells at a twenty million gain. Operating cash flow: up twenty, or not a cent?"

On screen (hook band 230 to 650): `Machine sold` / `Gain: $20M` / `Cash from ops: +$20M or $0?`

Why this hook: two amounts and a choice in 17 words, spoken to "you", the shape of #14 (21.4 s average watch, our best) and the two-amount
hook trial that tied its original on 9 Dec. The $50M price waits for line 3 so the hook keeps one clash. Alternative (scored below): "You book a twenty million gain, but your cash from operations doesn't move. Twenty, or zero?" (it gives the answer away).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your machine sells at a twenty million gain. Operating cash flow: up twenty, or not a cent? | Machine sold / Gain: $20M / Cash from ops: +$20M or $0? | A factory floor; a CFO character watches a big press machine roll out on a forklift; a SOLD tag swings on it; a cheque for $50M slides into her hand |
| 2 | Most people say up twenty. That's wrong. | +$20M (struck in red) | "+$20M" chalked on a board, then struck through with a red slash and a thud |
| 3 | It sat on the books at thirty million. Sold for fifty, that's a twenty million gain. | Book value $30M / Price $50M / Gain $20M | A ledger page: the machine's line reads $30M; the $50M cheque lands beside it; the $20M gap fills in green |
| 4 | Net income goes up twenty. But operating cash flow starts from net income, so the gain is taken back out. | Net income +$20M / Less gain -$20M | The cash flow statement as a big sheet on the board: "Net income +20" inked, then a hand writes "Less: gain on sale (20)" under it |
| 5 | Why? The fifty million isn't from running the business. It's from selling equipment. It goes in investing. | Investing +$50M | Three labelled drawers (OPERATING, INVESTING, FINANCING); the cheque flies into INVESTING, the drawer shuts |
| 6 | So operating cash flow: up zero. Investing: up fifty. Same cash, a different line. | Operating: $0 / Investing: +$50M | The two drawers open side by side: OPERATING shows 0, INVESTING shows +50; the board circles $0 (the payoff) |
| 7 | Your turn: what if it sold for twenty million instead? Comment below, and follow for a new interview question every day. | Sold for $20M? | The forklift reverses, a new tag "$20M?" swings on; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: sold for $20M. Loss $20M - $30M = -$10M; net income -$10M, the loss is added back (+$10M), so operating cash
  flow moves $0 again; investing +$20M.
- Bonus comment: the machine cost $100M and had $70M of depreciation. What's its book value? ($30M)

## Caption

```text
Superday in 40s #N: Sold a machine for $50M at a $20M gain. Does operating cash flow go up $20M, or $0?

Most people say up $20M. That's wrong.

The machine sat on the books at $30M. Sell it for $50M and you book a $20M gain, so net income goes up $20M.

But the cash flow statement (indirect method) starts from net income, and the gain isn't cash from running the business. So it's taken back out: -$20M in operating. The whole $50M you got paid shows up in investing.

Operating cash flow: $0. Investing: +$50M. Same cash, just a different line. Interviewers love this one because it checks whether you know where each line comes from.

(Our example: an invented company, before tax. Accounting Coach on gains: "shown as a deduction from the net income" in operating, proceeds "a positive amount in the investing activities section.")

Your turn: what if it sold for $20M instead? Tell me below.

Send this to a friend who's still learning the cash flow statement before a superday.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

The daily run puts the series number in place of #N and the day's track in the Music line.

## Bonus comment

Bonus: the machine cost $100M and had $70M of depreciation by the sale. What was its book value?

## Sources (opened 13 Dec 2026)

- Accounting Coach, "Gains and proceeds from the sale of assets": the gain is "shown as a deduction from the net income
  reported in the operating activities section"; the proceeds are "reported as a positive amount in the investing
  activities section". https://www.accountingcoach.com/blog/gains-proceeds-assets
- Everything else is our arithmetic on an invented company; tax is left out on purpose (the line on screen and the
  caption say "before tax").

## Numbers check

`python3 docs/scripts/bank/checks/sb-gain-on-sale.py` (book value, gain, the operating add-back, investing, the close
and the bonus, plus the house rules).

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 54.4 OK (weakest: length, 16 words); alternative 67.3 OK but it
says the answer ("doesn't move") in frame 0, against the standard's "never give the answer in the first 10 s"; first
draft "Sold a machine for fifty million. Twenty million gain. ..." 36.7 WEAK (no "you", no stake word).
