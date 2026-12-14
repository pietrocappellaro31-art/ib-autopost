# G6: how the page makes money, and how much (Growth research, 13 Dec 2026)

A model, not a forecast. Measured inputs come from our own files; every outside figure comes from a page opened in this
run (`money-sources.csv`); everything else is an assumption, named A1 to A12 and set low, base and high. Every number
below is printed by `money_model.py` (output `money-numbers.txt`, month by month in `money-table.csv`), and the script
fails if this file quotes a number it did not print. Nothing was put on sale, priced on the site or sent.

## The answer in five lines

1. **At today's reach, products cannot carry the page yet.** About 2,864 reach a day (summed across the day's posts) becomes, in
   the base case, 5.5 email sign-ups a month, a list of 59 by Dec 2027 and **$80.17 net in 2027** ($6.68 a month). Low: $6.02.
   High (reach up 5% a month, twice the clicks, the median sign-up rate): $450.50.
2. **The list is the whole game, and its inlet is tiny.** One launch at $39 earns about $320.41 net per 1,000
   subscribers. $500 net from one launch needs about 1,560 subscribers; we would have 59.
3. **The lever is site visits per 1,000 accounts reached, not price.** Revenue rises in a straight line with it. A
   1,000-subscriber list by Dec 2027 needs 16.9 visits per 1,000 reached at today's reach, against a base assumption of
   1.0. Any source of 100 sign-ups a month (search pages, Shorts, a comment-keyword DM) is worth $1,459.82 more in 2027.
4. **Price still matters per sale:** $39 instead of $24 for the Playbook lifts net per launch by 63.4%. Recommended
   ladder below: $15 to $69 singles, a $99 bundle, a launch price with a real end date, a 30-day money-back guarantee.
5. **Platform money is out of reach in 2027:** Instagram subscriptions need 10,000 followers (base case: 3,153 by Dec
   2027); the YouTube Partner Program needs 1,000 subscribers (we had 3 on 17 Nov) and 10M Shorts views in 90 days,
   about 111,111 a day, 38.8 times our Instagram reach a day.

So the first money job is not a product; it is **the funnel from Reel to email**, measured, then made 10 to 20 times
wider. Products are nearly ready (the Playbook is 285 of 605 questions) and cost nothing to list on Payhip's free plan,
so they should launch on schedule anyway: each launch teaches the real conversion rate, which replaces A5.

## What the model rests on

**Measured (our files).** Reach of Reels and carousels by posting day, 5 to 11 Dec (every post at least 24 hours old):
2,793, 3,808, 3,472, 3,495, 2,660, 1,800, 2,020; mean 2,864 a day, 87,173 a month. Lifetime reach of a day's posts, summed
(the same account can count twice), stands in for that day's reach: an approximation. Followers 491 (11 Dec), 494 (12 Dec), 506 (13 Dec): 1.49 and 3.58
follows per 1,000 reached on the two days we can measure. YouTube: 3 subscribers in the last Studio reading. Recruiting
season (G3 calendar, 42 dated opening and closing dates): Aug to Nov 28, Dec to Mar 11, Apr to Jul 3.

**Sourced (opened 13 Dec).**
- [Payhip](https://help.payhip.com/article/102-what-are-the-fees): Free plan 5% a sale; Plus $29 a month and 2%; Pro $99
  a month and 0%; card fees on top. Plus pays for itself only above $966.67 of sales a month.
- [Stripe](https://stripe.com/us/payments/pricing): 2.9% + $0.30 a domestic card, +1.5% international, +1% conversion.
- [Kit free plan](https://intercom.help/convertkit/en/articles/16627071-the-kit-free-plan): free under 10,000
  subscribers, sells digital products, no sequences or automations (article of 23 Sep 2026).
- [Unbounce 2024](https://unbounce.com/conversion-benchmark-report/education-conversion-rate/): median landing page
  conversion 8.4% in education, 6.6% across industries.
- [MailerLite conversion](https://www.mailerlite.com/blog/email-marketing-conversion-rate) (Apr 2026, e-commerce
  campaigns): 0.32% of a campaign's recipients buy on average; 0.56% for emails with 2 to 5 links; 3.28% on lists of 1
  to 500 (small lists convert better, so our base is cautious for a small list).
- [MailerLite benchmarks](https://www.mailerlite.com/blog/email-marketing-benchmarks) (online courses, Dec 2024 to Nov
  2025): open 43.10%, click 1.39%, unsubscribe 0.23% per email.
- [YouTube Partner Programme](https://support.google.com/youtube/answer/72851?hl=en-gb): 1,000 subscribers plus 4,000
  watch hours in 12 months or 10M valid Shorts views in 90 days.
- [Buffer on Instagram subscriptions](https://buffer.com/resources/instagram-subscriptions/) (Aug 2023, check in the
  app): 10,000 followers, 18+, eligible country.
- Price anchors: [Wall Street Prep Red Book](https://www.wallstreetprep.com/self-study-programs/the-red-book/) $99 for
  1,000 questions, no guarantee on the page; [BIWS](https://breakingintowallstreet.com/interview-guide-sign-up-options/)
  guide $197, with networking $244, Platinum $497 a year, 90-day unconditional money-back. G2 (`niche.md`) has the
  wider ladder.

**Assumed (replace each with a measurement as soon as one exists).**

| | Assumption | Low | Base | High | How to measure it |
|---|---|---|---|---|---|
| A1 | Instagram reach vs 5 to 11 Dec | 75% | 100% | 100% | performance.json |
| A2 | Reach growth a month | 0% | 0% | 5% | performance.json |
| A3 | Site visits per 1,000 reached (bio, Story links) | 0.5 | 1.0 | 2.0 | UTM visits on /go/ pages (G5 fix) |
| A4 | Sign-up rate on the /go/ pages | 4.20% (half the median) | 6.30% (three quarters) | 8.40% (median) | Kit sign-ups / visits |
| A5 | Share of the list buying a new product in a launch (3 emails) | 0.32% (one email's average) | 0.96% (3 x 0.32%) | 1.68% (3 x 0.56%) | Payhip sales / list, first launch |
| A6 | Share of the list buying between launches, a month | 0.0% | 0.1% | 0.2% | Payhip |
| A7 | Refunds under a 30-day guarantee | 10% | 5% | 5% | Payhip |
| A8 | International cards (+1.5%) | 60% | 50% | 50% | Stripe |
| A9 | List loss: 0.23% a send x 8.67 sends a month | 1.99% a month | same | same | Kit |
| A10 | A repeat offer (bundle, Playbook relaunch) converts at | 0.5 of A5 | same | same | Payhip |
| A11 | Instagram list on 1 Jan 2027 | 0 | 0 | 0 | Kit subscriber count (not in the repo) |
| A12 | Follows per 1,000 reached; followers start at 506 | 1.49 | 2.53 | 3.58 | followers_by_day_et |

Not in the model, on purpose: search traffic to the question pages and the free guides, YouTube Short descriptions,
affiliate income (no programme terms were opened), sponsorships, coaching. They are upside, and the "100 sign-ups a
month" line shows what any of them is worth.

## Results, Jan to Dec 2027

| Scenario | Reach in the year | Site visits | Sign-ups | List at year end | Buyers | Net | Followers, Dec |
|---|---|---|---|---|---|---|---|
| Low | 784,557 | 392 | 16.5 | 15 | 0.14 | $6.02 | 1,671 |
| Base | 1,046,076 | 1,046 | 65.9 | 59 | 1.77 | $80.17 | 3,153 |
| High | 1,387,544 | 2,775 | 233.1 | 212 | 9.80 | $450.50 | 5,467 |

Buyers are expected values (0.14 means roughly one sale in seven years of this). The best month in every scenario is
October (the crash course, if it exists, in application season): base $25.99, high $149.55.

![List size by scenario](charts/g6-list-by-scenario.png)

**What a list is worth** (base: 0.96% buy a new product, 50% international cards, 5% refunds): one launch earns $196.07
net per 1,000 subscribers at $24, $320.41 at $39, $817.79 at $99. $500 net from one $39 launch needs 1,560 subscribers;
$1,000 needs 3,121. Adding 100 sign-ups a month from January, from any source, takes the base year from $80.17 to
$1,539.99 and the December list to 1,136.

**Sensitivity** (everything base except the two inputs; 2027 net, then December list):

| Visits per 1,000 reached | 0.5 | 1 | 2 | 5 | 10 | 20 |
|---|---|---|---|---|---|---|
| Sign-up 4.20% | $27 / 20 | $53 / 39 | $107 / 79 | $267 / 197 | $534 / 394 | $1,069 / 788 |
| Sign-up 6.30% | $40 / 30 | $80 / 59 | $160 / 118 | $401 / 296 | $802 / 591 | $1,603 / 1,183 |
| Sign-up 8.40% | $53 / 39 | $107 / 79 | $214 / 158 | $534 / 394 | $1,069 / 788 | $2,138 / 1,577 |

Reaching Kit's 10,000 free limit by Dec 2027 would take 169.1 visits per 1,000 reached at today's reach: the list
outgrows the free plan only if reach itself grows many times over.

![Net revenue by site visits per 1,000 reached](charts/g6-net-by-visits.png)

## Price points (recommendation; the site shows placeholders that add up to $143)

| Product | Site today | Recommended | Why |
|---|---|---|---|
| Technical Interview Playbook (605 questions) | $24 | **$39**, launch price $29 to a dated end | $0.064 a question against the Red Book's $0.099; 39% of its price for 60.5% of its question count; 19.8% of the BIWS guide |
| Behavioral question bank | $19 | **$24** | below the Playbook; fit questions are the most supplied free content (G2) |
| LBO model template | $29 | **$39** | a working model with a solved version is the item most tied to a final round |
| Resume and networking pack | $12 | **$15** | the entry product; keeps 84.4% after fees and refunds |
| Technicals crash course | $59 | **$69**, only once recorded | video is the top of our ladder; P7 is scripts only |
| All-access bundle | "price at launch" | **$99** | the five singles add up to $186 (46.8% off); without the course $117 (15.4% off); 19.9% of BIWS Platinum |

Reasoning: we sell without credentials (the page never presents Pietro as a banker), so the price sits well under the
credentialed sellers but no longer at the floor: G2's sample of 12 products had nothing under $39, and the Red Book is $99. Fees and
refunds take 14.0% to 16.2% of a sale on Payhip's free plan (net $33.38 of $39, $85.19 of $99), and the free plan stays
right until sales pass $966.67 a month. Offer a **30-day money-back guarantee** (BIWS offers 90 days; the
cost is in A7). **Launch prices only with a real end date**, as the email calendar already requires; no invented
scarcity. Price elasticity is unknown: the Feb launch at $29 and the Sep relaunch at $39 are the first test.

## Bundles

- **All-access, $99**, from the first bundle offer in June (four products) and again in November (five if the course
  exists). Shown beside the singles so the arithmetic is visible; no inflated "value" figures, only the real sum.
- **Later, a "first round" pair** (Playbook and behavioral bank) only if the June data shows people buying both.
- Not now: subscriptions or a membership. Kit's free plan can sell them, but a list of tens cannot carry one.

## The 12-month plan (each launch needs Pietro's yes, its price and its Payhip page first)

| Month 2027 | Season: dated windows in G3 (Jul to Dec from the 2026 cycle) | Offer | List work (the real priority) |
|---|---|---|---|
| Jan | 4 dated windows (GS 2028 SA opens 1 Jan) | none | Read the Kit count (A11). Fix the UTM pass-through (G5) and count /go/ visits for 4 weeks (A3, A4). Every Reel and Story points at one free guide. |
| Feb | 3 | Playbook at $29 to a dated end (window A, 3 Feb) | Measure A5 on the first launch. Decide on the parked comment-keyword DM (todo.md, ManyChat). |
| Mar | 1 | Behavioral bank $24 (window B, last call 3 Mar) | Re-run this model with measured A3 to A5. |
| Apr | 0 | LBO template $39 | Shorts descriptions link to the free guides; count them in Kit. |
| May | 0 | none (exams) | Question pages: track sign-ups from search. |
| Jun | 0 | All-access $99, first offer | Mid-year review: net and list against this table. |
| Jul | 3 | none | Prepare the season: Deadlines highlight, calendar page refresh (G7). |
| Aug | 6 | Resume and networking pack $15 | Applications open: lead with the calendar and the free guides. |
| Sep | 7 | Playbook relaunch at $39 | Price test read: $29 vs $39 buyers per 1,000. |
| Oct | 7 | Crash course $69, only if recorded | Peak season. |
| Nov | 8 | All-access $99, season offer | Peak season. |
| Dec | 3 | none | Year review; reset A1 to A12 from a year of data. |

Never two launches closer than two weeks (email calendar rule), and the Sunday brief never carries a sales line. If a
product is not finished, its window becomes a lesson week and the plan shifts by a month.

## Decisions for Pietro

1. **Accept that 2027's first money goal is sign-ups, not sales**: the target is 100 a month from any source, worth
   about $1,459.82 more in the year than the base case.
2. **The recommended prices** ($39, $24, $39, $15, $69, bundle $99), the $29 launch price with a dated end, and the
   30-day guarantee.
3. **The parked comment-keyword DM funnel** (ManyChat and Payhip, todo.md since 3 Dec): it is the one tool aimed at A3,
   the input the money most depends on.
4. **Stay on Payhip Free and Kit Free** until sales pass $966.67 a month or the list nears 10,000.

## Limits of this model

Two days of follower data, one week of reach, and no subscriber or click data at all: A3 to A6 are guesses bounded by
outside benchmarks from e-commerce and landing pages, not from our niche. The model is meant to be re-run: change the
assumption values at the top of `money_model.py` (or the measured files) and run it again.
