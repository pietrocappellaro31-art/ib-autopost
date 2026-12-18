# Goodwill rebuild: "$100 disappears from profit, but not a dollar leaves the bank" (18 Dec 2026)

Pietro's "Million-View Content Studio" protocol v2.0. Rebuilt from first principles, not modified from the Kinetic
example. Files: `build/studio/goodwill.html` (the 3D scene), `build/studio/film.py` (narration, timing, capture, sound,
mix, checks). Not posted. Version 2 is the delivery; version 1 is kept in `build/out/studio-goodwill/` for comparison.

## Gates

**Research (§4): not done.** I cannot reliably open and play Instagram or TikTok videos from this workspace, so I did not
collect the 30 reference videos or any view counts. Nothing in this document is drawn from them.

**A. Three concepts.**
1. *Physical metaphor.* Value is an object you can break; cash is an object that never moves.
2. *Editorial documentary.* Photography of a deal and a write-down, with custom graphics. Rejected: there are no
   licensed photos of companies or deals in our library, and stock montage is on the prohibited list.
3. *Spatial mechanism.* The three statements as places in one world, linked by a physical exchange.

**Chosen: 1 + 3 in one lit 3D world.** It is the only option that shows the mechanism instead of describing it.

**B. Visual direction.**
- **Brand colours, used by meaning:** red = loss, teal = cash and the add-back, paper and ink for the ledger.
- **Materials:** frosted glass = goodwill (intangible); matte ceramic = net assets, four $100 slabs; banded bills = cash;
  brushed metal = the scale; graphite = liabilities.
- **Light:** a warm key light and a cool rim in a dark act. It warms during the income statement, cools during cash flow,
  and turns to soft daylight for the payoff.
- **Type:** serif figures as hero objects, small letter-spaced sans labels, and the ledger set on paper in perspective.

**C. Style frames:** reviewed three rounds before any motion (black glass, crowded opening, clipped type and ledger
crops were all fixed at this stage). **D/E. Motion and opening tests:** the first 5.6 s and the coin sequence rendered at
final quality and inspected frame by frame; the opening's dead stretch was found and fixed there. **F/G.** Two full renders.

## Script (final)

"Your company just lost a hundred dollars of profit. Not one dollar left the bank. How? / Rewind. You paid five hundred
for a company whose net assets are worth four hundred. The extra hundred is goodwill. / Now goodwill is impaired by a
hundred. No tax deduction, so net income falls a hundred. / But no cash moved. The cash flow statement adds the hundred
back. / Cash: unchanged. / On the balance sheet, goodwill falls a hundred. So do retained earnings. Still balanced. / An
accounting loss isn't always a cash loss. / Share this with a friend who has a superday coming up. Follow for more
videos like this."

**Accuracy:**
- Goodwill is described as the price paid above the value of the net assets, never as proof of overpaying.
- "No tax deduction" is the stated assumption.
- Liabilities are shown as unchanged, all else equal.
- Numbers: $500 = $400 + $100; net income −100; cash flow −100 + 100 = 0; goodwill −100 and retained earnings −100.

## Storyboard (42.7 s)

| Time | Scene | What happens | Sound |
|---|---|---|---|
| 0.0 | Paradox | Frame 0: the glass $100 slab is already cracked on top of the tower; PROFIT −$100 / CASH $0 set in the dark. It shatters at 0.42 s. Then a slow push, the emphasis passes from loss to cash, and a light sweeps the untouched bills | glass fracture, shard impacts from the physics |
| 6.2 | Acquisition | "Rewind": the shards fly back into the slab, and the camera cranes back to reveal it sits on four ceramic $100 slabs. PRICE PAID $500 / NET ASSETS $400 (the slabs glow in turn) / GOODWILL $100. A slow orbit | reverse swell, two soft tones |
| 13.9 | Income statement | The slab cracks again and shatters onto the ledger's top margin; the lines are set in ink: Impairment (100), Tax deduction 0, Net income (100) | fracture, impacts, ink ticks |
| 20.3 | Cash flow (signature) | Camera travels down the paper. The −$100 coin lifts off its line, the +$100 add-back slides in, they meet (squash, light pulse, ripple), and a $0 coin flips up; "Cash 0" is set | slide, slide, metallic clink, warm fifth |
| 25.3 | Cash | The bank, never touched: *Unchanged.* | music only |
| 27.0 | Balance sheet | The scale: goodwill glass shatters off the assets pan, the beam tips, the retained-earnings slice slides off the other pan, and the beam settles level on a damped spring; *Still balanced.* | fracture, creak, airy fall, settle, lock |
| 32.5 | Payoff | The world turns to daylight; the camera returns to the opening frame (loop); the sentence builds word by word; the handle appears; a slow dolly back under the closing ask | music falls away, a soft chord |

## Original vs rebuild

| Original Kinetic example | Rebuild |
|---|---|
| Static dark gradient, 2D shapes | One lit 3D world with shadows, reflections, materials and changing light |
| Numbers fading in on an empty field | The contradiction is an event: glass breaking while the cash sits still |
| Chat panel, rectangles, circles | A real acquisition (tower), ledger on paper, coins, balance scale |
| Captions as the main carrier | The objects and set type carry it; captions are secondary and adapt to the background |
| Follow-button card and end screen | None. The payoff composition and the handle; the spoken share and follow ask stay (Pietro's 14 Dec rule) |
| Same entrance on every element | Physics, rewind, spring settle, coordinated cause and effect |

## Reusable capabilities (build/studio/)

- **Rendering:** real-time 3D in headless Chrome, frame-exact. Any frame renders in any order: `renderAt(t)`, about 0.5 s per frame.
- **Camera:** a continuous camera driven by keyframed shots on custom easing curves.
- **Physics:** a deterministic shatter-and-fall simulation that also supplies sound cues, and plays in reverse (rewind).
- **Typography:** perspective text on surfaces, and type anchored to 3D objects.
- **Timing:** word-timed events from the narration.
- **Captions:** contrast-aware, with figures for spoken numbers.
- **Sound:** synthesised effects (glass, coins, paper, scale) placed by the physics, a music drop at the revelation,
  and the existing ducking and loudness chain.
- **Cover:** rendered from any moment.

## Independent critical review (self-review: no independent reviewer was used)

Version 1 → version 2 fixes, found on the rendered file:
- 0:03.5–0:06: the push swept the tower over both figures.
- 0:07.5–0:13.5: six static seconds.
- 0:16.5–0:20: ledger cropped.
- 0:15–0:20: captions invisible on the paper.
- 0:36.5–0:41.5: dead close.

Remaining in version 2:

| Time | Issue | Kind | Correction |
|---|---|---|---|
| 0:01.5–0:03.0 | After the shards land, 1.5 s with little change | Creative | Start the push 1 s earlier, or let a shard skitter into the light |
| 0:14.4–0:15.2 | Camera passes low over the paper: a white corner fills the foreground | Creative | Arc the move higher |
| 0:17–0:20 | The shard pile dominates the top of the income statement shot | Creative | Fewer, smaller shards on the second break |
| 0:33.0 | Mid-transition frame is a flat grey scale | Creative | Cut on the light change instead of dissolving the world |
| 0:36.5–0:41.5 | The close is calmer than everything before it | Creative | Let the tower's top light up as the sentence lands |
| Whole film | Glass has no refraction (software WebGL); no depth of field or motion blur | Technical | A GPU or Blender render pass |
| Whole film | Narration is the locked synthetic voice HEART; effects judged by measurement, not by ear | Technical | Human or better synthetic narration; a listening pass |

## Score (protocol §24), from the rendered file

| Category | Max | Score | Evidence |
|---|---|---|---|
| Opening | 15 | 11 | Contradiction readable at frame 0, glass breaks at 0.42 s; the push after it is slow |
| Retention and pacing | 15 | 10 | A development every 1 to 3 s in most of the film; two weak stretches above |
| Original visual concept | 15 | 12 | Tower = price, glass = goodwill, coins cancel, scale settles: one coherent, subject-specific world |
| Storytelling and clarity | 10 | 9 | Rewind gives the origin; every number appears where it happens |
| Animation and motion | 10 | 7 | Physics, reverse playback, springs, staggered cause and effect; no motion blur |
| Cinematography, light, composition | 10 | 7 | One continuous camera, semantic light; two awkward transitional frames |
| Typography, colour, art direction | 5 | 4 | Hero figures and set type; ledger readable on a phone |
| Sound and narration | 5 | 3 | Effects tied to physics, music drop at the reveal; synthetic voice |
| Shareability | 10 | 7 | A useful interview answer and a quotable line |
| Technical finishing | 5 | 4 | 1080x1920, 30 fps, H.264 12 Mbps, AAC 48 kHz, −14.0 LUFS, −1.1 dBTP, no clipping, narration recognised word for word |
| **Total** | **100** | **74** | Below the 100 target |

**Rejection conditions:** none applies outright. The closing five seconds are the nearest to "a stretch without
progression".

**Not checked:** listening by ear and watching in real time; analytics (not posted).

**Music:** "Suspense Cinematic" by Leberch (Pixabay; licensed for our platforms). Fonts: ours. All objects and textures
were made in the scene; no stock, no AI imagery.
