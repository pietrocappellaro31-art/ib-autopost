# Glossary sprint: 5 words from a company sale, in the order they happen (teaser, NDA, CIM, IOI, data room)

- Slug for the daily run: sb-gs-sale
- Kind: format trial, glossary-sprint (slot D, 15:30 ET, a Trial Reel)
- Format: #23 "Glossary sprint", 15 to 17 Feb 2027. Suggested: day 2 (16 Feb).
- Family: M&A process (sell-side auction documents and steps)
- Status: ready, not used
- Written: 14 Dec 2026 (UTC), Reel script bank run S7
- Length: see the check's output (50 to 80 words): the five terms take about 18 s, the whole Reel about 30 s
- Suggested set: type-led, each term slams in with its one-line meaning; underneath, a thin process track runs left to right and each term drops onto it in order (a folded one-page teaser with the company name blacked out, a signed NDA, a thick bound book, a bid card marked "non-binding", a vault door labelled DATA ROOM); a 20-second bar and a 1/5 to 5/5 counter on top
- Neighbours: sb-gs-five (day 1) and sb-gs-loans (day 3) share the look. No Reel has walked the sale process.

## Hook (frame 0)

Spoken: "Five words you'll need when a company gets sold. Twenty seconds, no notes."

On screen: `5 terms` / `20 seconds` / `A company sale`

Why this hook: a count, a clock, and a job every analyst will do. Hookscore 81.6 STRONG (14 Dec), up from 47.8 for "Five words from a company sale, in the order they happen"; 13 spoken words.

## Voice-over

| # | Line (spoken) | On screen | Drawn scene and action |
|---|---|---|---|
| 1 | Five words you'll need when a company gets sold. Twenty seconds, no notes. | 5 terms / 20 seconds / A company sale | An empty process track; a "SOLD" sign waits at its far end |
| 2 | Teaser: a short summary of what's for sale, without naming it. | TEASER / What's for sale, no name | A one-pager with the company name blacked out drops onto the track; 1/5 |
| 3 | NDA: the buyer signs it before seeing anything confidential. | NDA / Signed before anything confidential | A pen signs; a padlock clicks; 2/5 |
| 4 | CIM: the long, detailed profile of the business. | CIM / The detailed profile | A thick bound book thuds down; 3/5 |
| 5 | IOI: a first bid. Not binding, just indicative. | IOI / First bid, non-binding | A bid card with "non-binding" stamped on it; 4/5 |
| 6 | Data room: the secure space where buyers dig through the documents. | DATA ROOM / Secure documents for buyers | A vault door opens on rows of folders; 5/5 |
| 7 | So what comes after the data room? Comment, and follow for a new interview question every day. | What comes next? | The track continues past the vault into a blank card marked "?"; follow_ask() in the last shot |

## Close and bonus (asked, not answered on screen)

- Close: what comes after the data room? (Final bids, or letters of intent, then negotiating the definitive agreement; Wall Street Prep's process puts final bids/LOIs at the end of round 2.)
- Bonus comment: why is the teaser anonymous? (The seller doesn't want staff, customers or rivals to learn the company is for sale before buyers have signed NDAs; for the replies.)

## Caption

```text
Glossary sprint: 5 words from a company sale, in the order they happen.

Teaser: a short summary of what's for sale. No name on it.
NDA: the buyer signs it before seeing anything confidential.
CIM: the confidential information memorandum. The long, detailed profile of the business, which still often leaves the name off.
IOI: an indication of interest. A first bid that isn't binding, just indicative.
Data room: the secure space where buyers dig through the documents during due diligence.

Then what? That's your question. Comment what comes after the data room (hint: it's where the bids stop being "just indicative" and start being something the seller can hold you to).

Sources: Datasite (the analyst's quick guide to the sell side), Wall Street Prep (the sell-side process).

Send this to a friend who's starting in M&A this summer.

Follow @investmentbankinginterviews for a new IB interview question, worked out, every day.

Music: <title> by <artist> (Pixabay)
Narration: AI-generated voice; script is our original work.

#investmentbanking #mergersandacquisitions #ibinterview #finance
```

## Bonus comment

Bonus: why is the teaser anonymous? What would the seller lose if the name were on it?

## Sources (opened 14 Dec 2026)

- Datasite, The analyst's quick guide to the sell side: the teaser is "a short summary which describes what's for sale, without actually naming it"; interested parties "will sign a non-disclosure agreement (NDA)"; the CIM is "a more detailed, but just as anonymous profile"; IOIs are "not legally binding"; the documents go to buyers in "your secure space: the data room". https://www.datasite.com/en/resources/insights/the-analysts-quick-guide-to-the-sell-side
- Wall Street Prep, The sell-side M&A process: round 1 exchanges NDAs and distributes the CIM, then "non-binding indications of interest"; round 2 sets up the data room and due diligence, then "final bids/letters of intent (LOI)"; then negotiations and signing. https://www.wallstreetprep.com/knowledge/sell-side-process/
- "Often leaves the name off" in the caption follows Datasite's "just as anonymous"; processes differ, so it is not said as always.

## Numbers check

`python3 docs/scripts/bank/checks/sb-gs-sale.py`
