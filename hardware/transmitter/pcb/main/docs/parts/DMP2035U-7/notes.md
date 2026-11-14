---
mpn: DMP2035U-7
manufacturer: Diodes Incorporated
datasheet: datasheet.pdf (DS31830, rev 11-2, June 2025)
user_edited: false
---

# DMP2035U-7 — -20 V, ESD-protected P-channel MOSFET, SOT23, 30 mΩ typ at VGS -2.5 V

## Summary

P-channel enhancement MOSFET, VDSS -20 V, VGSS ±10 V, RDS(on) max 35 mΩ at VGS -4.5 V, ID -4.9 A at TA 25 °C (steady state) [D1 p.2]. It has an internal gate-protection diode (ESD only, do not exceed VGSS) [D1 p.1]. The "-7" suffix is the 3,000-piece 7" tape-and-reel [D1 p.1]. Notes cover the use as a high-side reverse-polarity switch on one Li-ion cell (3.0–4.2 V, up to 2 A): drain to battery +, source to load, gate to GND. In that connection VGS = -VBAT = -3.0 … -4.2 V, which is inside the ±10 V rating and fully enhanced. The body diode (drain to source) conducts battery to load at power-up, and blocks when the battery is reversed.

## Packages and pinout

### SOT23 (3 pins, 2.9 × 1.3 mm body)

The datasheet top view and internal schematic show D on the single top pin, G bottom-left, S bottom-right, but the datasheet draws no pin numbers [D1 p.1]. Standard SOT-23 numbering (pin 1 bottom-left, pin 2 bottom-right, pin 3 top) gives 1 = G, 2 = S, 3 = D. That matches KiCad Transistor_FET:AO3401A (1 G, 2 S, 3 D) (the KiCad symbol itself was not checked here).

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | G | input | Gate, ESD diode to source, VGS(th) -0.4 … -1.0 V [D1 p.1-2] | Must be connected (tie to source to turn off) |
| 2 | S | power | Source (load side in reverse-protection use) [D1 p.1] | n/a — always connected |
| 3 | D | power | Drain (battery + side in reverse-protection use); body diode anode [D1 p.1] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDSS | | -20 | V | [D1 p.2] |
| VGSS | -10 | +10 | V | [D1 p.2] |
| ID, VGS = -4.5 V, TA = 25 °C (steady state) | | -4.9 | A | [D1 p.2] |
| ID, TA = 70 °C | | -4.0 | A | [D1 p.2] |
| IDM pulsed | | -24 | A | [D1 p.2] |
| IS body diode continuous | | -1.2 | A | [D1 p.2] |
| PD (min pad / 25×25 mm Cu) | | 0.81 / 1.2 | W | [D1 p.2] |
| TJ, TSTG | -55 | 150 | °C | [D1 p.2] |

## Recommended operating conditions

The datasheet has no recommended-operating table; the values below are the ratings and test conditions [D1 p.2].

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Gate threshold VGS(th) (VDS = VGS, ID = -250 µA) | -0.4 | -0.7 | -1.0 | V | [D1 p.2] |
| RDS(on) VGS -4.5 V, ID -4 A | | 23 | 35 | mΩ | [D1 p.2] |
| RDS(on) VGS -2.5 V, ID -4 A | | 30 | 45 | mΩ | [D1 p.2] |
| RDS(on) VGS -1.8 V, ID -2 A | | 41 | 62 | mΩ | [D1 p.2] |
| Body diode VSD (IS -1 A) | | -0.7 | -1.0 | V | [D1 p.2] |
| IGSS (VGS ±8 V) | | | ±10 | µA | [D1 p.2] |
| IDSS (VDS -20 V) | | | -1.0 | µA | [D1 p.2] |
| Ciss / Qg (VGS -4.5 V) | | 1610 pF / 15.4 nC | | | [D1 p.2] |

## Typical application circuit

The datasheet has no application circuit. Reverse-polarity protection (design-agent proposal, not from D1): BAT+ to drain (pin 3), source (pin 2) to load +, gate (pin 1) to GND (optionally via 10 kΩ–100 kΩ). With the battery connected correctly the body diode first powers the load, then VGS = -VBAT turns the channel on. At VBAT = 3.0 V, RDS(on) ≤ 45 mΩ (VGS -2.5 V max; VGS -3 V is somewhat lower, per the Fig. 3 curves [D1 p.3]).

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| Q1 | DMP2035U-7 | P-FET 23–35 mΩ | -20 V, SOT23 | reverse-polarity switch | [D1 p.2] |
| R1 (optional) | resistor | 10 kΩ–100 kΩ | 0.1 W | gate to GND, limits gate transients | assumption |

## Design equations

- Conduction loss: P = I² × RDS(on); at hot, RDS(on) rises about 1.4× at 150 °C [D1 p.3 Fig. 5].
- Example: I = 2 A, RDS(on) max 45 mΩ (VGS -2.5 V; VGS -3 V is lower) → P = 4 × 0.045 = 0.18 W; voltage drop 90 mV. Temperature rise with min pad RθJA 153.5 °C/W = 28 K; with 25×25 mm Cu RθJA 100 °C/W = 18 K [D1 p.2].

## Required external components

- Optional 10 µF–22 µF ceramic at the load side per the downstream regulator; no part-specific requirement in D1.
- Do not exceed VGS ±10 V; the internal gate diode is only for ESD [D1 p.1 note 5].
- Gate resistor: optional 10 kΩ–100 kΩ to GND (assumption, not in D1).
- No pull-ups or other mandatory parts are specified in D1.

## Layout guidelines

- Not specified in D1. Assumption: keep drain/source copper wide enough for 2 A and add copper on pin 3 (drain) for heat; a 25×25 mm copper plate gives RθJA 100 °C/W [D1 p.2].
- Keep the gate trace short and away from noisy nodes (assumption).
- Place the part near the battery connector so the reverse-polarity path is short (assumption).

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT23 | 2.9 × 1.3 (E1) | 0.95 nominal (e 0.89–1.03; lead span e1 1.78–2.05) [D1 p.6] | none | Transistor_FET:AO3401A (pinout 1 G, 2 S, 3 D, not verified in the library here) | Package_TO_SOT_SMD:SOT-23 |

Datasheet suggested pad layout [D1 p.6]: C = 2.0, X = 0.8, X1 = 1.35, Y = 0.9, Y1 = 2.9 mm. I did not compare it with the KiCad footprint pad dimensions (the standard SOT-23 footprint is normally suitable).

## Errata and pitfalls

- Pin numbers are not printed in D1; the numbering above follows the standard SOT-23 convention (unverified in D1).
- VGS must stay within ±10 V: a Li-ion cell at 4.2 V is fine, but a charger input or a connector at >10 V on the gate side is not.
- Body diode orientation: the drain (pin 3) must be the battery side, otherwise the reverse-protection function is lost.
- Mouser lead time 280 days; stock is limited (see below).

## Sourcing (Mouser, as of 2026-11-14)

- DMP2035U-7: Mouser 621-DMP2035U-7, lifecycle Active, no suggested replacement. Stock 1905; on order 21000 (2027-07-21), 51000 (2027-10-13), 63000 (2027-10-29). Lead time 280 days. Minimum order 1, multiple 1.
- Prices (EUR): 1 = 0.613; 10 = 0.424; 100 = 0.269; 500 = 0.179; 3000 = 0.101.
- Mouser product page: https://www.mouser.at/de/ProductDetail/Diodes-Incorporated/DMP2035U-7?qs=vIZ3oKQCLxpaFf9x%252BzushA%3D%3D (no datasheet URL given by Mouser).

## Sources

- [D1] Diodes Inc. DMP2035U datasheet, DS31830 rev 11-2 (June 2025), https://www.diodes.com/assets/Datasheets/DMP2035U.pdf, accessed 2026-11-14
