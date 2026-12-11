# Helios mechanical references

Top view, USB-C at left. The datum is the upper-left corner of the **overall bounding box**, at KiCad (98.800, 93.930) mm. X increases right and Y increases down. All dimensions are nominal millimetres. The bottom-side coordinates use the same through-board view. Z = 0 at the nominal underside and +1.60 at the top of the board.

- [KiCad board-only STEP](Helios-PCB.step) provides the drilled PCB solid in CAD coordinates (X right, Y up). Use the 1.60 mm ordered finished thickness in your tolerance stack; the native solid represents the modeled board body.
- [1:1 board profile](Helios-profile.svg) contains the true edge centreline and four Ø1.80 mm mounting drills. Import as millimetres, check the overall width reads 57.00 mm, and extrude the board 1.60 mm. The USB projection is part of the profile.
- [Feature origins](Helios-feature-origins.csv) lists 157 fitted component placement origins, modeled Z extremes, four holes and two expansion footprints. A placement origin can differ from the mating face or acoustic port. Model envelopes omit mating plugs, optional headers, wire bend, adhesives, flex and latch swept volumes. Some component models are simplified.
- [Case STEP](../../enclosure/cad/assembly.step) contains both reference case pieces. Its assembled Z is 6.60 mm higher than the board datum used here. [KiCad PCB](../../hardware/) is authoritative for finished pad locations and outline.

Dimensioned views and access directions are in the [datasheet](../Helios-AI-N6-Datasheet.pdf). Use production samples to set mechanical tolerances.
