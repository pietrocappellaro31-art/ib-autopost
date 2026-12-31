# Instagram music: the Trending Audio Engine (30 Dec 2026)

Pietro, 30 Dec: every automatic Reel carries relevant, popular, trending music from Instagram's own library, at no cost and
with no daily work. This replaces the 28 Nov rule "no Instagram trending track" for Instagram. YouTube is unchanged.

## How a Reel gets its track
1. `build/reel_queue.py` pushes two files to `reel/<slug>`: the library-music file (as before) and `<slug>-clean.mp4`, the
   same picture with voice and effects only (`build/ig_clean.py`, from `voice.wav` and `sfx.wav` in the work folder).
2. At the slot `publish.py` asks `trending_audio.py` for tracks. It reads Meta's lists (GET /ig_audio: trending music, two
   searches for the subject or channel, original sounds), leaves out what does not fit, scores the rest, listens to the best
   through Meta's preview link (streamed, only the numbers are kept), and offers up to 4.
3. The track goes on the music-free copy with `audio_configuration`. Instagram plays its own licensed song. The caption
   loses the "Music: ... (Pixabay)" line, because that song is not in this version.
4. Meta's copyright check on the container is read before publishing.
5. The result is written to `docs/daily/music-log.json`; reach, views, saves, watch time are added at each insights run.

## If something goes wrong
Best trending track, next trending track, an original sound, other licensed music from the searches, then the
library-music file exactly as before. Music can never stop a Reel. A Reel without a music-free copy is never given a second
track. A refused Trial Reel stays held, with or without music. Before posting, the publisher looks for the same opening line on the
account; after a lost answer it looks again and holds the Reel rather than risk a second copy.

## Off switch
`"enabled": false` in `music.json`, or the repository variable `MUSIC_ENABLED` = `false`. Reels then post with the library-music file.

## Score (starting weights)
Trend 35, relevance 30, emotion 20, performance 10, variety 5. A metric with no data gives its share to the others.
- Trend: place in Meta's list, plus how many of our last 7 daily snapshots had it. Meta gives no play counts; none are claimed.
- Relevance: words in the title, whether it answered a search for the subject, language. 0.3 means no evidence.
- Emotion: measured tempo, energy and brightness against the channel's target. Chart songs have no preview link, so for them it is
  what the artist is known for (the `ARTISTS` guide in trending_audio.py: our judgement, not a statistic).
- Performance: reach of Reels with that track (or artist) against the channel's median, from 2 Reels and 72 hours. Its weight
  grows after 20 finished Reels, to 25% at most.
- Variety: no track twice in 7 days unless it did 30% better than the median.
A Reel doing well does not show that its music did it: subject, hook and slot change too. Treat it as a hint.

## Volume (Meta's scale, 1 to 100)
Voiceover 15 to 85, aimed 5 dB under the voice (Pietro, 31 Dec: "music needs to be louder in the reels"; it was 9.5): about 30 for a pop song, about 75 for a film score, which is recorded far quieter (its loudness is our estimate, `usual_lufs`); trials 1 dB more (`trial_louder_db`; Pietro, 30 Dec: the first trial's music "is clearly not loud enough"). Dialogue 8 to 15, tutorial 5 to 12, text only 30 to 60, cinematic 40 to 80. Inside the range the measured
loudness decides, aiming 10 dB under the voice. Meta does not document the curve; it is read as linear amplitude.

## Limits
- Facebook Login only (our system-user token is). Permissions: instagram_basic, instagram_content_publish.
- No start point: Meta documents no way to choose the part of the song. The first seconds are what we measure.
- Most chart songs come back "not ads eligible": a Reel with one cannot be boosted as an ad. Queue sponsored or promotional
  Reels with `--commercial`, which takes only tracks Meta clears for ads.
- The track is licensed for Instagram. Never copy this version to YouTube, TikTok or Facebook; use the library-music file.

## Checks
`python3 build/trending_audio_test.py` and `python3 build/publish_reel_test.py` offline. Live, posting nothing: publish.yml
mode `music-selftest`.
