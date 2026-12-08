---
mpn: JH-D400X-R4
manufacturer: JH (supplier approval sheet, distributed as "XMS D400X-R4 409")
datasheet: datasheet.pdf (Specification for approval, no document number, 2020-06-15)
user_edited: false
---

# JH-D400X-R4 — 4-axis (X, Y, Z-twist) potentiometer joystick, 10 kΩ, with push button

## Summary

Passive 4D joystick with three 10 kΩ ±10 % resistive potentiometers (X, Y, Z = twist of the knob) and a push button in the stick top. It is NOT a Hall sensor [D1 p.2-3]. It has colour-coded flying leads (AWG28, silver-plated, PTFE), no PCB pins [D1 p.3]. The datasheet does NOT give the wire colour to pin assignment, the supply voltage limits, the power rating or the button ratings: not specified [D1]. Examples use an ESP32-S3 ADC with 3.3 V supply.

## Packages and pinout

### Flying-lead joystick (wires, panel mount, 4× Ø2.5 mm holes)

The datasheet shows no pin table or wire colour table [D1 p.2-3]. Lead count/colours: not specified [D1]. The photo shows a bundle of coloured wires [D1 p.2]. Expected logical wiring (assumption: 3 wires per potentiometer = 9 wires + 2 for the button = 11 wires; verify with a multimeter):

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| X1 / X3 | X pot end terminals | analog | Ends of the X track, 10 kΩ ±10 % total [D1 p.3]. Connect one to 3V3, the other to GND | must be connected (else wiper floats/untouched); axis unused: wire still to 3V3/GND, leave wiper open |
| X2 | X wiper | analog out | Wiper, ±25° electrical travel [D1 p.3]; to ADC via RC filter | leave open |
| Y1 / Y3 | Y pot end terminals | analog | as X [D1 p.3] | as X |
| Y2 | Y wiper | analog out | ±25° electrical travel [D1 p.3] | leave open |
| Z1 / Z3 | Z (twist) pot end terminals | analog | as X [D1 p.3] | as X |
| Z2 | Z wiper | analog out | ±45° electrical travel [D1 p.3] (the sheet says "Y axis" in the Z row, an obvious typo) | leave open |
| SW1, SW2 | Push button (in stick top) | switch | Dry contact; ratings and normally-open/closed type not specified [D1]. Measure to verify | leave open |

Pin names above are assumptions (not from the datasheet); identify wires with a multimeter: track ends = 10 kΩ ±10 % across the pair (about 9–11 kΩ), wiper = about 5 kΩ to each end at centre, button = continuity only when pressed.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Supply voltage / power rating of potentiometer | not specified | not specified | V / W | [D1 p.3] |
| Insulation resistance | 50 | | MΩ at 500 VDC, 60 s | [D1 p.3] |
| Storage temperature | not specified | not specified | °C | [D1] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Track resistance | 9 | 10 | 11 | kΩ (±10 %) | [D1 p.3] |
| Operating temperature | -10 | | 80 | °C | [D1 p.3] |
| Temperature coefficient | | | ±400 | ppm/°C | [D1 p.3] |
| Independent linearity | | | ±1 | % | [D1 p.3] |
| Output smoothness | | | 0.5 | % | [D1 p.3] |
| Centre return error | | | ±1.5 | % | [D1 p.3] |
| Operating force X/Y | | 260 ±20 | | gf | [D1 p.3] |
| Operating torque Z | | 350 ±20 | | gf | [D1 p.3] |
| Life | 300000 | | | cycles | [D1 p.3] |
| Supply used here (assumption: ratiometric, 3.3 V is fine for a 10 kΩ pot, 0.33 mA) | | 3.3 | | V | assumption |

## Typical application circuit

Each axis is a voltage divider: end A to 3V3, end B to GND, wiper to an ESP32-S3 ADC pin through a series resistor with a capacitor to GND. The button goes between a GPIO and GND with the internal pull-up (or an external 10 kΩ to 3V3). Pot resistance from [D1 p.3]. Circuit values are assumptions (the datasheet has no application circuit); they follow from the 10 kΩ source impedance.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| R1–R3 | resistor | 1 kΩ | 0603, 0.1 W | wiper series resistor, ESP32 ADC protection | assumption |
| C1–C3 | capacitor, X7R | 100 nF | 10 V, 0603 | anti-alias filter/ADC sample charge reservoir at ADC pin (the pot source is ~2.5 kΩ at centre, 5 kΩ max) | assumption |
| C4 | capacitor, X7R | 100 nF | 10 V | 3V3 decoupling at the joystick connector | assumption |
| R4 | resistor | 10 kΩ | 0603 | button pull-up to 3V3 (optional if internal pull-up enabled) | assumption |
| C5 | capacitor, X7R | 100 nF | 10 V | button debounce (optional) | assumption |

Use the same 3V3 reference net for the pot ends as the ADC supply (ratiometric, so supply noise partly cancels). Use ADC1 channels (ADC2 is limited when Wi-Fi is used) — ESP32 information, not from [D1]. Attenuation 11 dB for the full 0–3.3 V range; ESP32-S3 ADC is nonlinear near the rails, calibrate and ignore the first/last ~100 mV.

## Design equations

- Divider: Vwiper = 3.3 V × Rwiper-GND / Rtotal; at centre ≈ 1.65 V; Rtotal = 10 kΩ ±10 % [D1 p.3]
- Pot current: I = 3.3 V / 10 kΩ = 0.33 mA per axis (about 1 mA for 3 axes)
- Example: electrical travel is ±25° of a 50° resistance angle (X/Y) [D1 p.3], so the full range reaches close to the ends; add software dead-zone and end calibration. RC filter: fc = 1/(2π × (R1 + Rsource) × C1); with 1 kΩ + 2.5 kΩ and 100 nF, fc ≈ 455 Hz.
- Tolerance: ±10 % absolute resistance doesn't affect the ratio. Centre point must be calibrated in firmware (return error ±1.5 % [D1 p.3]).

## Required external components

- Filter RC at each wiper (see table). Keep 3V3 pot supply decoupled.
- Button: pull-up as above; ratings not specified, so keep it a low-current (3.3 V, µA) logic signal.
- Wiper must never be left connected to an ADC while the ends are unpowered above 3.3 V: do not power the pot from 5 V when the ADC is 3.3 V.

## Layout guidelines

- Mounting cut-out Ø41 mm, 4× Ø2.5 mm holes on a 32.5 × 32.5 mm square [D1 p.2].
- Connect via a wire-to-board connector (e.g. 2.54 mm or 1.25/1.0 mm JST; connector choice is an assumption, wire is AWG28, 100 mm or 200 mm [D1 p.3] — the sheet is contradictory: Chinese text says 100 mm, English says 200 mm; confirm length on order).
- Put the RC filter next to the ESP32 ADC pins and route the wipers away from the Wi-Fi/SPI/switching nodes; keep a ground pour under them. Route the pot supply to the connector with the GND return alongside the signals.
- Keep the long flying wires twisted or at least short. Allow clearance for the 49.6 mm wide housing and the 95 mm total height.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| Panel-mount joystick, flying leads | Ø35 knob, housing 49.6 × 40.4, height 95 (52.5 above the panel, 33.5 below; plate 1.5 thick, 26.3 lower-body dimension) [D1 p.2] | n/a (wires) | none | no exact match — closest: Device:R_Potentiometer ×3 + Switch:SW_Push (build a custom symbol or a connector symbol, e.g. Connector_Generic:Conn_01x11) | no exact match — closest: MountingHole:MountingHole_2.5mm ×4 on a 32.5 × 32.5 mm square plus Connector footprint (e.g. Connector_PinHeader_2.54mm:PinHeader_1x11_P2.54mm_Vertical) |

No PCB pins: no solder land pattern is required. Mounting-hole spacing and cut-out as in [D1 p.2].

## Errata and pitfalls

- The datasheet has no wire colour map: measure before wiring. Do not guess.
- Sheet inconsistencies: Z row labelled "Y axis"; wire length 100 mm vs. 200 mm [D1 p.3].
- Test report table (p.4) is empty: no measured data.
- Resistance is ±10 %, supply limit not given; keep to 3.3 V.
- Not Hall: no supply current, no active output; the output impedance is up to 2.5 kΩ at centre (5 kΩ worst-case at 1/2 position of the divider) so ADC sampling needs the capacitor.

## Sources

- [D1] Specification for approval JH-D400X-R4 (10KΩ 50°), 2020-06-15, https://cdn.shopify.com/s/files/1/0174/1800/files/XMS_D400X-R4_409.pdf, accessed 2026-10-20
