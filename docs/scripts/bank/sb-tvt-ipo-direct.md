# IPO vs direct listing: $200M raised vs typically $0

- Slug for the daily run: sb-tvt-ipo-direct
- Kind: format trial, this-vs-that (slot D, 15:30 ET, a Trial Reel)
- Format: #11 "This vs that", 10 to 12 Jan 2027. Suggested: day 1 (10 Jan).
- Family: capital markets, going public (IPO vs direct listing)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 119 spoken words in 7 lines (see the check's output)
- Suggested set: Two columns that fill row by row as they are said; two columns, IPO (left) and DIRECT LISTING (right); four rows: NEW MONEY, THE BANK, ROADSHOW, LOCK-UP
- Neighbours: The 30 Nov IPO-pop Reel was about pricing; this compares the two routes on four rows from the SEC's chart.

## Hook (frame 0)

Spoken: "Two ways you can go public. One raises two hundred million. The other usually raises no new money."

On screen: `IPO: $200M raised` / `Direct listing: $0`

Why this hook: 'you can go public' plus a big number against none ('no new money'); 55.8 on hookscore.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Two ways you can go public. One raises two hundred million. The other usually raises no new money. | IPO: $200M raised / Direct listing: $0 | Two doors marked IPO and DIRECT LISTING; $200M pours through one, nothing through the other |
| 2 | Row one, new money. Ten million new shares at twenty dollars raises two hundred million in an IPO. | IPO: 10M new shares x $20 = $200M | Row 1 fills on the left: ten share blocks become $200M |
| 3 | In a direct listing, existing shareholders sell, and typically no new money comes in. | Direct listing: existing holders sell / new money: typically $0 | Row 1 right: blocks move from old holders to new, the company's till stays at $0 |
| 4 | Row two, the bank. In an IPO it underwrites and leads the diligence. In a direct listing, it advises. | Underwriter vs adviser | Row 2: a bank figure carrying the deal on the left, a bank figure with a clipboard on the right |
| 5 | Row three: an IPO has a roadshow to market the shares. A direct listing doesn't. | Roadshow: yes vs no | Row 3: a bus labelled ROADSHOW on the left; an empty kerb on the right |
| 6 | Row four, the lock-up. Typically a hundred eighty days after an IPO, typically none after a direct listing. | Lock-up: 180 days vs none | Row 4: a padlock with 180 days on the left; an open lock on the right |
| 7 | No cash needed: which would you pick? Comment, and follow for a new interview question every day. | No cash needed: which? | Both columns complete; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment which route a company that needs no cash should pick.
- Bonus comment: The IPO also lets early holders sell 5M of their shares at $20. How much goes to the company now? (still $200M (the 5M are existing shares; their $100M goes to the sellers).)

## Caption

```text
This vs that: IPO vs direct listing, on the 4 rows you'll get asked about.

1. New money. An IPO sells new shares: say 10M at $20, and the company's raised $200M. In a direct listing, existing shareholders sell to the public, and typically the company doesn't raise a cent.

2. The bank. It underwrites an IPO and leads the diligence. In a direct listing it's an adviser with a limited role.

3. Roadshow? IPO, yes. Direct listing, no.

4. Lock-up. Typically 180 days after an IPO, which usually means the existing holders have agreed not to sell for about six months, and typically there's none at all after a direct listing.

So which would you pick for a company that doesn't need the $200M? Comment and tell us why, because we think there's a good case either way.

(Source: the SEC's 2021 chart comparing the ways to go public. 10M shares at $20 is our example.)

Send this to a friend who thinks every listing's an IPO.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #ipo #capitalmarkets
```

## Bonus comment

Bonus: The IPO also lets early holders sell 5M of their shares at $20. How much goes to the company now?

## Sources (opened 13 Dec 2026)

- SEC, Small Business Capital Formation Advisory Committee, comparison chart of pathways to going public (27 Sep 2021): IPO raises new capital; a direct listing lets "existing shareholders sell shares directly to the public", typically without raising new funds; underwriter "leads diligence" vs "limited role as financial advisor"; roadshow yes vs no; lock-up "typically 180 days" vs "typically none". https://www.sec.gov/spotlight/sbcfac/comparison-chart-for-different-pathways-to-going-public-092721.pdf
- The 10M shares at $20 are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tvt-ipo-direct.py`

Hook score (ig-reel hookscore.py, 13 Dec): 55.8 OK.
