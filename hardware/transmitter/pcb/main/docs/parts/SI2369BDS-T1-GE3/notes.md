---
mpn: SI2369BDS-T1-GE3
manufacturer: Vishay Siliconix
datasheet: datasheet.pdf (Document 77098, rev B, S24-0823, 19-Aug-2024)
user_edited: false
---

# SI2369BDS-T1-GE3 — P-channel 30 V TrenchFET Gen IV MOSFET, SOT-23

## Summary

30 V P-channel power MOSFET in SOT-23, RDS(on) specified only at VGS = -10 V and -4.5 V [D1 p.1-2]. It is a 4.5 V-class device: the guaranteed threshold is up to -2.2 V, and there is no RDS(on) spec at -3.0 V or -2.5 V. **Verdict for a single Li-ion cell (3.0–4.2 V) high-side reverse-polarity / ideal-diode FET with gate to GND, 1.5 A (2 A peak): not adequate at the low end of the cell voltage** (see "Suitability" below). It is fine at ≥ 4.0 V. A -20 V, 2.5 V-rated part such as DMP2035U-7 is recommended instead.

## Packages and pinout

### SOT-23 (TO-236), 3 pins, 2.9 × 1.3 mm body [D1 p.1, p.7]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | G | input | Gate. VGS abs max -20 / +16 V [D1 p.1]. Rg typ 18.3 Ω [D1 p.2] | n/a — always connected (tie to source or drain-side rail via resistor, never float) |
| 2 | S | power | Source (body-diode cathode) [D1 p.1] | n/a — always connected |
| 3 | D | power | Drain (body-diode anode) [D1 p.1] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDS | -30 | | V | [D1 p.1] |
| VGS | -20 | +16 | V | [D1 p.1] |
| ID continuous, TA = 25 °C (1"×1" FR4, t ≤ 5 s) | -5.6 | | A | [D1 p.1] |
| ID continuous, TA = 70 °C | -4.4 | | A | [D1 p.1] |
| IDM (100 µs) | -50 | | A | [D1 p.1] |
| IS body diode, TA = 25 °C | -1.1 | | A | [D1 p.1] |
| PD, TA = 25 °C | | 1.3 | W | [D1 p.1] |
| TJ, Tstg | -55 | 150 | °C | [D1 p.1] |

## Recommended operating conditions

Not given as a separate table in D1; values below are from the ratings and the characteristics. Use 166 °C/W for continuous dissipation.

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Gate drive for specified RDS(on) | -4.5 | | -10 | V | [D1 p.1-2] |
| VGS(th) (guaranteed) | -1 | | -2.2 | V | [D1 p.2] |
| RthJA (1"×1" FR4, t ≤ 5 s) | | 75 | 100 | °C/W | [D1 p.1] |
| RthJA steady state | | | 166 | °C/W | [D1 p.1 note d, p.6] |
| Junction temperature | -55 | | 150 | °C | [D1 p.1] |

## Electrical characteristics (TJ = 25 °C) [D1 p.2]

| Parameter | Condition | Min | Typ | Max | Unit |
|---|---|---|---|---|---|
| VGS(th) | VDS = VGS, ID = -250 µA | -1 | | -2.2 | V |
| VGS(th) temp. coefficient | ID = -250 µA | | -5.1 | | mV/°C |
| RDS(on) | VGS = -10 V, ID = -5 A | | 0.0225 | 0.0270 | Ω |
| RDS(on) | VGS = -4.5 V, ID = -3 A | | 0.0325 | 0.0390 | Ω |
| RDS(on) | VGS = -3.0 V / -2.5 V | not specified [D1] | | | |
| Body diode VSD | IS = -4.4 A, VGS = 0 | | -0.8 | -1.2 | V |
| Ciss / Qg(4.5 V) | | | 745 pF / 6.2 nC | | |
| IGSS | VGS = -20/+16 V | | | 100 | nA |

Temperature behaviour: RDS(on) normalised ≈ 0.80 at -50 °C, 1.0 at 25 °C, ≈ 1.36 at 150 °C for VGS = -4.5 V (≈ +1.2 at 100 °C) [D1 p.3 graph]. Threshold (typ curve) falls from ≈ 1.9 V at -50 °C to 1.7 V at 0 °C, 1.2 V at 125 °C, 0.9 V at 150 °C [D1 p.4]; so cold raises the threshold (≈ +0.23 V at -20 °C vs 25 °C using -5.1 mV/°C).

## Suitability: Li-ion 3.0–4.2 V, 1.5 A / 2 A, gate to GND (VGS = -Vcell)

Values below at -3.0 V are **graph estimates (typical, 25 °C)**, not guaranteed:
- Output characteristic VGS = 3 V: ≈ 2.3 A at VDS 0.5 V, ≈ 3.5 A at 1 V [D1 p.3] → RDS(on) ≈ 0.2–0.25 Ω (ID 1.5–2 A, strongly non-linear, saturating).
- RDS(on) vs VGS curve (ID = 5 A) is already ≈ 0.06 Ω at 3.3 V and rises vertically below ~3.2 V [D1 p.4].
- Transfer curve at 25 °C: no appreciable current below ≈ 2.3–2.5 V [D1 p.3]. So VGS = -2.5 V: effectively off, RDS(on) not usable (not specified); current flows via body diode (≈ 0.6–0.8 V drop, [D1 p.4 diode curve, VSD typ -0.8 V at 4.4 A]).
- Guaranteed worst case: VGS(th) max -2.2 V → at VGS = -3.0 V only 0.8 V overdrive (cold: ≈ -2.4 V → ~0.6 V). Worst-case RDS(on) at 3.0 V can be several times the typ value (no spec).

Estimated at Vcell = 3.0 V, typical, 25 °C (P = I² · R; Example: 1.5 A² × 0.25 Ω = 0.56 W; 2 A: ≈ 0.25–0.3 Ω → 1.0–1.2 W):

| I | Drop (est.) | Dissipation (est.) | Result |
|---|---|---|---|
| 1.5 A | ≈ 0.3–0.4 V | ≈ 0.45–0.6 W → ΔTJ ≈ 75–100 K at 166 °C/W | poor |
| 2 A | ≈ 0.5–0.6 V | ≈ 1.0–1.2 W → exceeds PD 1.3 W at 25 °C once hot | not adequate |

For reference, at -4.5 V the max RDS(on) is 39 mΩ (×1.2 hot ≈ 47 mΩ): 1.5 A → ≈ 0.07 V, 0.09 W; 2 A → ≈ 0.09 V, 0.19 W. So the part is good only when Vcell ≥ ~4.0 V (not the whole discharge range). Conclusion: **not adequate** for a 3.0 V cut-off; since the load is typically a regulator, the drop at low cell voltage also eats the regulator headroom.

## Better SOT-23 P-FET alternatives (Mouser, as of 2026-11-14)

- **DMP2035U-7** (Diodes Inc., Mouser 621-DMP2035U-7): -20 V, RDS(on) max 35 mΩ at -4.5 V, 45 mΩ at -2.5 V (ID = -4 A), 62 mΩ at -1.8 V, VGS(th) -0.4 to -1.0 V [D2: web summary of Diodes DS31830 rev 11 and diodes.com part page; PDF not opened/verified by me]. At -3.0 V ≤ ~45 mΩ: 1.5 A → ≈ 68 mV, 0.10 W; 2 A → ≈ 90 mV, 0.18 W (calculated from max at -2.5 V, ×~1.2 hot). Recommended. VGS abs max is ±8-12 V class (check D2 before using with 4.2 V: fine). Stock 1905, €0.593 @1.
- SI2301CDS-T1-GE3 (Mouser 781-SI2301CDS-T1-GE3, -20 V, 8 V VGS): 0 stock now, 155 807 on order from 2027-04; marked with suggested replacement 78-SI2301CDS-T1-BE3. Its RDS(on) (~0.1 Ω class at 4.5 V, from memory — not verified) is notably worse than DMP2035U; not recommended for 2 A.
- AO3407A: not found at Mouser.
- Other Mouser SOT-23 P-FETs in stock (RDS(on) at -2.5 V not checked): SI2377EDS-T1-BE3 (-20 V, 3.7 A), SI2367DS-T1-BE3 (-20 V, 2.8 A), SI2343CDS-T1-BE3 (-30 V, 4.2 A).

## Typical application circuit

Reverse-polarity use as asked (no application circuit in D1; body diode and VGS limits from [D1 p.1-2]). Drain to battery+, source to load, gate to GND (via optional 10–100 kΩ). Body diode conducts first at power-up, then channel enhances. Reverse battery: VGS = 0 → off, blocks. Fine for ≤ 4.2 V (VGS limit +16 V / -20 V [D1 p.1]); the gate sees Vcell max (4.2 V), well within limits.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| Q1 | SI2369BDS-T1-GE3 P-FET (not recommended below 4.0 V) | RDS(on) 39 mΩ max at -4.5 V | -30 V, 1.3 W | Reverse-polarity switch, D to BAT+, S to load, G to GND | [D1 p.1-2] |
| R1 | resistor, optional | 100 kΩ | 0.1 W, 0603 | Gate to GND (assumption: defined gate level, limits hot-plug transient current) | assumption |

## Design equations

- Conduction loss: P = I² · RDS(on); drop V = I · RDS(on); junction rise ΔTJ = P · RthJA, RthJA = 166 °C/W steady state [D1 p.1, p.6]
- Example: at -4.5 V, 1.5 A, RDS(on) 39 mΩ × 1.2 (hot) ≈ 47 mΩ: V = 70 mV, P = 0.11 W. At -3.0 V (graph estimate 0.25 Ω): V = 0.375 V, P = 0.56 W, ΔTJ ≈ 93 K. Chosen resistor R1 = 100 kΩ (E24).

## Required external components

- Gate resistor R1: 100 kΩ to GND, optional (assumption: not specified in D1).
- Input/output decoupling: not specified in D1; place ≥ 10 µF X5R/X7R 10 V (assumption) on the load side, close to the source pad.
- No protection parts needed for 4.2 V; if hot-plug spikes are possible add a TVS on BAT+ (assumption).

## Layout guidelines

- Not specified in D1. assumption: large copper on drain and source pads (1"×1" FR4 is the thermal reference, RthJA 166 °C/W steady state [D1 p.1]).
- Keep the high-current path short and wide (assumption: ≥ 1 mm trace for 2 A, 1 oz Cu).
- Route the gate trace away from switching nodes; no thermal pad (SOT-23), heat leaves through the drain/source pins [D1 p.7].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT-23 | 2.80–3.04 × 1.20–1.40 (E 2.10–2.64 overall) [D1 p.7] | 0.95 BSC | none | Device:Q_PMOS_GSD (pin 1 = G, 2 = S, 3 = D) | Package_TO_SOT_SMD:SOT-23 |

Check pin mapping: Vishay pin 1 = G, pin 2 = S, pin 3 = D [D1 p.1]. The Vishay PAD pattern page in D1 (p.8) is for a PowerPAK 8×8L, not SOT-23 — do not use it; use the KiCad standard SOT-23 footprint.

## Errata and pitfalls

- 4.5 V-class gate drive; threshold max -2.2 V; no RDS(on) at ≤ -3 V → do not use for ≤ 3.3 V gate drive.
- Body diode (VSD -0.8 V typ) conducts if the channel is not fully on, causing heat.
- Lead time at Mouser shown as 260 days but 311 661 in stock.

## Sourcing (Mouser, as of 2026-11-14)

- SI2369BDS-T1-GE3: Active, no replacement listed; Mouser 78-SI2369BDS-T1-GE3; stock 311 661; lead time 260 days; MOQ 1 / multiple 1; datasheet link: none given by Mouser (https://www.mouser.at/de/ProductDetail/Vishay-Semiconductors/SI2369BDS-T1-GE3?qs=BJlw7L4Cy7%2FFjqpTkdv6Fw%3D%3D); price EUR: 1 €0.636, 10 €0.287, 100 €0.253, 500 €0.193, 3000 €0.147, 9000 €0.133.
- DMP2035U-7: Active; Mouser 621-DMP2035U-7; stock 1905 (+21 000 on 2027-07-21 etc.); lead time 280 days; MOQ 1; EUR: 1 €0.593, 10 €0.411, 100 €0.261, 500 €0.174, 3000 €0.098.
- SI2301CDS-T1-GE3: Active, suggested replacement 78-SI2301CDS-T1-BE3; Mouser 781-SI2301CDS-T1-GE3; stock 0 (155 807 on order); EUR: 1 €1.08, 10 €0.743, 100 €0.47, 500 €0.291, 1000 €0.215, 3000 €0.191.

## Sources

- [D1] Vishay Si2369BDS datasheet, Document 77098, rev B (S24-0823, 19-Aug-2024), docs/parts/SI2369BDS-T1-GE3/datasheet.pdf (local), read 2026-11-14.
- [D2] Diodes Inc. DMP2035U (DS31830 rev 11) as summarised via web search of diodes.com/part/view/DMP2035U and https://www.mouser.com/datasheet/3/175/1/DMP2035U.pdf, accessed 2026-11-14 (PDF fetch timed out; values unverified).
- Mouser API data, as of 2026-11-14.
