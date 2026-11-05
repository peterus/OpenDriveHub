---
mpn: DS3231SN
manufacturer: Analog Devices (Maxim / Dallas Semiconductor)
datasheet: datasheet.pdf (DS3231, rev 4, 10/06 — old Dallas/Maxim revision; newer rev exists at analog.com but could not be downloaded)
user_edited: false
---

# DS3231SN — I²C RTC with integrated TCXO/crystal, 2.3–5.5 V, 16-pin SO 300 mil

## Summary

Extremely accurate I²C RTC with built-in TCXO and crystal: ±2 ppm 0…+40 °C, ±3.5 ppm −40…+85 °C [D1 p.1,3]. DS3231SN = industrial (−40…+85 °C) 16-SO; orderable as DS3231SN# (RoHS, top mark DS3231SN) [D1 p.1]. I²C 7-bit address 0x68 (1101000) [D1 p.16]. VCC 2.3–5.5 V, VBAT 2.3–5.5 V (typ 3.0 V) [D1 p.2]. Notes cover 3.3 V VCC with CR1220 (3 V) backup. Datasheet is rev 4; values should be re-checked against the current ADI revision (not verified). Alternative DS3231M (SO-8) is a different part (MEMS resonator, ±5 ppm) — not verified here.

## Packages and pinout

### SO-16W (16 pins, 300 mil, 10.3 × 7.5 mm body, pitch 1.27 mm)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | 32kHz | output (open drain) | 32.768 kHz output, needs external pull-up when enabled [D1 p.9] | leave open (may be left open if not used; assumption based on INT/SQW wording; datasheet says "requires external pull-up" only when used). Output is enabled by EN32kHz bit; leaving it open is safe |
| 2 | VCC | power | Primary supply, decouple 0.1–1.0 µF [D1 p.9] | n/a — always connected |
| 3 | INT/SQW | output (open drain, active low) | Alarm interrupt or square wave; pull-up to ≤5.5 V supply; defaults to interrupt (INTCN=1) after power-up [D1 p.9] | leave open [D1 p.9] |
| 4 | RST | I/O (open drain) | Reset output/pushbutton input; internal ≈50 kΩ pull-up to VCC; no external pull-up should be connected [D1 p.9] | leave open [D1 p.9] |
| 5–12 | N.C. | NC | "Must be connected to ground" [D1 p.9, p.17] | connect to GND |
| 13 | GND | ground | Ground | n/a — always connected |
| 14 | VBAT | power | Backup supply input, 0.1–1.0 µF low-leakage decoupling (not needed if I²C inactive while on VBAT); if unused connect to ground [D1 p.9] | connect to GND |
| 15 | SDA | I/O (open drain) | I²C data, needs pull-up [D1 p.9] | n/a if I²C used |
| 16 | SCL | input | I²C clock [D1 p.9] | n/a if I²C used |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VCC, VBAT, 32kHz, SCL, SDA, RST, INT/SQW vs GND | −0.3 | 6.0 | V | [D1 p.2] |
| Operating temperature | −40 | +85 | °C | [D1 p.2] |
| Junction temperature | | +125 | °C | [D1 p.2] |
| Storage temperature | −40 | +85 | °C | [D1 p.2] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VCC | 2.3 | 3.3 | 5.5 | V | [D1 p.2] |
| VBAT | 2.3 | 3.0 | 5.5 | V | [D1 p.2] |
| VIH SDA/SCL | 0.7·VCC | | VCC+0.3 | V | [D1 p.2] |
| VIL SDA/SCL | −0.3 | | 0.3·VCC | V | [D1 p.2] |
| Pull-up voltage (SDA, SCL, 32kHz, INT/SQW) | | | 5.5 | V | [D1 p.2] |
| Power-fail VPF | 2.45 | 2.575 | 2.70 | V | [D1 p.2] |
| Timekeeping battery current IBATT (VBAT 3.63 V) | | 0.84 | 3.0 | µA | [D1 p.3] |

## Typical application circuit

VCC = 3.3 V with 100 nF to GND at pin 2. VBAT (pin 14) = CR1220 positive via optional series resistor (see pitfalls), 100 nF low-leakage to GND at pin 14, battery negative to GND. SCL/SDA to MCU with pull-ups to 3.3 V. INT/SQW with pull-up to 3.3 V if used as MCU interrupt (or unused: open). 32kHz open if unused. RST open if unused (internal 50 kΩ pull-up), or pushbutton to GND. Pins 5–12 to GND [D1 p.1 typical circuit, p.9].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor X7R | 100 nF | 10 V, 0402/0603 | VCC decoupling | [D1 p.9] |
| C2 | capacitor X7R/C0G, low leakage | 100 nF | 10 V | VBAT decoupling (optional if I²C idle on battery) | [D1 p.9] |
| R1, R2 | resistor | 4.7 kΩ (assumption) | 0402 | SDA/SCL pull-ups to 3.3 V; ≤ tR/Cb limit | [D1 p.1,4] |
| R3 | resistor | 10 kΩ (assumption) | 0402 | INT/SQW pull-up to 3.3 V, only if used | [D1 p.9] |
| BT1 | CR1220 holder | 3 V lithium | | VBAT backup | [D1 p.9] |

## Design equations

- Pull-up: RPU = tR/CB per datasheet typical circuit [D1 p.1]; fast mode tR ≤ 300 ns, CB ≤ 400 pF [D1 p.4]. Example: 400 kHz, CB ≈ 100 pF → ≤ 3 kΩ at tR; use 2.2–4.7 kΩ; at 100 kHz 4.7 kΩ is fine (assumption). IOL = 3 mA, VOL ≤ 0.4 V → R ≥ (3.3−0.4)/3 mA ≈ 1 kΩ [D1 p.2].
- Example: CR1220 (~40 mAh) / 1 µA typ ≈ years of timekeeping (assumption, battery capacity not from datasheet).

## Required external components

- 0.1 µF at VCC and VBAT (VBAT cap low-leakage) [D1 p.9].
- I²C pull-ups to VCC (open-drain bus). Pull-ups on 32kHz and INT/SQW only when used. No external pull-up on RST [D1 p.9].
- N.C. pins 5–12 to GND [D1 p.9].
- With VCC = 0 V, bus pull-ups may stay powered up to 5.5 V (VPU spec) [D1 p.2].

## Layout guidelines

- Avoid signal traces under the package unless a ground plane lies between package and traces [D1 p.17].
- Package contains a quartz crystal: avoid ultrasonic cleaning and mechanical shock [D1 p.17].
- Put decoupling caps close to pins 2 and 14; connect 5–12 to the ground plane.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SO-16W (300 mil) | 10.11–10.46 × 7.37–7.62 (H 10.11–10.57), height max 2.67 | 1.27 | none | Timer_RTC:DS3231SN (verify exists in installed KiCad; the library also has DS3231M for SO-8 — assumption, not verified) | Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm |

Dimensions from [D1 p.19]. KiCad names are from memory and not verified in the project libraries. DS3231SN symbol pinout (SO-16) differs from DS3231M (SO-8 pins) — use the SN symbol.

## Errata and pitfalls

- Oscillator does not start on first VBAT application until VCC > VPF or a valid I²C address is written (battery preservation); starts < 1 s [D1 p.10].
- Do not wire an external pull-up on RST [D1 p.9].
- If VBAT is a lithium cell, a series resistor against reverse charging is suggested/UL notes; datasheet says UL recognized to prevent reverse charging [D1 p.9].
- Mouser MPN (from third-party aggregators, not verified on mouser.com): 700-DS3231SN# (tube), 700-DS3231SN#T&R- (reel). Do not order DS3231SN without "#"-suffix unless leaded variant is wanted.
- Not verified: DS3231MZ+ (SO-8, MEMS) details — datasheet separate; has only 8 pins (32kHz, VCC, INT/SQW, RST, GND, VBAT, SDA, SCL), no N.C. pins (from memory).

## Sources

- [D1] Maxim/Dallas DS3231 datasheet rev 4 (10/06), https://hssn.hs-ldz.pl/datasheet/DS3231SN.pdf, accessed 2026-10-22 (official analog.com PDF download failed)
- Mouser number: https://www.oemstrade.com/search/DS3231SN%23 and https://blog.findchips.com/ds3231sn-by-analog-devices-inc, accessed 2026-10-22
