# Same shops, same rent: EBITDA $120M under one rulebook, $100M under the other. Why?

- Slug for the daily run: sb-lease-ebitda
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting and valuation, leases and EBITDA (IFRS 16 vs US GAAP operating leases)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 116 spoken words in 7 lines, about 45 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: deal room (two identical shop fronts on a split board, one flagged IFRS, one US GAAP)

## Hook (frame 0)

Spoken: "Same shops, same rent, but one shows twenty million more EBITDA. Can you say why?"

On screen: `Same rent` / `EBITDA: $120M vs $100M` / `Why?`

Why this hook: two amounts for one business and a "why", the shape of #2 ("EBITDA is $50M. Net income is $60M. How?",
1,420 reach, 16.3 s average watch) and #6 (1,410 reach). 15 words; "but" and "you" lift it on hookscore (73.0 STRONG
against 41.2 for the first draft with no stake word). New to the page: no Reel has touched leases.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Same shops, same rent, but one shows twenty million more EBITDA. Can you say why? | Same rent / EBITDA: $120M vs $100M / Why? | Two identical coffee shops side by side; a landlord collects the same $20M rent bag from each; above them two boards flip to $120M and $100M |
| 2 | The easy answer: somebody's fiddling the numbers. Nobody is. It's the rulebook. | Fiddling? (struck) / The rulebook | A magnifying glass sweeps both shops' books, finds nothing; FIDDLING stamped and struck; two thick rulebooks drop onto the counter: IFRS and US GAAP |
| 3 | Both earn a hundred and twenty million before rent, and both pay twenty million of rent a year. | Before rent: $120M / Rent: $20M a year | Each till rings up $120M; the landlord's $20M bag leaves each shop |
| 4 | Under US rules, rent is an operating cost. A hundred and twenty, minus twenty: EBITDA, a hundred. | US GAAP: 120 - 20 = $100M | The right shop's board: the rent bag lands above the EBITDA line; 120 minus 20 inked, $100M written |
| 5 | Under IFRS, that same rent is split into depreciation of the lease, and interest. | IFRS 16: rent becomes depreciation + interest | The left shop's rent bag splits in two (a DEPRECIATION tag and an INTEREST tag) and both slide down below a line marked EBITDA |
| 6 | EBITDA comes before both. So the rent never touches it. EBITDA, a hundred and twenty. | IFRS: EBITDA $120M | The left board stays at $120M, circled (the payoff); the two tags sit below the line |
| 7 | Your turn: both are worth one billion. Which looks cheaper on EV to EBITDA? Comment below, and follow for a new interview question every day. | Both EV $1B / Cheaper? | Both shops get a $1B price tag; a question mark swings between them; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: $1,000M / $120M = 8.3x (IFRS) against $1,000M / $100M = 10.0x (US GAAP). The IFRS shop only looks cheaper:
  its EBITDA leaves the rent out. To compare, add its lease liability to its EV, or use EBITDA after rent for both.
- Bonus comment: the IFRS shop's lease liability is $150M. Add it to EV: $1,150M / $120M = 9.6x. Closer to 10x, and
  the like-for-like way to compare.

## Caption

```text
Superday in 40s #N: Same shops, same rent, but one shows $20M more EBITDA. Can you say why?

Nobody's fiddling the numbers. It's the rulebook.

Both shops earn $120M before rent and pay $20M of rent a year.

US GAAP (an operating lease): rent is one straight-line operating cost. $120M - $20M = $100M of EBITDA.

IFRS 16: the same cost shows up as depreciation of the lease and interest instead. EBITDA sits above both, so it stays at $120M. (Over the lease's life those two add up to the rent. Year by year they differ a little.)

Same business. Different number.

Our example is two invented shops, but the trap is real: if you're comparing an IFRS company with a US one, check how each treats its leases before you trust the multiple you've just worked out.

Your turn: both are worth $1B. Which looks cheaper on EV/EBITDA, and is it really? Tell me below.

Send this to the friend who compares EV/EBITDA across countries without checking.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: the IFRS shop's lease liability is $150M. Add it to EV. What's its EV/EBITDA now?

(Answer: $1,150M / $120M = about 9.6x.)

## Sources (opened 13 Dec 2026)

- Deloitte DART, "Roadmap: Comparing IFRS Accounting Standards and U.S. GAAP", 5.7 Leases: IFRS 16 has "a single
  accounting model for lessees"; under US GAAP an operating lease's expense is "a straight-line expense profile that is
  presented as a single line", while under IFRS 16 "Interest expense on the lease liability and amortization of the ROU
  asset are presented separately".
  https://dart.deloitte.com/USDART/home/publications/deloitte/additional-deloitte-guidance/roadmap-ifrs-us-gaap-comparison/chapter-5-broad-transactions/5-7-leases
- Deloitte DART, ASC 842 Roadmap, Appendix B (differences between US GAAP and IFRS), balance sheet presentation of ROU
  assets and lease liabilities: "This requirement applies to both finance leases and operating leases."
  https://dart.deloitte.com/USDART/home/codification/broad-transactions/asc842-10/roadmap-leasing/appendix-b-differences-between-us-gaap/appendix-b-differences-between-us-gaap
- IFRS Foundation, "IFRS 16 Leases: Effects Analysis" (January 2016): the income statement table marks EBITDA as up;
  section 4.1: "EBITDA applying IFRS 16 excludes all expenses related to leases"; the FASB model reports those lease
  expenses on a straight-line basis within operating costs.
  https://www.ifrs.org/-/media/project/leases/ifrs/published-documents/ifrs16-effects-analysis.pdf
- Our numbers ($120M, $20M, $1B, $150M) are invented shops. Both rulebooks put the lease on the balance sheet (ASC 842
  too); the script only contrasts where the cost lands, which is what moves EBITDA.

## Numbers check

`python3 docs/scripts/bank/checks/sb-lease-ebitda.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 73.0 STRONG (weakest: length); first draft "Same shops, same rent.
EBITDA: a hundred and twenty million, or a hundred. It depends on the rulebook." 41.2 WEAK (no stake word, nobody
addressed).
