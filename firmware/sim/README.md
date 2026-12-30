# Simulation

OpenDriveHub includes three simulation environments that build the full
firmware as **Linux executables**.  No ESP32 hardware is required.

---

## Quick Start

### Prerequisites

```bash
# SDL2 is needed only for the sim_tx_gui environment (display window)
sudo apt install pkg-config libsdl2-dev
```

### Running

```bash
cd firmware

# Receiver simulation (terminal-only, no display)
pio run -e sim_rx -t exec

# Transmitter simulation (headless terminal, no display)
pio run -e sim_tx -t exec

# Transmitter simulation with SDL2 GUI (opens a window)
pio run -e sim_tx_gui -t exec
```

Open both in separate terminals to simulate a complete TX → RX link.

---

## What Is Simulated

The sim layer replaces every hardware-specific API with a software shim.
Source files live in `firmware/sim/`.

| Real Hardware | Shim Header | Shim Source | Approach |
|---------------|-------------|-------------|----------|
| ESP-NOW radio | `esp_now.h` | `sim_espnow.cpp` | UDP multicast on localhost, one group per WiFi channel |
| FreeRTOS | `freertos/FreeRTOS.h`, `task.h`, `semphr.h` | `sim_freertos.cpp` | pthreads, BSD timers |
| I²C (Wire) | `Wire.h` | `sim_wire.cpp` | In-memory virtual bus |
| ADS1115 | `Adafruit_ADS1X15.h` | (header-only stub) | Returns constant mid-value |
| PCF8574 | `Adafruit_PCF8574.h` | (header-only stub) | Returns 0xFF (all high) |
| Preferences (NVS) | `Preferences.h` | `sim_preferences.cpp` | In-memory key-value map |
| ILI9341 + LVGL | `TFT_eSPI.h` | (linked SDL2) | SDL2 window (sim_tx_gui only) |
| WiFi AP | `WiFi.h` | `sim_wifi.cpp` | No-op (AP name printed) |
| ESPAsyncWebServer | `ESPAsyncWebServer.h` | `sim_async_webserver.cpp` | Localhost HTTP |
| LittleFS | `LittleFS.h` | (header-only stub) | Web files come from `firmware/data/` |
| Arduino core | `Arduino.h` | `sim_arduino.cpp` | `millis()`, `delay()`, `Serial` |
| Keyboard input | `sim_keyboard.h` | `sim_keyboard.cpp` | SDL2 key events (sim_tx_gui) |

---

## Connecting

1. Start the receiver and the transmitter. Both search for a channel; the
   receiver then broadcasts its presence.
2. In `sim_tx`, type `bind list` and `bind connect 0`. In `sim_tx_gui`, click
   the vehicle in the window.
3. Control packets now flow to the receiver and telemetry comes back.
   `status` shows the link on both sides.

All console commands: `help`. `exit` ends the simulation.

---

## Keyboard (sim_tx_gui)

| Key | Action |
|-----|--------|
| `1` – `8` | Select the active channel |
| `↑` / `↓` | Change its value by 10 µs |
| `Page Up` / `Page Down` | Change its value by 100 µs |
| `Home` | Center the active channel (1500 µs) |
| `Space` | Center all channels |

---

## Web interface

| Environment | URL |
|-------------|-----|
| sim_tx, sim_tx_gui | http://localhost:8080 |
| sim_rx | http://localhost:8081 |

Start the simulation from `firmware/`, otherwise the web pages are not found.

---

## Limits

- Stored settings are lost on exit.
- The input modules do not exist: potentiometers read mid-scale and digital
  inputs read high.
- The radio only works on one machine.
- There is no WiFi access point; the web server listens on localhost.
