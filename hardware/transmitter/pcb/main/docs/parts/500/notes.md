---
mpn: 500
manufacturer: Keystone Electronics
datasheet: datasheet.pdf (Keystone catalog page 2, "12mm to 16mm coin cell holders", undated)
user_edited: false
---

# 500 — 12 mm coin cell holder, THT, 1 cell (CR1220 / CR1216 / CR1225 / BR1212)

## Summary

Single-cell through-hole holder, height 7.1 mm (0.280"), base PBT UL94V-0, positive contact spring steel, negative contact 0.89 mm steel pin, both tin-nickel [D1 p.2]. Cells: BR1212, CR1216, CL1220, CR1225 [D1 p.2]. The datasheet gives hole size and spacing but does NOT label which of the two PCB holes is + or −. Polarity in the pad layout could not be verified from the text (the drawing only shows POSITIVE on the side view).

## Packages and pinout

### THT, 2 pins, 19.1 mm round body

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | + (assumed) | power | Positive contact; not labelled on the pad layout [D1 p.2]. Verify against the KiCad footprint or the part. | must be connected |
| 2 | − (assumed) | power | Negative contact; not labelled on the pad layout [D1 p.2] | must be connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature | -50 | 145 | °C | [D1 p.2] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Cell diameter | | 12 | | mm | [D1 p.2] |

## Typical application circuit

Holder in series with the backup-supply path (+ to the supply or diode, − to GND). No other components are required.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| BT1 | Keystone 500 | CR1220, 12 mm Ø | 3 V cell | backup battery | [D1 p.2] |
| C1 | capacitor, X7R (optional) | 100 nF | 10 V, 0603 | local decoupling at the backed-up supply pin (assumption, not from datasheet) | assumption |

## Design equations

- Hole spacing: 0.393" = 10.0 mm (9.98 mm exact) [D1 p.2]
- Example: 0.393 × 25.4 = 9.98 mm, so the KiCad value of 9.98 mm matches.

## Required external components

- None required by the datasheet [D1 p.2].
- Optional series Schottky diode or ~1 kΩ resistor to limit reverse/charge current into a primary cell (assumption: design choice).
- Optional 100 nF X7R close to the backed-up pin (assumption).

## Layout guidelines

- Mounting detail: 2 holes Ø0.040" = 1.0 mm, spacing 0.393" = 10.0 mm [D1 p.2].
- The pad layout also shows 0.061" = 1.5 mm, a dimension from the holes to the body edge.
- The 3 plastic legs (Ø1.57 mm on a 2.5 mm circle) sit on the board. The drawing gives no extra mounting holes, only 3 standoffs (0.035" = 0.9 mm).
- Body outer Ø 0.750" = 19.1 mm; keep the area clear.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| THT 12 mm holder | Ø19.1 × 7.1 high | 10.0 between holes | none | Device:Battery_Cell | Battery:BatteryHolder_Keystone_500 |

The KiCad footprint (square pad 1, round pad 2, drill 1.016 mm = 0.040", spacing 9.98 mm) matches the datasheet dimensions. Pad 1 = + is not confirmed by the datasheet.

## Errata and pitfalls

- The datasheet does not label the polarity of the pads. Check the KiCad footprint's courtyard/silkscreen (+ marking) or measure the part: the spring-arm contact is +, the steel pin is −.

## Sourcing (Mouser, as of 2026-11-05)

- 534-500 (MPN 500): Active, no replacement. Stock 33911, lead time 65 days, min 1 / multiple 1. Price breaks (EUR): 1 € 1.27; 10 € 1.04; 25 € 0.944; 100 € 0.88; 500 € 0.811; 1000 € 0.739; 2500 € 0.676; 5000 € 0.641. Datasheet: https://www.mouser.com/datasheet/3/201/1/500.pdf (not downloadable).

## Sources

- [D1] Keystone Electronics coin cell holders catalog page 2, https://www.keyelco.com/userAssets/file/K75p2.pdf, accessed 2026-11-05
- [D2] Mouser product data, mouser_part, 2026-11-05
