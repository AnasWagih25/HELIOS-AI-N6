<h1 align="center">HELIOS AI N6</h1>
<p align="center"><strong>An open hardware platform for embedded vision and on-device inference</strong><br>Designed by Anas Wagih</p>
<p align="center"><a href="docs/Helios-AI-N6-Datasheet.pdf">Datasheet</a> · <a href="docs/Helios-AI-N6-Schematics.pdf">Schematics</a> · <a href="hardware/">KiCad sources</a> · <a href="manufacturing/">Manufacturing</a> · <a href="enclosure/">Enclosure</a> · <a href="LICENSE">CERN-OHL-S-2.0</a></p>

<p align="center"><img src="images/helios-hero.png" alt="Helios AI N6 assembled board in perspective" width="680"></p>

| Assembled top | Assembled bottom |
| :---: | :---: |
| ![Helios top assembly](images/assembled-top.png) | ![Helios bottom assembly](images/assembled-bottom.png) |

**Compact hardware release** · Board 96686d6c · Datasheet Rev 09 · 158 placements across both faces.

## What Helios does

Helios brings an STM32N657 with its Neural-ART accelerator, a two-lane MIPI CSI-2 camera input, and a parallel RGB display interface onto a compact eight-layer board. It is designed for camera capture, local inference, and live preview. The target camera is the ST B-CAMS-IMX module with the Sony IMX335. The target display is the Adafruit 1680 800 × 480 panel.

```text
IMX335 camera ── CSI-2 ──> STM32N657 ── RGB565 ──> LCD
                               │
                               ├── Neural-ART inference
                               ├── Shared octal XSPI ──> NOR flash + PSRAM
                               └── USB HS / PDM microphone / motion sensors
```

| Subsystem | Design |
| --- | --- |
| Processor | STM32N657I0H3Q · Arm Cortex-M55 · Neural-ART accelerator |
| Memory | 256 Mbit boot NOR and 512 Mbit PSRAM on shared octal XSPI |
| Camera | Two CSI-2 data lanes and clock on J1 |
| Display | RGB565 on J2 with TPS923610 protected LED boost backlight, programmed by 5 Ω R37 |
| Connectivity | USB-C USB 2.0 HS, SWD and GPIO expansion |
| Audio and sensing | MP34DT05 digital microphone, IMU and magnetometer |
| PCB | 57.00 × 35.00 mm · 8-layer FR-4 · 1.6 mm · ENIG |

The camera and display flexes both enter from the right edge. BOOT0 has a 10 kΩ pull-down at R40. Complete camera paths use four vias per clock leg, three per D0 leg and four per D1 leg. [Camera routing and impedance review](manufacturing/verification/CAMERA-REVIEW.md)

## Assembly and construction

<p align="center"><img src="images/exploded-assembly.png" alt="Exploded Helios assembly showing the PCB and component groups" width="680"></p>

The exploded views show how the PCB, ICs, and connectors fit together. See the datasheet for mechanical drawings, connector orientation, and schematic context. [Component-level exploded view](images/exploded-packages.png)

## Printable enclosure

<a href="enclosure/"><img src="enclosure/renders/case.png" alt="Helios enclosure with two integral button arms and cut-through lettering" width="580"></a>

The 64 × 43 × 16.8 mm case prints in two parts. Integral arms press RESET and USER, and a side opening accepts the battery lead. Upper and lower service openings expose the camera and LCD latches, while four M1.6 through-bolts locate the board. [Print files, renders and assembly guide](enclosure/)

## Project files

| Folder | Contents |
| --- | --- |
| [enclosure/](enclosure/) | Printable case, mechanical CAD, editable scene, renders and fit inspection |
| [hardware/](hardware/) | KiCad PCB, six schematic sheets, project rules and local CAD libraries |
| [docs/](docs/) | Hardware datasheet, schematic PDF and enclosure-design coordinates |
| [images/](images/) | Transparent assembly views |
| [manufacturing/](manufacturing/) | Gerber and drill ZIP, BOM, placement CSV and order notes |

Open [the KiCad project](hardware/Helios%20AI%20N6%20-%20Final.kicad_pro) in KiCad 10. For fabrication, use the manufacturing files together and review the supplier’s 8-layer production stack and assembly orientation. This release is intended for first articles. Link performance at the intended camera and USB rates, rail sequencing, and assembled-board thermal margins require hardware validation.

The onboard LSM6DSL uses I²C address 0x6B. [Arduino motion driver and installation notes](firmware/arduino/)

## Programming

Use the board’s SWD connector and development boot access for initial bring-up. Persistent firmware goes in the external octal NOR. A USB updater requires a compatible bootloader to be provisioned first. The schematic PDF documents the programming connector and boot signals.

## License

The Helios hardware design is released under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal](LICENSE), matching the license marked on the schematic sheets. See [notices](NOTICE.md) for optional model assets.
