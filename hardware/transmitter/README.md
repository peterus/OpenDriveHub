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
| Case | designed, not printed | [case](case/README.md) |
| Firmware | not ported to this hardware | [Architecture](../../docs/architecture.md#supported-hardware) |

| Case | Main PCB |
|---|---|
| ![Case](case/images/hero.png) | ![Main PCB, top](images/pcb_main_top.png) |

## Main components

| Qty | Component | Connected to |
|---|---|---|
| 1 | Main PCB: ESP32-S3-WROOM-1U-N16R8, charger, 3.3 V supply, microSD, clock | - |
| 1 | Waveshare 3.5inch Capacitive Touch LCD (SKU 29318), 480 x 320 | main PCB, by a 100 mm cable |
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
[board.md](pcb/main/docs/design/board.md#open-points): testing the display with
the 100 mm cable comes first.

## Files shared by PCB and case

`parts/main_pcb.step` is the 3D model of the main PCB. It is generated from
`pcb/main/main.kicad_pcb` and not in Git. The test `case/tests/test_pcb_fit.py`
exports it anew on every run, places it in the case and checks that it touches
nothing. CI runs this test when the board or the case changes, so nobody has to
export by hand. To get the file for your own use:

```bash
python3 case/main_pcb.py
```

This needs the KiCad version named in
[the hardware check](../../tools/hardware_check/README.md#kicad-version).
