# Glossary of CaMa-Flood tutorial terms

This glossary is shared by all tutorials under `tutorial/`. Each term is given in plain words, in alphabetical order. Values that belong to one tutorial, such as its years or time step, are given in that tutorial's manual, not here.

| Term | Meaning |
| --- | --- |
| Annual maximum discharge | The largest daily discharge at a place in one year, whichever way the water flows |
| Bifurcation | A place where a river splits into two branches; in the model, an extra path that lets water leave a cell besides its main downstream link |
| Catchment (unit catchment) | The land whose water drains to one outlet; each model cell represents one |
| Cell (grid cell) | One square of the model's regular grid; its size depends on the map (for example, 0.25 degrees in `mekong_15min`) |
| Cell center | The middle point of a cell; not the same place as its outlet |
| Channel bifurcation | A bifurcation that is a real side channel, carrying water even at normal flow |
| Channel depth (`rivhgt`) | How deep a cell's river channel is, from its bed to its bank top; above the bank top, water spills onto the floodplain |
| Cold start | Starting a run without a Restart file, from an artificial river state |
| Discharge | The volume of water flowing past a point each second, in m³/s (`outflw`) |
| Downscaling | Spreading a coarse flood result over a finer terrain map to show where the water lies; it is not a new model run |
| Downstream link | The connection from a cell to the cell its water flows into next (`nextxy`) |
| Flooded fraction (`fldfrc`) | The share of a catchment covered by floodwater, from 0 to 1 |
| Floodplain storage | Land beside the river that holds water when the river overflows, like a basin that fills in a flood and drains back slowly |
| Headwater | A cell where a river begins, with no river flowing into it |
| Hydrograph | A graph of discharge through time at one place |
| Input matrix | The file that says how much of each runoff grid cell overlaps each catchment, so runoff reaches the rivers |
| Kinematic Wave | The simpler routing equation, in which water always flows downhill; not expected to represent reverse flow in the same way |
| Local Inertial | The default routing equation; it also uses the slope of the water surface, so it can simulate water flowing backwards |
| Map parameter | A value stored in the river map for each cell, such as channel depth, which the model reads at the start and does not change |
| Namelist | The model's list of settings for one run, in a text file the run script writes (`input_cmf.nam`) |
| NetCDF | A common file format for gridded data that describes its own contents |
| Nonlocal (flexible) link | A downstream link to a cell that is not one of the eight cells around it |
| Outlet | The point where a catchment's river leaves it (`lonlat.nc`) |
| Overland bifurcation | A bifurcation that carries water only when the river rises and spreads across the land |
| Restart file | The river's state written at the end of one run, which the next run starts from, like a saved game |
| Reverse flow | Water flowing against its usual downstream direction; it shows as negative discharge |
| Routing equation | The rule the model uses to move water downstream through the river network |
| Runoff | Water draining off the land into the rivers; the model's input |
| Sensitivity experiment | Two runs that differ in one setting or parameter, compared to see how the model responds to it |
| Spin-up | The first part of a run, while the model's rivers fill up from an artificial start |
| Time step | How far the model moves the water forward in one calculation (`DT`, in seconds); an adaptive time step is shortened when the water moves fast |
| Upstream area (`uparea`) | The area of all the land upstream of a cell; it adds up as rivers join |
| Water depth (`rivdph`) | How deep the water stands in a cell's river channel, from the bed up to the water surface; it changes every day, unlike the channel depth |
| Water-surface elevation (`sfcelv`) | The height of the water surface above sea level; not the same as the water's depth |
