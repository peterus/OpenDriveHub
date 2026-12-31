---
doc: testing
status: draft
user_edited: false
---
# Testing the first board

What is needed to test the first board, also when an AI agent (Claude) runs the tests from
a PC. What has to be measured is in [board.md](board.md#open-points) and
[requirements.md](requirements.md#acceptance).

Start with the basic bench and the test firmware. Build the full bench only when the
first board runs.

## On the board

| Access | Use |
|---|---|
| J302, USB-C | flash, reset and log, without pressing a button on the board |
| [TP201 to TP206](architecture.md#test-points) | supply voltages |
| J301, UART | log when USB is unplugged or does not work |
| J303, I²C test header | logic analyser on the bus of the expanders and ADCs |

J301 and J303 are not fitted and not in the BOM. Order two pin headers 1 x 4 with 2.54 mm
pitch (Mouser 710-61300411121) and solder them in for the tests.

## Basic bench

| Item | For | Note |
|---|---|---|
| PC or Raspberry Pi | runs the agent and all tools | |
| USB hub that switches the 5 V of each port | plug and unplug USB by command | many hubs switch only the data lines |
| Lab supply with remote control | battery at J201, 3.0 to 4.2 V, measures the current | see [Limits](#limits) |
| Two relays or optocouplers with USB control | one across J202 as power button, one in the lead to J201 | |
| USB-UART adapter, 3.3 V | J301 | TX of the board to RX of the adapter; leave its supply pin open |
| Logic analyser, 8 channels, at least 100 MS/s | SPI and I²C | |
| Multimeter with remote control | test pads | clips or soldered wires |
| Webcam | display and LEDs | fixed mount, constant light |
| Display with 100 mm cable, microSD card, CR1220, antenna | belong to the board | never transmit without the antenna |

## Full bench

| Item | For |
|---|---|
| Test board at the XH plugs | plays the switches and joysticks (30 contacts, 6 voltages from 0 to 3.3 V) and reads the 6 LED outputs |
| Oscilloscope with remote control, at least 100 MHz | VBUS while plugging in, switch-on, edges of the SPI clock |
| Electronic load | 3.3 V supply under load |
| USB sources with 0.5 A, 1.5 A and 3 A | input current limit |
| Receiver board | radio |

The test board does not exist yet. Without it, a person moves the controls while the
firmware prints what it reads.

## Software

- The firmware has to be ported to this board first, see
  [Architecture](../../../../../../docs/architecture.md#supported-hardware).
- A test firmware that checks one block after the other (I²C addresses, inputs, ADCs, LEDs,
  display, touch, card, clock, battery voltage, radio) and prints one line per
  check with OK or error, so that a program can read it. It does not exist yet.

## First steps

1. A person checks the soldering by eye and measures that 3V3, VSYS and VBAT_PROT have no
   short to GND.
2. First power from the lab supply at J201, without USB: 3.7 V, limit 100 mA. Raise the
   limit only when the voltages at the test pads are right.
3. First flash: hold the power button (J202) all the time. Until a firmware sets PWR_HOLD,
   the board is on only while the button is held.

## Limits

- **USB and lab supply together:** the charger pushes its charging current into J201, and a
  normal lab supply cannot take it. Open the relay in the lead to J201 before USB gets
  5 V. The board then runs from USB.
- **Charging** needs a battery simulator (a supply that also takes current) or the real pack. With the real
  pack a person is present all the time.
- **The agent must not be able to change the safety limits.** Set overvoltage and
  overcurrent limits at the supply itself and lock them: 4.3 V, and the current that the
  test needs.
- Soldering, the first power-on and everything with the real pack stay with a person.
