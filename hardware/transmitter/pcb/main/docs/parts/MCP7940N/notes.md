---
mpn: MCP7940N
manufacturer: Microchip
datasheet: datasheet.pdf (DS20005010J, rev J, 2022)
user_edited: false
---

# MCP7940N — I²C RTCC with 64 B SRAM, battery switchover, 1.8–5.5 V

## Summary

I²C real-time clock/calendar with two alarms, 64 bytes battery-backed SRAM, digital trim (±129 ppm, ~1.017 ppm/step) and automatic switchover to a backup supply on VBAT [D1 p.1, p.29]. Needs an external 32.768 kHz crystal (6–9 pF load) with two load capacitors [D1 p.13]. These notes cover MCP7940N-I/SN (SOIC-8, 3.9 mm, industrial −40…+85 °C); other packages share the same pin numbers. Operating point: VCC = 3.3 V from ESP32-S3 rail, CR1220 (3 V) on VBAT, I²C 100/400 kHz. Important: VBATEN bit (RTCWKDAY bit 3) is 0 at power-up, so the VBAT input is disabled until software sets it [D1 p.18, p.32]. I²C is not available while running from battery [D1 p.9].

## Packages and pinout

### SOIC-8 (SN, 8 pins, 3.9 × 4.9 mm) — same numbering for MSOP, PDIP, TDFN, TSSOP [D1 p.8]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | X1 | analog | Crystal input; also external-clock input (EXTOSC = 1) [D1 p.8, p.14] | n/a — crystal required |
| 2 | X2 | analog | Crystal output; leave floating when external clock used [D1 p.14] | n/a — crystal required |
| 3 | VBAT | power | Backup supply input 1.3–5.5 V [D1 p.3] | tie to VSS if no battery [D1 p.8] |
| 4 | VSS | ground | Ground | n/a — always connected |
| 5 | SDA | I/O | I²C data, open-drain, needs pull-up (10 kΩ @100 kHz, 2 kΩ @400 kHz typ.) [D1 p.8] | must be connected |
| 6 | SCL | input | I²C clock (SDA/SCL abs. max 6.5 V, 5 V-tolerant) [D1 p.3] | must be connected |
| 7 | MFP | output | Open-drain multifunction: alarm IRQ / square wave / GPO; pull-up to VCC (typ. 10 kΩ) [D1 p.8, p.25] | leave open (may float) [D1 p.8] |
| 8 | VCC | power | Primary supply 1.8–5.5 V | n/a — always connected |

I²C address: control byte 1101111x → 7-bit address 0x6F (8-bit write 0xDE, read 0xDF); chip-select bits are fixed to 1, no address pins [D1 p.10]. Registers 0x00–0x1F, SRAM 0x20–0x5F; no ACK at 0x60+ [D1 p.11].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VCC to VSS | | 6.5 | V | [D1 p.3] |
| Inputs/outputs (not SDA/SCL) vs VSS | -0.6 | VCC + 1.0 | V | [D1 p.3] |
| SDA, SCL vs VSS | -0.6 | 6.5 | V | [D1 p.3] |
| Storage temperature | -65 | 150 | °C | [D1 p.3] |
| Ambient temp. with power | -40 | 125 | °C | [D1 p.3] |
| ESD, all pins | 4 kV (min) | | | [D1 p.3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VCC | 1.8 | | 5.5 | V | [D1 p.3] |
| VBAT | 1.3 | | 5.5 | V | [D1 p.3] |
| Switchover trip VTRIP | 1.3 | 1.5 | 1.7 | V | [D1 p.3] |
| VIH | 0.7 VCC | | | V | [D1 p.3] |
| VIL (VCC ≥ 2.5 V) | | | 0.3 VCC | V | [D1 p.3] |
| VOL MFP/SDA @ 3 mA, VCC 4.5 V / 2.1 mA, 2.5 V | | | 0.4 | V | [D1 p.3] |
| I²C clock | | | 100 (VCC<2.5 V) / 400 (≥2.5 V) | kHz | [D1 p.5] |
| Timekeeping current from VCC, 3.3 V | | 1.2 | | µA | [D1 p.3] |
| Backup current IBATT, VBAT 3.0 V (VCC = 0) | | 0.925 | 1.2 | µA | [D1 p.4] |
| IBATT, VBAT 1.3 V | | | 0.85 | µA | [D1 p.4] |
| Active read / write, 5.5 V, 400 kHz | | | 300 / 400 | µA | [D1 p.3] |
| Pin capacitance X1/X2 (COSC) | | 3 | | pF | [D1 p.3] |

## Typical application circuit

VCC (3.3 V) → pin 8 with 100 nF to VSS; CR1220 + → pin 3 (VBAT), − → GND; crystal between X1 (pin 1) and X2 (pin 2), CX1 from X1 to GND, CX2 from X2 to GND [D1 p.2, p.13]. SDA, SCL: pull-ups to 3.3 V to ESP32-S3 GPIOs; MFP: 10 kΩ pull-up to 3.3 V if used (e.g. to an ESP32 RTC-capable GPIO for alarm wake) [D1 p.2, p.8]. Switchover is automatic: backup when VCC < VTRIP, back to VCC when above VTRIP; requires VBATEN = 1 [D1 p.32]. On battery, timekeeping, alarms, alarm output on MFP, trimming and SRAM stay alive; I²C, square-wave output and GPO are off [D1 p.25, p.32].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| Y1 | 32.768 kHz tuning-fork crystal | 32.768 kHz, CL 6–9 pF (12.5 pF not recommended) | SMD 3.2×1.5 mm or similar | oscillator | [D1 p.13] |
| CX1, CX2 | C0G/NP0 | ≈ 6.8 pF each for CL = 7 pF (assumption, see below) | 50 V, 0402 | crystal load | [D1 p.13] |
| C1 | MLCC X7R | 100 nF (assumption: standard decoupling; datasheet shows a cap, no value) | 10 V, 0402 | VCC bypass | [D1 p.2] |
| R1, R2 | resistor | 2.2–4.7 kΩ (400 kHz; datasheet: 2 kΩ typ.) or 10 kΩ at 100 kHz | 0402 | SDA/SCL pull-ups (may be shared with the bus) | [D1 p.8] |
| R3 | resistor | 10 kΩ | 0402 | MFP pull-up to VCC | [D1 p.8] |
| BT1 | CR1220 holder | 3 V | | VBAT | user |

## Design equations

- Load capacitance: CL = (CX1·CX2)/(CX1+CX2) + CSTRAY, where CX1 = C(X1) + COSC, CX2 = C(X2) + COSC, COSC = 3 pF, CSTRAY = PCB stray [D1 p.13, p.3]
- Example (assumption: CSTRAY = 2 pF, crystal CL = 7 pF): CX1 = CX2 = C + 3 pF → (C+3)/2 + 2 = 7 → C = 7 pF → choose 6.8 pF (E12). Verify frequency on MFP (SQWFS = 32.768 kHz) and trim with OSCTRIM.
- Trim from error: TRIMVAL = PPM · 32768 · 60 / (1 000 000 · 2); SIGN = 1 if clock slow [D1 p.30]
- Example: 20 ppm slow → 20·32768·60/2e6 = 19.7 ≈ 20 (0x94 with SIGN = 1).
- Battery life estimate: IBATT typ. 0.925 µA at 3.0 V → CR1220 (~40 mAh, assumption) ≈ 4–5 years; max 1.2 µA → ≈ 3.8 years (calculation, not from datasheet).

## Required external components

- Crystal 32.768 kHz with two load caps (above); ST bit (RTCSEC bit 7) must be set to start the oscillator [D1 p.13].
- 100 nF at VCC close to pin 8 [D1 p.2].
- Pull-ups on SDA, SCL (required, open-drain) and MFP (if used) [D1 p.8].
- VBAT: if no battery, tie to VSS [D1 p.8]. Datasheet specifies no series resistor/diode for the battery; not specified.
- Initialisation: set ST = 1, VBATEN = 1; clear PWRFAIL after first power-up; check OSCRUN [D1 p.14, p.18].
- Load new time with oscillator stopped (clear ST, wait OSCRUN = 0) to avoid rollover issues [D1 p.15].

## Layout guidelines

- Place crystal and load caps on the same side as the IC, close to X1/X2; caps next to the crystal [D1 p.13].
- Surround the oscillator with a grounded copper pour tied directly to VSS; no foreign signal or power traces inside the pour; avoid traces on the opposite side under the crystal on 2-layer boards; for fine-pitch dual-sided layouts tie guard pours to a mirrored ground layer and return guard traces to ground [D1 p.13, p.14 Fig. 5-3].
- Keep X1/X2 traces short and keep clock/SPI-type aggressors (e.g. MFP 32 kHz output, fast digital lines) away.
- Route VBAT from battery with short trace; no thermal pad (SOIC).

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOIC-8 (SN) | 3.90 × 4.90 (width over leads 6.00) | 1.27 | none | Timer_RTC:MCP7940N-xSN | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm |

Library names are the expected standard KiCad ones; not verified against the local libraries (no access).

Datasheet land pattern: pad pitch 1.27 mm, pad span (centre to centre) 5.40 mm, pad 0.60 × 1.55 mm max [D1 p.46]. Pin numbering of the KiCad symbol must match: 1 X1, 2 X2, 3 VBAT, 4 VSS, 5 SDA, 6 SCL, 7 MFP, 8 VCC [D1 p.8]. I could not read the KiCad libraries (access denied), so the symbol comparison is unverified; check these pin names/numbers against the symbol. Marking: 7940NT (SOIC) [D1 p.38].

## Errata and pitfalls

- VBATEN is 0 at POR: without setting it the battery is not used and time is lost on power-off [D1 p.18].
- I²C inaccessible on battery; MFP square wave/GPO off on battery, only alarm output works [D1 p.9, p.25].
- Wrong CL match → frequency outside the crystal spec; always verify over voltage/temperature [D1 p.13].
- PWRFAIL must be cleared to log new timestamps; writing RTCWKDAY clears it [D1 p.18].
- ESP32-S3 3.3 V I²C is compatible (VIH = 0.7 VCC = 2.31 V at 3.3 V).
- VCC fall time ≥ 300 µs required for clean switchover [D1 p.5].
- Not checked: Microchip errata sheet (none found in this session), AN1365/AN1519.

## Sources

- [D1] Microchip MCP7940N datasheet DS20005010J (2022), https://ww1.microchip.com/downloads/aemDocuments/documents/MPD/ProductDocuments/DataSheets/MCP7940N-Battery-Backed-I2C-RTCC-with-SRAM-20005010J.pdf (the Mouser URL could not be downloaded), accessed 2026-11-04
