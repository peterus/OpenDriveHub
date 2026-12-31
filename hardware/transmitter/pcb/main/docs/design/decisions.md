---
doc: decisions
status: draft
user_edited: false
approved_at:
---
# Decisions

The decisions that apply to the current design, with their reasons. When a decision
is replaced, replace its entry; Git keeps the history.

## 2026-12-31 — One board, controls by cable

Replaces the split into main and IO PCB (2026-10-20). The digital part is in the middle,
the plugs of the controls are left and right, mirrored. One board to order and assemble,
no cable and no plugs between two boards, short wires to the controls. Neither
board was ordered, so the change costs little now.

Price: the board is about 150 mm wide instead of 78 mm, and a fault in one part affects
the whole board. No plug-in modules and no small board per control, as before.

## 2026-10-20 — Three-position switches, all joystick functions

All six toggles are read as three-position switches. A two-position switch fits
there too, but not the other way round. The third axis and the button of the
joysticks are used.

## 2026-12-31 — MCP23017 in SOIC-28

Easiest package to solder by hand. SSOP-28 needs about 350 mm² less for the three, but the
SMD parts stay within 97 mm with SOIC-28 as well, so they fit on the hot plate.

## 2026-12-31 — Plugs mirrored, a hole in each plug field

A control has its plug at the same place on both sides. The plugs of the
nav keys are together in the middle, below the cable opening of the display housing, because
the keys sit in the middle too. A screw in the middle of each field takes the force when a
plug is pushed in.

## 2026-12-31 — Series resistors and test points

33 Ω in SCK and MOSI damp reflections on the 100 mm display cable. They cost almost nothing,
and a missing resistor cannot be added later. If the signal is too slow, 0 Ω fits instead.
The supply has bare pads, enough for a probe. The control I²C has the pin header J303,
because a logic analyser stays plugged in; it goes to no other plug.

## 2026-10-22 — JST-XH for all controls

One plug type, one plug per control, with 2 to 5 pins. Easy to buy and crimp, cannot be
plugged in the wrong way round. JST-PH is smaller but harder to crimp.

## 2026-12-31 — R225 protects U203 and U204

Plugging in a USB cable can lift VBUS to about 7 V for a moment; U203 and U204 tolerate
6.5 V. 100 Ω in their supply, with C212 and C213 behind it, keeps the peak away from them.
The charging current no longer runs over their pads. Calculation:
[simulation.md](simulation.md#usb-plug-in-peak-d203-r225-u203-u204).

## 2026-12-31 — Three MCP23017 and two ADS1115

One MCP23017 and one ADS1115 per side: 13 inputs and 3 LEDs fill one expander exactly.
The third MCP23017 sits in the middle and reads the four nav keys. They would fit on free
ESP32 pins, but those are scarce and stay in reserve. About 40 signals are too many for the ESP32 alone. All five chips run on one
bus at 400 kHz without a multiplexer.

## 2026-12-31 — No plug for free pins

Only what the controls need is led out. A pin header for the free pins of the ESP32, the
middle expander and the ADCs was too large for something nobody uses yet.

## 2026-12-31 — Display connector turned

J401 has the direction of the connector on the display. Across it, the cable would need a
quarter turn, which costs length and pulls at the contacts.

## 2026-12-31 — SMD parts within 100 mm

The hot plate is 100 x 100 mm. With only plugs outside, the board is soldered in one pass.

## 2026-10-22 — Joystick JH-D400X-R4

Potentiometer joystick with three axes and a button. Hall gimbals cost more and
have neither a third axis nor a button; thumb sticks have too little travel.

## 2026-12-31 — Two I²C buses stay

The expanders and ADCs have their own bus. A fault in the display cable, which carries the
touch bus, must not block the controls, and reading the controls does not have to wait for
touch and clock.

## 2026-10-22 — No audio, no balancer in version 1

Keeps version 1 small. Without audio there is no 5 V rail. The vibration motor was
dropped as well (2026-12-30).

## 2026-11-04 — Clock PCF85263AT

A DS3231MZ+ costs about 13 €. ±20 ppm are enough for time stamps. The PCF85263AT has
its load capacitors and the battery switch-over built in.

## 2026-11-14 — 1S2P pack, charging over USB-C, buck-boost

One 18650 pack with protection. The BQ24074 supplies the transmitter while it
charges. The TPS63000 gives 3.3 V over the whole battery range. Plugging in USB does
not switch on.

## 2026-11-14 — Power button with electronic hold

Button instead of a slide switch, so that the firmware can shut down in order.
PWR_HOLD on IO17, button on IO18.

## 2026-11-14 — Charging current follows the USB source

A comparator reads the CC pins and switches the input limit between about 0.45 A and
1.4 A. It works without the ESP32 and with the transmitter off. No USB PD.

## 2026-11-14 — Charge timer stays at 9.1 h

The largest setting would give only 5 % more. At a standard USB port charging may
run into the timeout; the firmware treats that as normal.

## 2026-11-14 — Battery protection in the firmware

The firmware switches off at 3.3 V, the pack has its own protection. No
additional supervisor on the board. Risk: if the firmware hangs, only the pack
protects itself. A deeply discharged pack does not have to be recovered.

## 2026-11-14 — Battery divider can be switched off

No current from the battery and no feedback into the ESP32 while the transmitter
is off.

## 2026-11-14 — Hold the button for the first flash

No jumper for PWR_EN. Later updates come over the air.

## 2026-11-14 — Inductor SRN3012BTA-2R2M

Saturates at 2.4 A typical, above the 2.0 A limit of the TPS63000. More reserve:
SRP3012TA-2R2M (3.4 A), land pattern unclear.

## 2026-12-05 — Changes after the schematic review

- D201, D202: silicon diodes 1N4148WS. The leakage of a warm Schottky diode could look
  like a pressed button. For the same reason R213 is 10 kΩ.
- C210: 22 µF, X7R, 1206, for a hold time of at least 1.2 s.
- microSD: 10 kΩ pull-ups on all lines and 10 µF at its supply.
- Every part has an MPN and is bought at Mouser. Exception: J302 (GT-USB-7010ASV),
  which is only sold at LCSC/JLCPCB and fitted by the fab.
- Passives in 0805 for hand assembly.

## 2026-12-05 — P-FET DMP2045U-7

Its on-resistance is specified at -2.5 V (58 mΩ), which matters at an empty
battery.

## 2026-12-06 — Pins ordered for the layout

Display DC on IO3, battery ADC on IO9, backlight on IO48. The SPI bus then runs to
the display and the card without crossings.

## 2026-12-06 — C211 is 10 nF

With 100 nF the charger took 1.4 A from a 500 mA port for about 1 ms after plugging
in. Now it is at most 0.16 ms.

## 2026-12-06 — The firmware cuts the supply (PWR_OFF)

With PWR_HOLD alone the enable pin passed its undefined range slowly, over about
2.4 s. Q206 empties C210 in about 10 ms. R223 is 220 Ω so that it stays within its
rating while the button is held.

## 2026-12-06 — Battery connector stands over the edge

J201 stands 3.5 mm over the board edge, so that it reaches through the wall of the
battery box.

## 2026-12-08 — ESP32-S3 module with 8 MB PSRAM

N16R8 instead of N16R2: more memory for display buffers, fonts and pictures. Same size
and pins. IO35 to IO37 are used inside the module.

## 2026-12-08 — Display Waveshare 3.5" IPS

ST7796S over SPI, FT6336U touch over I²C. Simple and cheap. RGB panels need too
many pins, EVE and serial HMI displays cost more or are slower, 4" SPI displays
exist almost only as TN. It is readable in the shade, not in direct sun.

## 2026-12-30 — Order preparation

- U302 is the variant USBLC6-2SC6Y, R211 the variant RC0805FR-10100RL: the
  usual ones are out of stock.
- ENIG surface, flat for the paste print of the 0.5 mm QFN.
- Stencil ordered with the boards.
- No open vias in SMD pads; GND pads of J302 shortened by 0.02 mm.

## 2026-12-30 — Four nav keys

Four keys under the display instead of three.

## 2026-12-30 — USB-C socket over the edge

The front of J302 stands 0.4 mm over the board edge. Further in, a plug can hit the
board before it is fully in.

## 2026-12-30 — Display cable 100 mm

The two connectors are at most 50 mm apart in the case. The rest is slack, so that the
top can be lifted off with the cable plugged in.
