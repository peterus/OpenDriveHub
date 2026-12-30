---
mpn: PCF85263AT
manufacturer: NXP Semiconductors
datasheet: datasheet.pdf (PCF85263A, rev 5.4, 12 December 2025)
user_edited: false
---

# PCF85263AT — tiny I²C RTC/calendar, 0.9–5.5 V, alarms, battery switch-over, SO8

## Summary

PCF85263A is an ultra-low-power CMOS RTC/calendar with a 32.768 kHz crystal oscillator (integrated load capacitors), two alarms, three timestamps, watchdog, stop-watch mode, offset calibration and automatic VDD→VBAT switch-over. Typical IDD is 0.28 µA at 3.0 V/25 °C (320 nA typ., 480 nA max at 3.3 V, 25 °C, battery switch enabled) [D1 p.3, p.70]. These notes cover the SO8 package (PCF85263AT/A; orderable PCF85263AT/AJ, topside marking 85263A) [D1 p.5]. Operating point: VDD = 3.3 V (ESP32-S3 rail), CR1220 (about 3 V) on VBAT, 400 kHz I²C. The SO8 has no CLK and no TS pin; INTA (open-drain) doubles as clock output.

## Packages and pinout

### SO8 (8 pins, 3.9 mm body width, SOT96-1)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | OSCI | analog in | Crystal oscillator input [D1 p.7-8] | must be connected (crystal) |
| 2 | OSCO | analog out | Crystal oscillator output [D1 p.7-8] | must be connected (crystal) |
| 3 | VBAT | power | Battery backup supply. Connect to VDD if not used [D1 p.9]; also set BSOFF=1 and tie VBAT to VDD when switch disabled [D1 p.43] | tie to VDD |
| 4 | VSS | ground | Ground | n/a — always connected |
| 5 | SDA | I/O, open-drain | I²C data; 5 V tolerant; needs pull-up [D1 p.71, p.76] | must be connected (pull-up to VDD) |
| 6 | SCL | input | I²C clock; 5 V tolerant; needs pull-up [D1 p.76] | must be connected (pull-up to VDD) |
| 7 | INTA / CLK | output, open-drain, active low | Interrupt, battery-mode indication or clock output, selected by INTAPM[1:0] (reg 27h). **Default INTAPM=00 = CLK output (32.768 kHz)** [D1 p.51] | leave open after setting COF=disabled or INTAPM=10; otherwise pull-up to VDD |
| 8 | VDD | power | Main supply, 0.9–5.5 V [D1 p.70] | n/a — always connected |

Pins pin-numbered 1–4 left, 5–8 right in the datasheet view; pin 1 index at body corner [D1 p.7, p.78]. Other packages (not used here): DFN2626-10 ATL, TSSOP8 ATT (same 8-pin pinout), TSSOP10 ATT1 (adds TS and CLK) [D1 p.7-9].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDD supply voltage | -0.5 | 6.5 | V | [D1 p.69] |
| VBAT battery supply voltage | -0.5 | 6.5 | V | [D1 p.69] |
| VI on SCL, SDA, OSCI, TS | -0.5 | 6.5 | V | [D1 p.69] |
| IDD / IBAT | -50 | 50 | mA | [D1 p.69] |
| Ptot | | 300 | mW | [D1 p.69] |
| ESD HBM / CDM (AT) | | ±3500 / ±1000 | V | [D1 p.69] |
| Tstg | -65 | 150 | °C | [D1 p.69] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VDD, I²C inactive | 0.9 | | 5.5 | V | [D1 p.70] |
| VDD, I²C active (400 kHz) | 1.8 | | 5.5 | V | [D1 p.70] |
| VBAT | 0.9 | | 5.5 | V | [D1 p.70] |
| Ambient temperature | -40 | | 85 | °C | [D1 p.69] |
| VIL / VIH (inputs) | | | 0.3·VDD / 0.7·VDD | V | [D1 p.70] |
| Quartz series resistance Rs | | 60 | 100 (normal drive) | kΩ | [D1 p.42, p.71] |

For reliable oscillator start-up use VDD > 1.2 V [D1 p.71].

## Typical application circuit

Per D1 Figure 44 [D1 p.76]: VDD to the 3.3 V rail with 100 nF to VSS; VBAT to the battery (+) with 100 nF to VSS; crystal between OSCI (pin 1) and OSCO (pin 2); SDA/SCL to the ESP32-S3 with pull-ups to VDD; INTA with a pull-up to VDD, to an ESP32 GPIO (wake-up capable, if needed).

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor, X7R/X5R | 100 nF | 10 V, 0402/0603 | VDD decoupling, at pin 8 | [D1 p.76] |
| C2 | capacitor, X7R/X5R | 100 nF | 10 V, 0402/0603 | VBAT decoupling, at pin 3 | [D1 p.76] |
| Y1 | 32.768 kHz crystal | CL = 7 pF (preferred) or 6 pF / 12.5 pF | Rs ≤ 60 kΩ (≤ 100 kΩ max) | RTC time base; no external load caps needed (internal CL selectable) | [D1 p.42, p.71] |
| R1, R2 | resistor | 2.2 kΩ–4.7 kΩ (assumption: standard for 400 kHz, 3.3 V, Cb ≤ 100 pF; verify against ESP32 bus) | 0.063 W | SDA/SCL pull-ups to VDD | [D1 p.76 formula] |
| R3 | resistor | 10 kΩ (assumption) | 0.063 W | INTA pull-up to VDD (open-drain) | [D1 p.76] |
| BT1 | CR1220 coin cell holder | 3 V | | Backup, VBAT to VSS | user requirement |

Optional: a series resistor/Schottky for battery protection is not shown in D1 (not specified) — a plain primary cell on VBAT works; for a non-rechargeable cell do not feed charge current into it. VBAT has internal protection diodes to VSS/VDD [D1 p.67].

## Design equations

- Pull-up value: R = tr / Cb (tr = rise time, Cb = bus capacitance) [D1 p.76]; limits tr ≤ 300 ns, Cb ≤ 400 pF at 400 kHz, VOL ≤ 0.2·VDD, IOL(SDA) ≥ 3 mA at 0.4 V [D1 p.71, p.74].
- Example: tr = 300 ns, Cb = 100 pF → R = 3 kΩ → choose 2.7 kΩ (E24) (D1 only gives R = tr/Cb).
- Load capacitance: CL(itg) = (COSCI·COSCO)/(COSCI+COSCO) integrated (6 / 7 / 12.5 pF selectable via CL[1:0]) [D1 p.71].
- Example: crystal CL = 7 pF → CL[1:0] = 00 (default) [D1 p.42].
- Offset calibration: offset = Eppm / 2.17 (OFFM=0) or Eppm / 2.0345 (OFFM=1) [D1 p.34-36].
- Example: measured +8.52 ppm → 8.52 / 2.17 = 3.93 → 4 correction LSB [D1 p.36].

## Required external components

- Decoupling: 100 nF at VDD and at VBAT, close to the pins [D1 p.76].
- Pull-ups: SDA and SCL to VDD (R = tr/Cb) [D1 p.76]; INTA is open-drain → external pull-up to VDD required if used [D1 p.51].
- Crystal: 32.768 kHz, CL 6, 7 or 12.5 pF; Rs ≤ 100 kΩ (60 kΩ typ. used in data) [D1 p.42, p.71]. 12.5 pF is cheapest but uses the most power; 9 pF crystals work with CL = 7 pF plus offset calibration [D1 p.42]. Lower-Rs crystals can use OSCD=01 (low drive); high-Rs ones OSCD=10/11 (Rs ≤ 500 kΩ, more current) [D1 p.42].
- I²C address: 7-bit 1010001b = 0x51; write byte 0xA2, read byte 0xA3; fixed, no address pins [D1 p.64].

## Battery switch-over (register 26h, Battery_switch)

- Automatic, in hardware. VDD domain is disabled in battery mode: I²C is ignored (SCL/SDA may float), CLK/INTA clock output Hi-Z, INTA stays active as interrupt/battery indication [D1 p.43, p.61].
- BSM[1:0] (bits 2:1): 00 = switch at Vth (default); 01 = switch when VDD < VBAT; 10 = at the higher of Vth/VBAT; 11 = at the lower of Vth/VBAT [D1 p.44].
- BSTH (bit 0): Vth = 1.5 V (0, default) or 2.8 V (1) [D1 p.48]. Vth LOW falling 1.3–1.5 V (typ. 1.4 V); HIGH falling 2.4–2.8 V (typ. 2.6 V); hysteresis ±50 mV [D1 p.70].
- BSOFF (bit 4): 1 disables the switch; then tie VBAT to VDD [D1 p.43]. BSRR (bit 3): leave at default 0 [D1 p.44].
- Recommendation for 3.3 V + CR1220 (3 V): BSM = 01 (VDD < VBAT) gives switching around 3 V, or keep default Vth mode (switch at 1.5 V, RTC runs from VDD down to 1.5 V). Choice is an assumption; both are valid per Table 40. Default (reset) = Vth 1.5 V mode, so no write is needed for basic operation.
- BSF flag (reg 2Bh) is set at every switch to battery; clear by software. INTA can signal battery mode with INTAPM=01 [D1 p.45, p.48, p.51].
- Battery leakage into VBAT pin: ≤ 10 nA (VDD ≥ VBAT), ≤ 100 nA (VDD < VBAT) [D1 p.70].

## Current consumption

- 320 nA typ. / 480 nA max at 3.3 V, 25 °C, battery switch enabled; 590 nA typ. / 885 nA max at 85 °C; CLKOUT disabled, I²C inactive [D1 p.70].
- Battery switch disabled: 280 nA typ. / 420 nA max at 25 °C [D1 p.70].
- I²C active at 400 kHz: 10 µA typ. [D1 p.70]. CLKOUT at 32.768 kHz adds several µA (≈3 µA with 0 pF load, up to ≈8 µA with 47 pF at 3.3 V) [D1 p.73 plot, approximate].
- Coin cell life (assumption): CR1220 ≈ 35 mAh / 0.5 µA ≈ 8 years ignoring self-discharge.

## Layout guidelines

- Datasheet gives no dedicated layout section or crystal layout rules (not specified [D1]). Common practice (assumption, not from D1): keep the crystal and OSCI/OSCO traces short (< 10 mm), no other signals/vias between them, GND copper under/around the crystal but no fast signals routed nearby; keep CLK/INTA clock and I²C away from OSCI/OSCO.
- Place both 100 nF capacitors directly at VDD (pin 8) and VBAT (pin 3), ground via short to VSS pin 4.
- Pad/crystal capacitance counts toward CL: the internal capacitance already includes allowance for package and PCB parasitics [D1 p.42]; do not add external load capacitors unless the crystal CL is not supported.
- SO8 has no exposed pad.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SO8 SOT96-1 | 5.0 × 3.9 (D max 5.0, E max 4.0; HE 6.2 max) [D1 p.78] | 1.27 | none | Timer_RTC:PCF85263AT (existence and pin map not verifiable from this folder — check pin 3 VBAT, 7 INTA, 8 VDD, 4 VSS, 1 OSCI, 2 OSCO, 5 SDA, 6 SCL) | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm |

Pin-by-pin symbol comparison could not be done: KiCad libraries are not readable from docs/parts/. Compare the symbol against the pin table above.

## Errata and pitfalls

- Default INTAPM=00 makes INTA output a 32.768 kHz clock after reset → set COF[2:0] in Function register (28h) to clock disabled and/or INTAPM=10 (INTA) before using INTA as an interrupt; also wastes current [D1 p.51].
- Time setting: set STOP (reg 2Eh bit 0) and send CPR (clear prescaler, 0xA4) before writing time, write 100th-seconds…years in one access, then clear STOP [D1 p.17].
- On first power-up OS flag is set; oscillator may need 200 ms–2 s to start; clear OS after start and check it later [D1 p.15].
- Reset defaults: 2000-01-01 00:00:00, Saturday [D1 p.14].
- I²C is inaccessible while on battery [D1 p.61]; ensure ESP32 does not drive SDA/SCL high from a powered rail while VDD is off (protection diodes to VDD, [D1 p.67]).
- AJ suffix: ATT1/AJ discontinued; AT/AJ SO8 still listed [D1 p.5].
- Reading/writing time: use a single burst to avoid rollover errors [D1 p.17].

## Sources

- [D1] NXP PCF85263A datasheet, rev 5.4 (12 December 2025), https://www.nxp.com/docs/en/data-sheet/PCF85263A.pdf, accessed 2026-11-04. (The Mouser URL in the request could not be downloaded; the NXP file was used.)
