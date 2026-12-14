# $8 a year before common shareholders get a cent: preferred stock, like you're 5, then like a VP

- Slug for the daily run: sb-eli5-preferred
- Kind: format trial, eli5-then-vp (slot D, 15:30 ET, a Trial Reel)
- Format: #14 "Explain like I'm 5, then like a VP", 19 to 21 Jan 2027. Suggested: day 2 (20 Jan).
- Family: capital structure, preferred stock (fixed dividend, paid first, missed payments made up, no vote)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (90 to 120 words)
- Suggested set: Look 1 crayon: a lemonade stand and a queue of friends for the cookie jar; look 2 boardroom: a payment queue on a whiteboard (bondholders, preferred, common)
- Neighbours: The 9 Dec Reel (liquidation preference, a VC term) and the 9 Dec waterfall are about who is paid in a sale or a bankruptcy; this one is the yearly dividend queue. sb-tier-funding (27 Jan) ranks preferred by cost; keep a week apart.

## Hook (frame 0)

Spoken: "You get eight dollars a year, before common shareholders get a cent. What are you holding?"

On screen: `$8 a year` / `paid before common`

Why this hook: a payout you get first, and the riddle "what are you holding?"; 63.7 OK on hookscore (longest hook of the batch; the line is the format's promise, kept).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You get eight dollars a year, before common shareholders get a cent. What are you holding? | $8 a year / paid before common | A queue at a cash window; you are second in line, a crowd behind you |
| 2 | Like you're five. The lemonade stand pays you eight dollars every year, before your friends get any. | LIKE YOU'RE 5 / You: $8 first | Crayon: a jar of coins; eight go to you, then the rest are shared |
| 3 | A bad year? Your eight waits, and you're still paid first next year. | Missed? Paid first later | Crayon: an IOU note for $8 sits on top of the jar |
| 4 | Now like a VP. Preferred stock: a fixed dividend tied to par, here eight percent on a hundred. | LIKE A VP / 8% x $100 par = $8 | Boardroom: a certificate "$100 par, 8%"; $8 stamps beside it |
| 5 | Usually no vote. In bankruptcy it's paid after bondholders, before common. | No vote / Bonds, then preferred, then common | A three-step queue on the whiteboard; a crossed-out ballot box |
| 6 | Miss two years, and with cumulative preferred the sixteen owed comes first, plus this year's eight. | Missed: $16 / + this year $8 = $24 first | Two IOUs stack, a third $8 joins; common shareholders wait behind a rope |
| 7 | Miss three years instead. What's owed before common gets anything? Comment, and follow for a new interview question every day. | 3 missed? | Three IOUs on the table, the total hidden; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: three years missed: $24 owed plus this year's $8 = $32 a share before common gets a dividend (cumulative), not answered on screen.
- Bonus comment: the same preferred is NOT cumulative. Two years missed, how much must be paid first this year? ($8: missed non-cumulative dividends are not made up.)

## Caption

```text
Explain like I'm 5, then like a VP: you get $8 a year, before common shareholders get a cent. That's preferred stock.

Like you're 5: the lemonade stand pays you $8 every year before your friends get any. Bad year? Your $8 waits, and you're still first in line next year.

Like a VP: preferred usually pays a fixed dividend tied to par, so 8% on $100 of par is $8 a year. Fidelity's guide says preferred holders are paid before common, usually give up the vote, and in bankruptcy are paid after bondholders but before common shareholders. Missed payments have to be made up before common gets anything (that's the cumulative kind).

So miss 2 years and it's $16 owed plus this year's $8: $24 a share before common sees a dividend.

Your turn: miss 3 years. What's owed first?

(8% and $100 of par are our example.)

Send this to a friend who thinks every share is the same.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #finance #ibinterview #stocks
```

## Bonus comment

Bonus: same stock, but NOT cumulative. Two years missed. What has to be paid first this year?

## Sources (opened 14 Dec 2026)

- Fidelity Learning Center, Preferred stock: "Preferred shareholders always receive dividends and asset payouts before holders of common shares."; "any missed payments to preferred shareholders must be made up before common shareholders are allowed to receive anything."; in bankruptcy, claims are "paid before those of common stockholders but after bondholders"; "preferred shareholders give up voting rights"; preferred stocks "typically pay a fixed dividend rate tied to their par value." https://fidelity.com/learning-center/trading-investing/preferred-stock
- "Cumulative" is the standard name for preferred whose missed dividends are made up (the investor.gov glossary entry "cumulative preferred stock" exists, but its text did not load this run). The non-cumulative bonus answer is the definition's converse; the daily run can drop the bonus if it wants a source for it.
- 8%, $100 par and the missed years are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-eli5-preferred.py`
