# ib-autopost: working rules

The finance content operation for @investmentbankinginterviews (Instagram) and its YouTube channel. Independent: no
brand, characters, files, music or schedules from any other project. Carousels, Stories and (from 28 Nov) TWO Reels a
day post automatically through `publish.py`; YouTube uploads stay manual (Pietro).

## Where the rules are

- `docs/decisions-log.md`: Pietro's decisions, newest first. A newer explicit decision wins over everything below.
- `docs/production/`: the standards since 13 Nov 2026. `long-form-standard.md`, `short-form-standard.md`,
  `cinematic-standard.md`, `audio-standard.md`, `quality-gates.md`, `scene-library.md`, `animation-engine.md`,
  `voice-decision.md`, `skill-sync.md`, `upgrade-log.md`.
- `docs/skill/<name>/SKILL.md`: the authoritative skill copies (youtube-videos-creator, ib-voiced-reel,
  music-library, content-compliance). An installed copy that disagrees is out of date.
- `docs/brand-system.md`, `docs/reel-style.md`, `docs/daily/` (logs; the last "Next improvement" is each run's
  first job), `docs/rights/` (ledger and per-post records).

## Current defaults (13 Nov 2026)

- **From 1 Jan 2027 (Pietro, 31 Dec): ONE 3D CAROUSEL A DAY, 08:00 ET: 4 regular a week, 3 about open internships or a finance or consulting
  firm, each ending on one of our products. `docs/production/carousel-3d.md`, `build/carousel3d/`. This replaces "no carousels" below.**
- **From 31 Dec (Pietro, 31 Dec): EVERY ANIMATION IS IN 3D, never flat 2D: both main Reels, the daily trial, the hooks, the covers.
  Everything else (text, voice, timing, captions, format) stays as it was. `docs/production/3d-standard.md` (the look, how to render it,
  depth rules), `build/studio3d/`. A new Reel with a flat main animation does not publish. This wins over every older line that says
  cairo, 2D or line drawing.**
- **From 30 Dec (Pietro, 30 Dec): EVERY NEW MAIN REEL (slots A and B) OPENS ON A PEOPLE HOOK, one of the six he approved,
  in rotation: `docs/production/reel-hooks.md` (rules and log), `build/studio/hooks.py` (drawn, voiced, timed). It speaks to
  the viewer about their own career, then hands over to the finance question. First use: 31 Dec slot A, `clock`. Log every use.
  Do not re-cut Reels already queued. This wins over "the question alone" (11 Nov) and any older opening rule.**
- **From 30 Dec (Pietro, 30 Dec): TWO Stories a day, posted by `publish.py` with no approval: a question Story (12:00 ET) and an
  internship opening Story (15:00 ET), each ending on a product. `docs/production/product-stories.md`. The old "Question of the
  day" Stories stay paused; Reels do not change.**
- **From 30 Dec (Pietro, 30 Dec): EVERY Reel gets a trending track from Instagram's own library, chosen and attached at
  posting by `trending_audio.py` (`docs/production/instagram-music.md`). Build exactly as before, library mix and credit line
  included: `reel_queue.py` also makes the music-free copy the track goes on, from voice.wav and sfx.wav in build/out/<slug>/.
  If it prints "NO INSTAGRAM TRACK FOR THIS REEL", fix that before queueing. Never use --audio-id. This replaces "NO Instagram
  trending track" (28 Nov) below, for Instagram only.**
- **From 30 Dec (Pietro, 29 and 30 Dec): one TRIAL Reel a day in slot D, 15:30 ET, in the Playbook format
  (`docs/production/playbook-standard.md`, `build/playbook/`), beside the two main Reels, which do not change. Built and
  posted daily with no approval. A trial Instagram refuses is held, never posted as a normal Reel.**
- **From 24 Dec (Pietro, 19:24 Rome): NO SLOT IS EVER SKIPPED and every Reel is built THE DAY BEFORE it posts (task runs 05:49 rescue/polish, 13:49 next-day A, 21:49 next-day B ET). Under 80 is never posted and never abandoned: keep improving it until it reaches 80 with every gate. `docs/decisions-log.md` 24 Dec.**
- **From 23 Dec (Pietro, constitution v1.0): `docs/production/gazette-constitution.md` is the operating
  configuration and wins over every line below where they conflict: TWO original educational Reels a day (A 12:30
  ET, B 18:00 ET), each with a designed cover, its own caption and hashtags; 90+/100 target, 80 minimum with all hard
  gates; no routine approvals, emergencies only (email). Creative reference: `docs/production/benchmark-lbo-v6.md`.
  The 15 Dec "one Reel a day" line is history.**
- **From 18 Dec (Pietro, v5.2): reuse the infrastructure, never the creative execution. Before each video read
  `docs/production/repetition-register.md`; real-world cases first; NO real images (Pietro, 20 Dec: no photos,
  stock footage or library clips; every frame is rendered or drawn by us); a compulsory shorter edit; an independent review by a fresh
  subagent; two scores; a Creative Compliance Report in `docs/daily/compliance/`. All in `virality-standard.md`.**
- **From 18 Dec (Pietro): EVERY video follows `docs/production/virality-standard.md` (his "Virality Override v4"):
  concept gate with five angles and a specific share reason before any script, a second-by-second attention timeline,
  the shortest duration that lands, and ONE short closing ask with no follow card (the Kinetic engine, `kinetic-2.0`,
  ends 0.7 s after "Send this to a friend with a superday coming up."). This replaces the 14 Dec two-line close.**
- **From 15 Dec (Pietro, 14 Dec, 22:02 Rome): ONE Kinetic Reel a day, slot A 12:30 ET, and NOTHING ELSE: no second
  Reel, no hook trial, no format trial (stopped early), no carousels (posts.json "carousels_paused"), no Stories
  ("stories_paused"). publish.py caps Reels at 1 a day. Every line below about other slots, trials, carousels or
  Stories is history.**
- **From 15 Dec (Pietro, 14 Dec): EVERY main Reel is made with the KINETIC engine, `build/kinetic/`, to
  `docs/production/kinetic-standard.md` (reference episode `build/kinetic/proto_depreciation.py`). The reel_film.py
  animated format below is history for main Reels. Pietro also asked to stop recurring work that burns usage: only the
  "IG Reels" build task and the "Reel 12:30" publish trigger stay on.**
- **From 11 Dec (Pietro, 10 Dec): FOUR Reels a day. Main A 12:30 and B 18:00 ET as before, plus the 90-day FORMAT TRIAL
  in slot D 15:30 ET (a Trial Reel; a different format every 3 days, `build/trial_formats.py`, log
  `docs/daily/format-trials.md`; on 11 Mar 2027 the winner becomes the main format), plus the hook trial at 21:00 ET.
  Every caption carries a share line ("Send this to ..."); publish.py records followers per day.**
- **YouTube from 4 Dec (Pietro): Shorts ONLY, and they are the Reels (the library-music file from
  `build/yt_short_from_reel.py`). No long films: every long-film line below is history.** `docs/decisions-log.md` 4 Dec.
- **Reels from 4 Dec (Pietro, 3 Dec): TWO fully animated full-frame Reels a day, 12:30 ET (slot A) and 18:00 ET (slot B),
  made with `build/reel_film.py` to `docs/production/reel-film-standard.md` (references: build/reelf_perpetuity.py,
  build/reelf_depreciation.py); library music in the file, no subtitles, follow ask said and shown. Voice A/B test EMMA vs
  HEART to 3 Jan: `voice_clone.reel_voice(date, slot)` (log docs/daily/voice-ab-test.md). One carousel a day (08:00 ET)
  and one Story. Improve something measurable every day. This overrides the launch-film line below.**

- **Reels from 2 Dec (Pietro, 1 Dec): ONE Reel a day (18:00 ET) in the LAUNCH-FILM standard,
  `docs/production/launch-film-standard.md` (montage of real pictures with one huge word each, the turn, the reveal,
  the museum close; 9:16, 25 to 35 s since 2 Dec; small yellow captions; a calm male voice once Pietro picks it). Pictures come from
  Pietro each week (private "IB Picture Library" artifact). Carousels PAUSED for the trial (posts.json
  "carousels_paused"); Stories continue. Daily cycle: 20:38 ET picture request -> 05:49 ET build -> 18:00 ET post.
  Voice HEART from 3 Dec (Pietro, 2 Dec: the ONYX Reel skipped 85% more than usual). Topics always IB / finance interview prep, or big finance firms and their internship programmes.
  Reference Reel: build/reell_dcf.py (3 Dec) and the retention rules at the end of the launch-film standard. This overrides every older Reel and carousel cadence line below.**

- Narrator HEART: Kokoro v1.0 `af_heart`, speed 0.9, en-us, everywhere. Earlier voices and trials are history.
- **27 Nov to 4 Dec (Pietro, 27 Nov): EMMA (Kokoro `bf_emma`, speed 0.97, the 12 Nov voice) on EVERY video: Reels,
  long films and Shorts.** `voice_clone.narrator()` / `youtube_voice()` return it; this overrides any scheduled-task
  prompt step that still says HEART. HEART again from 5 Dec unless Pietro extends it.
- **Reels from 28 Nov (Pietro, 28 Nov): the Instagram file carries a track from his music library (the library-music mix of
  `build/yt_short_from_reel.py`, credited in the caption), NO Instagram trending track; `reel_queue.py` queues it by
  default. Every day: TWO Reels (12:30 and 18:00 ET) and ONE carousel (08:00 ET).** Overrides the 26 Nov trending-music route.
- **Reels from 28 Nov (Pietro, 27 Nov): TWO a day, 12:30 ET (slot A) and 18:00 ET (slot B); NO subtitles; the follow
  ask spoken in the last line AND shown on screen (`reel_film.follow_ask`).** This overrides "ONE Reel a day" below.
- **YouTube music from 27 Nov (Pietro): every YouTube video carries a track from his library (the private artifact
  "IB Music Library", ib-music-access skill), picked by mood, cut to fit, credited "Music: <title> by <artist>
  (Pixabay)"; `build/yt_short_from_reel.py` (Shorts, and `--film` for long films). The one-file rule below now means the
  library-music file; the original score is only the fallback.**
- **YouTube, long films and Shorts (Pietro, 17 Nov): deliver ONE video file, the one with our original score.** Never
  send or offer a clean MP4 as well (it stays in `build/out/` only as the score gate's reference). The score's style,
  key and tempo change every video (`score.pick`: never a style or key of the last three; name the style in the
  delivery). This overrides any scheduled-task prompt step that still says to deliver a clean MP4 or "music=False".
  Filmed beats from `build/cine.py` where the story has people, places or a mechanism.
- **YouTube from 27 Nov (Pietro): NO subtitles in the picture, long videos AT MOST 5 MINUTES, EMMA to 4 Dec, thumbnails on a
  spark-yellow background only, the .srt kept for CC, "what if" films alternating with documentaries, and the Shorts ARE the Reels (`build/yt_short_from_reel.py`
  after each Reel: same picture, our score, the Reel's description and tags).** `docs/production/long-form-standard.md`
  "FIRST". This overrides the 19 Nov line below and any task prompt that says 8 to 12 minutes or HEART for YouTube.
- **YouTube from 19 Nov (Pietro, 18 Nov), history for Shorts:** Shorts are number puzzles cut from the newest long film without a Short,
  linked to it as Related video; films stay daily, opening on the hook (puzzle or number on screen within 5 s, no card
  first) with title and thumbnail carrying the same number. `docs/decisions-log.md` 18 Nov.
- **Reels from 27 Nov (Pietro, 26 Nov): ONE fully animated Reel a day at 18:00 ET (slot B), made with
  `build/reel_film.py` to `docs/production/reel-film-standard.md`: the whole frame is the animated world (no card, no
  picture in a picture, no blur), story first, voice and effects only in the file, a trending licensed track attached by
  Instagram at posting (`--audio-id`), some Reels as Trial Reels (`--trial`). Pietro hides like and share counts in the
  app. One carousel a day (08:00 ET), one Story a day.** `docs/decisions-log.md` 26 Nov.
- AI disclosure: a recommendation per finished video with its reason, never an automatic tick.
- Never invent a number, quote, source or credential. Reconstructions are badged. No commercial music in any file (Instagram's licensed tracks are attached by Instagram at posting, never put in a file).

## Setup and safety

- `bash build/setup_voice.sh && source ~/voice-tools/env.sh` once per session.
- Never commit MP4s, WAVs, stems, `build/out/`, voice samples, keys or tokens to main. A queued Reel's video lives only on
  its temporary `reel/<slug>` branch (`build/reel_queue.py`), deleted once posted. `git pull --rebase` before pushing;
  never force-push; three daily runs write the same logs.
- Do not change scheduled tasks, upload to YouTube, or alter live posts without Pietro. Never queue anything while
  `posts.json` records an `api_block`.
