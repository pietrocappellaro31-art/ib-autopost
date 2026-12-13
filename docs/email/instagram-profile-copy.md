# Instagram profile copy that sends people to the free guide (backlog N6, 13 Dec 2026)

Drafts only. Nothing here has been changed on Instagram: the name, bio, link, captions of live posts, pins and
highlights are edited by Pietro in the app (CLAUDE.md: no changes to live posts without him). Checks:
`docs/email/checks/2026-12-13-instagram-profile-copy.py`.

**The one door.** Every piece below points to the same place: the free DCF guide, "Walk me through a DCF." (9 pages,
Kit form 10238361). The site already sends its main button there (`CTA_HREF = "/go/dcf/"` in `site/gen.py`), and
`ib-interviews.pages.dev/dcf` is a 301 to that page, so the short address is the one to use. Fallback if the site is
down: the Kit landing page `https://investment-banking-interviews.kit.com/c67cc65695` (same guide).

**Readings taken (no one to ask this run):**

1. One link in the bio, not five. Instagram allows up to five; a menu splits the few people who tap. The other two
   guides are one tap away on the /go/dcf/ page ("See everything on the site") and in the welcome emails.
2. The pinned three are existing Reels, chosen from `docs/daily/performance.json` (updated 13 Dec 13:05 UTC). Their
   captions are rewritten so the single ask is the guide; the comment question and the follow line come out of these
   three only. All other captions stay as they are.
3. The name field stays as it is (see 1 below).
4. Highlights are built from new Story frames. Covers and frames are text on the brand grounds; Pietro adds the link
   sticker in the app.
5. This overlaps G5 in `docs/growth/plan.md` (the full profile rewrite, owned by the growth task). This file only
   covers the copy that pushes to the guide; G5 can take it as its starting point.

---

## 1. Name field: keep "Investment Banking Interviews"

It is 29 characters and it is the exact phrase people type into search. The ig-profile rubric wants "name plus what
you do in searched words"; here the name already is the searched words, and adding a pipe and topics would push past
the rubric's 30 characters. No change.

## 2. Bio (150 characters at most)

The bio in `docs/brand-system.md` still says "Two questions a day", which stopped being true when the Reel count went
up. Three options, each under 150 characters including line breaks:

**A (recommended)**

```
Prepping for IB interviews? One technical question a day, worked out in under a minute.
DCF, LBO, M&A, accounting.
Free DCF guide below
```

**B**

```
For anyone recruiting for investment banking.
A Superday-style question every day, worked out step by step.
Free guide: Walk me through a DCF
```

**C**

```
The IB interview questions that trip people up, answered the way you'd say them out loud.
New one daily. Free DCF guide below
```

Why A: line one names who it's for and what they get ("under a minute" holds because the Reel standard sets 30 to 45
seconds, `docs/production/reel-film-standard.md`), line two carries the search terms the old bio had, and line three points straight at the link under it.

## 3. The link

| Field | Text |
|---|---|
| URL | `https://ib-interviews.pages.dev/dcf` |
| Title | Free DCF guide |

Before saving: open the URL on a phone once and check that the Kit form shows. If it doesn't, use the Kit landing page
above until the site is fixed.

## 4. The pinned three

Pin in this order (Instagram allows three; open the Reel, tap the three dots, "Pin to your profile").

| Slot | Job | Reel | Why this one |
|---|---|---|---|
| 1 | Best proof | #14, NOL tax, 10 Dec ([link](https://www.instagram.com/reel/DgySuD_hKJs/)) | Highest reach of the 30 Reels on record (1,522) and the longest average watch (21.2 s) |
| 2 | Explains the free guide | Perpetuity, 4 Dec ([link](https://www.instagram.com/reel/DgjTYvkguOd/)) | The perpetuity formula is the terminal value in a DCF, so the guide is the obvious next step; 1,348 reached, 13.8 s average watch |
| 3 | Introduces the page | #7, pre-money vs post-money, 7 Dec ([link](https://www.instagram.com/reel/Dgp-exbueeq/)) | Most shared Reel on record (9 shares from 1,216 reached): the one people pass on, so the best first impression |

Runner-up for slot 3: #10, the convertible bond, 8 Dec, saved 20 times (the most saves on record).

Each caption below keeps the first line, the worked numbers, the assumptions, the music credit and the AI voice line
exactly as posted. What changes: the closing lines, so the one ask is the guide.

### Slot 1 caption: #14, NOL tax

```
Superday in 40s #14: Lost $100M last year. Made $100M this year. Is the tax $0 or $21M?

Most people say $0, because the loss cancels the profit. That's wrong. And $21M is wrong too.

Last year's loss is a tax asset: a net operating loss (NOL), carried forward to cut future taxable profit.

The catch: under US federal rules, a loss from 2018 or later can only cut 80% of a year's taxable income.

80% of $100M = $80M of loss used this year.
$100M - $80M = $20M still taxed.
21% x $20M = $4.2M of tax.

And the $20M of loss that's left rolls on to next year.

NOLs come up in M&A interviews because they cut the tax a business pays later, which is worth money to a buyer. In a DCF that shows up in the tax line of free cash flow.

Our free guide walks through that line and every other one, with a full worked example. It's the link in our bio.

(Our example: an invented company; the US federal rate of 21%, no state tax or other deductions. The 80% limit is from the IRS instructions for Form 172: https://www.irs.gov/instructions/i172. Not tax advice.)

Music: Beams by Whvle (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #finance #accounting
```

### Slot 2 caption: perpetuity

```
Most people pick wrong: $2.5M today, or $100K a year forever?

Superday question. Most people take forever, because it never stops paying, so it has to be worth more. Nope.

Say your money earns 5% a year. Put the $2.5 million in at 5% and it pays you $125,000 every year, and you never touch the $2.5 million.

That's forever too, and it's $25,000 a year more than the other offer.

Here's the part that surprises people: $100,000 a year forever has a price. It's the payment divided by the rate. $100,000 / 5% = $2 million. So the lump sum wins by $500,000.

That same formula sits inside the terminal value of a DCF, which is why it comes up in interviews.

If "walk me through a DCF" is the question you're dreading, our free 9-page guide takes you through it start to finish, with the follow-ups. It's the link in our bio.

(Our example: a safe 5% a year forever, paid at the end of each year, no tax or inflation. Not advice.)

Music: Finance Background by The Mountain (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #finance #dcf
```

### Slot 3 caption: #7, pre-money vs post-money

```
Superday in 40s #7: $20M buys 20% of a startup. Is it worth $100M or $80M?

Most people say $100M, before the deal. Wrong moment.

$20M / 20% = $100M. That's the post-money value: what the company is worth right after the money lands.

Here's the catch. Those $100M include the investor's own $20M, which is now just sitting in the company's bank account, because nobody has spent a cent of it yet. It just came in.

Take that cash out and you get the pre-money value: $100M - $20M = $80M. That's what the business was worth before the round.

Check it: the investor owns $20M of $100M, which is 20%. The founders keep $80M of $100M, 80%.

In an interview, say which one you mean. Every time.

New here? This page posts a question like this every day, from accounting to LBOs, each one worked out with numbers. If you want to start with the classic, "walk me through a DCF", our free guide is the link in our bio.

(Our example: an invented startup and investor, one round, no option pool. Not advice.)

Music: Suspense Cinematic by Leberch (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #venturecapital #valuation
```

## 5. Story highlights

Five highlights, named for what a student wants to know on arrival. Titles are one or two words so they aren't cut
off under the circle. Covers: 1080x1920, one word in Source Serif 4 700 with the red full stop, centred so it sits
inside the circle crop, on the grounds of `docs/brand-system.md`.

| Order | Title | Cover text | Ground |
|---|---|---|---|
| 1 | Start here | START. | red `#D93A12`, white text |
| 2 | Free guide | DCF. | ink `#0A0A0A`, white text |
| 3 | Accounting | 3 STATEMENTS. | paper `#F7F5F2`, ink text |
| 4 | Valuation | EV. | ink `#0A0A0A`, white text |
| 5 | Fit | WHY IB. | paper `#F7F5F2`, ink text |

Every highlight ends on a frame with the link sticker to `https://ib-interviews.pages.dev/dcf`, sticker text
"FREE DCF GUIDE". One ask per frame; frames before the last carry no sticker.

### 1. Start here (4 frames)

1. This page is for anyone with an investment banking interview coming up.
2. Every day: one technical question, worked out with numbers in under a minute. Accounting, valuation, M&A, LBOs.
3. One question to expect in any technical round: "Walk me through a DCF." So that's the free guide.
4. Nine pages: the 90-second answer, a worked example, and eight follow-ups with answers. [link sticker]

### 2. Free guide (4 frames)

1. "Walk me through a DCF." Here's the short version.
2. Project free cash flow. Add a terminal value. Discount both to today at the cost of capital. That's enterprise value.
3. Then the follow-ups start. Which discount rate? Perpetuity growth or exit multiple? How do you get to a share price?
4. The free guide answers eight of them. [link sticker]

### 3. Accounting (4 frames)

1. "Depreciation goes up by $10. Walk me through the statements." Assume a 25% tax rate.
2. Income statement: pre-tax income down $10, tax down $2.50, net income down $7.50.
3. Cash flow: net income down $7.50, add back the $10 of depreciation, cash up $2.50. Balance sheet: cash up $2.50, PP&E down $10, retained earnings down $7.50. It balances.
4. Free cash flow in a DCF starts from the same lines. The free guide takes it from here. [link sticker]

### 4. Valuation (4 frames)

1. Market cap 800. Debt 300. Cash 100. What's the enterprise value?
2. 800 + 300 - 100 = 1,000. You add the debt because a buyer takes it on. You take off the cash because the buyer gets it.
3. A DCF works the other way round: it gives you enterprise value first, and you walk back to the equity and a share price.
4. The free guide shows that walk, step by step. [link sticker]

### 5. Fit (3 frames)

1. "Why investment banking?" A strong answer has three parts and takes about a minute.
2. The moment that pointed you at finance. Why banking in particular. What you've already done about it.
3. Then the technicals start. Be ready for "walk me through a DCF". Free guide: [link sticker]

---

## 6. Score against the ig-profile rubric (only the parts this file changes)

The live profile can't be opened from a cloud run, so this scores the six copy items (58 of the rubric's 100 points)
from what the repo records. "Before" for pins, link and highlights is "not on record", not a measured zero.

| Item | Points | Before (repo record) | After these drafts |
|---|---|---|---|
| Name field | 12 | 9: the searched phrase, nothing else fits | 9: unchanged |
| Bio first line | 12 | 4: a list of topics | 10: who it's for and what they get |
| Bio body | 8 | 3: a cadence that's no longer true | 7: one offer, in sentences |
| Pinned three | 10 | not on record | 9: three jobs, picked from the data |
| Link | 8 | not on record | 8: one door that matches the bio |
| Highlights | 8 | not on record | 7: five, named for what people ask |
| **Copy items** | **58** | | **50** |

What the rest needs isn't copy: a "Start here" carousel that would beat a Reel in pin slot 3, and Reel covers that
read at thumbnail size (G5).

## 7. Pietro's to-do, in order

1. Bio: paste option A.
2. Link: add the URL and title above; remove any other links.
3. Pins: edit the three captions above, then pin in order 1, 2, 3.
4. Highlights: post the 19 frames as Stories (or have the Story task render them), then add them to the five
   highlights with the covers above.
5. Update the bio line in `docs/brand-system.md` once the new one is live.

## Sources opened 13 Dec 2026

- Instagram links in bio, up to five, added under Edit profile, Links: [TechCrunch, 18 Apr 2023](https://techcrunch.com/2023/04/18/instagram-takes-on-linktree-and-others-with-support-for-up-to-5-links-in-bio/) and [Meta Help Center](https://www.meta.com/help/subscriptions/29142271265407659/)
- Pinning up to three posts or Reels: [TechCrunch, 7 Jun 2022](https://techcrunch.com/2022/06/07/instagram-pin-posts-to-your-profile/)
- Bio limit of 150 characters, caption cut at about 125: [Bitly](https://bitly.com/blog/instagram-character-limit/), [Metricool](https://metricool.com/instagram-limits/)
- Highlight names short enough not to be cut off; adding stories and changing covers: [Superprofile guide](https://superprofile.bio/guides/instagram-highlights)
- Our own numbers: `docs/daily/performance.json`; guide contents: `site/content.py`; the /dcf redirect: `site/gen.py`
