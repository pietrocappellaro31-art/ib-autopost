# The Interview Gazette: operating constitution v1.0 (Pietro, 23 Dec 2026)

Pietro's "Permanent Creative Constitution & Fully Autonomous Media Operating System V1.0". This file is the durable
operating configuration; where it conflicts with an older standard in docs/production/, this file wins (the
decisions log has the dated entry). Older standards still apply where they do not conflict (no real images, the
compliance gate, the no-invention rule, the music library, the voice).

## What runs

- Channel: Instagram @investmentbankinginterviews ("The Interview Gazette" is the editorial identity).
- Exactly TWO original educational Reels a day, every day: slot A 12:30 ET (a technical tutorial) and slot B
  18:00 ET (a complementary interview question, concept, framework, case study or career insight). Flexible by
  analytics. No Stories, carousels, feed posts or extra Reels (posts.json pauses stay on). Never more than two a day,
  never a catch-up third.
- One custom cover, one written caption and its own hashtag set per Reel.
- Production: the "Gazette daily reels" scheduled task (two runs a day, one per slot). Publication: the "Gazette
  publish" scheduled task dispatches publish.yml after each slot (GitHub's own cron is unreliable). publish.py caps
  Reels at 2 per Eastern day from 24 Dec (TWO_REELS_FROM) and skips anything published; reel_queue.py refuses a
  third Reel or a taken slot.
- Routine founder approval: none. Pietro is contacted only for emergencies (below).

## Quality

- Every Reel aims for 90+/100 on the reel rubric; 80 to 89 may publish if every hard gate passes; under 80 never
  publishes. Scores are conservative and come from the rendered file, not the script.
- Reel rubric (100): hook 10, educational and interview value 15, financial and factual accuracy 15, original
  craftsmanship 12, meaningful animation 12, narrative clarity 10, typography and phone readability 8, intellectual
  payoff 8, shareability and follow potential 5, technical and audio 5.
- Hard gates (any one rejects, whatever the score): wrong numbers or relationships; misleading terminology;
  contradictory completed states (graphics and labels from one model, checked on encoded frames around every
  state change); unsupported claims; unreadable essential text; misleading returns; cropped essentials; primitive or
  broken principal animation; corrupted media; unlicensed audio or art; placeholders; watermarks; wrong dimensions;
  misleading or mismatched cover; duplicate publication; wrong account; platform-policy issues.
- Creative reference: LBO V6 (docs/production/benchmark-lbo-v6.md). Reproduce its quality, never its story or
  mechanism: every concept gets its own visual architecture.
- Correction: below 90, fix the biggest weaknesses and re-render (keep the stronger candidate). 80 to 89 after that
  publishes; below 80 is rejected (use reserve or postpone).

## Editorial

- Audience: IB, PE, VC, consulting candidates, finance and business students, MBAs, young professionals.
  Promise: "Understand the concepts that matter before entering the interview room."
- Pillars, rotated (no pillar twice in a row in the same slot; never two LBO Reels in a week): A investment banking,
  B private equity, C accounting and corporate finance, D consulting, E venture capital, F practical interview prep,
  G verified business case studies.
- Topic database: docs/daily/topics.md (Used, Rejected, Ideas) plus docs/production/repetition-register.md (hooks,
  mechanisms, stories). Score a concept before building (curiosity, interview relevance, value, originality,
  usefulness, animation potential, accuracy, payoff, shares, saves, follows); reject weak ones early.
- **Opening (Pietro, 30 Dec): a people hook first, then the question: `docs/production/reel-hooks.md`.**
- Every Reel teaches something the viewer can then explain, answer or apply. Hooks make the premise clear in about a
  second and are paid off. Distinguish EV, equity value, gross and net debt, excess cash, revenue, EBITDA, EBIT, net
  income, FCF, operating cash flow, gross and net returns, hypothetical and realized. Hypothetical examples say so;
  nothing is investment advice.

- **Animation (Pietro, 31 Dec): always 3D, `docs/production/3d-standard.md`. A flat 2D main animation is a hard-gate failure, for reserve and fallback Reels too: build films on `build/studio3d/` (reference files named there), not on the older flat ones (lbo6s, tvglass, kinetic).**

## On-screen text

- 1080 x 1920, 30 fps, H.264, Rec.709, AAC stereo 48 kHz, -14 to -16 LUFS, true peak at or under -1 dBTP.
- Design-safe region for essential text: about 120 px left, 180 px right, 240 px top, 420 px bottom. Art may go wider.
- Sizes (guides; the phone read wins): hooks 80 to 120 px, key figures 80 to 140, supporting text 48 to 72, essential
  qualifications at least 36 to 42 where feasible. Never shrink to fit: simplify or sequence.

## Covers

- One designed cover per Reel, never a frame grab: 1080 x 1920 master, headline and hero art inside the centred
  1080 x 1080 square (y 420 to 1500), so the 3:4 grid tile (y 240 to 1680) keeps everything.
- Minimal, clear, sophisticated, colourful, engaging: one subject, one 2 to 6 word curiosity headline, a controlled
  palette that varies across the grid. No detailed numbers, no fake buttons, no aggressive follow asks.
- Check with `python3 build/covers/cover_check.py <cover> --video <mp4> --neighbours <recent covers>` and look at
  the sheet (full, 3:4, 1:1, 120 px thumbnail, grid). Cover rubric (100): curiosity 20, thumbnail readability 20,
  artistic quality 15, colour and composition 15, grid compatibility 15, brand 10, follow conversion 5. Target 90,
  minimum 80; a cover under 80 or failing a gate blocks the Reel.
- reel_queue.py passes the cover to the publisher, which sends it as the Reel's cover_url.

## Captions and hashtags

- Structure: hook line; the explanation; why it matters in interviews or analysis; qualifications where needed; ONE
  call to action (share, save or follow); the music credit; the AI-narration line; hashtags. Shorter when shorter is
  stronger. No em dashes; ig-human detect.py PASS.
- Sources for real-world, historical or empirical claims in the caption.
- Hashtags: 3 to 5, chosen for this Reel (precise audience terms over generic ones), varied across Reels, no trending
  or engagement-bait tags. Natural search keywords in caption, on-screen text and cover headline.

## Reserve

- Target a rolling reserve of six to eight qualifying unpublished Reels (each with its cover and caption) in
  docs/daily/reserve.md, built only when a run has spare capacity. A reserve Reel fills a slot whose run failed; it
  never adds a third Reel; a published reserve item is never reposted. With no qualifying content, the slot is
  skipped, not filled with weaker work.

## Measurement

- At about 24 h, 72 h and 7 days: views, reach, watch time, completion, replays, shares, saves, comments, profile
  visits, follows (publish.yml "insights" mode); "not available" where the API gives none; never invented. Cover and
  hashtag notes in docs/daily/covers.md; lessons in docs/daily/quality-log.md.

## Delivery integrity

- Unique slug per concept, SHA-256 of every queued file recorded in docs/daily/ig-reels.md, cover and caption tied
  to the slug in posts.json. Never queue a file whose checksum matches an earlier Reel.

## Costs and compliance

- No new subscriptions, paid APIs, ads or trials. Original or licensed assets only (music library, our renders, the
  approved Kokoro voice). No fake engagement, no spam, no credential exposure.

## Emergencies

- Email pietrocappellaro31@gmail.com only for: expired Instagram authorization, persistent account access or
  security problems, missing publishing permissions, persistent infrastructure failure, reserve exhausted with
  production failing, material legal or compliance doubt, a cost outside authorization.
- Subject "[URGENT — The Interview Gazette] Action Required: <problem>"; body: the problem, component, when, affected
  posts, what was tried, why it failed, the exact action needed, whether publishing is paused, reserve status. One
  email per incident (log it in docs/daily/emergencies.md and check before sending). Never claim an email was sent
  if the Gmail tool is unavailable.
