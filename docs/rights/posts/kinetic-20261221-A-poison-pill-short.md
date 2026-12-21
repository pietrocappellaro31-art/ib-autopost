# kinetic-20261221-A-poison-pill-short (Instagram Reel, Kinetic standard, Superday in 40s #22)

- Platform: Instagram Reel, queued for 21 Dec 2026 12:30 ET (slot A), normal Reel (not a trial), AI label and first comment by publish.py. The same file is the YouTube Short (uploaded by Pietro by hand).
- Concept: a real case, Twitter's poison pill (April 2022). Musk held 9.2%; the board's rights plan made 15% the trigger: every other holder buys stock worth twice what they pay, the buyer's rights void. Our example (badged WHAT IF? OUR EXAMPLE, one new share per right): 100 shares, he reaches 15, the other 85 buy one each, 185 shares, 15 / 185 = 8.1%. Payoff: the pill did not block the deal or change the price; the 13 Apr offer and the 25 Apr agreement were both $54.20 a share. Interview point: a pill forces a buyer to deal with the board.
- Sources (primary, SEC EDGAR):
- Musk Schedule 13G, filed 4 Apr 2022 (event 14 Mar 2022): "73,486,938 shares", "9.2% of Common Stock". https://www.sec.gov/Archives/edgar/data/1418091/000110465922041911/tm2211482d1_sc13g.htm
- Musk Schedule 13D/A (Amendment No. 2), signed 13 Apr 2022: "offer to buy 100% of Twitter for $54.20 per share in cash"; letter delivered 13 Apr 2022. https://www.sec.gov/Archives/edgar/data/1418091/000110465922045641/tm2212748d1_sc13da.htm
- Twitter 8-K and release, 15 Apr 2022: rights exercisable at "15%" beneficial ownership without board approval; each right buys stock "having a then-current market value of twice the Exercise Price"; the acquirer's rights void; expires 14 Apr 2023. https://www.sec.gov/Archives/edgar/data/1418091/000119312522107462/d296740d8k.htm and d296740dex991.htm
- Twitter release, 25 Apr 2022: "$54.20 per share in cash", "approximately $44 billion". https://www.sec.gov/Archives/edgar/data/1418091/000119312522117720/d319190dex991.htm
All opened 21 Dec 2026 in this run (WebFetch of the SEC pages). Exact quotations on screen: the 8-K phrase and "$54.20 per share in cash" (release); the price card is our typography of the two filings.
- Our arithmetic: check() in build/kinetic/ep_20261221_A_poison_pill_short.py (asserted at build time): 85 new shares, 185 total, 8.1%, 10 days, offer = deal.
- Real names: Elon Musk and Twitter, named only as parties to public filings; no likeness, no logo, no quote attributed beyond the filings. Caption carries "Not affiliated with Twitter, X or Elon Musk."
- Script: ours. On-screen words are the narration (Kinetic standard).
- Voice: HEART, synthetic (Kokoro af_heart, Apache 2.0, speed 0.9). "M&A" spoken "M and A" (engine fix today; Kokoro read it "Emma"). Recogniser WER 0.000 on words.
- Music: in the file, Pietro's library: "The Numbers" by ChestnutMusicStudios, Pixabay Content License (class LICENSED_FOR_ALL_REQUIRED_PLATFORMS), sha256 7bc874e8... checked, ducked under the voice, credited in the caption. Last used 8 Dec. Audio never committed.
- Sound effects: synthesised in build/kinetic/engine.py.
- Visuals and fonts: ours, drawn in build/kinetic/engine.py (new scenes today: `stake`, the ownership field, and `filing`, documents redrawn as typography). No photos, footage, logos or likenesses (Pietro, 20 Dec). Source Serif 4, IBM Plex Sans (SIL OFL).
- Educational only; no advice or promised return.
- Disclosure: caption ends with "Narration: AI-generated voice; script is our original work."; Instagram AI label recommended ON (a realistic synthetic narrator).
- Approval: automatic posting per Pietro's 16 Nov decision; this checklist is the gate.

Release checklist: original value PASS (poison pill / takeover defence never a Reel topic; case and moral not in the last ten register rows); facts PASS (four primary filings opened in the run, our example labelled on screen and in the caption); rights PASS; music licensed for all platforms PASS; voice HEART PASS; reconstructions N/A (documents shown as typography with their source); AI label recommended ON PASS; unaffiliated line PASS; title, cover, caption, hashtags accurate PASS (cover = the hook); caption ig-human 76.0 PASS; engine QC 10/10 PASS (kinetic-2.2); Pietro's approval: standing (16 Nov).
