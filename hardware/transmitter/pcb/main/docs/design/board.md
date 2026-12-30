---
doc: board
status: draft
user_edited: false
approved_at:
---
# Board

78 x 64 mm, 4 layers, 1.6 mm, all parts on top, M2 holes in the corners. Routed;
DRC with schematic parity shows only the three kinds of warnings that `ci.yaml`
allows. Made by JLCPCB with ENIG, stencil ordered with it (`main.fab.json`).

In the board file the outline is x 100 to 178, y 100 to 164.

| Top | Bottom |
|---|---|
| ![Top](../../../../images/pcb_main_top.png) | ![Bottom](../../../../images/pcb_main_bottom.png) |

## Edges

| Edge | Connectors |
|---|---|
| Top | J201 battery only. Its front stands 3.5 mm over the edge and reaches into the battery box. |
| Bottom | J302 USB-C, J402 microSD |
| Left | J401 display |
| Right | J202 power button, J501 IO PCB, antenna end of U301 |

In the case the board is turned by 180°: the bottom edge is at the rear wall.

## Stack-up and rules

JLC04161H-7628: F.Cu signals, In1.Cu solid GND, In2.Cu 3V3 and supply tracks,
B.Cu signals.

| Class | Track | Clearance | Via | Nets |
|---|---|---|---|---|
| Default | 0.2 | 0.15 | 0.6/0.3 | all others |
| Power | 0.5 | 0.2 | 0.6/0.3 | VBUS, VSYS, VBAT_IN, VBAT_PROT |
| Supply3V3 | 0.4 | 0.2 | 0.6/0.3 | 3V3 |

Currents: VBUS, VSYS and battery up to 1.5 A, 3V3 up to about 0.6 A.

No copper on any layer in x 174 to 180, y 106 to 132 (antenna end of U301).

## Placement rules

- Q201 and U201 close to J201; the track from J201 to Q201 is not protected.
- Input and output capacitors, L201 and U202 close together.
- C202 at most 3 mm from U201 IN.
- U302 between J302 and the rest of the board.
- Y401 at most 5 mm from U401.
- J401 close to the edge.

## Routing notes

- A via at every GND pad, GND vias about every 3 mm, thermal vias under U201 and
  U202.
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

The bottom carries name, revision, date, author, licence and source address.
Update revision and date with every new version.

## Open points

Before ordering:

- **J302 (USB-C):** by its footprint, the front of the socket sits about 0.6 mm inside
  the board edge. A plug can hit the board before it is fully in. Moving the
  socket about 1 mm outward fixes this; the case has room for it.
- **J302, 3D model:** it sits about 1.04 mm too far inside compared with the
  footprint. This affects only the STEP export.
- **Display cable:** the two connectors are 47 mm apart in the case. To lift the top
  off, the cable has to be longer, about 100 mm. Test the display with that length at
  the intended SPI clock first.

On the first board:

- Measure boot time until PWR_HOLD, battery current with radio, display and card
  active, and the input current with both kinds of USB source.
- Measure VBUS while plugging in: U203 and U204 tolerate 6.5 V, D203 clamps short
  peaks at about 9 V.
- Check that a CR1220 fits the holder BT401 and where its plus pole is.
- Check the temperature inside the closed case in the sun: the ESP32 module is
  rated for 65 °C ambient, 85 °C with PSRAM ECC.
