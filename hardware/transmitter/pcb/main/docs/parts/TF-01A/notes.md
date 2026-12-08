---
mpn: TF-01A
manufacturer: HRO Electronics Co., Ltd (HRO / 韩荣)
datasheet: none stored; user-supplied mechanical drawing docs/parts/_uploads/63935e57-7650eac21a54674b08ad4ba21e17fceb.pdf (1 sheet, rev A, drawn 2014-09-29, scale 1:1)
user_edited: false
---

# TF-01A — microSD (TF) card socket, SMD, 9 contacts, push-push

## Summary

HRO TF-01A is a surface-mount microSD (TF) card socket. The only source is a single-sheet mechanical drawing (D1) with a rotated "PCB Layout (Pattern Side)" view. It has NO electrical datasheet and no pin-name table. Rating: DC 1 A, 30 V; operating force 350±100 gf; 5,000 cycles [D1 note 1-3]. Materials: housing LCP black, contact phosphor bronze Ag-plated (qty 9), shell SUS Ni-plated, spring SUS Ni-plated [D1 BOM]. Tolerances: general table in the title block, ±0.15 for dimensions below 5 mm [D1 title block, small print, not fully legible].

IMPORTANT: the drawing is rotated 90° on the sheet and gives dimensions in chains without a stated origin. Dimensions below are copied as printed; the positions of individual pads are NOT given as coordinates. Values marked (derived) were estimated by me from the drawing geometry and must be checked against the PDF before use.

## Packages and pinout

### TF-01A (9 contacts + 4 shell pads + 2 NPTH pegs)

The drawing shows circled pin numbers beside the contact row in the PCB layout view, only partly legible (numbers 1–8 and a ninth contact, probably card detect). No pin names, no card-detect/shield function table. Numbering direction and which end is pin 1: not verifiable at drawing resolution (looks like pin 1 at the end nearest the bottom of the sheet view). Use the standard microSD pin order (1 DAT2, 2 CD/DAT3, 3 CMD, 4 VDD, 5 CLK, 6 VSS, 7 DAT0, 8 DAT1) from the SD specification, NOT from this drawing; the card-detect contact is not specified on the drawing.

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1–8 | SD contacts (not named on drawing) | I/O | Contact pads, 0.70 wide, pitch 1.10 [D1 PCB layout view] | follow the SD standard (pull-ups on CMD/DAT lines) |
| 9 | card detect (assumption) | input | ninth contact, 9 contacts in BOM [D1 BOM]; function not specified | leave open |
| Shell | SHELL (4 pads) | ground | Shell solder pads, hatched in layout view [D1] | connect to GND |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Contact rating | | 1 / 30 | A DC / V DC | [D1 note 1] |
| Operating force | | 350 ± 100 | gf | [D1 note 2] |
| Mechanical life | | 5,000 | cycles | [D1 note 3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Contact current / voltage | | | 1 / 30 | A / V DC | [D1 p.1] |
| Temperature range | not specified | | not specified | °C | [D1 p.1] |

## Typical application circuit

Not specified [D1 p.1]: mechanical drawing only. Wire per the SD card specification.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| R1–R4 | resistor (assumption, SD spec) | 47 kΩ | 0402 | pull-ups on CMD, DAT0–DAT3 | assumption, not in D1 [D1 p.1] |

## Design equations

- None given [D1 p.1].
- Example: not applicable, no formula on the drawing; no value computed.

## Required external components

- Pull-ups 10–100 kΩ on CMD and DAT0–DAT3 per SD spec (assumption, not in D1 [D1 p.1]).
- Decoupling at VDD: 4.7 µF plus 100 nF X7R close to the socket (assumption, not in D1 [D1 p.1]).
- Shell pads to GND (assumption, not in D1 [D1 p.1]).

## Layout guidelines

- The drawing is mechanical only; see "Land pattern" and the list of what is missing.
- NPTH pegs: 2 holes ø1.00 mm, spacing 8.00 mm [D1 PCB layout view]; housing pegs are ø0.80 mm, 8.00 mm apart, 2.40 and 1.60 from the edges [D1 bottom-right view].
- Card insertion: from the open (non-contact) end of the socket toward the contact row. In the PCB-layout view (as printed on the sheet) the contacts lie along the right edge and the card enters from the left, i.e. along the sheet's horizontal axis (derived; the push-push shell is open at the left). The side view shows the self-locking height and the 0.37–2.00 mm profile details.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| TF-01A microSD push-push | 14.50 × 15.35 (top view); height 1.85 (see side view, 2.00 overall incl. features) | 1.10 | none | Connector:Micro_SD_Card (assumption: generic, no exact match) | no exact match — closest: Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5 (differs in size and pad pattern); no recommended land pattern in the datasheet, only the PCB layout view in D1 |

Body dimensions from top view: length 14.50, width 15.35 (16.10 and 14.80 and 13.90 also printed for features such as the card cut-out), top step 13.79 / 10.20 / 7.35 [D1 top-right and bottom-right views]. Height values printed: 1.85, 2.00, 1.00, 2.45, 0.73 [D1 side view]; which is the overall height is not unambiguous.

## Land pattern

The sheet has a "PCB Layout (Pattern Side)" view [D1, left-centre of the sheet, rotated 90°], i.e. a recommended pattern, but with chain dimensions instead of coordinates. Reference: horizontal chain starts at the axis of the NPTH pegs (derived: the 11.20 and 9.70 dimension lines start at the peg centre line).

Explicit dimensions printed:

| Item | Value (mm) | Source |
|---|---|---|
| Contact pads | 9 pads, width 0.70 ("9-0.70"), length 1.30 ("9-1.30"), pitch 1.10; first-to-last centre span 8.80 | [D1 layout view] |
| NPTH pegs | 2 × ø1.00, spacing 8.00 | [D1 layout view] |
| Shell pads | 2 × 2.00 wide ("2-2.00"), 2 × 1.40 wide ("2-1.40"), all 1.20 in the other direction ("2-1.20", twice) | [D1 layout view; assignment of the sizes to individual pads is derived from the hatched boxes] |
| Horizontal chain | 9.70, 11.20 (difference 1.50 = width of the right-hand shell pad box), 1.10 | [D1 layout view] |
| Vertical dimensions | 15.52 overall, 13.58, 2.81 (left offset), 1.10 | [D1 layout view] |

Derived pad layout (sheet view orientation, hole axis horizontal origin, from pixel measurement, accuracy about ±0.3 mm — NOT for production):
- Two shell pads of 2.00 × 1.20 at the open (left) end, top and bottom edges, centred about 0.0 to 1.0 mm left of the peg axis, 13.58 apart (derived).
- Two shell pads of 1.40 × 1.20 (1.50 wide per dimension chain at the top) near the contact row, top and bottom edges, at x = 9.70 to 11.20 from the peg axis.
- Contact pads in a column at about x = 9.9 to 11.2 from the peg axis, pitch 1.10; column centre is shifted about 1.5 mm from the centre of the two pegs along the pad column (derived).

| Pad | X (mm) | Y (mm) | W (mm) | H (mm) | Drill (mm) | Source |
|---|---|---|---|---|---|---|
| 1–9 contacts | not given | pitch 1.10 | 1.30 (length) | 0.70 (width) | - | [D1 p.1] |
| Shell ×4 | not given | 13.58 apart (derived) | 2.00 / 1.40 | 1.20 | - | [D1 p.1] |
| NPTH ×2 | not given | 8.00 apart | ø1.00 | ø1.00 | 1.00 | [D1 p.1] |

- Courtyard: not specified [D1 p.1]
- Body: 14.50 × 15.35 mm [D1 p.1]

NOT on the drawing: no coordinate table, no stated origin, no courtyard, no solder-paste or mask data, no pin-1 marker reliably legible, no pad numbers table, no pin names, no electrical datasheet, no recommended reflow profile, no card-detect function. Therefore exact pad centres cannot be given from the drawing; request the manufacturer's full datasheet or measure the PDF at high zoom before building a footprint.

- Courtyard: not specified [D1]
- Body: 14.50 × 15.35 mm [D1 top view]

## Errata and pitfalls

- Drawing is rotated 90°; reading dimensions the wrong way round mirrors the footprint. Verify card insertion direction and pad side (the view is "Pattern Side", i.e. from the PCB side) before placing.
- No Mouser listing for TF-01A as of 2026-11-23 (part not found).
- Do not use the derived values for a production footprint without checking the PDF.

## Sourcing (Mouser, as of 2026-11-23)

TF-01A: not found at Mouser. No pricing or stock available.

## Sources

- [D1] HRO Electronics TF-01A mechanical drawing, sheet 1 of 1, rev A (2014-09-29), file docs/parts/_uploads/63935e57-7650eac21a54674b08ad4ba21e17fceb.pdf, read 2026-11-23
