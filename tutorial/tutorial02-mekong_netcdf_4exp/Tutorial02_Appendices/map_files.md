# Map files

Appendix to Tutorial02 [Part A](../Tutorial_02_Manual_Part_A.md) and [Part B](../Tutorial_02_Manual_Part_B.md).

## Map files the model reads

Each model run reads the same nine files from `map/mekong_15min/netcdf/`, one for each property CaMa-Flood always needs to route water. Each is named on its own line of the namelist (the model's list of settings) in `mek_default.sh`:

| What the model needs | Namelist setting | File |
| --- | --- | --- |
| Where water goes: the next cell downstream | `CNEXTXY` | `nextxy_noedge.nc` |
| Catchment area (m²) | `CGRAREA` | `ctmare.nc` |
| River length inside the catchment (m) | `CRIVLEN` | `rivlen.nc` |
| Distance to the next catchment downstream (m) | `CNXTDST` | `nxtdst.nc` |
| Height of the channel top (m) | `CELEVTN` | `elevtn.nc` |
| River width (m) | `CRIVWTH` | `rivwth_merit.nc` |
| River channel depth (m) | `CRIVHGT` | `rivhgt.nc` |
| Channel roughness, which slows the flow | `CRIVMAN` | `rivman.nc` |
| Floodplain shape: how water spreads once the channel is full | `CFLDHGT` | `fldhgt.nc` |

The other files in the folder are optional. `bifprm.nc` lists the bifurcation paths; the script always names it (`CPTHOUT`), but the model reads it only when bifurcation is switched on (`LPTHOUT`, [Part A Section 4](../Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)). `uparea.nc`, `lonlat.nc`, and `bsncol.nc` are not named in the namelist; the figure scripts use them.

## Map files behind Figure 1

For each panel of Figure 1, the table lists the map files it uses and what they control in the picture:

| Panel | Map files | What they control in the figure |
| --- | --- | --- |
| 1a | `uparea.nc` | Cell colors (drainage area) |
| 1b | `uparea.nc`, `nextxy_noedge.nc` | Cell colors and the downstream links between cell centers |
| 1c | `nextxy_noedge.nc`, `lonlat.nc`, `bsncol.nc`, `bifprm.nc`, 1-minute `catmxy` | Outlet positions, main-channel and bifurcation arrows, river-basin colors |
| 1d | 1-minute `catmxy`, `uparea.nc`, `lonlat.nc`, `nextxy_noedge.nc`, `bifprm.nc` | Pixel assignment to catchments, outlets, links, and bifurcation paths |
