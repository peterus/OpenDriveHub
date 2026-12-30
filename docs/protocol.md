# Radio protocol

Transmitter and receiver talk over ESP-NOW. Packets, enums and constants are
defined in `firmware/lib/odh-protocol/Protocol.h`, channels and timing of the
channel search in `firmware/lib/odh-channel/Channel.h`. This is protocol
version 1.

## Packets

All numbers are little-endian. Every packet starts with the same four bytes
and ends with a checksum, the XOR of all bytes before it.

| Offset | Size | Field |
|---|---|---|
| 0 | 2 | magic, `0x4F 0x44` ("OD") |
| 2 | 1 | protocol version, 1 |
| 3 | 1 | packet type |

A receiver of a packet drops it if the magic or the checksum is wrong. The
version is not checked yet.

| Type | Packet | Direction | Size | Sent |
|---|---|---|---|---|
| `0x01` | Control | TX to RX | 73 | 50 Hz while connected |
| `0x02` | Telemetry | RX to TX | 30 | 10 Hz while connected |
| `0x10` | Bind | TX to RX, and the reply | 11 | once per connection |
| `0x40` | Disconnect | TX to RX | 11 | once |
| `0x50` | Discovery request | broadcast | 12 | while searching for a channel |
| `0x51` | Discovery response | TX, broadcast | 13 | as answer to a request |
| `0x52` | Receiver presence | RX, broadcast | 28 | every 500 ms while not connected |
| `0x53` | Channel migration | TX, broadcast | 12 | before the transmitter changes channel |

### Control

| Offset | Size | Field |
|---|---|---|
| 4 | 2 | sequence number |
| 6 | 1 | number of functions in use, up to 16 |
| 7 | 64 | 16 function values of 4 bytes |
| 71 | 1 | flags; bit 0: no telemetry for more than 500 ms |
| 72 | 1 | checksum |

A function value is the function (1 byte), the pulse width in µs, 1000 to 2000
(2 bytes), and the trim, -100 to 100 (1 byte, signed). It names what the
vehicle should do, not an output channel. The receiver knows which channel
belongs to which function.

### Telemetry

| Offset | Size | Field |
|---|---|---|
| 4 | 2 | sequence number |
| 6 | 2 | battery voltage in mV |
| 8 | 1 | signal strength of the last control packet in dBm, signed |
| 9 | 1 | link state |
| 10 | 1 | vehicle model |
| 11 | 1 | model flags, not used |
| 12 | 1 | number of sensor values, up to 8; the receiver sends 0 today |
| 13 | 16 | 8 sensor values of 2 bytes |
| 29 | 1 | checksum |

### Bind and disconnect

| Offset | Size | Field |
|---|---|---|
| 4 | 6 | MAC address of the sender |
| 10 | 1 | checksum |

### Discovery, presence and migration

After the four common bytes and the sender's MAC address (offset 4, 6 bytes):

| Packet | Fields from offset 10 |
|---|---|
| Discovery request | role: 1 transmitter, 2 receiver; checksum |
| Discovery response | channel; number of known receivers; checksum |
| Receiver presence | vehicle model; name, 16 bytes, zero-terminated; checksum |
| Channel migration | new channel; checksum |

## Channels

Only the WiFi channels 1, 6 and 11 are used. All transmitters within reach
share one channel.

**Transmitter, at start:**

1. Ask on the last used channel. If another transmitter answers, stay there.
2. Otherwise ask on all three channels and join a transmitter that answers.
3. If none answers, wait a random 200 to 700 ms, ask once more and then use
   the last channel (1 the first time).

An active transmitter answers every discovery request. The console command
`rescan` repeats the search; if the transmitter then moves, it announces it
with a channel migration packet and receivers follow.

**Receiver, while not connected:** it asks on the last channel, then on all
three, and stays where a transmitter answers. If it hears no transmitter for
3 s, it searches again.

## Connection

```
Receiver                                    Transmitter
   |--- Discovery request (broadcast) --------->|
   |<-- Discovery response ---------------------|
   |--- Receiver presence, every 500 ms ------->|
   |                                            |  operator picks the vehicle
   |<-- Bind -----------------------------------|
   |--- Bind (reply) -------------------------->|
   |<-- Control, 50 Hz -------------------------|
   |--- Telemetry, 10 Hz ---------------------->|
   |<-- Disconnect -----------------------------|
   |--- Receiver presence, every 500 ms ------->|
```

The transmitter lists up to 8 vehicles and drops one that it has not heard for
5 s. The link is neither encrypted nor authenticated.

## Loss of the link

| Time without a control packet | Receiver |
|---|---|
| 500 ms | sets all channels to their failsafe values (default 1500 µs) and reports the state `Failsafe` |
| 3 s | ends the connection and sends presence packets again |

The transmitter ends the connection after 3 s without telemetry. The operator
then has to pick the vehicle again.

## Values

**Vehicle models and their preset channels**

| Value | Model | Functions on channel 0, 1, 2, ... |
|---|---|---|
| 0 | Generic | Drive, Steering, Aux1, Aux2, Aux3, Aux4 |
| 1 | Dump truck | Drive, Steering, DumpBed |
| 2 | Excavator | TrackL, TrackR, BoomUD, BoomLR, Bucket, Swing |
| 3 | Tractor | Drive, Steering, Pto, Hitch |
| 4 | Crane | Drive, Steering, BoomUD, Winch, Swing |

**Functions**

| Value | Function | Value | Function |
|---|---|---|---|
| 0 | Drive | 8 | Bucket |
| 1 | Steering | 9 | Swing |
| 2 | Aux1 | 10 | DumpBed |
| 3 | Aux2 | 11 | Pto |
| 4 | Aux3 | 12 | Hitch |
| 5 | Aux4 | 13 | Winch |
| 6 | BoomUD | 14 | TrackL |
| 7 | BoomLR | 15 | TrackR |

`0xFF` means no function.

**Link states:** 0 disconnected, 1 binding, 2 connected, 3 failsafe,
4 scanning.
