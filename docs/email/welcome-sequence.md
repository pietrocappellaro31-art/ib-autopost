# Welcome sequence: 5 emails over 10 days

For new subscribers from any free guide. Sender: Investment Banking Interviews. No sales pitch until products are on sale. No em dashes. Never present Pietro as a banker.

Status (5 Dec 2026): drafted, not live. Kit's free plan has no sequences; see the options at the bottom.

---

## Email 1 (day 0, right after confirming)

**Subject:** Your guide, and what happens next
**Preview:** One short email a week. Here is what to expect.

Hi {{ subscriber.first_name | default: "there" }},

Your guide is on its way (check the button in the confirmation email if you missed it).

Quick intro: this is Investment Banking Interviews. We break down the questions you will actually get in IB interviews, the technicals and the "why banking" ones, into answers you can say out loud.

Over the next ten days you will get four short emails:

1. How the three statements link (the question that trips up most people)
2. Enterprise value vs equity value, with real numbers
3. How to answer "Why investment banking?" without sounding rehearsed
4. A ten-day checklist before your first interview

One favour: hit reply and tell me where you are in recruiting. Sophomore, junior, lateral, already interviewing? It shapes what we write next.

Investment Banking Interviews

---

## Email 2 (day 2)

**Subject:** "Walk me through the three statements"
**Preview:** The 30-second answer, and the follow-up that catches people.

Hi {{ subscriber.first_name | default: "there" }},

This is one of the first technical questions in almost every first round. Here is a clean answer:

"The income statement shows revenue and expenses over a period and ends in net income. Net income flows to the top of the cash flow statement, which adjusts for non-cash items like depreciation and for changes in working capital, then adds investing and financing cash flows to get the change in cash. That change in cash, along with net income flowing into retained earnings, links to the balance sheet, which must still balance."

The follow-up they love: "Depreciation goes up by 10. Walk me through the statements." Assume a 25% tax rate:

- Income statement: pre-tax income down 10, tax down 2.5, net income down 7.5.
- Cash flow statement: net income down 7.5, add back depreciation of 10, so cash up 2.5.
- Balance sheet: cash up 2.5, PP&E down 10, assets down 7.5. Retained earnings down 7.5, so it balances.

Practise saying it out loud once today. It sticks much faster than reading it.

Investment Banking Interviews

---

## Email 3 (day 4)

**Subject:** Enterprise value vs equity value (with numbers)
**Preview:** The bridge every interviewer expects you to know cold.

Hi {{ subscriber.first_name | default: "there" }},

Equity value is what the shareholders own. Enterprise value is what the whole business is worth to everyone who funds it: shareholders and lenders.

The basic bridge: Enterprise value = Equity value + Debt - Cash
(plus preferred stock and non-controlling interests, when there are any).

Example: a company has a market cap of 800, debt of 300 and cash of 100.
Enterprise value = 800 + 300 - 100 = 1,000.

Why subtract cash? If you bought the whole company, you would get its cash too, which effectively lowers what you paid for the operating business.

Common follow-up: "Which multiples use which value?" EV goes with metrics before interest, available to all funders (EV/EBITDA, EV/Revenue). Equity value goes with metrics after interest, belonging to shareholders only (P/E).

Investment Banking Interviews

---

## Email 4 (day 7)

**Subject:** "Why investment banking?" without sounding rehearsed
**Preview:** A three-part structure that works for any background.

Hi {{ subscriber.first_name | default: "there" }},

Interviewers hear the same answers all day: "fast-paced", "steep learning curve", "work with smart people". True, but forgettable.

A structure that works:

1. **The spark:** one specific moment that got you interested. A class, a deal you followed, a job. Specific beats impressive.
2. **What you did about it:** the steps you took since then, such as a finance club, a course, an internship, a model you built.
3. **Why this role, now:** what the analyst job gives you that nothing else does at this stage, and why this firm fits.

Keep it to about 60 seconds. Then stop talking and let them ask.

Try writing yours in three sentences, one per part. If you reply with it, we may use anonymised examples (only with your OK) in a future email.

Investment Banking Interviews

---

## Email 5 (day 10)

**Subject:** Your 10-day interview checklist
**Preview:** What to review, in order, before a first round.

Hi {{ subscriber.first_name | default: "there" }},

If your first round is ten days away, here is a simple order to work in:

- Days 1 to 3: accounting and the three statements (email 2)
- Days 4 to 5: enterprise value, equity value and multiples (email 3)
- Days 6 to 7: DCF (your free guide) and the basics of an LBO
- Day 8: your story and "Why IB?" (email 4), out loud, timed
- Day 9: two or three recent deals in the group you are interviewing for
- Day 10: a mock interview with a friend, then rest

From here on you will get one short email a week with interview questions and how to answer them. More free guides are on the site: https://ib-interviews.pages.dev/#free-guides

Good luck.

Investment Banking Interviews

---

## How to run it without paying

Kit's free plan does not include email sequences or automations (checked 5 Dec 2026). Options:

1. **Weekly broadcasts (free, in Kit):** send emails 2 to 5 as the first four weekly emails. Everyone gets them, but not timed to their signup date.
2. **Paid Kit plan:** sequences and automations, with a monthly fee.
3. **Another email tool with a free plan that includes automations:** would mean moving the list and forms.
