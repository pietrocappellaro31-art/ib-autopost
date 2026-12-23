# Kinetic short-form standard (prototype, 14 Dec 2026)

Pietro's "Kinetic short-form standard" (14 Dec), built in our own identity. Behaviour follows the reference; nothing of
The Dating Lens identity is used (no gold, no lens rings, no handle, no frames). Engine: `build/kinetic/engine.py`
(RENDER_VERSION `kinetic-1.0`), brand config `build/kinetic/brand.json`, prototype `build/kinetic/proto_depreciation.py`.

**Status: THE standard for every Reel from 15 Dec 2026 (Pietro, 14 Dec: "Make this the standard from now on").**
It replaces the reel_film.py animated format for the main Reels. RENDER_VERSION `kinetic-1.3` (17 Dec: arrows lanes may name their spoken `word`, bridge `suffix` ("$50M"), "$10M" said "ten million dollars", the music QC and pick read the previous track from library.json; 16 Dec, 1.2: list rows on their spoken word, bridge below zero, "$40 bonus" said "forty-dollar bonus"; 15 Dec, 1.1: outro bio line "One interview question a day", bridge scene); a change to it means
re-render, never mix versions in one batch.

## Brand roles

| Role | Hex | Use | Contrast on #0A0A0A |
|---|---|---|---|
| background | #0A0A0A | ink, the frame | n/a |
| text | #F7F5F2 | paper, captions and labels | 18.2:1 |
| secondary | #8E8A84 | quiet labels, dimmed rows | 5.8:1 |
| accent | #D93A12 | spark red: arrows, outgoing bubble, Follow, outro fill | 4.3:1 (shapes only; white text on red 4.6:1) |
| accent2 | #5EC8B4 | teal: emphasis words, checks, positive flows | 9.8:1 |
| emphasis | #5EC8B4 | starred words (italic serif) | 9.8:1 |
| card | #17181A | chat panel, nodes, outro card | n/a |
| series "Superday in 40s" | #D93A12 | header and third background field | n/a |

Fonts: headline Sans 600, emphasis Serif 600 italic, regular Sans 400, display Serif 700 (`build/fonts/`).
Narrator: HEART (Kokoro af_heart, 0.9). Signature end scene: "balance lock" (two bars level out, the equals sign locks).

## Checklist against the standard

| § | Item | Status |
|---|---|---|
| 0 | Own colours and fonts, single config by role, no Dating Lens identity, contrast ≥ 4.5:1 for text | Done (`brand.json`; red is never a text colour on ink) |
| 2 | 1080×1920, 30 fps, H.264 CRF 18 +faststart, AAC 48 kHz stereo 192k | Done, checked by QC |
| 2 | −14 LUFS, TP ≤ −1 dBTP, two-pass loudnorm LRA 7 | Done (−14.2 LUFS, −1.4 dBTP) |
| 2 | 0.15 s lead-in, ~1 s hold after the last word | Done |
| 2 | Safe zone 220/480/90/170, antialiased shapes (cairo) | Done, every word box checked |
| 2 | .srt, ≤ 6 words a cue | Done |
| 3 | One locked narrator; on-screen text = spoken words; *stars* = emphasis | Done (say derived from show; numbers spoken as words) |
| 3 | WORD_LEAD 0.05, ≤ 7 words a phrase, punctuation breaks | Done |
| 3 | Hook 1.3×, shrink 7% steps to 0.6, ≤ 4 lines | Done |
| 3 | Closing pair appended to the last beat automatically: the share ask, then "Follow for more videos like this." (Pietro, 14 Dec) | Done; default share line in brand.json, an episode may set its own `share_line` |
| 4 | Living background: 3 fields 13/10/6%, drift, breathing, vignette, static grain, ¼ res | Done |
| 5.1 | Word entrance (rise 46, back-ease 1.2, blur 14→7→0), phrase exit, zoom-through | Done |
| 5.2 | Stage entrance, +4.5% push, exit to 1.14 with blur, 24° tilt for chat and list, continuation | Done |
| 5.3 | Emphasis pop | Done |
| 5.4 | No linear easing | Done |
| 6 | Chat (typing dots 0.5 s, pops, 1.05 / 0.6 s spacing) | Done |
| 6 | Roll list (0.9 s an item, arrow, animated check, dim and blur) | Done; 16 Dec: an item may be `(label, value, word)` and lights on that spoken word |
| 6 | Arrows / lanes | Done |
| 6 | Circles with a morphing gap | Done |
| 6 | Signature end scene with a lock | Done, lock timed to the spoken word "balances" |
| 6 | Bridge (waterfall), 15 Dec | Done: `type="bridge"`, `title`, `steps=[dict(label, value, total?, word?)]`; each bar grows on its spoken word (`word` = the spoken form, e.g. "hundred", "eighty-five"), up teal, down red, total with a pulse; inside x 150 to 900 |
| 7 | Outro 3.4 s: card, tap on "Follow", ripple, Following ✓, push, pill, avatar arc, fill, FOLLOW FOR MORE + motif | Done |
| 8 | Library music, normalised, −12 dB bed, sidechain ducking 0.06 / 2.5 / 30 / 400 | Done |
| 8 | Never the same track twice in a row | Done (QC; re-renders compare with the video before) |
| 8 | SFX bus, one sound per event (13 events) | Done, procedural sounds made in the engine |
| 9 | Series name in the header, fade 0.6 s | Done |
| 9 | Designed cover | Done: `make_cover()` writes `cover.jpg` (series kicker, hook with teal emphasis, equals motif, handle; inside the 3:4 tile) |
| 10 | QC: loudness, silence, safe zone, captions, specs, bitrate, voice, music, words, closing line | Done, ten checks, prototype passes all |
| 11 | RENDER_VERSION; a change to it means re-render, never mix versions in one batch | Done (`kinetic-1.0`) |
| 11 | Dependencies listed | `build/kinetic/requirements.txt` (cairocffi, opencv-python-headless, numpy, Pillow) |
| 11 | No secrets in the repo; audio never committed | Done (music stays in the gitignored library folder) |
| 11 | Publish only via official APIs with AI disclosure | Unchanged: publish.py (Graph API); disclosure judged per video |

## Prototype: "Depreciation up $10" (P1)

42.0 s. Beats: chat (hook) → list (income statement) → arrows (to cash flow) → arrows continued (to balance sheet) →
circles (both sides fall $7.50) → balance lock → outro. Numbers checked in `check()`: tax 2.50, net income −7.50,
cash +2.50, assets −7.50, retained earnings −7.50 (25% tax rate stated in the chat).
Music: Finance Vision by JoyInSound (Pixabay), from 0:08.

## Voice fix (14 Dec)

Pietro: the voice stopped at "Follow for more". Cause: both loudness passes used ffmpeg loudnorm in dynamic mode, whose
3 s look-ahead saw the loud outro sounds and pulled the last words down (6 to 9 dB). Now: one fixed gain for the
narration (to -16 LUFS), one fixed gain for the master (to -14 LUFS) plus a true-peak limiter, sound effects dropping
another 6 dB while the narrator speaks, and a QC check `voice_tail` (the closing line within 3 dB of the rest).

## Making a daily Reel

1. Write `build/kinetic/ep_<yyyymmdd>_<slot>_<topic>.py`, copying `build/kinetic/proto_depreciation.py`:
   - `check()` asserts every number in the script (never invent a number, quote, source or credential).
   - `SCRIPT = dict(slug="kinetic-<yyyymmdd>-<slot>-<topic>", series="Superday in 40s", episode=<N>, cover_title=..., beats=[...])`.
     N is the series number reel_queue.py will assign (max series_no in posts.json + 1 for slot A, + 2 for slot B).
   - Each beat: `show` (the on-screen words, which ARE the narration; numbers as digits, the narrator says them as
     words; `*word*` = emphasis, one or two a beat) and `visual`. No `say`: it is derived. The closing pair is added: "Share this with a friend who has a superday coming up. Follow for
     more videos like this." (set `share_line` in SCRIPT for a better-fitting share ask, e.g. a firm's programme).
   - 5 to 7 beats, 30 to 45 s. Beat 1 is the hook (a question with a number). Use at least four scene types a Reel,
     and end on the signature balance lock (`labels` = the two sides being equalised, `lock_word` = the word it
     locks on). Scene fields: see the classes in engine.py and the prototype.
2. `bash build/setup_voice.sh && source ~/voice-tools/env.sh`, then stills first:
   `python3 build/kinetic/ep_....py --only-stills --stills '{"hook":1.3,...}'`, make a contact sheet and look at it
   (overlaps, sizes, safe zone).
3. Render: `python3 build/kinetic/ep_....py --mood <mood>` (or `--track <id> [--start s]`). It mixes the library
   track, runs the QC (all checks must pass), and writes `<slug>-youtube.mp4` + report (the Instagram file and the
   YouTube Short), `<slug>.srt` and `cover.jpg`. If it says LOAD THE TRACK FIRST, load it with ib-music-access.
4. Queue: `python3 build/reel_queue.py <slug> --slot A --cover build/out/<slug>/cover.jpg --title "<hook>"
   --caption build/captions/<slug>.txt --comment "<bonus question>"`. Do not run yt_short_from_reel.py.

## 18 Dec: studio standard (Pietro's Master System Prompt v1.0)

Reference example: `build/kinetic/ex_20261218_goodwill.py` and `docs/production/examples/2026-12-18-goodwill-studio-example.md`
(pre-production questions, three hooks considered, storyboard table, the 100-point QA rubric with evidence).
Engine `kinetic-1.4`: `hero` scene (huge numbers, complete at frame 0 with SCRIPT `first_zoom=False`), `pause_before`
on a beat (held silence up to 0.8 s before a turn), chat text 42 px, delivery encode 12 Mbps (max 14).

## 18 Dec: kinetic-2.0 (virality standard v4)

The §7 outro (follow card, tap, fill, "FOLLOW FOR MORE") and the two-line close are retired. The engine appends ONE ask
(`share_line`, default "Send this to a friend with a superday coming up."), captions it, fades the handle in under the
last words and ends 0.7 s after them. Everything else in this file stands, under `virality-standard.md`.

## 18 Dec: kinetic-2.1 `footage` scene (v5.2). NOT USED from 20 Dec (Pietro: no real images)

`visual=dict(type="footage", src="build/picture_library/<file>", start=<s>, focus=(x, y), sub=<label>, head=<line>,
role="display"|"emphasis", color=<role>, word=<spoken word>, place="top"|"low", credit=<source line>)`. Library items
come from the IB Picture Library artifact (rights in its pictures.json); download only what the video uses into the
gitignored `build/picture_library/`. The scene cuts in hard, drifts slowly toward its focus, grades the picture to the
brand and lays a quiet field behind the type and the captions. Look at every clip before using it: reject unrelated
text, places or products.

## 21 Dec: kinetic-2.2, `stake` and `filing` scenes (real cases, no real images)

- `stake`: `visual=dict(type="stake", total, held, held_word?, held_from?, new_from?, line?, line_word?, line_at_start?,
  line_label?, label?, badge?, source?, word?, rows?, ghost_to?, ghost_word?)`. Share tiles filled column by column, so a
  holder's share is a width; the readout is computed from the tiles. Consecutive stake beats continue one field: count,
  tile size and shape (`rows`) tween on `word`. `badge` is the large example label (v5.2 §15).
- `filing`: `visual=dict(type="filing", pages=[dict(word?, header, quote, size?, mark?, mark_word?, note?, stamp?,
  stamp_word?)])`. A real document as typography: exact quote (newlines allowed), teal marker on a spoken word, a stamp,
  pages turning on their spoken word. Never a picture of the document.
- Narration: "9.2%" = "nine point two percent", "M&A" = "M and A". QC .srt check fixed for cues starting with a digit.


## 22 Dec: kinetic-2.3, `deadline` scene (conditional payments against a calendar)

- `deadline`: `visual=dict(type="deadline", axis=(start, end)?, ticket=dict(stub, stub_sub?, label, value, source?)?,
  value?, value_word?, terms?, terms_word?, rows=[dict(name, sub, mark "check"|"cross", mark_word)]?, rows_word?,
  wall=dict(date, label, sub, word?)?, pin=dict(date, label, sub, word?)?, gap_word?, gap_label?, tear_word?,
  after=dict(quote, source, word?)?, moral=dict(label?, text, word?)?, flash=[(element, word)]?, sweep?, source?)`.
  A paper ticket (the right itself; its value rolls on `value_word`; a checklist of conditions; it tears along the
  perforation and the print falls with the paper) and a day ruler (one tick a day, month names mid-month) with a red
  wall, a teal pin and a red gap that counts the days. Consecutive deadline beats continue one world; the ruler can
  arrive in a later beat. For CVRs, earnouts, milestones, expiry dates, covenant deadlines.
- Narration: a bare 1900 to 2099 is a year ("twenty nineteen", "two thousand eight"); "31st" = "thirty-first";
  "$9 right" = "nine-dollar right".
- Mix: true-peak limiter 0.78, 1 ms attack (a sharp tear sound reached -0.1 dBTP after AAC at 0.84).
- QC: ordinals count as number words in the transcript check; recogniser spellings for Celgene and Breyanzi.

## 23 Dec: kinetic-2.4, `board` scene (split-flap price and status board)

- `board`: `visual=dict(type="board", header?, header_right?, rows=[dict(key, label, text, size "big"|"mid"|"status"|"small", tone "plain"|"red"|"teal", spin?, word?, align?, letters?, hidden?)], set=[dict(key, text, tone?, label?, word, delay?, roll_from?, roll_t0?)], focus?, pulse=dict(key, word)?, quote=dict(text, source, word?)?, source?, moral=dict(label?, text, word?, under?)?)`. A "?" cell spins until set; a change settles cell by cell with a falling flap; `roll_from` rolls a price to its new value (the motion is the change). Consecutive board beats continue one board. Red is a cell fill only. For repricings, raised or cut bids, deal status changes.
- SCRIPT `caption_y`: a lower caption band (two lines at most, clamped 56 px above the IG UI zone) so the hero can fill the stage.
- Canvas `over()`: shapes drawn after the text (hinge lines, flaps). Sfx "flap". Music QC: a `-short` edit counts as the same video.
- Narration: "LVMH" letter by letter; "MAC" as a word.

