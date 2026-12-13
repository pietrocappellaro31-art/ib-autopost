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
- [ ] S2 Format-trial scripts for formats 1 to 6 (3 each, 18), matched to each format's brief and days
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
