---
mpn: TPS63000DRCR
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SLVS520C, rev C, October 2015; package addendum 10-Nov-2025)
user_edited: false
---

# TPS63000DRCR — 1.8–5.5 V input, adjustable (1.2–5.5 V) single-inductor buck-boost, 1.8 A switches

## Summary

Four-switch synchronous buck-boost converter, adjustable output (TPS63001 = fixed 3.3 V, TPS63002 = fixed 5 V, same die family) [D1 p.1]. Notes cover the DRC package (VSON-10, 3×3 mm, exposed pad), orderable TPS63000DRCR (3000 pcs reel; DRCT = 250 pcs) [D1 p.19]. Operating point used: VOUT = 3.3 V, VIN 3.0–4.4 V (Li-ion/USB via a power-path charger), Ipeak 0.6 A, Iavg 0.15 A. Typical switch current limit 1.8 A, f = 1.25–1.5 MHz, power-save mode at light load [D1 p.5, p.9]. Internal loop compensation: LC values must follow the datasheet [D1 p.10].

## Packages and pinout

### DRC (VSON-10, 3×3 mm, top view; pins 1–5 left side top to bottom, 6–10 right side bottom to top) [D1 p.3]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | VOUT | output | Buck-boost output [D1 p.3] | n/a — always connected |
| 2 | L2 | I/O (switch node) | Inductor connection 2 [D1 p.3] | n/a — always connected |
| 3 | PGND | ground | Power ground [D1 p.3] | n/a — always connected |
| 4 | L1 | I/O (switch node) | Inductor connection 1 [D1 p.3] | n/a — always connected |
| 5 | VIN | power | Supply of power stage [D1 p.3] | n/a — always connected |
| 6 | EN | input | 1 = enabled, 0 = shutdown (load disconnected). VIL ≤ 0.4 V, VIH ≥ 1.2 V; input current 0.01 µA typ [D1 p.3, p.5]. No internal pull-up/down specified | Tie to VIN (always on); must not float |
| 7 | PS/SYNC | input | 0 = power-save enabled, 1 = forced PWM, clock = sync (1.25–1.8 MHz) [D1 p.3, p.9]. Same thresholds as EN | Tie to GND (power-save, best efficiency at 0.15 A) or VIN (forced PWM); must not float |
| 8 | VINA | power | Supply of control stage; UVLO 1.5/1.7/1.8 V (min/typ/max, falling) [D1 p.3, p.5] | n/a — always connected (via R3 100 Ω from VIN, C3 0.1 µF to GND) |
| 9 | GND | ground | Control/logic ground [D1 p.3] | n/a — always connected |
| 10 | FB | input | Feedback, regulates to 500 mV (adjustable); must go to VOUT on fixed versions [D1 p.3, p.5] | n/a — always connected (divider) |
| EP | PGND | ground | Exposed thermal pad, connected to PGND [D1 p.3] | n/a — solder to PGND |

Grounds: PGND and GND must be joined at only one point, close to the GND pin [D1 p.7].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VIN, VINA, L1, L2, VOUT, PS/SYNC, EN, FB | -0.3 | 7 | V | [D1 p.4] |
| Junction temperature | -40 | 150 | °C | [D1 p.4] |
| Storage temperature | -65 | 150 | °C | [D1 p.4] |
| ESD HBM / CDM | | 2000 / 1000 | V | [D1 p.4] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Supply voltage VIN, VINA | 1.8 | | 5.5 | V | [D1 p.4] |
| Input voltage for start-up | 1.9 | | 5.5 | V | [D1 p.5] |
| Output voltage (adjustable) | 1.2 | | 5.5 | V | [D1 p.5] |
| Ambient temperature | -40 | | 85 | °C | [D1 p.4] |
| Junction temperature | -40 | | 125 | °C | [D1 p.4] |
| FB voltage | 495 | 500 | 505 | mV | [D1 p.5] |
| Switch current limit (VIN = 3.6 V) | 1600 | 1800 | 2000 | mA | [D1 p.5] |
| Quiescent current, IOUT = 0, VIN = 3.6 V, VOUT = 3.3 V | | VIN 1 + VINA 40 + VOUT 4 = ~45 | VIN 1.5, VINA 50, VOUT 6 | µA | [D1 p.5] |
| Shutdown current (EN = 0) | | 0.1 | 1 | µA | [D1 p.5] |
| Switch on-resistance high/low side | | 100 / 100 | | mΩ | [D1 p.5] |
| Thermal RθJA (DRC) | | 46.8 (table) / 48.7 (text) | | °C/W | [D1 p.4, p.16] |

Output current vs. VIN (VOUT = 3.3 V): the datasheet gives only Figure 1 for TPS63001 (fixed 3.3 V, same power stage), no table. Read off the graph (approximate, ±100 mA): ~1100–1200 mA at VIN 3.0 V; ~850–900 mA at VIN 2.4 V; ~1400 mA at 3.4–4.2 V. Text: 1200 mA at VIN 3.6–5.5 V (buck), 800 mA at VIN > 2.4 V (boost) [D1 p.1, p.6]. Peak 0.6 A is therefore covered down to VIN 2.4 V; 0.6 A is within margin at 3.0 V.

## Typical application circuit

Adjustable-output circuit [D1 p.10, Fig. 2]: Inductor L1 is connected between pin 4 (L1) and pin 2 (L2). VIN net → pin 5 (VIN), C1 to PGND, and via R3 (100 Ω) → pin 8 (VINA) with C3 (0.1 µF) from VINA to GND. EN (pin 6) and PS/SYNC (pin 7) tied to VINA/VIN (datasheet figure) — here PS/SYNC → GND for power-save. VOUT (pin 1) → C2 to PGND; divider R1 from VOUT to FB (pin 10), R2 from FB to GND (pin 9). VIN source here: OUT pin of BQ24074 (3.0–4.2 V battery, 4.4 V on USB, within 1.8–5.5 V).

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| U1 | TPS63000DRCR | adjustable, 1.2–5.5 V out | VSON-10 | buck-boost | [D1 p.1] |
| L1 | inductor | 2.2 µH | Isat ≥ 2 A (assumption: current limit 1.8 A typ, 2.0 A max); low DCR; DCR not specified in D1 | pins 4–2; datasheet uses TDK VLF4012-2R2 | [D1 p.10] |
| C1 | ceramic X7R | 10 µF | 6.3 V or higher, 0603 | input, at VIN/PGND (min 4.7 µF) | [D1 p.10, p.12] |
| C2 | ceramic X7R | 2 × 10 µF (≥ 15 µF effective recommended) | 6.3 V, 0603 (use ≥ 10 V for DC-bias margin, assumption) | output, at VOUT/PGND | [D1 p.10, p.12] |
| C3 | ceramic X7R | 0.1 µF | 6.3 V+ | VINA filter | [D1 p.10] |
| R3 | resistor | 100 Ω | 0.063 W | VINA filter (VIN → VINA) | [D1 p.10] |
| R1 | resistor | 1.0 MΩ (1 %) | | VOUT → FB | [D1 p.11] |
| R2 | resistor | 178 kΩ (E96, 1 %) | | FB → GND | [D1 p.11] |
| Cff | ceramic C0G | 2.2 pF | | parallel to R1, optional improves control | [D1 p.11] |

Recommended inductor series [D1 p.11]: Coilcraft LPS3015, LPS4012; Murata LQH3NP; Tajo Yuden NR3015; TDK VLF3215, VLF4012.

## Design equations

- R1 = R2 × (VOUT / VFB − 1), VFB = 500 mV; keep R2 ≤ 500 kΩ (divider current ≥ 1 µA), TI recommends R2 ≈ 200 kΩ [D1 p.11].
- Example: VOUT = 3.3 V, R2 = 178 kΩ → R1 = 178 k × (3.3/0.5 − 1) = 997 kΩ → 1.0 MΩ (E96/E24); resulting VOUT = 0.5 × (1 + 1000/178) = 3.31 V. (D1 example: R1 = 1 MΩ for 3.3 V.)
- Cff = 2.2 µs / R1 [D1 p.11]. Example: 2.2 µs / 1 MΩ = 2.2 pF.
- Boost duty D = (VOUT − VIN)/VOUT; IPEAK = Iout/(η(1−D)) + VIN·D/(2·f·L); choose Isat ≥ 1.2 × IPEAK, evaluated at minimum boost VIN [D1 p.12]. (D1 text says f typ 2.5 MHz in this equation, but the electrical table gives 1.25–1.5 MHz [D1 p.5]; I used 1.25 MHz.)
- Example (own calculation): VIN = 3.0 V, Iout = 0.6 A, η = 0.9, L = 2.2 µH: D = 0.091, IPEAK = 0.733 + 0.05 = 0.78 A. At VIN = 2.4 V: D = 0.27, IPEAK ≈ 0.92 + 0.12 = 1.04 A. With the 20 % margin: ≥ 1.25 A; 2 A chosen as limit-proof value (assumption).

## Required external components

- Input C1 ≥ 4.7 µF (10 µF used), as close as possible to VIN and PGND [D1 p.12].
- Output C2 nominal 15 µF recommended, no upper limit [D1 p.12]; with X5R/X7R DC-bias derating use 2 × 10 µF or more.
- VINA filter 100 Ω + 0.1 µF [D1 p.10].
- ESP32-S3 bulk: extra 22–47 µF near the load is advisable for 0.6 A peaks (assumption); larger output C is allowed [D1 p.12].
- Efficiency at 0.15 A (TPS63001, 3.3 V, power-save, from Figs. 3 and 5 [D1 p.12–13], approximate): about 85–90 % at VIN 3.0–4.2 V (at 100 mA: ~80 % at 3.0–3.3 V dip region, ~90 % at 3.6–3.8 V); about 80 % near VIN = 3.3 V (VIN ≈ VOUT). Not tabulated; VIN 4.4 V is beyond the plotted range (to 5.3 V; efficiency decreases mildly). Adjustable version curves not given.
- Soft start: current limit ramps from 400 mA; short-circuit handling; no soft-start pin [D1 p.9]. Load disconnected in shutdown, VOUT may fall below VIN [D1 p.8].

## Layout guidelines

- Wide, short traces for the power path; C1, C2 and L1 as close to the IC as possible [D1 p.16].
- Separate power ground (PGND, C1, C2) and control ground (GND, R2, C3); join at one point close to the GND pin. Divider R1/R2 close to the GND pin with short traces away from power ground tracks [D1 p.7, p.16].
- Thermal pad soldered to PGND; RθJA ≈ 48.7 °C/W; max dissipation ≈ 820 mW at 85 °C ambient [D1 p.16]. Via count/size: not specified [D1] (assumption: 4–6 vias, 0.3 mm drill, tied into PGND plane).
- Layout example Fig. 20 [D1 p.16]: inductor on top of IC pins 2/4, caps on VIN/VOUT sides, R1/R2 at the bottom side.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| VSON-10 DRC (TI DRC0010J) | 3 × 3 (2.9–3.1), height 0.8–1.0 | 0.5 [D1 p.23] | 1.65 ± 0.1 × 2.4 ± 0.1 mm, connect to PGND [D1 p.23] | Regulator_Switching:TPS63000 | no exact match — closest: Package_SON:Texas_DRC0010J_ThermalVias (name unverified), differences: not checked against the TI pads incl. 4 EP tabs, see Land pattern |

Symbol and footprint names are taken from the request; I had no read access to the KiCad libraries and could not verify them. Check in KiCad: symbol pin numbers must match the table above (1 VOUT, 2 L2, 3 PGND, 4 L1, 5 VIN, 6 EN, 7 PS/SYNC, 8 VINA, 9 GND, 10 FB, EP = PGND). Pin-1 index area at top-left corner; optional chamfer on the exposed pad near pin 1 [D1 p.23].

## Land pattern

TI example land pattern (DRC0010J), PDF pages 23–25 of datasheet.pdf (Package Outline / Example Board Layout / Example Stencil). Origin = package centre, x right, y down, top view. Pins 1–5 on the left (x = −1.4), top to bottom; pins 6–10 on the right (x = +1.4), bottom to top. Pad centres derived from the dimensions (2.8 mm between the two pad-column centrelines, 0.5 mm pitch).

| Pad | X (mm) | Y (mm) | W (mm) | H (mm) | Drill (mm) | Source |
|---|---|---|---|---|---|---|
| 1 | -1.4 | -1.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 2 | -1.4 | -0.5 | 0.6 | 0.24 | - | [D1 p.24] |
| 3 | -1.4 | 0.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 4 | -1.4 | 0.5 | 0.6 | 0.24 | - | [D1 p.24] |
| 5 | -1.4 | 1.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 6 | 1.4 | 1.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 7 | 1.4 | 0.5 | 0.6 | 0.24 | - | [D1 p.24] |
| 8 | 1.4 | 0.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 9 | 1.4 | -0.5 | 0.6 | 0.24 | - | [D1 p.24] |
| 10 | 1.4 | -1.0 | 0.6 | 0.24 | - | [D1 p.24] |
| 11 (EP, main) | 0.0 | 0.0 | 1.65 | 2.4 | - | [D1 p.24] |
| 11 (EP tab, top-left) | -0.25 | -1.45 | 0.25 | 0.5 | - | [D1 p.24] |
| 11 (EP tab, top-right) | 0.25 | -1.45 | 0.25 | 0.5 | - | [D1 p.24] |
| 11 (EP tab, bottom-left) | -0.25 | 1.45 | 0.25 | 0.5 | - | [D1 p.24] |
| 11 (EP tab, bottom-right) | 0.25 | 1.45 | 0.25 | 0.5 | - | [D1 p.24] |

- Pad 11 is one electrical pad (main rectangle plus 4 tabs, overall height 3.4 mm, tabs extend from y = ±1.2 to ±1.7); tabs' exact x offsets read from the drawing (0.5 mm between tab centres; the bottom tab dimension (0.575) is drawn differently — assumption: symmetric as in the package outline [D1 p.23]). Pad corners R0.05 [D1 p.24].
- Optional thermal vias ∅0.2 mm (4 shown in TI's example, positions not dimensioned); TI recommends filled/plugged/tented vias under paste [D1 p.24].
- Solder mask: non-solder-mask-defined preferred, mask opening up to 0.07 mm larger all around [D1 p.24].
- Paste (0.125 mm stencil, 80 % coverage on EP): signal pads 0.6 × 0.24 mm same as copper; EP paste as two apertures 1.5 × 1.06 mm (x centred, centred at y ≈ ±0.63 from centre), plus four tab apertures 0.25 × 0.34 mm [D1 p.25].
- Courtyard: not specified [D1 p.23–25] (assumption: 0.25 mm beyond copper → about 3.3 × 3.9 mm, by IPC convention).
- Body: 3.0 × 3.0 mm nominal (2.9–3.1), height 0.8–1.0 mm; terminals 0.3–0.5 × 0.18–0.30 mm; pad row span 2.4 ± 0.1 mm [D1 p.23].

Hotplate/reflow: Level 2, 260 °C peak, 1 year floor life [D1 p.19]; pads are under the body (no leads), so reflow (hotplate or oven) with paste works; hand soldering is difficult (exposed pad must be soldered). Reasonable but my assessment, not a datasheet statement.

## Errata and pitfalls

- TPS63000 Mouser stock exists; TPS63001DRCR showed stock 0 (on order 2027) — check availability.
- FB divider on a 1 MΩ range: keep leakage and stray capacitance low; fixed version FB tied to VOUT has 1 MΩ internal impedance [D1 p.5].
- PS/SYNC and EN must not float. EN low: output disconnected from VIN.
- D1 equation 4 states 2.5 MHz, table says 1.25–1.5 MHz (inconsistent in datasheet).
- Comparison TPS63001 (fixed 3.3 V): same pinout, FB → VOUT, removes R1, R2, Cff (3 parts), no tolerance error from the divider; only downside: not adjustable. Better for this application if stock is available (same price, EUR 2.31 vs 2.30 at 1 pc).
- Within the BQ24074 context: OUT 4.4 V on USB and 3.0–4.2 V on battery stay inside 1.8–5.5 V. EN may be tied to VIN; startup VIN ≥ 1.9 V.

## Sourcing (Mouser, as of 2026-11-12)

- TPS63000DRCR: Mouser 595-TPS63000DRCR, Active (Mouser lists 595-TPS63000DRCT as replacement/variant), stock 7766, lead time 182 days, MOQ 1 / multiple 1; €2.30 (1), €1.72 (10), €1.57 (25), €1.41 (100), €1.33 (250), €1.30 (500), €1.27 (1000), €1.20 (3000), €1.17 (6000). Datasheet URL: not given by Mouser.
- TPS63001DRCR: Mouser 595-TPS63001DRCR, Active, stock 0 (on order 9000 on 2027-05-24, 18000 on 2027-07-05), €2.31 (1), €1.73 (10), €1.58 (25), €1.41 (100), €1.27 (1000).

## Sources

- [D1] TI TPS63000/1/2 datasheet, SLVS520C (Oct 2015), https://www.ti.com/lit/ds/symlink/tps63000.pdf, accessed 2026-11-12
