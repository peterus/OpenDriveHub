---
doc: requirements
status: draft
user_edited: false
approved_at:
---
# Requirements

The transmitter has one board, the **main PCB**: ESP32-S3, display with touch,
microSD, clock, USB-C, battery charger, 3.3 V supply, power button, and the
expanders, ADCs and plugs for all controls. The digital part is in the middle,
the plugs of the controls are on the left and right, each side for the controls
of its side.

Left and right are seen by the person holding the transmitter. In the case the
board is turned by 180°, so left is the right half of the board file.

The controls sit in the case, not on a board. Version 1 has only what is
necessary: no audio, no vibration motor, no balancer connector.

How this is solved: [architecture.md](architecture.md). Why:
[decisions.md](decisions.md).

## Digital part

- ESP32-S3 module with external 2.4 GHz antenna.
- Waveshare 3.5inch Capacitive Touch LCD (SKU 29318), by a 100 mm cable.
- microSD card, reachable from outside the case.
- Clock that keeps the time without the battery pack, for time stamps
  (about ±20 ppm).
- USB-C for programming, debugging and charging, reachable from outside.
- BOOT and RESET button. For tests: UART and I²C headers (not fitted) and test pads for the
  supply.

## Controls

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

| Place | Controls | Digital inputs | LED outputs | Analog inputs | Plugs |
|---|---|---|---|---|---|
| Left, right (each) | 3 toggle switches, 3 illuminated buttons, 1 encoder, 1 joystick | 13 | 3 | 3 | 11 |
| Middle | 4 nav keys | 4 | - | - | 4 |

Both sides have the same circuit and the same pin assignment. Their placement is
mirrored.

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

- Main PCB about 150 x 64 mm, centred in the case, all parts on top. The case has room for
  about 230 x 64 mm.
- M2 holes in the corners, between the middle and the two sides, in the middle of each plug
  field and near the plugs of the nav keys, so that the board does not bend when a plug is pushed in.
- The plugs of the controls sit at the same places on both sides, mirrored.
- The battery connector J201 points into the battery box. No other connector
  sits on that edge.
- USB-C and microSD sit at the opposite edge, at the rear wall of the case.
- J401 lies under the connector of the display, in the same direction, so that the cable is
  not twisted.
- At most 50 mm straight between J401 and the connector of the display, so that half of
  the 100 mm cable stays as slack.
- Positions in the case: [case README](../../../../case/README.md).

## Making

- Boards from JLCPCB, parts from Mouser. The USB-C socket is the exception
  (LCSC/JLCPCB C2988369).
- Assembled by hand with stencil and hot plate: 0805 passives, and packages that are easy to
  solder where there is a choice.
- KiCad's own libraries where possible.
- Hot plate 100 x 100 mm: all SMD parts lie within less than 100 mm of the board's width,
  outside are only plugs. One pass is then enough.
- Only one kind of board.

## Acceptance

Before ordering: ERC and DRC clean, simulations inside their limits
(`ci.yaml`), the STEP export touches nothing in the case.

On the first board (equipment: [testing.md](testing.md)):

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

- Case: it still has the old positions of two boards. Supports, rear wall openings, the
  notch for the battery plug and cable anchors have to follow the new board.
- Joystick leads: the datasheet names 100 mm and 200 mm. Measure whether they reach the
  plugs.
- Joystick: wire colours and pin assignment are not in the datasheet; measure
  before wiring.
- Illuminated buttons: type and LED colour not chosen. 270 Ω and about 5 mA are
  assumed for red, yellow or green.
- Power button: type not chosen (12 mm, momentary).
- Antenna: type not chosen.
- Pack: measure open-circuit voltage, protection thresholds and polarity.
- EMC and certification are not covered.
