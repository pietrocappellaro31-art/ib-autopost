# A 66% premium in cash, and the board says no: Bausch Health's bid for Vanda

- Slug for the daily run: sb-hl-vanda-bid
- Kind: format trial, headline-reaction (slot D, 15:30 ET, a Trial Reel)
- Format: #19 "Headline reaction", 3 to 5 Feb 2027. Suggested: day 2 (4 Feb).
- Family: M&A, takeover premium (spot vs 30-day average), unsolicited bid, rights plan
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (85 to 120 words)
- Suggested set: two drawn company buildings (no logos), a $7.00 price tag sliding across; a drawn phone screen with the headlines paraphrased; a pair of fractions for the two premiums; a "10%" tripwire across the target's door for the rights plan
- Freshness: Bausch Health's proposal was public on 10 Dec 2026 and Vanda's board rejected it the same day. By 4 Feb there may be news (a raised bid, a tender offer, talks, or Bausch walking away). Before rendering, the daily run opens both companies' newsroom pages: if the bid has moved, update lines 1, 2 and 7 and the caption from the companies' own releases and rerun the check with the new price; if it has ended, keep the premium lesson and say how it ended in one line.
- Neighbours: sb-poison-pill (a main script on how a flip-in pill dilutes a raider) and sb-d30-insmed (a premium over which price?) are cousins. Here the premium is the question and the pill is one line, from a live, real case. If sb-poison-pill has posted within 30 days, the daily run may cut line 7 and the caption's pill paragraph.

## Hook (frame 0)

Spoken: "A sixty six percent premium, and the board still says no. Would you?"

On screen: `66% premium` / `In cash` / `Board: no`

Why this hook: a number most viewers would grab, a refusal that feels wrong, and a direct question to the viewer. Hookscore 88.0 STRONG (14 Dec), the best of four tried; 13 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | A sixty six percent premium, and the board still says no. Would you? | 66% premium / In cash / Board: no | A $7.00 price tag slides across a table; a boardroom door swings shut on it |
| 2 | Bausch Health offered seven dollars a share in cash for Vanda Pharmaceuticals. Vanda's board said no. | $7.00 a share, cash / Rejected, 10 Dec 2026 | A drawn phone screen, the two headlines paraphrased; source lines on screen: both companies' releases |
| 3 | Sixty six percent over what? Vanda's close of four twenty one, on November thirtieth. | $7.00 / $4.21 = +66% | A price chart stops on 30 Nov at $4.21; the $7.00 tag hovers above it |
| 4 | Against the thirty day average, three eighty eight, it's eighty percent. Same offer, two premiums. | $7.00 / $3.88 = +80% | A 30-day average line drawn under the chart at $3.88; the gap to $7.00 grows |
| 5 | Why say no? The board says it substantially undervalues the company. | "Substantially undervalues" | The board's letter, one phrase underlined |
| 6 | A premium beats today's price. The board is arguing about what the business is worth. | Premium vs value | Two scales: one weighs $7.00 against $4.21, the other against a question mark marked "worth?" |
| 7 | It also adopted a rights plan that triggers at ten percent, so nobody quietly buys control. | Rights plan: 10% trigger | A tripwire labelled 10% across the door; a buyer's stack of shares stops at it |
| 8 | Would you take sixty six percent? Comment, and follow for a new interview question every day. | Take it or not? | Two buttons, TAKE and REJECT; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: would you take 66%? (No right answer; replies argue value vs price.)
- Bonus comment: Bausch raises to $8.00. What's the premium to the $4.21 close now? (8.00 / 4.21 = 1.900, about 90%.)

## Caption

```text
Headline: Bausch Health offered $7.00 a share in cash for Vanda Pharmaceuticals, and Vanda's board said no (10 Dec 2026).

Interview question 1: 66% over what?
$7.00 / $4.21 (Vanda's close on 30 Nov) = about 66%.
$7.00 / $3.88 (its 30-day average price) = about 80%.
Same offer, two premiums. Bausch's release quotes both, and you should always ask which one you're looking at.

Interview question 2: why turn down 66%?
Vanda's board says the offer "substantially undervalues" the company. A premium only tells you the offer beat today's share price. Whether that price was fair is a separate fight about what the business is worth.

Vanda also adopted a rights plan that generally triggers at 10% ownership, so nobody can build control quietly in the market.

Would you take it?

Sources: Bausch Health's release (PR Newswire, 10 Dec 2026) and Vanda's release (SEC 8-K, 10 Dec 2026).

Send this to the friend who says every premium is a good deal.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: Bausch raises the bid to $8.00 a share. What's the premium to the $4.21 close now?

## Sources (opened 14 Dec 2026)

- Bausch Health, "Bausch Health Announces Proposal to Acquire Vanda Pharmaceuticals for $7.00 Per Share in an All-Cash Transaction", PR Newswire, 10 Dec 2026: $7.00 per share in cash; a 66% premium to Vanda's closing share price of $4.21 and an 80% premium to the 30-day VWAP of $3.88, both as of 30 Nov 2026; letter dated 30 Nov 2026; "not subject to any financing condition". https://www.prnewswire.com/news-releases/bausch-health-announces-proposal-to-acquire-vanda-pharmaceuticals-for-7-00-per-share-in-an-all-cash-transaction-302962703.html
- Vanda Pharmaceuticals, press release filed as exhibit 99.1 to its 8-K, 10 Dec 2026: the board "unanimously rejected" the unsolicited, non-binding proposal; it "substantially undervalues the Company"; a limited duration stockholder rights plan, generally triggered at 10% beneficial ownership (20% for a passive institutional investor), to "reduce the likelihood that any entity, person or group gains control of the Company through open-market accumulation". https://www.sec.gov/Archives/edgar/data/0001347178/000119312526493922/d194220dex991.htm
- The total deal value reported in the press (Fierce Pharma) is not used: neither release states it.

## Numbers check

`python3 docs/scripts/bank/checks/sb-hl-vanda-bid.py`
