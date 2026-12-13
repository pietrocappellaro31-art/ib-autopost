# G1: what our own numbers say (Growth research, 13 Dec 2026)

Data: `docs/daily/performance.json` as written by publish.py at 2026-12-12 10:50 UTC (Graph API insights): 30 Reels and
10 carousels posted 30 Nov to 11 Dec 2026, plus `posts.json` (slot, trial flag) and the per-Reel notes in
`docs/daily/ig-reels.md` and `docs/daily/voice-ab-test.md` (voice, length, set). Every number below is printed by
`docs/growth/our_data.py` (output kept in `our-data-numbers.txt`, one row per post in `our-data-table.csv`); rerun it on
a newer performance.json to refresh. "Mature" means live at least 24 hours (26 Reels). "Stalled" means under 300
accounts reached after 24 hours.

Read this with the sample size in mind: 26 mature Reels over 12 days. Patterns with n under 10 per group are leads to
test, not facts. Nothing here is a follower or view figure from outside our own account.

## The headline

1. **Our Reels do not spread on a curve, they land on one of two floors.** 8 of 26 mature Reels (31%) stalled at
   65 to 147 accounts; the other 18 broke out to 1,055 to 1,512. Not one Reel finished between 300 and 999. No Reel has
   passed 1,512. So "stuck at 1,000 to 2,000 views" is really two problems: a third of Reels never leave the first test
   audience, and the ones that do all stop at about the same height.
2. **Watch time explains both floors better than anything else we hold.** Stalled Reels: median average watch 6.7 s
   (main Reels 4.9 to 7.1 s). Broke out: 11.9 s (Mann-Whitney p = 0.002). Among the 18 breakouts, reach rises with
   watch time (Spearman 0.80, p < 0.001), while shares (0.16) and saves (0.14) show no link with reach at our volumes.
   The five breakouts held for 15 s or more have a median reach 22% higher (1,420 against 1,165).
3. **12:30 ET is where Reels stall.** 5 of 8 mature 12:30 Reels stalled against 3 of 18 at every other time (Fisher
   p = 0.06; main Reels only, 4 of 7 against 1 of 11, p = 0.047). This was already noted in the quality log and the
   format-trial note; with 26 Reels it is now the clearest single pattern in the data.
4. **Attention is not turning into followers.** Followers went 491 to 494 (+3) from 11 to 12 Dec while that day's four
   Reels alone reached 1,342 accounts: at most about 2 follows per 1,000 reached. One day of data only (publish.py began
   recording followers on 11 Dec), but per the audit rule, views without follows is a profile problem, not a hook problem.

![Reach by posting time](charts/g1-reach-by-time.png)

![Watch time against reach](charts/g1-watch-vs-reach.png)

## Detail by question

**Posting time.** Stall rate by time (ET): 12:30 5 of 8 (median reach 138); 18:00 1 of 9 (1,415); 21:00 to 22:30
2 of 6 (1,136; all Trial Reels); 23:28 to 23:51 on 6 Dec 0 of 3 (1,180). The 12:30 run is not hopeless: 7, 8 and 9 Dec's
12:30 Reels broke out, and 11 Dec's (w8-stock-pay) had 811 at 17 hours. Day of week is not tested (12 days).

![Stall rate by posting time](charts/g1-stall-rate-by-time.png)

**Watch time and length.** Lengths run 35.1 to 46.2 s. Longer Reels held more seconds (Spearman 0.73) without losing
share of their length (0.29, not significant): 43 to 47 s Reels median watch 12.5 s and median reach 1,402; 35 to 40 s
Reels 9.7 s and 1,079. Median watch as a share of length for breakouts is 28%. The best two: w7-nol-tax 21.4 s (48% of
44.9 s), reach 1,512; w3-perpetuity 18.4 s (42%), 1,442. The 5 Dec cut to about 39 s did not lift watch time.

**Hook form** (the caption's opening line, which matches the on-screen hook). Two-answer choice ("$0 or $21M?"):
8 Reels, 2 stalled, median watch 13.0 s, median reach 1,283. Every other opening: median 10.4 s, 1,087. Paradox plus
"Why?/How?": 6 Reels, 2 stalled, 10.9 s. The one news-first opening (Goldman applications, 4 Dec) stalled at 147 with
4.9 s. Opening-line word count against watch time among breakouts: -0.35, not significant.

**Hook re-cut trials (slot C).** 0 of 7 beat their original on reach; median change -17%; two (w3-ipo-pop-hk1,
w7-pre-post-hk1) stalled at about 110. The closest was w6-ev-raise-hk1 (-1%). Every one of the hook styles tried lost.

![Hook trials](charts/g1-hook-trials.png)

**Voice (EMMA vs HEART, main Reels 4 to 10 Dec).** EMMA 7 Reels, 3 stalled, median reach 1,091, watch 9.6 s. HEART
7 Reels, 1 stalled, 1,216, 11.7 s. Fisher p = 0.56: no verdict, and the test runs to 3 Jan as Pietro set it. HEART leads.

**Topic family** (n is small and mixed up with posting time). Accounting and tax 3 of 3 broke out, median watch 16.3 s;
valuation 7 of 8, 12.3 s; LBO and debt 6 of 7; startups and VC 1 of 3; M&A 0 of 2 (both at 12:30); the one everyday
maths Reel stalled (12:30). Saves per 1,000 reached are highest on startups and VC (9.6) and LBO and debt (9.0).

**Set.** Vault 9 of 10 broke out; deal room 7 of 9; factory 1 of 3; trading floor 1 of 3. Three of the four factory and
trading floor stalls were at 12:30, so the set effect cannot be separated from time yet.

**Sends, saves, comments.** Per 1,000 accounts reached: 2.3 shares, 6.9 saves, 10.8 likes. 9 of 26 mature Reels got no
share at all. Organic comments (total minus our own first comment, which every Reel carries): 9 across 30 Reels, on
four Reels (w3-perpetuity 4, w7-covenant 2, w7-who-gets-paid 2, w3-perpetuity-hk2 1). Views per reach median 1.15: few
rewatches.

**Carousels.** 10 carousels, median reach 40 (21 to 87), which is 8% of 491 followers and 3% of a broke-out Reel's
reach; 6 shares, 10 saves and 1 comment in total. They do not travel beyond a fraction of our own followers.

**Data gaps found.** (a) w4-money-forms (2 Dec) and w5-dcf-30s (3 Dec) are in posts.json with a published id but missing
from performance.json, so the launch-film Reels cannot be judged. (b) Superday #4 was posted twice on 5 Dec (18:04 and
18:06 ET, id 18119697203600199, not in posts.json); the copy still reached 1,083. (c) w3-real-return-hk1 had reach 2
after 8.8 hours, far below any other Reel at that age: check it in the app. (d) The API gives no follows per Reel, no
3-second hold and no follower/non-follower split; the in-app Insights screen shows them per Reel.

## 10 changes, ranked by expected impact

Each needs Pietro's decision where it touches schedules or standards; nothing has been changed by this job.

1. **Take the main Reel out of 12:30 ET.** If slot A stalled at the rate of every other time, the account would reach
   about 500 more accounts a day (stall rate 0.625 against 0.167, times the 1,217 against 124 median gap). Proposal:
   for 14 days, post slot A's main Reel later in the day and give 12:30 to the slot D format-trial Reel (Trial Reels go
   to non-followers first, so they depend less on when followers are online). Stop rule: if the new time stalls 2 of
   its first 5, revert. Confidence: medium (p = 0.047 on main Reels, n = 18).
2. **Build every Reel for watch time: target an average watch of 15 s or more.** It is the one measure that separates
   stalled from broke-out and sorts the breakouts. Ideas to test against that target: hold the answer until the last third, keep the open question or a running
   number on screen until the payoff, and end soon after the payoff. Ask Pietro once for the in-app retention graph of
   w7-nol-tax (best) and w7-pik-note (stalled) to see the exact second viewers leave. Confidence: high on the link,
   medium on the fixes.
3. **Make the two-answer choice the default hook** ("$X or $Y?", both amounts on screen from frame 0): median watch
   13.0 s against 10.4 s and median reach 1,283 against 1,087 for all other openings. No news-first openings (1 of 1
   stalled at 4.9 s). Confidence: medium (n = 8).
4. **Stop the hook re-cut trial in its current form.** 0 of 7 wins, median -17%, and it re-posts a film our followers
   have already seen. Use slot C for a new Reel on a proven topic family, or give the 90-day format trial a second arm,
   and test hooks inside new Reels instead (A/B by alternating hook forms on main Reels, read after 10 Reels each).
   Confidence: high that the current trial has stopped teaching us anything.
5. **Work on the profile before more hook work (G5 in this plan).** About 2 follows per 1,000 reached at best. The bio,
   the pinned three and a one-line reason to follow (what a follower gets every day) are the cheapest lever on followers.
   Confidence: low on size (one day of follower data), high on direction per the audit rule.
6. **Keep Reels at 43 to 45 s; do not cut to 30 s.** Longer Reels held more seconds and the same share of their length;
   the 43 to 47 s group has the highest median reach (1,402). Confidence: medium.
7. **Lean the topic mix toward accounting and tax and valuation paradoxes** (10 of 11 broke out between them, with the
   longest watch times), and give startups and VC and M&A topics the 18:00 slot until they have a fair test. Confidence:
   low (topic and time are mixed up).
8. **Put a reason to send inside the film, not only in the caption.** 2.3 shares per 1,000 reached and 9 of 26 Reels with
   none. Shares did not lift reach within our narrow 1,055 to 1,512 band, so this ranks below watch time, but sends are
   how a Reel reaches people beyond the first test audiences. Measure shares per 1,000 before and after the 11 Dec caption
   share line. Confidence: low.
9. **Ask for a one-word comment on the choice hooks** ("comment 0 or 21"), and answer every comment in the first hour.
   9 organic comments across 30 Reels; the most-commented Reel (w3-perpetuity, 4) was a two-answer choice. Confidence: low.
10. **Spend less on carousels, or make them the Reel's companion.** Median reach 40, 8% of followers, 6 shares in 10.
    Either a lighter template, or the carousel as the full working of that day's Reel, named in the Reel caption.
    Confidence: high that carousels are not a growth channel today; low on what would fix them.

Housekeeping for the pipeline owners (not ranked): find why 2 and 3 Dec's Reels are missing from performance.json, add
a guard against a second publish of the same Reel (5 Dec), and check w3-real-return-hk1 in the app.
