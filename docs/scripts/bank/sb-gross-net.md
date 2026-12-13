# $100M of tickets sold, $10M kept: is revenue $100M or $10M?

- Slug for the daily run: sb-gross-net
- Kind: main, "Superday in 40s" (slot A or B)
- Family: accounting, revenue (principal vs agent, gross vs net)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S5
- Length: 116 spoken words in 7 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: trading floor turned ticket desk (a wall of concert tickets, a cash counter, a venue owner and an app founder at one desk)

## Hook (frame 0)

Spoken: "Your app keeps ten million of a hundred. Revenue: a hundred, or only ten?"

On screen: `$100M sold, $10M kept` / `Revenue: $100M or $10M?`

Why this hook: a two-amount choice (the page's best hold: #14, "Is the tax $0 or $21M?", 21.2 s average watch) aimed
at "you", 14 words. hookscore 75.1 STRONG (weakest: length 66).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Your app keeps ten million of a hundred. Revenue: a hundred, or only ten? | $100M sold, $10M kept / Revenue: $100M or $10M? | A ticket desk; a stack of tickets marked $100M slides across to a crowd, a thin $10M stack slides back to the founder |
| 2 | Most say a hundred. The money went through your account, right? | $100M? (struck) | Cash pours through a pipe labelled YOUR ACCOUNT; the "$100M?" tag is struck |
| 3 | But the rule asks one thing: who controls the ticket before the fan gets it? | Who controls the ticket? | A single ticket hovers between the venue owner's hand and the founder's |
| 4 | The venue owns it and sets the price? You're the agent. You book your fee: ten million. | Agent: revenue = fee = $10M | The venue owner stamps the price; the founder's ledger writes 10 |
| 5 | You buy tickets first and eat the unsold ones? You're the principal. Then it's a hundred. | Principal: revenue = $100M | Rewind: the founder buys the whole stack; unsold tickets pile on his side; the ledger writes 100 |
| 6 | Same ten million kept. But at three times sales, that's a thirty million company, or three hundred. | 3x sales: $30M or $300M | Two price tags swing from the desk, $30M and $300M (the payoff circled) |
| 7 | Your turn: two hundred million sold as an agent, fifteen percent kept. What's your revenue? Comment below, and follow for a new interview question every day. | $200M sold, 15% kept / Revenue? | A bigger stack, an AGENT badge; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: as an agent, revenue is the fee: 15% x $200M = $30M.
- Bonus comment: same app, but now it buys the $200M of tickets first and can't return the unsold ones. Revenue?
  ($200M, gross: it is the principal.)

## Caption

```text
Superday in 40s #N: your app keeps $10M of the $100M of tickets it sells. Is your revenue $100M, or only $10M?

It depends on one question. Who controls the ticket before the fan gets it?

If the venue owns the tickets and sets the price, you're an agent. You book only your fee, so revenue is $10M.

If you buy the tickets first, set the price and get stuck with the unsold ones, you're the principal and you book the full $100M (with $90M of cost below it).

Same $10M kept either way. Put a 3x sales multiple on it and you'd get $30M or $300M, which is why you check which one you're looking at before using any revenue multiple.

That's US GAAP (ASC 606). The app and the numbers are made up.

Your turn: $200M sold as an agent, 15% kept. What's the revenue?

Send this to a friend who values startups on revenue.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #accounting #ibinterview #finance
```

## Bonus comment

Bonus: the app now buys the $200M of tickets up front and can't return the unsold ones. What's its revenue?

(Worked: it controls the tickets before the fans get them and carries the inventory risk, so it is the principal:
revenue $200M gross, with the ticket cost below it.)

## Sources (opened 13 Dec 2026)

- Deloitte DART, Roadmap: Revenue Recognition, 10.1 General Considerations: a principal "will recognize revenue at the
  gross amount it is entitled to from its customer", an agent at the net amount it keeps; the test is whether "the
  entity controls that specified good or service before it is transferred to the customer" (ASC 606-10-55-36, 55-36A).
  https://dart.deloitte.com/USDART/home/codification/revenue/asc606-10/roadmap-revenue-recognition/chapter-10-principal-versus-agent-considerations/10-1-general-considerations
- Deloitte Accounting Spotlight (2019), principal or agent: the ASC 606-10-55-39 indicators, "primarily responsible
  for fulfilling the promise", "inventory risk before the specified good or service has been transferred", "discretion
  in establishing the price"; principal gross, agent net.
  https://dart.deloitte.com/USDART/home/publications/archive/deloitte-publications/accounting-spotlight/2019/revenue-recognition-evaluating-whether-an-entity
- Our numbers ($100M, $10M, 3x, $200M, 15%) and the app are invented.

## Numbers check

`python3 docs/scripts/bank/checks/sb-gross-net.py`
