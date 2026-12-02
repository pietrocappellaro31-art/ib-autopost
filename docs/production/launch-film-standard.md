# Reel standard from 2 Dec 2026: the launch film

Pietro, 1 Dec, sending a reference video (an Apple-style launch film: "Everything we make evolves ... Light. Money.
Computers ... Half your inbox took 50 years. The other half starts today."): "This!!! This is gonna be the standard -
you are gonna ask me at the start of each week for pictures or stuff that you may need - and then you will create one
reel a day with this standard. We can stop carousels to save credits in this trial period." Then: "This last one is
the standard, not the previous one" (an earlier reference, a kinetic-type Claude video, is NOT the model).
His answers the same evening: vertical 9:16, 45 to 60 s; small captions like the reference plus the big single words;
he sends this week's pictures now; try a calm male voice (samples sent: ONYX am_onyx, MICHAEL am_michael, FENRIR
am_fenrir, GEORGE bm_george; his pick goes in voice_clone and here).

This file wins over reel-film-standard.md wherever they differ (that one remains for the engine, checks, Trial Reels,
hidden counts and the YouTube Short copy).

## What the reference does (studied 1 Dec: 104 s, 16:9, about 40 shots)

1. **Big idea first.** One sentence about the world ("Everything we make evolves. It's not a choice.") on black.
2. **Montage of real things through time**, a new picture every 1 to 2 s, each carrying ONE huge white word in a clean
   bold sans ("Light", "Money", "Computers"): street lights, a phone in a hand, a record, old computers, a globe, a mail
   icon. Real photographs and footage, warm and tactile, against black.
3. **The turn**: the one thing that has NOT changed, said quietly ("Not one in 50 years made getting started any easier").
4. **The reveal**: the idea or answer, shown clean and bright (in the reference, a product logo and its interface on
   white with a soft glow).
5. **Proof in three quick beats** ("The doc, created. The time, found. The reply, drafted.").
6. **Close that echoes the opening** in a calm, grand place (a museum gallery: objects on pedestals, the new one last),
   then the name and one call to action.
7. Sound: a calm, deep, unhurried voice; music that builds to the reveal; silence or a single hit on the big words.
8. Small captions at the bottom of the frame (the reference uses a small yellow line).

## Our version (every Reel, one a day, 18:00 ET)

- **Format**: 1080 x 1920, 45 to 60 s, 30 fps. Black ground between pictures.
- **Story shape** (finance, for IB candidates): big idea (one line) -> montage of how something changed through time
  (5 to 8 pictures, 1 to 2 s each, one big word each) -> the turn (what never changed) -> the reveal (the finance
  idea, with one worked number, built clean on white or deep navy with a soft glow) -> proof in three short beats ->
  a close that echoes the opening (our museum: the objects of the montage on pedestals, the idea's object last) ->
  the follow ask (spoken and shown).
- **Pictures**: from Pietro's picture library (below), full bleed, slow push-in or drift on each (never static), cut
  on the voice. Where no picture fits, build the shot in our engine (the museum, the reveal, the interface cards).
- **Big words**: one per montage picture, white, bold sans (IBM Plex Sans 700 or the heaviest available), 150 to 220 px,
  centred, with a soft dark shadow; it lands on the spoken word.
- **Captions**: small, one line, bottom band (about y 1450 to 1530), the brand's mustard yellow #F2C35B, 38 to 44 px,
  word-timed, no box. This replaces "no subtitles" for Reels (Pietro, 1 Dec).
- **Voice**: Pietro's pick from the male samples (until he picks: EMMA, per the 27 Nov window). Calm, unhurried, short
  sentences, pauses before the turn and the reveal.
- **Music**: a track from Pietro's library (the IB Music Library, 28 Nov rule: in the Instagram file too, credited in the
  caption), chosen for a slow build to the reveal (cinematic, story or hopeful moods), at the 27 Nov level (about 3 dB
  under the voice). The YouTube Short copy uses the same mix.
- **Blur**: none on the shots. A soft glow behind the reveal is allowed (it is light, not a blurred background).
- **Numbers**: every figure worked in the docstring; dates of historical pictures checked; never invent.

## The daily cycle (Pietro, 1 Dec: "set a recurring task that each day at 9pm asks me for the pictures to build the
## reel the following day at 6am and then autopost it")

- **20:38 ET, "IB Reel pictures request"** (scheduled task): picks tomorrow's topic, sends Pietro the numbered picture
  list, and when he replies in that session stores the pictures in the picture library and writes
  docs/daily/reel-plan-<date>.md (topic, narration lines, the picture for each beat).
- **05:49 ET, "IG Reel daily (launch film, 6 am)"**: reads the plan, loads the pictures from the library, builds the Reel
  from build/reell_money_forms.py (the reference), mixes the library music, queues it for 18:00 ET and delivers it with
  its YouTube Short copy. No plan or no pictures: it picks a topic and uses earlier library pictures and engine shots.
- **18:03 ET**: the existing dispatcher posts the Story and the Reel. Carousel tasks are off for the trial.

## Topics (Pietro, 1 Dec: "Make sure the content is relevant to the investment Banking and finance Preparation.
## Potentially we could do videos where we speak about biggest finance companies as well and their internships program
## but stay relevant to our niche")

- Every Reel teaches something an IB or finance candidate needs: a technical idea (time value of money, DCF, EV and
  equity value, leverage, accretion and dilution, the three statements, multiples, LBO returns), or a firm and its
  internship programme (Goldman Sachs, JPMorgan, Morgan Stanley, Evercore, Lazard, Blackstone, KKR and similar).
- Firm Reels: facts only from the firm's own careers pages, annual reports or filings opened in the run (programme names,
  timing, locations, what interns do); no rankings, salaries or acceptance rates without a primary source; no logos
  (name the firm in text; pictures of the city or a generic office). Never say or imply anyone at the page works there.

## Pictures: the library
- Allowed sources only: his own photos; free stock (Pexels, Unsplash, Pixabay; record the site or link), full-size downloads (at least 1080 px wide: the 1 Dec
  batch had 365 to 540 px pictures that had to be enlarged 3 to 4 times);
  public-domain archives (Library of Congress, Wikimedia Commons public-domain items). Never screenshots of films,
  news sites, search results or other creators' videos. A picture with a recognisable private person is used only if
  it comes from a stock site with a model release or Pietro took it with consent.
- Storage: the private artifact "IB Picture Library" (slug b88aa1e8-c602-45cb-91dd-943a47c37985, like the music library): files plus pictures.json (file, what
  it shows, source, licence, orientation, tags, used dates). This repository is public: pictures never go in it.
  Daily runs read the library with read_file and save what they need under build/pictures/ (gitignored).
- Rights record per Reel lists every picture with its source.

## Never

A company's own marketing image (the Apple Tap to Pay screen was left out on 1 Dec), a logo, a screenshot, a news photo.

## Cadence

One Reel a day (publish.py MAX_REELS_PER_EASTERN_DAY = 1, reel_queue.py refuses a second), 18:00 ET. Carousels paused
for the trial (posts.json "carousels_paused": the queued decks stay, publish.py skips them; Stories continue).

## Retention rules (2 Dec 2026, after the 2 Dec Reel skipped 85% more than usual)

Reference Reel: `build/reell_dcf.py` (3 Dec, DCF in 30 seconds; Pietro: "this one is good"). Every Reel from 4 Dec
starts from it and must beat it ("the day after tomorrow we want even more quality").

1. Frame 0 is moving footage at full brightness with the hook text already on screen. Never black, never a fade in
   (start the first clip at -0.05 s; a "life" element is invisible at its own start time). Voice from 0.05 s.
2. The hook is a challenge or a question with stakes for an IB candidate, said in under 2.5 s, and it opens a loop that
   only closes at the end (a ticking clock, a counter, an unanswered question, a number to beat).
3. The music's drop lands on the hook's last word; the track is energetic from frame 0 (no calm intro).
4. A new shot about every 1.3 s (never more than 2 s), each cut with a different sound (palette 2) and transition.
5. One drawn graphic that SHOWS the idea (the shrinking bars on 3 Dec); words alone are not an explanation.
6. 25 to 35 s. Grade light (plate dim 0.1 to 0.3, never the 0.5 of 2 Dec), slams on the spoken word.
7. Voice HEART (Pietro, 2 Dec). Voice about 6 dB over the music, number-blind word check 0.

### Next improvements to try (in order; log the result in docs/daily/quality-log.md)

- 4 Dec (enterprise value vs equity value, "the house and the mortgage"): open on the SOLD sign / keys footage with the
  question on screen ("You buy a $500k house with a $400k mortgage. What did you pay?"); the graphic is one house bar
  split into debt and equity; the loop closes on the answer.
- Bigger kinetic captions: the spoken word centred and highlighted, not only the small bottom line.
- A looping ending: the last frame flows back into frame 0 so replays start seamlessly.
- A pattern interrupt every 3 s (zoom punch, speed ramp or a freeze frame with a sound).
