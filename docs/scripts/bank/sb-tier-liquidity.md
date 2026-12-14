# Tier list: 5 assets, ranked by how fast they become cash

- Slug for the daily run: sb-tier-liquidity
- Kind: format trial, tier-list (slot D, 15:30 ET, a Trial Reel)
- Format: #16 "Tier list", 25 to 27 Jan 2027. Suggested: day 1 (25 Jan).
- Family: accounting, the balance sheet (order of liquidity)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S6
- Length: see the check's output (95 to 125 words)
- Suggested set: A tier board with rows S, A, B, C; five drawn asset tiles (a cash stack, a share certificate, an invoice, a box of stock, a factory) dropped in one by one; each tile shows the days it takes to turn into cash in our example
- Neighbours: The 8 Nov balance sheet Reel (81 days before) covered the accounting equation; sb-kt-cash-cycle (6 Jan) covers inventory and receivable days. This one ranks the assets themselves.

## Hook (frame 0)

Spoken: "Five assets ranked by how fast they become cash. Cash is S, but what's C?"

On screen: `5 assets` / `S to C` / `fastest to cash`

Why this hook: the board and the one free answer (cash is S) invite the guess for C; 57.2 OK on hookscore (no "you"; the tier board in frame 0 carries the stop).

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five assets ranked by how fast they become cash. Cash is S, but what's C? | 5 assets / S to C / fastest to cash | The empty tier board; a cash stack drops into S with a thud |
| 2 | S tier: cash. It's already cash. That's why it's listed first on the balance sheet. | S: Cash | The cash tile glows; a balance sheet slides in with Cash on line 1 |
| 3 | A tier: marketable securities. Sell them on a market and you've got cash in days. | A: Marketable securities | A share certificate drops into A; a SELL stamp |
| 4 | B tier: receivables. The sale's done, you're just waiting for the customer to pay. | B: Receivables | An invoice with "due in 30 days" (our example) drops into B |
| 5 | C tier: inventory. You still have to sell it, and then collect. | C: Inventory | A box of stock drops into C; an arrow to the invoice, then to cash |
| 6 | And fixed assets come after inventory: you'd have to sell the factory you need to make anything. | C: Fixed assets (last) | A factory tile lands at the bottom of C, heavy, with a crack sound |
| 7 | That's the order of liquidity, the order most balance sheets list them in. | Order of liquidity | The five tiles line up as balance sheet lines, top to bottom |
| 8 | Where would you put goodwill? Comment, and follow for a new interview question every day. | Goodwill? | A goodwill tile hovers over the board, unplaced; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: goodwill. AccountingTools: "Goodwill is listed last." It can't be sold on its own. Not answered on screen.
- Bonus comment: how many of these five count as current assets? (Four: cash, marketable securities, receivables and inventory; fixed assets are not current.)

## Caption

```text
Tier list: 5 assets on a balance sheet, ranked S to C by how fast they turn into cash.

Take an invented shop with $50M of cash, $30M of marketable securities, $40M owed by customers (due in 30 days), $60M of stock on the shelves and a $200M factory.

S: the $50M of cash. It already is cash.
A: the $30M of securities. Sell them and the cash comes quickly.
B: the $40M of receivables. The sale is done, you're waiting 30 days to be paid.
C: the $60M of inventory. You still have to sell it, and then collect.
C, at the bottom: the $200M factory. You'd be selling the thing you need to make anything.

That's the order of liquidity. AccountingTools puts it plainly: cash first, then marketable securities, then receivables, then inventory, then fixed assets, which is why so many balance sheets you'll read in an interview are laid out in that order.

Where would you put goodwill?

(The tiers are our ranking; the order follows AccountingTools.)

Send this to a friend who's just starting accounting for interviews.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #ibinterview #accounting #finance
```

## Bonus comment

Bonus: how many of these five count as current assets? Careful.

## Sources (opened 14 Dec 2026)

- AccountingTools, Order of liquidity: "Order of liquidity is the presentation of assets in the balance sheet in the order of the amount of time it would usually take to convert them into cash."; "cash is always presented first, followed by marketable securities, then accounts receivable, then inventory, and then fixed assets."; "Goodwill is listed last." https://www.accountingtools.com/articles/what-is-order-of-liquidity.html
- Line 7 says "most balance sheets" rather than all: some presentations (IFRS reporters among them) put non-current assets first; no source on that was opened this run, so the script claims only the order of liquidity itself.
- The S to C tiers, the shop's amounts and the "30 days" on the invoice are ours.

## Numbers check

`python3 docs/scripts/bank/checks/sb-tier-liquidity.py`
