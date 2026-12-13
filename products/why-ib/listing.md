# Why investment banking? (free guide): listing pack

Status: **built, not published.** Nothing is on Kit or Payhip until Pietro says yes.

| | |
|---|---|
| File | `products/why-ib/why-investment-banking.pdf` (6 pages, A4, brand fonts embedded) |
| Source | `products/why-ib/source.html`, built by `products/_guides/build.py` |
| Checks | `products/_guides/guide_numbers.py`, `products/_guides/check_text.py` |
| Previews (1600 px) | `preview-1.jpg`, `preview-2.jpg`, `preview-3.jpg`: Cover; page 3 (origin, fit, proof); page 4 (two worked examples) |
| Site page | ib-interviews.pages.dev/guides/why-ib/ (Kit form 10238410) |
| Edition | Edition 1, December 2026 |

## Sales description

"Why investment banking?" opens almost every interview. It's also the easiest place to sound like every other candidate. This free 6-page guide shows what the question is really testing and the 6 habits weak answers share, then gives you a structure that takes about a minute: origin, fit, proof. You'll see 2 worked answers from fictional candidates who came in by different routes. Short ones. There are answers to the 6 follow-ups that come next, like "why not consulting?" and "why our firm?", and a printable worksheet so you can draft your own version and time it.

ig-human detect.py: **PASS 85.4** (no em dashes, no slop words, no unsupported claims).

## Price recommendation: free, for an email address

Keep it at $0 behind the existing Kit form. The site already sells it that way ("yours for an email address") and
the agency plan ranks email signups above sales, because the list is where the paid products get sold. Charging for a
starter would also put it up against free material from much bigger names:

- Mergers & Inquisitions gives away a 207-page interview guide behind an email address and a confirmation click, the same pattern as our Kit forms: [mergersandinquisitions.com/400-questions-investment-banking](https://mergersandinquisitions.com/400-questions-investment-banking/)
- Wall Street Prep publishes its "walk me through a DCF" answer as a free article: [wallstreetprep.com/knowledge/walk-me-through-dcf](https://wallstreetprep.com/knowledge/walk-me-through-dcf)
- Financial Edge lists free investment banking guides and templates: [fe.training/free-resources/investment-banking](https://www.fe.training/free-resources/investment-banking)
- Payhip supports $0 products where the customer only enters an email address, but it still needs a connected payment processor: [help.payhip.com/article/76-how-to-create-a-free-product](https://help.payhip.com/article/76-how-to-create-a-free-product)

So a paid price would be competing with free. The job of this PDF is to earn the email and point to the next
product (the last page links to the behavioral question bank).

## Delivery, two options for Pietro's yes

1. **Kit (recommended, already wired).** In Kit, open form 10238410, Settings, Incentive: upload `why-investment-banking.pdf` as the
   incentive download, keep double opt-in on, save. The site's form and the welcome sequence already promise it.
2. **Payhip $0 listing (optional, fills the empty store).** Payhip, Add product, Digital product:
   - Title: Why investment banking? (free guide)
   - Price: 0
   - Description: the sales description above
   - File: `why-investment-banking.pdf`; images: the three previews in order
   - Category / tags: Fit, investment banking interviews, free guide
   Check that a payment processor is connected (Payhip needs one even for free products) and decide whether Payhip
   emails should be copied into Kit before relying on this route.

## Checks done this build

- Page list matches site/content.py GUIDES['why-ib'].inside (pages 2 to 6).
- The two example answers are original, about fictional candidates, labelled illustrative; word counts (126 and 123) checked by check_text.py against the 'about 125 words' labels.
- No claim that Pietro or the page works or worked in banking (check_text.py scans for it).
- Layout: every page measured in Chromium for overflow into the footer (all clear), all pages viewed as images, fonts
  are the brand's Source Serif 4 and IBM Plex Sans from `build/fonts/`.
- No em dashes in the PDF text; every company, person and figure marked illustrative; disclaimer on the last page.

## One thing to change on the site at launch

`site/content.py` shows "LAST UPDATED 24 November 2026" for this guide. When it goes live, set it to the upload date.
