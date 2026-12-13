# A bank owes $1 trillion. Subtract it to value the shares?

- Slug for the daily run: sb-bank-pb
- Kind: main, "Superday in 40s" (slot A or B)
- Family: valuation, financial institutions (why no EV for banks; price to book from ROE and cost of equity)
- Status: ready, not used
- Written: 13 Dec 2026 (UTC), Reel script bank run S3
- Length: 114 spoken words in 8 lines, about 44 s at our narrator's pace (115 words made the 44.2 s Reel w8-safe-cap)
- Suggested set: vault (a bank's marble hall; deposits pour in at one window and go out as loans at another)

## Hook (frame 0)

Spoken: "This bank owes a trillion dollars. Subtract that to value it, and you're wrong. Here's why."

On screen: `Owes: $1 trillion` / `Subtract it?`

Why this hook: a huge number and a rule the viewer learned in every other Reel (subtract the debt) turned on its head.
16 words; hookscore 63.7 OK. The first FIG (banks) question on the page; a common superday curveball for anyone who
learned EV and the equity bridge.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | This bank owes a trillion dollars. Subtract that to value it, and you're wrong. Here's why. | Owes: $1 trillion / Subtract it? | A marble banking hall; a huge board reads OWES $1 TRILLION; a chalk minus sign appears in front of it |
| 2 | A factory's debt is funding: value the business, then take the debt off. | Factory: EV - debt = equity | Cut to a small factory set: the business price tag, a loan chain taken off, what's left is the shares |
| 3 | A bank's deposits and borrowing are its raw material. It lends them out. | Bank: debt = raw material | Back in the hall: deposits pour in at one window as coins, roll across the floor and go out at another window as loans |
| 4 | So skip enterprise value. Value the shares directly. | EV (struck) / P/E, P/B | The minus sign from shot 1 is wiped off; two tags hang on the shares: P/E and P/B |
| 5 | Say book equity is a hundred billion, earning twelve percent. Twelve billion a year. | Book equity: $100B / ROE 12% = $12B a year | A ledger on the counter: BOOK EQUITY $100B; a stamp ROE 12%; a $12B bag drops out each year |
| 6 | Shareholders want ten percent. With no growth, that's worth a hundred and twenty billion. | $12B / 10% = $120B | Shareholders at the door hold up a 10% sign; the $12B bag sits on a scale that tips to $120B |
| 7 | One point two times book. Earn more than shareholders ask, trade above book. | $120B / $100B = 1.2x book | 1.2x book is written over the ledger and circled (the payoff) |
| 8 | Your turn: the same bank earns eight percent. Above book, or below? Comment below, and follow for a new interview question every day. | ROE 8%? | The ROE stamp changes to 8%; the scale wobbles; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: ROE 8%, cost of equity 10%, no growth: $8B / 10% = $80B, 0.8x book. Below book: it earns less than its
  shareholders ask.
- Bonus comment: ROE exactly 10%: $10B / 10% = $100B, 1.0x. When ROE equals the cost of equity, price equals book
  (Damodaran's words below).

## Caption

```text
Superday in 40s #N: This bank owes $1 trillion. Subtract that to value it, and you're wrong. Here's why.

For a factory, debt is how the business is funded. You value the business (enterprise value), then take the debt off to get to the shares.

For a bank, deposits and borrowing are the raw material. It takes them in and lends them out. Damodaran puts it this way: debt is "to a bank what steel is to General Motors."

So skip EV.

You value the equity directly, on P/E or price to book, because once you can't separate the debt that funds a bank from the debt it sells as its product, there's no clean "business before debt" left to value.

Our invented bank: book equity $100B, earning 12% (that's $12B a year). Shareholders want 10%. With no growth, $12B a year is worth $12B / 10% = $120B.

1.2x book. It trades above book because it earns more than its shareholders ask.

Your turn: same bank, but it earns 8%. Above book or below? Tell me below.

Send this to someone who's got a FIG interview coming up.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #valuation #ibinterview #banking
```

## Bonus comment

Bonus: what if it earns exactly 10%, the same as shareholders want?

(Answer: $10B / 10% = $100B, exactly 1.0x book.)

## Sources (opened 13 Dec 2026)

- Aswath Damodaran, "Investment Valuation", chapter 21, Valuing Financial Service Firms (NYU Stern): "Rather than view
  debt as a source of capital, most financial service firms view it as a raw material"; debt is "to a bank what steel is
  to General Motors"; "it makes far more sense to value equity directly at financial service firms, rather than the
  entire firm." https://pages.stern.nyu.edu/~adamodar/pdfiles/val3ed/c21.pdf
- Damodaran, "Price Book Value Multiples" (lecture page): stable-growth "Price/Book Value Ratio = (ROE - g) / (r - g)"
  (his Jenapharm example: (.1552 - .05) / (.11375 - .05) = 1.65); "when the return on equity is equal to the required
  return, the price is equal to the book value."
  https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/pbv.html
- Our bank ($1 trillion owed, $100B book, 12%, 10%) is invented. With g = 0 the formula is ROE / r: 0.12 / 0.10 = 1.2.

## Numbers check

`python3 docs/scripts/bank/checks/sb-bank-pb.py`

Hook scores (ig-reel hookscore.py, 13 Dec): chosen 63.7 OK (weakest: length); first draft "This bank owes a trillion
dollars. Do you subtract that to value its shares? No. Here's why." 58.0 OK.
