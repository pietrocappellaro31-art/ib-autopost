# A March year end: $100M of EBITDA, then $120M. The calendar year: $100M, $110M or $115M?

- Slug for the daily run: sb-calendarize
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, trading comps (calendarization of a non-December fiscal year)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 119 spoken words in 8 lines, about 46 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (a wall calendar of twelve months that slides against a second one shifted by three)

## Hook (frame 0)

Spoken: "March year end: a hundred million of EBITDA, then a hundred and twenty. But your calendar year?"

On screen: `Year ends March` / `$100M, then $120M` / `Calendar year?`

Why this hook: two amounts in frame 0 and a third number the viewer has to find, a comps question every analyst meets
in week one. 17 words; hookscore 58.0 OK (weakest: length). The house record on two-amount hooks (#14, 21.4 s average
watch) outweighs the tool here. Watch its 3-second hold: it is the most technical opening in this run.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | March year end: a hundred million of EBITDA, then a hundred and twenty. But your calendar year? | Year ends March / $100M, then $120M / Calendar year? | A wall calendar flips to MARCH and stops; two folders slide onto the table: FY to Mar 2026 $100M, FY to Mar 2027 $120M |
| 2 | Your other peers run January to December. Use the hundred and you mix years. | Peers: Jan to Dec / $100M? (struck) | Four other folders on the table, all stamped JAN to DEC; the $100M folder is pushed in with them and a red line strikes it |
| 3 | Average the two to a hundred and ten? Also wrong. | $110M? (struck) | The two folders are squashed together into "110", which is struck |
| 4 | Calendar twenty twenty six: three months fall in the year to March twenty twenty six, nine in the next. | Jan to Mar: 3 months / Apr to Dec: 9 months | A strip of twelve month tiles (Jan to Dec 2026); the first three light in the first folder's colour, the other nine in the second's |
| 5 | Three twelfths of a hundred: twenty five. Nine twelfths of a hundred and twenty: ninety. | 3/12 x 100 = 25 / 9/12 x 120 = 90 | Coins pour from each folder in proportion: 25 from the first, 90 from the second |
| 6 | Calendar year EBITDA: a hundred and fifteen million. | 25 + 90 = $115M | The two piles join on one tray marked CY2026 $115M (the payoff circled) |
| 7 | At one point one five billion, that's ten times, not eleven and a half. | EV $1.15B / 115 = 10x, not 11.5x | A price tag $1.15B hangs over the tray; "11.5x" swings in and is struck, "10x" settles |
| 8 | Your turn: the year ends in June instead. What's the number? Comment below, and follow for a new interview question every day. | Year ends June? | The calendar flips to JUNE; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: June year end: 6/12 x 100 + 6/12 x 120 = 50 + 60 = $110M (here the average is right, and only here).
- Bonus comment: September year end: 9/12 x 100 + 3/12 x 120 = 75 + 30 = $105M.

## Caption

```text
Superday in 40s #N: March year end. $100M of EBITDA, then $120M. What's the calendar-year number?

Your other peers report January to December. This one runs April to March, so its years don't line up with theirs.

Using $100M mixes up the periods. Averaging to $110M is also wrong.

Calendar 2026 has 3 months (January to March) in the fiscal year to March 2026, and 9 months (April to December) in the year to March 2027.

3/12 x $100M = $25M
9/12 x $120M = $90M
Calendar 2026 EBITDA: $115M.

At an enterprise value of $1.15B, that's 10x, not 11.5x. One fiscal-year mismatch and your comps are off by a turn and a half.

Our company and numbers are invented; the method is the standard weighting.

Your turn: the year ends in June instead. What's the number? Tell me below.

Send this to the friend who's building their first comps sheet.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #finance
```

## Bonus comment

Bonus: what if the year ends in September?

(Answer: 9/12 x 100 + 3/12 x 120 = $105M.)

## Sources (opened 13 Dec 2026)

- Wall Street Prep, "Calendarization": "Calendarized Revenue = [Month x FYA Revenue / 12] + [(12 - Month) x NFY Revenue
  / 12]", where Month is the fiscal year-end month; their example, a September year end, weights 9/12 of $80m and 3/12
  of $100m: $60m + $25m = $85m. https://wallstreetprep.com/knowledge/calendarization
- Our numbers ($100M, $120M, $1.15B) are an invented company. For a March year end (Month = 3) the formula gives 3/12 of
  the fiscal year to March 2026 and 9/12 of the year to March 2027, as in the script.

## Numbers check

`python3 docs/scripts/bank/checks/sb-calendarize.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 58.0 OK (weakest: length); drafts "Its year ends in March. Is its
calendar-year EBITDA a hundred million, or a hundred and fifteen?" 35.4 WEAK (no stake word, answer in the hook);
"Your peer's year ends in March. Use a hundred million and your comps are wrong. Why?" 42.9 WEAK (payload late).
