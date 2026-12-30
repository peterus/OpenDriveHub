---
mpn: MCP23017
manufacturer: Microchip Technology
datasheet: datasheet.pdf (DS20001952D, rev D, June 2022)
user_edited: false
---

# MCP23017 — 16-bit I²C I/O expander, 1.8–5.5 V, 3 address pins, 2 interrupt outputs

## Summary

16 GPIO (ports A and B), I²C client (100 kHz / 400 kHz / 1.7 MHz), address 0100 A2 A1 A0 (0x20–0x27), per-pin ~100 kΩ internal pull-up, interrupt-on-change with INTA/INTB (mirror, open-drain or push-pull, polarity selectable), RESET input. Operating 1.8–5.5 V; 400 kHz is the highest mode valid at 3.3 V (1.7 MHz needs 4.5–5.5 V) [D1 p.1, p.6]. Notes cover the I²C part MCP23017 in SOIC-28W / SSOP-28 / QFN-28; the SPI twin MCP23S17 is not covered. **Important: in this datasheet revision GPA7 and GPB7 are output-only** (IO7 must be written 0 = output) [D1 p.1, p.11, p.18]. Operating point of the question: 3 devices at 3.3 V, addresses 0x20–0x22, wired-OR /INT, 29 inputs with pull-ups, 6 LED outputs. Pin budget: 48 pins; 6 output-only pins (GPA7/GPB7 on each chip) = exactly the 6 LEDs, leaving 42 true input-capable pins for 29 inputs.

## Packages and pinout

### SOIC-28W / SSOP-28 / SPDIP-28 (28 pins; pin numbers identical)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1–7 | GPB0–GPB6 | I/O | Port B bidirectional, optional pull-up (GPPUB) and interrupt-on-change; default input [D1 p.11] | Leave as input with pull-up enabled (or leave open) |
| 8 | GPB7 | I/O | As GPB0 but **output only** on MCP23017 [D1 p.11] | Leave open (output, do not drive externally) |
| 9 | VDD | power | Supply 1.8–5.5 V [D1 p.4] | n/a — always connected |
| 10 | VSS | ground | Ground | n/a — always connected |
| 11 | NC | NC | Not connected (CS on MCP23S17) [D1 p.11] | Leave open |
| 12 | SCL | input | I²C clock, Schmitt trigger; needs external pull-up [D1 p.11] | must be connected |
| 13 | SDA | I/O | I²C data, open-drain; needs external pull-up [D1 p.11] | must be connected |
| 14 | NC | NC | Not connected (SO on MCP23S17) [D1 p.11] | Leave open |
| 15 | A0 | input | Address bit 0; must be externally biased, no internal pull [D1 p.11] | must be tied to GND or VDD |
| 16 | A1 | input | Address bit 1; same [D1 p.11] | must be tied to GND or VDD |
| 17 | A2 | input | Address bit 2; same [D1 p.11] | must be tied to GND or VDD |
| 18 | RESET | input | Active-low hardware reset, Schmitt trigger; must be externally biased [D1 p.11] | tie to VDD (10 kΩ) or to MCU reset/GPIO |
| 19 | INTB | output | Interrupt of port B (or mirrored) [D1 p.11] | Leave open |
| 20 | INTA | output | Interrupt of port A (or mirrored) [D1 p.11] | Leave open |
| 21–27 | GPA0–GPA6 | I/O | Port A bidirectional [D1 p.11] | Input with pull-up or open |
| 28 | GPA7 | I/O | As GPA0 but **output only** [D1 p.11] | Leave open |

### QFN-28 (6 × 6 mm, 0.65 mm pitch) — pin numbers differ [D1 p.11]

GPB4=1, GPB5=2, GPB6=3, GPB7=4, VDD=5, VSS=6, NC=7, SCL=8, SDA=9, NC=10, A0=11, A1=12, A2=13, RESET=14, INTB=15, INTA=16, GPA0–GPA7=17–24, GPB0–GPB3=25–28. EP (pin 29): exposed pad, connect to VSS or leave unconnected [D1 p.11].

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| EP | Exposed pad | ground | Connect to VSS or leave floating [D1 p.11] | Connect to GND |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDD to VSS | -0.3 | 5.5 | V | [D1 p.3] |
| Any other pin to VSS | -0.6 | VDD + 0.6 | V | [D1 p.3] |
| Current out of VSS pin | | 150 | mA | [D1 p.3] |
| Current into VDD pin | | 125 | mA | [D1 p.3] |
| Output current per pin (sink or source) | | 25 | mA | [D1 p.3] |
| Input / output clamp current | | ±20 | mA | [D1 p.3] |
| Total power dissipation | | 700 | mW | [D1 p.3] |
| Ambient under bias | -40 | 125 | °C | [D1 p.3] |
| ESD (HBM : MM) | | 4 kV : 400 V | | [D1 p.3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Supply VDD | 1.8 | | 5.5 | V | [D1 p.4] |
| VIL (GPIO, SCL, SDA, RESET) | VSS | | 0.2 VDD | V | [D1 p.4] |
| VIH (GPIO, SCL, SDA, RESET) | 0.8 VDD | | VDD | V | [D1 p.4] |
| VIL / VIH address pins A0–A2 (TTL) | VSS / 0.25 VDD + 0.8 | | 0.15 VDD / VDD | V | [D1 p.4] |
| VOL GPIO | | | 0.6 (IOL = 8 mA, VDD = 4.5 V) | V | [D1 p.4] |
| VOH GPIO | VDD − 0.7 (IOH = −3 mA, VDD = 4.5 V) | | | V | [D1 p.4] |
| VOL INT | | | 0.6 (IOL = 1.6 mA, VDD = 4.5 V) | V | [D1 p.4] |
| VOL SDA | | | 0.6 (3 mA, 1.8 V) / 0.8 (3 mA, 4.5 V) | V | [D1 p.4] |
| Pull-up current GPIO (VDD = 5 V, pin = VSS) | 40 | 75 | 115 | µA | [D1 p.4] |
| Pull-up resistance (nominal) | | 100 | | kΩ | [D1 p.22] |
| Supply current IDD (SCL = 1 MHz) | | | 1 | mA | [D1 p.4] |
| Standby current (≤ 85 °C) | | | 1 | µA | [D1 p.4] |
| Load capacitance GPIO/INT; SDA | | | 50; 400 | pF | [D1 p.4] |
| Max I²C bus capacitance 100/400 kHz; 1.7 MHz | | | 400; 100 | pF | [D1 p.7] |
| Glitch filter on GP pins | | | 150 | ns | [D1 p.10] |
| SDA/SCL spike suppression (100/400 kHz) | | | 50 | ns | [D1 p.7] |
| I²C 400 kHz: SCL high / low | 0.6 / 1.3 | | | µs | [D1 p.6] (2.7–5.5 V) |
| RESET low pulse | 1 | | | µs | [D1 p.5] |

Current limits: **per pin 25 mA absolute max; only 8 mA (sink) / 3 mA (source) VOL/VOH are characterised at VDD = 4.5 V**; no 3.3 V characterisation given [D1 p.3-4]. Total: 150 mA out of VSS, 125 mA into VDD. Design rule (assumption): 3–8 mA per LED pin, sink-style (LED from VDD via resistor to pin) because VOL is specified at higher current than VOH.

## Typical application circuit

The datasheet has no application schematic; this is the standard connection derived from the pin table [D1 p.11].

- VDD = 3.3 V, 100 nF X7R 0402/0603 (≥ 10 V) from VDD to VSS as close as possible to pins 9/10 (assumption: datasheet gives no value). Optionally 1–4.7 µF per board.
- SCL (pin 12), SDA (pin 13) to the shared I²C bus; one pull-up pair per bus (not per chip).
- Addresses: A2 A1 A0 = 000 → 0x20, 001 → 0x21, 010 → 0x22 (control byte 0100 A2 A1 A0 + R/W) [D1 p.15]. U1: A2=A1=A0=GND (0x20); U2: A2=A1=GND, A0=3.3 V (0x21); U3: A2=GND, A1=3.3 V, A0=GND (0x22). Tie directly to the rail (inputs, no pull; high-impedance ≈ µA leakage).
- RESET (pin 18): tie to 3.3 V through 10 kΩ (assumption on value) and, if wanted, to an MCU GPIO / reset line (low ≥ 1 µs). Must not float [D1 p.11]. Same reset line for all 3 chips is fine.
- INTA (20) / INTB (19): see mirror below.
- Inputs: switch/button between GPxn and GND; enable internal pull-up (GPPU). Add external pull-up only if the cable is long (see pitfalls).
- LEDs on GPA7/GPB7 outputs: series resistor R = (3.3 V − VF)/I.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1–C3 | Capacitor X7R | 100 nF | 10 V, 0402/0603 | VDD decoupling, one per chip | assumption |
| R1, R2 | Resistor | 2.2 kΩ (3.3 V, ≤ 100 pF, 400 kHz) | 0.1 W | SDA/SCL pull-ups, one pair per bus | assumption, check TR ≤ 300 ns [D1 p.6] |
| R3 | Resistor | 10 kΩ | 0.1 W | RESET pull-up to 3.3 V | assumption |
| R4 | Resistor | 10 kΩ | 0.1 W | /INT pull-up to 3.3 V (open-drain bus) | assumption |
| R5–R10 | Resistor | (3.3 V − VF)/I, e.g. 330 Ω for red LED VF ≈ 2 V ≈ 4 mA | 0.1 W | LED current limit | calculation |

## Design equations

- INT pull-up / wired-OR: configure IOCON.ODR = 1 (open-drain, overrides INTPOL) on every chip; then all INT pins tie together with one pull-up to VDD; line low = any chip has an interrupt [D1 p.21]. INT VOL ≤ 0.6 V at 1.6 mA (4.5 V) [D1 p.4]. Example: 10 kΩ at 3.3 V → 0.33 mA sink, well within spec.
- Pull-up RP for I²C: RP,min = (VDD − VOL)/IOL; RP,max ≈ 0.8473 × tr / CB (rise 30–70 %, assumption: I²C standard).
- Example: VDD = 3.3 V, VOL 0.4 V, IOL 3 mA → RP ≥ 0.97 kΩ; tr = 300 ns, CB = 100 pF → RP ≤ 2.5 kΩ; choose 2.2 kΩ (E24).
- LED resistor: R = (VDD − VF − VOL)/I, VF = LED forward voltage, I = LED current.
- Example: (3.3 V − 2.0 V)/4 mA = 325 Ω → 330 Ω (E24).
- Pull-up current estimate: IPU ≈ 40–115 µA at 5 V [D1 p.4]; ≈ 100 kΩ nominal [D1 p.22]; at 3.3 V not specified (assumption: ~33 µA).

## Interrupt behaviour (INTA/INTB, mirror)

- IOCON (0x0A when BANK = 0; at POR BANK = 0) bits: BANK, MIRROR, SEQOP, DISSLW, HAEN (n/a on I²C, address pins always enabled), ODR, INTPOL [D1 p.21].
- MIRROR = 1: INTA and INTB are internally OR'ed; an interrupt from either port activates both pins, so only one INT pin per chip is needed. Cleared only when the GPIO or INTCAP register of the port that caused it (both ports if both) is read [D1 p.24 Table 3-6]. MIRROR = 0: INTA ↔ port A, INTB ↔ port B [D1 p.24].
- Recommended for this design: IOCON = 0x44 (MIRROR = 1, ODR = 1, INTPOL = 0 — active low, open-drain; bit values derived from [D1 p.21]), use INTA only, leave INTB open (or tie both pins together to the common line). With ODR = 1 INTPOL is ignored.
- Enable per pin: GPINTEN = 1; INTCON = 0 → compare with previous pin value (interrupt on any change); INTCON = 1 → compare with DEFVAL [D1 p.19-20, p.25]. Pins configured as output have no effect on INT [D1 p.25].
- INT is released only when GPIO or INTCAP is read (writing does not clear); INTCAP holds the pin states at the first event; subsequent changes are not captured until the interrupt is cleared. INTCAP can be lost if GPIO is read before INTCAP while another change is pending [D1 p.25]. Reading INTCAP first is the right order.
- Timing: change → INT active ≤ 600 ns; read → INT inactive ≤ 600 ns; pin change to register valid ≤ 450 ns [D1 p.10].
- Wired-OR of three chips: the host must read INTCAP/GPIO of all three chips (or use INTF to find the source) after INT goes low; INT stays low until each chip is cleared.

## Required external components

- Decoupling: 100 nF X7R at each VDD pin.
- Pull-ups on SDA, SCL, RESET and (if ODR = 1) INT as in the table.
- Address pins A0–A2 tied hard to GND/VDD (no internal pull) [D1 p.11].
- Unused NC pins (11, 14) open.
- For long cables: series resistor 100–470 Ω (assumption) in each input line + 10–100 nF to GND at the pin side (RC ≈ 1 ms with the 100 kΩ pull-up for debouncing; assumption) plus ESD protection (TVS/clamp, on-chip ESD 4 kV HBM only [D1 p.3]). Clamp current ±20 mA max [D1 p.3]; voltage beyond −0.6 V / VDD + 0.6 V is not allowed.

## Debouncing and long cables

- The device has **no debounce**; only a 150 ns glitch filter on GP pins [D1 p.10]. Debounce in software (sample after interrupt, 5–20 ms) or with an RC on each input.
- A 100 kΩ weak pull-up is a high-impedance source: long cables couple noise and may be slow (cable capacitance × 100 kΩ). Use external 4.7–10 kΩ to 3.3 V on cable inputs (assumption) and keep the I²C bus on the same board (bus capacitance ≤ 400 pF at 400 kHz [D1 p.7]). Do not run I²C over the cable.
- Encoders: use interrupt on change (INTCON = 0) on A/B, read INTCAP promptly; at 400 kHz one 2-byte INTCAP read ≈ 50 µs, so quadrature up to some kHz is feasible; bounce on mechanical encoders needs RC or a state-machine decoder.

## Layout guidelines

- Decoupling capacitor adjacent to VDD/VSS (pins 9/10 on SO/SSOP, pins 5/6 on QFN); short return to ground plane. (assumption: no layout section in D1)
- Keep SDA/SCL short and routed together; avoid routing beside switching lines. (assumption)
- QFN: exposed pad to GND, land-pattern pad max 4.25 × 4.25 mm [D1 p.29].
- Keep LED current return separate from I²C ground path where possible (assumption).

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOIC-28W (-E/SO) | 17.9 × 7.5 (overall width 10.3) | 1.27 | none | Interface_Expansion:MCP23017_SO | Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm |
| SSOP-28 (-E/SS) | 10.2 × 5.3 (overall width 7.8) | 0.65 | none | Interface_Expansion:MCP23017_SS | Package_SSOP:SSOP-28_5.3x10.2mm_P0.65mm |
| QFN-28 (-E/ML) | 6 × 6, 0.9 height | 0.65 | 3.7 × 3.7 mm nominal (3.65–4.20), GND or float | Interface_Expansion:MCP23017_ML | Package_DFN_QFN:QFN-28-1EP_6x6mm_P0.65mm_EP4.25x4.25mm |

Land patterns [D1]: SOIC pad spacing C = 9.40 mm, pad 0.60 × 2.00 mm [p.32]; SSOP pad spacing 7.00 mm, pad 0.45 × 1.85 mm [p.36]; QFN contact pad 0.37 × 1.00 mm, spacing 5.70 mm, centre pad ≤ 4.25 × 4.25 mm [p.29]. Datasheet advises filled/tented thermal vias for SSOP reflow [p.36]. KiCad library names are given from memory of the standard KiCad libraries and were not verified in this project; check symbol/footprint existence in KiCad before use (the SO symbol pinout equals SS; ML symbol has the QFN numbering).

Orderable parts (Microchip): MCP23017-E/SO (tube), MCP23017T-E/SO (tape & reel), -E/SS, T-E/SS, -E/ML, T-E/ML, SPDIP -E/SP (through-hole, not for reflow), automotive suffix VAO [D1 p.38]. For reflow, order tape & reel "T" for pick-and-place (Mouser lists the same Microchip MPN; Mouser's own number, e.g. 579-MCP23017-E/SO, was **not verified**). Recommendation: SOIC-28W for ease of hand-rework; SSOP-28 if board space matters; QFN has an EP and is harder to inspect.

## Errata and pitfalls

- GPA7 / GPB7 are output only on MCP23017 (rev D). IOxDIR bit 7 must be written 0 [D1 p.1, p.18]. Do not assign switch inputs to these pins; read-back of the latch/pin on them is not specified as input. (Earlier revisions did not state this clearly; no separate errata sheet was checked.)
- 1.7 MHz mode needs VDD 4.5–5.5 V; at 3.3 V use ≤ 400 kHz [D1 p.6].
- Address and RESET pins must be biased externally [D1 p.11].
- Output current per pin 25 mA max; total VSS 150 mA; sum of all LEDs and input pull-ups is tiny here (6 × ≤ 8 mA ≤ 48 mA) [D1 p.3].
- Changing BANK while sequential mode is on moves the address pointer to an invalid location; write IOCON with byte writes [D1 p.20]. Default IOCON.SEQOP = 0 (auto-increment).
- When MIRROR = 1, clear the interrupt by reading GPIO/INTCAP of the relevant port(s); reading one port may not clear the other's condition [D1 p.24].
- INTCAP may be lost if GPIO is read first while another change is pending [D1 p.25].
- After POR all pins are inputs, no pull-ups, no interrupts [D1 p.16]; VDD rise rate ≥ 0.05 V/ms (design guidance) [D1 p.4].
- Not verified: Mouser stock/price, behaviour of a pin driven above VDD (absolute max VDD + 0.6 V), 3.3 V VOL/VOH.

## Sources

- [D1] Microchip MCP23017/MCP23S17 datasheet, DS20001952D (June 2022), https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP23017-Data-Sheet-DS20001952.pdf, accessed 2026-10-22. A newer revision E (2026) is reported by third-party sites (search result, not downloaded or verified).
