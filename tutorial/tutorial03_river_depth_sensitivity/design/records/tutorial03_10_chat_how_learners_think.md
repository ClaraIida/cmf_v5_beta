# How learners think: river-depth sensitivity

**Record:** 10 · chat · Phase 2, Step 2.1 · 2026-12-07
**Who:** drafted by the AI as Chat AI at the researcher's request ("can you draft what you think it would be"), corrected and approved by the researcher (Clara). This departs from the guide (Section 4 and Step 2.1: the researcher writes this block). The draft was built only from record 01, the researcher's phrasing from an earlier session ("deepening a channel increases flow capacity and lowers the water surface"), the guide's description of learners, and the code facts in record 07.

## Approved block (copy word for word into Section 2 of the manual design)

```text
# How learners think: river-depth sensitivity

Learners already know:
- Discharge, hydrographs, floodplains, and how a flood wave travels.
- From Tutorials 01 and 02: how to build the model, run a run script, keep
  experiments apart with PROJ, and open NetCDF output.
- That a bigger channel carries more water before it overflows its banks.

What they will expect, correctly:
- A deeper channel holds more water before spilling, so the floodplain floods less.
- Lowering the channel bed lowers the water surface.

The real puzzle of this tutorial:
- How much does the water surface drop compared with the 3 m the bed was lowered,
  and why does that drop change from upstream to near the river mouth?

Likely confusions:
- Channel depth and water depth. Channel depth is the map setting learners
  change: from the bank top down to the bed. Water depth is what the model
  calculates: from the bed up to the water surface. Adding 3 m to the channel
  depth does not add 3 m of water.
- Water depth and water surface. Learners may read a deeper water depth as a
  higher river. But the water surface is the bed plus the water depth, and
  deepening moves the bed 3 m down. Water depth is measured from that lower
  bed, so a water surface at the same height would show 3 m more water depth.
  Only the water surface shows whether the river rose or fell; water depth
  alone cannot.
- The water level at the river mouth. Learners may expect the sea to set it.
  This model is given no sea level: the water level just beyond the mouth is
  held at the height of the river bank there (0.0 m), the same in both
  experiments.

The core concept, in my words:
- Deepening a channel increases its flow capacity, lowers the water surface,
  and reduces flooding.
```

Researcher's approval: "approved, go to step 2.2".

## The researcher's corrections to the first draft

> i think this part is confusing more to be addressed: - Water depth and water surface. The bed drops, so water depth can rise while the water surface falls. " mouth cell's" is weird wording. Core concept: it also reduces flooding.

## The AI's first draft (before corrections)

The researcher asked that this first draft be shown in the manual design under the heading `# AI's assumptions on how learner's think` ("can you add a section in the Tutorial manual where it shows your initial guesses?"; then: manual design, first draft only).

```text
# How learners think: river-depth sensitivity

Learners already know:
- Discharge, hydrographs, floodplains, and how a flood wave travels.
- From Tutorials 01 and 02: how to build the model, run a run script, keep
  experiments apart with PROJ, and open NetCDF output.
- That a bigger channel carries more water before it overflows its banks.

What they will expect, correctly:
- A deeper channel holds more water before spilling, so the floodplain floods less.
- Lowering the channel bed lowers the water surface.

The real puzzle of this tutorial:
- How much does the water surface drop compared with the 3 m the bed was lowered,
  and why does that drop change from upstream to near the river mouth?

Likely confusions:
- Channel depth and water depth. Channel depth is the map setting learners
  change: from the bank top down to the bed. Water depth is what the model
  calculates: from the bed up to the water surface. Adding 3 m to the channel
  depth does not add 3 m of water.
- Water depth and water surface. The bed drops, so water depth can rise while
  the water surface falls.
- The water level at the river mouth. Learners may expect the sea to set it.
  In this model it is held at the mouth cell's bank top (0.0 m) in both
  experiments.

The core concept, in my words:
- Deepening a channel increases its flow capacity and lowers the water surface.
```
