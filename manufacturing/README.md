# Helios AI N6 · Fabrication and assembly

KiCad source revision 96686d6c. The three upload files describe the 57.00 × 35.00 mm board with TDK TFM252012ALVA4R7MTAA at L6 and Stackpole CSRT1206FT5R00 at R37. Both are fitted. The board assembly contains 158 parts, including U2. The LCD panel and camera module are external accessories.

## Upload sequence

1. **PCB file:** upload `Helios-AI-N6-Gerbers-and-drills.zip` as one file. Select five single boards, eight-layer FR-4, 1.6 mm, 1 oz outer and 0.5 oz inner copper, ENIG, black mask and white silk. Select the 0.20 mm minimum drill option for the 0.40 mm via lands. Match the filled/capped treatment at solderable via-in-pad locations to the Gerber mask openings. Request final production-file confirmation.
2. **Controlled impedance:** select JLC08161H-3313 and ±10% (±5 Ω for 50 Ω). The seven dielectric spacings from top to bottom are 0.0994 / 0.1000 / 0.3568 / 0.3000 / 0.3568 / 0.1000 / 0.0994 mm. The supplier stack drawing uses 0.1164 + 0.1240 + 0.1164 mm for each 0.3568 mm prepreg group. Supply the targets in the impedance requirements: USB differential 90 Ω, CSI differential 100 Ω and XSPI single-ended 50 Ω. Ask CAM to confirm the applicable traces and reference layers against the submitted copper.
3. **PCB Assembly:** select Standard, both sides, five assembled pieces. Upload `Helios-JLCPCB-BOM.csv` to BOM and `Helios-JLCPCB-CPL.csv` to CPL/Pick-and-Place. Each file describes a single board. Check sourcing and availability for every BOM line before confirming an order.
4. **Supplier preview:** expect 97 top and 61 bottom placements. Verify the U2 BGA A1, the memory BGAs, both ribbon connector mating directions, USB-C, polarized devices and the bottom-side preview against the board. Confirm each missing component has been sourced and allocated to all five boards before paying.

Onboard IMU U18 uses 7-bit address 0x6B. For assembly, match F1 (3413.0006.22) and U4 (APS51208N-OBR-BD) by manufacturer part number or allocated inventory. Their BOM lines have no LCSC code.

## CAM note

Please confirm CSI-2 differential 100 Ω ±10%, USB differential 90 Ω and XSPI single-ended 50 Ω on JLC08161H-3313. CSI uses F.Cu and In2.Cu with In1.Cu ground, and B.Cu and In5.Cu with In6.Cu ground. Review the actual width and gap classes in the copper when applying etch compensation. Please flag a stackup change or any impedance geometry outside tolerance for approval before production. Please confirm impedance coupon testing.


[Camera geometry and impedance review](verification/CAMERA-REVIEW.md)
