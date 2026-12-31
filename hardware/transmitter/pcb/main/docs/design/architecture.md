---
doc: architecture
status: draft
user_edited: false
approved_at:
---
# Architecture

Describes the main PCB. The schematic wins if the two differ.

Sheets: Power, MCU, Display_SD_RTC, IO_Middle, IO_Left, IO_Right. References of the controls:
5xx middle, 6xx left, 7xx right.

```
             left side             middle                right side
          +-------------+---------------------------+-------------+
controls -| 11 plugs    | ESP32-S3, supply, display,|    11 plugs |- controls
          | 0x20, 0x48  | microSD, clock, USB-C     |  0x21, 0x49 |
          | power button| 0x22, 4 nav keys          |             |
          +-------------+---------------------------+-------------+
```

The picture shows the board as it lies in the case, seen from above with the user at the
bottom. The expander and ADC of a side sit at the edge of the middle part, so that all SMD
parts fit on the hot plate; see [board.md](board.md).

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

- U203 (MCP6562, supplied like U204 from VBUS through R225) compares CC1 and CC2 with 0.68 V, U204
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
| Controls, LEDs at 5 mA each | 15 mA (2 LEDs) | 36 mA (6 LEDs) | 36 mA |
| **Total** | **about 240 mA** | **about 310 mA** | **about 630 mA** |

From the battery: about 0.24 A typical, 0.82 A peak at 3.0 V (efficiency of 85 to
90 % assumed). With 4.7 Ah usable that is about 19 h typical, 15 h at continuous
maximum.

U202 gives about 1.1 A at 3.0 V (read off the graph in the
datasheet).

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
| Control SDA | IO4 | 4 | I²C to expanders and ADCs, 2.2 kΩ pull-up |
| Control SCL | IO5 | 5 | 2.2 kΩ pull-up |
| Control /INT | IO6 | 6 | from the three expanders, 10 kΩ pull-up |
| Touch interrupt | IO7 | 7 | |
| CHG_N | IO8 | 12 | input, low: charging; blinks on timeout; 100 kΩ pull-up |
| VBAT_ADC | IO9 | 17 | ADC1_CH8, 12 dB |
| Display CS | IO10 | 18 | SPI2; 10 kΩ pull-up |
| SPI MOSI | IO11 | 19 | SPI2, IO-MUX; 33 Ω in series (R304) |
| SPI SCK | IO12 | 20 | SPI2, IO-MUX; 33 Ω in series (R305) |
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

- Free, not connected: IO1 (ADC1_CH0) and IO39 to IO42 (also JTAG).
- Not connected: IO45 and IO46. They are strapping pins; nothing may drive them high at
  reset.
- Used by the PSRAM inside the module: IO35 to IO37.
- ADC2 (IO11 to IO20) does not work together with WiFi.

## Interfaces

| Bus | Devices |
|---|---|
| Control I²C (IO4, IO5), 400 kHz | MCP23017 at 0x20 (left), 0x21 (right), 0x22 (middle); ADS1115 at 0x48 (left), 0x49 (right) |
| Local I²C (IO15, IO16) | touch 0x38, clock 0x51 |
| SPI2 | display, microSD |

Two I²C buses, so that a fault in the display cable does not block the controls.

The pull-ups of the control bus are 2.2 kΩ: five chips and tracks across the board are
estimated at 100 pF, where 4.7 kΩ would give a rise time of about 400 ns. 400 kHz allows
300 ns; 2.2 kΩ gives about 190 ns.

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

J401 stands under the connector of the display and has the same direction, so the cable runs
straight, without a twist: pin 1 of J401 is below pin 1 of the module.

The module counts its pins from the other end than JST: with the solder pins of both
connectors on the same side, contact n of one GHR-15V-S housing goes to contact 16 - n of
the other. Wire the cable by the names in the table, not by the numbers on the housings.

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
| J303 I²C test | SDA, SCL, /INT of the controls, GND; for a logic analyser |
| J402 microSD | SPI mode, 10 kΩ pull-ups on CS, CMD, DAT0, DAT1, DAT2; card detection not connected |
| Plugs of the controls | see [Controls](#controls) |

J301 and J303 are for tests and marked DNP (do not place). TX and RX of J301 are seen from the
ESP32: TX is its output.

Leave pin 1 of J301 open if the UART adapter supplies 3.3 V; it would feed the
switched-off board.

### Test points

Bare pads for a probe, no parts:

| Pad | Print | Net |
|---|---|---|
| TP201 | BAT | VBAT_PROT, behind the reverse-polarity FET |
| TP202 | VSYS | VSYS |
| TP203 | 3V3 | 3V3 |
| TP204 | EN | PWR_EN, on/off of U202 |
| TP205, TP206 | GND | GND |

## Controls

The numbers of plugs and signals are in [requirements.md](requirements.md#controls), the
places of the plugs in [board.md](board.md#plugs).

### Plugs

3V3 is always the first pin, GND the last:

| Plug | Left / right | Pins |
|---|---|---|
| Toggle switch 1 to 3 | J601 to J603 / J701 to J703 | side A, side B, GND (common) |
| Illuminated button 1 to 3 | J604 to J606 / J704 to J706 | LED+ (3V3), LED-, contact, GND |
| Encoder | J607 / J707 | A, B, button, GND, GND |
| Joystick X, Y, Z | J608 to J610 / J708 to J710 | 3V3, wiper, GND |
| Joystick button | J611 / J711 | contact, GND |
| Nav key 1 to 4, in the middle | J501 to J504 | contact, GND |

### Expanders

MCP23017, one per side and one in the middle. INTA of all three on one /INT line
(MIRROR = 1, ODR = 1), RESET with 10 kΩ to 3V3, 100 nF each. GPA7 and GPB7 can only be
outputs.

| Pins | Left 0x20 and right 0x21 | Middle 0x22 |
|---|---|---|
| GPA0 to GPA3 | toggle switches 1 and 2, two sides each | nav keys 1 to 4 |
| GPA4, GPA5 | toggle switch 3 | free |
| GPA6 | joystick button | free |
| GPA7 | LED 1 | free |
| GPB0 to GPB2 | illuminated buttons 1 to 3 | free |
| GPB3, GPB4, GPB5 | encoder A, B, button | free |
| GPB6 | LED 3 | free |
| GPB7 | LED 2 | free |

The layout may swap pins, but always in the same way on both sides, so that the firmware
needs one table for both.

- **Inputs:** the contact switches to GND, 10 kΩ to 3V3 at every input of a control. The
  pull-up in the chip (about 100 kΩ) is weak for a wire of this length. The firmware
  debounces.
- **LEDs:** from 3V3 through the LED and 270 Ω to the pin, about 5 mA, on when the pin is
  low. After a reset the pins are inputs and the LEDs are off.

### Joystick axes

ADS1115, one per side: AIN0 to AIN2 are the three axes, AIN3 is free and not connected.
Potentiometers supplied from the same 3.3 V, 1 kΩ + 100 nF at each of the three inputs.
ALERT/RDY is not connected.

Rate at 860 samples/s, calculated with the 10 % tolerance of the chip and the time on the
bus: about 220 Hz per axis. Required are 100 Hz.

## What the firmware must do

- Set PWR_HOLD as early as possible, within 1.2 s after start. Switch off
  again if the battery is too low and no USB is present.
- Switch off: shut down, wait until BTN_N is high, PWR_HOLD low, then PWR_OFF
  high and keep it high. PWR_HOLD low alone also works, but takes about 4 s.
- Measure the battery: VBAT_MEAS_EN high, wait 25 ms, read, VBAT_MEAS_EN low. Filter
  the value and switch off at about 3.3 V.
- Treat a charging timeout as normal at a standard USB port: charging may take longer
  than the timer.
- Expanders: IOCON = 0x44 (MIRROR, ODR). GPA7 and GPB7 always as outputs, and all
  free pins of the middle expander as well. After /INT, read
  all three; the line stays low until every chip that reported a change has been read.
- PCF85263A: set the crystal load to 6 pF (default 7 pF) and switch off the clock
  output on INTA.
- Octal PSRAM: `board_build.arduino.memory_type = qio_opi` in PlatformIO.
- Switch on PSRAM ECC, for use in a warm case.
- Deep sleep: hold IO17 with `gpio_hold_en()` and `gpio_deep_sleep_hold_en()`.
  Every reset releases the hold.

**First flash and recovery:** the ROM bootloader does not set PWR_HOLD. Keep the
power button pressed while flashing in download mode.
