# OpenDriveHub

Open-source radio control for functional model vehicles: excavators, dump
trucks, tractors, cranes. A hand-held transmitter, a receiver in the vehicle,
ESP-NOW between them, telemetry back to the operator.

![Transmitter case](hardware/transmitter/case-v2/images/hero.png)

The same documentation as a website, with search:
<https://peterus.github.io/OpenDriveHub/>

## Status

| Part | State |
|---|---|
| Firmware | Runs on ESP32 development boards. It is **not ported to the new transmitter main PCB yet**, see [Architecture](docs/architecture.md#supported-hardware). |
| Transmitter main PCB (ESP32-S3) | Designed and routed, not ordered yet |
| Transmitter IO PCB (connects the controls) | Not designed yet |
| Transmitter case | Designed in SolidCraft, not printed yet |
| Receiver | ESP32 board with a PCA9685 breakout; no PCB of its own |
| Simulation | Transmitter and receiver run on Linux without hardware |

## Try it without hardware

```bash
git clone https://github.com/peterus/OpenDriveHub.git
cd OpenDriveHub/firmware
pio run -e sim_rx -t exec      # terminal 1: receiver
pio run -e sim_tx -t exec      # terminal 2: transmitter
```

Building, flashing and connecting: [Getting started](docs/getting-started.md).

## Repository

| Folder | Content |
|---|---|
| `firmware/` | one PlatformIO project for transmitter, receiver, tests and simulation |
| `hardware/transmitter/` | main PCB (KiCad) and case (SolidCraft) |
| `hardware/receiver/` | receiver wiring |
| `footprints/`, `symbols/` | KiCad libraries used by the boards |
| `tools/` | board checks and the documentation website |
| `docs/` | general documentation; the rest is next to what it describes |

## Documentation

- [Getting started](docs/getting-started.md): build, flash, connect, configure
- [Architecture](docs/architecture.md): how the firmware is built up
- [Radio protocol](docs/protocol.md): packets, channels, connection
- [Transmitter hardware](hardware/transmitter/README.md): PCBs, case, battery, display
- [Receiver hardware](hardware/receiver/README.md): wiring and outputs
- [Simulation](firmware/sim/README.md) and [console tests](firmware/test/test_console/README.md)
- [Hardware check](tools/hardware_check/README.md)
- [Rules for contributing](AGENTS.md), for people and AI agents

## License

OpenDriveHub uses one licence per kind of source:

| Folder | Licence |
|---|---|
| `hardware/`, `footprints/`, `symbols/` (PCBs, case, KiCad libraries) | CERN-OHL-S-2.0 – see [hardware/LICENSE](hardware/LICENSE) |
| everything else (firmware, docs, tools) | GPL-3.0-or-later – see [LICENSE](LICENSE) |

Third-party files keep their publishers' terms and are not covered by the
licences above:

- 3D models in `footprints/OpenDriveHub.3dshapes/` (see the README there)
- SPICE models in `hardware/transmitter/pcb/main/sim/models/` (see the README there)
