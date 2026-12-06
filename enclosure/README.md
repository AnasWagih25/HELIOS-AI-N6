# HELIOS AI N6 · Vented enclosure

A 76 × 46 mm enclosure for the final eight-layer Helios board. The chassis holds the electronics. Swap the lid to change cooling. A smiling sunrise sits on the upper LCD service cover. Seven rounded rays and two horizon lines are raised from the cover; small rounded stars sit alongside the HELIOS lettering on both lids. Low side inlets stay open on a flat desk.

![Assembled Helios AI N6 with the sunrise cover](renders/Helios-sunrise.png)

[Printable STL files](print/) · [STEP solids](cad/) · [Editable Blender scene](source/Helios%20enclosure.blend) · [Assembly inspection PDF](inspection/Helios%20enclosure%20inspection.pdf)

| Exploded assembly | Optional fan lid |
| --- | --- |
| ![Board, chassis and service covers](renders/Helios-exploded.png) | ![Case with external fan](renders/Helios-with-fan.png) |

| Dimension | Model value |
|---|---:|
| Closed height including sunrise face, excluding screw heads | 20.78 mm |
| Outside corner radius | 5.50 mm |
| Nominal wall / floor / main lid thickness | 2.10 / 2.00 / 2.40 mm |
| PCB underside above case bottom | 9.00 mm |
| PCB hole spacing, horizontal × vertical | 60.72 × 28.78 mm |
| Four PCB holes / standoff outside diameter | 2.54 / 4.60 mm |
| Nominal clearance over tallest modeled component, CN2 | 1.31 mm |
| Nominal clearance under lowest modeled component, J4 | 1.92 mm |

## Print and assembly

Print **01-chassis**, **either 02-passive-lid or 03-fan-lid**, **04-camera-service-cover**, and **05-LCD-service-cover**. The covers fit both cooling configurations. Import the STL files separately in millimetres and drop each to the bed. The STEP files use assembled coordinates. The Blender file and Python generator are the editable sources.

The starting profile assumes a 0.4 mm nozzle, 0.20 mm layers, four perimeters and PETG. The chassis prints floor-down. Check bridges above the side slots, particularly the 21.6 mm display slot, and remove supports completely from each ribbon exit. The lid has two internal screw bosses under its service cover. Support the lid underside locally if printing with the lettering up. Print the LCD cover flat, sunrise facing up. The sun, rays and horizon rise 0.60 mm, with another 0.40 mm for the eyes and smile. The narrowest new facial stroke is 1.10 mm. The relief prints directly on the surface beneath it. Single-colour printing works; for the illustrated colours, change filament at the start of the sun relief and again at the first layer of the face. Use the sliced layer preview to select the transitions. Turn the camera cover countersink-up. Clean every ribbon-contact edge. The service covers have 0.25 mm of lateral clearance per side; adjust first-layer compensation to suit the printer. Check the 1.70 mm screw pilots on a scrap print.

1. Seat the board on its four pillars. Centre the connector faces in their openings before tightening the four M2 × 6 mm board screws. Use heads up to 4 mm in diameter and tighten gently into the printed pilots.
2. Fit the lid with four M2 × 6 mm low-profile screws. The lid clearance holes are 2.40 mm with 4.15 mm diameter × 0.95 mm counterbores.
3. Install the ribbons through their respective service openings as described below. Secure each cover with **two M2 × 4 mm, 90° flat-head screws**. The head seats are sized for approximately 4 mm diameter heads. Check the screw length and head seating on the first print. The battery pack, display and camera module mount externally.

## Ribbon changes with the PCB installed

Disconnect USB and the battery. For the **LCD**, lift the small top cover using the round fingernail notch. For the **camera**, support the case face-down and open the small underside cover. Each cover has its own two screws. The camera cover’s two posts sit beyond the ends of the service opening with 1.30 mm nominal clearance. The side-wall ribbon slot stays in place when its cover is removed.

Through the open window, identify the movable locking bar on the connector. Gently rotate it open evenly, feed the reinforced ribbon end through the side slot and into the connector in its contact orientation, then close the bar evenly. Guide the stiffener by hand or with a blunt nonconductive tool and leave the flex relaxed. For removal, open the lock before withdrawing the ribbon straight along its insertion axis. Check the exact connector's handling instructions before operating a new assembly. The CAD test covers access to both ends and the middle of each bar. Finger size, actual latch travel and installed cable stiffeners still require a first-article test.

| Interface | Case opening | Access detail |
|---|---:|---|
| USB-C | 10.4 × 4.6 mm throat | 13.6 × 6.8 mm recessed pocket for the cable moulding |
| J1 camera flex | 12.5 × 1.7 mm | Lower edge slot and 10.2 × 14.9 mm service window in the floor |
| J2 LCD flex | 21.6 × 1.8 mm | Upper edge slot and 12.8 × 26.4 mm service window in either lid |
| J3 microSD | 12.5 × 2.4 mm | Central 8.6 mm wide thumbnail relief below the card for extraction |
| J4 audio | 10.0 mm throat, 11.8 × 10.8 mm entrance | Smooth flared entrance. A 9 mm cylindrical housing clears the 5.445 mm reach to the jack face |
| CN1 debug | 8.0 × 2.76 mm | Lower service plug opening; the board footprint marks its 3D envelope provisional |
| CN2 battery | 8.9 × 6.5 mm | Separate upper service plug opening |
| SW1, SW2 and MIC1 | Individual lid openings | Straight tool access to buttons and an acoustic opening over the microphone |


Sidewall dimensions are nominal CAD sizes. Cable mouldings, flex shoulders, connector placement tolerances and printed aperture shrinkage affect real mating. Test both actual ribbon ends and a full microSD insertion/removal cycle. The internal expansion and solder pads remain accessible by removing the main lid. Tall expansion headers and an internal battery pack fall outside the modeled assembly.

## Cooling

Start with the passive lid. The camera, inference, memory traffic, display and charging can all contribute to sustained heating. Measure a closed, fully assembled unit at the highest intended ambient temperature, running the real workload until temperatures settle. Record MCU temperature with a calibrated method, ambient temperature, sustained throughput and any thermal resets or errors. Compare against the operating limits for the fitted part and the design temperature margin. The present check is mechanical. It establishes neither steady-state junction temperature nor acoustic performance. [ST thermal design guidance](https://www.st.com/content/st_com/en/technical-documents/an5036-guidelines-for-thermal-management-on-stm32-mcus-and-mpus-stmicroelectronics.html) · [STM32N657 datasheet](https://www.st.com/resource/en/datasheet/stm32n657i0.pdf)

The optional lid accepts an **external 25 × 25 mm fan on a 20 × 20 mm mounting pattern**. It has four 2.45 mm holes and a separate lead exit. The render illustrates an 8 mm fan and a finger guard. Verify the chosen fan's hole spacing, supply, connector, guard and screw stack before purchase. Fit M2 fasteners with washers as needed and low-profile nuts beneath the lid. Keep protruding hardware and the lead clear of the PCB. Power the fan from a separately rated supply for testing. The acoustic inlet is close to the fan, so evaluate microphone noise with it running.

## Digital verification

The final hardware source was the board with SHA-1 4e9cf18d301be075872fbf566a65d372ad0e5c3f. KiCad exported the assembly with its installed component models using an XY origin of 132.265, 111.855 mm. The fit check compared the meshes in their assembled positions against the chassis, both lids and the two service covers. The board and pad surfaces contact their supports at nominal height. Those contacts clear with a 0.05 mm lift. No component mesh intersected the shell. The print meshes each form one closed, oriented shell. These checks cover nominal CAD geometry. A physical print, connector insertion tests, microphone test and thermal soak remain outstanding.

The Blender scene opens with the passive lid visible. Unhide the fan lid and hide the passive lid to switch versions. The exploded render uses the current KiCad assembly, including its available proxy models. The fan and guard in the separate view illustrate purchased accessories.


## Design files

The [render gallery](renders/) includes both lid designs, the single-colour finish, USB-C opening, and open ribbon hatches. The [inspection folder](inspection/) includes straight-on port views and the [nominal fit results](inspection/fit-check.json).

To regenerate the solids, run these commands from this enclosure directory with Blender 5.2 and Python 3. The generator reads the included board datums. Its lettering uses DIN Alternate Bold when available. The checked-in geometry preserves the release lettering.

```sh
blender -b -P source/build.py -- build
python3 source/export_step.py build build
```

The STEP exports are faceted solids in assembly coordinates. For design changes, start with the [Blender generator](source/build.py). To repeat the assembly check, export the [released PCB](../hardware/Helios%20AI%20N6%20-%20Final.kicad_pcb) to GLB with the XY origin above, then run `blender -b "build/Helios enclosure.blend" -P source/check_and_render.py -- /path/to/board.glb build`.

Designed by Anas Wagih. [Hardware licence](../LICENSE)
