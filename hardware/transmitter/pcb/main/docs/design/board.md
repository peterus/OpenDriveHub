---
doc: board
status: draft
user_edited: false
approved_at:
---
# Board

150 x 64 mm, 4 layers, 1.6 mm, all parts on top. Routed; DRC with schematic parity shows
only the kinds of warnings that `ci.yaml` allows. Made by JLCPCB with ENIG, stencil ordered
with it (`main.fab.json`).

In the board file the outline is x 64 to 214, y 100 to 164. In the case the board is centred
and turned by 180°: case x = 139 - x, the bottom edge is at the rear wall, and the left side
of the transmitter is the right half of the file.

| Top | Bottom |
|---|---|
| ![Top](../../../../images/pcb_main_top.png) | ![Bottom](../../../../images/pcb_main_bottom.png) |

## Connectors

| Place | Connectors |
|---|---|
| Top edge | J201 battery only, x 118.25. Its front stands 3.5 mm over the edge and reaches into the battery box. |
| Bottom edge | J302 USB-C, x 134; J402 microSD, x 153. The front of J302 stands 0.4 mm over the edge, so that a plug goes fully in. |
| Middle | J501 to J504 nav keys, in a row at y 129.4 and in the order of the keys; J301 UART; J303 I²C test, x 105.2, y 130 to 137.6; J401 display, centre x 171.0, y 146.2, pin 1 at the top |
| Left and right | plugs of the controls |

### Plugs

Three rows on each side, mirrored about x 139. From the top edge down:

| Row | Plugs |
|---|---|
| Inner | encoder, joystick button, joystick X, Y, Z |
| Middle | toggle switch 1, 2, M2 hole, toggle switch 3 |
| Outer | illuminated button 1, 2, 3; left also J202 power button |

Pin 1 is at the top on every plug. The silkscreen names each plug (TGL, BTN, ENC, STK, X, Y,
Z, NAV, PWR). J201 has + and - at its pins, J401 has 1 and VCC at pin 1,
J301 and J303 have the name of each signal.

### Test points

VSYS, 3V3, EN and GND are left of U301 (x 150 and 155, y 109 to 112), BAT and GND at x 126.5,
y 136 to 138. What they carry: [architecture.md](architecture.md#test-points).

### M2 holes

| x | y |
|---|---|
| 67.5, 103.5, 174.5, 210.5 | 103.5 and 160.5 |
| 77.475, 200.525 | 126.4 |
| 146 | 122 |

The hole in the middle is 7 mm beside the centre line, because the two halves of the case
bottom meet there.

### Hot plate

The SMD pads lie between x 91.4 and 187.9, that is 96.5 mm. Only plugs are outside;
they are soldered by hand afterwards, like BT401, J201, J301, J303 and J501 to J504.

## Stack-up and rules

JLC04161H-7628: F.Cu signals, In1.Cu solid GND, In2.Cu 3V3 and supply tracks,
B.Cu signals.

| Class | Track | Clearance | Via | Nets |
|---|---|---|---|---|
| Default | 0.2 | 0.15 | 0.6/0.3 | all others |
| Power | 0.5 | 0.2 | 0.6/0.3 | VBUS, VSYS, VBAT_IN, VBAT_PROT |
| Supply3V3 | 0.4 | 0.2 | 0.6/0.3 | 3V3 |

Tracks of the last two classes get narrower where they reach small pads.

Currents: VBUS, VSYS and battery up to 1.5 A, 3V3 up to about 0.6 A.

U301 has a U.FL connector and no antenna on the module, so copper may run under it.

At J607 pins 4 and 5 and J707 pin 5 the outer pour would leave only a small island. The two rules
`gnd_pads_without_pour_*` in `main.kicad_dru` keep the pour away from them; they connect to
In1.Cu.

## Placement rules

- Q201 and U201 close to J201; the track from J201 to Q201 is not protected.
- Input and output capacitors, L201 and U202 close together.
- C202 at most 3 mm from U201 IN.
- U302 between J302 and the rest of the board.
- Y401 at most 5 mm from U401.
- J401 under the connector of the display (case x -36.6, y 66.6, file x 175.6, y 135.9) and in
  its direction, pin 1 towards the user. It may sit up to 12 mm further to the rear wall,
  because the display is tilted. Straight length of the cable: 46 mm.
- 100 nF at the supply pin of each expander and ADC.
- R304 and R305 at the SPI pins of U301, at most 5 mm away.

## Routing notes

- A via at every GND pad, GND vias mostly every 3 mm, thermal vias under U201 and
  U202.
- F.Cu and B.Cu carry signals in all directions; In2.Cu carries only the supplies and
  ILIM_HI, PWR_EN.
- No vias under J402 (keepout of the footprint).
- No open via hole in an SMD pad, except the thermal vias of U201; the solder
  would run into it on the hot plate.

## Changes to library footprints

These exist only on the board. Do not overwrite them with "update footprints".

- J302: the GND pads A1, A12, B1 and B12 are 0.02 mm shorter, for 0.21 mm to the
  locating holes. The custom rule `J302_vendor_pattern` allows 0.15 mm there.
- J402: changed locally.
- Silkscreen lines are 0.15 mm, the minimum of the manufacturer.

## Silkscreen

References without room are hidden: D203, R508, R608, R613, R618, R701, R710; also TP201 to TP206, which have
the name of the net instead. The fabrication layer shows them.

The bottom carries name, revision, date, author, licence and source address.
Update revision and date with every new version.

## Open points

Before ordering:

- **Display cable:** test the display with the 100 mm cable at the intended SPI clock
  first.
- **VBUS peak while plugging in:** about 7 V are expected at U203 and U204, which tolerate
  6.5 V, see [simulation.md](simulation.md#usb-plug-in-peak-d203-u203-u204). Decide
  whether a series resistor in their supply is added.

On the first board (equipment: [testing.md](testing.md)):

- Measure boot time until PWR_HOLD, battery current with radio, display and card
  active, and the input current with both kinds of USB source.
- Measure VBUS with an oscilloscope while plugging in.
- Check that a CR1220 fits the holder BT401 and where its plus pole is.
- Check the temperature inside the closed case in the sun: the ESP32 module is
  rated for 65 °C ambient, 85 °C with PSRAM ECC.
