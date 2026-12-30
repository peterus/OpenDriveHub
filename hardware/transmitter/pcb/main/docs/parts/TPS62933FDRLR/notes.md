---
mpn: TPS62933FDRLR
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SLUSEA4D, rev D, August 2022; shared datasheet for TPS62932/33/33F/33P/33O)
user_edited: false
---

# TPS62933FDRLR — 3.8–30 V input, 3 A synchronous buck, forced CCM (FCCM), adjustable output, SOT583-8

## Summary

TPS62933F is the forced-continuous-conduction variant of TPS62933: same silicon family, same SOT583-8 pinout (pin 7 = SS), same 3 A / 76 mΩ + 32 mΩ FETs, internal compensation [D1 p.1, p.3]. Differences to TPS62933 (PFM): non-switching Iq 125 µA (EN = 5 V, VFB = 1 V) instead of 12 µA [D1 p.6]; no PFM/DCM at light load, fixed switching frequency over the whole load range, lower output ripple, lower light-load efficiency [D1 p.26]; no frequency spread spectrum (spread only on TPS62932/33/33P/33O) [D1 p.23]; inductor current may go negative, reverse (low-side negative) current limit 2.4 A typ (1.2–3.6 A) [D1 p.7, p.25]. All other electrical data (UVLO, EN thresholds, VFB, ISS, fSW, limits) are shared [D1 p.6–7]. Operating point of the examples: VOUT = 3.3 V, IOUT ≤ 1 A, fSW = 500 kHz (RT open), VIN 4.4–8.4 V.

## Packages and pinout

### SOT583 / DRL (8 pins, 1.6 × 2.1 mm, 0.5 mm pitch) — identical to TPS62933

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | RT | analog | Float = 500 kHz, GND = 1.2 MHz, resistor to GND = 200–2200 kHz [D1 p.3, p.7] | Leave open |
| 2 | EN | analog | Enable; rising 1.21 V typ, falling 1.17 V typ; internal pull-up 0.7 µA (+1.4 µA hysteresis current above threshold) so floating = enabled; recommended max 5.5 V, abs. max 6 V [D1 p.3, p.5, p.6] | Float (only if VIN ≤ 5.5 V is guaranteed; otherwise divider) |
| 3 | VIN | power | Supply; 3.8–30 V; bypass caps directly at VIN/GND [D1 p.3, p.5] | n/a — always connected |
| 4 | GND | ground | Power and control ground [D1 p.3] | n/a — always connected |
| 5 | SW | power | Switch node to inductor [D1 p.3] | n/a — always connected |
| 6 | BST | power | 100 nF ceramic to SW [D1 p.3] | must be connected |
| 7 | SS | analog | Soft-start capacitor to GND, ≥ 6.8 nF, do not float [D1 p.4] | must be connected (capacitor) |
| 8 | FB | analog | Feedback, VREF 0.8 V; max 5.5 V [D1 p.4, p.5] | must be connected (divider) |

No exposed pad.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VIN | -0.3 | 32 | V | [D1 p.5] |
| EN, FB | -0.3 | 6 | V | [D1 p.5] |
| SW DC / < 10 ns | -0.3 / -3 | 32 / 33 | V | [D1 p.5] |
| BST / BST–SW | -0.3 | SW+6 / 6 | V | [D1 p.5] |
| SS, RT | -0.3 | 6 | V | [D1 p.5] |
| Junction / storage temperature | -40 / -65 | 150 / 150 | °C | [D1 p.5] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Input voltage VIN | 3.8 | | 30 | V | [D1 p.5] |
| EN, FB | -0.1 | | 5.5 | V | [D1 p.5] |
| Output voltage | 0.8 | | 22 | V | [D1 p.5] |
| Output current | 0 | | 3 | A | [D1 p.5] |
| VIN UVLO rising / falling | 3.4 / 3.1 | 3.6 / 3.3 | 3.8 / 3.5 | V | [D1 p.6] |
| IQ nonswitching (TPS62933F) | | 125 | | µA | [D1 p.6] |
| ISHDN | | 2 | | µA | [D1 p.6] |

## Typical application circuit

Same as TPS62933: VIN → pin 3 with C1/C2/C3; SW → L1 → VOUT with COUT; BST → R4 → C5 → SW; FB divider; SS → C4 to GND; RT open; EN from divider. Design values (3.3 V, 1 A, 500 kHz) are unchanged for F: feedback, inductor, COUT and soft-start do not depend on the mode [D1 p.30–32]. Values below are for VIN 4.4–8.4 V.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1, C2 | MLCC X7R | 2 × 10 µF | 16–25 V, 0805/1206 | input bulk | [D1 p.32] |
| C3 | MLCC X7R | 100 nF | ≥ 16 V, 0402/0603 | HF input decoupling at pins 3/4 | [D1 p.38] |
| C5 | MLCC | 100 nF | ≥ 16 V | bootstrap | [D1 p.29] |
| R4 | resistor | 0 Ω (< 10 Ω) | 0402 | BST series | [D1 p.28] |
| L1 | shielded inductor | 4.7 µH | Isat ≥ 3 A (5.8 A ideal), IRMS ≥ 1.5 A | output | [D1 p.30, p.32] |
| COUT | MLCC X7R | 2 × 22 µF | ≥ 10 V | output | [D1 p.32] |
| RFBT / RFBB | resistor 1 % | 31.6 kΩ / 10 kΩ | 0402 | FB divider (3.33 V) | [D1 p.19, p.32] |
| C4 | MLCC | 33 nF | 10 V | soft start ≈ 4.8 ms | [D1 p.22] |
| R1 / R2 | resistor 1 % | 187 kΩ / 76.8 kΩ | 0402 | EN divider for USB-capable input (below) | calc., [D1 p.21] |

## Design equations

- Feedback: RFBT = (VOUT − 0.8 V)/0.8 V × RFBB [D1 p.19]. Example: 31.25 kΩ → 31.6 kΩ E96 → 3.33 V.
- Soft start: tSS = CSS × 0.8 V / ISS, ISS = 5.5 µA [D1 p.7, p.22]. Example: 33 nF → 4.8 ms.
- Example: see the feedback and soft-start lines above (31.6 kΩ / 10 kΩ, 33 nF → 4.8 ms).
- EN divider: R1 = (VSTART × VEN_FALL/VEN_RISE − VSTOP)/(Ip × (1 − VEN_FALL/VEN_RISE) + Ih); R2 = R1 × VEN_FALL/(VSTOP − VEN_FALL + R1 × (Ip + Ih)); Ip = 0.7 µA, Ih = 1.4 µA [D1 p.21].
- Example (no 6 V UVLO; start 4.0 V, stop 3.6 V): R1 = (4.0 × 0.967 − 3.6)/1.42 µA = 188 kΩ → 187 kΩ; R2 = 187k × 1.17/(3.6 − 1.17 + 0.393) = 77.5 kΩ → 76.8 kΩ. Check: start = 1.21 × 263.8/76.8 − 187k × 0.7 µA = 4.03 V; stop = 1.17 × 3.435 − 187k × 2.1 µA = 3.63 V; VEN at 8.4 V = 2.45 V (< 5.5 V); at 30 V it would be 8.7 V, so valid only for VIN ≤ 12 V (own calculation). Divider current at 8.4 V: 32 µA. The internal UVLO (3.6 V rise typ, 3.8 V max) is then the real limit; the divider's job is only to keep EN ≤ 5.5 V.
- Dropout / minimum VIN: VIN_MIN without foldback = VOUT/(1 − fSW × tOFF_MIN) [D1 p.23]. Example: 3.3/(1 − 500 kHz × 140 ns) = 3.55 V. Plus drops: IOUT × (RDSON_HS 76 mΩ + DCR, assume 50 mΩ) ≈ 0.13 V at 1 A → about 3.7 V. Start-up needs VIN above the UVLO rise of 3.6 V typ / 3.8 V max [D1 p.6], so guarantee ≥ 3.8 V (+ margin) at the IC pin. With VBUS − diode ≈ 4.4 V there is about 0.6 V margin at 1 A (own calculation; at tOFF_MIN frequency foldback additionally extends duty [D1 p.23, p.27]; no 3.3 V dropout curve in the datasheet, only VOUT = 5 V [D1 p.27]).

## Required external components

- Input 2 × 10 µF X7R (16–25 V) + 100 nF at pins 3/4; bootstrap 100 nF; SS ≥ 6.8 nF [D1 p.4, p.29, p.32].
- USB diode: with the EN divider above the converter runs from ≈ 4.0 V upward. Keep the VBUS→VIN diode: FCCM can push current back to VIN at light load (negative inductor current up to 2.4 A [D1 p.7, p.25]); if VIN is fed only through a diode and nothing else loads VIN, the input capacitors can be pumped up (assumption, not in datasheet) — keep a load or an OR-ing path on the input.
- Input must not fall > 0.3 V below VOUT [D1 p.39].

## Layout guidelines

- Tiny CIN–VIN–GND loop with 100 nF directly at pins 3/4 [D1 p.40].
- Short wide SW trace; BST parts next to pins 5/6 [D1 p.40].
- FB divider at pin 8, separate sense trace away from SW; SS cap close [D1 p.40].
- Solid ground plane with vias, 2-oz copper recommended [D1 p.40–41].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT583-8 DRL0008A | 1.6 × 2.1 | 0.5 | none | Regulator_Switching:TPS62933F (unverified; no access to KiCad libraries) | no exact match verified — closest: Package_TO_SOT_SMD:SOT-583-8 (unverified, check pads against D1 p.49) |

Land pattern: 8 pads 0.67 × 0.3 mm, 0.5 mm pitch, column centres 1.48 mm apart [D1 p.49]. Compare with the KiCad footprint before use.

## Errata and pitfalls

- Orderable TPS62933FDRLR, marking not verified. Mouser MPN: could not verify; the Mouser order number for the PFM part is 595-TPS62933DRLR, so the F part would presumably be 595-TPS62933FDRLR (assumption, unverified).
- Iq 125 µA vs 12 µA: poor for battery standby; efficiency at light load lower [D1 p.6, p.26].
- FCCM: negative current can back-feed the input [D1 p.25].
- EN max 6 V: never directly to 8.4 V [D1 p.5].
- No errata sheet found; revision history only adds variants [D1 p.2].

## Sources

- [D1] Texas Instruments TPS6293x datasheet SLUSEA4D rev D (Aug 2022), https://www.ti.com/lit/ds/symlink/tps62933f.pdf, downloaded and read (same document as in docs/parts/TPS62933), accessed 2026-10-22.
