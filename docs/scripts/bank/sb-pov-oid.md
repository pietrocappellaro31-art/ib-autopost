# You lend $100M at 10% but pay out only $98M: still earning 10%?

- Slug for the daily run: sb-pov-oid
- Kind: format trial, pov-interview (slot D, 15:30 ET, a Trial Reel)
- Format: #1 "POV: the interview room", 11 to 13 Dec 2026. A spare for day 3 (13 Dec) if sb-pov-prepaid is not taken,
  else for the day-91 remix (format 30) should POV be one of the two best.
- Family: debt, original issue discount (OID) and the lender's real return
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (85 to 115 words; about 42 s at our narrator's pace plus the 0.8 s silence)
- Suggested set: the POV interview room (a leveraged finance desk feel: a loan term sheet on the table)

## Hook (frame 0)

Spoken (the interviewer, to camera): "You lend a hundred million at ten percent, but pay out only ninety eight. Still
earning ten percent?"

On screen: `Loan: $100M at 10%` / `You pay out $98M` / `Still 10%?`

Why this hook: a yes/no that most people answer "yes" too fast, with three numbers the viewer can check in their head.
Debt questions are new to the trial (days 1 and 2 were valuation and working capital), so it also widens the test.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | You lend a hundred million at ten percent, but pay out only ninety eight. Still earning ten percent? | Loan: $100M at 10% / You pay out $98M / Still 10%? | She slides a term sheet across: FACE $100M, RATE 10%, PRICE 98; hold 0.8 s of silence |
| 2 | Most candidates say yes: the rate is ten percent. Here's the answer that wins. | 10% (struck) | Your hand writes "10%" on the notepad; a red line strikes it |
| 3 | Step one: what you pay out. Ninety eight million today. | Step 1: Out $98M | Notepad close: a stack of notes leaves your side of the desk, "$98M" inked |
| 4 | Step two: what comes back in a year. The full hundred, plus ten percent interest on it. One hundred ten. | Step 2: Back $100M + $10M = $110M | A year-strip slides by; the stack returns bigger, "$110M" inked |
| 5 | Step three: you made twelve million on ninety eight. About twelve point two percent, not ten. | Step 3: $12M / $98M = 12.2% | "$110M - $98M = $12M" written, then "12.2%" circled in green |
| 6 | That two million gap is the original issue discount. It works like extra interest. | OID: $2M | The $2M gap between 98 and 100 lights up, tagged OID |
| 7 | Your turn: you pay out ninety five instead. What do you earn? Comment below, and follow for a new interview question every day. | Pay out $95M? | She crosses out 98 and writes 95; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: pay out $95M, get $110M back: $15M / $95M = about 15.8%.
- Bonus comment: pay out $99M? ($11M / $99M = about 11.1%.)

## Caption

```text
POV: your interviewer asks, "You lend $100M at 10%, but pay out only $98M. Are you still earning 10%?"

Most candidates say yes. The rate's 10%, right?

Here's the answer that wins.

1. You pay out $98M today.

2. A year later you get back the full $100M, plus 10% interest on the $100M. That's $110M.

3. $110M - $98M = $12M of profit on $98M. About 12.2%. Not 10.

That $2M gap between what you paid out and what you get back is the original issue discount (OID), and for the lender it works just like extra interest.

(Our example: a one-year loan, interest on the full face value, no fees, no default. CFI: an OID instrument is "sold at a lower value than face value"; "on maturity, the face value is paid out," and the difference "is effectively the interest paid by the borrower.")

Would you have said 10%? Your turn: pay out $95M instead. What do you earn?

Send this to a friend who wants leveraged finance.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #leveragedfinance #finance
```

## Bonus comment

Bonus: you pay out $99M instead of $98M. What do you earn now?

## Sources (opened 13 Dec 2026)

- CFI, "Original Issue Discount": OIDs "are sold at a lower value than face value when issued"; "on maturity, the face
  value is paid out to the investor"; the difference "is effectively the interest paid by the borrower or issuer."
  https://corporatefinanceinstitute.com/resources/fixed-income/original-issue-discount
- The loan, the 98 price, the one-year term and interest on face are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-pov-oid.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "You lend a hundred million at ten percent but pay out only ninety eight.
Ten percent, or more?" 55.8 OK (weakest: length). Chosen: the yes/no form, 18 spoken words.
