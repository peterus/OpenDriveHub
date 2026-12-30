# Firmware architecture

Transmitter and receiver are built from one PlatformIO project in
`firmware/`. Both use the Arduino framework on FreeRTOS and share the
libraries in `firmware/lib/`. All code is C++20 in the namespace `odh`.

```
Transmitter                                      Receiver

input modules --> TransmitterApp                 ReceiverRadioLink --> OutputManager --> PCA9685
                   |          |                      |        ^
                display   TransmitterRadioLink <-- ESP-NOW    +-- BatteryMonitor
```

## Supported hardware

| | Firmware today | New transmitter |
|---|---|---|
| Controller | ESP32 development board (`esp32dev`) | ESP32-S3-WROOM-1U-N16R8 |
| Display | ILI9341, 320 x 240, SPI | ST7796S, 480 x 320, SPI |
| Touch | XPT2046, resistive | FT6336U, capacitive, I²C |
| Inputs | up to 6 I²C modules behind a TCA9548A multiplexer | IO PCB with 3 x MCP23017 and 2 x ADS1115 |
| Power | battery measurement only | charger, soft power button, switched battery measurement |

The new hardware is described in
[Transmitter hardware](https://github.com/peterus/OpenDriveHub/blob/main/hardware/transmitter/README.md);
its pin map is in
[the design of the main PCB](https://github.com/peterus/OpenDriveHub/blob/main/hardware/transmitter/pcb/main/docs/design/architecture.md#gpio-pin-map).
The port has not been started. Until then the code in
`src/transmitter/backplane/` and `src/transmitter/modules/` stays, because the
current firmware reads its controls through it.

### Pins of the current transmitter firmware

| Function | GPIO |
|---|---|
| I²C SDA, SCL (TCA9548A at 0x70, 4.7 kΩ pull-ups to 3V3) | 21, 22 |
| SPI MOSI, MISO, SCK (display and touch) | 23, 19, 18 |
| Display CS, DC, RST, backlight | 5, 27, 26, 32 |
| Touch CS, IRQ | 4, 33 |
| Battery voltage through a 100 kΩ / 33 kΩ divider | 34 |

Each multiplexer channel 0 to 5 takes one module. They are detected at start
by their I²C address:

| Module | Chip and address | Inputs |
|---|---|---|
| Potentiometers | ADS1115, 0x48 | 4 |
| Encoder | AS5600, 0x36 | 1 |
| Switches | PCF8574, 0x20 | 8 |
| Buttons | PCF8574, 0x21 | 8 |

## Libraries

| Library | Purpose |
|---|---|
| `odh-protocol` | packets, checksum, vehicle functions and presets |
| `odh-channel` | choice of the WiFi channel |
| `odh-radio` | ESP-NOW link, one class per side |
| `odh-telemetry` | battery measurement, telemetry data |
| `odh-config` | compile-time settings (`Config.h`), stored settings (`NvsStore`) |
| `odh-web` | web server and JSON helpers |
| `odh-shell` | serial console |

## Transmitter

`TransmitterApp` owns all parts and starts these tasks:

| Task | Core | Priority | Rate | Work |
|---|---|---|---|---|
| control | 1 | 3 | 50 Hz | read inputs, build and send the control packet |
| display | 0 | 1 | 4 Hz | screens, touch, connecting, telemetry timeout |
| shell | 0 | 1 | 20 Hz | console |
| webconfig | 0 | 1 | - | placeholder; the web server runs on its own task |

The **input map** links a physical input (slot and input number) to a vehicle
function and holds its trim. There is one map per vehicle model, stored in
flash. An input that is missing or not assigned sends 1500 µs.

The headless simulation has no display task; its shell task handles the
telemetry timeout.

## Receiver

`ReceiverApp` starts these tasks:

| Task | Core | Priority | Rate | Work |
|---|---|---|---|---|
| output | 1 | 3 | 50 Hz | failsafe check |
| telemetry | 0 | 1 | 10 Hz | telemetry while connected; presence and channel search otherwise |
| shell | 0 | 1 | 20 Hz | console |

A control packet goes to the outputs at once, in the radio callback.
`OutputManager` finds the output channel of each function, adds the trim,
limits the value to 1000 to 2000 µs and hands it to an `IOutputDriver`:
`Pca9685Output` on hardware, `LoggingOutput` in the simulation.

## Web API

Both devices serve a web page from flash (LittleFS) and this JSON API:

| Request | Transmitter | Receiver |
|---|---|---|
| `GET /api/status` | link, both batteries, telemetry, modules, vehicles found | link, battery, channel values |
| `GET /api/config` | name, model, battery cells, input maps | name, model, function map |
| `POST /api/config` | change any of them | change any of them |
| `POST /api/config/reset` | delete all stored settings | function map back to the preset of the model |

`failsafe_us` in the receiver's configuration is stored but has no effect.
Failsafe values are set per channel with the console command `failsafe`.

## Build environments

| Environment | Builds |
|---|---|
| `transmitter`, `receiver` | ESP32 firmware |
| `native` | unit tests on the host |
| `sim_tx`, `sim_rx` | simulation, console only |
| `sim_tx_gui` | transmitter simulation with a display window (SDL2) |

The simulation replaces the hardware interfaces with the shims in
`firmware/sim/`, see the
[simulation guide](https://github.com/peterus/OpenDriveHub/blob/main/firmware/sim/README.md).
