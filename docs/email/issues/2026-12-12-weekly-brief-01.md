# Weekly brief, issue 1 (week of 7 December 2026)

Status: DRAFT for Pietro's review. Not sent, no Kit broadcast created or scheduled.
Drafted 12 Dec 2026 by the "Newsletter studio" scheduled task (backlog item N1).

- Send as: a Kit broadcast from "Investment Banking Interviews", any day from Sun 13 Dec once Pietro approves.
- Call to action (one): forward the email to a friend with a first round coming up.
- Sources: every story was opened in this run on 12 Dec 2026 and is linked under it. Summaries are in our own words.
- Numbers: `docs/email/checks/2026-12-12-weekly-brief-01.py` asserts every figure against the source value or
  recomputes it ("all checks pass"). The DCF figures in story 1 are made-up illustration and say so.
  The $680m in story 2 is our arithmetic from Verizon's numbers and says so.
- Voice check (ig-human `detect.py`): email 75.0 PASS, website block 75.9 PASS. 0 em dashes, 0 stock terms.
- Left out on purpose: the Nasdaq-100 reshuffle announced 11 Dec (the headline addition is Anthropic, the company that
  makes the AI used to draft this, so we skip it to keep the brief clean of any conflict), and IPOs: [Renaissance Capital](https://www.renaissancecapital.com/IPO-Center/News)
  reported no US IPOs priced that week.

---

## The email

**Subject:** The Fed hiked. Here's the question it puts in your interview
**Preview:** Five stories from 7 to 11 December, each with the question you could get.

Hi {{ subscriber.first_name | default: "there" }},

Two central banks raised rates on the same day this week, and three companies paid real money for things they think will grow. Here are five stories from 7 to 11 December, each with the question it could turn into in an interview.

### 1. The Fed raised rates again

**What happened:** On 9 December the Fed's rate committee voted 12 to 0 to lift its target range by a quarter point, from 3.75% to 4% up to 4% to 4.25%. That's the second hike of 2026, after September. The committee's median projection has the rate at 4.6% by the end of 2027, so two more quarter-point hikes are pencilled in. The reason is inflation. The PCE price index, the Fed's preferred measure, was up 3.8% on a year earlier in October, almost double the 2% goal.

**Why it matters:** Rates feed straight into the cost of debt and the discount rate. Higher rates make leveraged buyouts more expensive to finance and push valuations down, all else equal.

**You could be asked:** "Rates go up 25 basis points. What happens to a DCF?"
The risk-free rate rises, so the cost of equity rises through CAPM, and new debt costs more too. WACC goes up, and the present value of every cash flow falls. The terminal value takes the biggest hit. With made-up numbers: final-year cash flow of 100, growth of 2%, WACC of 8% gives a terminal value of 1,700. Move WACC to 8.25% and it's 1,632, about 4% lower.

*Sources:* [Fed statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm), [Fed projections](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm), [BEA inflation release](https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026)

### 2. Verizon agreed to spend about $8bn on fiber and spectrum

**What happened:** On 7 December Verizon said it will buy Fidium, a fiber broadband business owned for the last five years by Searchlight Capital and British Columbia Investment Management Corporation (BCI), for about $6.5bn. Separately it's paying $1.5bn for mid-band wireless spectrum from Array Digital Infrastructure. Verizon puts the Fidium price at roughly 9.5 times estimated 2027 EBITDA, after synergies and tax benefits. The Fidium deal is expected to close in early 2028.

**Why it matters:** Telecom companies want to sell home broadband and mobile to the same customer, and fiber is the expensive part to build. It's also a private equity exit: financial owners selling to a strategic buyer, which can usually pay more than another fund because it has synergies to count.

**You could be asked:** "Why would a buyer quote the multiple after synergies?"
Because it's the price of the cash flows the buyer expects to own, not the ones the target earns alone. Our own arithmetic: $6.5bn at 9.5 times implies roughly $680m of adjusted EBITDA. On Fidium's standalone EBITDA, which is lower, the multiple would be higher. A good follow-up from you: which synergies are real costs that go away, and which are hoped-for revenue?

*Source:* [Verizon release](https://www.verizon.com/about/news/verizon-acquires-fidium-array-digital-infrastructure-spectrum)

### 3. The New York Times is buying Letterboxd for $330m in cash

**What happened:** The Times agreed on 7 December to buy Letterboxd, the film diary and review app, from the Canadian holding company Tiny for $330m in cash. Letterboxd has more than 35 million members, more than half of them under 35, against about 3 million in January 2021. The Times' CEO called it already profitable. It's the paper's largest acquisition since The Athletic, which it bought for $550m in 2022. Closing is expected in the first quarter of 2027.

**Why it matters:** The Times sells a bundle (news, games, cooking, sports, product reviews) and keeps buying things people open every day. Letterboxd brings a young audience that's grown about twelve times in five years.

**You could be asked:** "Why pay in cash instead of stock?"
The seller gets certainty, the buyer's existing shareholders aren't diluted, and for a deal this size relative to the buyer, cash on hand covers it. Stock makes more sense when the deal is big compared with the buyer, or when the buyer thinks its own shares are richly valued.

*Source:* [TechCrunch](https://techcrunch.com/2026/12/07/the-new-york-times-is-acquiring-letterboxd-for-330m/)

### 4. Bristol Myers Squibb paid $1.8bn upfront for Halia Therapeutics

**What happened:** On 10 December Bristol agreed to buy Halia for $1.8bn in cash, plus further payments it didn't put a number on, including one tied to a sales milestone. Halia's lead drug, ofirnoflast, targets lower-risk myelodysplastic syndromes, a group of bone marrow disorders. It's in mid-stage trials. Bristol needs new products: patents are running out on Eliquis, a blood thinner that brought in more than $14bn last year.

**Why it matters:** Big pharma buys growth when its best sellers face generic competition. That's the pattern behind a lot of healthcare M&A.

**You could be asked:** "Why do biotech deals use milestone payments?"
The drug either works or it doesn't, and buyer and seller rarely agree on the odds. An upfront payment plus milestones splits the difference: the seller gets paid more if the drug succeeds, and the buyer doesn't overpay if it fails. In an interview you might hear the term contingent value right, or CVR, for the public-company version.

*Source:* [BioPharma Dive](https://www.biopharmadive.com/news/bristol-myers-halia-deal-acquire-myelodysplastic-syndromes-drug/)

### 5. The Bank of Canada raised rates too

**What happened:** Also on 9 December, the Bank of Canada lifted its policy rate by a quarter point to 2.75%. Consumer prices were up 3.1% on the year in October, but only 2.2% leaving out gasoline. The bank said the economy has held up and cost pressures are still high. Its next decision is on 27 January 2027.

**Why it matters:** When two big central banks tighten on the same day, it tells you inflation isn't a one-country story this year. It also affects cross-border deals, since the gap between US and Canadian rates can move the exchange rate.

**You could be asked:** "Inflation is 3.1%, but 2.2% without gasoline. Which number should a central bank care about?"
Both, for different reasons. The narrower measure shows the underlying trend, because energy prices swing a lot and often reverse. The headline number is what people actually pay, and if it stays high it can push up wage demands and expectations. A clean answer names both and says which risk you'd weigh more right now.

*Source:* [Bank of Canada](https://www.bankofcanada.ca/2026/12/fad-press-release-2026-12-09/)

Pick one of these and practise saying it out loud in under a minute. "Tell me about something in the news" comes up in most first rounds, and a story you've already said once is much easier the second time.

Know someone with a first round in January? Forward them this email.

Investment Banking Interviews

Not investment advice. We're independent and not connected to any company named here.

---

## Website: /news/ (replaces NEWS_SAMPLE in site/content.py)

Not applied: this task only writes in docs/email/. To publish, Pietro (or a site run) pastes the list below over
`NEWS_SAMPLE` and makes three small changes in `site/gen.py`:

1. Loop over five fields: `for i, (t, a, b, c, url) in enumerate(NEWS)` and add
   `<p class="fine"><a href="{E(url)}" rel="nofollow noopener">Source</a></p>` to each panel.
2. Drop the word "Sample" from the kicker (`{i + 1} · Sample` becomes `{i + 1}`).
3. Change the lead to: "Five stories from the week of 7 December 2026, each with the question an interviewer could
   ask about it. Every story links to its source."

```python
NEWS = [
    ("The Fed raised rates to 4% to 4.25%.",
     "On 9 December the Fed's rate committee voted 12 to 0 for a quarter-point hike, its second of 2026. Its median projection points to two more in 2027. October PCE inflation was 3.8%, against a 2% goal.",
     "Rates set the cost of debt and the discount rate. That's why they move valuations and what it costs to finance a buyout, and you'll be expected to connect the two.",
     "Rates go up 25 basis points. What happens to a DCF?",
     "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm"),
    ("Verizon agreed to buy Fidium for about $6.5bn.",
     "Verizon is buying the fiber broadband business from Searchlight Capital and BCI at roughly 9.5 times estimated 2027 EBITDA, after synergies and tax benefits. It's also paying $1.5bn for wireless spectrum from Array Digital Infrastructure.",
     "Telecoms want to sell you broadband and mobile in one bill. It's also a sponsor exit to a strategic buyer, which you can use when they ask how private equity funds sell.",
     "Why would a buyer quote the multiple after synergies?",
     "https://www.verizon.com/about/news/verizon-acquires-fidium-array-digital-infrastructure-spectrum"),
    ("The New York Times is buying Letterboxd for $330m in cash.",
     "The film app has more than 35 million members, more than half of them under 35. It's the Times' biggest purchase since The Athletic in 2022.",
     "A news company is paying for a young audience with a daily habit, to add to the bundle it already sells. If you're asked about a media deal, this one's easy to explain.",
     "Why pay in cash instead of stock?",
     "https://techcrunch.com/2026/12/07/the-new-york-times-is-acquiring-letterboxd-for-330m/"),
    ("Bristol Myers Squibb is buying Halia Therapeutics for $1.8bn upfront.",
     "Halia's lead drug targets lower-risk myelodysplastic syndromes, a group of bone marrow disorders. Bristol will pay more later if milestones are hit, including one tied to sales.",
     "Patents on Eliquis, Bristol's biggest seller, are running out. Big drugmakers buy pipelines when that happens, and healthcare groups will expect you to know why.",
     "Why do biotech deals use milestone payments?",
     "https://www.biopharmadive.com/news/bristol-myers-halia-deal-acquire-myelodysplastic-syndromes-drug/"),
    ("The Bank of Canada raised its rate to 2.75%.",
     "It moved by a quarter point on the same day as the Fed. October inflation in Canada was 3.1%, or 2.2% if you leave out gasoline.",
     "Two central banks tightening at once tells you inflation isn't one country's problem this year. It matters for cross-border deals too.",
     "Inflation is 3.1%, but 2.2% without gasoline. Which number should a central bank care about?",
     "https://www.bankofcanada.ca/2026/12/fad-press-release-2026-12-09/"),
]
```
