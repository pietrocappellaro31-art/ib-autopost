# Bear Stearns: $171 a share in 2007, offered $2 in March 2008

- Slug for the daily run: sb-story-bear
- Kind: format trial, story-deal (slot D, 15:30 ET, a Trial Reel)
- Format: #12 "Story time: a famous deal", 13 to 15 Jan 2027. Suggested: day 2 (14 Jan).
- Family: crisis history (Bear Stearns 2008, funding and equity value)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 122 spoken words in 8 lines (see the check's output)
- Suggested set: Drawn period scenes with dates on screen; a 2008 trading floor at night, drawn; a share price board falling; a Fed building; a JPMorgan tower (names in plain type)
- Neighbours: The 9 Dec #11 Reel showed who gets paid first in a sale; this is a real bank's equity in a funding crisis.

## Hook (frame 0)

Spoken: "Your shares hit a hundred seventy one dollars. The next year, you're offered only two."

On screen: `$171.51 (2007)` / `$2 (March 2008)`

Why this hook: 'your shares' puts the viewer in the loss; 171 against 2 in frame 0.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your shares hit a hundred seventy one dollars. The next year, you're offered only two. | $171.51 (2007) / $2 (March 2008) | A price board shows $171.51 with '2007'; it flips to $2 with 'MARCH 2008' |
| 2 | Bear Stearns, a Wall Street investment bank, had invested heavily in mortgage backed securities. | Bear Stearns / mortgage-backed securities | A tower marked BEAR STEARNS; stacks of mortgage papers fill its floors |
| 3 | In early March two thousand eight, its shares traded around sixty dollars. | Early March 2008: about $60 | The board reads about $60 |
| 4 | On March thirteenth, it told the Fed it wouldn't have enough funding to pay what it owed the next day. | 13 March 2008 | A phone on a desk at night; a calendar on 13 March; the lights go out floor by floor |
| 5 | Within days, JPMorgan agreed to buy it, with the Fed's help, for two dollars a share. | JPMorgan: $2 a share | A JPMorgan tower; a $2 tag slides across |
| 6 | A week later, JPMorgan raised it to about ten dollars. | Raised to about $10 | The tag is crossed out; $10 written |
| 7 | The lesson: banks run on borrowed money. When the funding goes, the equity can go with it, in days. | Funding gone, equity gone | A balance sheet: the liabilities block stays, the thin equity strip on top crumbles |
| 8 | Would you have taken ten dollars? Comment, and follow for a new interview question every day. | Take $10? | The $10 tag on the table; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment whether they'd have taken $10.
- Bonus comment: From about $60 in early March to $2: what share of the value was gone? (about 97%.)

## Caption

```text
Story time: your Bear Stearns shares peaked at $171.51 in 2007. In March 2008, you were offered $2.

Bear was a Wall Street investment bank that'd invested heavily in mortgage-backed securities. In early March 2008 its stock was about $60.

On 13 March, Bear told the Federal Reserve it wouldn't have enough funding or liquid assets to meet its obligations the next day. Within days JPMorgan agreed to buy it, with the Fed's help, at about $2 a share. $236M in total.

On 24 March JPMorgan raised it to about $10. The Fed financed about $29B of Bear's assets, and JPMorgan took the first $1B of any losses.

What we'd want you to say in an interview: a bank funds itself with borrowed money, so when its lenders pull back, the thin slice of equity on top can be worth almost nothing within days. You don't need a fraud for that. You just need the funding to stop.

Would you have taken $10? Comment.

Send this to a friend who wants to work at a bank.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #finance #financialcrisis
```

## Bonus comment

Bonus: From about $60 in early March to $2: what share of the value was gone?

## Sources (opened 13 Dec 2026)

- PBS NewsHour, 24 Mar 2008: the stock "peaked at $171.51 last year"; two weeks earlier it "was trading at about $60"; the offer raised "to $10 per share"; Bear "had invested heavily in the troubled mortgage-backed securities market". https://www.pbs.org/newshour/economy/business-jan-june08-bearstearns_03-24
- NPR, 24 Mar 2008: the first deal "valued Bear Stearns at ... $2 a share, or $236 million in total". https://www.npr.org/2008/03/24/88960496/jpmorgan-boosts-offer-for-bear-stearns-buyout
- JPMorgan Chase 8-K release, 24 Mar 2008: exchange ratio raised from 0.05473 to 0.21753 JPMorgan shares, about $10 a Bear share; the Fed's $30B facility amended so JPMorgan bears the first $1B of losses and the Fed funds the remaining $29B. https://www.sec.gov/Archives/edgar/data/0000019617/000089882208000319/pressrelease.htm
- Federal Reserve, Bear Stearns, JPMorgan Chase, and Maiden Lane LLC: on 13 March 2008 Bear advised that it "would not have enough funding or liquid assets to meet its financial obligations the following day". https://www.federalreserve.gov/newsevents/reform_bearstearns.htm

## Numbers check

`python3 docs/scripts/bank/checks/sb-story-bear.py`

Hook score (ig-reel hookscore.py, 13 Dec): 59.8 OK.
