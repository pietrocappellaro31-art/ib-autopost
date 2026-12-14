# Growth research

Job "Growth research". LOCK: docs/growth/LOCK. Folder: docs/growth/. Skills: ig-viral, ig-audit, ig-profile, deep research
habits. No contacting anyone, no posting, no sign-ups. Web sources opened in the run only, linked; never invent numbers.

Goal (Pietro, 10 Dec): views stuck at 1,000 to 2,000 and too few followers; the channel must make money.

## Backlog
- [x] G1 Our own data: deep analysis of docs/daily/performance.json and performance.md (every Reel and carousel: reach,
      watch time, shares, saves by topic, hook style, length, voice, slot, cover). Findings with numbers and charts
      (PNG) in docs/growth/our-data.md; 10 concrete changes ranked by expected impact.
- [x] G2 The niche: who teaches IB interviews on Instagram, TikTok and YouTube (public pages only), what formats and
      hooks they use, posting cadence, how they monetize (products, prices, newsletters). Principles only. docs/growth/niche.md
      Done 13 Dec (public pages only): sellers, price ladder, funnels, YouTube title sample, Instagram's signals.
      Social-platform cadence, hooks and outlier multiples could not be read from a cloud run: see G2b.
- [x] G3 Recruiting calendar: the official careers pages of 20 banks and boutiques (Goldman Sachs, JPMorgan, Morgan
      Stanley, BofA, Citi, Barclays, Deutsche Bank, UBS, Wells Fargo, Jefferies, Evercore, Lazard, Centerview, PJT,
      Moelis, Perella Weinberg, Guggenheim, Houlihan Lokey, RBC, Blackstone): programme names, official dates or "not
      announced", URLs, checked date. docs/growth/recruiting-calendar.json (the website and the Reels use it)
      Done 13 Dec: 20 firms, 78 programmes, 25 dated rows. Unreadable from a cloud fetch (JS boards, blocked or
      404 pages): BofA, Centerview, JPMorgan IB SA, Guggenheim boards, UBS US; 20 rows flagged verify=true. G7 re-checks.
- [x] G4 Collab plan: 20 creators who fit, why, a collab idea each, and draft DMs (drafts only, nothing sent). docs/growth/collabs.md
      Done 13 Dec: 20 creators in tiers A 8, B 5, C 7 (one held for G6 as a paid route), 19 DMs with fill-in slots.
      Handles, current counts and activity need the app: Pietro confirms them in the warm-up weeks.
- [x] G5 Profile conversion: rewrite of the bio, highlights plan, pinned posts choice and link-in-bio flow, scored with
      the ig-profile rubric. docs/growth/profile.md
      Done 13 Dec (from repo records; the live profile and the site are outside a cloud run's allowlist): 50 (floor) to
      85, 88 with two habits. Pietro edits in the app; edit date to be written here: (not yet).
      For the website job: the sign-up post carries no source (UTM) to Kit; /calendar/ still shows the 5 Dec data.
- [x] G6 Monetization model: price points, bundles, funnel maths with conservative assumptions stated as assumptions,
      12-month plan. docs/growth/money.md
      Done 13 Dec: base 2027 net $80.17 (low $6.02, high $450.50) at today's reach; the lever is site visits per 1,000
      reached (16.9 needed for a 1,000 list by Dec 2027 vs 1.0 assumed). Re-run money_model.py once Kit's count, UTM
      visits and the first launch's sales replace A3 to A5 and A11.
- G2b LIVE SESSION ONLY (background runs skip it; it never blocks the backlog): with Pietro present and Claude in
      Chrome, capture 6 to 12 IG/TikTok accounts x last 12 Reels into docs/growth/swipe.tsv and run the ig-viral
      swipe.py ranking; add the findings to niche.md.
- [ ] G7 REPEATING: refresh G3 (dates change) and add a dated "what changed this week" line; never tick this item.

## Run log
| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 2026-12-13 01:21 | G1 | docs/growth/our-data.md: 30 Reels and 10 carousels (30 Nov to 11 Dec) analysed; two-floor reach (8 of 26 stalled at 65 to 147, the rest 1,055 to 1,512), watch time as the main driver (Spearman 0.80 with reach among breakouts), 12:30 ET stalls 5 of 8, hook re-cuts 0 of 7, at most about 2 follows per 1,000 reached; 4 PNG charts; 10 ranked changes | every number printed by docs/growth/our_data.py (output our-data-numbers.txt, table our-data-table.csv); charts looked at; claims re-checked against the table; no em dashes | G2 the niche |
| 2026-12-13 01:40 | G2 | docs/growth/niche.md: 10 players (M&I/BIWS, WSP, WSO, Peak Frameworks, PrepLounge, Leland, Wall Street Mastermind, rareliquid, fe.training, Litquidity as adjacent); price ladder $39 to $7,000 (12 products); the email list as the monetized asset, bundles priced against summed value, guarantees as the norm; 20 YouTube titles (8 of 10 interview Shorts are "how to answer", mostly fit questions); Instagram's signals; 5 principles for us | every price and sum re-worked by docs/growth/niche_check.py (all OK, output niche-numbers.txt); sources opened this run in niche-sources.csv; TikTok, YouTube data and Instagram not reachable, logged as G2b; no em dashes | G3 recruiting calendar |
| 2026-12-13 06:27 | G3 | docs/growth/recruiting-calendar.json (20 firms, 78 programmes: 25 dated, 19 typical, 34 none; 8 open, 4 upcoming, 19 closed) plus generated recruiting-calendar.md; live dated windows: PWP 2028 US SA closes 5 Jan 2027, DB US 2027 early recruitment 15 Dec to 16 Jan, Wells Fargo 2028 IB SA ends 24 Jan, Citi 2028 IB SA anticipated close 1 Feb, GS 2028 SA opens 1 Jan | official firm pages only, opened this run; 6 key pages re-fetched and matched (DB, GS, WF, Citi, PWP, Lazard); docs/growth/recruiting_check.py: firm list, official domains, ISO dates vs written dates, status vs dates, HL year-less deadline weekday, no em dashes, 0 errors (recruiting-calendar-numbers.txt) | G4 collab plan; G7 weekly refresh, first check the 20 verify rows in a browser |
| 2026-12-13 11:28 | G4 | docs/growth/collabs.md (generated from collabs.json): 20 creators ranked by audience, format fit and odds for a 506-follower page (top: Canary Wharfian, Claudette Mae, Juliet Mackay, Rachel Wiseman, Elite Finance podcast); idea, what they get, what we need and a caution each; 19 four-line DM drafts (289 to 451 characters) opening on [slots] for a post Pietro has watched, two follow-ups each; warm-up from 14 Dec, Tier A pitches from 28 Dec, at most 3 a week; tracker; 5 left out with reasons. Nothing sent | docs/growth/collabs_check.py: 20 creators, 19 sources all used and opened this run (collabs-sources.csv), every audience and background figure found in that creator's own sources, follower count matches performance.json, DMs have slots, no links, end on one question, never present Pietro as a banker, no em dashes; 0 errors (collabs-numbers.txt) | G5 profile conversion |
| 2026-12-13 16:28 | G5 | docs/growth/profile.md: full 12-item ig-profile score from repo records (50 floor, 85 after the edits, 88 with comment replies in the first hour and an email button); name field kept (29 chars, 3 options); new bio (142 chars, 'New every day' replaces N6's stale 'one question a day'); N6's pinned three re-checked from performance.json and kept, with pin order and the no-Trial-Reel rule; tagged bio link straight to /go/dcf/ and the flow to Kit; six highlights (N6's five plus Deadlines from G3, 4 frames) with 6 covers rendered (docs/growth/profile/); grid: keep cover titles to 40 characters; how to measure (followers per day, Kit UTM) | docs/growth/profile_check.py, 106 checks, 0 errors (profile-numbers.txt): field lengths, pin stats, score sums, Story record, cover type sizes, Deadlines rows vs recruiting-calendar.json, site code lines, followers, covers, 8 sources opened this run (profile-sources.csv), no em dashes; covers looked at as circles | G6 monetization model; for the website job: pass UTM to Kit, feed /calendar/ from recruiting-calendar.json |
| 2026-12-13 21:38 | G6 | docs/growth/money.md: funnel model Jan to Dec 2027 in three scenarios from our reach (2,864 a day, 5 to 11 Dec), followers (1.49 and 3.58 follows per 1,000) and 12 named assumptions bounded by sourced benchmarks: base 5.5 sign-ups a month, list 59, $80.17 net (low $6.02, high $450.50); a list is worth $320.41 net per 1,000 per $39 launch; 100 extra sign-ups a month from any source = $1,459.82 more; prices $39/$24/$39/$15/$69, bundle $99, $29 launch price to a dated end, 30-day guarantee; Payhip and Kit free plans until $966.67 a month; Instagram subscriptions (10,000 followers) and YouTube Partner Program out of reach in 2027; month-by-month plan tied to G3's season (28 of 42 dated windows Aug to Nov) and the email calendar's windows; 2 PNG charts; 4 decisions for Pietro | docs/growth/money_model.py prints every figure (money-numbers.txt, money-table.csv) and fails if money.md quotes any number it did not print (negative test passed), every link in money-sources.csv (10, opened this run) and each used, no em dashes, no banker claim; 0 errors; charts looked at (sensitivity redrawn on a linear axis) | G7 weekly calendar refresh (repeating); for Pietro: Kit subscriber count and the UTM fix to replace A3, A4, A11 |
