# Camera routing verification · 96686d6c

Lengths below are planar pad-to-pad PCB copper, summed across the MCU-to-filter and filter-to-J1 sections. Component internals, MCU package delay, via barrels, camera PCB and flex are excluded.

| Lane | J1 to filter per leg (mm) | Filter to MCU per leg (mm) | Total copper per leg (mm) | Total vias per leg | Absolute difference from clock (mm) |
|---|---:|---:|---:|---:|---:|
| CLK | 86.1847 | 24.1520 | 110.3367 | 4 | 0 |
| D0 | 87.7632 | 21.8368 | 109.6000 | 3 | 0.7367 |
| D1 | 84.6534 | 27.8440 | 112.4974 | 4 | 2.1607 |

All J1-to-filter segments use two 0.40/0.20 mm through vias per leg, with P/N track-length differences below 0.001 mm. The ST recommendation of two vias is exceeded when counting the entire path through the filters to the MCU. The on-board clock-to-data copper lengths meet ST’s ±2.54 mm layout recommendation. The full-link 203 mm recommendation includes the external camera cable, whose length and performance have not been verified. [ST AN5967, Table 14](https://www.st.com/resource/en/application_note/an5967-getting-started-with-hardware-development-for-stm32n6-mcus-stmicroelectronics.pdf)

Across the J1-to-filter section, copper with the opposite leg farther than 0.5 mm on the same layer fell from 26.615 to 0.868 mm for D1+ and from 26.179 to 0.763 mm for D1−. This distance screen measures routing geometry. CLK and D0 retain wider-spaced sections detailed in camera-geometry.json. The sampled nominal differential cross-sections span 94.31–101.13 Ω at 1.5 µm mesh spacing. The main D1 inner-layer pair models at 94.94 Ω. The two sampled J1 D1 launch widths model at 101.04 and 101.13 Ω. Actual manufactured impedance requires supplier stackup confirmation and coupon testing. [JLCPCB impedance modeling assumptions](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator)

Native KiCad DRC, unconnected items, schematic parity and ERC each return zero. The source and output hash manifest binds these reports to the three files in the matched camera prototype folder. Physical camera testing remains a prototype bring-up step.
