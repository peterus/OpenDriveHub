---
mpn: ESP32-S3-WROOM-1U-N16R2
manufacturer: Espressif
datasheet: datasheet.pdf (ESP32-S3-WROOM-1 & WROOM-1U Datasheet, v1.8)
user_edited: false
---

# ESP32-S3-WROOM-1U-N16R2 — Wi-Fi + BLE 5 module, 16 MB Quad flash, 2 MB Quad PSRAM, U.FL antenna connector

## Summary

2.4 GHz Wi-Fi (802.11b/g/n) and Bluetooth LE 5 module with dual-core LX7 up to 240 MHz [D1 p.2]. N16R2 = 16 MB Quad SPI flash + 2 MB Quad SPI PSRAM, -40…85 °C, 18.0 × 19.2 × 3.2 mm [D1 p.3]. The -1U version has a first-generation U.FL/MHF I connector instead of a PCB antenna [D1 p.43]. Supply 3.0–3.6 V, external supply must deliver ≥ 0.5 A [D1 p.27]. Because the PSRAM is Quad, IO35/36/37 are FREE (they are only reserved on Octal-PSRAM variants R8/R16V) [D1 p.12, footnote b]. 36 GPIO pins are on the module (IO26–IO32 are not exposed).

## Packages and pinout

### Module LGA-41 (40 edge pads + EPAD, 18.0 × 19.2 mm)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | GND | ground | Ground [D1 p.11] | n/a — always connected |
| 2 | 3V3 | power | 3.3 V supply [D1 p.11] | n/a — always connected |
| 3 | EN | input | High = on, low = off/reset. Must not float [D1 p.11]. VIL_nRST ≤ 0.25×VDD, VIH_nRST ≥ 0.75×VDD [D1 p.28] | must be connected (RC 10 kΩ + 1 µF) |
| 4 | IO4 | I/O | GPIO4, TOUCH4, ADC1_CH3 [D1 p.11] | leave open |
| 5 | IO5 | I/O | GPIO5, TOUCH5, ADC1_CH4 [D1 p.11] | leave open |
| 6 | IO6 | I/O | GPIO6, TOUCH6, ADC1_CH5 [D1 p.11] | leave open |
| 7 | IO7 | I/O | GPIO7, TOUCH7, ADC1_CH6 [D1 p.11] | leave open |
| 8 | IO15 | I/O | GPIO15, U0RTS, ADC2_CH4, XTAL_32K_P [D1 p.11] | leave open |
| 9 | IO16 | I/O | GPIO16, U0CTS, ADC2_CH5, XTAL_32K_N [D1 p.11] | leave open |
| 10 | IO17 | I/O | GPIO17, U1TXD, ADC2_CH6 [D1 p.11] | leave open |
| 11 | IO18 | I/O | GPIO18, U1RXD, ADC2_CH7, CLK_OUT3 [D1 p.11] | leave open |
| 12 | IO8 | I/O | GPIO8, TOUCH8, ADC1_CH7, SUBSPICS1 [D1 p.11] | leave open |
| 13 | IO19 | I/O | GPIO19, ADC2_CH8, USB_D- [D1 p.11] | leave open |
| 14 | IO20 | I/O | GPIO20, ADC2_CH9, USB_D+ [D1 p.11] | leave open |
| 15 | IO3 | I/O (strapping) | GPIO3, TOUCH3, ADC1_CH2; JTAG source select, floating by default (no internal pull) [D1 p.11, p.13, p.15] | leave open (only needed when eFuse STRAP_JTAG_SEL is used) |
| 16 | IO46 | I/O (strapping) | GPIO46; weak pull-down at reset; boot mode / ROM print [D1 p.13] | leave open |
| 17 | IO9 | I/O | GPIO9, TOUCH9, ADC1_CH8, FSPIHD [D1 p.11] | leave open |
| 18 | IO10 | I/O | GPIO10, TOUCH10, ADC1_CH9, FSPICS0 [D1 p.11] | leave open |
| 19 | IO11 | I/O | GPIO11, TOUCH11, ADC2_CH0, FSPID [D1 p.11] | leave open |
| 20 | IO12 | I/O | GPIO12, TOUCH12, ADC2_CH1, FSPICLK [D1 p.11] | leave open |
| 21 | IO13 | I/O | GPIO13, TOUCH13, ADC2_CH2, FSPIQ [D1 p.11] | leave open |
| 22 | IO14 | I/O | GPIO14, TOUCH14, ADC2_CH3, FSPIWP [D1 p.11] | leave open |
| 23 | IO21 | I/O | GPIO21 [D1 p.11] | leave open |
| 24 | IO47 | I/O | GPIO47, SPICLK_P_DIFF [D1 p.11] | leave open |
| 25 | IO48 | I/O | GPIO48, SPICLK_N_DIFF [D1 p.11] | leave open |
| 26 | IO45 | I/O (strapping) | GPIO45; weak pull-down at reset; VDD_SPI voltage [D1 p.11, p.13] | leave open (keep low: 3.3 V flash) |
| 27 | IO0 | I/O (strapping) | GPIO0; weak pull-up at reset; low + IO46 low = download boot [D1 p.13–14] | leave open (internal pull-up = SPI boot); normally BOOT button to GND |
| 28 | IO35 | I/O | GPIO35 (SPIIO6/FSPID) – free on N16R2 [D1 p.12] | leave open |
| 29 | IO36 | I/O | GPIO36 – free on N16R2 [D1 p.12] | leave open |
| 30 | IO37 | I/O | GPIO37 – free on N16R2 [D1 p.12] | leave open |
| 31 | IO38 | I/O | GPIO38, FSPIWP [D1 p.11] | leave open |
| 32 | IO39 | I/O | MTCK, GPIO39 [D1 p.12] | leave open |
| 33 | IO40 | I/O | MTDO, GPIO40 [D1 p.12] | leave open |
| 34 | IO41 | I/O | MTDI, GPIO41 [D1 p.12] | leave open |
| 35 | IO42 | I/O | MTMS, GPIO42 [D1 p.12] | leave open |
| 36 | RXD0 | I/O | U0RXD, GPIO44 [D1 p.12] | leave open |
| 37 | TXD0 | I/O | U0TXD, GPIO43 [D1 p.12] | leave open |
| 38 | IO2 | I/O | GPIO2, TOUCH2, ADC1_CH1 [D1 p.12] | leave open |
| 39 | IO1 | I/O | GPIO1, TOUCH1, ADC1_CH0 [D1 p.12] | leave open |
| 40 | GND | ground | Ground [D1 p.12] | n/a — always connected |
| 41 | EPAD | ground | Exposed ground pad (3×3 array of 0.9 mm pads) [D1 p.12, p.46] | n/a — always connected (soldering optional but improves thermals) [D1 p.41] |

Strapping summary [D1 p.13–15]: GPIO0 (pull-up, 1 = SPI boot, 0 + GPIO46 = 0 → download boot); GPIO46 (pull-down, boot mode/ROM print); GPIO45 (pull-down, 0 = VDD_SPI 3.3 V — keep low/open on this 3.3 V flash module); GPIO3 (floating, JTAG source — only relevant with eFuse STRAP_JTAG_SEL=1, otherwise ignored). Hold time after EN high: 3 ms [D1 p.14]. Do not drive IO45/IO46 high at reset.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VDD33 supply | -0.3 | 3.6 | V | [D1 p.27] |
| Storage temperature | -40 | 105 | °C | [D1 p.27] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Supply VDD33 | 3.0 | 3.3 | 3.6 | V | [D1 p.27] |
| Supply current capability | 0.5 | | | A | [D1 p.27] |
| Ambient temperature (85 °C version, N16R2) | -40 | | 85 | °C | [D1 p.27] |
| VIH / VIL (GPIO) | 0.75×VDD | | 0.25×VDD | V | [D1 p.27] |
| IOH / IOL (PAD_DRIVER=3) | | 40 / 28 | | mA | [D1 p.27] |
| Internal pull-up / pull-down | | 45 | | kΩ | [D1 p.27] |

Current: Wi-Fi TX peak 355 mA (11b, 20.5 dBm), 286 mA (11n HT20 MCS7), RX 95 mA; BLE TX 20 dBm 344 mA, RX 93 mA [D1 p.28]. Modem-sleep 240 MHz dual core 66–92 mA (peripheral clocks off), up to 108 mA (on) [D1 p.29]. Light-sleep 240 µA, deep-sleep 7–8 µA, power-off 1 µA; add 40 µA for 2 MB 4-line PSRAM [D1 p.30]. Size the 3V3 rail ≥ 500 mA (with margin for 355 mA peaks).

## Typical application circuit

Module powered from 3V3 (pin 2) with bulk + HF decoupling; EN with RC delay and optional reset switch; BOOT button on IO0; UART0 header on pins 36/37; optional USB on IO19/IO20 [D1 p.41].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | capacitor X5R/X7R | 22 µF | ≥ 6.3 V, 0805 | bulk at 3V3 | [D1 p.41] |
| C3 | capacitor X7R | 0.1 µF | ≥ 6.3 V, 0402 | HF decoupling at 3V3 | [D1 p.41] |
| R1 | resistor | 10 kΩ | 0402 | EN pull-up to 3V3 (RC delay) | [D1 p.41] ("R=10 kΩ", R1 shown as TBD) |
| C2 | capacitor | 1 µF | ≥ 6.3 V | EN to GND (RC delay, power-up stability) | [D1 p.41] |
| SW1 | tact switch | – | – | optional reset: EN to GND (with 0.1 µF C8 in datasheet) | [D1 p.41] |
| BOOT | tact switch | – | – | IO0 to GND (download mode) | [D1 p.14] |
| R6/R4 | resistor | 0 Ω | 0402 | optional series in USB D-/D+ (placeholder in datasheet) | [D1 p.41] |
| ANT | U.FL/MHF I antenna, 50 Ω, 2.4 GHz, gain ≤ 2.33 dBi | – | – | external antenna | [D1 p.44] |

USB: IO19 = D-, IO20 = D+, connect directly (full-speed, USB-Serial/JTAG or OTG); pins are 3.3 V, add ESD protection and VBUS sense externally (not in datasheet; assumption). Download boot via USB or UART0: IO0 low with IO46 low (default) at reset [D1 p.14].

## Design equations

- EN RC delay: τ = R × C [D1 p.41].
- Example: R = 10 kΩ, C = 1 µF → τ = 10 ms (E24 values as suggested by the datasheet); adjust to the supply rise time.
- Battery ADC (GPIO1 = ADC1_CH0, pin 39). Measurable range per attenuation, ESP32-S3 [D2 ESP-IDF v4.4.4 ADC page; later IDF versions name 11 dB "12 dB" and defer ranges to the ESP32-S3 datasheet "ADC Characteristics", not read]: 0 dB 0–950 mV; 2.5 dB 0–1250 mV; 6 dB 0–1750 mV; 11/12 dB 0–3100 mV. Vref nominal 1100 mV (1000–1200 mV per chip), 12-bit, curve-fitting calibration supported [D3]. Secondary source (Waveshare tutorial, unverified): 12 dB 0–2900 mV, DNL ±4 LSB, INL ±8 LSB; forum reports much larger INL at 0 dB. Not verified: accuracy near the top of the range, maximum source impedance, pin absolute-max voltage (module datasheet [D1 p.27] only gives VDD33 −0.3…3.6 V; assume pin ≤ 3.6 V and never above VDD+0.3 V — assumption).
- Divider: Vadc = Vbat × R2/(R1+R2); Vbat = Vadc × (R1+R2)/R2. Example: R1 = 100 kΩ, R2 = 33 kΩ → k = 0.2481, Vbat = Vadc × 4.0303; 8.4 V → 2.084 V, 6.4 V → 1.588 V, 6.0 V → 1.489 V; Rsource = R1∥R2 = 24.8 kΩ; RC with 100 nF = 2.5 ms; divider drain at 8.4 V = 63 µA.
- Conversion (ESP-IDF): attenuation ADC_ATTEN_DB_12 (=11 dB on older IDF), bitwidth 12, adc_oneshot_read() → raw; adc_cali_raw_to_voltage() → Vadc in mV; Vbat[mV] = Vadc[mV] × 133/33. Without calibration: Vadc ≈ raw/4095 × (Vref/k_att) — poor accuracy, use calibration [D3].
- Noise: ADC "can be sensitive to noise"; put 100 nF ceramic at the ADC pad and multisample [D2/D3]. Example: average 64 reads (≈ −18 dB noise, ÷8). 1 LSB ≈ 3100/4095 = 0.76 mV at pin = 3.0 mV at battery.

## Required external components

- Decoupling: 22 µF + 0.1 µF at pin 2, close to the module [D1 p.41].
- EN: 10 kΩ to 3V3 + 1 µF to GND; never leave floating [D1 p.11, p.41].
- IO0: BOOT button to GND; leave no external pull-up needed (internal ~45 kΩ pull-up) [D1 p.13, p.27].
- IO45/IO46: leave unconnected (internal pull-downs) unless a strapping level is needed.
- IO3: leave open for default USB-Serial/JTAG behaviour [D1 p.15].
- Antenna: U.FL/MHF I/AMC-compatible connector, 50 Ω [D1 p.43–44].

## Layout guidelines

- The -1U has no on-board antenna and therefore no PCB keep-out zone [D1 p.10 note, p.46]; the land pattern is 18 × 19.2 mm only. Keep the U.FL connector (top-right corner of the module, 3 mm from the edge [D1 p.42]) free of tall parts/metal; route the coax away from noisy lines; the external antenna should be placed away from metal, battery and display (antenna placement guidance: see ESP32-S3 Hardware Design Guidelines, not read).
- Land pattern: 40 pads of 1.5 × 0.9 mm (sides) / 0.9 × 1.5 on bottom row, pitch 1.27 mm, EPAD 3 × 3 array of 0.9 mm pads, 3.7 mm pitch of array, thermal vias per Fig. 11-2 [D1 p.46].
- Solder EPAD to ground (optional); use the right paste volume, too much paste lifts the other pads [D1 p.41].
- Reflow: single reflow, peak 235–250 °C, SAC305, MSL 3 [D1 p.47].
- Decoupling caps at pin 2, short ground return to EPAD/pin 1/40.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| Module 41-pad | 18.0 × 19.2 × 3.2 | 1.27 | EPAD 3×3 pads of 0.9 mm, connect to GND [D1 p.42, p.46] | RF_Module:ESP32-S3-WROOM-1U (not verified in installed library) | RF_Module:ESP32-S3-WROOM-1U |

Check pad count (41), pitch 1.27 mm and EPAD array against Fig. 11-2 [D1 p.46]; if no match, build from the Espressif land pattern.

## Errata and pitfalls

- IO35/36/37 are only free because the PSRAM is Quad (R2); on R8/R16V modules they are not usable [D1 p.12].
- Strapping pins IO0, IO3, IO45, IO46: do not load them with circuits that force a level at reset [D1 p.13].
- ADC2 (IO11–IO20, IO15–IO18…) shares with Wi-Fi: use ADC1 pins (IO1–IO10) for the battery voltage (ADC1/ADC2 sharing restriction is from the ESP32-S3 series datasheet, not verified here).
- IO19/IO20 are the USB pins (ADC2_CH8/9); do not use them as GPIO if USB is needed.
- IO47/IO48 would run at 1.8 V only on R16V variants, not on R2 [D1 p.12].
- Certified antenna gain ≤ 2.33 dBi; other antennas may require new testing [D1 p.44].

## GPIO17 / GPIO18 as power-hold output / input (researched 2026-11-14)

- GPIO17 (pin 10) and GPIO18 (pin 11) are RTC GPIOs (RTC_GPIO17 / RTC_GPIO18, ADC2_CH6/7, U1TXD/U1RXD) [D1 p.11]; ESP-IDF GPIO page lists RTC GPIO0–21 [D4].
- Not strapping pins (only GPIO0, 3, 45, 46) [D1 p.13]. Not used by the N16R2 flash/PSRAM: Quad PSRAM, only IO35–37 are Octal-PSRAM-reserved [D1 p.12 fn b]. Module-internal flash/PSRAM use dedicated SPI pins not exposed (IO26–32).
- Deep sleep hold: `gpio_hold_en()` alone cannot hold a digital GPIO in deep sleep on ESP32-S3; use `gpio_hold_en(pin)` + `gpio_deep_sleep_hold_en()`, or the RTC route `rtc_gpio_hold_en()` (RTC pads) [D4]. Hold must be released (`gpio_hold_dis`/`rtc_gpio_hold_dis`) after wake before reconfiguring [D5].
- Light sleep: digital pad state is preserved ("internal states preserved") [D5]; explicit hold is only required if the peripheral domain is powered down. Not explicitly stated for output level; add `gpio_hold_en` to be safe (assumption).
- Reset: a pin hold is released by chip reset / ROM boot ("hold state of all pads will be cancelled during ROM boot") [D4]. So hold does NOT survive a watchdog reset; the pin returns to its reset default (input, hi-Z / pull per IO MUX table — exact reset column for GPIO17/18 NOT verified). TRM defaults may also be changed by the bootloader/app startup before app_main [D4]. Do not rely on the pin staying high through reset: add an external pull-up (to the EN-side rail only while powered) or design the latch so a reset glitch is harmless; R pull-down to GND at the EN node keeps the converter off at power-up.
- ROM/bootloader: ROM reads only GPIO_STRAP_REG; no documented use of GPIO17/18 [D6]. Strapping sample window 3 ms after EN high [D1 p.14]. Typical time to app_main: not specified in the docs read (bootloader log level and image verification affect it; assumption: roughly 300–500 ms, measure it). Chip power must already be held by the user's button until the app sets GPIO17 high.
- GPIO18 as input with external pull-up: no restriction found; default input and internal ~45 kΩ pulls [D1 p.27]; fine as a normal input after boot.
- Not verified: reset-state column for GPIO17/18 in the ESP32-S3 Series Datasheet (IO MUX table) and the TRM; boot-time figure.

## Pin map proposal (project use; assumption — not from the datasheet)

| Function | GPIO | Pin |
|---|---|---|
| SPI2 SCK (FSPICLK) | IO12 | 20 |
| SPI2 MOSI (FSPID) | IO11 | 19 |
| SPI2 MISO (FSPIQ) | IO13 | 21 |
| Display CS (FSPICS0) | IO10 | 18 |
| SD CS | IO14 | 22 |
| Display DC | IO9 | 17 |
| Display RST | IO21 | 23 |
| Display backlight (PWM) | IO38 | 31 |
| Touch INT | IO7 | 7 |
| I2C SDA | IO4 | 4 |
| I2C SCL | IO5 | 5 |
| I/O-board /INT | IO6 | 6 |
| Battery ADC (ADC1_CH0) | IO1 | 39 |
| UART0 TX / RX | IO43 / IO44 | 37 / 36 |
| BOOT | IO0 | 27 |
| USB D- / D+ | IO19 / IO20 | 13 / 14 |
| Spare | IO2, IO8, IO15–18, IO35–37, IO39–42, IO47, IO48 | — |

Avoid IO3, IO45, IO46 (strapping). SPI2 pins can be mapped to any GPIO through the GPIO matrix; the FSPI choice above allows IO MUX speed.

## Sources

- [D1] Espressif ESP32-S3-WROOM-1 & ESP32-S3-WROOM-1U Datasheet v1.8, https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf, accessed 2026-10-22
- [D2] ESP-IDF v4.4.4 ESP32-S3 ADC API page, https://docs.espressif.com/projects/esp-idf/en/v4.4.4/esp32s3/api-reference/peripherals/adc.html, accessed 2026-11-04
- [D4] ESP-IDF GPIO & RTC GPIO, https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html, accessed 2026-11-14
- [D5] ESP-IDF Sleep Modes, https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html, accessed 2026-11-14
- [D6] ESP-IDF Startup / Bootloader guides, https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/startup.html, accessed 2026-11-14
- [D3] ESP-IDF ADC overview / ADC calibration pages (esp32s3, latest), https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc/adc_calibration.html, accessed 2026-11-04
