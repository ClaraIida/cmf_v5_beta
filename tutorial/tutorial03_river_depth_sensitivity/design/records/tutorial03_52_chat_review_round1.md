# Record 52 — chat: review round 1, problem list

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 (Step 5.1) |
| Date | 2026-12-08 |
| Kind | chat |
| Who | Chat AI second reading (Step 5.1 prompt); the researcher asked for all to be fixed: "can you fix the list of problems." |
| Related files | `tutorial03_manual.md`; both designs |

## Content

| # | Kind | Section | Problem | Raised by |
| --- | --- | --- | --- | --- |
| 1 | content | designs | The manual design's section blocks use the old numbering and list seven removed exercises; the tutorial design's figure-to-section references are old | Chat AI |
| 2 | content | 10 | "Discharge changed the least, and the water surface and flooding the most" — the water surface is compared in metres, the others in %, so "most" is not shown in comparable units | Chat AI |
| 3 | content | 5 | "Phnom Penh … where the delta starts" and "just south of Prek Kdam, where the Tonle Sap river joins the Mekong" were not checked | Chat AI |
| 4 | content | 10 | The Yamazaki (2025) sentence is the researcher's wording; the agent has not read the paper | Chat AI |
| 5 | wording | 6–9 | Long sentences (over 40 words, three or four numbers each) in the figure discussions | Chat AI |
| 6 | wording | 6 | The discussion repeats numbers printed in Section 2 | Chat AI |
| 7 | wording | 4 | "the two values that make Control what it is" is vague | Chat AI |

Checks made before fixing:
- Problem 3: Tutorial02's `station_map_locations.csv` puts Prek Kdam (Tonle Sap) in cell (60, 93), 104.875°E, 11.875°N; `nextxy_noedge.bin` routes it into the Phnom Penh cell (60, 94), which also receives the main Mekong (upstream area 663,000 km²; Prek Kdam 87,708 km²); `bifprm.txt` has a side channel from the Phnom Penh cell to cell (61, 98). The claim holds for the model's map.
- Problem 4: the paper could not be read (every route redirects to a Springer login page). Left for the researcher to check.
