# Weekly brief, issue 2 (week of 14 December 2026): FRAME, stories to fill from Sat 19 Dec

Status: FRAME for the run that fills it. Not ready to send, not sent, no Kit broadcast created or scheduled.
Drafted 13 Dec 2026 (01:11 ET run of "Newsletter studio", backlog item N3).

Why a frame and not the issue: this run started on Sunday 13 Dec, before the week it covers. The brief only reports
what has happened, from sources opened in the run that writes it, so the five stories can't be written yet. What
this run could do properly is done below: the week's scheduled events with dates checked on the official calendars,
the evergreen "you could be asked" answers for each (no news facts in them, worked numbers checked by
`docs/email/checks/2026-12-13-weekly-brief-02.py`), the intro, the close and the one ask. The fill run adds "What
happened" and "Why it matters" from sources it opens itself, then deletes the notes in square brackets.

- Send as: a Kit broadcast from "Investment Banking Interviews", Sun 20 Dec 09:00 ET (email-calendar.md, week 2),
  once Pietro approves.
- Call to action (one): forward the email to a friend with a first round coming up. Same as issue 1.
- Checks so far: `checks/2026-12-13-weekly-brief-02.py` PASS (dates, weekdays, the three worked examples);
  ig-human `detect.py` on the pre-written text 77.8 PASS (voice 61.5); 0 em dashes. Re-run both after the fill.
- Earliest fill: Sat 19 Dec, once Friday's news is out (the BoJ decision lands in Asian hours on Fri 18 Dec).

## The week, as scheduled (dates opened and checked 13 Dec 2026)

| Day | Event | Source |
|---|---|---|
| Tue 15 Dec, 08:30 ET | US producer price index (PPI) for November | [BLS December schedule](https://www.bls.gov/schedule/2026/12_sched_list.htm) |
| Wed 16 and Thu 17 Dec | ECB Governing Council monetary policy meeting; decision and press conference Thu 17 Dec | [ECB meeting calendar](https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html) |
| Thu 17 Dec | Bank of England MPC summary and minutes | [BoE 2026 MPC dates](https://www.bankofengland.co.uk/news/2024/december/mpc-dates-for-2026) |
| Thu 17 and Fri 18 Dec | Bank of Japan monetary policy meeting; decision on Fri 18 Dec | [BoJ meeting schedule](https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm) |
| All week | US IPOs: none scheduled as of 13 Dec | [Renaissance Capital IPO calendar](https://www.renaissancecapital.com/ipo-center/calendar) |

Not that week: November CPI came out Thu 10 Dec and the November jobs report Fri 4 Dec (same BLS page), so neither
belongs in issue 2. If the fill run finds CPI was in issue 1's week, it stays out of this one.

## Rules for the fill run

1. Open every source in that run. Prefer the central banks' own statements, BLS, company press releases, then
   Reuters, AP, CNBC or the trade press. Summarise in our own words, link under each story.
2. Five stories: PPI, Europe (ECB and BoE in one story), Japan, and the two biggest announced deals of 14 to 18 Dec
   that a student could be asked about (any sector; one should be a private equity deal if there is one). If a
   central bank decision is a non-event (held, as expected, nothing new said), drop it and take a third deal.
3. Every figure in "What happened" goes into the check script with the source value. No forecasts of our own.
4. Same exclusions as issue 1: nothing about Anthropic, and say "Not investment advice" in the footer.
5. Pick one subject line from the options at the bottom, or write a better one from the week's biggest story. Keep
   the preview line.
6. Run ig-human `detect.py` on the finished email and the /news/ block; both must PASS; 0 em dashes.
7. Then build the /news/ block (same five-field format as issue 1's) in this file, under the email.

---

## The email

**Subject:** [pick at fill time; options at the bottom]
**Preview:** Five stories from 14 to 18 December, each with the question you could get.

Hi {{ subscriber.first_name | default: "there" }},

[One or two sentences on the week, written once the stories are in. Example shape, not to keep: "Three central
banks met in two days, and X paid $Ybn for Z."] Here are five stories from 14 to 18 December, each with the question
it could turn into in an interview.

### 1. US producer prices for November (Tue 15 Dec)

**What happened:** [Headline PPI change on the year and on the month for final demand, and the figure without food
and energy, from the BLS release. One line on what drove it.]

**Why it matters:** PPI tracks what businesses get paid for their output, so it can show cost pressure before it
reaches shoppers. When input costs climb faster than a company can raise its own prices, its margins get squeezed, and that's
what analysts ask about on the next earnings call.

**You could be asked:** "Producer prices rise faster than consumer prices. What happens to a company's margins?"
If costs go up faster than selling prices, gross margin falls. With made-up numbers: revenue of 100 and cost of goods
of 60 gives a 40% gross margin. Costs rise 4% to 62.4, but the company can only lift prices 2%, so revenue is 102.
Gross profit drops from 40 to 39.6, and the margin slips to about 38.8%. Then say who's got the pricing power to
dodge it: a business with a strong brand or few competitors passes costs on, a commodity seller usually can't.

*Source:* [BLS PPI release, link at fill time]

### 2. The ECB and the Bank of England decide on the same day (Thu 17 Dec)

**What happened:** [Both decisions: the new rate or the hold, the vote split for the BoE, and one line each on what
they said about inflation.]

**Why it matters:** The gap between interest rates in two places moves the exchange rate, and that changes what
you'd pay in a cross-border deal.

**You could be asked:** "Why does the gap between US and European interest rates matter to an M&A banker?"
Money tends to go where it earns more, so when US rates rise relative to European ones, the dollar tends to
strengthen against the euro, all else equal. That's good news for a US buyer, because European targets get cheaper. With a made-up
price of €1bn: at $1.10 per euro the buyer pays $1.10bn, at $1.05 it pays $1.05bn, about 4.5% less for the same
company. It works the other way too, which is why buyers often hedge the currency between signing and closing.

*Sources:* [ECB press release, BoE Monetary Policy Summary, links at fill time]

### 3. The Bank of Japan decides (Fri 18 Dec)

**What happened:** [The decision and the new policy rate, plus one line on what the bank said about wages and
prices.]

**Why it matters:** Japanese rates have sat far below US rates for years, so investors have long borrowed in yen to
buy higher-yielding assets elsewhere. When the BoJ moves, some of those positions get unwound, far from Japan.

**You could be asked:** "What's a carry trade, and why do Bank of Japan decisions move other markets?"
You borrow in a currency with low rates and invest in one with higher rates, and keep the difference. With made-up
numbers: borrow yen at 0.5%, invest in dollars at 4.5%, and you earn about 4 points a year. But if the yen rises 5%
against the dollar over that year, your dollars buy back fewer yen and you end up about 1% down. So when Japanese rates
go up, or the yen jumps, a lot of people close the same trade at once, and they're all selling what they bought with borrowed yen.

*Source:* [BoJ statement, link at fill time]

### 4. [Deal 1: buyer, target, price, in one line]

**What happened:** [Who's buying what, for how much, cash or stock, the multiple if the release gives one, who
advised, when it should close.]

**Why it matters:** [Why the buyer wants it, in one or two sentences.]

**You could be asked:** [Pick the one that fits the deal, then tie it to the numbers in the release:
private equity buyer: "What drives returns in an LBO?" (EBITDA growth, multiple expansion, debt paydown);
all-stock deal: "Is it accretive or dilutive?" (compare the P/E ratios, as in the crash course sample);
big premium: "How would you judge whether the premium is fair?" (premiums in precedent deals, plus the synergies
the buyer can actually bank);
spin-off or carve-out: "Why would a company sell a division that makes money?"]

*Source:* [company release, link at fill time]

### 5. [Deal 2, or a third deal if a central bank story was a non-event]

[Same three parts.]

Pick one of these and practise saying it out loud in under a minute. Interviewers often ask what you've been
reading, and the second time you tell a story is always easier than the first.

Know someone with a first round in January? Forward them this email.

Investment Banking Interviews

Not investment advice. We're independent and not connected to any company named here.

---

Subject options (pick at fill time, or write a better one from the week):

- Three central banks in two days. Here's the question they put in your interview
- [Buyer] paid $[X]bn for [target]. Would you call it a good price?
- What a yen move has to do with your first round

## Website: /news/

[Fill run: five entries in issue 1's five-field format (title, what happened, why it matters, question, source
URL), written after the email.]
