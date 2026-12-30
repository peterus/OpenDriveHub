# Transmitter hardware

A flat hand-held transmitter with its own PCBs. A strap-carried tray that the
case bolts onto is planned for later.

```
18650 pack --- main PCB --- display with touch
USB-C ---------   |
                  | cable: 3V3, GND, I²C, interrupt
                  |
               IO PCB --- sticks, switches, buttons, encoders, nav keys
```

| Part | State | Where |
|---|---|---|
| Main PCB | routed, checks clean, not ordered | [pcb/main](pcb/main/), [design documents](pcb/main/docs/design/requirements.md) |
| IO PCB | not designed; its requirements are part of the main PCB's | - |
| Case | designed, not printed | [case-v2](case-v2/README.md) |
| Firmware | not ported to this hardware | [Architecture](../../docs/architecture.md#supported-hardware) |

| Case | Main PCB |
|---|---|
| ![Case](case-v2/images/hero.png) | ![Main PCB, top](images/pcb_main_top.png) |

## Main components

| Qty | Component | Connected to |
|---|---|---|
| 1 | Main PCB: ESP32-S3-WROOM-1U-N16R8, charger, 3.3 V supply, microSD, clock | - |
| 1 | Waveshare 3.5inch Capacitive Touch LCD (SKU 29318), 480 x 320 | main PCB |
| 1 | 18650 pack 1S2P, 3.7 V, 5200 mAh, JST-XH, 68 x 37 x 19 mm | main PCB |
| 1 | Momentary power button, 12 mm panel mount (type not chosen) | main PCB |
| 1 | 2.4 GHz antenna with U.FL lead (type not chosen) | ESP32 module |
| 2 | Joystick JH-D400X-R4: three axes and a button | IO PCB |
| 6 | Toggle switch, three positions | IO PCB |
| 6 | Illuminated push button (type not chosen) | IO PCB |
| 2 | Rotary encoder EC11 with button | IO PCB |
| 4 | Nav key (tact switch) under the display | IO PCB |

Version 1 has no speaker and no vibration motor.

## Before ordering the main PCB

The open points are in
[board.md](pcb/main/docs/design/board.md#open-points): the position of the
USB-C socket and the length of the display cable come first.

## Files shared by PCB and case

`parts/pcb_main_actual.step` is the STEP export of the main PCB. The case
tests place it in the case and check that it touches nothing. Export it again
when the outline, a connector or a tall part changes:

```bash
kicad-cli pcb export step -o ../../parts/pcb_main_actual.step main.kicad_pcb
```

Run this in `pcb/main/` with the KiCad version named in
[the hardware check](../../tools/hardware_check/README.md#kicad-version).
