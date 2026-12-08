---
mpn: TPS62933
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SLUSEA4D, rev D, August 2022; package addendum dated 31-Oct-2025)
user_edited: false
---

# TPS62933 — 3.8–30 V input, 3 A synchronous buck converter, PFM, adjustable output (0.8–22 V), SOT583-8

## Summary

Peak-current-mode synchronous buck with integrated 76 mΩ / 32 mΩ FETs and internal compensation (no external compensation parts). Iq 12 µA (non-switching), PFM at light load, ±6 % frequency spread spectrum, 3 A rating, high-side current limit 5 A typ (4.2–5.8 A) [D1 p.1, p.6]. These notes cover the TPS62933DRLR (SS pin, PFM, orderable marking "2933"). Sibling variants with the same pinout: TPS62933F (forced CCM, pin 7 = SS), TPS62933P/O (pin 7 = PG instead of SS) [D1 p.3]. Operating point of the examples: VIN = 6.0–8.4 V (2S LiPo) or about 4.5 V (5 V VBUS through a diode), VOUT = 3.3 V, IOUT up to 1 A, fSW = 500 kHz (RT open). The mode (PFM) is fixed by the part number and cannot be changed by a pin; for FCCM use TPS62933F [D1 p.1].

## Packages and pinout

### SOT583 / DRL (8 pins, 1.6 × 2.1 mm nominal, 0.5 mm pitch)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | RT | analog | Frequency select, sampled at enable: open = 500 kHz, GND = 1200 kHz, resistor to GND (8.9–111 kΩ) = 200–2200 kHz [D1 p.3, p.20] | Leave open (500 kHz) |
| 2 | EN | analog | Enable, rising 1.21 V typ, falling 1.17 V typ; internal 0.7 µA pull-up so floating = enabled; max 5.5 V (abs. max 6 V), so use a divider from VIN [D1 p.3, p.5, p.6] | Float, or tie to VIN only if VIN ≤ 5.5 V (assumption: with the 6 V UVLO divider it is used) |
| 3 | VIN | power | Supply and high-side FET; 3.8–30 V; input capacitors directly at VIN/GND [D1 p.3, p.5] | n/a — always connected |
| 4 | GND | ground | Low-side FET source and controller ground [D1 p.3] | n/a — always connected |
| 5 | SW | power | Switch node to inductor [D1 p.3] | n/a — always connected |
| 6 | BST | power | Bootstrap: 100 nF ceramic to SW [D1 p.3] | must be connected |
| 7 | SS | analog | Soft-start capacitor to GND; at least 6.8 nF; must not float [D1 p.4] | must be connected (capacitor) |
| 8 | FB | analog | Feedback input, 0.8 V reference; max 5.5 V [D1 p.4] | must be connected (divider) |

No exposed pad. Pin 1 is at the pin-1 ID corner; pins 1–4 on the left, 5–8 on the right (top view) [D1 p.3].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VIN | -0.3 | 32 | V | [D1 p.5] |
| EN, FB | -0.3 | 6 | V | [D1 p.5] |
| SW DC | -0.3 | 32 | V | [D1 p.5] |
| SW transient < 10 ns | -3 | 33 | V | [D1 p.5] |
| BST | -0.3 | SW + 6 | V | [D1 p.5] |
| BST–SW | -0.3 | 6 | V | [D1 p.5] |
| SS, RT | -0.3 | 6 | V | [D1 p.5] |
| Junction temperature | -40 | 150 | °C | [D1 p.5] |
| Storage temperature | -65 | 150 | °C | [D1 p.5] |
| ESD HBM / CDM | | ±2000 / ±500 | V | [D1 p.5] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Input voltage VIN | 3.8 | | 30 | V | [D1 p.5] |
| Output voltage VOUT | 0.8 | | 22 | V | [D1 p.5] |
| Output current (TPS62933) | 0 | | 3 | A | [D1 p.5] |
| EN / FB voltage | -0.1 | | 5.5 | V | [D1 p.5] |
| Junction temperature | -40 | | 150 | °C | [D1 p.5] |
| VIN UVLO rising / falling (internal) | 3.4 / 3.1 | 3.6 / 3.3 | 3.8 / 3.5 | V | [D1 p.6] |
| FB reference | 792 (25 °C) | 800 | 808 | mV | [D1 p.6] |
| tON_MIN / tOFF_MIN | | 70 / 140 | | ns | [D1 p.7] |
| Quiescent current, shutdown current | | 12 / 2 | | µA | [D1 p.6] |

## Typical application circuit

Buck: VIN → pin 3 with C1/C2 and 100 nF; pin 5 SW → L1 → VOUT with COUT; pin 6 BST → R4 (0–10 Ω) → C5 100 nF → SW; FB divider from VOUT to pin 8; SS pin 7 → C4 to GND; RT open; EN from the UVLO divider. Values below are for 3.3 V / 1 A at 500 kHz, VIN 6.0–8.4 V; the TI reference design (5 V, 3 A, 5.5–30 V in) is [D1 p.28].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1, C2 | MLCC X7R | 2 × 10 µF | ≥ 16 V (25 V preferred, DC-bias derating), 0805/1206 | input bulk at VIN pin | [D1 p.32] |
| C3 | MLCC X7R | 100 nF | ≥ 16 V, 0402/0603, directly at pins 3/4 | HF input decoupling, EMI | [D1 p.32, p.38] |
| C5 | MLCC X5R/X7R | 100 nF | ≥ 16 V | bootstrap BST–SW | [D1 p.29] |
| R4 | resistor | 0 Ω (up to < 10 Ω) | 0402 | BST series, softens SW spike | [D1 p.28, p.29] |
| L1 | shielded power inductor | 4.7 µH | Isat ≥ 5.8 A ideal (≥ 2.5 A absolute minimum, assumption), IRMS ≥ 1.5 A, low DCR | output inductor | [D1 p.30, p.31] |
| COUT | MLCC X7R | 2 × 22 µF (effective ≥ 15 µF required, 40 µF typical) | ≥ 10 V (16 V preferred), 0805 | output | [D1 p.32] |
| RFBT | resistor 1 % | 31.6 kΩ (gives 3.328 V) | 0402 | FB top | [D1 p.19] |
| RFBB | resistor 1 % | 10 kΩ | 0402 | FB bottom | [D1 p.19] |
| C4 | MLCC | 33 nF | 10 V | soft-start ≈ 4.8 ms | [D1 p.22, p.29] |
| R1 | resistor 1 % | 267 kΩ | 0402 | VIN → EN | calculated, [D1 p.21] |
| R2 | resistor 1 % | 58.0 kΩ | 0402 | EN → GND | calculated, [D1 p.21] |
| CFF | optional C0G | 10 pF across RFBT | 50 V | transient help only, normally not needed | [D1 p.33] |

## Design equations

- Feedback: RFBT = (VOUT − 0.8 V) / 0.8 V × RFBB; RFBB = 10 kΩ recommended, RFBT 10–300 kΩ [D1 p.19].
- Example: (3.3 − 0.8)/0.8 × 10 kΩ = 31.25 kΩ → 31.6 kΩ E96, VOUT = 0.8 × (1 + 31.6/10) = 3.33 V (+0.8 %). TI table lists 31.3 kΩ / 10 kΩ for 3.3 V [D1 p.32].
- Inductor: L = (VIN − VOUT)/(fSW × K × IOUT_MAX) × VOUT/VIN, K ≈ 0.4; ΔIL = VOUT/VIN_MAX × (VIN_MAX − VOUT)/(L × fSW); IL_PEAK = IOUT + ΔIL/2; IL_RMS = √(IOUT² + ΔIL²/12) [D1 p.30]. Ripple should not fall below about 10 % of 3 A (0.3 A) to avoid subharmonic oscillation [D1 p.31].
  Example: TI table 3.3 V / 500 kHz → 4.7 µH [D1 p.32]. At VIN = 8.4 V, 1 A: ΔIL = 3.3/8.4 × 5.1/(4.7 µH × 500 kHz) = 0.85 A, IL_PEAK = 1.43 A, IL_RMS = 1.01 A (own calculation).
- Output ripple: ΔVC = ΔIL/(8 × fSW × COUT), ΔVESR = ΔIL × ESR [D1 p.31]. Example: 0.85 A/(8 × 500 kHz × 30 µF) ≈ 7 mV (effective 30 µF assumed).
- UVLO divider: R1 = (VSTART × VEN_FALL/VEN_RISE − VSTOP) / (Ip × (1 − VEN_FALL/VEN_RISE) + Ih); R2 = R1 × VEN_FALL / (VSTOP − VEN_FALL + R1 × (Ip + Ih)); Ip = 0.7 µA, Ih = 1.4 µA, VEN_RISE 1.21 V, VEN_FALL 1.17 V; hysteresis > 0.5 V recommended [D1 p.21].
  Example: VSTART = 6.6 V, VSTOP = 6.0 V → R1 = 268 kΩ → 267 kΩ; R2 = 57.9 kΩ → 58.0 kΩ. Check: stop = 1.17 × 325/58 − 267 k × 2.1 µA = 6.0 V; start = 1.21 × 325/58 − 267 k × 0.7 µA = 6.6 V; VEN at 8.4 V = 1.5 V (< 5.5 V). Divider draws 8.4 V/325 kΩ = 26 µA.
- Soft start: tSS = CSS × 0.8 V / ISS, ISS = 5.5 µA [D1 p.22]. Example: 33 nF → 4.8 ms; 6.8 nF gives about 1 ms (minimum) [D1 p.4].
- Frequency: fSW(kHz) = 17293 × RT(kΩ)^−0.942 [D1 p.20]. Not used (RT open).
- Mode/headroom: VIN_MIN w/o foldback = VOUT/(1 − fSW × tOFF_MIN) [D1 p.23]. Example: 3.3/(1 − 500 kHz × 140 ns) = 3.55 V, so 4.5 V from USB is fine (frequency foldback extends further).

## Required external components

- Input: 2 × 10 µF X7R + 100 nF at pins 3/4; use 16–25 V parts for 8.4 V (DC-bias loss is large for MLCC). With long battery leads add 20–100 µF electrolytic/polymer in parallel to damp ringing [D1 p.32, p.39].
- Bootstrap 100 nF ≥ 16 V between BST and SW [D1 p.29]. SS capacitor ≥ 6.8 nF mandatory [D1 p.4].
- USB/VBUS path (design agent's topology): Schottky diode from VBUS to VIN. VIN falls to about 4.5–4.7 V; the divider UVLO above (stop 6.0 V) would then keep the converter off on USB alone. Either accept that (USB only charges), or feed the EN divider from a node that is higher than 6.6 V when only USB is present (not possible), or use a separate rule (e.g. GPIO/OR) — this is a design decision; the datasheet does not cover it. Internal UVLO alone is 3.6 V rise / 3.3 V fall [D1 p.6].
- The input must not fall more than 0.3 V below VOUT; if the output can be back-fed, add a Schottky VIN–VOUT [D1 p.39].
- Do not use snap-back (thyristor) TVS at the input [D1 p.39].

## Layout guidelines

- Tiny hot loop CIN – VIN pin – GND pin; place L, CIN, COUT and IC on the same layer; keep VIN/GND traces wide with vias [D1 p.40].
- 100 nF at VIN/GND pins as close as possible [D1 p.40].
- SW trace short and wide; BST capacitor and resistor next to pins 6/5, trace > 10 mil [D1 p.40].
- FB divider close to pin 8, separate VOUT sense trace to RFBT, away from SW/inductor, preferably ground-shielded [D1 p.40].
- SS capacitor close to the IC with short traces [D1 p.40].
- Recommended 2-layer board, 2 oz copper; solid ground on bottom with many vias under/around the IC and CIN/COUT for heat [D1 p.40, p.41]. TI measured RθJA 60.2 °C/W on the EVM; the JEDEC value 112 °C/W is not for design use [D1 p.6].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT-5X3 DRL0008A (SOT583-8) | 1.6 × 2.1 (1.5–1.7 × 2.0–2.2), height ≤ 0.6 | 0.5 | none | Regulator_Switching:TPS62933 | Package_TO_SOT_SMD:SOT-583-8 |

Library names are unverified (no access to the KiCad libraries): if the symbol is missing, draw a custom one from the pin table; check the footprint against the land pattern below.

Land pattern (example, [D1 p.49]): 8 pads 0.67 × 0.3 mm, pitch 0.5 mm, left/right pad column centres 1.48 mm apart, rows at ±0.25 and ±0.75 mm; non-solder-mask-defined preferred (mask opening up to 0.05 mm larger). Stencil 0.1 mm thick, apertures same as pads 0.67 × 0.3 mm [D1 p.50]. Pin 1 is top-left, pins count counter-clockwise (pin 4 bottom left, pin 5 bottom right). Body outline [D1 p.48].

## Errata and pitfalls

- No errata sheet was found; revision D history only adds variants [D1 p.2].
- PFM operation causes variable-frequency output ripple at light load; for ESP32 WiFi bursts (RF-sensitive) consider TPS62933F (FCCM, Iq 125 µA, same footprint) [D1 p.1, p.6]. Not verified against the ESP32-S3 requirements.
- SS must never float; RT is read only at enable (changing RT needs an EN toggle) [D1 p.4, p.19].
- EN absolute maximum is 6 V: never connect EN straight to 8.4 V [D1 p.5].
- Hiccup mode after UVP: off time 10.5 × tSS (≈ 50 ms with 33 nF) [D1 p.7].
- Output capacitance above the recommended range may affect start-up and stability [D1 p.32].
- Thermal shutdown 165 °C, hysteresis 30 °C [D1 p.7].

## Sources

- [D1] Texas Instruments TPS62933 datasheet, SLUSEA4D rev D (August 2022), https://www.ti.com/lit/ds/symlink/tps62933.pdf, accessed 2026-10-22. Page numbers are the printed datasheet pages; the package pages (p.48–50) are PDF page numbers.
