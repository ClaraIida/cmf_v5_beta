# How learners think: correction

**Record:** 11 · chat · Phase 2, Step 2.1 · 2026-12-07
**Who:** the researcher (Clara). Replaces the approved block in record 10, which is not rewritten. The AI's first draft in record 10 is unchanged and is still the one shown in the manual design.

## The researcher's correction

> this is not a confusion. the confusion is that the channel water level may not necessilary drop by 3m when the channel does. remove:
>
> - Water depth and water surface. Learners may read a deeper water depth as a higher river. But the water surface is the bed plus the water depth, and deepening moves the bed 3 m down. Water depth is measured from that lower bed, so a water surface at the same height would show 3 m more water depth. Only the water surface shows whether the river rose or fell; water depth alone cannot.

## Block now in force (copy word for word into Section 2 of the manual design)

The removed bullet is replaced by the researcher's confusion, in her words with the spelling corrected.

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
- The channel water level may not necessarily drop by 3 m when the channel
  is deepened by 3 m.
- The water level at the river mouth. Learners may expect the sea to set it.
  This model is given no sea level: the water level just beyond the mouth is
  held at the height of the river bank there (0.0 m), the same in both
  experiments.

The core concept, in my words:
- Deepening a channel increases its flow capacity, lowers the water surface,
  and reduces flooding.
```
