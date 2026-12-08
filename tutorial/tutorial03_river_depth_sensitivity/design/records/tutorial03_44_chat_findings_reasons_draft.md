# Record 44 — chat: reasons added to the findings, AI draft

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (revision to the new guide, record 42) |
| Date | 2026-12-08 |
| Kind | chat |
| Who | Chat AI, at the researcher's request ("use Yamazaki 2025 and update the tutorial now"); awaiting the researcher's approval |
| Related files | approved findings (record 32); numbers: records 28 and 43 (`ex09`, `ex11`); model relations: record 07 |

## Content

The approved findings (record 32) stay as they are. Under the new guide (Step 3.4, Section 5 "Explain the hydrology, from what supports it"), each gets a reason where the model's relations, other outputs of the run, or basic hydrology support it. Added sentences are marked **[new]**; what each rests on is in brackets.

### Section 7 — Figure 1

- Finding 1 **[new reason]:** the depth rule gives a deeper channel to a river that carries more water, max(1.0 m, 0.1 × √Q), so only rivers with a long-term mean discharge above 100 m³/s are deeper than 1.0 m. [map tool rule, record 07]
- Finding 4 **[new]:** with the same width and length, a channel holds water in proportion to its depth before it spills, so a 1.00 m channel made 4.00 m deep holds four times as much, and the 10.85 m channel about 28 % more. [model relation: channel storage = length × width × depth, `cmf_ctrl_maps_mod.F90` line 1061, record 07]

### Section 8 — Figure 2

- Finding 1 **[new reason]:** at Vientiane, discharge and water depth hardly change over 2000 (yearly mean discharge 5,055 m³/s in both experiments; water depth 0.09 m higher on average), so the water surface drops almost as much as the bed: with the same water on the same slope, the river flows at about the same depth. [record 28; `ex09_yearly_mean_discharge`; basic hydrology]
- Finding 3 **[new reason]:** at Phnom Penh and Can Tho the water depth is 2.43 m and 2.74 m higher on average over 2000: on the flat lowland the water level is held up by the water downstream, so the lower bed fills with water instead of the water surface falling by 3 m. [record 28; basic hydrology (backwater on a gentle slope)]. Whether the level held at the river mouth is what holds the water up stays an open question.

### Section 9 — Figures 3 and 4

- Finding 3 **[new reason]:** the water surface is lower almost everywhere because the bed is 3.00 m lower and the water depth rises by at most 3.19 m on the flood day. [relation water surface = bed + water depth; record 28]
- Finding 5 **[new]:** over 2000, about a quarter more water passes Can Tho in Deep Channel (yearly mean discharge 9,265 m³/s → 11,534 m³/s, +24 %), but 0 % more at Vientiane and 2 % more at Phnom Penh. Both experiments get the same runoff, so this water must reach the sea another way in Control, along another branch of the delta; which branch is an open question. [`ex09_yearly_mean_discharge`; water balance]

### Section 10 — Figures 5 and 6

- Finding 1 **[new reason]:** less of the delta study area floods because the deeper channels hold more water before it spills onto the floodplain. [model relation, record 07]
- Finding 2 (faster shrinking after the peak): no reason added; the run does not show why.

### Section 11 — summary (new finding)

- **[new]** Over 2000 and the whole map, deeper channels change discharge least and flooded area most: the mean discharge of all cells rises 2 % (493.79 m³/s → 501.55 m³/s), the mean water surface drops 2.37 m, and the mean flooded area falls 30 % (37,582 km² → 26,125 km²). [`ex11_whole_map_over_2000`]
- Linked to Yamazaki (2025), in the researcher's own wording from her modified manual: "a model's channel depths are better checked against water levels or flood extent than against discharge alone". [the agent has not read the paper; the wording is the researcher's]
