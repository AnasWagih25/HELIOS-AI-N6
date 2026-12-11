# Helios AI N6 enclosure

![Released case with the Helios board installed](renders/case.png)

A two-piece case for the 57 × 35 mm Helios. The lid carries two flexible button arms, cut-through lettering, separate header windows and a side entrance for the battery lead. The narrow camera ribbon enters above the board and the wide display ribbon enters below it.

## What to print

| Quantity | File | Orientation |
| --- | --- | --- |
| 1 | [Canopy STL](print/canopy.stl) | Exterior lettering against the build plate |
| 1 | [Cradle STL](print/cradle.stl) | Flat exterior against the build plate |

Use millimetres and 100% scale. If you printed the black cradle from revision c60732c, only the purple canopy needs reprinting. The gallery shows a purple canopy and a black cradle. Start with PETG, a 0.4 mm nozzle, 0.20 mm layers and three perimeters. Inspect the first layer in the slicer. Both button slots and the small stencil letters must remain open. Keep support out of the flexure slots. The nominal outer dimensions are 64 × 43 × 16.8 mm.

## Assembly

1. Gather four M1.6 × 20 mm machine screws and four M1.6 nuts. With power disconnected, pass the screws through the cradle from below.
2. Lower the PCB onto the four supports. The slim camera connector J1 and battery connector CN2 face up. The wide display connector J2 faces the cradle. Align all four holes before placing the lid.
3. Feed the display flex through the underside service opening and the camera flex through the upper opening. Open each latch, seat the flex squarely with the contacts oriented for its connector, then close the latch. Leave slack for servicing.
4. Lower the canopy and fit the nuts. Tighten evenly until retained. Check for PCB bow and for button preload. Insert the battery lead horizontally through the side opening; verify lead polarity against CN2 pin 1 (VBAT) and pin 2 (GND).

![Upper header and press tips](renders/top.png)

## Views with the board installed

![Six orthographic views, installed assembly and ribbon connector close-ups](renders/service-views.jpg)

[Top](renders/top.png) · [Underside](renders/underside.png) · [USB end](renders/left.png) · [Ribbon end](renders/right.png) · [Battery side](renders/north.png) · [Opposite side](renders/south.png)

## Operating the buttons

With USB-C on your left and the lettering upright, **press the left end of the upper arm beside RESET** to assert the MCU reset. **Press the right end of the lower arm beside USER** for the application input. The labeled areas belong to the fixed lid. Each moving tip pushes its switch through a tapered internal boss. USER behavior is defined by the installed firmware.

On the first print, disconnect power and use a continuity meter across each switch’s normally open contacts. Both must be open at rest. Press either arm, verify closure, then release and verify it opens again while the other switch stays open. The modeled gap is 0.31 mm before contact and the travel stop has 0.70 mm nominal clearance. Actual feel depends on print dimensions and screw tension.

[Button close-up](renders/legends.png) · [Battery entrance](renders/battery-side.png) · [Inside the lid](renders/canopy-inside.png) · [Inside the cradle](renders/cradle-inside.png)

## Designing a different case

Use the [board profile and feature coordinates](../docs/mechanical/), the [two-piece STEP assembly](cad/assembly.step) and the [hardware datasheet](../docs/Helios-AI-N6-Datasheet.pdf). Hole centres are 51.95 × 31.15 mm apart. PCB drills are Ø1.80 mm; printed case bores are Ø2.00 mm. The upper header window is 30.95 × 4.15 mm, the lower one 41.11 × 4.15 mm, and the revised battery rail relief is 11.20 mm wide.

## Plug and ribbon access

The USB end is open between the face plates. A 13.50 × 7.50 mm rectangular gauge clears the case up to the socket face. The battery entry clears a 9.00 × 6.50 mm gauge up to the JST header, with more than 8 mm of straight travel outside the mouth. Cable overmoulds and strain reliefs vary.

Approach the centre of the camera latch from the open right edge, angling your fingertip toward the middle of the bar. Turn the board over and approach the centre of the LCD latch from the open end of the underside recess. Lift the actuator with a fingernail, slide the flex parallel to the PCB and press the bar closed evenly. The [case fit report](fit.json) records clearance for a 16 mm diameter gauge following each angled approach, 5.50 mm above the PCB for the camera latch and 6.00 mm below for the LCD. All 157 fitted component meshes clear the case at rest. These are CAD checks. Verify seating, latch feel and print shrinkage with your cables on a first print.

[USB end](renders/usb-end.png) · [Battery entry](renders/battery-side.png) · [Camera latch](renders/camera-service.png) · [LCD latch](renders/display-service.png) · [Underside](renders/underside.png)

The camera, display and battery mount externally.

Rebuild using Sculta 0.4.6 and Python 3 from this directory:

```sh
python3 source/build.py --sculta /path/to/sculta
```
