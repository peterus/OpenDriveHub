# Getting started

You need [PlatformIO](https://platformio.org/) (command line or VS Code
extension) and Git. Run all commands in `firmware/`.

```bash
git clone https://github.com/peterus/OpenDriveHub.git
cd OpenDriveHub/firmware
```

## Without hardware

```bash
pio run -e sim_rx -t exec        # terminal 1: receiver
pio run -e sim_tx -t exec        # terminal 2: transmitter, console only
pio run -e sim_tx_gui -t exec    # or: transmitter with display window
```

`sim_tx_gui` needs `sudo apt install pkg-config libsdl2-dev`.

Connect from the console of `sim_tx`:

```
bind list
bind connect 0
```

In `sim_tx_gui`, click the vehicle in the window. More in the
[simulation guide](../firmware/sim/README.md).

## With hardware

The firmware runs on two ESP32 development boards (`esp32dev`). The new
transmitter main PCB is not supported yet, see
[Architecture](architecture.md#supported-hardware).

1. Wire the receiver as described in
   [Receiver hardware](../hardware/receiver/README.md). The pins of the
   transmitter are listed in
   [Architecture](architecture.md#supported-hardware).
2. Flash both boards. The second command of each pair uploads the web
   interface.

    ```bash
    pio run -e receiver -t upload
    pio run -e receiver -t uploadfs
    pio run -e transmitter -t upload
    pio run -e transmitter -t uploadfs
    ```

    `uploadfs` needs only be repeated when files in `firmware/data/` change.

3. Watch the start messages with `pio run -e transmitter -t monitor`
   (115200 baud).

### Connect

1. Switch on both devices. The transmitter looks for a free or shared
   channel (1, 6 or 11), the receiver looks for the transmitter.
2. The vehicle appears on the scan screen. Tap it.
3. The screen changes to the control view with channel values and telemetry.
   **Disconnect** goes back to the scan screen.

![Scan screen and control screen](images/transmitter-screens.png)

The picture shows the scan screen and the control screen, taken in the
simulation.

## Configure

Each device opens its own WiFi access point at every start. Connect to it and
open `http://192.168.4.1`.

| Device | SSID | Default SSID | Password |
|---|---|---|---|
| Transmitter | `ODH-<device name>` | `ODH-TX` | `opendrv1` |
| Receiver | `ODH-<vehicle name>` | `ODH-Vehicle` | `odhrecv1` |

Restart the device after changing its name, model or battery settings.

The serial console (115200 baud, also in the simulation) does the same and
more. `help` lists the commands.

| Transmitter | Receiver |
|---|---|
| `status`, `bind`, `disconnect`, `rescan` | `status` |
| `channel`, `trim`, `module`, `input` | `channel`, `mapping`, `failsafe` |
| `config`, `reboot` | `config`, `vehicle`, `reboot` |

Pins, timeouts and other fixed values are in
`firmware/lib/odh-config/Config.h`.

## Test

```bash
pio test -e native                                  # unit tests
cd test/test_console && pytest --target=sim_rx -v   # console tests
```
