# Segmentation and re-engagement emails (backlog N5)

Status: DRAFTS for Pietro's review, 13 Dec 2026. Nothing is sent and no Kit broadcast is created or scheduled from
this file. Dates, weekdays, the worked example and the rules (one link per email, no em dashes, no banker claim,
subject and preview length) are checked by `docs/email/checks/2026-12-13-re-engagement-and-segmentation.py`.

Where they sit in `email-calendar.md`:

- **Wed 13 Jan 2027 (week 5): "When is your first interview?"** to the whole list. The one ask: reply with one line.
- **Wed 17 Feb 2027 (week 10): "Should we keep emailing you?"** to the inactive segment only, on the same day as the
  normal Wednesday lesson for everyone else. The one ask: click to stay.
- **Mon 22 Feb 2027: the optional second re-engagement email**, to the inactive people who haven't clicked yet.

---

## Email A: "Reply with your interview date" (Wed 13 Jan, whole list)

**Subject:** When is your first interview?
**Preview:** One line back from you changes what we send.

Hi {{ subscriber.first_name | default: "there" }},

Quick one this week. It takes ten seconds.

Hit reply and tell us roughly when your next interview is. The month is plenty. Something like:

- "First round in March"
- "Superday next week"
- "Not interviewing yet, applying this summer"
- "Done for this cycle"

Here's why we're asking. Someone with a superday on Friday needs short answers to say out loud, not a new topic. Someone six months out has time to build the basics properly, one a week. Right now everyone on this list gets the same email, and that won't work for long.

Your reply becomes a tag on your email address, and that's all. If most of you say February, the Wednesday lessons get to LBOs and superday prep sooner. If you're done for this cycle, you'll keep getting the Sunday brief, but we'll leave you out of anything about buying prep material.

And if your first round is under two weeks away: the 10-day checklist we sent on 6 Jan is the order we'd still work in.

Investment Banking Interviews

---

## Email B1: "Should we keep emailing you?" (Wed 17 Feb, inactive segment only)

**Subject:** Should we keep emailing you?
**Preview:** One click keeps you on the list. No click, and we'll stop.

Hi {{ subscriber.first_name | default: "there" }},

You haven't opened one of our emails in a while. That's fine. Recruiting comes in seasons and inboxes fill up.

We'd rather write to fewer people who read us than keep landing somewhere we're ignored. So if you still want the Sunday brief and the Wednesday question, click below. There's nothing to fill in.

Keep me on the list: https://ib-interviews.pages.dev/

If you don't click, we'll take you off the list on Monday 1 March. No hard feelings. Any free guide on the site signs you back up later.

So this email isn't empty, here's this week's question anyway.

"A company raises $100 of debt and keeps the cash. What happens to enterprise value?"

Nothing, in the simple case. Debt goes up by $100 and cash goes up by $100, so net debt doesn't move and enterprise value doesn't either. Equity value stays put too, because the company hasn't done anything with the money yet.

Investment Banking Interviews

---

## Email B2 (optional): the last one (Mon 22 Feb, inactive segment minus "reactivated")

**Subject:** Last email unless you click
**Preview:** We'll take you off the list on 1 March.

Hi {{ subscriber.first_name | default: "there" }},

Short one. Last week we asked if you still want our emails and didn't hear back, so this is the last one unless you click below.

Keep me on the list: https://ib-interviews.pages.dev/

If interviews are over for you, or banking isn't the plan any more, that's a good reason to let it go. Good luck with whatever comes next.

Investment Banking Interviews

---

## How to run A (the reply email)

1. Send it as a normal Wednesday broadcast to the whole list. Check the broadcast's reply-to address is an inbox
   Pietro reads.
2. Tag each reply by hand in Kit (the free plan includes tagging and segments; Kit free plan page, opened 13 Dec).
   Suggested tags, one per person:
   - `interview-2027-01`, `interview-2027-02`, and so on, for the month of the next interview
   - `interview-not-yet` for "applying later" or no date yet
   - `interview-done` for "done for this cycle"
   No reply means no tag. Nothing else from the reply (school, year, firm names) goes into Kit.
3. What the tags change, and nothing more:
   - Launch emails go to everyone except `interview-done` (they get that week's lesson instead), as the calendar says.
   - Count the month tags after a week. If one month clearly leads, move the matching Wednesday lessons earlier.
4. Optional short replies Pietro can paste back. Keep them about the reader, never about a banking career of ours:
   - "Thanks, noted. Good luck in [month]. The Wednesday emails will get to [topic] soon."
   - For a superday within a week: "Thanks. With a week to go, the 'Final days' part of the 30-day Superday plan on
     the site is the bit we'd read. Good luck."
5. If replies pile up faster than they can be tagged by hand, a later version can swap the reply for four links,
   one per answer, and tag from each link's Clicks report (method in step 3 of B below). Not drafted: it turns one
   question into four buttons, and replies tell us more.

## How to run B (re-engagement)

Kit's own definition, from its list-cleaning help page (opened 13 Dec 2026): a subscriber is cold when they haven't
opened an email or clicked a link in the last 180 days; for someone who subscribed recently, the window is the first
60 days after subscribing. Kit's suggested clean-up is a two-email re-engagement, tagging whoever clicks as
reactivated, then unsubscribing (not deleting) the rest one week after the last email. Its ready-made cleaning
templates are on paid plans, and the free plan has no sequences or visual automations (Kit free plan page), so we do
the same steps by hand with broadcasts:

1. **Before 17 Feb, build the segment "inactive".** Use Kit's cold-subscriber filter if the free plan's segment
   builder shows it. On 17 Feb the 60-day window means only people who joined on or before 19 Dec 2026 can be cold,
   so the segment will be small or empty if the list mostly grew after that. If the free plan has no way to filter by
   opens or cold status, skip B this cycle, as the calendar says. It must not go to the whole list.
2. **Wed 17 Feb:** send B1 to "inactive" only. Everyone else gets the normal lesson.
3. **Tag the clickers.** In B1's report, open Clicks, click the link, select everyone listed and bulk-add the tag
   `reactivated` (Kit help page on tagging subscribers who clicked a link). This catches clicks up to that moment, so
   repeat it before each step below.
4. **Mon 22 Feb (optional):** send B2 to "inactive" minus `reactivated`. Skip it and the removal can move up to
   Wed 24 Feb, a week after B1.
5. **Wed 24 Feb:** leave "inactive" minus `reactivated` out of the launch B announcement. People who aren't opening
   shouldn't be the first to get a sales email.
6. **Mon 1 Mar, Pietro's decision:** tag the clickers from both emails once more, then bulk-unsubscribe "inactive"
   minus `reactivated`. Unsubscribe, don't delete, as Kit suggests. They can sign up again from any guide. If Pietro
   would rather keep them, drop the removal line from B1 and B2 before sending, because both emails promise it.
7. If any date moves, change "Monday 1 March" in B1 and "1 March" in B2's preview to match. The removal date must be
   real.

The link in B1 and B2 is the site's home page. Any link works for the Clicks report; the home page is the one that
isn't selling anything.

## Readings taken (13 Dec 2026)

- Two drafts for B, with B2 optional, because Kit's own suggestion is two emails and the backlog asked for "a
  re-engagement email". B1 works alone.
- B1 carries a short answered question so it isn't an empty ask. It has no reply line, so the click stays the one
  call to action. The question and answer are the ones already on the site (`site/content.py`, QUESTIONS).
- Email A asks for a reply, not clicks, to match welcome email 1 ("tell me where you are in recruiting") and the
  calendar's week 5 line.
- Removing people is Pietro's call, so step 6 of B is marked as his decision, and the emails say so only if he keeps it.

## Decisions for Pietro

1. Send email A on 13 Jan as planned?
2. Run re-engagement at all this cycle (it depends on Kit's free plan letting a segment filter by opens or cold status)?
3. Send B2 as well as B1?
4. Unsubscribe the non-clickers on 1 March, or keep them and soften the emails?

Sources opened 13 Dec 2026:
[Kit: Cleaning and managing your list](https://help.kit.com/en/articles/5268661-cleaning-and-managing-your-list),
[Kit: Tagging subscribers who clicked an email link](https://help.kit.com/en/articles/4106014-tagging-subscribers-who-clicked-an-email-link),
[Kit: The Kit Free plan](https://help.kit.com/en/articles/16627071-the-kit-free-plan)
