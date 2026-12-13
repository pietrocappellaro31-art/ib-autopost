# Email calendar: 13 Dec 2026 to 6 Mar 2027 (12 weeks)

Status: DRAFT plan for Pietro's review (backlog N2, 12 Dec 2026). Nothing is sent and no Kit broadcast is created or
scheduled from this file. Dates, weekdays, issue numbers and launch spacing are checked by
`docs/email/checks/2026-12-12-email-calendar.py` ("all checks pass").

## The rhythm (the reading taken)

We'd send two short emails a week, both as Kit broadcasts to the whole list:

- **Sunday: the weekly brief.** Five stories from Monday to Friday of the week before, each with the question you
  could be asked. Call to action: forward it to a friend with a first round coming up. This is the email that grows
  the list.
- **Wednesday: one interview question, answered.** Weeks 1 to 4 are welcome emails 2 to 5 from
  `welcome-sequence.md`, so everyone on the list gets them. After that, a new lesson each week, or a launch email in a
  launch week. This is the email that earns the sale later.

Why two and not one: Kit's free plan has no sequences (Kit help centre, checked again 12 Dec 2026), so the welcome
lessons can only go out as broadcasts. If we folded them into the Sunday brief, one email would have two jobs and two
asks. If you'd rather send one email a week, drop the Wednesday column and the briefs stand on their own; the welcome
lessons then run on Sundays 3 to 6 and the briefs pause for those weeks.

I'd start at 09:00 ET on both days. Most Instagram views come from outside the US (decisions log), so a
morning ET send also lands in the European afternoon. After four weeks we'll compare open rates by day in Kit and move the time if one's clearly
better. Kit's free plan includes A/B testing on broadcasts, which can test subject lines from week 2.

## The 12 weeks

| Wk | Sunday brief | Wednesday email | Theme | The one ask |
|---|---|---|---|---|
| 1 | 13 Dec: issue 1, week of 7 Dec (drafted, N1) | 16 Dec: welcome 2, the three statements | Accounting | Say the answer out loud once today |
| 2 | 20 Dec: issue 2, week of 14 Dec (N3) | 23 Dec: welcome 3, EV vs equity value | Valuation | (none in the draft; add "reply with your bridge" or leave it ask-free) |
| 3 | 27 Dec: issue 3, week of 21 Dec (N7). Short week: early close Thu 24 Dec, closed Fri 25 Dec. Three stories is fine | 30 Dec: welcome 4, "Why investment banking?" | Your story | Reply with your three sentences |
| 4 | 3 Jan: issue 4, week of 28 Dec. Short week: closed Fri 1 Jan. Three stories is fine | 6 Jan: welcome 5, the 10-day checklist | Planning the year | Get another free guide |
| 5 | 10 Jan: issue 5, week of 4 Jan | 13 Jan: "Reply with your interview date" (N5) | Where are you in recruiting? | Reply with one line |
| 6 | 17 Jan: issue 6, week of 11 Jan | 20 Jan: lesson, the two ways to calculate terminal value | DCF | Get the free DCF guide |
| 7 | 24 Jan: issue 7, week of 18 Jan. Short week: closed Mon 18 Jan (MLK Day) | 27 Jan: lesson, accretion and dilution in an all-stock deal | M&A | Reply with your answer to a follow-up |
| 8 | 31 Jan: issue 8, week of 25 Jan | **3 Feb: launch window A, announce** (if Pietro has said yes; otherwise lesson: what drives LBO returns) | LBO | Launch: see the product page. Lesson: get the free three statements guide |
| 9 | 7 Feb: issue 9, week of 1 Feb | 10 Feb: launch A, last call (otherwise lesson: "Tell me about a time you disagreed with a teammate") | Behavioural | Launch: buy before the stated date. Lesson: get the free "Why IB?" guide |
| 10 | 14 Feb: issue 10, week of 8 Feb | 17 Feb: lesson, why precedents show higher multiples than comps. Same day, re-engagement email to the inactive segment only (N5) | Comps and precedents | Lesson: reply. Re-engagement: click to stay |
| 11 | 21 Feb: issue 11, week of 15 Feb. Short week: closed Mon 15 Feb (Washington's Birthday) | **24 Feb: launch window B, announce** (otherwise lesson: the cold email to an analyst) | Applications and networking | Launch: see the product page. Lesson: reply with your subject line |
| 12 | 28 Feb: issue 12, week of 22 Feb | 3 Mar: launch B, last call (otherwise lesson: the week before a superday) | Superday | Launch: buy before the stated date. Lesson: open the 30-day Superday plan on the site |

In launch weeks we also send the **value email on the Friday**: 5 Feb for window A, 26 Feb for window B. That makes 24 sends
over 12 weeks with no launch and 26 with both.

Each Wednesday lesson after week 4 starts from a question we've already answered in `site/content.py` (QUESTIONS, SUPERDAY,
the product samples), rewritten as a 200 to 300 word email with one worked example. There are no new facts in them, so there's nothing to source; every number in a worked example gets its own check script, as with the briefs.

## Product launches (only after Pietro's yes)

None of this happens until the Product studio's launch kit (its backlog item P9) is done and Pietro says
yes to that product, its price and its Payhip page. Until then, launch weeks are ordinary lesson weeks.

- **Window A, week 8 (announce 3 Feb, value 5 Feb, last call 10 Feb): The Technical Interview Playbook.** Why: it's
  the product the site already shows with a free sample PDF, and it matches the technical lessons of weeks 1 to 7.
  Open point for N4: the site says 605 questions, the Product studio plan says 400. The launch emails quote no count
  until the finished PDF exists and the count is checked.
- **Window B, week 11 (announce 24 Feb, value 26 Feb, last call 3 Mar): whichever product the studio finishes next**,
  most likely the behavioural question bank or the LBO model template. Week 11's theme can swap to match.
- Two clear weeks between window A's last call and window B's announcement (checked). Never two launches closer than that.
- **"Last call" needs a real deadline.** Only send it if Pietro sets one, such as a launch price that ends on a date. With
  no deadline, the third email becomes a plain reminder with no urgency words. No invented scarcity.
- If we miss a window, the launch moves to the next Wednesday that keeps the two-week gap. It won't ever bump a brief.
- Launch emails go to the whole list, except anyone who replies in week 5 that their interviews are over; they get
  the lesson instead (needs the segment below).
- The Sunday brief keeps its own ask (forward it) in launch weeks. We don't put a sales line in the brief.

## Segments to set up in Kit (free plan includes tagging and segmenting)

1. **Interview date** (from week 5 replies): tag by month of the first interview, plus "not interviewing yet" and
   "done for this cycle". You'd tag replies by hand in Kit; with a small list that's a few minutes' work.
2. **Which guide they came for**: each of the five Kit forms (dcf, statements, why, crash, brief) is a different sign-up, so
   tag by form. Launch emails can lead with the closest free guide.
3. **Inactive** (for week 10): no opens in the last 6 sends. Check in Kit's segment builder that the free plan can
   filter by opens. If it can't, we skip the re-engagement email this cycle. It shouldn't go to everyone.

## New subscribers after week 4

Anyone who joins after 6 Jan won't get welcome emails 2 to 5. Two ways to handle it on the free plan, cheapest first:

- Add a "Start here" link to the confirmation and incentive emails, pointing at a page that holds the four lessons.
  (A site page; not built here, this task only writes in docs/email/.)
- Or, if Kit lets a broadcast go to a segment filtered by sign-up date (check in Kit), resend welcome 2 to 5 on the
  Wednesdays of weeks 9 to 12 to people who joined after 13 Dec, while everyone else gets that week's lesson. Two
  versions of the Wednesday send in those weeks.

## Copy changes the welcome emails need before week 1

I haven't applied these, because they depend on you approving the cadence above:

- Welcome email 1 says "Over the next ten days you will get four short emails." With broadcasts, change it to:
  "Every Wednesday for the next four weeks you'll get one interview question, answered, and every Sunday a short brief
  on the week's deals and rates."
- Welcome email 5 says "From here on you will get one short email a week." Change to "two short emails a week: the
  brief on Sunday and one question on Wednesday."
- Welcome email 1 itself has no slot in a broadcast calendar. Its content (what to expect, "reply and tell me where
  you are") fits the incentive email that Kit sends with each guide, if the incentive email text can be edited per form.
- Welcome 3 has no ask. We can add "reply with your own bridge using any company's numbers", or leave it as the one
  email that doesn't ask for anything.

## Decisions for Pietro

1. Do you want two emails a week (Sunday brief, Wednesday lesson), or one?
2. Do we start on Sun 13 Dec with brief issue 1, or push the whole calendar a week later?
3. Which product goes first, and is there a launch price with an end date? That decides whether "last call" is real.

Sources opened 12 Dec 2026:
[Kit free plan (help.kit.com)](https://help.kit.com/en/articles/16627071-the-kit-free-plan),
[NYSE Group 2026 to 2028 holiday calendar (ICE)](https://ir.theice.com/press/news-details/2025/NYSE-Group-Announces-2026-2027-and-2028-Holiday-and-Early-Closings-Calendar/default.aspx)
