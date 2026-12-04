# Long-form YouTube standard: cinematic finance documentaries

Pietro, 13 Nov 2026. Applies to **long-form YouTube videos only** (not Shorts, not Instagram). It overrides any
older rule in `docs/skill/youtube-videos-creator/SKILL.md`, a synced skill or a scheduled-task prompt where they
conflict. If Pietro later changes a rule explicitly, his newer instruction wins and gets recorded in
`docs/decisions-log.md`.

The companion files:

- `cinematic-standard.md`: animation, scene variety, what the engine can do today, and what to build next
- `audio-standard.md`: narrator, the clean and scored mixes, the score, sound effects
- `quality-gates.md`: the checks a film has to pass before delivery
- added the same day by the cinematic-upgrade directive: `animation-engine.md` (cine.py), `scene-library.md`
  (scene families A to L), `voice-decision.md` (HEART and the trial history), `short-form-standard.md`

## STOPPED 4 Dec 2026 (Pietro): YouTube is Shorts only

"From now on we will post on YouTube only shorts so that we can focus more on IG." No long films are made. This
file is kept as history; the Shorts are the Reels (`docs/decisions-log.md`, 4 Dec).

## FIRST: YouTube from 27 Nov (Pietro) wins over everything below

Pietro, 27 Nov: "For youtube please follow these guidelines moving forward: 1. Eliminate subtitles 2. 5 mins and not
any longer than that (current about 10 mins and too long) 3. Use voice from 'can share holders equity be negative?' ...
4. Thumbnail with yellow spark color 5. for the short youtube video make sure to use the same reels. Simply when you
produce the instagram reels, please provide the same description and tabs for youtube." And: "For youtube we will also
experiment with 'what if videos'" (his list below).

1. **No subtitles in the picture.** `youtube.SUBTITLES = False` removes the drawn beats' caption bar and the filmed
   beats' word-by-word captions. The big headline words of a drawn beat are design, not subtitles, and stay. The .srt is
   still written and delivered for YouTube's CC button (asked 27 Nov: "Keep the CC file").
2. **At most 5 minutes**, aim 4:00 to 4:50. `youtube.MAX_SECONDS = 300` stops the build above it: cut the script (about
   600 to 680 words at EMMA's pace), never speed up the voice. Story structure stays (hook in 5 s, mechanism, turn,
   payoff), compressed: 4 to 6 chapters.
3. **Voice EMMA** (Kokoro bf_emma, speed 0.97, the voice of the 12 Nov Reel "Can shareholders' equity be negative?"):
   long films and Shorts, 27 Nov to 4 Dec like the Reels (`voice_clone.NARRATOR_WINDOWS`), then Pietro decides again
   (asked 27 Nov: "Until 4 Dec, then decide").
4. **Thumbnails on a spark-yellow background only** (asked 27 Nov: "Only yellow background"): `youtube.thumb_looks()`
   returns spark-yellow (art right) and spark-yellow-left (art left), both a bright #FFD400 ground, black type, red
   highlight.
5. **Shorts are the Reels.** No separate Short is made (the "YouTube Short daily" task stays off). Each Reel run also
   runs `python3 build/yt_short_from_reel.py <slug> --mood <mood>`: the Reel's picture with a track from Pietro's
   library under the voice (item 7; the Instagram track is never on YouTube) and `youtube.txt` with the title (the hook), the Reel's
   description (follow line turned into a subscribe line, music credit, not-advice line, #Shorts) and tags. Pietro
   uploads by hand.
7. **Music on every YouTube video comes from Pietro's library** (27 Nov): load it with the ib-music-access skill (the
   private artifact "IB Music Library", slug 331a2c60-239a-4b00-acd3-dffde353a56a: read_file files.json and
   library.json, then only the tracks needed, .pNN parts joined in order, sha256 checked, into
   build/music_library/audio/, never committed). Shorts: `yt_short_from_reel.py <slug> --mood <mood>`. Long films:
   render as usual, then `yt_short_from_reel.py <slug> --film --mood <mood>` (a second track crossfades in if the first
   runs out) and deliver <slug>-music.mp4 as the one file. Only tracks where `music_library.mixable(t, "youtube")` is
   true (never Presentation 1 and 2). Credit in the description: "Music: <title> by <artist> (Pixabay)". Music clearly
   audible (Pietro, 27 Nov, at about 20 dB under: "Too quiet - almost inaudible"): then "Even louder": default level about 3 dB
   under the voice (library_alternative music_under_db -1, duck 4); the word check must stay at 0, voice at least 2 dB over. If a track gets a Content ID claim, tell Pietro and drop it from the
   library. Our original score (`--score`) only when the artifact cannot be read, and say so.
6. **"What if" films**, alternating with the finance documentaries (a what-if on 30 Nov, a documentary on 1 Dec, and so
   on). Pietro's list, take them in this order unless a newer idea of his comes first:
   What could you buy with $1 billion? (scenarios: how many Ferraris, an island, a sports team, a small city's budget) /
   What if you inherited $20 million tomorrow? / What if you invested $10 a day for 30 years? / What if there were a
   world with no taxes? / What if you could travel back in time with $20 million? / What if you dropped out of college?
   / Living on $1 a day / How much money does Harvard make?
   Every price, return and figure is sourced and dated (the price of a Ferrari model, Harvard's annual report, the
   World Bank poverty line); a return assumption is named as an assumption (for example "if it grew 7% a year, the
   S&P 500's long-run average after inflation is about that, not a promise") and shown with a plain range; no advice.
   Titles may be playful, never false; the thumbnail carries the title's number.

## Mission

Make original, accurate, educational finance documentaries for a general adult audience: a fully produced
animated film, not a slideshow. The channel is independent. It uses the IB editorial identity
(`docs/brand-system.md`) and nothing from any other channel, brand or fictional universe.

## The opening minute and the thumbnail (Pietro, from 19 Nov)

Daily films continue; the extra effort goes here, before the quality log's "next improvement" (`decisions-log.md`,
18 Nov):

- **Open on the hook.** The film starts on the filmed hook with the puzzle or the surprising number on screen within 5 s.
  No chapter card, title or context comes before it; chapter 1's card follows the hook (an engine option if the
  engine cannot do it yet: build it). The question the film answers is said by 0:15.
- **First 60 s written and checked first**: no static second in them (`motion.json`), every shot looked at frame by
  frame, the words as short as the shots.
- **A number puzzle in every film** that can stand alone as a Short (the Short run cuts it; see
  `short-form-standard.md`), with maths that holds in any country.
- **Title and thumbnails agree**: the same number or question in both. A thumbnail has at most five words and one large
  number, is checked at 168 x 94 px (search-result size) as well as full size, and both A and B are offered for Studio's
  thumbnail **Test & compare** (Pietro uploads them there).
- The delivery says which of these were met and shows the 168 x 94 check.

## Every run, in order

1. Read `docs/brand-system.md`, `docs/decisions-log.md`, the four `docs/production/` files,
   `docs/daily/README.md`, `quality-log.md`, `topics.md`, `youtube-long.md`, `youtube-voice-trial.md` (closed,
   history), `youtube-shorts.md`, the YouTube skill, content-compliance, music-library and ig-human.
   Then `bash build/setup_voice.sh && source ~/voice-tools/env.sh` (voice, recogniser, DNSMOS, SoundFont).
2. **Yesterday's "Next improvement"** for YouTube long in `quality-log.md` is the first job. Build it, measure it,
   and say what it changed. A cosmetic change does not count as an improvement.
3. Pick the topic, then research it.
4. Write the screenplay and the visual plan (`build/plans/ep<NNN>.md`, see below) **before** rendering.
5. Write `build/youtube_ep<NNN>.py`, run `python3 build/yt_timing.py build/youtube_ep<NNN>.py --takes`, fix the
   misses, then render.
6. Pass every gate in `quality-gates.md`.
7. Deliver, log, commit, push (`git pull --rebase` first: the Short run writes the same logs). Never commit MP4s,
   recordings, credentials or keys. Never overwrite a released episode's output.

## Topic

Categories: financial history, market bubbles, banking crises, behavioural finance, investment banking, private
equity, financial modelling, money and wealth, business strategy, economic history, corporate finance, scandals,
decision-making, careers in finance.

A good topic has a surprising central question, a story, clear things to show, credible sources, and appeal beyond
finance people. Not in `topics.md` "Used" within 60 days. Not the same as the day's Short, and not an Instagram
Reel subject without a reason. Trending is not a reason on its own: it has to make a good film.

## Research

Source order: original documents, company filings, central-bank material, academic research, credible financial
press, historical primary sources, institutional data. Every material claim has a source in the episode docstring
and a link in the description. Only URLs actually opened or returned by a search in the run.

Keep these four apart, in the script and on screen:

- **documented fact**
- **widely repeated but uncertain anecdote** (say so: "is supposed to have said", "attributed")
- **interpretation** (ours: "our reading")
- **illustrative reconstruction** (a stylised scene or a made-up example, labelled as such)

Never invent a price, date, profit, percentage, quote or event. Check every calculation independently (a short
script, not by eye). Charts keep true units and honest scales, no truncated axis for drama; approximate data is
labelled approximate.

## Length

At most 5 minutes, aim 4:00 to 4:50 (Pietro, 27 Nov; 8 to 12 minutes until then).

## Story structure

1. **Hook**, first 5 to 15 seconds: a factual surprise, a question, a visual contradiction. No branded intro.
2. **Context**: the people, institutions, dates and money involved, only as much as needed.
3. **Mechanism**: how the financial process actually works, shown (charts, transactions, models). This is the
   central teaching job.
4. **Escalation**: complications, incentives, the unexpected.
5. **Turning point**: the decision, event or insight.
6. **Analysis**: why it happened; evidence separated from opinion; a misconception challenged where it fits.
7. **Conclusion**: a real takeaway, no motivational filler. The viewer should leave understanding something new.

## Screenplay

Natural, confident, plain English; a story, not a list of facts. Few rhetorical questions, no exaggeration, no
em dashes, spoken numbers that sound natural. The narrator never claims to have lived through anything or worked
anywhere, and has no invented credentials.

## Visual plan (before rendering)

`build/plans/ep<NNN>.md`, one row per beat: narration, teaching objective, scene family (see
`cinematic-standard.md`), assets, what moves and how, camera, data shown and its source, sound effects, score mood,
expected seconds. A beat solved by a title card or a still drawing needs a reason.

Then `python3 build/yt_preview.py build/youtube_ep<NNN>.py` (variety test, must pass) and note the
drawing-beside-text share and the filmed-beat count in the log row; the share should fall over the days.

## Filmed beats and the score (cinematic upgrade, 13 Nov)

- **Filmed beats.** Where the story has people, places or a mechanism, film the beat instead of drawing beside a
  line: `show=dict(kind="cine", shot=fn)`, where `fn(w, h, dur, ctx)` returns `dict(shots=[...], foley=[...],
  amb=array)` built from `build/cine.py` and `build/cine_lib.py` (`ctx` has the beat's text and sentence times so
  motion can land on words). The engine renders it at the film's frame rate with its own captions, lays it over the
  beat's time and adds its foley and ambience to the effects stem, so both mixes carry them. Aim: at least one
  filmed beat per two chapters, and a filmed hook when it can be. Worked example: `build/cine_poc_newton.py`.
  A filmed second costs about 0.5 to 1.3 s of render a frame, so budget for it (`animation-engine.md`).
- **Different music every film** (Pietro, 17 Nov): `score.pick()` gives each film a style from `score.STYLES`
  (orchestral, noir_jazz, solo_piano, ambient, acoustic, mallets, harp) and a key that none of the last three scored
  videos used, the tempo moved up to 8%; `score_style=`, `score_key=`, `score_bpm=` in the episode override it when
  the story asks for a particular sound. The delivery names the style.
- **The score.** `score="reflective" | "suspense" | "light"` now writes the scored mix with `build/score.py`
  (notes per chapter in the chapter's mood from `youtube.SCORE_PLANS`, sampled instruments from the GeneralUser GS
  SoundFont), and falls back to the `music.py` bed if the SoundFont is missing; `score_engine="music"` forces the
  old bed. Pietro has not heard a score.py cue yet: ask for his verdict on the first one.

## Deliverables

Per film, in `build/out/<slug>/`: **one MP4, `<slug>.mp4`, with our original score** (Pietro, 17 Nov: "I just want you to
output the one with the music"; the clean mix stays in the folder only as the score gate's reference and is never
delivered),
thumbnails A and B, the English `.srt`, `transcript.txt`, `description.txt`, `metadata.json`, `sound.json`
(quality figures), `music.json`, a motion-preview sheet and `motion.json` (`yt_preview.py --motion`), the rights record `docs/rights/posts/<slug>.md`, and a quality report
(the quality-log row plus the gate results in the delivery message).

Video: 1920 x 1080, 16:9, H.264, AAC, 24 fps. Audio about -14 LUFS integrated, true peak at or under -1 dBTP.

## Metadata

Five title candidates and one recommended title; the full description with real chapter times, "Sources and
references" with links, the source and rights note, the music line, the AI-narration line and the
not-financial-advice line; 2 or 3 hashtags; Studio tags (500 characters at most); a pinned-comment question; the
AI-disclosure recommendation with its reason (`quality-gates.md`). Never an invented URL, a credential or a
promised return. Title and description must score PASS on ig-human.

## Final message to Pietro

The title, the full description, the chapters, the tags, the hashtags, the pinned comment, the voice, the music
(the style, key and tempo of today's score from `music.json`, and the credit line), the Studio settings, a source summary, the quality results, today's
verified improvement, and anything that needs his review. Files go by SendUserFile: the one MP4 with music (never a clean copy),
both thumbnails, the SRT, description.txt, the motion-preview sheet and the rights record. Nothing is posted or
uploaded: Pietro uploads.

## Logs

`docs/daily/youtube-long.md`, `topics.md` ("Used"), `quality-log.md` (run "YouTube long": measures, the
improvement, the next one), the rights record, and the narrator's measures in the quality-log row (`youtube-voice-trial.md` is closed,
kept as history).

## The aim

Each film more engaging to watch, better researched, more cinematic, better animated, better narrated, better
mixed, more educational, more original. These do not trade against each other: a beautiful film that teaches a
wrong fact fails, and a correct film that looks like an eight-minute slideshow fails too.

At least 1% better each day (Pietro, 22 Nov, after #14): every quality-log row names at least one measured figure
that improved by 1% or more on the previous film, with no gate going backwards; #14 (yt-014-svb-40-billion) is the
reference. See `decisions-log.md`, 22 Nov.
