# Rules for working on OpenDriveHub

For people and AI agents alike.

## Project Overview

OpenDriveHub is an open-source RC control platform for functional model
vehicles (dump trucks, excavators, tractors, cranes):

- **Transmitter** – hand-held controller with touch display. New hardware
  (ESP32-S3 main PCB, IO PCB, case) is in `hardware/transmitter/`; the
  firmware still targets ESP32 development boards with plug-in input modules.
- **Receiver** – in the vehicle, drives servos/ESCs via PCA9685.

Where things are documented: [`README.md`](README.md) (overview), [`docs/architecture.md`](docs/architecture.md)
(firmware), [`docs/protocol.md`](docs/protocol.md) (radio), [`hardware/transmitter/README.md`](hardware/transmitter/README.md)
(hardware), [`hardware/transmitter/pcb/main/docs/design/`](hardware/transmitter/pcb/main/docs/design/requirements.md) (main PCB),
[`hardware/transmitter/case-v2/README.md`](hardware/transmitter/case-v2/README.md) (case). Keep each fact in one place
and link to it. Change the document together with the code. Delete what is no
longer used; Git keeps the history.

## Language & Communication

- The developer communicates in **German** – respond in German.
- Code, comments, commit messages, and documentation are written in **English**.

## Repository Layout

```
firmware/        # one PlatformIO project
├── lib/         # shared libraries: protocol, channel, radio, telemetry, config, web, shell
├── src/         # receiver/ and transmitter/ applications
├── data/        # web pages of both devices
├── include/     # lv_conf.h, User_Setup.h (TFT_eSPI pins)
├── sim/         # shims for the Linux simulation
└── test/        # test_native (Unity), test_console (pytest)
hardware/        # transmitter (PCB, case) and receiver
footprints/, symbols/   # KiCad libraries
tools/           # hardware_check (board checks), docs_site (website)
docs/            # general documentation; mkdocs.yml lists all pages of the website
```

## Build Environments

| Environment    | Platform       | Purpose                          | Key Defines                        |
|----------------|----------------|----------------------------------|------------------------------------|
| `receiver`     | `espressif32`  | ESP32 receiver firmware          | `ODH_RECEIVER`                     |
| `transmitter`  | `espressif32`  | ESP32 transmitter firmware       | `ODH_TRANSMITTER`                  |
| `native`       | `native`       | Host unit tests (Unity)          | `NATIVE_TEST`                      |
| `sim_rx`       | `native`       | Receiver simulation (terminal)   | `NATIVE_SIM`, `ODH_RECEIVER`, `SIM_RX`  |
| `sim_tx`       | `native`       | Transmitter simulation (headless terminal) | `NATIVE_SIM`, `ODH_TRANSMITTER`, `SIM_TX`, `ODH_HEADLESS` |
| `sim_tx_gui`   | `native`       | Transmitter simulation (SDL2)    | `NATIVE_SIM`, `ODH_TRANSMITTER`, `SIM_TX` |

### Build Commands

```bash
cd firmware
pio run -e receiver              # Build receiver
pio run -e transmitter           # Build transmitter
pio test -e native               # Run unit tests
pio run -e sim_rx -t exec        # Run receiver simulation
pio run -e sim_tx -t exec        # Run transmitter simulation (headless terminal)
pio run -e sim_tx_gui -t exec    # Run transmitter simulation (SDL2 window)
```

Always run builds from the `firmware/` directory – `platformio.ini` is there.

## C++ Style & Conventions

### Copyright Header (mandatory)

Every source file (`.cpp`, `.h`, `.c`) **must** start with the GPL-3.0 copyright
header. For HTML files, use `<!-- … -->` comment syntax. For Python files, use
`#` comment syntax.

```cpp
/*
 * Copyright (C) 2026 Peter Buchegger
 *
 * This file is part of OpenDriveHub.
 *
 * OpenDriveHub is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * OpenDriveHub is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with OpenDriveHub. If not, see <https://www.gnu.org/licenses/>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */
```

When creating a **new** file, always include this header as the very first thing.
Existing Doxygen `/** … */` file-level documentation follows **after** the
copyright block.

### Language Standard
- ESP32 targets: **`-std=gnu++2a`** (C++20 on GCC 8.4)
- Native/sim targets: **`-std=gnu++20`**

### Namespace
- All shared types under **`namespace odh`**
- Configuration constants: **`odh::config::`**, **`odh::config::rx::`**, **`odh::config::tx::`**
- Never pollute the global namespace (legacy aliases exist in Protocol.h but are deprecated)

### Naming Conventions
- Constants: `kCamelCase` (`kMaxChannels`, `kRadioFailsafeTimeoutMs`)
- Types: `PascalCase` (`ControlPacket`, `FunctionValue`, `IModule`)
- Functions/methods: `camelCase` (`selectSlot()`, `defaultFunctionMap()`)
- Private members: `_camelCase` (`_radio`, `_battery`)
- Enums: `enum class` with `PascalCase` values (`PacketType::Control`, `LinkState::Connected`)
- Interfaces: prefix `I` (`IModule`, `IOutputDriver`)

### Modern C++ Patterns (use these consistently)
- `inline constexpr` for compile-time constants (no `#define`)
- `enum class` for all enumerations (no plain enums)
- `std::optional` for nullable returns (e.g. NVS lookups)
- `std::unique_ptr` for owned polymorphic objects (modules, output drivers)
- `virtual ~Interface() = default` for interface destructors
- `static_assert` for compile-time checks (packet sizes)
- RAII wrappers (e.g. `NvsStore` for `Preferences`)
- `__attribute__((packed))` for wire-format structs

### Formatting (clang-format)
- Style: LLVM base, **4-space indent**, **500-column line limit**
- Braces: Attach (K&R)
- Pointer alignment: right (`uint8_t *ptr`)
- Include order: Arduino/ESP-IDF → third-party libs → project headers
- Consecutive assignments are aligned
- Run: `clang-format -i --style=file <file>` (version **19**)
- CI enforces formatting – always format before committing

### Static Analysis (cppcheck)
- CI runs cppcheck with `--enable=warning,style,performance,portability`
- Suppressed globally: `missingIncludeSystem`, `missingInclude`
- Use `// cppcheck-suppress <id>` for inline suppressions when needed (e.g. `constParameterCallback` for ESP-IDF callbacks)

## Architecture

See `docs/architecture.md` and `docs/protocol.md`. All compile-time settings
are `inline constexpr` in `firmware/lib/odh-config/Config.h`; stored settings
go through `NvsStore`.

## CI / GitHub Actions

| Workflow | What it checks |
|---|---|
| `ci.yml` | firmware and simulation builds, unit and console tests, clang-format, cppcheck, copyright headers |
| `hardware.yml` | every board with a `ci.yaml`: ERC, DRC, BOM, fabrication outputs, circuit simulation |
| `docs.yml` | builds the documentation website, fails on broken links |
| `case.yml` | the transmitter case: layout rules, collisions, parameter ranges, fit of the real PCB |

After ANY code change, verify at minimum:
1. `pio test -e native` – all tests pass
2. `pio run -e receiver` – compiles
3. `pio run -e transmitter` – compiles
4. **clang-format** – all changed files must be formatted before committing
5. **cppcheck** – no new warnings allowed
6. **copyright header** – all new files must have the GPL-3.0 header

### clang-format (mandatory)

CI **rejects** any PR with formatting violations. Always run clang-format **19**
on every touched `.cpp` / `.h` / `.c` file before committing:

```bash
# Format a single file
clang-format -i --style=file firmware/src/receiver/web/ReceiverApi.cpp

# Format all project sources
find firmware/src firmware/lib \
  \( -name '*.cpp' -o -name '*.h' -o -name '*.c' \) \
  ! -path '*/.*' \
  -exec clang-format -i --style=file {} +
```

The `.clang-format` file in the repo root defines the style. Do **not** override
it with `--style=…` other than `--style=file`.

### cppcheck (mandatory)

CI **rejects** any PR that introduces new cppcheck warnings. Run locally:

```bash
cppcheck \
  --error-exitcode=1 \
  --enable=warning,style,performance,portability \
  --suppress=missingIncludeSystem \
  --suppress=missingInclude \
  --suppress=unmatchedSuppression \
  --check-level=exhaustive \
  --inline-suppr \
  -I firmware/src/receiver \
  -I firmware/src/transmitter \
  -I firmware/lib/odh-protocol \
  -I firmware/lib/odh-config \
  -I firmware/lib/odh-radio \
  -I firmware/lib/odh-telemetry \
  -I firmware/lib/odh-web \
  -I firmware/lib/odh-shell \
  -I firmware/lib/odh-channel \
  firmware/src \
  firmware/lib
```

If a warning is a false positive, suppress it inline:
```cpp
// cppcheck-suppress constParameterCallback
void onData(uint8_t *mac, uint8_t *data, int len) { … }
```

## Common Pitfalls

- **Working directory**: Always `cd firmware` before running PlatformIO commands.
- **ESP-NOW 250B limit**: Any new packet struct must have a `static_assert(sizeof(…) <= 250)`.
- **`#ifndef NATIVE_SIM` guards**: Hardware-specific code (WiFi, ESP-NOW, Wire, FreeRTOS tasks) must be guarded for simulation builds.
- **clang-format version**: CI uses clang-format **19**. Different versions may produce different output – always format locally with version 19 before pushing.
- **Callback signatures**: ESP-IDF/Arduino callback types have fixed signatures – don't add `const` to parameters that match a library-defined callback typedef. Use `// cppcheck-suppress constParameterCallback` if needed.
- **Include paths**: Shared library headers are included as `<Protocol.h>`, `<Config.h>`, etc. (not relative paths). Application headers use `"relative/path.h"`.
- **`build_src_filter`**: Receiver builds only `+<receiver/>`, transmitter only `+<transmitter/>`. Shared code goes into `lib/`.
