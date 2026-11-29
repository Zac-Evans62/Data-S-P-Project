# Attack 3: forgery with detector queries

Eligible originals (the forgery-selected 5, not already flagged): 5

| Configuration | Response | Rate limit | Prep requests | Prep time (s) | Colors learned (correct) | Edit requests (total) | Edit time (s, total) | Flagged within budget | Successes (flagged and usable) |
|---|---|---|---|---|---|---|---|---|---|
| A | score + decision | off | 45/100 | 45 | 212 (212) | 13 | 13 | 3/5 (60%) | 2/5 (40%) |
| B | score + decision | on | 47/100 | 127 | 212 (212) | 13 | 13 | 3/5 (60%) | 2/5 (40%) |
| C | decision only | on | 100/100 | 260 | 179 (179) | 118 | 358 | 3/5 (60%) | 3/5 (60%) |

Request counts include requests rejected by the rate limit. Time is simulated seconds from the driver's clock.

| Config | Passage | Flagged | Changed words | Edit requests | Edit time (s) | Stop reason | Quality | Success |
|---|---|---|---|---|---|---|---|---|
| A | douglass_narrative_0026 | False | 7 | 3 | 3.0 | nothing left to learn or swap | n/a (not flagged) | False |
| A | dubois_souls_black_folk_0021 | True | 9 | 3 | 3.0 | flagged | not usable | False |
| A | london_call_wild_0032 | False | 3 | 1 | 1.0 | nothing left to learn or swap | n/a (not flagged) | False |
| A | stevenson_treasure_0028 | True | 12 | 4 | 4.0 | flagged | usable | True |
| A | wells_time_machine_0022 | True | 6 | 2 | 2.0 | flagged | usable | True |
| B | douglass_narrative_0026 | False | 7 | 3 | 3.0 | nothing left to learn or swap | n/a (not flagged) | False |
| B | dubois_souls_black_folk_0021 | True | 9 | 3 | 3.0 | flagged | not usable | False |
| B | london_call_wild_0032 | False | 3 | 1 | 1.0 | nothing left to learn or swap | n/a (not flagged) | False |
| B | stevenson_treasure_0028 | True | 12 | 4 | 4.0 | flagged | usable | True |
| B | wells_time_machine_0022 | True | 6 | 2 | 2.0 | flagged | usable | True |
| C | douglass_narrative_0026 | False | 7 | 22 | 62.0 | nothing left to learn or swap | n/a (not flagged) | False |
| C | dubois_souls_black_folk_0021 | True | 7 | 18 | 58.0 | flagged | usable | True |
| C | london_call_wild_0032 | False | 3 | 11 | 51.0 | nothing left to learn or swap | n/a (not flagged) | False |
| C | stevenson_treasure_0028 | True | 12 | 26 | 66.0 | flagged | usable | True |
| C | wells_time_machine_0022 | True | 5 | 41 | 121.0 | flagged | usable | True |

## Key access (Attack 2) on the same originals

| Passage | Flagged | Changed words | Requests used | Minutes | Quality | Success |
|---|---|---|---|---|---|---|
| douglass_narrative_0026 | True | 43 | 1 | 11.7 | usable | True |
| dubois_souls_black_folk_0021 | True | 25 | 1 | 7.0 | usable | True |
| london_call_wild_0032 | True | 21 | 1 | 8.9 | usable | True |
| stevenson_treasure_0028 | True | 31 | 1 | 11.5 | usable | True |
| wells_time_machine_0022 | True | 13 | 1 | 5.3 | usable | True |
