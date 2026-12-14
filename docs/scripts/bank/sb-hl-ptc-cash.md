# €22 billion, all cash: where Schneider Electric finds the money for PTC

- Slug for the daily run: sb-hl-ptc-cash
- Kind: format trial, headline-reaction (slot D, 15:30 ET, a Trial Reel)
- Format: #19 "Headline reaction", 3 to 5 Feb 2027. Suggested: day 3 (5 Feb).
- Family: M&A, equity value vs enterprise value, funding a cash deal (debt vs new shares), accretion
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (85 to 120 words)
- Suggested set: two drawn company buildings (no logos), a bridge between them built from two kinds of bricks (grey debt bricks, gold new-share bricks); a drawn phone screen with the headline paraphrased; an EV bar a little taller than the equity bar
- Freshness: the weakest of the three on timing. The deal was announced on 5 Oct 2026, so it is 4 months old on 5 Feb; closing is expected by Q3 2027. Before rendering, the daily run looks for a newer large cash deal with the same three facts in the buyer's own release (price per share, equity value and enterprise value, and the debt and equity funding split): if one exists, rewrite lines 2 to 7 on it and rerun the check with its figures; otherwise use this one and check Schneider's newsroom for a status change (PTC's shareholder vote, the equity raise, regulators) to say in the caption.
- Neighbours: sb-wb-sources-uses (who funds a buyout), sb-tvt-debt-equity (raise $100M with debt or equity) and the 6 Dec EV Reel are cousins; this one uses a real deal's figures and starts from the news.

## Hook (frame 0)

Spoken: "Twenty two billion euros, all cash. You can't just write a check. Where does it come from?"

On screen: `€22B, all cash` / `$205 a share` / `Where from?`

Why this hook: a huge number, a plain "you can't" stake, and a question the Reel answers with the release's own figures. Hookscore 61.6 OK (14 Dec), the best of four tried; 17 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Twenty two billion euros, all cash. You can't just write a check. Where does it come from? | €22B, all cash / $205 a share / Where from? | A giant cheque with €22B on it; the pen stops above the signature line |
| 2 | Schneider Electric is buying PTC at two hundred five dollars a share, cash. | Schneider + PTC / $205 a share, cash | A drawn phone screen with the headline paraphrased; source line "Schneider Electric release, 5 Oct 2026"; two buildings face each other |
| 3 | About twenty two point six billion of equity, and twenty three point seven of enterprise value. | Equity $22.6B / EV $23.7B | Two bars rise; the EV bar is a little taller |
| 4 | The one point one billion gap: roughly PTC's debt, net of its cash. | Gap $1.1B = net debt (implied) | The extra slice of the EV bar turns into a small loan tag the buyer picks up |
| 5 | The money: about sixteen to seventeen billion euros of new debt, five to six of new shares. | Debt €16B to €17B / New shares €5B to €6B | A bridge builds between the buildings from grey debt bricks, then a short run of gold share bricks |
| 6 | Why mostly debt? It's usually cheaper, and new shares split the earnings. | Debt: cheaper / Shares: dilute | A cheaper price tag on the grey brick; a pie cut into more slices for the gold |
| 7 | Schneider still expects a small lift to adjusted earnings per share in the first full year. | Adj. EPS: low single-digit accretive, year 1 | An EPS arrow ticks up a little |
| 8 | So why not all debt? Comment, and follow for a new interview question every day. | Why not all debt? | The bridge tries to build from grey bricks only and wobbles; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: why not all debt? (More debt means more interest and more risk; ratings, covenants and lenders cap it; for the replies.)
- Bonus comment: the premium was 42.3% over PTC's last close. Roughly where did PTC trade before the news? (205 / 1.423 = about $144.)

## Caption

```text
Headline: Schneider Electric agreed to buy PTC for $205 a share in cash (announced 5 Oct 2026). That's about €22B of cash to find.

Interview question 1: equity is about $22.6B, but enterprise value is about $23.7B. Why the gap?
EV adds debt and takes away cash, so you can read the $1.1B difference as roughly the net debt that comes with PTC (that's our reading; the release doesn't break it down).

Interview question 2: where does the cash come from?
About €16B to €17B of new debt and €5B to €6B of new shares, with a bridge loan from Morgan Stanley and Société Générale behind it until those are raised. So it's roughly three quarters debt.

Why lean on debt? It usually costs less than equity, and every new share you issue splits the earnings across more owners. Schneider still expects the deal to lift adjusted EPS a little (low single digits, before purchase accounting) in the first full year.

So why wouldn't you just borrow all of it?

Source: Schneider Electric's release, 5 Oct 2026. Closing's expected by Q3 2027.

Send this to a friend who thinks cash deals are paid from the bank account.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: the $205 was a 42.3% premium to PTC's last close. Roughly where did PTC trade before the news?

## Sources (opened 14 Dec 2026)

- Schneider Electric, "Schneider Electric to acquire PTC creating the next level of Energy and Industrial Intelligence", 5 Oct 2026: $205 per share, all cash; about $22.6 billion (€20.1 billion) for PTC's equity and an implied enterprise value of $23.7 billion (€21.1 billion); 42.3% premium to the last closing price and 46.1% to the 30-trading-day VWAP; total cash consideration of about €22 billion, backed by a bridge facility from Morgan Stanley and Société Générale, to be funded by an equity issuance of about €5 to 6 billion (accelerated bookbuild) and about €16 to 17 billion of new debt; "immediately low single-digit accretive to Adj. EPS (before PPA)" in the first full year of consolidation; closing anticipated by Q3 2027. https://www.se.com/ww/en/assets/pdf/Schneider-Electric-to-acquire-PTC
- "Roughly the net debt" is our reading of EV minus equity value (the release does not break the $1.1B down); said as implied on screen and in the caption.
- "Debt is usually cheaper than equity" is the textbook ranking (Wall Street Prep, WACC, as used in sb-tier-funding); no rate for Schneider's debt is said.

## Numbers check

`python3 docs/scripts/bank/checks/sb-hl-ptc-cash.py`
