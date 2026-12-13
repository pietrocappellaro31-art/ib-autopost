# Email list content (Pietro, 12 Dec 2026)

Scheduled task "Newsletter studio" (hourly). The money comes from the email list; it needs content that makes people
stay, open and later buy. Drafts only: NOTHING is sent and no Kit broadcast is scheduled without Pietro's yes.

Rules: original only; every number checked by a script; news facts only from sources opened in the run and linked
(Reuters, Bloomberg, WSJ, FT, company releases, central bank sites), summarised in our own words, never copied;
no em dashes; never present Pietro as a banker; one clear call to action per email; humanizer/ig-human check PASS.
Existing drafts: docs/email/welcome-sequence.md (5 welcome emails). Kit free plan: no sequences, broadcasts only.

## Backlog (first open item is the next run's job)

- [x] N1 Weekly brief issue 1 (real news week of 7 Dec 2026): 5 stories, each "what happened, why it matters, you
      could be asked", sources linked; also the website's /news/ content in the same file (replacing the samples)
- [x] N2 The weekly email calendar for the next 12 weeks (theme per week, which welcome email goes when, when a
      product launch email would go once Pietro says yes)
- [ ] N3 Weekly brief issue 2 (week of 14 Dec). FRAME DONE 13 Dec: issues/2026-12-13-weekly-brief-02.md (the week's
      scheduled events checked, evergreen answers, intro, close). Still open: fill the five stories, from Sat 19 Dec

**Date gate (13 Dec):** a brief can only be written after its week ends. A run before Sat 19 Dec skips N3, and a run
before Sat 26 Dec skips N7 (issue 3, week of 21 Dec): they take the first open item that isn't gated. If only gated
items are open, the run stops after clearing the lock, and step 3 (all ticked) doesn't apply yet.

- [x] N4 Launch email sequence drafts for each product (3 emails each: announce, value, last call), with no prices
      final until Pietro approves. Done 13 Dec: launch-emails.md
- [x] N5 Re-engagement email and a "reply with your interview date" segmentation email. Done 13 Dec:
      re-engagement-and-segmentation.md
- [x] N6 Instagram bio, pinned-post captions and Story highlight covers text that push to the free guide. Done
      13 Dec: instagram-profile-copy.md (drafts; Pietro edits the profile by hand)
- [ ] N7 Weekly brief issue 3 (week of 21 Dec), then keep one issue ready each week

## Run log

| Run (ET) | Item | Files | Checks | Next |
|---|---|---|---|---|
| 12 Dec 21:28 | N1 | issues/2026-12-12-weekly-brief-01.md (email + /news/ block, not applied to site/), checks/2026-12-12-weekly-brief-01.py | 5 stories, 7 sources opened 12 Dec; numbers script PASS; ig-human email 75.0 PASS, web 75.9 PASS; 0 em dashes. Reading taken: /news/ content kept inside the issue file (task touches only docs/email/), gen.py changes listed there | N2 |
| 12 Dec 21:32 | N2 | email-calendar.md (13 Dec 2026 to 6 Mar 2027), checks/2026-12-12-email-calendar.py | dates, weekdays, issue weeks, NYSE short weeks and launch spacing script PASS; 2 sources opened 12 Dec (Kit free plan help page, NYSE holiday calendar); ig-human 77.0 PASS; 0 em dashes. Reading taken: two broadcasts a week (Sun brief, Wed lesson; welcome 2 to 5 on Wednesdays 1 to 4), launch windows pencilled for wk 8 and wk 11 only after Pietro's yes; welcome copy edits listed, not applied | N3 |
| 13 Dec 01:11 | N3 (frame) | issues/2026-12-13-weekly-brief-02.md, checks/2026-12-13-weekly-brief-02.py | 5 calendar sources opened 13 Dec (BLS, ECB, BoE, BoJ, Renaissance IPO calendar); dates and worked numbers script PASS; ig-human 77.8 PASS; 0 em dashes. Reading taken: issue 2 covers news of 14 to 18 Dec, which hasn't happened, so this run built the frame and left N3 open with a date gate (fill from Sat 19 Dec; N7 from Sat 26 Dec) | N4 |
| 13 Dec 01:35 | N4 | launch-emails.md (6 products: announce, value, last call A with a real deadline and B without; fill-ins for price, launch price, deadline, counts, bundle sum), checks/2026-12-13-launch-emails.py | N3 skipped (date gate). No news facts, so no sources needed; worked numbers (treasury stock, paper LBO and IRR, accretion/dilution, resume bullet, site prices add to $143) and rules (one link per email to its own product page, no urgency words in version B, no banker claim, subject/preview length) script PASS; ig-human 75.2 PASS (bodies, links and fill-ins stripped); 0 em dashes. Readings taken: no counts or prices quoted from the site (fill-ins from the finished products, since the Playbook is 97 of 605); two versions of every last call per the calendar's no-invented-scarcity rule; crash course and bundle emails marked hold until the video exists and all five are on sale; the bundle value email has no reply ask, so the link stays the one CTA | N5 |
| 13 Dec 06:11 | N5 | re-engagement-and-segmentation.md (A: reply with your interview date, 13 Jan; B1: click to stay, 17 Feb, inactive only; B2 optional last email, 22 Feb; Kit how-to for tags, Clicks-report tagging, removal 1 Mar), checks/2026-12-13-re-engagement-and-segmentation.py | N3 skipped (date gate). 3 sources opened 13 Dec (Kit help: list cleaning and cold definition, tagging clickers, free plan); dates, weekdays, Kit's 60-day window (cold only if joined by 19 Dec), the $100 debt example, one link in B1/B2 and none in A, subject/preview length, no banker claim script PASS; ig-human 91.4 PASS; 0 em dashes. Readings taken: two re-engagement emails with B2 optional (Kit's own suggestion is two); A asks for a reply, not clicks; B1 carries the site's $100 debt question with no reply line so the click stays the one CTA; unsubscribing non-clickers on 1 Mar marked as Pietro's decision; skip B if the free plan can't filter by opens or cold status | N6 |
| 13 Dec 11:11 | N6 | instagram-profile-copy.md (name kept; 3 bio options, A recommended; one link to ib-interviews.pages.dev/dcf, the free DCF guide; pinned three from performance.json with rewritten captions: #14 NOL tax as proof, the perpetuity Reel as the guide's explainer, #7 pre/post-money as the intro; 5 highlights with cover text and 19 Story frames, sticker on the last frame only; rubric score on the 58 copy points: 50), checks/2026-12-13-instagram-profile-copy.py | N3 and N7 skipped (date gate). 6 sources opened 13 Dec (TechCrunch on 5 bio links and on pinning 3 posts, Meta help on bio links, Bitly and Metricool on the 150-character bio, Superprofile on highlights); bio lengths, performance numbers, caption and frame maths, kept caption parts identical to build/captions, one 'link in our bio' and no comment or follow ask per caption, site /dcf redirect and Kit form script PASS; ig-human 84.6 PASS; 0 em dashes. Readings taken: one link not five; pins are existing Reels (captions edited by Pietro, all other captions unchanged); name field unchanged (29 characters, already the searched phrase); site link live check left to Pietro (the site fetch wasn't approved in this run), Kit landing page as fallback; overlaps growth G5, which can start from this file. Two earlier runs today (06:31 and 08:11 ET) took the lock and left no output | none until Sat 19 Dec (N3), then N7 from Sat 26 Dec |
