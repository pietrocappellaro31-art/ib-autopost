# Marvell buys Lumentum for $115B in shares: what if Marvell's stock falls 10%?

- Slug for the daily run: sb-d30-lumentum
- Kind: format trial, deal-in-30 (slot D, 15:30 ET, a Trial Reel)
- Format: #7 "Deal in 30 seconds", 29 to 31 Dec 2026. Suggested: day 2 (30 Dec).
- Family: M&A, a real all-stock deal (fixed exchange ratio, who carries the buyer's share price)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S4
- Length: 98 spoken words in 7 lines (see the check's output)
- Suggested set: two towers marked MARVELL and LUMENTUM in our type; a scale with share certificates; an ownership pie
- Neighbours: Near neighbours: the 4 Dec #1 Reel and sb-wr-exchange-ratio worked a fixed ratio on made-up numbers; this one is a real deal and ends on ownership (a third of the combined company).

## Hook (frame 0)

Spoken: "A hundred fifteen billion dollar deal, and not a dollar of cash. Would you take the shares?"

On screen: `$115B deal` / `$0 cash`

Why this hook: a huge real number against a zero ('not a dollar of cash'), then 'would you', the two-sided choice shape that holds best in our data.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A hundred fifteen billion dollar deal, and not a dollar of cash. Would you take the shares? | $115B deal / $0 cash | A $115B price tag swings above LUMENTUM; a cash drawer opens empty |
| 2 | Marvell pays four and a half of its shares for every Lumentum share. | 1 Lumentum share = 4.5 Marvell shares | One certificate on the left pan; four and a half Marvell certificates drop on the right |
| 3 | At Marvell's numbers, that's about eleven hundred thirty two dollars a share. | About $1,132 a share | The right pan's value counter rolls to $1,132 |
| 4 | Interview question: Marvell's stock falls ten percent before closing. What do Lumentum's owners get? | Marvell -10% before closing | A Marvell ticker dips; a red -10% stamp; the scale wobbles |
| 5 | Still four and a half shares, now worth about a thousand nineteen dollars. | 4.5 shares = about $1,019 | The certificates stay at 4.5; the counter rolls down from $1,132 to $1,019 |
| 6 | In a stock deal, the seller rides the buyer's price. They'll own a third of Marvell. | Lumentum holders: about 33% | The towers merge; a pie fills 67% MARVELL, 33% LUMENTUM |
| 7 | Cash or shares? Comment, and follow for a new interview question every day. | Cash or shares? | Cash drawer and certificates side by side; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: viewers comment cash or shares.
- Bonus comment: Marvell's stock rises 10% instead. What's a Lumentum share worth now? (about $1,245 (1,132 x 1.1).)

## Caption

```text
Deal in 30 seconds: Marvell's buying Lumentum with shares, not cash. Implied enterprise value: $115B.

The terms are simple. You get a fixed 4.5 Marvell shares for each Lumentum share. Marvell puts that at about $1,132 a share, roughly a 24% premium to the unaffected price of 28 Oct 2026.

Now the interview question. Marvell's stock drops 10% before closing. What do you get as a Lumentum owner?

Still 4.5 shares. They're just worth about $1,019 now (our arithmetic: $1,132 x 0.9).

That's the point of a fixed ratio: until closing, your price moves with the buyer's stock. And after closing, Lumentum's holders own about a third of the combined company, so if the more than $1B a year of planned cost savings shows up, they share it, and if it doesn't, they share that too.

Would you take cash or shares?

(Source: Marvell's release of 2 Nov 2026. Closing's expected in the first half of 2028.)

Send this to a friend who'd always take the shares.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #mergersandacquisitions #finance
```

## Bonus comment

Bonus: Marvell's stock rises 10% instead. What's a Lumentum share worth now?

## Sources (opened 13 Dec 2026)

- Marvell investor relations, "Marvell and Lumentum to Combine, Creating a Category Leader in AI Connectivity", 2 Nov 2026: a fixed exchange ratio of 4.500 Marvell shares per Lumentum share; about $1,132 per Lumentum share on the unaffected close of 28 Oct 2026; premium about 23.9%; implied enterprise value $115B; Marvell holders about 67%, Lumentum about 33% (fully diluted); more than $1B of annual run-rate cost synergies; closing expected in the first half of calendar 2028. https://investor.marvell.com/news-events/press-releases/detail/1040/marvell-and-lumentum-to-combine-creating-a-category-leader-in-ai-connectivity
- HPCwire, "Marvell to Acquire Lumentum in All-Stock Transaction", 2 Nov 2026: "Marvell to acquire Lumentum in an all-stock transaction." https://hpcwire.com/off-the-wire/marvell-to-acquire-lumentum-in-all-stock-transaction
- The 10% fall and the $1,019 are our example.

## Numbers check

`python3 docs/scripts/bank/checks/sb-d30-lumentum.py`

Hook score (ig-reel hookscore.py, 13 Dec): 61.6 OK.
