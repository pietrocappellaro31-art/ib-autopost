# Your recruiting timeline: a sophomore in February, with summer 2028 applications maybe open

- Slug for the daily run: sb-tl-sophomore
- Kind: format trial, timeline (slot D, 15:30 ET, a Trial Reel)
- Format: #22 "Your recruiting timeline", 12 to 14 Feb 2027. Suggested: day 1 (12 Feb).
- Family: recruiting (timing for junior-summer internships, a month-by-month plan)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (90 to 125 words)
- Suggested set: a calendar strip from February to June across the frame; a marker walks it month by month, each month dropping one drawn task card (a target list and a sheet; a phone with two calls; a stack of flash cards; a mock interview desk); a small "last cycle: 1 Jan 2026" pin at the start
- Freshness: the dates rest on Cornell Career Services' post about last cycle (summer 2027 applications, many opened 1 Jan 2026) and Yale's sophomore overview for summer 2028. Before rendering, the daily run checks one or two firms' own careers pages for summer 2028 analyst programmes: if they are open, say "are open at firms like ..." only with the firm's own page opened in that run; if not, keep "may be open" as written.
- Neighbours: sb-tl-junior and sb-tl-superday-week (days 2 and 3); the 4 Dec Goldman applications Reel (#1) is a cousin (that one was one firm's page; this is the whole calendar).

## Hook (frame 0)

Spoken: "Sophomore? Don't wait for fall. Your summer twenty twenty eight applications may be open now."

On screen: `Sophomore?` / `Summer 2028 apps` / `may be open now`

Why this hook: names the viewer, a stake (waiting too long) and a date. Hookscore 69.4 OK (14 Dec), up from 54.0 for the version without "you" and "don't"; 15 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Sophomore? Don't wait for fall. Your summer twenty twenty eight applications may be open now. | Sophomore? / Summer 2028 apps / may be open now | A calendar strip slides in; a "fall" card is pulled back to February |
| 2 | Last cycle, many firms opened summer twenty twenty seven applications on January first, twenty twenty six. That's from Cornell's career office. | Last cycle: many opened 1 Jan 2026 (Cornell) | A pin drops on 1 Jan 2026 on a ghosted strip behind the live one |
| 3 | If this cycle runs the same way, you're applying now, not next fall. | Same pattern = apply now | The ghost strip slides forward a year and lines up with the live one |
| 4 | February: list your target firms, set job alerts, and track every deadline in one sheet. | Feb: list, alerts, 1 sheet | The marker stops on Feb; a list and a one-sheet tracker drop in |
| 5 | March: two networking calls a week. Alumni first. | Mar: 2 calls a week | Mar; a phone rings twice; a school pennant (invented) on the first caller |
| 6 | April: technicals every day. Accounting, then enterprise value, then a DCF. | Apr: accounting, EV, DCF | Apr; three flash card stacks in that order |
| 7 | May and June: mock interviews. Applications are rolling, and interviews can come right after you apply. | May to Jun: mocks / Rolling: interviews come fast | May and June; an application sends and a calendar invite pops back almost at once |
| 8 | Check each firm's own careers page for its dates. Save this, and follow for a new interview question every day. | Check each firm's page / Save this | The whole strip glows; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: save this.
- Bonus comment: how many firms are on your list right now? (No answer; a prompt to comment a number.)

## Caption

```text
Your recruiting timeline: you're a sophomore, it's February, and summer 2028 applications may already be open.

Why we think so: last cycle, Cornell's career office wrote that many firms opened summer 2027 applications on January 1, 2026. If this cycle runs the same way, you're applying now, not next fall.

Our month-by-month plan:
February: list your target firms, set job alerts, track every deadline in one sheet.
March: 2 networking calls a week. Alumni first.
April: technicals daily. Accounting, then enterprise value, then a DCF.
May and June: mock interviews. Yale's career office notes applications are rolling, so an interview can land soon after you apply, and you won't get a second shot at that first impression.

Every firm sets its own dates, so check each one's careers page before you trust any timeline, ours included.

Sources: Cornell Career Services (22 Dec 2025); Yale Office of Career Strategy (28 Sep 2026).

Send this to a sophomore who thinks recruiting starts in the fall.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #internship #ibinterview #finance
```

## Bonus comment

Bonus: how many firms are on your list right now? Comment the number.

## Sources (opened 14 Dec 2026)

- Cornell Career Services, "Finance Recruitment for Summer 2027", 22 Dec 2025: "many firms opening applications on January 1, 2026"; "Sophomores targeting competitive areas like Investment Banking should enter the spring 2026 semester ready"; track firms and deadlines, keep networking with analysts and associates, start interview prep early. https://career.cornell.edu/blog/2025/12/22/finance-recruitment-for-summer-2027/
- Yale Office of Career Strategy, "Investment Banking: 2028 Summer Internship Overview (For Sophomores)", 28 Sep 2026: some boutiques "may begin to accept applications as early as September/October 2026 for summer 2028"; applications are rolling and you may be interviewed soon after applying; build a target firm list, sign up for job alerts, track deadlines in a spreadsheet, network with alumni. Its line on bulge bracket banks reads "as early as January 2028", which looks like a slip for January 2027 but is not certain, so it is not used. https://ocs.yale.edu/blog/2026/09/28/investment-banking-2027-summer-internship-overview-for-sophomores/
- The month-by-month plan (two calls a week, the order of technicals) is our advice, said as "our plan" in the caption.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tl-sophomore.py`
