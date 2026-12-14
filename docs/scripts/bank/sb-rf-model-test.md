# Interviewer red flags: 3 in your modeling test (number one hides inside a formula)

- Slug for the daily run: sb-rf-model-test
- Kind: format trial, red-flags (slot D, 15:30 ET, a Trial Reel)
- Format: #21 "Interviewer red flags", 9 to 11 Feb 2027. Suggested: day 3 (11 Feb).
- Family: modeling tests (hard-codes, plugs, output first)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (90 to 120 words)
- Suggested set: a drawn spreadsheet grid (our own, no Excel branding) seen over the grader's shoulder; a red flag pole beside it; the formula bar shows `=B4*1.05`, then `=B4*(1+$C$2)` with C2 = 5%; a balance check row reading 0.5 then a typed plug turning it to 0; a timer running out over a sheet of empty tabs
- Neighbours: format #26 "Excel on screen" (24 to 26 Feb) will use a spreadsheet look too; keep this one about habits, that one about a calculation. No Reel has covered modeling tests.

## Hook (frame 0)

Spoken: "Three red flags in your two hour modeling test. Number one can cost you the offer."

On screen: `Modeling test` / `3 red flags` / `2 hours`

Why this hook: a test many candidates fear, the count, and a stake. Hookscore 67.3 OK (14 Dec) with "can"; 73.0 without it, but "costs you the offer" claims more than we can show. 16 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three red flags in your two hour modeling test. Number one can cost you the offer. | Modeling test / 3 red flags / 2 hours | A spreadsheet grid with a 2:00:00 timer; three folded red flags on a pole |
| 2 | Red flag one: numbers typed inside formulas. Revenue times one point oh five. | Flag 1: =B4*1.05 | Flag 1 rises; the formula bar zooms in on the 1.05 |
| 3 | Change growth and nothing moves. Put five percent in an input cell and point to it. | Input C2 = 5% / =B4*(1+$C$2) | The grader changes growth to 7%; the old row stays frozen; the fixed row updates |
| 4 | Red flag two: a plug. It won't balance, so you type a number to force it. | Flag 2: the plug | Flag 2 rises; the balance check reads 0.5, a typed -0.5 makes it 0 |
| 5 | That hides the mistake. Find the first year it breaks, then check the cash flow links. | Find year 1 of the gap / Check the links | The plug peels away; a magnifier walks the years until year 2 glows red at a broken link |
| 6 | Red flag three: time's up and there's no answer. No price, no return, just tabs. | Flag 3: no answer | Flag 3 rises; the timer hits 0:00 over a row of empty tabs |
| 7 | Build the output page first. A rough answer beats half a perfect model. | Output page first | A summary box at the top fills with a price and an IRR as the sheet builds under it |
| 8 | Which one's bitten you? Comment, and follow for a new interview question every day. | Which one? | The three flags line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: which one's bitten you?
- Bonus comment: your balance sheet is out by exactly the same amount every year. Where would you look first? (Something that hits one side once and is never reversed, like a missing link in the opening balance or a one-time item booked on only one statement; for the replies.)

## Caption

```text
Interviewer red flags: 3 in your modeling test.

1. Numbers typed inside formulas. Revenue = B4*1.05. The grader changes growth to 7% and your sheet doesn't move. Put the 5% in its own input cell and point every formula at it.

2. The plug. The balance sheet is out by 0.5, so you type -0.5 somewhere and call it balanced. It hides the mistake instead of fixing it. Find the first year the check breaks, then walk the cash flow links for that year.

3. Time runs out with no answer on the page. No price, no return, just tabs. Build the output page first and fill it as you go, because a rough answer at the top beats a beautiful half-finished model every time.

Which one's bitten you?

Send this to a friend with a modeling test this month.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #financialmodeling #ibinterview #excel
```

## Bonus comment

Bonus: your balance sheet is out by exactly the same amount in every year. Where do you look first?

## Sources (opened 14 Dec 2026)

- None needed for facts: modeling habits in our own words. No firm, test provider or statistic is named; "two hour" is an example length, not a claim about any firm's test. The formulas and the 0.5 gap are our example, checked in the check file.

## Numbers check

`python3 docs/scripts/bank/checks/sb-rf-model-test.py`
