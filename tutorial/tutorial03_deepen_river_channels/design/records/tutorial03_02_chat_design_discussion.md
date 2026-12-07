# Record 02 — chat: design discussion

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_deepen_river_channels` |
| Phase | 1 |
| Date | 2026-12-03 |
| Kind | chat |
| Who | Agent AI (Chat AI role) |
| Related files | record 01 |

## Content

Questions raised and answers (drafted; researcher to confirm):

- How to deepen: edit the finished map (+3 m on every river cell) or change the formula offset `HO`? Chose the map edit: the shared map stays unchanged and the change is the same everywhere. Rejected `HO = 3.0`: it rewrites the shared map, and the 1 m minimum makes it add less than 3 m to small rivers.
- Which run settings: reuse the existing run script; the two experiments differ only in `PROJ` and `RIVHGT`.
- Sites, flood day, study area: keep the simple rules in `a01_analyze_outputs.py` and label them provisional (decisions 2–4 in the design's A.2).
