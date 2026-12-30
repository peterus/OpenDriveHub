---
mpn: DMP2045U-7
manufacturer: Diodes Incorporated
datasheet: datasheet.pdf (DS40478 Rev. 4-2, downloaded 2026-12-05)
user_edited: false
---

# DMP2045U-7 — -20 V P-channel MOSFET, SOT23, 58 mΩ max at VGS -2.5 V

## Summary

P-channel enhancement MOSFET, VDSS -20 V, VGSS ±8 V, RDS(on) max 45 mΩ at -4.5 V and 58 mΩ at -2.5 V, ID -4.3 A at TA 25 °C, ESD-protected gate [D1 p.1-2]. "-7" is the 3,000-piece 7" reel [D1 p.1]. Replaces DMP2035U-7 (Q201, Q203) on 2026-12-05 because DMP2035U-7 had 0 stock at Mouser. Same maker, same SOT23 pinout.

## Pinout (SOT23)

Datasheet top view: D on the single top pin, G bottom-left, S bottom-right [D1 p.1]. Standard SOT23 numbering gives 1 = G, 2 = S, 3 = D, matching KiCad `Transistor_FET:AO3401A` and footprint `Package_TO_SOT_SMD:SOT-23`.

## Key ratings and characteristics

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VDSS | | | -20 | V | [D1 p.2] |
| VGSS | -8 | | +8 | V | [D1 p.2] |
| ID (VGS -4.5 V, TA 25 °C, steady state) | | | -4.3 | A | [D1 p.2] |
| IDM (10 µs, 1 %) | | | -25 | A | [D1 p.2] |
| IS body diode continuous | | | -1.2 | A | [D1 p.2] |
| PD / RθJA (Note 6) | | | 1.2 W / 98 °C/W | | [D1 p.2] |
| RθJA (Note 5, min pad) | | 154 | | °C/W | [D1 p.2] |
| VGS(th) (ID -250 µA) | -0.3 | | -1.0 | V | [D1 p.2] |
| RDS(on) VGS -4.5 V, ID -4 A | | 32 | 45 | mΩ | [D1 p.2] |
| RDS(on) VGS -2.5 V, ID -3.5 A | | 42 | 58 | mΩ | [D1 p.2] |
| RDS(on) VGS -1.8 V | | | 90 | mΩ | [D1 p.1] |
| VSD (IS -1 A) | | -0.7 | -1.2 | V | [D1 p.2] |
| IDSS (VDS -20 V) | | | -1 | µA | [D1 p.2] |
| IGSS (VGS ±8 V) | | | ±10 | µA | [D1 p.2] |
| Ciss | | 634 | | pF | [D1 p.2] |

## Use in OpenDriveHub

- Q201, reverse-polarity switch on the 1S pack: drain to battery +, source to VBAT_PROT, gate to GND, so VGS = -3.0 … -4.2 V (inside ±8 V). Worst case 3.0 V, 2 A, hot (×1.2): about 70 mΩ → 0.14 V drop, 0.28 W, ΔTJ ≈ 43 K at 154 °C/W. At 1.5 A: about 0.1 V, 0.16 W.
- Q203, high-side switch for the battery divider (µA currents): uncritical.

## Sourcing (Mouser, own API key, 2026-12-05)

- 621-DMP2045U-7: 186 385 in stock; EUR 1 €0.391, 10 €0.174, 100 €0.152.
- Compared: DMG3415U-7 (17 631 in stock), SI2377EDS-T1-GE3 (21 640), SSM3J332R,LF (66 362, -30 V class); not in stock: DMP2035U-7, DMP2035UQ-7, SSM3J328R,LF, PMV27UPE, SI2323DDS.

## Sources

- [D1] Diodes Incorporated DMP2045U datasheet, https://www.diodes.com/assets/Datasheets/DMP2045U.pdf, saved as datasheet.pdf.
