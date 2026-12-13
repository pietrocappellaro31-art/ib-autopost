# 35 days: how long your cash is stuck (the cash conversion cycle)

- Slug for the daily run: sb-kt-cash-cycle
- Kind: format trial, kinetic-text (slot D, 15:30 ET, a Trial Reel)
- Format: #9 "Kinetic type, no character", 4 to 6 Jan 2027. Suggested: day 3 (6 Jan).
- Family: accounting, working capital (DIO + DSO - DPO)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 108 spoken words in 7 lines (see the check's output)
- Suggested set: Type only, no characters; type only: a day ruler from 0 to 75 that fills as each number is said; the 35-day gap in the key colour
- Neighbours: The 12 Dec POV trial moved collection days alone; this adds inventory and supplier days into the cycle.

## Hook (frame 0)

Spoken: "Thirty five days. That's how long your cash is stuck before it comes back."

On screen: `35 days`

Why this hook: opens on the number alone, then 'your cash is stuck'; 78.7 STRONG, the best hook of this batch.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Thirty five days. That's how long your cash is stuck before it comes back. | 35 days | 35 slams in, then 'days' and 'stuck' in the key colour |
| 2 | Count three numbers. Your stock sits on the shelf for forty five days. | Inventory: 45 days | A ruler draws from 0 to 45; 'INVENTORY' types along it |
| 3 | Then customers take thirty days to pay. Seventy five days from buying the stock to cash in hand. | + 30 days to collect = 75 | The ruler extends to 75; 'CASH IN' at the end |
| 4 | But you pay your suppliers after forty days. Until then, it's their money funding you. | Suppliers paid: day 40 | A red marker drops at day 40: 'CASH OUT' |
| 5 | Seventy five minus forty: thirty five days when your own cash is tied up. | 75 - 40 = 35 days | The stretch from 40 to 75 lights up and counts to 35 |
| 6 | That's the cash conversion cycle: inventory days, plus receivable days, minus payable days. | CCC = DIO + DSO - DPO | The formula builds; 45 + 30 - 40 = 35 types under it |
| 7 | Shorter is better. Pay suppliers in fifty days: what's the cycle? Comment, and follow for a new interview question every day. | Suppliers in 50 days? | The red marker slides to 50, unanswered; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: suppliers paid in 50 days (25 days; not answered on screen).
- Bonus comment: Inventory falls to 30 days too. Cycle now (with suppliers at 50)? (10 days (30 + 30 - 50).)

## Caption

```text
Just the numbers: 35 days. That's how long this company's own cash is stuck.

Your stock sits on the shelf for 45 days. Then your customers take 30 days to pay. So you see the cash 75 days after the stock arrives.

But you don't pay your suppliers until day 40. Until then, it's their money in your business.

75 - 40 = 35 days.

That's the cash conversion cycle: inventory days + receivable days - payable days, or DIO + DSO - DPO if you'd like the letters. CFI's rule of thumb is that shorter's better, and you should compare it with peers and with the company's own past.

Your turn. Suppliers get paid in 50 days instead of 40. What's the cycle now?

(45, 30 and 40 days are our example.)

Send this to a friend who thinks profit and cash are the same thing.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: Inventory falls to 30 days too. Cycle now (with suppliers at 50)?

## Sources (opened 13 Dec 2026)

- CFI, Cash Conversion Cycle: "Cash Conversion Cycle = DIO + DSO - DPO" (days inventory outstanding, days sales outstanding, days payable outstanding); the shorter the cycle the better; compare with peers and the company's own history. https://corporatefinanceinstitute.com/resources/working-capital/cash-conversion-cycle/
- The 45, 30 and 40 days are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-kt-cash-cycle.py`

Hook score (ig-reel hookscore.py, 13 Dec): 78.7 STRONG.
