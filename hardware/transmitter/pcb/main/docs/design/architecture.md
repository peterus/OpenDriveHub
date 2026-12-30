---
doc: architecture
status: draft
user_edited: false
approved_at:
---
# Architecture

Describes the main PCB as drawn in the schematic. The schematic wins if the two
differ. Sheets: Power, MCU, Display_SD_RTC, Link.

## Power

```
USB-C VBUS --- D203 (TVS) ---> BQ24074 U201 ---> VSYS ---> TPS63000 U202 ---> 3V3
                                  |                            ^
pack J201 --- Q201 --- VBAT_PROT -+             PWR_EN --------+
```

| Rail | Voltage | Source |
|---|---|---|
| VBAT_PROT | 3.0 to 4.2 V | pack behind Q201 |
| VSYS | 4.4 V with USB, otherwise the battery voltage | U201 OUT |
| 3V3 | 3.31 V | U202 |

There is no 5 V rail.

### Battery input

Q201 (DMP2045U-7, gate to GND) blocks a pack with wrong polarity. It does not
protect while USB is plugged in at the same time: the charger then turns Q201
on.

### Charger

- U201 BQ24074: ISET 887 Ω for about 1.0 A, TMR 68.1 kΩ for about 9.1 h, TS
  fixed at 10 kΩ (the pack has no NTC), ITERM open (10 %), CE to GND.
- **Input current limit** (EN2 = VSYS, EN1 = GND): R203 1.15 kΩ in series with
  R222 2.21 kΩ. Q205 shorts R222.

| Source | Voltage on CC | ILIM resistor | Input current, calculated |
|---|---|---|---|
| Standard USB | about 0.41 V | 3.36 kΩ | about 0.45 A |
| 1.5 A or 3 A | about 0.92 V or 1.68 V | 1.15 kΩ | about 1.40 A (1.30 to 1.50 A) |

- U203 (MCP6562, supplied from VBUS) compares CC1 and CC2 with 0.68 V, U204
  (OR gate) drives Q205. This works with the transmitter switched off and
  without a battery.
- The reference comes from VBUS (R217, R218, C211 10 nF). The limits of the USB
  specification (0.61 V and 0.70 V) are close to it; see
  [simulation.md](simulation.md).

### 3.3 V supply

U202 TPS63000 (buck-boost, 1.8 to 5.5 V in) with L201 2.2 µH. Feedback 1.0 MΩ /
178 kΩ with 2.2 pF, power-save mode on. Its switch limit is 1.8 A typical, 2.0 A
maximum; L201 saturates at 2.4 A typical.

### Power button

- The button (J202, no polarity) feeds VSYS through D201 to PWR_EN. The ESP32
  keeps PWR_EN high with PWR_HOLD through D202.
- C210 22 µF and R212 100 kΩ hold PWR_EN for at least 1.2 s after the button is
  released or the ESP32 resets.
- Q202 reports the button as BTN_N.
- PWR_OFF turns on Q206, which empties C210 through R223 (220 Ω). The supply is
  off about 10 ms later.

### Battery measurement

Q203 and Q204 connect the divider R201/R202 (100 kΩ each) to the battery while
VBAT_MEAS_EN is high. `Vbat = 2 x Vadc`. C201 100 nF needs 25 ms to settle within
1 %.

### Current budget

Calculated on 2026-12-08, not measured. 3.3 V rail:

| Consumer | Typical | Continuous maximum | Peak |
|---|---|---|---|
| ESP32-S3 with radio listening, two cores at 240 MHz, PSRAM, 50 packets/s | 158 mA | 189 mA | 435 mA |
| Display with backlight | 63 mA | 63 mA | 63 mA |
| microSD | 5 mA | 20 mA | 100 mA |
| IO PCB, LEDs at 5 mA each | 15 mA (2 LEDs) | 36 mA (6 LEDs) | 36 mA |
| **Total** | **about 240 mA** | **about 310 mA** | **about 630 mA** |

From the battery: about 0.24 A typical, 0.82 A peak at 3.0 V (efficiency of 85 to
90 % assumed). With 4.7 Ah usable that is about 19 h typical, 15 h at continuous
maximum.

A standard USB port (0.45 A) does not cover the peak without a battery, and
leaves only about 0.25 A for charging while the transmitter runs.

## Controller

ESP32-S3-WROOM-1U-N16R8: 16 MB flash, 8 MB octal PSRAM, U.FL connector. Rated
for **-40 to 65 °C ambient**, or up to 85 °C with PSRAM error correction (ECC)
switched on, which costs 1/16 of the PSRAM (Espressif module datasheet, chapter 1).

### GPIO pin map

| Function | GPIO | Module pin | Notes |
|---|---|---|---|
| BOOT | IO0 | 27 | strapping pin, button SW302 |
| PGOOD_N | IO2 | 38 | input, low: USB supply valid; 100 kΩ pull-up |
| Display DC | IO3 | 15 | strapping pin; the display input is high-impedance at reset |
| Link SDA | IO4 | 4 | I²C to the IO PCB, 4.7 kΩ pull-up |
| Link SCL | IO5 | 5 | 4.7 kΩ pull-up |
| Link /INT | IO6 | 6 | 10 kΩ pull-up |
| Touch interrupt | IO7 | 7 | |
| CHG_N | IO8 | 12 | input, low: charging; blinks on timeout; 100 kΩ pull-up |
| VBAT_ADC | IO9 | 17 | ADC1_CH8, 12 dB |
| Display CS | IO10 | 18 | SPI2; 10 kΩ pull-up |
| SPI MOSI | IO11 | 19 | SPI2, IO-MUX |
| SPI SCK | IO12 | 20 | SPI2, IO-MUX |
| SPI MISO | IO13 | 21 | SPI2, IO-MUX; microSD only |
| SD CS | IO14 | 22 | 10 kΩ pull-up |
| Local SDA | IO15 | 8 | touch, clock; 4.7 kΩ pull-up |
| Local SCL | IO16 | 9 | 4.7 kΩ pull-up |
| PWR_HOLD | IO17 | 10 | output, high: stay on |
| BTN_N | IO18 | 11 | input, low: button pressed; 100 kΩ pull-up |
| USB D- | IO19 | 13 | |
| USB D+ | IO20 | 14 | |
| Display and touch reset | IO21 | 23 | shared |
| PWR_OFF | IO38 | 31 | output, high: cut the supply; 100 kΩ pull-down at Q206 |
| UART0 TX | IO43 | 37 | J301 |
| UART0 RX | IO44 | 36 | J301 |
| VBAT_MEAS_EN | IO47 | 24 | output, high: divider on |
| Backlight | IO48 | 25 | PWM, high: on |

- Free: IO1, IO39 to IO42, IO45, IO46. IO45 and IO46 are strapping pins; nothing
  may drive them high at reset.
- Used by the PSRAM inside the module: IO35 to IO37.
- ADC2 (IO11 to IO20) does not work together with WiFi.

## Interfaces

| Bus | Devices |
|---|---|
| Link I²C (IO4, IO5) | on the IO PCB: MCP23017 at 0x20, 0x21, 0x22; ADS1115 at 0x48, 0x49 |
| Local I²C (IO15, IO16) | touch 0x38, clock 0x51 |
| SPI2 | display, microSD |

Two I²C buses, so that a fault in the cable to the IO PCB does not block touch and
clock.

### Display, J401

JST GH, 15 pins, in the order of the display module:

| Pin | Module | Net |
|---|---|---|
| 1, 2 | VCC, 3V3 | 3V3 |
| 3 | GND | GND |
| 4 | MISO | open |
| 5 | MOSI | IO11 |
| 6 | SCLK | IO12 |
| 7 | SD_CS | open (pulled up on the module) |
| 8 | LCD_CS | IO10 |
| 9 | LCD_DC | IO3 |
| 10 | LCD_RST | IO21 |
| 11 | LCD_BL | IO48 |
| 12 | TP_SDA | IO15 |
| 13 | TP_SCL | IO16 |
| 14 | TP_INT | IO7 |
| 15 | TP_RST | IO21 |

MISO stays open because the level shifter on the module would disturb the
microSD card.

### USB-C, J302

CC1 and CC2 have 5.1 kΩ each to GND. U302 protects D+ and D-, D203 protects
VBUS. SBU is open, the shield is on GND.

### Other connectors

| Connector | Pins |
|---|---|
| J201 battery | XH 2-pin, side entry |
| J202 power button | XH 2-pin, no polarity |
| J301 UART | 3V3, TX, RX, GND |
| J402 microSD | SPI mode, 10 kΩ pull-ups on CS, CMD, DAT0, DAT1, DAT2; card detection not connected |
| J501 IO PCB | XH 5-pin: 3V3, GND, SDA, SCL, /INT |

Leave pin 1 of J301 open if the UART adapter supplies 3.3 V; it would feed the
switched-off board.

## IO PCB

Planned, not drawn:

- 3 x MCP23017 for 30 inputs and 6 LED outputs. GPA7 and GPB7 are outputs only,
  which gives exactly the 6 LED pins. All INTA pins on one /INT line
  (MIRROR = 1, ODR = 1). RESET needs 10 kΩ to 3V3.
- 2 x ADS1115 for 6 axes, potentiometers supplied from the same 3.3 V,
  1 kΩ + 100 nF per input. About 250 Hz per axis; not checked against the
  datasheet.

## What the firmware must do

- Set PWR_HOLD as early as possible, within 1.2 s after start. Switch off
  again if the battery is too low and no USB is present.
- Switch off: shut down, wait until BTN_N is high, PWR_HOLD low, then PWR_OFF
  high and keep it high. PWR_HOLD low alone also works, but takes about 4 s.
- Measure the battery: VBAT_MEAS_EN high, wait 25 ms, read, VBAT_MEAS_EN low. Filter
  the value and switch off at about 3.3 V.
- Treat a charging timeout as normal at a standard USB port: charging may take longer
  than the timer.
- PCF85263A: set the crystal load to 6 pF (default 7 pF) and switch off the clock
  output on INTA.
- Octal PSRAM: `board_build.arduino.memory_type = qio_opi` in PlatformIO.
- Switch on PSRAM ECC, for use in a warm case.
- Deep sleep: hold IO17 with `gpio_hold_en()` and `gpio_deep_sleep_hold_en()`.
  Every reset releases the hold.

**First flash and recovery:** the ROM bootloader does not set PWR_HOLD. Keep the
power button pressed while flashing in download mode.
