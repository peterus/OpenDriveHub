# Receiver hardware

An ESP32 development board and a PCA9685 breakout drive up to 8 servos or
speed controllers. There is no receiver PCB yet.

## Parts

| Qty | Component | Notes |
|---|---|---|
| 1 | ESP32 development board (`esp32dev`) | |
| 1 | PCA9685 16-channel PWM breakout | I²C address 0x40 |
| 2 | 4.7 kΩ resistor | I²C pull-ups, if the breakout has none |
| 1 | 100 kΩ and 33 kΩ resistor | battery voltage divider |
| 1 | 5 V supply (BEC) for the servos | current for all servos together |

## Wiring

| From | To |
|---|---|
| ESP32 GPIO21 | PCA9685 SDA |
| ESP32 GPIO22 | PCA9685 SCL |
| ESP32 3V3 | PCA9685 VCC |
| ESP32 GND | PCA9685 GND, servo GND, battery GND |
| BEC 5 V | PCA9685 V+ |
| Battery + | 100 kΩ, then GPIO34; 33 kΩ from GPIO34 to GND |
| PCA9685 channels 0 to 7 | servos and speed controllers |

The divider suits batteries up to 13 V (3.3 V at GPIO34). GPIO0 is reserved
for a configuration button and has no function yet.

## Outputs

Pulses of 1000 to 2000 µs, 1500 µs is the centre. The number of outputs is
`kChannelCount` in `firmware/lib/odh-config/Config.h`. Which vehicle function
drives which channel depends on the vehicle model and can be changed in the web
interface.

When the link is lost for 500 ms, every channel goes to its failsafe value,
1500 µs unless changed with the console command `failsafe set <channel> <µs>`.

Flashing and configuration: [Getting started](../../docs/getting-started.md).
Connection and failsafe in detail: [Radio protocol](../../docs/protocol.md).
