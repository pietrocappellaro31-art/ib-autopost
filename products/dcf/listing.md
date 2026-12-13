# Walk me through a DCF. (free guide): listing pack

Status: **built, not published.** Nothing is on Kit or Payhip until Pietro says yes.

| | |
|---|---|
| File | `products/dcf/walk-me-through-a-dcf.pdf` (9 pages, A4, brand fonts embedded) |
| Source | `products/dcf/source.html`, built by `products/_guides/build.py` |
| Checks | `products/_guides/guide_numbers.py`, `products/_guides/check_text.py` |
| Previews (1600 px) | `preview-1.jpg`, `preview-2.jpg`, `preview-3.jpg`: Cover; page 2 (the ninety-second answer); page 7 (the full worked example) |
| Site page | ib-interviews.pages.dev/guides/dcf/ (Kit form 10238361) |
| Edition | Edition 1, December 2026 |

## Sales description

"Walk me through a DCF" comes up in almost every first round. A muddled order shows fast. This free 9-page guide gives you the five-step answer you can say in 90 seconds, then takes each step apart: unlevered free cash flow line by line, both terminal value methods and how to cross-check them, a worked 8.5% WACC, and the bridge from enterprise value to a share price. Page 7 runs a full 5-year DCF for a fictional company. We checked every figure by script. You'll also get the 8 follow-ups interviewers ask next. And page 9? It's the whole thing on one sheet, for the night before.

ig-human detect.py: **PASS 84.9** (no em dashes, no slop words, no unsupported claims).

## Price recommendation: free, for an email address

Keep it at $0 behind the existing Kit form. The site already sells it that way ("yours for an email address") and
the agency plan ranks email signups above sales, because the list is where the paid products get sold. Charging for a
starter would also put it up against free material from much bigger names:

- Mergers & Inquisitions gives away a 207-page interview guide behind an email address and a confirmation click, the same pattern as our Kit forms: [mergersandinquisitions.com/400-questions-investment-banking](https://mergersandinquisitions.com/400-questions-investment-banking/)
- Wall Street Prep publishes its "walk me through a DCF" answer as a free article: [wallstreetprep.com/knowledge/walk-me-through-dcf](https://wallstreetprep.com/knowledge/walk-me-through-dcf)
- Financial Edge lists free investment banking guides and templates: [fe.training/free-resources/investment-banking](https://www.fe.training/free-resources/investment-banking)
- Payhip supports $0 products where the customer only enters an email address, but it still needs a connected payment processor: [help.payhip.com/article/76-how-to-create-a-free-product](https://help.payhip.com/article/76-how-to-create-a-free-product)

So a paid price would be competing with free. The job of this PDF is to earn the email and point to the next
product (the last page links to the Technical Interview Playbook).

## Delivery, two options for Pietro's yes

1. **Kit (recommended, already wired).** In Kit, open form 10238361, Settings, Incentive: upload `walk-me-through-a-dcf.pdf` as the
   incentive download, keep double opt-in on, save. The site's form and the welcome sequence already promise it.
2. **Payhip $0 listing (optional, fills the empty store).** Payhip, Add product, Digital product:
   - Title: Walk me through a DCF (free guide)
   - Price: 0
   - Description: the sales description above
   - File: `walk-me-through-a-dcf.pdf`; images: the three previews in order
   - Category / tags: Valuation, investment banking interviews, free guide
   Check that a payment processor is connected (Payhip needs one even for free products) and decide whether Payhip
   emails should be copied into Kit before relying on this route.

## Checks done this build

- Page list matches site/content.py GUIDES['dcf'].inside exactly (pages 2 to 9).
- Every figure comes from products/_guides/guide_numbers.py: UFCF 87.5, WACC 8.5%, bridge 740 and 52m diluted shares ($14.23), Northfield EV $1,353.8m, TV 76% of EV, implied 9.7x exit multiple, 11.0x implies 3.2% growth, price $28.19, WACC +1 point = about 14% lower EV, mid-year about +4%. EV recomputed by a second code path.
- Layout: every page measured in Chromium for overflow into the footer (all clear), all pages viewed as images, fonts
  are the brand's Source Serif 4 and IBM Plex Sans from `build/fonts/`.
- No em dashes in the PDF text; every company, person and figure marked illustrative; disclaimer on the last page.

## One thing to change on the site at launch

`site/content.py` shows "LAST UPDATED 24 November 2026" for this guide. When it goes live, set it to the upload date.
