---
mpn: GT-USB-7010ASV
manufacturer: G-Switch
datasheet: docs/parts/_uploads/a47b0a1c-a1d5a66cf718dd88763ab794dba802b2.pdf (G-Switch drawing GT-USB-7010ASV, rev A0, 2023-02-04, 1 sheet; user upload, not stored as datasheet.pdf)
user_edited: false
---

# GT-USB-7010ASV — USB Type-C receptacle, 16-pin, USB 2.0, SMT right-angle

## Summary

Black USB Type-C female receptacle, 16 contacts (USB 2.0 only, no SSTX/SSRX), SMT right-angle, 24 V / 3 A, -40…+85 °C, 10 000 mating cycles, length 7.35 mm, centre height 1.68 mm [D1]. The user-uploaded one-sheet G-Switch drawing (title "Horizontal Type-c 16P Female Short edition SMT CH=1.68 L=7.35mm Black Plastic", Molde Code GT-USB-7010ASV, rev A0) was read [D4 p.1] and confirms the part; its recommended PCB layout (thickness 0.80 mm, default tolerance ±0.05) is in "Land pattern". Pin functions below follow the standard USB Type-C 16P USB2.0 receptacle pinout [D2] (general knowledge, not from G-Switch drawing). Verify the mechanical drawing before ordering PCBs.

## Packages and pinout

### USB-C 16P SMT right-angle (16 contacts + shield tabs)

Contact table (A1…A12, B1…B12) on the drawing [D4 p.1]. Pad numbering of the KiCad symbol USB_C_Receptacle_USB2.0_16P: A1B12/B1A12 = GND, A4B9/B4A9 = VBUS (assumption: standard, [D2]).

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| A1B12, B1A12 | GND | ground | Return, joined internally | n/a — always connected |
| A4B9, B4A9 | VBUS | power | 5 V bus, both pairs joined, 3 A rating [D1] | n/a — always connected |
| A5 | CC1 | I/O | Config channel. Device (sink): 5.1 kΩ to GND [D2] | must be connected (Rd) for a device |
| B5 | CC2 | I/O | As CC1, own 5.1 kΩ to GND (one resistor per pin, never shared) [D2] | must be connected (Rd) |
| A6 | D+ (DP1) | I/O | USB2 data; A6 and B6 joined to one D+ net [D2] | leave open only if data unused |
| A7 | D− (DN1) | I/O | USB2 data; A7 and B7 joined to one D− net [D2] | as above |
| B6 | D+ (DP2) | I/O | Same net as A6 | connect to A6 |
| B7 | D− (DN2) | I/O | Same net as A7 | connect to A7 |
| A8 | SBU1 | I/O | Sideband, unused in USB2 | leave open |
| B8 | SBU2 | I/O | Sideband, unused in USB2 | leave open |
| SHIELD (S1…S4) | Shell | ground | Housing/mounting tabs, mechanical retention | connect to GND (directly or via 1 MΩ ∥ 4.7 nF to GND) |

## Absolute maximum ratings

Ratings from the drawing specification block [D4 p.1] (3 A on VBUS, 1.25 A Vconn, 0.25 A others, 24 V AC, 100 V AC/min withstand).

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Rated voltage | | 24 | V | [D1] |
| Rated current per VBUS contact set | | 3 | A | [D1] |
| Operating temperature | -40 | 85 | °C | [D1] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VBUS | | 5 | 5.5 (assumption: USB spec) | V | [D2] |
| Mating cycles | | 10000 | | cycles | [D1] |

## Typical application circuit

Contact table per pin: [D4 p.1]. USB 2.0 device port: VBUS → fuse/PTC (optional) → TVS → load. CC1 and CC2 each get 5.1 kΩ 1 % to GND. A6+B6 to D+, A7+B7 to D−, through a USB ESD array (e.g. TI TPD2E2U06, Nexperia PRTR5V0U2X, or Semtech/ST USBLC6-2SC6) placed right at the connector. SBU unconnected. Shield to GND.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| R1, R2 | resistor | 5.1 kΩ ±1 % | 0402, 0.063 W | Rd on CC1 / CC2 | [D2] |
| U1 | ESD array | USBLC6-2SC6 or equivalent, ≤ 3.5 pF/line | VRWM ≥ 5.5 V | D+/D− ESD (IEC 61000-4-2) | assumption |
| D1 | TVS | ≥ 5.5 V standoff, SMF5.0A-class | | VBUS surge | assumption |
| C1 | capacitor X7R | 4.7 nF + 1 MΩ | 2 kV/optional | shell to GND (optional) | assumption |

## Design equations

- CC pull-down: Rd = 5.1 kΩ ±1 % per CC pin [D2].
- Example: sink Rd = 5.1 kΩ → chosen E24 value 5.1k per CC pin [D2].

## Required external components

- Rd 5.1 kΩ on each of CC1/CC2 for a sink/device; without them a Type-C host supplies no VBUS.
- ESD protection on D+/D−, VBUS TVS; keep within a few mm of the connector.
- Shield slots soldered to GND; optional 1 MΩ ∥ 4.7 nF to GND instead (assumption).

## Layout guidelines

- D+/D− as 90 Ω differential pair, short, matched; stub-free, route ESD array in-line (pads on the trace) [D2].
- Connect A6/B6 and A7/B7 on the same layer close to the pads to keep stubs short.
- Signal pitch 0.50 mm, signal pads 0.30 mm wide, power/GND pads 0.60 mm wide [D4 p.1]; shell: 2 plated slots near the edge, 2 plated slots further in, 2 NPTH Ø0.65 positioning holes (see Land pattern). Board-edge overhang is not dimensioned on the layout sheet (see Errata).
- Wide copper for VBUS (3 A) and GND; stitch shield pads to GND.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| USB-C 16P SMT right-angle | 8.64 ±0.15 wide × 7.35 ±0.20 long (depth) × 3.16 ±0.15 high (shell tabs 8.34 +0.06/−0.02 wide; CH = 1.68; opening 6.69 × 2.56 ±0.04) [D4 p.1] | 0.50 signal [D4 p.1] | none | Connector:USB_C_Receptacle_USB2.0_16P | no exact match — closest: Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12, differences: pad/slot positions differ, build from Land pattern below |

## Land pattern

Source: recommended PCB layout view, bottom centre of the sheet [D4 p.1]. The sheet is a raster image; text was read from it, and where noted values are inferred. Origin (assumption, drawing shows none): x = connector centreline, y = centre line of the 12 SMD pad row; x right, y down (towards the shell/slots, away from the plug opening); viewed from the top of the PCB as drawn, with A1/B12 on the left, B1/A12 on the right. Board thickness 0.80 mm, default tolerance ±0.05 mm [D4 p.1].

| Pad | X (mm) | Y (mm) | W (mm) | H (mm) | Drill (mm) | Source |
|---|---|---|---|---|---|---|
| A1B12 (GND) | -3.20 | 0 | 0.60 | 1.50 (inferred) | - | [D4 p.1] |
| A4B9 (VBUS) | -2.40 | 0 | 0.60 | 1.50 (inferred) | - | [D4 p.1] |
| B8 (SBU2) | -1.75 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| A5 (CC1) | -1.25 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| B7 (D−) | -0.75 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| A6 (D+) | -0.25 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| B6 (D+) | 0.25 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| A7 (D−) | 0.75 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| B5 (CC2) | 1.25 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| A8 (SBU1) | 1.75 | 0 | 0.30 | 1.50 (inferred) | - | [D4 p.1] |
| B4A9 (VBUS) | 2.40 | 0 | 0.60 | 1.50 (inferred) | - | [D4 p.1] |
| B1A12 (GND) | 3.20 | 0 | 0.60 | 1.50 (inferred) | - | [D4 p.1] |
| NPTH 1 | -2.89 | 1.15 (inferred: 5.32 − 4.17) | Ø0.65 | Ø0.65 | 0.65 | [D4 p.1] |
| NPTH 2 | 2.89 | 1.15 (inferred) | Ø0.65 | Ø0.65 | 0.65 | [D4 p.1] |
| Shield slot S1 (inner pair, left) | -2.89 | 5.32 | 0.60 + ring (see note) | 1.40 slot (drill) | 0.60 × 1.40 plated slot | [D4 p.1] |
| Shield slot S2 (inner pair, right) | 2.89 | 5.32 | as S1 | as S1 | 0.60 × 1.40 plated slot | [D4 p.1] |
| Shield slot S3 (outer pair, left) | -4.32 | 1.64 (inferred: 5.32 − 3.68) | 0.60 + ring (see note) | 1.70 slot (drill) | 0.60 × 1.70 plated slot | [D4 p.1] |
| Shield slot S4 (outer pair, right) | 4.32 | 1.64 (inferred) | as S3 | as S3 | 0.60 × 1.70 plated slot | [D4 p.1] |

Dimensions read from the drawing: x spans 6.40 / 4.80 / 3.50 / 2.50 (centre-to-centre of mirrored pad pairs → ±3.20 / ±2.40 / ±1.75 / ±1.25), pad widths 0.60 and 0.30, 8.64 (outer slot spacing → ±4.32), 5.78 (inner slot and NPTH spacing → ±2.89), "4-0.60" (four slots 0.60 wide), "2-2.10 / 2-1.70" (two slots, outer pair) and "2-1.80 / 2-1.40" (two slots, inner pair), "2-Ø0.65" (two positioning holes), y dimensions 1.50, 0.50, 5.32, 4.18, 4.17, 3.68 [D4 p.1].

- Note on slots: each slot pair shows two lengths (2.10 / 1.70 outer, 1.80 / 1.40 inner). Assumption: the smaller value is the 0.60-wide drilled slot length and the larger the finished copper (pad) length; the plated slots are THT shield/retention pins, not SMD. The drawing does not say which is which — confirm with the original PDF before ordering.
- Pad length 1.50 and the 0.50 dimension beside it: pad length assumed 1.50 (the 0.50 may be a pad offset or stub); y positions of NPTH and slots are derived from the dimension chain and are not directly labelled.
- Pad pitch: 0.50 mm for A8…B8 signal pads; power/GND pads at 0.80 / 0.65 mm centre spacing [D4 p.1].
- Pin numbering: labels on the layout (left to right) A1B12, A4B9, B8, A5, B7, A6, B6, A7, B5, A8, B4A9, B1A12 [D4 p.1]. The pad centres above follow that order and the 0.5 mm grid; the label-to-position order is read from a low-resolution image.
- Board edge / overhang: the layout shows a "PRODUCT EDGE" line near the lower (rear shell) slots; the PCB-edge to pad-row distance is not dimensioned [D4 p.1]. Estimated from the drawing scale only: product edge ≈ 6.2 mm below the pad row (≈ 0.9 mm beyond inner slot centres) — not verified. Body depth 7.35 ±0.20 [D4 p.1], plug-side shell protrudes past the PCB edge; overhang not specified.
- Courtyard: not specified [D4 p.1]
- Body: 8.64 ±0.15 × 7.35 ±0.20 mm, height 3.16 ±0.15 (shell tab 8.34 wide) [D4 p.1]

## Errata and pitfalls

- Mechanical drawing is a single raster sheet; recommended layout text is small. Dimensions marked "inferred" must be checked against the original PDF/vendor before PCB fabrication.
- Earlier (2026-11-23) wrong attachment docs/parts/_uploads/63935e57-7650eac21a54674b08ad4ba21e17fceb.pdf is an HRO "TF-01A" microSD drawing, not this part; do not use it.
- Mouser does not list GT-USB-7010ASV (mouser_part, 2026-11-23): no sourcing section.
- Name the A6/B6 etc. pads per symbol; do not short CC1 and CC2 together.
- Availability: DigiKey forum says DigiKey does not carry it [D3]; JLCPCB/LCSC part C2988369 [D1]. Mouser listing not verified.

## Sources

- [D1] JLCPCB part page GT-USB-7010ASV (C2988369), https://jlcpcb.com/partdetail/GT-USB-7010ASV/C2988369, accessed 2026-10-22
- [D2] USB Type-C Cable and Connector Specification (general knowledge, not fetched)
- [D4] G-Switch GT-USB-7010ASV drawing, rev A0 (2023-02-04), user upload docs/parts/_uploads/a47b0a1c-a1d5a66cf718dd88763ab794dba802b2.pdf, read 2026-11-23
- [D3] https://forum.digikey.com/t/alternative-for-gt-usb-7010asv-from-g-switch/66542, accessed 2026-10-22
