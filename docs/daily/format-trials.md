# 90-day format trial (slot D, 15:30 ET)

Pietro, 10 Dec 2026: "We will add +1 trial reel each day. This trial reel will have a different format every 3 days and
you will experiment with everything and anything. This will go on for a period of 90 days - at the end of these 90 days
you will decide which one performed better and make that the main video. This will not remove any other of the videos
we are already posting. Just add one more each day - pick the most efficient time of the day."

- When: 11 Dec 2026 to 10 Mar 2027, one Trial Reel a day at 15:30 ET (slot D). Formats and their briefs: build/trial_formats.py.
- Why 15:30 ET: Meta returns no follower-online data for the account, so the slot comes from our own numbers. Reels at
  18:00 and 21:00+ ET reach a median of about 1,150; 12:30 ET has the weakest record (median 145 over 7 Reels). 15:30 ET
  is the open gap between the 12:30 and 18:00 Reels (East Coast classes ending, West Coast lunch), so the trial does not
  compete with our own Reels. Trial Reels go to non-followers first, so follower timing matters less. Revisit after the
  first 15 days with the trial's own numbers.
- Scoring, per format (3 Reels each, measured at least 48 hours after posting): median reach, views, average watch time
  as a share of length, shares per 1,000 reached, saves per 1,000 reached, comments, and the account's follower change on
  the day (publish.py now records followers per day; Meta does not give follows per Reel). Main score: shares per 1,000
  reached plus saves per 1,000 reached, weighted by reach; follower change breaks ties.
- Day 91 (11 Mar 2027): the daily Reel run ranks all 30 formats, writes the verdict in docs/decisions-log.md and makes
  the winner the format of the main Reels from the next day.

## Calendar and results

| # | Days | Format | Reel 1 reach | Reel 2 reach | Reel 3 reach | Median watch (s) | Shares /1k | Saves /1k | Follower change | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11 Dec to 13 Dec 2026 | POV: the interview room | | | | | | | |
| 2 | 14 Dec to 16 Dec 2026 | Wrong answer vs right answer | | | | | | | |
| 3 | 17 Dec to 19 Dec 2026 | Speed round: 5 questions in 30 seconds | | | | | | | |
| 4 | 20 Dec to 22 Dec 2026 | Rate this answer | | | | | | | |
| 5 | 23 Dec to 25 Dec 2026 | Myth vs fact | | | | | | | |
| 6 | 26 Dec to 28 Dec 2026 | 3 mistakes that sink candidates | | | | | | | |
| 7 | 29 Dec to 31 Dec 2026 | Deal in 30 seconds | | | | | | | |
| 8 | 01 Jan to 03 Jan 2027 | Pause and answer | | | | | | | |
| 9 | 04 Jan to 06 Jan 2027 | Kinetic type, no character | | | | | | | |
| 10 | 07 Jan to 09 Jan 2027 | Whiteboard drawing | | | | | | | |
| 11 | 10 Jan to 12 Jan 2027 | This vs that | | | | | | | |
| 12 | 13 Jan to 15 Jan 2027 | Story time: a famous deal | | | | | | | |
| 13 | 16 Jan to 18 Jan 2027 | Relatable moment | | | | | | | |
| 14 | 19 Jan to 21 Jan 2027 | Explain like I'm 5, then like a VP | | | | | | | |
| 15 | 22 Jan to 24 Jan 2027 | Mental math challenge | | | | | | | |
| 16 | 25 Jan to 27 Jan 2027 | Tier list | | | | | | | |
| 17 | 28 Jan to 30 Jan 2027 | One question, 60 seconds | | | | | | | |
| 18 | 31 Jan to 02 Feb 2027 | The 7-second loop | | | | | | | |
| 19 | 03 Feb to 05 Feb 2027 | Headline reaction | | | | | | | |
| 20 | 06 Feb to 08 Feb 2027 | Stop doing this | | | | | | | |
| 21 | 09 Feb to 11 Feb 2027 | Interviewer red flags | | | | | | | |
| 22 | 12 Feb to 14 Feb 2027 | Your recruiting timeline | | | | | | | |
| 23 | 15 Feb to 17 Feb 2027 | Glossary sprint | | | | | | | |
| 24 | 18 Feb to 20 Feb 2027 | A, B or C? | | | | | | | |
| 25 | 21 Feb to 23 Feb 2027 | Before and after: the rewrite | | | | | | | |
| 26 | 24 Feb to 26 Feb 2027 | Excel on screen | | | | | | | |
| 27 | 27 Feb to 01 Mar 2027 | Answering your comment | | | | | | | |
| 28 | 02 Mar to 04 Mar 2027 | Part 1 of 2 (cliffhanger) | | | | | | | |
| 29 | 05 Mar to 07 Mar 2027 | One big number | | | | | | | |
| 30 | 08 Mar to 10 Mar 2027 | Best of the trial (remix) | | | | | | | |

## Daily rows

| Date | Trial day | Format | Slug | Hook | Length (s) | Reach | Views | Avg watch (s) | Shares | Saves | Comments | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | 1 | POV: the interview room (day 1 of 3) | trial-pov-loss-value | Lost $20M on $100M of sales. What's it worth? (asked by the interviewer to camera, 1.1 s of silence, the 3 steps on your notepad) | 43.3 | | | | | | | first frontal character; voice HEART; Interstellar by Leberch |
| 2026-12-12 | 2 | POV: the interview room (day 2 of 3) | trial-pov-cash-days | Sales $365M. Paid in 60 days, not 30. What happens to cash? (asked to camera, 0.8 s of silence, the 3 steps on your notepad, she slides the next question across the desk) | 41.7 | | | | | | | day 2 changes: silence 0.8 s (1.1), closing shot moves (lean in, sheet slid onto your pad; motion lowest 6 s 0.93 at the opening silence, 1 window under 1.2 against 3 on day 1), 1.6 s shorter; voice EMMA; Real Estate Architecture by Viacheslav Starostin |

