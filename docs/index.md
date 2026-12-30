---
layout: default
title: OpenDriveHub
---

# OpenDriveHub

Open-source radio control for functional model vehicles: excavators, dump
trucks, tractors, cranes.

![Transmitter case](https://raw.githubusercontent.com/peterus/OpenDriveHub/main/hardware/transmitter/case-v2/images/hero.png)

- **ESP-NOW radio link** with telemetry back to the transmitter: 50 Hz
  control, 10 Hz telemetry, no router needed.
- **Vehicle selection on the transmitter:** receivers announce themselves,
  the operator picks one.
- **Failsafe** in the receiver when the link drops.
- **Presets** for generic vehicles, dump trucks, excavators, tractors and
  cranes.
- **Web configuration** over each device's own WiFi access point.
- **Simulation** of both sides on Linux.

The firmware runs on ESP32 development boards today. A transmitter with its
own PCBs and case is being built, see
[Transmitter hardware](https://github.com/peterus/OpenDriveHub/blob/main/hardware/transmitter/README.md).

## Documentation

- [Getting started](getting-started.md)
- [Architecture](architecture.md)
- [Radio protocol](protocol.md)
- [Transmitter hardware](https://github.com/peterus/OpenDriveHub/blob/main/hardware/transmitter/README.md)
- [Receiver hardware](https://github.com/peterus/OpenDriveHub/blob/main/hardware/receiver/README.md)
- [Simulation](https://github.com/peterus/OpenDriveHub/blob/main/firmware/sim/README.md)

Source code, issues and licences:
[github.com/peterus/OpenDriveHub](https://github.com/peterus/OpenDriveHub)
