# The IPO is 10 million shares, the banks sell 11.5 million: the greenshoe

- Slug for the daily run: sb-dd-greenshoe
- Kind: format trial, deep-dive-60 (slot D, 15:30 ET, a Trial Reel)
- Format: #17 "One question, 60 seconds", 28 to 30 Jan 2027. Suggested: day 3 (30 Jan).
- Family: capital markets, IPOs (over-allotment and the greenshoe option)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (150 to 195 words; 60 to 75 s)
- Suggested set: The trading floor; a stack of 10 share crates plus 1.5 "borrowed" crates in a different colour; the price board forks into two paths ($18 and $25); a 30-day calendar strip; a recap card
- Neighbours: The 30 Nov IPO-pop Reel is 61 days before 30 Jan (just outside the 60-day rule); sb-tvt-ipo-direct (10 Jan) compares IPOs and direct listings. This one is the mechanism after the price is set.

## Hook (frame 0)

Spoken: "The IPO is ten million shares, but your bank sells eleven and a half million. How?"

On screen: `IPO: 10M shares` / `Sold: 11.5M` / `How?`

Why this hook: two numbers that can't both be right; 73.0 STRONG in its first form ("Ten million IPO shares, but the banks sell you eleven and a half million"), reworded here so the seller is right (67.3 OK as worded; accuracy over 6 points).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | The IPO is ten million shares, but your bank sells eleven and a half million. How? | IPO: 10M shares / Sold: 11.5M / How? | Ten crates on the dock, then one and a half more appear in amber |
| 2 | Setup: ten million shares at twenty dollars. The underwriters sell fifteen percent more: one and a half million extra. | 10M x $20 / +15% = 1.5M extra | The amber crates get a label: "over-allotment" |
| 3 | They don't own those extra shares. So the banks are now short one and a half million. | Banks: short 1.5M | A ledger line: -1.5M shares in red |
| 4 | What covers it is the greenshoe: an option to buy up to fifteen percent more from the company, at the offer price. | Greenshoe: buy up to 15% more at $20 | An option slip from the company, "$20", tucked in the bankers' pocket |
| 5 | Path one: the stock drops to eighteen. The banks buy one and a half million in the market to cover. | Price $18: buy 1.5M in the market | The board forks down to 18; a big BUY ticket goes in |
| 6 | That buying supports the price. The company still gets two hundred million. | Company: 10M x $20 = $200M | A support beam slides under the falling line; $200M lands with the company |
| 7 | Path two: the stock jumps to twenty five. Buying in the market would cost more, so they use the option at twenty. | Price $25: exercise at $20 | The board forks up to 25; the option slip is stamped USED |
| 8 | Now the company sells eleven and a half million shares: two hundred thirty million. | Company: 11.5M x $20 = $230M | The amber crates turn the company's colour; $230M lands |
| 9 | Recap: sell fifteen percent extra, then buy back if it falls, or exercise if it rises. The window is usually thirty days. | Over-allot 15% / falls: buy back / rises: exercise / ~30 days | Recap card: the fork, the two outcomes, a 30-day strip |
| 10 | Your turn: it closes at twenty exactly. What do the banks do? Comment, and follow for a new interview question every day. | Closes at $20? | The line runs flat at 20, the fork unlit; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: at exactly $20 either route costs the same ($20 a share); in the replies: they can buy in the market or exercise, and the company raises $200M or $230M depending on which. Not answered on screen.
- Bonus comment: in path one the banks sold the extra shares at $20 and bought them back at $18. On 1.5M shares, what's the gap? ($2 x 1.5M = $3M before fees; Wikipedia's article and the Harvard forum post explain why underwriters argue this is not their goal.)

## Caption

```text
One question, 60 seconds: the IPO is 10 million shares, but the underwriters sell 11.5 million. How?

Setup: 10M shares at $20. The underwriters sell 15% more, so 1.5M shares they don't own yet. That's a short position of 1.5M, and you'd think it's a big risk for them.

It isn't, because of the greenshoe: an option from the company to buy up to 15% more shares at the offer price.

If the stock drops to $18, they'll buy 1.5M shares in the market to cover the short, and that buying supports the price. The company gets 10M x $20 = $200M.

If it jumps to $25, buying in the market would cost them more than $20, so they'll exercise the option instead. The company sells 11.5M shares and gets $230M.

A Harvard Law School forum post says almost all US IPOs include overallotments and a greenshoe, and mentions a 30-day greenshoe window.

Your turn: it closes at exactly $20. What would you do in their seat?

(Our example IPO; fees left out. The name comes from Green Shoe Manufacturing, the first company to use it.)

Send this to a friend who wants to work in ECM.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #ipo #finance
```

## Bonus comment

Bonus: in path one the banks sold at $20 and bought back at $18, on 1.5M shares. What's the gap?

## Sources (opened 14 Dec 2026)

- Wikipedia, Greenshoe: "The provision allows the underwriter to purchase up to 15% in additional company shares at the offering share price."; "The underwriter has sold 115% of shares and thus is 15% short."; "Buying a large block of shares stabilizes the price."; "the underwriter exercises the shoe, buying shares from the issuer at $10" (their example price); "The term is derived from the name of the first company, Green Shoe Manufacturing". https://en.wikipedia.org/wiki/Greenshoe
- Harvard Law School Forum on Corporate Governance, "Underwriters Do Not Use Green Shoe Options to Profit from IPO Stock Pops" (26 Feb 2021): "Almost all US IPOs include overallotments and a green shoe option."; "up to 15% of the firm shares"; "overallotments create a short position held by the underwriting syndicate"; covering "by buying shares in the market"; a "30-day green shoe window". https://corpgov.law.harvard.edu/2021/02/26/underwriters-do-not-use-green-shoe-options-to-profit-from-ipo-stock-pops/
- "Usually thirty days" in line 9 rests on the Harvard post's "30-day green shoe window"; the daily run may say "a short window" instead if it wants no number.
- 10M shares, $20, $18 and $25 are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-dd-greenshoe.py`
