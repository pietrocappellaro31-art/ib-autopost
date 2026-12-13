# Myth or fact? 3 US tax claims (21%, the interest cap, dividends)

- Slug for the daily run: sb-myth-tax
- Kind: format trial, myth-vs-fact (slot D, 15:30 ET, a Trial Reel)
- Format: #5 "Myth vs fact", 23 to 25 Dec 2026. Suggested: day 2 (24 Dec). Our tax Reels hold viewers longest (NOL,
  1,512 reach and 21.4 s average watch on 10 Dec), so this is the set most likely to travel.
- Family: tax (US federal corporate rate, section 163(j) interest limit, dividends vs interest)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 45 s)
- Suggested set: as sb-myth-valuation (claim cards, MYTH / FACT stamps, one-line proofs); a tax form on the desk

## Hook (frame 0)

Spoken: "Three tax claims you should know before a superday. Only one is true."

On screen: `3 tax claims` / `Only 1 is true`

Why this hook: the top hookscore of this run (88.0 STRONG), the tax family that holds our viewers, and a promise
("only one is true") that keeps people to the third stamp. 13 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three tax claims you should know before a superday. Only one is true. | 3 tax claims / Only 1 is true | Three blank claim cards slide onto the board beside a tax form |
| 2 | One: the US federal corporate tax rate is twenty one percent. Fact. | 1. US federal rate 21%? FACT | Card 1; FACT stamps in green; "x 21%" inks on the tax form |
| 3 | Two: interest is always fully tax deductible. Myth. Except for small businesses, it's generally capped at thirty percent of adjusted taxable income. | 2. Interest always deductible? MYTH / Cap: 30% of adjusted taxable income | Card 2; MYTH stamps in red; a lid marked 30% drops onto a jar of interest |
| 4 | Adjusted taxable income a hundred million, interest forty: only thirty is deductible this year. | ATI $100M x 30% = $30M / Interest $40M: $10M not deducted this year | Forty interest coins hit the jar; thirty fit under the lid, ten are left outside |
| 5 | Three: dividends cut a company's tax bill, just like interest. Myth. A company gets no deduction for the dividends it pays. | 3. Dividends deductible? MYTH | Card 3; MYTH stamps in red |
| 6 | Ten million of interest saves two point one million of tax. Ten million of dividends saves zero. | $10M interest x 21% = $2.1M saved / $10M dividends: $0 | Two $10M piles side by side; the interest pile drops $2.1M of coins back into the company's jar, the dividend pile drops none |
| 7 | Which one did you get wrong? Comment below, and follow for a new interview question every day. | Which one fooled you? | The three stamped cards line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which claim fooled them.
- Bonus comment: adjusted taxable income $200M, interest $50M. How much interest is deductible this year? (30% x 200
  = $60M cap, so all $50M.)

## Caption

```text
Myth or fact? 3 US tax claims to know before a superday. Only one is true.

1. The US federal corporate tax rate is 21%. FACT.
The IRS: corporations "figure their tax by multiplying taxable income by 21%."

2. Interest is always fully tax deductible. MYTH.
Unless you're a small business under the gross receipts test, the interest you can deduct is generally capped at 30% of adjusted taxable income (plus any business interest income). Say you've got $100M of adjusted taxable income and $40M of interest. You can only deduct $30M this year.

3. Dividends cut a company's tax bill, like interest does. MYTH.
A corporation doesn't get a deduction for the dividends it pays you. $10M of interest saves $2.1M at 21%. $10M of dividends saves $0. That gap's one reason we say debt can be cheaper than equity.

Which one did you get wrong? I'd guess number 2.

Send this to a friend who thinks interest is always a free tax break.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Sources: IRS Publication 542 (irs.gov/publications/p542); IRS, Questions and answers about the limitation on the deduction for business interest expense (irs.gov/newsroom); IRS, Forming a corporation (irs.gov). Our examples assume no business interest income and interest inside the cap in claim 3. Not tax advice.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #tax #finance
```

## Bonus comment

Bonus: adjusted taxable income $200M, interest $50M, no business interest income. How much interest can the company deduct this year?

## Sources (opened 13 Dec 2026)

- IRS, Publication 542, Corporations: corporations "figure their tax by multiplying taxable income by 21% (0.21)"; in
  its examples, "The corporation does not deduct these dividends on its income tax return."
  https://www.irs.gov/publications/p542
- IRS, "Questions and answers about the limitation on the deduction for business interest expense": deductible business
  interest expense "cannot exceed the sum of" items including "30% of the taxpayer's adjusted taxable income (ATI)";
  small businesses meeting the section 448(c) gross receipts test are excepted ("The inflation adjusted gross receipts
  amount for 2026 is $32 million").
  https://www.irs.gov/newsroom/questions-and-answers-about-the-limitation-on-the-deduction-for-business-interest-expense
- IRS, "Forming a corporation": corporate profit is taxed at the corporate level and again to shareholders when paid
  out as dividends, and the corporation gets no deduction for dividends it pays (read 13 Dec; paraphrased).
  https://www.irs.gov/node/17157
- The amounts are our examples. The Reel says "US federal" and "generally" on purpose: state taxes, the excepted
  businesses and the other items of the 163(j) sum are left out.

## Numbers check

`python3 docs/scripts/bank/checks/sb-myth-tax.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 88.0 STRONG (the top of 42 hooks scored this run); "Three tax
claims every candidate should know. One is true. Which?" 61.2 OK.
