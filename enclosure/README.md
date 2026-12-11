# Helios shooting-star enclosure

![Assembled two-piece enclosure](renders/assembly.png)

An open-sided cradle and engraved canopy for the 57 × 35 mm PCB. Two curved-ended rails protect the long edges. The front and rear service openings follow the two ribbon latches on opposite PCB faces. The star and its two trails pass through the lid. Both halves can use the same spool.

## Print and assemble

1. Print [one cradle](print/cradle.stl) and [one canopy](print/canopy.stl) at 100%, millimetres. Each STL is oriented exterior down. Start with PLA or PETG, a 0.4 mm nozzle, 0.2 mm layers, three perimeters and no supports. The nominal solid volume of both halves is 11.75 cm³, about 15 g in solid PLA before slicer allowances.
2. Place four M1.6 × 20 mm machine screws through the cradle from the exterior. Lower the unpowered board onto the four tapered supports, with USB-C at the open end opposite the ribbon notches. Use the front-side battery connector and the underside debug connector to distinguish faces. Fit or remove the LCD ribbon from below before tightening the lid.
3. Lower the canopy, aligning the small microphone opening and the two switch openings. Fit four M1.6 nuts; tighten evenly until the board is retained. Check the flex latches and USB cable with the actual mating parts. Use a nonconductive tool through the button openings if needed. Disconnect power before changing ribbons.

| Dimension | Nominal |
|---|---:|
| Assembled plastic envelope | 64 × 43 × 16.8 mm |
| Hole centres | 51.95 × 31.15 mm |
| Printed screw bores / board drills | 2.00 / 1.80 mm |
| Lower / upper clearance from PCB surface to plate | 4.6 / 6.6 mm |
| Face thickness | 2.0 mm |
| Minimum nominal PCB edge to inside of long rail | 0.65 mm |

The long top slots expose both GPIO rows. The upper ribbon notch serves J1; the wider lower notch serves J2. Bottom service windows expose CN1 and J5. The enclosure protects a bare board with optional plug-in cables; the battery, camera module and display panel mount externally.

## CAD and fit evidence

[Assembled STEP](cad/assembly.step) · [Canopy interior](renders/canopy-inside.png) · [Cradle interior](renders/cradle-inside.png) · [Fit check](fit.json)

Run `python3 source/build.py --sculta /path/to/sculta` from a checkout with Sculta 0.4.6 installed. The executable also accepts the supplied .sculta sources directly. Use the individual STLs for slicing; the STEP shows the assembled orientation including the board gap.

The nominal collision check compared meshes from the final KiCad assembly with both printed solids. Some component bodies are package envelopes. The check excludes mating plugs, flex bending, printer shrinkage, and hardware tolerance stacks. Physical fit and thermal testing are pending.
