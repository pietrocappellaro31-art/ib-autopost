# Launch emails: three per product (backlog N4)

Status: DRAFTS for Pietro's review, 13 Dec 2026. Nothing is sent and no Kit broadcast is created or scheduled from
this file. Numbers in the worked examples are checked by `docs/email/checks/2026-12-13-launch-emails.py`, which also
checks the rules (one link per email, no em dashes, no banker claim, subject and preview length, only the fill-ins
listed below).

## How to use these

- **Nothing here goes out before Pietro's yes** to that product, its price and its live Payhip page (the Product
  studio's P9 launch kit). Until then the launch windows in `email-calendar.md` stay lesson weeks.
- **Order in a launch week:** announce on Wednesday, value on Friday, last call the next Wednesday
  (window A: 3, 5 and 10 Feb; window B: 24 and 26 Feb, 3 Mar).
- **Send to:** the whole list minus anyone tagged "done for this cycle" (week 5 replies).
- **The link** in every email is the product page on the site. It only shows a Buy button once the product's Payhip
  URL is set in `site/content.py` (`buy=`). Check that before sending.
- **Prices aren't final.** Every price is a fill-in. The site's current placeholders are in the table, for reference
  only.
- **Counts aren't final.** No email quotes a question count, page count or lesson count from the site. Where a count
  would help, there's a fill-in to take from the finished file. The Playbook in particular: the site says 605
  questions, the book is being built (97 of 605 on 13 Dec), and the old plan said 400.
- **Last call needs a real deadline.** Each email 3 has two versions. Use version A only if Pietro sets a launch
  price that ends on a date. Otherwise use version B, which is a plain reminder with no urgency words.
- **Sign-off** is always the page, "Investment Banking Interviews". Never a personal banking background.

### Fill-ins

| Fill-in | What goes there | Who decides |
|---|---|---|
| `[[PRICE]]` | the product's price, e.g. "$24" | Pietro |
| `[[LAUNCH_PRICE]]` | the lower launch price, only if there is one | Pietro |
| `[[DEADLINE]]` | the day and time the launch price ends, with time zone, e.g. "Tuesday 10 Feb at 11:59 pm ET" | Pietro |
| `[[COUNT]]` | the count from the finished product (questions, tabs, lessons, emails) | taken from the final file |
| `[[SUM_OF_PRICES]]` | the five single prices added up | the check script |
| `[[BUNDLE_SAVING]]` | that sum minus the bundle price | the check script |

Site placeholders today (`site/content.py`, not final): Playbook $24, behavioural bank $19, LBO template $29,
resume pack $12, crash course $59, bundle "price at launch". The five single prices add up to $143 (checked).

### Launch readiness (13 Dec 2026, from `docs/products/studio-plan.md`)

| Product | Built? | Can launch when |
|---|---|---|
| The Technical Interview Playbook | in progress, 97 of 605 questions | the book is finished and counted |
| The behavioural question bank | not started (P3) | P3 done |
| LBO model template | not started (P4) | P4 done and recalculated |
| Resume and networking email pack | not started (P5) | P5 done |
| Technicals crash course | scripts only planned (P7), no video | the lessons are recorded. These emails sell video, so they wait for it |
| All-access bundle | needs all five | every product above is on sale |

---

## 1. The Technical Interview Playbook

Page: https://ib-interviews.pages.dev/products/technical-interview-playbook/
Segment note: leads well with people who came in through the DCF guide.

### 1.1 Announce (Wednesday)

**Subject:** The Technical Interview Playbook is out
**Preview:** Every technical question we've written, in one PDF.

Hi {{ subscriber.first_name | default: "there" }},

For the past few weeks these emails have taken one technical question at a time: the three statements, the bridge
from equity value to enterprise value, accretion and dilution.

The Technical Interview Playbook is the whole set in one place. It's a PDF of [[COUNT]] original questions in ten
chapters, starting with accounting and ending with restructuring, plus a rapid-fire round to finish.

Every answer is written the way you'd actually say it in the room. Most come with the follow-up an interviewer tends
to ask next, a trap to avoid, or the place where US and UK/EU accounting differ. Each one is marked basic,
intermediate or advanced, so you can start where you are.

It's [[PRICE]] on Payhip. You get a download link right after paying, and the same link in your receipt.

The page has the full chapter list and a free sample you can read first:
https://ib-interviews.pages.dev/products/technical-interview-playbook/

Investment Banking Interviews

### 1.2 Value (Friday)

**Subject:** 20 million options. How many new shares?
**Preview:** The treasury stock method, with numbers you can check.

Hi {{ subscriber.first_name | default: "there" }},

Here's a question that turns up in first rounds, usually right after the equity value bridge.

"A company's shares trade at $40. It has 200 million basic shares and 20 million options with a $25 strike. What's
the diluted share count?"

The treasury stock method, step by step:

1. The options are in the money ($25 is below $40), so assume they're exercised.
2. Exercise brings in 20 million x $25 = $500 million.
3. The company uses that cash to buy back shares at $40: $500 million / $40 = 12.5 million shares.
4. Net new shares: 20 - 12.5 = 7.5 million.

Diluted shares are 207.5 million, so equity value is 207.5 million x $40 = $8.3 billion.

The follow-up they like: "And 10 million more options with a $50 strike?" Those are out of the money at $40, so
nobody exercises them. They don't change the count at all.

Chapter 2 of the Playbook is equity value and dilution, questions like this one with their follow-ups:
https://ib-interviews.pages.dev/products/technical-interview-playbook/

Investment Banking Interviews

### 1.3 Last call, version A (only with a real deadline)

**Subject:** Playbook launch price ends [[DEADLINE]]
**Preview:** After that it goes back to [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

A short one. The Technical Interview Playbook is [[LAUNCH_PRICE]] until [[DEADLINE]]. After that it's [[PRICE]].

If you've got a first round in the next few weeks, here's how we'd use it: one chapter a day, answering out loud
before reading ours. Accounting and enterprise value first, because that's where interviews usually start.

The chapter list and the free sample are on the page:
https://ib-interviews.pages.dev/products/technical-interview-playbook/

Investment Banking Interviews

### 1.3 Last call, version B (no deadline)

**Subject:** One chapter a day before your first round
**Preview:** How to use the Playbook if your interview is close.

Hi {{ subscriber.first_name | default: "there" }},

Quick reminder that the Technical Interview Playbook is out, in case last week's email got buried.

If your first round is a couple of weeks away, here's a simple way to use it: one chapter a day, and answer each
question out loud before you read ours. Start with accounting and enterprise value, since that's where most
interviews start. Leave the rapid-fire round for the last two days.

It's [[PRICE]], and the chapter list and free sample are on the page:
https://ib-interviews.pages.dev/products/technical-interview-playbook/

Investment Banking Interviews

---

## 2. The behavioural question bank

Page: https://ib-interviews.pages.dev/products/behavioral-question-bank/
Segment note: leads well with people who came in through the "Why IB?" guide.

### 2.1 Announce (Wednesday)

**Subject:** The fit questions, answered
**Preview:** A structure and a worked answer for each one.

Hi {{ subscriber.first_name | default: "there" }},

It's common to prepare technicals for weeks and then make up the fit answers in the room. We think that's the
easiest place to lose points, and the easiest place to win them back.

The behavioural question bank is [[COUNT]] fit questions in five parts: your story and motivation, teamwork and
conflict, leadership and initiative, failure, pressure and feedback, and the questions to ask your interviewer at the end.

Every question gets a structure you can reuse and a worked example answer. The examples aren't scripts to memorise.
They show what a good answer sounds like, so you can build yours from your own experience.

It's [[PRICE]] on Payhip, a PDF you can download straight after paying.

See the five parts and a sample answer here:
https://ib-interviews.pages.dev/products/behavioral-question-bank/

Investment Banking Interviews

### 2.2 Value (Friday)

**Subject:** "Tell me about a time you disagreed with a teammate"
**Preview:** Four beats, under two minutes.

Hi {{ subscriber.first_name | default: "there" }},

This one catches people because the honest answer sounds like a complaint. Here's a structure that keeps it calm.
Four beats, under two minutes:

- **Situation.** One sentence. "In my corporate finance class, four of us had to value a listed retailer."
- **Tension.** Say what you disagreed about, and be fair to the other side. "A teammate wanted to include two
  online-only retailers as comparables. I thought their growth made them a poor match. He thought leaving them out
  ignored where the industry was going."
- **Action.** This is most of the answer. "I suggested we run it both ways and show the professor the gap. It was
  bigger than either of us expected, so we kept the store-based set as the main case and showed the online names as
  a sensitivity."
- **Result.** "We presented both, and the class discussion ended up being about exactly that choice. I'd do it the
  same way again: when we disagree on an assumption, I'd rather test it than argue it."

Notice what's missing: nobody's the villain, and the result isn't "I was right."

Write yours in four sentences, one per beat. The bank has a structure like this for every question:
https://ib-interviews.pages.dev/products/behavioral-question-bank/

Investment Banking Interviews

### 2.3 Last call, version A (only with a real deadline)

**Subject:** Behavioural bank launch price ends [[DEADLINE]]
**Preview:** After that it's [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

The behavioural question bank is [[LAUNCH_PRICE]] until [[DEADLINE]], then [[PRICE]].

If you only have an evening, do this: pick the five questions you'd least like to be asked, write a four-beat answer
for each, and say them out loud with a timer. That covers most of what a first round can throw at you on fit.

Everything's on the page:
https://ib-interviews.pages.dev/products/behavioral-question-bank/

Investment Banking Interviews

### 2.3 Last call, version B (no deadline)

**Subject:** The five fit questions you'd rather skip
**Preview:** Start there. It's where the bank helps most.

Hi {{ subscriber.first_name | default: "there" }},

A reminder that the behavioural question bank is out.

Here's the quickest way to use it if you've only got an evening. Pick the five questions you'd least like to be
asked. Write a four-beat answer for each. Then say them out loud with a timer. The weak spots show up fast when
you hear yourself.

It's [[PRICE]], and you can see the five parts and a sample on the page:
https://ib-interviews.pages.dev/products/behavioral-question-bank/

Investment Banking Interviews

---

## 3. LBO model template

Page: https://ib-interviews.pages.dev/products/lbo-model/
Segment note: leads well with people who came in through the three statements guide.
Before sending: check the tab names and the "blank and solved" line against the finished workbook (P4).

### 3.1 Announce (Wednesday)

**Subject:** An LBO you can rebuild from a blank sheet
**Preview:** The template, plus a walk-through for every tab.

Hi {{ subscriber.first_name | default: "there" }},

Modelling tests for private equity, and for some banking final rounds, often come down to one thing: can you build
a simple LBO from scratch, quickly, without breaking it?

The LBO model template is a clean, fully linked Excel workbook with a PDF walk-through. It has six tabs: assumptions
and the transaction summary, sources and uses, the operating model, the debt schedule, returns (IRR and multiple of
money), and sensitivity tables.

There's a solved version to check against and a blank one to practise on. The walk-through takes you through each
tab in the order you'd build it in a test.

It's [[PRICE]] on Payhip. You download the workbook and the PDF right after paying.

See every tab here:
https://ib-interviews.pages.dev/products/lbo-model/

Investment Banking Interviews

### 3.2 Value (Friday)

**Subject:** A paper LBO in five lines
**Preview:** Where the return actually comes from.

Hi {{ subscriber.first_name | default: "there" }},

Before anyone opens Excel, a lot of interviews ask for a paper LBO. Here's one with round numbers.

A sponsor buys a company with EBITDA of 100 at 10x, so the price is 1,000. It funds that with 600 of debt and 400 of
equity.

Over five years EBITDA grows to 130, and cash flow pays down 300 of the debt, leaving 300. The sponsor sells at the
same 10x: 1,300. Equity gets 1,300 - 300 = 1,000.

That's 1,000 back on 400 in, a 2.5x multiple of money, or an IRR of about 20%.

Now split the 600 gain. EBITDA growth added 30 x 10 = 300. Debt paydown added 300. The multiple didn't move, so it
added nothing.

The follow-up: "What if you sell at 11x?" Exit value is 1,430, equity gets 1,130, and the multiple of money rises to
about 2.8x, an IRR of about 23%. One turn of multiple added 130 of value, on top of the 600.

The template does this properly, year by year, with a full debt schedule:
https://ib-interviews.pages.dev/products/lbo-model/

Investment Banking Interviews

### 3.3 Last call, version A (only with a real deadline)

**Subject:** LBO template launch price ends [[DEADLINE]]
**Preview:** After that it's [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

The LBO model template is [[LAUNCH_PRICE]] until [[DEADLINE]]. After that it's [[PRICE]].

The way to use it before a modelling test: rebuild it once from the blank version with the walk-through open, then
once more without it, timing yourself. The second build is the one that tells you if you're ready.

Every tab is on the page:
https://ib-interviews.pages.dev/products/lbo-model/

Investment Banking Interviews

### 3.3 Last call, version B (no deadline)

**Subject:** Build it twice before your modelling test
**Preview:** The second build is the one that counts.

Hi {{ subscriber.first_name | default: "there" }},

A reminder that the LBO model template is out.

If you've got a modelling test coming, here's how we'd use it. Build the model once from the blank version, with
the walk-through open beside you. Then build it again without the walk-through, and time yourself. That second
build shows you what you really know.

It's [[PRICE]], and every tab is on the page:
https://ib-interviews.pages.dev/products/lbo-model/

Investment Banking Interviews

---

## 4. Resume and networking email pack

Page: https://ib-interviews.pages.dev/products/resume-networking-pack/
Region: the resume template is US format (site). Fine to send to the whole list, but the announce says so.

### 4.1 Announce (Wednesday)

**Subject:** A banking resume, and the emails that get replies
**Preview:** One template, plus the emails to send.

Hi {{ subscriber.first_name | default: "there" }},

You can't get to the technical questions without getting the interview first. That part is a resume and a lot of
short emails.

The resume and networking email pack has a one-page US-format resume template in Word, bullet formulas for turning
non-finance jobs into banking bullets, and [[COUNT]] email templates: the cold email to an analyst, the alumni
email, follow-ups, thank-you notes after calls and interviews, and how to ask for a referral without asking for a job.

They're templates with the gaps marked, so you fill in your own story. Nothing reads like a form letter once it's
done.

It's [[PRICE]] on Payhip, Word and PDF files you download right after paying.

See what's in the pack and a sample email:
https://ib-interviews.pages.dev/products/resume-networking-pack/

Investment Banking Interviews

### 4.2 Value (Friday)

**Subject:** Turning a café job into a banking bullet
**Preview:** One formula that works for almost any job.

Hi {{ subscriber.first_name | default: "there" }},

Plenty of people applying to banks have no finance experience yet. That's fine. What hurts is a bullet like this:

"Responsible for stock ordering and staff rota."

It says what the job was, not what you did. Try this formula instead: a verb, what you did, and a result with a
number in it.

"Cut weekly food waste from 12% to 7% of stock by moving orders to a two-day cycle."

Same job. Now there's a problem, an action and a result you can talk about for two minutes. And the numbers hold up:
going from 12% to 7% is about 42% less waste. If they ask, you can explain how you measured it.

One rule: only use numbers you can defend. An interviewer who asks "how did you measure that?" should get a real
answer.

The pack has formulas like this for other kinds of jobs, plus the resume template they go into:
https://ib-interviews.pages.dev/products/resume-networking-pack/

Investment Banking Interviews

### 4.3 Last call, version A (only with a real deadline)

**Subject:** Resume pack launch price ends [[DEADLINE]]
**Preview:** After that it's [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

The resume and networking email pack is [[LAUNCH_PRICE]] until [[DEADLINE]], then [[PRICE]].

If applications are open for you right now, the order we'd suggest is: resume first, then five cold emails this
week, then the follow-up a week later to anyone who didn't reply. The pack has a template for each step.

Here's the page:
https://ib-interviews.pages.dev/products/resume-networking-pack/

Investment Banking Interviews

### 4.3 Last call, version B (no deadline)

**Subject:** Five cold emails this week
**Preview:** A simple plan for networking season.

Hi {{ subscriber.first_name | default: "there" }},

A quick reminder that the resume and networking email pack is out.

If you're applying now, here's a plan for the week. Get the resume onto one page. Send five cold emails to analysts
or alumni. A week later, follow up once with anyone who didn't reply, and leave it there.

The pack has a template for each of those steps. It's [[PRICE]]:
https://ib-interviews.pages.dev/products/resume-networking-pack/

Investment Banking Interviews

---

## 5. Technicals crash course

Page: https://ib-interviews.pages.dev/products/technicals-crash-course/
Segment note: the "crash" Kit form signed people up for this course's launch, so they're the first audience.
Hold: only once the lessons are recorded. These emails describe video lessons.

### 5.1 Announce (Wednesday)

**Subject:** The technicals crash course is ready
**Preview:** Accounting to LBOs, built for the week before a first round.

Hi {{ subscriber.first_name | default: "there" }},

If you signed up to hear when the crash course was ready, this is that email.

It's [[COUNT]] video lessons with PDF notes, built for the week before a first round: the three statements,
enterprise value and equity value, comparables and precedents, the DCF, merger maths and LBO basics. You can watch
it in one sitting, then use the notes to review.

It's [[PRICE]] on Payhip, and you get access right after paying.

The lesson list is on the page:
https://ib-interviews.pages.dev/products/technicals-crash-course/

Investment Banking Interviews

### 5.2 Value (Friday)

**Subject:** Accretive or dilutive? Do it in your head
**Preview:** An all-stock deal with numbers you can check.

Hi {{ subscriber.first_name | default: "there" }},

This one comes up a lot in M&A questions. Here's how to answer it without a calculator.

"A buyer trades at 20x earnings and buys a target for 15x earnings, paying entirely in stock. Accretive or
dilutive?"

Accretive, before synergies and fees. Now prove it with numbers.

The buyer earns 200, has 100 shares at $40 each, so its earnings per share are $2.00 and its P/E is 20x. The target
earns 50, and the buyer pays 15x: 750. At $40 a share, that's 18.75 new shares.

After the deal: earnings of 250 over 118.75 shares is about $2.11 a share. That's up about 5%.

The follow-up: "What if it paid 25x?" Then the price is 1,250, the buyer issues 31.25 shares, and earnings per share
fall to about $1.90. That's dilutive.

The shortcut: in an all-stock deal, if the buyer's P/E is higher than the P/E it pays, the deal adds to earnings per
share. If it's lower, it takes away.

Lesson 5 of the crash course is merger maths, worked through on screen:
https://ib-interviews.pages.dev/products/technicals-crash-course/

Investment Banking Interviews

### 5.3 Last call, version A (only with a real deadline)

**Subject:** Crash course launch price ends [[DEADLINE]]
**Preview:** After that it's [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

The technicals crash course is [[LAUNCH_PRICE]] until [[DEADLINE]], then [[PRICE]].

If your first round is next week, watch it straight through once. Then spend a day per lesson with the notes,
answering the questions out loud before you check them.

The lesson list is here:
https://ib-interviews.pages.dev/products/technicals-crash-course/

Investment Banking Interviews

### 5.3 Last call, version B (no deadline)

**Subject:** If your first round is next week
**Preview:** One sitting, then one lesson a day.

Hi {{ subscriber.first_name | default: "there" }},

A reminder that the technicals crash course is out.

If your first round is a week away, here's how we'd use it. Watch it straight through once, in one sitting. Then
take one lesson a day with the notes, and answer every question out loud before you check it. Save the last day for
rest.

It's [[PRICE]]. The lesson list is on the page:
https://ib-interviews.pages.dev/products/technicals-crash-course/

Investment Banking Interviews

---

## 6. All-access bundle

Page: https://ib-interviews.pages.dev/products/all-access/
Hold: only once all five products are on sale. `[[SUM_OF_PRICES]]` and `[[BUNDLE_SAVING]]` are worked out by the check script from the final
prices, never estimated.

### 6.1 Announce (Wednesday)

**Subject:** Everything in the library, in one purchase
**Preview:** All five products for less than buying them separately.

Hi {{ subscriber.first_name | default: "there" }},

The library is complete, so there's now one bundle with all of it: the Technical Interview Playbook, the behavioural
question bank, the LBO model template, the resume and networking email pack, and the technicals crash course.

Bought one by one they come to [[SUM_OF_PRICES]]. The bundle is [[PRICE]], which is [[BUNDLE_SAVING]] less.

It covers the whole process, from the resume that gets you the interview to the final-round modelling test. If you
only need one piece, buy that piece instead. The bundle is for people starting from the beginning.

Everything's listed on the page:
https://ib-interviews.pages.dev/products/all-access/

Investment Banking Interviews

### 6.2 Value (Friday)

**Subject:** Which one do you actually need?
**Preview:** A quick guide by where you are in recruiting.

Hi {{ subscriber.first_name | default: "there" }},

Not everyone needs everything. Here's how we'd pick, by where you are:

- **Applying, no interviews yet:** the resume and networking email pack. Interviews come from the emails you send now.
- **First round in a few weeks:** the Technical Interview Playbook, plus the behavioural bank for the fit half.
- **First round in a few days:** the crash course. Watch it once, then review with the notes.
- **Private equity or a modelling test:** the LBO model template. Build it twice.
- **Starting from scratch with months to go:** that's when the bundle makes sense, because you'll use all five.

The bundle, and links to each product on its own:
https://ib-interviews.pages.dev/products/all-access/

Investment Banking Interviews

### 6.3 Last call, version A (only with a real deadline)

**Subject:** Bundle launch price ends [[DEADLINE]]
**Preview:** After that it's [[PRICE]].

Hi {{ subscriber.first_name | default: "there" }},

The all-access bundle is [[LAUNCH_PRICE]] until [[DEADLINE]], then [[PRICE]].

It's every product in the library: the Playbook, the behavioural bank, the LBO template, the resume pack and the
crash course. If you're early in recruiting and plan to use most of them, this is the cheapest way to get them.

Here's the page:
https://ib-interviews.pages.dev/products/all-access/

Investment Banking Interviews

### 6.3 Last call, version B (no deadline)

**Subject:** If you'll use most of the library
**Preview:** When the bundle is worth it, and when it isn't.

Hi {{ subscriber.first_name | default: "there" }},

A reminder that the all-access bundle is out.

It only makes sense if you'll use most of it. If you're months away from interviews, that's probably you: resume
and emails now, technicals next, modelling last. If your interview is next week, you'd be better off with just the
crash course.

It's [[PRICE]] for all five, and the page links to each one too:
https://ib-interviews.pages.dev/products/all-access/

Investment Banking Interviews
