---
doc: requirements
status: approved
user_edited: false
approved_at: 2026-12-30
---
# Requirements

The transmitter has two boards:

- **Main PCB:** ESP32-S3, display with touch, microSD, clock, USB-C, battery
  charger, 3.3 V supply, power button. This project.
- **IO PCB:** connects all controls by cable, has the I²C expanders and ADCs, and
  hangs on the main PCB by one cable. Not designed yet; it will get its own
  KiCad project next to this one.

The controls sit in the case, not on a board. Version 1 has only what is
necessary: no audio, no vibration motor, no balancer connector.

How this is solved: [architecture.md](architecture.md). Why:
[decisions.md](decisions.md).

## Main PCB

- ESP32-S3 module with external 2.4 GHz antenna.
- Waveshare 3.5inch Capacitive Touch LCD (SKU 29318), by a 100 mm cable.
- microSD card, reachable from outside the case.
- Clock that keeps the time without the battery pack, for time stamps
  (about ±20 ppm).
- USB-C for programming, debugging and charging, reachable from outside.
- UART header, BOOT and RESET button.
- Connector for the IO PCB: 3V3, GND, SDA, SCL, /INT.

## IO PCB

Every control has its own JST-XH plug (2.5 mm).

| Control | Qty | Plugs each | Signals each |
|---|---|---|---|
| Toggle switch, three positions | 6 | 1 x 3-pin (common, two sides) | 2 digital |
| Illuminated button | 6 | 1 x 4-pin (2 contacts, LED+, LED-) | 1 digital, 1 LED output |
| Nav key | 4 | 1 x 2-pin | 1 digital |
| Rotary encoder EC11 with button | 2 | 1 x 5-pin (A, B, C, 2 x button) | 3 digital |
| Joystick JH-D400X-R4 | 2 | 3 x 3-pin (per axis: 3V3, wiper, GND), 1 x 2-pin (button) | 3 analog, 1 digital |

Together **30 digital inputs, 6 LED outputs, 6 analog inputs and 26 plugs**.
Analog inputs at about 100 Hz.

## Power

- One 18650 pack, 1S2P, 3.7 V, 5200 mAh, 3.0 to 4.2 V, JST-XH 2-pin,
  68 x 37 x 19 mm. It is used as bought. Its data (capacity, protection,
  polarity) come from the seller and are not verified.
- Charging over USB-C while the transmitter runs. The charging current follows
  what the USB source offers, without help from the ESP32.
- Plugging in USB charges only. It does not switch the transmitter on.
- A push button switches on. A long press lets the firmware shut down and then
  cut its own supply.
- The transmitter stays on through boot and watchdog reset.
- The battery voltage can be measured. No current flows through the divider
  when the transmitter is off.
- The firmware switches off at about 3.3 V. There is no protection in
  hardware on the board; the protection in the pack is the second line.
- A deeply discharged pack does not have to be recovered.
- Protection against a battery with wrong polarity.

No battery life is required. Calculated: about 15 to 19 h.

## Mechanical

- Main PCB 78 x 64 mm, M2 holes in the corners, all parts on top.
- The battery connector J201 points into the battery box. No other connector
  sits on that edge.
- USB-C and microSD sit at the opposite edge, at the rear wall of the case.
- IO PCB: 78 x 80 mm, 14 mm high with connectors, is kept free in the case.
- Positions in the case: [case README](../../../../case-v2/README.md).

## Making

- Boards from JLCPCB, parts from Mouser. The USB-C socket is the exception
  (LCSC/JLCPCB C2988369).
- Assembled by hand with stencil and hot plate, therefore 0805 passives.
- KiCad's own libraries where possible.
- Only two kinds of boards.

## Acceptance

Before ordering: ERC and DRC clean, simulations inside their limits
(`ci.yaml`), the STEP export touches nothing in the case.

On the first board:

- All inputs and outputs work in a firmware test.
- The pack charges over USB-C while the transmitter runs; charging state and USB
  state can be read.
- Input current: about 1.4 A at a source of 1.5 A or more, about 0.45 A at a
  standard USB port.
- The transmitter stays on after the button is released, survives a watchdog
  reset, and a long press switches it off.
- It switches off at about 3.3 V.
- Battery voltage reading matches a multimeter.

## Open points

- IO PCB: design, size, cable length to the main PCB, ESD protection and series
  resistors on the link, debouncing.
- Joystick: wire colours and pin assignment are not in the datasheet; measure
  before wiring.
- Illuminated buttons: type and LED colour not chosen. 270 Ω and about 5 mA are
  assumed for red, yellow or green.
- Power button: type not chosen (12 mm, momentary).
- Antenna: type not chosen.
- Pack: measure open-circuit voltage, protection thresholds and polarity.
- EMC and certification are not covered.
