# G5 Profile conversion (13 Dec 2026)

Job "Growth research", backlog G5. Drafts only: nothing on Instagram, the site or Kit was changed. Pietro edits every
field in the app. Every number here is recomputed by `docs/growth/profile_check.py` (output `profile-numbers.txt`);
sources opened this run are in `profile-sources.csv` (S1 to S8). Highlight covers: `docs/growth/profile/`, made by
`profile_covers.py`.

**Starting point.** The email job drafted the copy that points at the free DCF guide this morning
(`docs/email/instagram-profile-copy.md`, N6: bio options, one link, the pinned three with rewritten captions, five
highlights with their Story frames). This file takes that as the base, scores the whole profile on all twelve items of
the ig-profile rubric, and adds what N6 left out: the name field options, a corrected bio, a sixth highlight
(Deadlines, from the G3 calendar), the full link-in-bio flow with the gaps that stop us measuring it, the grid, and how
to tell whether any of it worked. Where this file and N6 differ, this file says why.

**What a cloud run could not see.** The live profile (instagram.com) and the site (ib-interviews.pages.dev) are both
outside this run's network allowlist, so the "before" column is what the repo records (`docs/brand-system.md`,
`docs/account-setup-checklist.md`, `posts.json`, `docs/daily/performance.json`, the Reel logs). Where the repo has no
record (pins, link, highlights) the item is scored 0 as a floor and marked "not on record", not as a measured zero.

---

## 1. Score

The profile is a decision screen: someone lands from one Reel and decides in a few seconds whether there is more of that
here. G1 measured the cost of a weak one: at most about 2 follows per 1,000 accounts reached
(`docs/growth/our-data.md`, change 5).

| Item | Points | Before (repo record) | After the edits below | What decides it |
|---|---|---|---|---|
| Name field | 12 | 10 | 10 | "Investment Banking Interviews", 29 of 30 characters: the searched phrase, no room for more |
| Bio first line | 12 | 4 | 10 | Before: a topic list. After: who it's for and what they get |
| Bio body | 8 | 3 | 7 | Before: "Two questions a day", no longer true. After: the daily promise and one offer |
| Pinned three | 10 | 0 (not on record) | 9 | Three Reels, three jobs, picked from the data |
| Link | 8 | 0 (not on record) | 8 | One door that matches the bio's last line |
| Highlights | 8 | 0 (not on record) | 7 | Six, named for what a student asks on arrival |
| Grid legibility | 8 | 6 | 7 | Covers are built for the 3:4 tile; the pins put the best three top-left |
| Photo | 6 | 5 | 5 | Red "IB." mark, legible at small size; a logo, not a face, by design (the page never presents Pietro) |
| Handle | 6 | 5 | 5 | Readable and sayable; 27 characters, long; YouTube handle not on record |
| Category and contact | 6 | 4 | 4 | Creator, Education (setup checklist); contact "off, or email only" |
| Recent activity | 10 | 7 | 7 | Posts every day (4 Reels, a carousel, a Story); comment replies not on record |
| Story presence | 6 | 6 | 6 | A Story every day at 18:00 ET (37 published, last 7 days all present) |
| **Total** | **100** | **50 (floor)** | **85** | |

**85, not 100.** Three points need a habit, not a rewrite: answer every comment in the first hour (G1 change 9; recent
activity 7 to 9) and turn on an email contact button to an inbox Pietro checks (category and contact 4 to 5). With both,
88. The rest needs things that don't exist yet: a "Start here" post that beats a Reel in pin slot 3 (section 4), and a
matching handle on YouTube if it differs. A face photo would score higher on the rubric, but this page is a brand, not
a person, and the house rules say never to present Pietro as a banker; the mark stays.

---

## 2. Fix-first order (Pietro, in the app)

Points lost, largest first: pinned three (up to 10), link (8), highlights (8), bio first line (8), bio body (5). The
pins, the link and the bio take about ten minutes together; the highlights take a Story session.

1. **Bio** (section 3b), then **link** (section 5), in one sitting, because the bio's last line points at the link.
2. **Pins** (section 4): edit the three captions from N6, then pin.
3. **Highlights** (section 6): post the frames as Stories over a day or two, then group them.
4. Habits: comment replies in the first hour; email contact button on.

---

## 3. The copy

### 3a. Name field (30 characters at most, S2)

Instagram matches search text against usernames, bios, captions, hashtags and places, and says a handle or profile name
related to the posts is the "best bet" (S1). Three options:

| Option | Text | Characters |
|---|---|---|
| A (keep) | `Investment Banking Interviews` | 29 |
| B | `IB Interview Prep \| DCF, LBO` | 28 |
| C | `Investment Banking Prep \| DCF` | 29 |

**Keep A.** It is the exact phrase a student types. B and C would add "prep", "DCF" and "LBO", but the bio and captions
already carry those, and we have no measure of arrivals from search to test a change against (Meta gives no
search-arrival figure in our insights). Agrees with N6.

### 3b. Bio (150 characters at most, S2, S3)

**Recommended (142 characters):**

```
IB interview coming? The technicals, worked out with numbers in under a minute.
New every day: DCF, LBO, M&A, accounting.
Free DCF guide below
```

Why this one and not N6's option A: N6 says "One technical question a day", which undersells the page (two main Reels and a
carousel every day since 4 Dec) and will go stale again the next time the cadence changes, as "Two questions a day" did.
"New every day" stays true. Line one names who it's for (someone with an interview coming) and what changes for them
(the technicals, worked with numbers, short). Line two is the reason to follow that G1 asked for, and carries the
search terms. Line three points at the link directly under it. "Under a minute" holds: the last 12 Reels logged ran 38.4 to 46.2 s
(`docs/daily/ig-reels.md`).

Alternative (134 characters), if Pietro prefers no question:

```
Investment banking interview prep, explained with numbers.
New questions every day, each worked out step by step.
Free DCF guide below
```

---

## 4. The pinned three

**Agree with N6's three**, recomputed this run from `performance.json` (30 Reels, updated 13 Dec 13:05 UTC):

| Slot | Job | Reel | The numbers |
|---|---|---|---|
| 1 (top-left) | Best proof | #14 NOL tax, 10 Dec | Highest reach of the 30 (1,522) and the longest average watch (21.2 s) |
| 2 | Explains the offer | Perpetuity, 4 Dec | The perpetuity formula is the DCF's terminal value, so the guide is the next step; 1,348 reached, 13.8 s |
| 3 | Introduces the page | #7 pre-money vs post-money, 7 Dec | Most shared Reel (9 from 1,216 reached) |

Caption rewrites, unchanged: `docs/email/instagram-profile-copy.md` section 4 (they swap each caption's closing ask
for "the link in our bio" and keep every number, assumption, credit and AI line as posted).

**How to pin so the order comes out right.** Pinned posts sit at the top of the grid ahead of everything else (S5).
Pin #7 first, then Perpetuity, then #14, then look at the top row: it should read #14, Perpetuity, #7 from left to
right. If it doesn't, unpin all three and pin in the opposite order.

**Do not pin a Trial Reel.** Trial Reels stay off the main grid unless shared to everyone (S4); every slot C and slot D
Reel since 4 Dec is one.

**What would beat a Reel in slot 3:** a "Start here" carousel, five slides: who the page is for; what you get every
day (the two-answer question, the working, the trap); the series "Superday in 40s"; the free DCF guide; follow. It does
not exist yet; it is a job for the carousel run, and only with Pietro's yes, since it changes a pin.

---

## 5. The link and the flow behind it

**The link (agrees with N6 on the door, changes the address):**

| Field | Text |
|---|---|
| URL | `https://ib-interviews.pages.dev/go/dcf/?utm_source=instagram&utm_medium=social&utm_campaign=bio` |
| Title | Free DCF guide |

N6 used the short address `/dcf`, a 301 redirect to `/go/dcf/`. Cloudflare's redirect docs don't say an incoming query
string is passed through a redirect (S7), so the tagged link goes straight to the page. One link, not five: a menu
splits the few people who tap.

**The flow, step by step (from the repo, as built on 13 Dec):**

1. Profile: bio line 3 says "Free DCF guide below"; the link sits under it.
2. `/go/dcf/`: one screen, headline, three outcomes checked against the guide's contents (`site/funnel.py`), the Kit
   form (10238361) with privacy microcopy, the guide cover that opens on a preview. Sign-up button above the fold at
   390 x 844 (site QA, W4).
3. Submit: the form posts to Kit in the background and lands on `/thanks/dcf/` (steps, spam tip, Day 01 of the 30-day
   Superday plan); if the background post fails, the normal Kit post runs.
4. Kit sends the guide; then the Sunday and Wednesday broadcasts (`docs/email/email-calendar.md`; Kit's free plan has
   no automated sequences).

**Two gaps that stop us knowing whether the bio works (for the website job, not changed here):**

- **No source on the sign-up.** Kit records Referrer and UTM source, medium and campaign for sign-ups through a Kit
  form or landing page (S6). Our page posts the form with `fetch` and only the form fields (`site/static/site.js`, line
  440), and with no referrer policy set the browser sends only the site's origin across sites (S8). So a sign-up from
  the bio and one from a Reel caption look the same in Kit. Fix to check: copy the page's `utm_*` values and full URL
  into the form data before the post, then confirm in Kit with one test sign-up.
- **The calendar page is behind.** `/calendar/` says "checked 5 December 2026" and "Summer 2028 dates: not announced"
  for Goldman Sachs, while the firm's own 2028 page (G3, checked 13 Dec) gives an opening date of 1 Jan 2027. The site
  should read `docs/growth/recruiting-calendar.json`. Until it does, nothing on the profile links to it.

---

## 6. Highlights (six)

N6's five, plus **Deadlines**: the question every student on this page has in December is "when do applications
open", and G3 has the answer from the firms' own pages. Order and covers:

| Order | Title | Cover | Ground | File |
|---|---|---|---|---|
| 1 | Start here | START. | red | `profile/highlight-1-start-here.png` |
| 2 | Free guide | DCF. | ink | `profile/highlight-2-free-guide.png` |
| 3 | Deadlines | DATES. | teal | `profile/highlight-3-deadlines.png` |
| 4 | Accounting | P&L. | red | `profile/highlight-4-accounting.png` |
| 5 | Valuation | EV. | ink | `profile/highlight-5-valuation.png` |
| 6 | Fit | WHY. | teal | `profile/highlight-6-fit.png` |

Changes from N6's cover plan: no paper grounds (a paper circle vanished against the white profile page in the preview,
`profile/highlights-preview.png`), and two words shortened so they read at highlight size ("3 STATEMENTS" became
"P&L", "WHY IB" became "WHY"). Each word sits inside a 640 px box at the centre of the 1080 x 1920 cover, measured by
the render.

Frames for Start here, Free guide, Accounting, Valuation and Fit: N6 section 5, unchanged, except Start here frame 2:
"Every day: technical questions, each worked out with numbers in under a minute." (N6: "one technical question", see
3b).

### Deadlines (4 frames)

Only "dated" rows with verify=false from `recruiting-calendar.json`, in the firm's own terms, per its use rules.

1. Summer analyst applications: what the banks' own careers pages say. Checked 13 Dec 2026. Dates change, so check the
   firm's page before you apply.
2. Perella Weinberg, 2028 US Advisory Summer Analyst: application deadline 5 Jan 2027. Deutsche Bank, US 2027 Summer
   Internship early recruitment: 15 Dec 2026 to 16 Jan 2027.
3. Goldman Sachs, 2028 Summer Analyst Program: opens 1 Jan 2027. Wells Fargo, 2028 IB Summer Internship: posting ends
   24 Jan 2027. Citi, 2028 IB Summer Analyst, New York: anticipated close 1 Feb 2027.
4. Then the technicals start. The question in every first round: "Walk me through a DCF." Free guide: [link sticker to
   the bio URL, text FREE DCF GUIDE]

This highlight goes stale fastest: the first date (5 Jan) passes in three weeks. G7 re-checks the calendar weekly and
writes the replacement frames when a row changes; Pietro swaps them in.

---

## 7. The grid

- **The covers are already built for the tile.** Reel covers come from `build/reel_cover.py` (everything inside the
  3:4 crop, the title in a dark top panel over the art); the three carousel covers on the grid today were looked at at
  tile size this run and read cleanly (one question, three chips, one line).
- **Keep cover titles to 40 characters.** The cover renderer sets 132 px type up to 40 characters and 116 px up to 56,
  then 82% of that over art. On a 390 pt wide phone a grid tile is about 129 pt wide, so a 40-character title shows at
  about 13.0 pt and a 41 to 56 character one at about 11.4 pt (390 pt is an assumed common phone width). Of the four
  recent titles on record, one is over 40 ("Your startup: $80M. Your stake: $80M or $70M?", 45). This matches the open
  item in the quality log ("a title length check in reel_cover"); a job for the Reel run.
- **Reordering is now possible** (S5, since 8 Jun 2026), but not needed: with the pins set, the next six tiles are the
  newest posts, which is what shows the page is active.

---

## 8. How to tell whether it worked

- Pietro writes the day he made the edits in `docs/growth/plan.md` (one line under G5).
- Followers per day: `performance.json` `followers_by_day_et` (491 on 11 Dec, 494 on 12 Dec, 506 on 13 Dec, so +3 and
  +12 on the two days on record). Compare the 7 days after the edit with the 7 days before. Three days of history is
  too little to call a baseline, so the first honest read is 14 days of data around the edit.
- Sign-ups from the bio: only once the UTM gap in section 5 is fixed; then Kit's UTM Campaign "bio" counts them.
- Confounders to note next to the result: the Reel format trial (slot D changes every 3 days) and the recruiting
  season.

## Pietro's to-do (nothing has been done for him)

1. Bio: paste the recommended text (3b).
2. Link: the tagged URL and the title (5); remove any other links. Open it on a phone once.
3. Pins: edit the three captions (N6 section 4), then pin #7, Perpetuity, #14 in that order and check the top row.
4. Highlights: post the frames as Stories, then make the six highlights with the covers in `docs/growth/profile/`.
5. Contact: email button on, to an inbox he checks.
6. Write the edit date under G5 in `docs/growth/plan.md`.
