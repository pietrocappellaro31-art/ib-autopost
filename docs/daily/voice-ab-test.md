# Reel voice test: EMMA vs HEART (4 Dec 2026 to 3 Jan 2027)

Pietro, 3 Dec: "Test both Emma and Heart and then you will see which one goes more viral and decide the right one in the
next month." Two Reels a day; `build/voice_clone.reel_voice(date, slot)` gives them different voices and swaps the slots
every day (4 Dec: A 12:30 EMMA, B 18:00 HEART; 5 Dec the reverse; and so on), so each voice gets both times equally.

Each run adds a row once the Reel has been up 48 hours (Graph API insights: plays/views, reach, avg watch time, likes,
comments, saves, shares, follows if available). Compare on reach and average watch time per voice, by slot, at the end
of the month, and tell Pietro which voice won and by how much (never call it before 3 Jan unless the gap is very large and
he asks).

| Date | Slot | Slug | Voice | Views | Reach | Avg watch (s) | Saves | Shares | Follows |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | A (12:30) | w5-exchange-ratio | EMMA | 174 | 139 | 4.4 | 1 | 0 | not available (API: follows not supported for Reels) |
| 2026-12-04 | B (18:00) | w5-ni-ebitda | HEART | 1670 | 1394 | 16.4 | 13 | 4 | not available (API: follows not supported for Reels) |
| 2026-12-05 | A (12:30) | w6-capex-value | HEART | 79 | 51 | 6.0 | 1 | 0 | not available (API: follows not supported for Reels) |
| 2026-12-05 | B (18:00) | w6-lbo-price | EMMA | 1636 | 1421 | 10.5 | 16 | 5 | not available (API: follows not supported for Reels) |
| 2026-12-06 LATE | A (posted 23:51 ET, not 12:30) | w6-comps-deals | EMMA | 1296 | 1154 | 9.6 | 5 | 3 | not available (API: follows not supported for Reels) |
| 2026-12-06 LATE | B (posted 23:43 ET, not 18:00) | w6-ev-raise | HEART | 1631 | 1388 | 12.4 | 13 | 3 | not available (API: follows not supported for Reels) |
| 2026-12-07 | A (12:30) | w7-pre-post | HEART | 1429 | 1211 | 10.6 | 13 | 8 | not available (API: follows not supported for Reels) |
| 2026-12-07 | B (18:00) | w7-covenant | EMMA | 1333 | 1131 | 11.6 | 12 | 4 | not available (API: follows not supported for Reels) |
| 2026-12-08 | A (12:30) | w7-cost-sales | EMMA | 1250 | 1086 | 10.4 | 8 | 1 | not available (API: follows not supported for Reels) |
| 2026-12-08 | B (18:00) | w7-convertible | HEART | 1308 | 1136 | 11.7 | 20 | 0 | not available (API: follows not supported for Reels) |
| 2026-12-09 | A (12:30) | w7-who-gets-paid | HEART | 1226 | 1073 | 9.0 | 6 | 1 | not available (API: follows not supported for Reels) |
| 2026-12-09 | B (18:00) | w7-liq-pref | EMMA | 148 | 125 | 7.2 | 0 | 0 | not available (API: follows not supported for Reels) |
| 2026-12-10 | A (12:30) | w7-pik-note | EMMA | 144 | 129 | 5.2 | 0 | 0 | not available (API: follows not supported for Reels) |
| 2026-12-10 | B (18:00) | w7-nol-tax | HEART | 1739 | 1512 | 21.4 | 7 | 1 | not available (API: follows not supported for Reels) |
