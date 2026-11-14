---
mpn: 74LVC1G32GW
manufacturer: Nexperia
datasheet: datasheet.pdf (74LVC1G32, rev 11, 2 December 2016; PDF page = printed page + 1 because of a distributor cover sheet)
user_edited: false
---

# 74LVC1G32GW — single 2-input OR gate, 1.65–5.5 V, 5 V-tolerant inputs, TSSOP5 (SOT353-1 / SC-70-5)

## Summary

Single 2-input OR gate (Y = A OR B) with Schmitt-trigger inputs, 1.65–5.5 V supply, ±24 mA drive at 3.0 V and ±32 mA at 4.5 V, inputs tolerant to 5.5 V regardless of VCC, and IOFF partial-power-down protection [D1 p.1, p.5]. These notes cover 74LVC1G32GW (TSSOP5, SOT353-1, marking "VG", −40…+125 °C) [D1 p.2]. The official Nexperia PDF returned 403 for download; the file is the Nexperia rev. 11 datasheet from a distributor mirror (chipsmall). Rev. 12 (Aug 2018) exists and was not read. The operating point of the examples is VCC = 4.35–5.5 V (USB VBUS) with a push-pull comparator driving A and B and Y driving a 2N7002 gate.

## Packages and pinout

### TSSOP5 / SOT353-1 (5 pins, 2.0 × 1.25 mm body) — same pinout as SC-74A (SOT753)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | B | input | Data input, Schmitt trigger, tolerates up to 5.5 V; leakage ±1 µA max [D1 p.3, p.5] | tie to GND (or VCC); never float |
| 2 | A | input | Data input, same as B [D1 p.3] | tie to GND (or VCC); never float |
| 3 | GND | ground | Ground (0 V) [D1 p.3] | n/a — always connected |
| 4 | Y | output | Push-pull output, Y = A OR B [D1 p.3-4] | leave open |
| 5 | VCC | power | Supply 1.65–5.5 V [D1 p.3, p.5] | n/a — always connected |

Pin 1 is B, pin 2 is A (not "1 A, 2 B"). The OR function is symmetric, so swapping is electrically irrelevant. The KiCad symbol (pins 1,2 inputs, 3 GND, 4 out, 5 VCC) matches. Other packages: XSON6 (SOT886/891/1115/1202): 1 B, 2 A, 3 GND, 4 Y, 5 n.c., 6 VCC; X2SON5 (SOT1226): same as TSSOP5 [D1 p.3].

Function table: L,L→L; any input H→H [D1 p.4].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VCC supply | −0.5 | 6.5 | V | [D1 p.4] |
| VI input voltage (may be exceeded if IIK/IOK observed) | −0.5 | 6.5 | V | [D1 p.4] |
| IIK input clamp current (VI < 0 V) | −50 | — | mA | [D1 p.4] |
| VO output voltage, active mode | −0.5 | VCC + 0.5 | V | [D1 p.4] |
| VO output voltage, power-down (VCC = 0) | −0.5 | 6.5 | V | [D1 p.4] |
| IOK output clamp current | — | ±50 | mA | [D1 p.4] |
| IO output current | — | ±50 | mA | [D1 p.4] |
| ICC / IGND | −100 (GND) | 100 (VCC) | mA | [D1 p.4] |
| Ptot (TSSOP5, derate 4.0 mW/K above 87.5 °C) | — | 250 | mW | [D1 p.4] |
| Tstg | −65 | 150 | °C | [D1 p.4] |

Inputs may exceed VCC (up to 5.5 V recommended, 6.5 V abs max), also with VCC = 0 V [D1 p.1, p.4-5].

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VCC | 1.65 | | 5.5 | V | [D1 p.5] |
| VI | 0 | | 5.5 | V | [D1 p.5] |
| VO active / power-down | 0 | | VCC / 5.5 | V | [D1 p.5] |
| Tamb | −40 | | 125 | °C | [D1 p.5] |
| Input rise/fall Δt/ΔV, VCC 2.7–5.5 V | | | 10 | ns/V | [D1 p.5] |
| VIH, VCC 4.5–5.5 V (−40…125 °C) | 0.7 × VCC | | | V | [D1 p.5] |
| VIL, VCC 4.5–5.5 V (−40…125 °C) | | | 0.3 × VCC | V | [D1 p.5] |
| VIH / VIL, VCC 2.7–3.6 V | 2.0 | | 0.8 | V | [D1 p.5] |
| VOH, IO = −32 mA, VCC 4.5 V | 3.8 (85 °C) / 3.4 (125 °C) | | | V | [D1 p.5] |
| VOL, IO = 32 mA, VCC 4.5 V | | | 0.55 (85 °C) / 0.80 (125 °C) | V | [D1 p.5] |
| VOH/VOL, IO = ∓100 µA | VCC − 0.1 | | 0.10 | V | [D1 p.5] |
| II input leakage (VI = 5.5 V or GND) | | ±0.1 | ±1 (±1 at 125 °C) | µA | [D1 p.5] |
| IOFF (VCC = 0, VI or VO = 5.5 V) | | ±0.1 | ±2 | µA | [D1 p.6] |
| ICC (static) | | 0.1 | 4 | µA | [D1 p.6] |
| ΔICC (input at VCC − 0.6 V, per pin) | | 5 | 500 | µA | [D1 p.6] |
| CI | | 5 | | pF | [D1 p.6] |
| tpd, VCC 4.5–5.5 V | 0.5 | 1.7 | 4.0 (85 °C) / 5.5 (125 °C) | ns | [D1 p.6] |

VIH/VIL are ratio-based (0.7/0.3 × VCC) at 4.5–5.5 V, not 2 V/0.8 V [D1 p.5]. The datasheet gives no rows for VCC between 3.6 and 4.5 V; behaviour at 4.35 V is not specified (see pitfalls).

## Typical application circuit

No application circuit in the datasheet (function and logic diagram: [D1 p.2], pins [D1 p.3]). Use: VCC (pin 5) to the 5 V rail with a bypass capacitor to GND; GND pin 3 to ground plane; A (pin 2) and B (pin 1) to the two comparator outputs; Y (pin 4) to the load (e.g. 2N7002 gate, optionally via 100 Ω–1 kΩ series resistor and 100 kΩ gate pull-down — assumption, not from the datasheet).

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor, X7R/X5R | 100 nF | ≥ 10 V, 0402/0603 | VCC bypass, close to pin 5 | assumption (no recommendation in D1; standard practice) |

## Design equations

- Input thresholds at VCC 4.5–5.5 V: VIH(min) = 0.7 × VCC, VIL(max) = 0.3 × VCC [D1 p.5].
- Example: comparator MCP6562 outputs (VOH ≥ VCC − 0.7 V at −8 mA, VOL ≤ 0.6 V at 8 mA; figures from the design request, MCP6562 datasheet not read): at VCC = 5.0 V, high ≥ 4.3 V vs VIH 3.5 V → margin ≥ 0.8 V; low ≤ 0.6 V vs VIL 1.5 V → margin ≥ 0.9 V. At VCC = 5.5 V: high ≥ 4.8 V vs 3.85 V (0.95 V margin); low 0.6 V vs 1.65 V. Because inputs draw only ±1 µA, the comparator is effectively unloaded, so real levels are ≈ VCC and ≈ 0 V. Using the same ratio extrapolated to VCC = 4.35 V (outside the specified rows): VIH = 3.05 V, VIL = 1.31 V; worst-case high 3.65 V (margin 0.6 V), low 0.6 V (margin 0.7 V) — still recognised.
- Y driving a 2N7002 gate: gate is a capacitive load, DC current ≈ 0. VOH ≥ VCC − 0.1 V at 100 µA, so ≥ 4.25 V at VCC = 4.35 V versus Vgs(th) max 2.5 V (value from the request); VOL ≤ 0.10 V at 100 µA, far below Vgs(th) min 1 V. Peak charging current is limited by the 32 mA drive (VOH ≥ 3.4 V at −32 mA, 4.5 V, 125 °C) [D1 p.5]. Fully enhancing with Vgs ≈ 4.3–5.5 V is determined by the 2N7002 datasheet (not read).

## Required external components

- Bypass: 100 nF ceramic at VCC–GND (assumption; D1 gives no recommendation).
- Unused input: tie to GND or VCC; do not float.
- Optional: series resistor on Y for the MOSFET gate, gate pull-down to define state when VCC is absent (Y is high-impedance-ish/undefined without VCC; output in power-down mode is disabled by IOFF) [D1 p.1].

## Layout guidelines

- D1 contains no layout section or land pattern in the pages read (printed pp.1–11). Use general practice: bypass cap within a few mm of pins 5 and 3, short Y trace to the gate, solid ground (assumption).
- Keep the Y trace to the MOSFET gate short and the GND return on a solid plane (assumption).
- Input transition time ≤ 10 ns/V; Schmitt-trigger inputs tolerate slower edges [D1 p.1, p.5].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT353-1 TSSOP5 / SC-70-5 (JEITA SC-88A, JEDEC MO-203) | D 1.85–2.25, E 1.15–1.35, HE 2.0–2.25, A max 1.1 [D1 p.9] | 0.65 (e), 1.3 (e1) | none | 74xGxx:74LVC1G32 (as given by the request; not verified in the library) | Package_TO_SOT_SMD:SOT-353_SC-70-5 |

The footprint name is from memory and not verified against the installed library; 0.65 mm pitch matches [D1 p.9]. Pin 1 is lower left, pin numbering 1-3 on the bottom row, 4-5 on the top row [D1 p.9]. Land pattern is not in the pages read; compare with the manufacturer's recommended footprint before release.

## Errata and pitfalls

- VCC = 4.35 V (USB low end) is below the 4.5 V lower limit of the 4.5–5.5 V rows; the datasheet does not specify VIH/VIL between 3.6 V and 4.5 V. The 0.7/0.3 × VCC ratio extrapolation holds comfortably here, but is an assumption.
- Pin 1 is B and pin 2 is A (the request said 1 A, 2 B); irrelevant functionally.
- Output VOH is only guaranteed with the load stated; unloaded ≈ VCC.
- Inputs 5.5 V tolerant, but VCC abs max 6.5 V; do not drive inputs above VCC + 0.5 only in the sense of clamp current — inputs have no clamp to VCC, so 5 V inputs with VCC = 3.3 V are allowed [D1 p.1, p.4].
- Comparator outputs not powered while the gate is powered (or vice versa): inputs are high-impedance, safe up to 5.5 V; IOFF covers VCC = 0 V [D1 p.6].
- 125 °C ratings are worse than 85 °C for VOH/VOL.

## Sourcing (Mouser, as of 2026-11-14)

- 74LVC1G32GW,125 — Mouser 771-74LVC1G32GW-G, Nexperia, lifecycle Active, no suggested replacement, stock 160 858, lead time 140 days, min order 1 / multiple 1, on order 51 700 (2026-12-02) and 120 000 (2027-04-26). Prices (EUR): 1: 0.089; 10: 0.054; 25: 0.047; 100: 0.04; 250: 0.036; 500: 0.034; 1000: 0.032; 3000: 0.029; 6000: 0.028. Product page: https://www.mouser.at/de/ProductDetail/Nexperia/74LVC1G32GW125?qs=me8TqzrmIYXJ%2F4wai9GQWQ%3D%3D (Mouser gave no datasheet URL).

## Sources

- [D1] Nexperia 74LVC1G32 datasheet, rev. 11 (2 December 2016), https://datasheet.chipsmall.com/74LVC1G32GW-125/303248.pdf (mirror of the Nexperia datasheet; nexperia.com returned 403), accessed 2026-11-14
- [D2] Mouser part data, mouser_part tool, accessed 2026-11-14
