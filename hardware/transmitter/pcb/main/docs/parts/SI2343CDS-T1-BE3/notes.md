---
mpn: SI2343CDS-T1-BE3
manufacturer: Vishay Siliconix
datasheet: datasheet.pdf (Document 65474, rev B, 08-Sep-2025)
user_edited: false
---

# SI2343CDS-T1-BE3 — P-channel 30 V, 4.2 A (TA) TrenchFET, SOT-23

## Summary

P-channel enhancement MOSFET, VDS = -30 V, VGS = ±20 V, RDS(on) max 0.045 Ω at -10 V and 0.075 Ω at -4.5 V [D1 p.1]. -BE3 is the alternate manufacturing location of Si2343CDS-T1-GE3 (same datasheet) [D1 p.1]. Notes cover the use as high-side reverse-polarity protection on a 2S LiPo (6–8.4 V, ≤1.5 A): drain to battery+, source to load, gate to GND, so VGS = -VBAT = -6 … -8.4 V. A comparison with SI2369BDS-T1-GE3 (D2, datasheet saved in docs/parts/SI2369BDS-T1-GE3/) is at the end: SI2369BDS is the better choice (about half the RDS(on), cheaper, more stock).

## Packages and pinout

### SOT-23 (TO-236), 3 pins

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | G | input | Gate [D1 p.1]. In this circuit: GND (optionally via ~100 kΩ). | must be connected |
| 2 | S | power | Source [D1 p.1]. In this circuit: load side. | must be connected |
| 3 | D | power | Drain, also body-diode anode [D1 p.1]. In this circuit: battery +. | must be connected |

Pin order 1 = G, 2 = S, 3 = D is identical to the KiCad symbol Transistor_FET:AO3401A as described in the request (symbol not opened by me, no access) [D1 p.1].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDS | -30 | | V | [D1 p.1] |
| VGS | -20 | +20 | V | [D1 p.1] |
| ID continuous TA = 25 °C (1"×1" FR4, t ≤ 5 s) | -4.2 | | A | [D1 p.1] |
| ID continuous TA = 70 °C | -3.3 | | A | [D1 p.1] |
| ID continuous TC = 25 °C (package limited) | -5.9 | | A | [D1 p.1] |
| IDM pulsed | -25 | | A | [D1 p.1] |
| PD TA = 25 °C | | 1.25 | W | [D1 p.1] |
| TJ, Tstg | -55 | 150 | °C | [D1 p.1] |

## Recommended operating conditions

Not given as a separate table in the datasheet: not specified [D1]. Use the absolute maximum ratings with margin; the RDS(on) tests assume VGS = -4.5 V or -10 V [D1 p.2].

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VGS(th) (VDS = VGS, ID = -250 µA) | -1.2 | | -2.5 | V | [D1 p.2] |
| RDS(on) VGS = -4.5 V, ID = -3.2 A, 25 °C | | 0.062 | 0.075 | Ω | [D1 p.2] |
| RDS(on) VGS = -10 V, ID = -4.2 A, 25 °C | | 0.037 | 0.045 | Ω | [D1 p.2] |
| RDS(on) at VGS = -6 V | | ≈0.05 (read from curve) | not specified | Ω | [D1 p.4] |
| Body-diode VSD (IS = -3.3 A) | | -0.8 | -1.2 | V | [D1 p.2] |
| IGSS (VGS = ±20 V) | | | ±100 | nA | [D1 p.2] |
| Qg at VGS = -4.5 V | | 7 | 11 | nC | [D1 p.2] |
| RthJA (1"×1" FR4) | | 75 | 100 (166 steady state) | °C/W | [D1 p.1] |

## Typical application circuit

High-side reverse-polarity protection: battery + → D (pin 3); S (pin 2) → load +; G (pin 1) → GND (optionally 100 kΩ to GND, plus a 10–15 V zener G–S only if VBAT could exceed ±20 V — not needed at 8.4 V). With correct polarity the body diode (D→S) conducts first, then the channel turns on at VGS = -VBAT. With reversed polarity, VGS is positive (≤ +8.4 V), the FET is off and the body diode is reverse-biased. Operating point: 1.5 A, VBAT 6–8.4 V.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| Q1 | P-MOSFET | SI2343CDS | -30 V, SOT-23 | reverse-polarity switch | [D1 p.1] |
| R1 | resistor (optional) | 100 kΩ | 0.063 W | gate to GND, defined gate | assumption: good practice |

## Design equations

- Voltage drop: VDROP = ID × RDS(on); dissipation P = ID² × RDS(on).
- Example: at VGS = -4.5 V (battery nearly empty, 2S ≈ 6 V gives more drive): 1.5 A × 0.075 Ω (max, 25 °C) = 112 mV, P = 0.17 W. At -6 V, ≈ 0.05 Ω typical-curve value → ≈ 75 mV, P ≈ 0.11 W. RDS(on) rises ≈ ×1.3–1.5 at 125–150 °C [D1 p.3]. Temperature rise at 0.17 W × 100 °C/W ≈ 17 K.

## Required external components

- No decoupling needed for the FET itself; place the bulk input capacitor on the load side of Q1 (source).
- Optional TVS on the battery input if hot-plug spikes can exceed 30 V (assumption; VDS max -30 V [D1 p.1]).
- Gate resistor to GND optional (see above). No gate protection needed: VGS ≤ 8.4 V, limit ±20 V [D1 p.1].

## Layout guidelines

- Datasheet gives no layout section or land pattern in this document [D1] (not specified). The drain pin (3) is the thermal path (RthJF 40/50 °C/W) [D1 p.1]; give pin 3 some copper area, though 1.5 A needs no more than a normal pad.
- Place Q1 close to the battery connector so the unprotected (reverse-polarity) trace stays short (assumption).
- Keep the battery connector → D trace and S → load trace wide enough for 1.5 A (e.g. ≥0.5 mm for 1 oz copper) (assumption).

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT-23 (TO-236) | ≈2.9 × 1.3 (standard JEDEC TO-236; not dimensioned in D1) | 0.95 | none | Transistor_FET:AO3401A (pin-compatible: 1 G, 2 S, 3 D); Transistor_FET:Si2343CDS not verified (no library access) | Package_TO_SOT_SMD:SOT-23 |

Standard JEDEC SOT-23 pinout, so the generic Package_TO_SOT_SMD:SOT-23 footprint (1 = G, 2 = S/ 3 = D by pin number) fits; no vendor land pattern in this datasheet revision [D1].

## Comparison with SI2369BDS-T1-GE3 (D2)

| Item | SI2343CDS | SI2369BDS |
|---|---|---|
| VDS / VGS max | -30 V / ±20 V | -30 V / -20 V,+16 V [D2 p.1] |
| VGS(th) | -1.2 … -2.5 V | -1 … -2.2 V [D2 p.2] |
| RDS(on) max, -4.5 V | 0.075 Ω @ -3.2 A | 0.039 Ω @ -3 A [D2 p.2] |
| RDS(on) max, -10 V | 0.045 Ω | 0.027 Ω @ -5 A [D2 p.2] |
| RDS(on) at -6 V | not specified (≈0.05 Ω curve) | not specified (≈0.027–0.03 Ω from curve D2 p.4) |
| Drop at 1.5 A, -4.5 V max | 112 mV | 59 mV |
| ID TA = 25 °C | -4.2 A | -5.6 A [D2 p.1] |
| Qg at -4.5 V | 7 nC | 6.2 nC typ [D2 p.2] |
| Pinout | 1 G, 2 S, 3 D | 1 G, 2 S, 3 D [D2 p.1] |
| Mouser price @1 / @100 | € 0.817 / € 0.329 | € 0.636 / € 0.253 |

The +16 V VGS(max) of SI2369BDS is no problem here (reverse connection gives +8.4 V at most). Both are pin-compatible with the AO3401A symbol.

## Errata and pitfalls

- AO3401A has VGS(max) ±12 V; both substitutes allow more. Both have higher gate capacitance than AO3401A-class parts only slightly; irrelevant for a static switch.
- Do not confuse Si2369BDS with the older Si2369DS (different datasheet) [D2 search].
- Mouser lead time shown is 260 days for both, but stock is available now.
- Pinout checked against datasheet only; the KiCad symbol/footprint files could not be opened by me.

## Sourcing (Mouser, as of 2026-11-05)

- SI2343CDS-T1-BE3: Mouser 78-SI2343CDS-T1-BE3, Active, no replacement suggested, stock 130149, lead time 260 days, MOQ 1 / multiple 1. Prices (EUR): 1 € 0.817; 10 € 0.372; 100 € 0.329; 500 € 0.252; 3000 € 0.187; 6000 € 0.175; 9000 € 0.167. Datasheet: https://www.vishay.com/docs/65474/si2343cds.pdf
- SI2369BDS-T1-GE3: Mouser 78-SI2369BDS-T1-GE3, Active, stock 312431, lead time 260 days, MOQ 1 / multiple 1. Prices (EUR): 1 € 0.636; 10 € 0.287; 100 € 0.253; 500 € 0.193; 3000 € 0.147; 9000 € 0.133.

## Sources

- [D1] Vishay Si2343CDS datasheet, Document 65474 rev B (08-Sep-2025), https://www.vishay.com/docs/65474/si2343cds.pdf, accessed 2026-11-05
- [D2] Vishay Si2369BDS datasheet, Document 77098 rev B (19-Aug-2024), https://www.vishay.com/docs/77098/si2369bds.pdf, accessed 2026-11-05
