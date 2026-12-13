# How the three statements link. (free guide): listing pack

Status: **built, not published.** Nothing is on Kit or Payhip until Pietro says yes.

| | |
|---|---|
| File | `products/three-statements/how-the-three-statements-link.pdf` (7 pages, A4, brand fonts embedded) |
| Source | `products/three-statements/source.html`, built by `products/_guides/build.py` |
| Checks | `products/_guides/guide_numbers.py`, `products/_guides/check_text.py` |
| Previews (1600 px) | `preview-1.jpg`, `preview-2.jpg`, `preview-3.jpg`: Cover; page 2 (the sixty-second answer with the links diagram); page 4 (walk-throughs, part one) |
| Site page | ib-interviews.pages.dev/guides/three-statements/ (Kit form 10238380) |
| Edition | Edition 1, December 2026 |

## Sales description

Every accounting question in a banking interview is the same 4 links applied to one event. Learn them once. This free 7-page guide gives you a 60-second answer you can say out loud, then a method that works on questions you haven't seen yet: income statement, cash flow statement, balance sheet, check. You'll trace 6 "what happens if" questions at a 25% tax rate, from a $10 depreciation change to debt-funded capex, and each one is checked to balance. There's a practice question at 40% tax. Then 6 follow-ups with answers, and a one-page summary you can keep.

ig-human detect.py: **PASS 91.6** (no em dashes, no slop words, no unsupported claims).

## Price recommendation: free, for an email address

Keep it at $0 behind the existing Kit form. The site already sells it that way ("yours for an email address") and
the agency plan ranks email signups above sales, because the list is where the paid products get sold. Charging for a
starter would also put it up against free material from much bigger names:

- Mergers & Inquisitions gives away a 207-page interview guide behind an email address and a confirmation click, the same pattern as our Kit forms: [mergersandinquisitions.com/400-questions-investment-banking](https://mergersandinquisitions.com/400-questions-investment-banking/)
- Wall Street Prep publishes its "walk me through a DCF" answer as a free article: [wallstreetprep.com/knowledge/walk-me-through-dcf](https://wallstreetprep.com/knowledge/walk-me-through-dcf)
- Financial Edge lists free investment banking guides and templates: [fe.training/free-resources/investment-banking](https://www.fe.training/free-resources/investment-banking)
- Payhip supports $0 products where the customer only enters an email address, but it still needs a connected payment processor: [help.payhip.com/article/76-how-to-create-a-free-product](https://help.payhip.com/article/76-how-to-create-a-free-product)

So a paid price would be competing with free. The job of this PDF is to earn the email and point to the next
product (the last page links to the Technicals crash course).

## Delivery, two options for Pietro's yes

1. **Kit (recommended, already wired).** In Kit, open form 10238380, Settings, Incentive: upload `how-the-three-statements-link.pdf` as the
   incentive download, keep double opt-in on, save. The site's form and the welcome sequence already promise it.
2. **Payhip $0 listing (optional, fills the empty store).** Payhip, Add product, Digital product:
   - Title: How the three statements link (free guide)
   - Price: 0
   - Description: the sales description above
   - File: `how-the-three-statements-link.pdf`; images: the three previews in order
   - Category / tags: Accounting, investment banking interviews, free guide
   Check that a payment processor is connected (Payhip needs one even for free products) and decide whether Payhip
   emails should be copied into Kit before relying on this route.

## Checks done this build

- Page list matches site/content.py GUIDES['three-statements'].inside (walk-throughs on pages 4 and 5).
- The site's sample answer (depreciation +$10 at 25%: NI -7.50, cash +2.50, assets -7.50) is walk-through 1, word for word in substance.
- All six walk-throughs, the 40% practice question, the year-two continuation and the dividend follow-up are asserted to balance in guide_numbers.py.
- Layout: every page measured in Chromium for overflow into the footer (all clear), all pages viewed as images, fonts
  are the brand's Source Serif 4 and IBM Plex Sans from `build/fonts/`.
- No em dashes in the PDF text; every company, person and figure marked illustrative; disclaimer on the last page.

## One thing to change on the site at launch

`site/content.py` shows "LAST UPDATED 24 November 2026" for this guide. When it goes live, set it to the upload date.
