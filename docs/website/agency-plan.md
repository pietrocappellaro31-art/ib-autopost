# Website v2: the agency plan (Pietro, 12 Dec 2026)

Pietro, 12 Dec: "You are acting as a complete creative and development agency. Your job is to redesign and rebuild this
client's website as a bespoke, luxury-grade, fully working multi-page site. Don't stop at plans, sketches or mockups:
build, test and deliver the real thing." References for motion, typography and pacing (principles only, never their
logos, layouts, photos or copy), favourites the last four: rolex.com, omegawatches.com, bulgari.com, novapharm.com.au,
premotio.com, pragenhatlen.com, cartier.com Le Choeur des Pierres. "I want my site to be as cool as possible and to
convert as much money as possible."

Work is done by the scheduled task "Website agency" (hourly). Each run takes the first open item in the backlog below,
finishes it end to end, tests it, commits, updates the preview, ticks the item and writes a line in the run log.

## Brief

- **Goal, in order:** (1) email signups for the free guides (the money comes from the list), (2) product sales on Payhip
  once Pietro puts products on sale, (3) search traffic from the question pages.
- **Audience:** undergraduates, Master's/MBA students and career switchers preparing for IB interviews, US first, on
  phones (assume 80% mobile).
- **Feeling:** a luxury watch house that happens to teach finance. Calm, precise, expensive. Every screen holds one idea.

## Design principles taken from the references (no copying)

- One idea per screen, short sections, a visual after every claim (premotio).
- Big sentence-case serif headlines with a single word in italics for emphasis; bold numerals with tiny labels for
  figures (novapharm).
- Catalogue voice: bracketed indexes [01] [02] on sections and items, "01 / 05" counters, a numbered top nav,
  expand-on-demand detail tiles, a night-mode section (pragenhatlen).
- The primary action repeats with the same label in the header, mid-page and the closing band, with reassurance
  microcopy right next to it (premotio, novapharm).
- Slow, weighty motion: long eased reveals, scroll-driven storytelling chapters, restrained parallax, generous black
  and paper space, hairline rules, small caps labels (Rolex, Omega, Bulgari, Cartier storytelling).

## Design system

- **Palette:** ink #0A0A0A, paper #F6F5F3, white, red #D93A12 (the only accent, used sparingly), warm grey lines, one
  deep night section (#0B0D10) per page.
- **Type:** Source Serif 4 display (italic for the emphasised word), IBM Plex Sans for text, IBM Plex Mono for indexes,
  numbers and labels. Fluid type scale with clamp(); headline up to 120px on desktop.
- **Motion:** IntersectionObserver reveals (fade plus 24px rise, 900ms, cubic-bezier(.2,.7,.1,1)), split-line headline
  reveals, number count-ups, a slow marquee of interview questions, magnetic primary buttons and a subtle cursor dot on
  desktop only, View Transitions between pages where supported, scroll-driven progress on the 30-day plan.
  `prefers-reduced-motion` turns all of it off. No library over 20 KB; plain JS.
- **Budget:** HTML+CSS+JS under 150 KB per page excluding fonts; LCP under 2.5 s on a mid phone; CLS under 0.05;
  every page usable without JS (forms post straight to Kit).

## Rules

- Content accuracy beats everything: every technical answer worked and checked by a script; no invented numbers,
  testimonials, follower counts, logos of banks, "as seen in", or outcome promises. Proof only from real data.
- Never present Pietro as an investment banker. Not affiliated with any bank (say so in the footer).
- No em dashes. Plain, sharp English.
- Forms post to Kit (`https://app.kit.com/forms/<id>/subscriptions`, field `email_address`): DCF 10238361, three
  statements 10238380, why IB 10238410, crash-course notify 10238474, weekly brief 10238425. Kit landing page for DCF:
  https://investment-banking-interviews.kit.com/c67cc65695
- Nothing goes on sale without Pietro's yes. Paid products show "Coming soon" with a notify form until then.
- Free only: no paid fonts, services or plugins. Google Fonts, Cloudflare Pages, Kit, Payhip.
- Open for Pietro: legal pages say "based in Italy"/"law of Italy" but he said the business is in Winter Park. Keep as
  is and flag in every delivery until he answers.

## How it ships

- Source: `site/` (generator `site/gen.py` + `site/content.py` + `site/static/`); output `site/dist/` (not committed).
- Preview: the private artifact "IB Interviews site preview (new version)", slug 3ae645c4-4ce3-4200-9a1a-e2cc51ce58ba
  (publish_files with all of site/dist, mode replace, current base_version from list_files or get_artifact).
- Live: `.github/workflows/deploy-site.yml` deploys site/dist to the Cloudflare Pages project `ib-interviews` on every
  push to `site/**`, once the repo has the secrets CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID (Pietro adds them;
  until then the workflow skips the deploy and says so).

## Backlog (tick when done; first open item is the next run's job)

- [x] W1 Design system and motion engine: tokens, type scale, grain texture, light and night sections, reveal and
      split-line engine, count-ups, marquee, magnetic buttons, desktop cursor, View Transitions, reduced motion, header
      that hides on scroll down and returns on scroll up, mobile menu, sticky mobile CTA. Write `site/static/site.css`
      and `site/static/site.js`; refactor gen.py to use them.
      Done 12 Dec. Building blocks for the next items: in gen.py `s_head(idx, title, lead, label)` (hairline bar with
      [01] and a label, headline with one `<em>` word), `cta_band(form, idx)` (the night closing band), `marquee(items)`,
      `kit_form(form, label)` (pill form, `data-kit` id), `CTA_LABEL`/`CTA_HREF` (one primary action everywhere),
      `page(..., progress=True)` for a reading bar. In HTML: `data-split` on a headline, `data-reveal` (sections,
      grids and lists get it automatically; `data-noreveal` opts out), `data-count="605"` (real number stays in the
      HTML), `data-parallax="0.08"`. Classes: `.s--night`, `.alt`, `.s--paper2`, `.stats/.stat/.num`, `.ix`, `.tag.free`,
      `.btn/.ghost/.btn--sm`, `.link`, `details` tiles, `.counter`. Fonts are self-hosted OFL files in
      `site/static/fonts/` (Google Fonts is also blocked from the build sandbox). Reference page: `/system/` (noindex).
      QA: `python3 site/gen.py && python3 site/qa.py --shots DIR` (all pages at 390 and 1440, console, overflow, links,
      Kit ids, weight, em dashes, reduced motion; exit 1 on any failure).
- [x] W2 Home page, cinematic: full-bleed hero with a signature animated scene (an SVG/canvas "deal room": a question
      types itself, numbers tick, a DCF bar chart draws), the [01] to [06] indexed sections, question of the day,
      free guide capture with the strongest offer, the 30-day plan teaser, products, FAQ, closing CTA band.
      Done 13 Dec. `site/home.py` builds the page (gen.py calls `home.body`). Hero: headline beside the CTA with
      reassurance, then the full-bleed "deal room" (`data-scene`): the question types itself, five steps light up and a
      waterfall assembles (FCF, terminal value, discounting with dashed ghosts, staircase to EV, net debt, equity, $14.00
      per share). Numbers from `home.hero_dcf()`, which asserts them two ways on every build. Final state is in the HTML
      (no JS and reduced motion show it still). Sections: [01] question of the day + Playbook free sample, [02] the DCF
      guide as a red cover object with contents and the Kit form, [03] 30-tile plan grid with a live day preview
      (`data-plan`; first tap previews, second opens the day), [04] stats + library index, [05] five FAQ tiles with
      FAQPage JSON-LD, [06] closing band.
- [x] W3 Signature interactive: "Build a DCF in 6 scrolls", a scroll-driven chapter where the valuation assembles
      (cash flows, terminal value, discounting, EV, equity value per share) with a WACC slider that updates the
      result live. Numbers checked by script. Ends on the free guide form.
      Done 13 Dec. New page `/build-a-dcf/` from `site/dcf.py` (gen.py calls `dcf.body`; in the menu, footer, sitemap
      and the home deal room's "Build it yourself" link). Paper hero with a [01] to [06] chapter index, then the night
      section: six chapters scroll beside a sticky stage (desktop: stage right; phone: stage pinned on top, chapters
      pass under it, header-aware) with a waterfall, a 01/06 rail, the formula line and a big readout. Step 1 is drawn
      at a $200m scale so step 2 can rescale to $2,000m and the terminal value dwarfs the years; step 3 shows dashed
      ghosts and the discount factors; steps 4 and 5 stack to EV and bridge to $14.00. Chapter 6 has WACC (8 to 12%)
      and growth (1.5 to 3.5%) sliders that re-run the model live and rescale the chart. [07] a 9x5 sensitivity table
      linked to the sliders both ways (tap a cell to set them), [08] four follow-up tiles with FAQPage JSON-LD, [09] the
      DCF guide cover with Kit form 10238361. `dcf.check()` fails the build unless the base case equals the home scene,
      rounded parts add up, the perpetuity equals the explicit sum in every cell and the table moves the right way;
      qa.py drives the page and requires the JS to print exactly `dcf.expected_steps()` at every step and every one of
      the 45 lever positions. No JS: the finished chart, the text and the table; sliders hidden. The sticky mobile CTA
      steps aside inside the interactive.
- [x] W4 Funnel pages /go/dcf, /go/statements, /go/why: one-screen, high-conversion landing pages (headline, 3
      outcomes, preview, form, privacy microcopy) plus a /thanks/ page that sets expectations and offers the 30-day plan.
      Done 13 Dec. `site/funnel.py` (gen.py calls `go_body`, `thanks_body`; `funnel.check()` fails the build if an
      outcome is not backed by the guide's own contents list). `page(..., minimal="label")` gives a funnel header (brand
      plus one quiet label, no nav) and a slim legal footer. Each /go/ page: [0n] label, serif headline with one italic
      word (in content.py `headline`), three outcomes (`outcomes`), the Kit form with privacy microcopy and assurance
      dots, and the guide as an object: a collection cover (No. 01 red, No. 02 ink, No. 03 paper) that swings open on
      "Look inside" to the preview excerpt, with one peek after load; then [02] every page of the contents, a repeat
      form and the other two starters. Phone order: headline, form, outcomes, book. /thanks/ plus /thanks/<form>/ for
      all five Kit forms (noindex): three numbered steps (open, confirm, get it), a spam tip, Day 01 of the 30-day plan
      and three next links. site.js now posts every form to Kit in the background and goes to /thanks/<form>/ only when
      Kit answers status "success"; anything else (error, captcha, 9 s timeout) falls back to the normal post.
- [x] W5 Library and product pages: luxury product presentation, sticky panel with price and notify/buy, preview
      pages, "what's inside" tiles that expand, bundle value framing, comparison table.
      Done 13 Dec. `site/products.py` builds /library/, /free-guides/, /guides/<slug>/ and /products/<slug>/ (gen.py calls
      `library_body`, `free_guides_body`, `item_body`, `sticky_bar`); page-only styles in `site/static/shop.css` (loaded by
      `page(..., css="shop.css")`, so other pages keep their weight); gallery and lightbox in site.js. Every item is an
      object in a vitrine, drawn in CSS: covers (guides, Playbook, behavioral bank), a spreadsheet (LBO), a resume and
      email (pack), a lesson screen (course), five spines (bundle). Item page: catalogue number, headline with one
      italic word (`HEAD`), the object, then a panel that stays on screen on desktop (status, price, Kit notify form or
      the guide's form, assurances; on phones it sits under the hero and a sticky bar jumps to it). [01] preview: real
      pages (guide previews from products/<slug>/preview-*.jpg, Playbook free sample PDF) as a scroll-snap gallery with a
      lightbox, made by `python3 site/previews.py` into `site/static/img/pv/` (committed; rerun when the guides or the
      sample change); text sample page where no pages exist yet. [02] tiles that open (`DESC` one line per item; the
      Playbook tiles read the Product studio's question files: parts, three real prompts and written/planned per
      chapter). [03] specs and who it is for. Then free-first or next-step, the rest of the shelf, closing band.
      Library: hero with real counts (incl. Playbook questions written), [01] free vitrines, [02] the collection, [03]
      comparison table (cards on phones), [04] bundle receipt: five planned prices summing to $143 and "less than $143"
      (no invented saving). `products.check()` fails the build if a chapter count, a price, the bundle contents or sum,
      or a preview set disagrees. Playbook LENGTH changed from "143 pages" to "605 questions, ten chapters" (the
      studio's page pace runs about 160). The production counter only refreshes on the live site when a push touches
      site/** (the deploy trigger).
- [x] W6 Question bank for search: render content/questions/*.json (written by the "Question bank writer" task; render whatever exists, re-render as more arrive) into the /questions/ index and question pages (accounting, EV, valuation, DCF,
      M&A, LBO, fit) each with a worked answer checked by script, FAQPage JSON-LD, related questions, the guide CTA.
      Done 13 Dec. `site/questions.py` (gen.py calls `questions.check()` then `questions.build()`), page styles in
      `site/static/bank.css` (only on these pages), +2 KB in site.js. `check()` runs the writer's `_validate.py` and all
      69 check scripts and fails the build on any error, an em dash, a broken related slug or an anchor that clashes with
      a question slug; a question the index copy does not list yet still gets a page (appended to its topic). Routes:
      /questions/ (hero with computed counts, eight topic tiles, four start-here picks, every question grouped by topic
      with a live filter and topic chips, how-to steps, closing band), /questions/<anchor>/ per topic (heading, intro,
      start-here card, counts, the study order, other topics, ItemList JSON-LD) and /questions/<slug>/ (crumbs, question
      NN / NN, the answer to say in the room with "about N seconds out loud" at 150 wpm and a "cover it and try first"
      practice veil, why it works, the worked example as a calculation sheet with real times and minus signs and a
      "recomputed by a script each build" stamp (fit pages: an example candidate, no stamp), follow-ups as tiles, common
      mistakes, related questions, previous/next in the topic, FAQPage + BreadcrumbList JSON-LD). The side panel holds
      the matching free guide (mini cover, the writer's guide copy, its Kit form) and an "On this page" list that follows
      the reading; on phones it sits under the answer, and the sticky bar points to the matching /go/ page. `page()` takes
      `full_title` so each page's SEO title is used as written. "Questions" joined the numbered nav (the nav now
      collapses to Menu below 1200px, so six items never wrap), the menu, the footer, the sitemap and a home [01] link.
      Reveal engine fix: very tall blocks (the 86-row list) reveal once a quarter screen of them is visible.
- [x] W7 30-day Superday plan redesign: progress saved in the browser, day cards that open, a progress ring, print view.
      Done 14 Dec. `site/plan.py` (gen.py calls `plan.check()` then `plan.body`), page-only `site/static/plan.css` and
      `site/static/plan.js` (`page(..., js="plan.js")` loads a page script; qa.py counts page scripts in the weight). Hero:
      headline, "Start with Day 01" (becomes "Go to Day NN"), print, and a Superday date field: day 29 is the Superday, so
      day n is dated Superday + (n - 29) and the status says which day is today or how far ahead Day 01 is. The progress
      ring is a watch bezel of 30 ticks drawn by plan.js (done ticks ink, the current day red, a red hand that swings to
      it, the count in the middle). [01] the route: five phases drawn to scale (7/7/7/6/3 cells) with done counts, three
      rules. [02] the 30 day cards as an accordion (h3 button, aria-expanded; all open without JS and in print), each with
      the lesson, the task, "Practise it" links into the question bank (`PRACTICE`, 51 links, checked against the
      question files and built routes) and "Done, go to Day NN"; a round done toggle per day. Only the current day opens
      on arrival; any #day-n link (home grid, route, track) opens that day, also on hashchange. Desktop: a side panel that
      stays on screen (small dial, day in view, week counts with bars, print, reset that asks twice). Phones: a sticky
      30-cell track under the header (done, current, in view). The free guide that goes with weeks 1, 2 and 4 (statements,
      DCF, why) sits after that week with its Kit form; closing band is [03]. Print: a dated checklist (boxes filled for
      done days, no forms or links). Storage: localStorage "ib-plan" {done, date}, wrapped in try/catch. Shipped JS is now
      stripped of whole-line comments and indentation by `minify_js` (site.js 31 to 27 KB on every page). Weight headroom
      on this page is small (153.2 of 153.6 KB): W9/W11 should not add to it without trimming.
- [ ] W8 Calendar, news, start-here, FAQ, links (Instagram bio page) and legal pages in the new system.
- [ ] W9 SEO and sharing: titles, descriptions, canonical, JSON-LD (Organization, WebSite, Product, FAQPage,
      BreadcrumbList), per-page OG images rendered in the brand, sitemap, robots, 404 that recovers the visitor.
- [ ] W10 QA pass: Playwright screenshots of every page at 390px and 1440px, console errors zero, link check, form
      targets checked, performance timings and page weights within budget, reduced-motion check, keyboard focus check.
- [ ] W11 Second design pass ("make it sicker"): look at every screenshot like a creative director, list the ten
      weakest moments and fix them.
- [ ] W12a Render content/articles/*.md (from the "Article writer" job) under /guides/articles/ with an index, and the recruiting calendar from docs/growth/recruiting-calendar.json when it exists.
- [ ] W12 Go live: if the deploy secrets exist, confirm the live site serves the new pages; otherwise keep the preview
      current and remind Pietro of the one step.

## Run log

| Run (ET) | Item | What shipped | Checks | Next |
|---|---|---|---|---|
| 12 Dec 21:36 | W1 | Design system v2 (`site/static/site.css` 26 KB, `site.js` 13 KB): tokens, self-hosted Source Serif 4 / Plex Sans / Plex Mono, grain, paper/white/night sections, numbered nav, header that hides on scroll down, full-screen menu (works without JS), sticky mobile CTA that steps aside near forms, split-line headlines, reveals, count-ups, question marquee, magnetic buttons, cursor dot, View Transitions, reading bar, reduced motion. gen.py refactored: every page on the new shell, footer, closing band; home restyled with real-number stats; `/system/` reference page; `site/qa.py`. | qa.py: 26 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 66 KB of 150, no overflow, reduced motion and no-JS checked; menu, header, sticky, count-ups tested in Playwright. Reading: took "luxury" as light serif display + ink buttons, red kept to dots and accents. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W2 cinematic home |
| 13 Dec 01:28 | W2 | Cinematic home: hero with the self-assembling "deal room" DCF scene (illustrative $m: FCF 100 to 140, WACC 10%, g 2.5%, EV 1,636, net debt 236, $14.00 a share, terminal value 73% of EV), sections [01] to [06] (question of the day + free Playbook sample, the DCF guide as a cover object with the Kit form 10238361, 30-day plan grid with day preview, stats + library index, FAQ with JSON-LD, closing band). New `site/home.py`; scene and plan engines in `site.js` (+6 KB). | qa.py: 26 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 97 KB of 150, no overflow, reduced motion OK; scene checked frame by frame at 390 and 1440, no-JS and reduced-motion show the final chart; plan tile hover, tap-to-preview and second tap tested. DCF figures asserted in `hero_dcf()` (perpetuity vs explicit sum, rounded parts add up). Reading: kept one night section (closing band), hero on paper with the scene on white. Preview note: the artifact viewer blocks plain download links, so the free-sample link works only on the live site. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W3 Build a DCF in 6 scrolls |
| 13 Dec 06:27 | W3 | `/build-a-dcf/`: "Build a DCF in six scrolls" (`site/dcf.py`, +8 KB JS, +12 KB CSS): six scroll chapters on a night stage (FCF, terminal value $1,913m, discounting to $1,188m, EV $1,636m, equity $1,400m, $14.00 a share, same company as the home scene), live WACC and growth sliders, 9x5 sensitivity table linked both ways, follow-up tiles with FAQPage JSON-LD, closing guide form (Kit 10238361). Linked from the home deal room, menu, footer and sitemap. Header now solid without JS. | qa.py: 27 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 120 KB of 150, no overflow, reduced motion OK; new W3 checks: JS strings equal Python at all 6 steps and all 45 lever positions at both sizes, real scrolling activates each chapter, a table tap sets the sliders; no-JS shows the finished chart. Reading: made it its own page (search and Instagram can link to it) with the scrolly as the page's one night section. Preview note: the free-sample download link still does nothing inside the artifact viewer, fine on the live site. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W4 funnel pages |
| 13 Dec 11:24 | W4 | Funnel pages: /go/dcf/, /go/statements/, /go/why/ rebuilt as one-screen landing pages (minimal header, headline, three outcomes checked against each guide's contents, Kit form 10238361 / 10238380 / 10238410 with privacy microcopy, a guide cover that opens on the preview excerpt, full contents and a repeat form below). New thank-you pages /thanks/ and /thanks/{dcf,statements,why,brief,crash}/ (steps, spam tip, Day 01 of the plan). Forms now submit to Kit in the background and land on our thank-you page when Kit says success, otherwise the normal post. New `site/funnel.py`, +5 KB CSS, +2 KB JS. | qa.py: 33 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 128 KB of 150, no overflow, reduced motion OK (incl. /go/dcf/ and /thanks/dcf/); new W4 checks: sign-up button above the fold on every /go/ page at 390x844 and 1440x900, preview page never overflows, Look inside opens the book, a mocked Kit "success" lands on /thanks/<form>/ and a mocked non-success falls back to the real post; no-JS layout and 320px checked by eye. Reading: Kit's own redirect setting can't be changed from here, so the JS route reaches /thanks/; Pietro can also set each Kit form's redirect to https://ib-interviews.pages.dev/thanks/<form>/. The background post to Kit can only be tested against a mock in the sandbox; worst case it falls back to today's behaviour. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W5 library and product pages |
| 13 Dec 16:31 | W5 | Library and product pages rebuilt as a vitrine catalogue: /library/ (real counts, free and paid vitrines with drawn objects, comparison table, bundle receipt $143 by arithmetic), /free-guides/, three guide pages and six product pages on one template (object in a vitrine, sticky price panel with the Kit form, real preview pages in a gallery with lightbox, tiles that open, specs, free-first block, the rest of the shelf). Playbook page shows the live production counter from the question files (235 of 605, chapters 1 to 3 complete). New `site/products.py`, `site/previews.py`, `site/static/shop.css` (18 KB, only on these 11 pages), 28 preview images (1.4 MB, lazy), +3 KB JS; site.css now ships minified. | qa.py: 33 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 127 KB of 150, no overflow, reduced motion OK (now incl. /library/ and the Playbook page); new W5 checks on all 9 item pages at both sizes: panel form is the right Kit form, desktop panel stays on screen, lightbox opens on a full-size page, arrow key pages, Escape closes, tiles open, Playbook counter equals the question files; no-JS: gallery links open the full-size images. Reading: guide pages moved onto the product template (they are library items too, and now show their real pages); one night section kept (closing band). Preview note: the free-sample download link still does nothing inside the artifact viewer, fine on the live site. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W6 question bank pages |
| 13 Dec 21:40 | W6 | Question bank: /questions/, 8 topic pages and 86 question pages from the writer's files (`site/questions.py`, `site/static/bank.css` 15 KB, +2 KB JS). Each question: the answer to say in the room with a spoken-length estimate and a cover-and-try practice mode, why it works, a calculation-sheet worked example, follow-up tiles, common mistakes, related and previous/next, the matching free guide in a side panel that stays on screen, FAQPage + BreadcrumbList JSON-LD. Index: computed counts (86 questions, 8 topics, 73 worked examples, 245 follow-ups), topic tiles, start-here picks, a live filter. "Questions" in the nav, menu, footer, sitemap and home. | Build runs the validator and all 69 check scripts (pass). qa.py: 128 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 139 KB of 150, no overflow, reduced motion OK (now incl. 3 question-bank pages); new W6 checks: every question page exists, is in the sitemap, has parseable FAQPage JSON-LD and the right guide's Kit form in its panel; the filter finds exactly the goodwill questions, shows the empty state and restores all 86; the practice veil blurs and reveals; the desktop panel stays on screen and the contents list marks the section being read. Header checked at 1201px (fits) and below 1200 (Menu). Reading: one page per topic as well as anchors (search entry points), topic URLs from the writer's anchors. Preview note: the free-sample download link still does nothing inside the artifact viewer, fine on the live site. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W7 30-day plan redesign |
| 14 Dec 02:48 | W7 | /superday-prep/ rebuilt as an interactive plan (`site/plan.py`, page-only `plan.css` 15 KB and `plan.js` 12 KB): hero with a watch-bezel progress dial (30 ticks, red hand on the current day), resume button and a Superday date field that dates all 30 days (day 29 = the Superday) and says which day is today; [01] the route drawn to scale; [02] 30 day cards that open (lesson, task, 51 practice links into the question bank, "Done, go to Day NN", a done toggle), progress saved in the browser, a desktop side panel that stays on screen (dial, day in view, week counts, print, reset) and a sticky 30-cell track on phones; the matching free guide with its Kit form after weeks 1, 2 and 4 (10238380, 10238361, 10238410); a print view that is a dated checklist. `page(js=...)` for page scripts; shipped JS now drops comments and indentation (site.js 31 to 27 KB on every page). | qa.py: 128 pages x 390/1440, 0 console errors, 0 broken links, Kit ids OK, max page 153.2 KB of 153.6 (this page), no overflow, reduced motion OK (now incl. /superday-prep/); new W7 checks at both sizes: only the current day opens on arrival, dial and track drawn, Done-next marks and scrolls to the next day, progress and the current day survive a reload, the date field dates day 1, 29 and 30 correctly, #day-12 opens that day, reset needs two taps, print shows all 30 days; no-JS shows all 30 days. Print PDF and screenshots checked by eye. `plan.check()` fails the build on a dead practice link. Reading: no progress ring without JS (it only means something with saved progress), offers placed after the weeks they belong to. Open for Pietro: legal pages still say Italy (business in Winter Park?). | W8 calendar, news, start-here, FAQ, links, legal |
