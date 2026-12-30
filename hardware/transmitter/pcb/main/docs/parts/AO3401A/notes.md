---
mpn: AO3401A
manufacturer: Alpha & Omega Semiconductor
datasheet: datasheet.pdf (AO3401A, Rev0, Apr. 2007)
user_edited: false
---

# AO3401A — -30 V, -4.3 A P-channel MOSFET, SOT-23

## Summary

Trench P-channel enhancement MOSFET, VDS -30 V, VGS ±12 V, RDS(on) < 55 mΩ at VGS -4.5 V [D1 p.1]. Notes cover SOT-23 (TO-236). Operating point of the question: reverse-polarity protection in the high-side path of a 2S LiPo (6–8.4 V), Drain = battery+, Source = load, Gate = GND, so VGS = -VBAT = -6…-8.4 V, which is inside the ±12 V limit. In this wiring the body diode (anode D, cathode S) conducts at power-up, then the channel turns on; with reversed battery both diode and channel are off.

## Packages and pinout

### SOT-23 (3 pins, TO-236)

The datasheet shows pin letters only (top view: G left, S left-bottom, D right), no pin numbers [D1 p.1]. Standard SOT-23 numbering G=1, S=2, D=3 matches the picture; assumption: numbers are per JEDEC TO-236, not printed in D1.

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | G | input | Gate, ±12 V max to source [D1 p.1] | Must be connected (here: GND, optionally via resistor) |
| 2 | S | power | Source; body diode cathode [D1 p.1] | Must be connected (to load) |
| 3 | D | power | Drain; body diode anode [D1 p.1] | Must be connected (to battery +) |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDS | | -30 | V | [D1 p.1] |
| VGS | -12 | +12 | V | [D1 p.1] |
| ID, TA=25 °C | | -4.3 | A | [D1 p.1] |
| ID, TA=70 °C | | -3.8 | A | [D1 p.1] |
| IDM pulsed | | -25 | A | [D1 p.1] |
| PD, TA=25 °C | | 1.4 | W | [D1 p.1] |
| PD, TA=70 °C | | 0.9 | W | [D1 p.1] |
| TJ, TSTG | -55 | 150 | °C | [D1 p.1] |
| RθJA (1 in² 2 oz Cu) steady state | | 125 (typ 85) | °C/W | [D1 p.1] |
| IS body diode continuous | | -2 | A | [D1 p.2] |

## Recommended operating conditions

Not given separately in D1 (not specified [D1]); use the absolute maximum ratings with margin.

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VGS(th) at VDS=VGS, ID=-250 µA | -0.6 | -1 | -1.3 | V | [D1 p.2] |
| RDS(on) VGS=-10 V, ID=-4.3 A | | 36 | 44 | mΩ | [D1 p.2] |
| RDS(on) VGS=-4.5 V, ID=-3.5 A | | 44 | 55 | mΩ | [D1 p.2] |
| RDS(on) VGS=-2.5 V, ID=-2.5 A | | 62 | 80 | mΩ | [D1 p.2] |
| RDS(on) VGS=-10 V, TJ=125 °C | | 52 | 63 | mΩ | [D1 p.2] |
| RDS(on) VGS=-6 V | | ≈41 (read from graph, 25 °C) | not specified | mΩ | [D1 p.3 Fig.5] |
| IGSS (VGS=±12 V) | | | ±100 | nA | [D1 p.2] |
| VSD (IS=-1 A) | | -0.75 | -1 | V | [D1 p.2] |

## Typical application circuit

Reverse-polarity protection, high side: battery+ → Drain (pin 3); Source (pin 2) → load/rest of circuit; Gate (pin 1) → GND (optionally via 100 kΩ–1 MΩ, assumption: limits surge current). VGS = -VBAT (-6…-8.4 V). Not a circuit from D1 (D1 has none); values derived from D1 data.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| Q1 | AO3401A | – | -30 V, ±12 V VGS | reverse-polarity switch | [D1 p.1] |
| R1 (optional) | resistor | 100 kΩ | 0402 | gate to GND, assumption | – |

## Design equations

- Voltage drop: VDROP = ID × RDS(on); loss P = ID² × RDS(on).
- Example: 1 A, VGS=-4.5 V (max 55 mΩ): 55 mV, 55 mW. VGS=-6 V (≈41 mΩ graph typ; use 55 mΩ as bound): ≈41–55 mV. VGS=-8.4 V (≈39 mΩ typ, between -6 and -10 V curves, 36 mΩ at -10 V): ≈36–55 mV. At TJ=125 °C RDS rises ≈ ×1.4 (Fig.4) [D1 p.3].
- Fully on: |VGS(th)| max 1.3 V, so 6 V gives ample overdrive.
- Max VBAT for VGS limit: 12 V; 8.4 V gives 3.6 V margin.

## Required external components

- Optional zener/TVS from gate to source if hot-plug spikes or a >12 V source are possible (assumption).
- Gate resistor (optional, assumption): 100 kΩ to GND, 0402; not required for function.
- If a charger/other source can raise the load side above 12 V relative to gate, VGS limit is violated.

## Layout guidelines

- D1 gives no layout section (not specified). RθJA 125 °C/W on 1 in² 2 oz Cu [D1 p.1]; at 1 A dissipation is <0.1 W, so no special copper is needed. Use wide traces for the current path.
- Keep gate trace short; route it to GND, not to the load side.
- Put a small copper pour on pins 2 and 3 (assumption) for heat spreading.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT-23 (TO-236) | ≈2.9 × 1.3 (not dimensioned in D1) | 0.95 (standard, not in D1) | none | Transistor_FET:AO3401A (exists in KiCad libs, not verified here) | Package_TO_SOT_SMD:SOT-23 |

Check that the symbol's pin numbers map G=1, S=2, D=3.

## Errata and pitfalls

- Wiring check: P-MOS body diode anode is on Drain, so Drain→battery, Source→load is the correct orientation; swapping makes the diode conduct on reversed battery [D1 p.1 symbol].
- VGS ±12 V is absolute max; 8.4 V is OK, but 2S fully charged plus spikes should stay below 12 V.
- Datasheet is Rev0 (2007) from a mirror; distributor values (e.g. 47/60 mΩ) differ and were not verified against a newer revision.
- Max RDS(on) at -6 V is not specified; the graph value is a typical estimate.

## Sources

- [D1] Alpha & Omega AO3401A datasheet, Rev0 (Apr 2007), https://static.datasheets.com/doc/6022655-alpha-omega-ao3401a-ds.pdf, accessed 2026-11-04
