# Myth or fact? 3 deal claims (stock deals, goodwill, buyouts with no growth)

- Slug for the daily run: sb-myth-deals
- Kind: format trial, myth-vs-fact (slot D, 15:30 ET, a Trial Reel)
- Format: #5 "Myth vs fact", 23 to 25 Dec 2026. Suggested: day 3 (25 Dec).
- Family: M&A and LBO (dilution in an all-stock deal, goodwill under US GAAP, debt paydown returns)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S2
- Length: see the check's output (90 to 120 words, about 46 s)
- Suggested set: as sb-myth-valuation (claim cards, MYTH / FACT stamps); a share-register pie, a goodwill block on a
  balance-sheet board, a $100M bar split into debt and fund money

## Hook (frame 0)

Spoken: "Three deal claims. Myth or fact? Two of them are wrong."

On screen: `3 deal claims` / `2 are wrong`

Why this hook: 11 words, a count of wrong claims that sets up the hunt; the third card is the one true claim and the
one most people would call a myth, so the last stamp is a surprise.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Three deal claims. Myth or fact? Two of them are wrong. | 3 deal claims / 2 are wrong | Three blank cards slide onto the board |
| 2 | One: paying in stock costs the buyer's owners nothing. Myth. Issue twenty five million new shares on top of a hundred million, and they own eighty percent, not all of it. | 1. Stock deals cost nothing? MYTH / 100M / 125M = 80% | Card 1; MYTH stamps in red; a pie of 100M shares grows a 25M slice for the target's holders; the old owners' share reads 80% |
| 3 | Two: goodwill gets written down a little every year. Myth, for US public companies. It isn't amortized. It's tested for impairment at least once a year. | 2. Goodwill amortized every year? MYTH (US public companies) / Tested yearly | Card 2; MYTH stamps; a goodwill block on the balance sheet refuses to shrink; a magnifying glass passes over it once a year |
| 4 | Three: a buyout fund can make money even if the company never grows. Fact. | 3. Profit with zero growth? FACT | Card 3; FACT stamps in green |
| 5 | Buy at a hundred with seventy of debt. Repay forty. Sell at a hundred. The fund's thirty becomes seventy. | $100M = $70M debt + $30M fund / repay $40M / sell $100M: $30M to $70M | A $100M bar split 70 / 30; the debt part shrinks to 30 as cash pays it down; the fund's part grows to 70 |
| 6 | Which one did you get wrong? Comment below, and follow for a new interview question every day. | Which one fooled you? | The three stamped cards line up; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which claim fooled them.
- Bonus comment: in claim 3, what multiple does the fund make on its money? ($70M / $30M = about 2.3x, with no growth.)

## Caption

```text
Myth or fact? 3 deal claims. Two of them are wrong.

1. Paying in stock costs the buyer's owners nothing. MYTH.
Say you've got 100M shares and issue 25M new ones to the target's holders. Your owners go from all of the company to 100 / 125 = 80% of the bigger one.

2. Goodwill gets written down a little every year. MYTH, for US public companies.
Nope. Under US GAAP it isn't amortized at all, it just sits there and gets tested for impairment at least once a year, and only a failed test writes it down. (Private companies can choose to amortize it over 10 years or less.)

3. A buyout fund can make money even if the company never grows. FACT.
Buy at $100M with $70M of debt and $30M of the fund's money. The company's cash repays $40M of debt. Sell at $100M. The fund's $30M is now $70M. Zero growth. (Our example: no fees, no interest shown.)

Which one did you get wrong? Be honest.

Send this to a friend who's interviewing for M&A or PE.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Sources: Deloitte DART, ASC 350-20 goodwill roadmap (dart.deloitte.com); CFI, LBO Returns Attribution (corporatefinanceinstitute.com/resources/valuation/lbo-returns-attribution)

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mergersandacquisitions #privateequity #finance
```

## Bonus comment

Bonus: in claim 3 (buy at $100M with $70M of debt, repay $40M, sell at $100M), what multiple does the fund make on its money?

## Sources (opened 13 Dec 2026)

- Deloitte DART, "1.2 History of the Goodwill Impairment Model": under Statement 142 (codified in ASC 350-20) goodwill
  is "no longer amortized; rather, such assets are tested for impairment at least annually"; under ASU 2014-02
  "private companies have the option of amortizing goodwill over a useful life of 10 years or less"; the Board chose
  "not to extend the goodwill accounting alternative to PBEs", and the project to bring amortization back for all
  entities was dropped in 2022.
  https://dart.deloitte.com/USDART/home/codification/assets/asc350-20/goodwill/chapter-1-overview-scope/1-2-history-goodwill-impairment-model
- CFI, "LBO Returns Attribution": the drivers are "EBITDA Growth", "Multiple Expansion" and "Net Debt Paydown".
  https://corporatefinanceinstitute.com/resources/valuation/lbo-returns-attribution
- Claim 1 is arithmetic; the share counts and the buyout are our examples. Claim 2 says "US public companies" on
  purpose: IFRS also tests goodwill for impairment rather than amortizing it, but no IFRS page was opened in this run,
  so the Reel does not say so.

## Numbers check

`python3 docs/scripts/bank/checks/sb-myth-deals.py`

Hook scores (ig-reel hookscore.py, 13 Dec): "Three deal claims. Myth or fact? Two of them are wrong." 62.6 OK; "Three deal
claims. Myth or fact? Most people get two of them wrong." 59.8 (and an unproven "most people").
