---
mpn: MCP6562T-E_SN
manufacturer: Microchip
datasheet: datasheet.pdf (DS20002139E, rev E, 2020)
user_edited: false
---

# MCP6562T-E/SN — dual 1.8–5.5 V push-pull output comparator with internal hysteresis, SOIC-8

## Summary

Dual CMOS comparator, 1.8 V to 5.5 V supply, 100 µA typ per comparator, push-pull (rail-to-rail) output, input range VSS−0.3 V to VDD+0.3 V, internal hysteresis 1–5 mV, no phase reversal [D1 p.1, p.3, p.17]. Suffix: T = tape and reel, E = -40…+125 °C, SN = SOIC-8 150 mil (marking "MCP6562E SN") [D1 p.25]. The same datasheet covers MCP6561/1R/1U/4. Examples use VDD = 5 V. Page numbers are PDF page = printed page. Values marked "assumption" or "not from datasheet" are not datasheet values.

## Packages and pinout

### SOIC-8 (8 pins, 3.90 mm body) [D1 p.1, p.15]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | OUTA | output | Comparator A push-pull output [D1 p.15] | leave open |
| 2 | -INA (VINA-) | input | Comparator A inverting input [D1 p.15] | tie to a valid level (see unused-comparator circuit, below) |
| 3 | +INA (VINA+) | input | Comparator A non-inverting input | same |
| 4 | VSS | ground | Negative supply | n/a — always connected |
| 5 | +INB (VINB+) | input | Comparator B non-inverting input | tie to valid level |
| 6 | -INB (VINB-) | input | Comparator B inverting input | tie to valid level |
| 7 | OUTB | output | Comparator B push-pull output | leave open |
| 8 | VDD | power | Positive supply, 1.8–5.5 V; bypass 0.01–0.1 µF within 2 mm [D1 p.15, p.19] | n/a — always connected |

Unused comparator: Fig. 4-11 [D1 p.20] (drawn for the MCP6564) shows both inputs tied together to VDD, output left open; this prevents toggling and crosstalk. Applies equally to the MCP6562. No internal pull-ups/downs are specified.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDD − VSS | | 6.5 | V | [D1 p.3] |
| Analog input (VIN+, VIN-) | VSS − 1.0 | VDD + 1.0 | V | [D1 p.3] (also see current limit) |
| All other inputs and outputs | VSS − 0.3 | VDD + 0.3 | V | [D1 p.3] |
| Differential input voltage | | \|VDD − VSS\| | V | [D1 p.3] |
| Output short-circuit current | -25 | 25 | mA | [D1 p.3] |
| Current at input pins | -2 | 2 | mA | [D1 p.3] |
| Current at output and supply pins | -50 | 50 | mA | [D1 p.3] |
| Storage temperature | -65 | 150 | °C | [D1 p.3] |
| Junction temperature | | 150 | °C | [D1 p.3] |
| ESD (HBM / MM) | | ≥ 4 kV / 300 V | | [D1 p.3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Supply voltage VDD | 1.8 | | 5.5 | V | [D1 p.3] |
| Common-mode input range, VDD = 5.5 V | VSS − 0.3 | | VDD + 0.3 | V | [D1 p.3] |
| Common-mode input range, VDD = 1.8 V | VSS − 0.2 | | VDD + 0.2 | V | [D1 p.3] |
| Ambient temperature | -40 | | 125 | °C | [D1 p.4] |
| Quiescent current per comparator (IOUT = 0, 25 °C) | 60 | 100 | 130 | µA | [D1 p.3] |
| Quiescent current, VDD = 5.5 V, typ. histogram | | 97 (avg) | | µA | [D1 p.9, Fig 2-14, informational] |

## Key electrical characteristics (25 °C, VDD 1.8–5.5 V unless stated) [D1 p.3–4]

- Input offset VOS: ±3 mV typ, -10/+10 mV max (VCM = VSS) [D1 p.3]; drift ±2 µV/°C typ.
- Input bias current IB: 1 pA typ (25 °C), 60 pA typ (85 °C), 1500 pA typ / 5000 pA max (125 °C) [D1 p.3]. Offset current ±1 pA typ.
- Hysteresis VHYST: 1.0 mV min, 5.0 mV max (VCM = VSS); typical curves 2.5–4.5 mV over temperature (≈3.5 mV at 25 °C, Fig. 2-4) [D1 p.3, p.7–9]. No "typ" value in the table.
- Propagation delay, 100 mV overdrive, CL = 25 pF: tPHL 34 ns typ at 5.5 V (56 ns at 1.8 V); tPLH 47 ns typ at 5.5 V; max 80 ns [D1 p.4]. Overdrive 10 mV: roughly 65–120 ns (Fig. 2-26 [D1 p.11]).
- Output: VOH ≥ VDD − 0.7 V at -8 mA; VOL ≤ 0.6 V at +8 mA (VDD = 5.5 V); short-circuit ±30 mA typ; output capacitance 8 pF [D1 p.3]. At light load (CMOS gate input) output is essentially rail-to-rail (see Fig. 2-20/2-23 [D1 p.10]).
- Max toggle frequency 4 MHz (5.5 V); rise/fall time 20 ns typ [D1 p.4].
- Input impedance 10^13 Ω ‖ 4 pF (common mode), ‖ 2 pF (differential) [D1 p.3].
- θJA SOIC-8: 149.5 °C/W [D1 p.4].
- Power-up output behavior: **not specified** in the datasheet text. Fig. 2-17 shows IQ rising from ≈1.2–1.5 V of VDD [D1 p.9]; output state below ~1.5 V is undefined.

## Typical application circuit

Single supply: VSS = GND, VDD with local bypass. Non-inverting comparator with external hysteresis (Fig. 4-4, Eq. 4-1) [D1 p.18]; windowed comparator Fig. 4-13 [D1 p.21].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor, X7R/C0G | 0.1 µF (0.01–0.1 µF allowed) | ≥10 V, 0402/0603 | VDD bypass, within 2 mm of pin 8 | [D1 p.15, p.19] |
| R1, R2 | series resistor on inputs | ≥ (VSS − min VIN)/2 mA | | limit input current when input goes below VSS − 0.3 V or above VDD | [D1 p.17, Fig. 4-3] |

## Design equations

- Input series resistor: R ≥ (VSS − minimum expected VIN) / 2 mA [D1 p.17]. Diodes to VDD (D1/D2 in Fig. 4-3) optionally clamp overvoltage; if the ESD diode to VDD is used instead, current must be limited by the resistor to < 2 mA [D1 p.17 text; limit from p.3].
- External hysteresis, non-inverting: VTLH = VREF(1 + R1/RF) − VOL·(R1/RF); VTHL = VREF(1 + R1/RF) − VOH·(R1/RF) [D1 p.18].
- Example: series R for an input that may reach -0.5 V: R ≥ (0 − (−0.5))/2 mA = 250 Ω; the chosen 100 kΩ is far above this [formula D1 p.17; numbers mine]. Overvoltage check (not datasheet): input overvoltage current through 100 kΩ from 20 V into VDD-clamp diode with VDD = 5 V: (20 − 5 − ~0.6)/100 kΩ ≈ 0.14 mA < 2 mA max; from 5.5 V it is ≈0. Calculation is mine; the 2 mA limit is [D1 p.3].

## Required external components

- Bypass 0.01–0.1 µF at VDD within 2 mm [D1 p.19]; optional shared bulk cap within 100 mm [D1 p.15].
- No pull-ups needed (push-pull output).
- Inputs: series resistor if input can go outside VSS−0.3 … VDD+0.3 V [D1 p.17].

## Layout guidelines

- Keep output traces away from input pins. In dual packages OUTA (pin 1) is next to −INA (pin 2), so route outputs away from inputs as in Fig. 4-10 [D1 p.20].
- Bypass cap within 2 mm of VDD [D1 p.19].
- Guard ring around high-impedance inputs if leakage matters (1 pA typ bias; 10^12 Ω board leakage gives 5 pA at 5 V) [D1 p.20]. Not needed with 100 kΩ sources.
- Reduce input current when VCM is below ground: large current can flow out of inputs [D1 p.18, Fig. 2-32].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOIC-8 (SN) | 4.90 × 3.90, overall width 6.00 | 1.27 | none | Comparator:MCP6562 (assumption: exists; pin map to verify) | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm |

Land pattern [D1 p.38]: pad pitch 1.27, pad spacing C = 5.40 mm, pad width max 0.60, pad length max 1.55. KiCad standard SOIC-8 footprint (pad 1.975 × 0.6, span 5.4) is close; verify. KiCad symbol pin mapping: unit 1 pins 1 OUT, 2 −, 3 +; unit 2 pins 5 +, 6 −, 7 OUT; unit 3 pins 4 V−, 8 V+. This matches the datasheet pinout [D1 p.15] (I could not open the KiCad library to confirm the symbol itself).

## Errata and pitfalls

- Input clamp: inputs are ESD-diode clamped to VSS and VDD; keep input current < 2 mA [D1 p.3, p.17].
- Absolute max for analog inputs is VDD + 1 V; when VDD = 5 V this is 6 V, so a 5.5 V fault is fine with series R, but a 20 V fault needs the series resistor: ≥ (20 − 6)/2 mA-type margin is satisfied by 100 kΩ (0.14 mA) [calculation, not datasheet].
- If VDD is unpowered (VBUS absent) while input is driven, current flows via the ESD diode into VDD (source ≈ (VIN − 0.6)/R); with 100 kΩ and 5 V that is ≈ 44 µA. Not covered by the datasheet beyond the 2 mA limit.
- Hysteresis is small (≈3.5 mV typ); total input error ±10 mV offset max + hysteresis. Add noise filtering (RC) if the CC signal is noisy.
- Output rail-to-rail at VDD; a 74LVC1G32 powered from a lower rail than VDD (e.g. 3.3 V) sees VDD-level input; LVC inputs are 5.5 V tolerant (74LVC1G32 datasheet, not checked here).

## Sourcing (Mouser, as of 2026-11-14)

- MCP6562T-E/SN: Mouser 579-MCP6562T-E/SN, lifecycle Active (suggested replacement listed by Mouser: 579-MCP6562-E/SN, the tube variant), stock 10812, lead time 70 days, min order 1 / multiple 1, price breaks: 1 → € 0.666, 25 → € 0.559, 3300 → € 0.506 (EUR). Datasheet: https://www.mouser.com/datasheet/3/282/1/MCP6561-1R-1U-2-4-1.8V-Low-Power-Push-Pull-Output-Comparator-DS20002139E.pdf

## Sources

- [D1] Microchip MCP6561/1R/1U/2/4 datasheet, DS20002139E (2020), https://ww1.microchip.com/downloads/en/DeviceDoc/MCP6561-1R-1U-2-4-1.8V-Low-Power-Push-Pull-Output-Comparator-DS20002139E.pdf, accessed 2026-11-14
