# Reel script bank (Pietro, 12 Dec 2026)

Scheduled task "Reel script bank" (hourly). Four Reels a day need four strong, accurate scripts every morning. This
task writes them ahead, so the 05:49 "IG Reels" run can pick a ready script instead of starting from zero, and the
quality goes up. It never renders, queues or posts anything.

Each script is docs/scripts/bank/<slug>.md with: kind (main "Superday in 40s" or the format-trial key from
build/trial_formats.py), the hook (spoken in frame 0, with the number), the voice-over lines (35 to 45 s for main
Reels; the format's own length for trials), the on-screen beats and the drawn scene for each line, the follow ask, the
share line for the caption, the caption, the bonus comment question, sources (opened in the run) and the numbers
check: docs/scripts/bank/checks/<slug>.py, which must run clean.

Rules: topics not used for a Reel within 60 days (docs/daily/topics.md "Used") and not already in the bank; original
scripts only; every number worked and checked; no invented facts, quotes or credentials; firm facts only from the
firm's own pages; no em dashes; never present Pietro as a banker. Use what docs/daily/performance.md,
hook-trials.md and format-trials.md say about what held viewers and drew shares. Mark a script "used" when the daily
run takes it (the daily run does this).

## Backlog (first open item is the next run's job)

- [x] S1 10 main Reel scripts (Superday in 40s), varied across accounting, EV, valuation, DCF, M&A, LBO, fit
- [x] S2 Format-trial scripts for formats 1 to 6 (3 each, 18), matched to each format's brief and days
- [ ] S3 10 main Reel scripts
- [ ] S4 Format-trial scripts for formats 7 to 12 (18)
- [ ] S5 10 main Reel scripts
- [ ] S6 Format-trial scripts for formats 13 to 18 (18)
- [ ] S7 Format-trial scripts for formats 19 to 24 (18)
- [ ] S8 Format-trial scripts for formats 25 to 29 (15)
- [ ] S9 Tell the daily run: add to docs/scripts/README.md how to pick and mark a script, and propose (in the run
      log, for Pietro) the one-line change to the IG Reels task that makes it use the bank

## Run log

| Run (ET) | Item | Scripts | Checks | Next |
|---|---|---|---|---|
| 2026-12-12 21:45 | S1 | 10 main (Superday in 40s), all "ready, not used": sb-gain-on-sale, sb-deferred-tax (accounting); sb-ev-below-equity (EV); sb-sotp (valuation); sb-growth-sensitivity, sb-mid-year (DCF); sb-debt-deal-accretion, sb-adjusted-ebitda (M&A); sb-irr-moic (LBO); sb-why-banking (fit, the series' first) | all 10 pass (checks/_common.py adds the house rules: no em or en dash, hook <= 18 words with a number on screen, 95 to 120 words, follow in the last line, share, follow, music and AI lines, <= 5 hashtags, ig-human PASS 73.4 to 85.7); hookscore 54 to 79 (house data on two-amount hooks wins over the tool where they differ) | Readings taken without Pietro: captions carry "Superday in 40s #N:" and a Music placeholder for the daily run to fill; hooks rewritten toward "you" and a stake word after hookscore; no tax in the gain-on-sale example (unsourced cash-flow classification kept out). Next: S2 |
| 2026-12-13 01:11 | S2 | 18 format-trial scripts, all "ready, not used", each with a suggested day: pov-interview sb-pov-prepaid (for 13 Dec, day 3), sb-pov-oid, sb-pov-margin (spares, else the day-91 remix); wrong-vs-right sb-wr-pe-equity (14 Dec), sb-wr-exchange-ratio (15), sb-wr-median-comps (16); speed-round sb-speed-accounting (17), sb-speed-valuation (18), sb-speed-deals (19); rate-this-answer sb-rate-value-company (20), sb-rate-lbo (21), sb-rate-weakness (22); myth-vs-fact sb-myth-valuation (23), sb-myth-tax (24), sb-myth-deals (25); three-mistakes sb-3m-dcf (26), sb-3m-cash-flow (27), sb-3m-why-bank (28) | all 28 bank checks pass; checks/_common.py now takes a format-trial key as kind (TRIAL_WORDS per format, e.g. speed-round 50 to 72 words for about 35 s with five 1.5 s timer beats; TRIAL_OPENERS so the caption's first words name the format; the Kind line must carry the key); captions ig-human PASS 73.2 to 91.7; hookscore 41 to 88 (sb-myth-tax 88.0 top) | Readings taken without Pietro: format 1 has only 13 Dec left, so 1 of its 3 is for today and 2 are spares (POV may come back in the day-91 remix); topics avoid every Reel topic in docs/daily/topics.md Used (all within 60 days) and the S1 bank; no claim without a source opened this run (CFI, SEC C&DI 103.01, IRS Pub 542, IRS 163(j) Q&A, IRS Forming a corporation, Deloitte DART on goodwill); dropped unprovable hook lines ("everyone makes it", "most people get two wrong") even where hookscore liked them; IFRS goodwill and interest-paid classification left out (no page opened). rate-this-answer hooks score low on hookscore (no spoken number; the ?/10 is on screen): watch their 3-second hold. Next: S3 |
