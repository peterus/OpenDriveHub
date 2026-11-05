---
mpn: ADS1115
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SBAS444E, rev E, December 2024)
user_edited: false
---

# ADS1115 — 16-bit, 860 SPS, 4-channel (2 differential) I²C ΔΣ ADC with PGA, internal reference and comparator

## Summary

ADS1115 is the 4-input member of the ADS111x family (ADS1113/4/5, one datasheet). 16 bit, I²C (up to 3.4 MHz), VDD 2.0–5.5 V, internal reference and 1 MHz oscillator, PGA with six FSR settings, 8–860 SPS, window/traditional comparator on ALERT/RDY [D1 p.1]. Notes cover the orderable ADS1115IDGSR = VSSOP-10 (DGS, 3.00 × 4.90 mm incl. pins) [D1 p.1]. Operating point of examples: VDD = 3.3 V, FSR = ±4.096 V, four single-ended potentiometer wipers on AIN0..AIN3. Note: with FSR ±4.096 V at VDD = 3.3 V the usable range is only 0…3.3 V (≈ 0…26400 codes) [D1 p.15].

## Packages and pinout

### VSSOP-10 (DGS, 10 pins, 3.0 × 4.9 mm; same pin numbers as SOT-10 DYN and X2QFN RUG) [D1 p.3]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | ADDR | Digital input | I²C address select; sampled continuously; connect to GND/VDD/SDA/SCL [D1 p.20] | must be connected (to GND = 0x48) |
| 2 | ALERT/RDY | Digital output | Comparator output or conversion-ready; open-drain, needs pull-up to VDD [D1 p.3] | leave open or weak pull-up to VDD [D1 p.29] |
| 3 | GND | Ground | Ground | n/a — always connected |
| 4 | AIN0 | Analog input | Analog input 0 [D1 p.3] | float or tie to GND [D1 p.29] |
| 5 | AIN1 | Analog input | Analog input 1 | float or tie to GND |
| 6 | AIN2 | Analog input | Analog input 2 | float or tie to GND |
| 7 | AIN3 | Analog input | Analog input 3 | float or tie to GND |
| 8 | VDD | Power | 2.0–5.5 V supply; 0.1 µF to GND [D1 p.3] | n/a — always connected |
| 9 | SDA | Digital I/O | I²C data, open-drain, pull-up to VDD required [D1 p.3] | must be connected |
| 10 | SCL | Digital input | I²C clock, pull-up to VDD required [D1 p.3] | must be connected |

No exposed pad. ADS1115 has no NC pins [D1 p.3].

I²C address by ADDR connection [D1 p.20]: GND → 0x48 (1001000b); VDD → 0x49; SDA → 0x4A; SCL → 0x4B.

Use GND/VDD/SCL first; if SDA is used hold SDA low ≥100 ns after SCL falls. General call 0x00 + 0x06 resets the device [D1 p.20].

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDD to GND | -0.3 | 7 | V | [D1 p.4] |
| AINx to GND | GND-0.3 | VDD+0.3 | V | [D1 p.4] |
| SDA, SCL, ADDR, ALERT/RDY | GND-0.3 | 5.5 | V | [D1 p.4] |
| Continuous input current, any pin except supplies | -10 | 10 | mA | [D1 p.4] |
| TJ / Tstg | -40 / -60 | 150 / 150 | °C | [D1 p.4] |
| ESD HBM / CDM | | ±2000 / ±500 | V | [D1 p.4] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VDD | 2 | | 5.5 | V | [D1 p.4] |
| FSR (differential) | ±0.256 | | ±6.144 | V | [D1 p.4] |
| AINx absolute voltage | GND | | VDD | V | [D1 p.4] |
| Digital input VIH / VIL | 0.7 VDD / GND | | 5.5 / 0.3 VDD | V | [D1 p.5] |
| VOL (IOL = 3 mA) | | 0.15 | 0.4 | V | [D1 p.5] |
| TA | -40 | | 125 | °C | [D1 p.4] |
| Supply current, operating (3.3 V, 25 °C) | | 150 | 200 | µA | [D1 p.6] |
| Supply current, power-down | | 0.5 | 2 | µA | [D1 p.6] |
| SCL frequency (fast / HS mode) | 0.01 | | 0.4 / 3.4 | MHz | [D1 p.6] |

Wait ≈50 µs after VDD is stable before I²C communication [D1 p.37].

## Typical application circuit

Single-ended potentiometer measurement (4 channels): VDD = 3.3 V, 0.1 µF X7R/C0G from VDD (pin 8) to GND (pin 3) placed at the pin. Each pot: ends to 3.3 V (same filtered/clean rail as ADC VDD) and GND, wipe → R 1 kΩ → AINx, with C 100 nF from AINx to GND (placed right at the pin) [D1 p.30, p.39; RC value is the design agent's choice]. MUX settings for single-ended: AIN0..3 vs GND = MUX 100b..111b [D1 p.25]. Set PGA = 001b (±4.096 V) as requested; PGA = 010b (±2.048 V) would clip at 2.048 V, so for 0–3.3 V signals ±4.096 V is the smallest sufficient range [D1 p.26]. I²C: SDA/SCL pull-ups 1–10 kΩ to VDD (one set per bus; 10 kΩ in D1 p.32 example) [D1 p.28, p.32]. ADDR to GND → 0x48. ALERT/RDY: open-drain, pull-up 10 kΩ (assumption: typical) to VDD to the MCU GPIO if used.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor X7R | 0.1 µF | ≥10 V, 0402/0603 | VDD decoupling | [D1 p.37] |
| R1–R4 | resistor | 1 kΩ | 0.1 W | input RC / overvoltage current limit | [D1 p.29–30] |
| C2–C5 | capacitor C0G/NP0 preferred | 100 nF | ≥10 V | input filter to GND (single-ended); C0G recommended for differential caps [D1 p.38] | [D1 p.30] |
| R6, R7 | resistor | 10 kΩ (assumption within 1–10 kΩ) | | SDA/SCL pull-ups | [D1 p.28] |
| R8 | resistor | 10 kΩ (assumption) | | ALERT/RDY pull-up | [D1 p.3] |

## Design equations

- Example: LSB = 8.192 V / 65536 = 125 µV for FSR ±4.096 V; 3.3 V / 125 µV = 26400 codes; fc = 1/(2π·1 kΩ·100 nF) = 1.59 kHz (chosen: 1 kΩ + 100 nF).
- LSB = FSR / 2¹⁶ [D1 p.15]. FSR ±4.096 V → 125 µV; ±2.048 V → 62.5 µV; ±6.144 V → 187.5 µV; ±1.024 V → 31.25 µV; ±0.512 V → 15.625 µV; ±0.256 V → 7.8125 µV [D1 p.15].
- Single-ended range: 0 V to min(VDD, +FS); negative voltage not allowed [D1 p.29]; output codes 0–32767 [D1 p.29]. Example: VDD = 3.3 V, FSR ±4.096 V → inputs above 3.3 V not usable, full-scale code not reachable; max code ≈ 3.3 V / 125 µV = 26400 [D1 p.15]. Never apply > VDD + 0.3 V at the pins even with ±6.144/±4.096 V FSR [D1 p.4, p.13].
- Input impedance (typ): common-mode 6 MΩ at FSR ±4.096/±2.048 V (10 MΩ at ±6.144 V, 3 MΩ at ±1.024 V, 100 MΩ at ±0.512/±0.256 V); differential 15 MΩ at ±4.096 V (22 MΩ ±6.144; 4.9 MΩ ±2.048; 2.4 MΩ ±1.024; 710 kΩ ±0.512/±0.256) [D1 p.5]. Switched-capacitor input, average-loading appears resistive [D1 p.14]. Single-ended input to GND is loaded by roughly ZCM (assumption: ≈6 MΩ at ±4.096 V; estimate, not stated explicitly).
- Data rate DR = 8, 16, 32, 64, 128 (default), 250, 475, 860 SPS (DR[2:0]=000b…111b), tolerance ±10 % [D1 p.5, p.26]. Conversion time = 1 / DR (single-cycle settling): 125 ms @8 SPS, 62.5 ms @16, 31.25 ms @32, 15.6 ms @64, 7.8 ms @128, 4 ms @250, 2.1 ms @475, 1.16 ms @860 [D1 p.15]. With a MUX change, wait for a full conversion (≈1/DR) before reading. In single-shot mode, 1 / DR plus wake-up.
- Input RC cutoff: fc = 1 / (2π·R·C). Example: R = 1 kΩ, C = 100 nF → fc ≈ 1.59 kHz (E-series values as given). Datasheet suggests fc between output data rate and 10× DR [D1 p.30]; 1.6 kHz is ≥ DR for all rates ≤ 860 SPS, so it is a mild anti-alias/EMI filter only. Source-error estimate: R_total/ZCM, e.g. (1 kΩ + pot wiper resistance up to ¼·Rpot) / 6 MΩ; for 10 kΩ pot ≈ 3.5 kΩ → 0.06 % gain error (≈ 2 mV at 3.3 V, ≈ 16 LSB; assumption/estimate, not from the datasheet). Use a low-impedance pot (≤10 kΩ) or accept the gain error / calibrate.
- Pin protection: ESD diodes to VDD/GND; keep V(AINx) within GND-0.3 … VDD+0.3 V; series resistors limit current if exceeded (inputs withstand 10 mA continuous) [D1 p.13, p.29].

## Required external components

- Decoupling: ≥ 0.1 µF MLCC, as close as possible to VDD pin, same layer, avoid vias between cap and pin [D1 p.37].
- I²C pull-ups 1–10 kΩ on SDA and SCL, one set per bus [D1 p.28]; ALERT/RDY pull-up required if used.
- Input RC filters per channel (1 kΩ + 100 nF here); optional Schottky clamps if inputs can exceed rails [D1 p.13].
- ALERT/RDY RDY mode: Hi_thresh MSB = 1, Lo_thresh MSB = 0, COMP_QUE ≠ 11b → pin pulses at end of each conversion; comparator disabled (pin high-Z) when COMP_QUE = 11b (default) [D1 p.26–27]. Polarity default active low [D1 p.26].
- Config register reset 0x8583: AIN0–AIN1 differential, ±2.048 V, single-shot, 128 SPS [D1 p.25]. Single-ended AIN0 at ±4.096 V, 128 SPS continuous: 0x4300 | … e.g. AIN0 vs GND (MUX=100b), PGA=001b, DR=100b, comparator disabled (COMP_QUE=11b): continuous (MODE=0) 0x4283; single-shot start (OS=1, MODE=1) 0xC383 (derived from bit table [D1 p.25–26]). Data in Conversion register is two's complement, MSB first [D1 p.24].

## Layout guidelines

- Separate analog and digital; route digital lines away from analog inputs; ground fill on signal layers, solid return path [D1 p.38].
- Bypass cap on the same layer, no vias between cap and device [D1 p.37–38].
- Place input RC components right at the device inputs (see layout example, Figure 11-3 for VSSOP) [D1 p.39].
- Differential pairs: matched routing; best pairs AIN0/AIN1 and AIN2/AIN3; differential capacitor should be C0G [D1 p.38].
- ESD/analog: keep pot wiper traces short; no thermal pad.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| VSSOP-10 (DGS) | 3.00 × 3.00 body (4.90 incl. leads) [D1 p.1] | 0.5 (assumption: standard DGS; check D1 mechanical data) | none | Analog_ADC:ADS1115IDGS | Package_SO:VSSOP-10_3x3mm_P0.5mm |

Thermal: RθJA 182.7 °C/W for DGS [D1 p.4]. KiCad symbol/footprint names are from memory and not verified locally; compare with the TI land pattern before release. I did not read the mechanical drawing pages (land pattern), so land pattern dimensions are unverified.

## Errata and pitfalls

- FSR ±6.144 V and ±4.096 V do not allow inputs above VDD + 0.3 V; at VDD = 3.3 V the upper part of the code range is unused [D1 p.15].
- No external reference or clock possible [D1 p.15].
- Single-ended measurement only uses half of the code range (0…32767) [D1 p.29].
- ADS1115 cannot clock-stretch; bus times out if idle > 25 ms (SMBus-style) [D1 p.19, p.28].
- Overdriving one input on the MUX can corrupt conversions on other inputs [D1 p.13].
- Inputs exceeding rails by > ≈300 mV can permanently damage the device [D1 p.29].
- PGA changes require updating Lo/Hi threshold registers [D1 p.27].
- Don't leave ADDR floating.

## Sources

- [D1] Texas Instruments ADS1113/ADS1114/ADS1115 datasheet, SBAS444E (rev. December 2024), https://www.ti.com/lit/ds/symlink/ads1115.pdf, accessed 2026-10-22
