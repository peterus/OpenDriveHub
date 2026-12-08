---
mpn: USBLC6-2SC6
manufacturer: Slkor (SLKOR Micro); function-compatible with the ST USBLC6-2SC6 but electrical values below are Slkor's
datasheet: datasheet.pdf (Slkor USBLC6-2SC6, Rev.1, 21 November 2018)
user_edited: false
---

# USBLC6-2SC6 — 2-line low-capacitance ESD protection array (USB 2.0, SOT-23-6)

## Summary

Monolithic 2-channel TLP/ESD diode array (steering diodes plus a central TVS between VBUS and GND) for USB 2.0, Ethernet and video lines [D1 p.1]. Working voltage 5.0 V, I/O-to-GND capacitance 0.8 pF typ / 1.0 pF max, ESD ±30 kV air and contact (IEC 61000-4-2) [D1 p.1-2]. These notes cover the Slkor SOT23-6L variant, marking UL26, 3000 pcs/reel [D1 p.1]. The datasheet is a short one: it has no application circuit, no layout section and no land pattern, so those parts below are marked as assumptions. Use case: USB 2.0 Full-Speed D+/D- of an ESP32-S3, VBUS on pin 5.

## Packages and pinout

### SOT-23-6 (6 pins, 2.9 × 1.6 mm body)

Pin order from the top-view drawing and graphic symbol [D1 p.2]: pins 1-2-3 along the bottom row (left to right), pins 6-5-4 along the top row. Pin 1 is at the dot. Pins 1 and 6 are the same channel (internally connected), pins 3 and 4 are the same channel.

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | I/O1 | I/O | Protected line 1, internally tied to pin 6 [D1 p.2] | Leave open (or use only pin 6) |
| 2 | GND | ground | Ground / anode of the diode array [D1 p.2] | n/a — always connected |
| 3 | I/O2 | I/O | Protected line 2, internally tied to pin 4 [D1 p.2] | Leave open (or use only pin 4) |
| 4 | I/O2 | I/O | Protected line 2, same net as pin 3 [D1 p.2] | Leave open (or use only pin 3) |
| 5 | VBUS | power | Supply-rail clamp (cathode of the central TVS) [D1 p.2]. Working voltage 5.0 V. | Must be connected to the 5 V rail (VBUS); without it the clamp to the rail does not work. Not specified for floating [D1]. |
| 6 | I/O1 | I/O | Protected line 1, same net as pin 1 [D1 p.2] | Leave open (or use only pin 1) |

KiCad symbol Power_Protection:USBLC6-2SC6 (1 I/O1, 2 GND, 3 I/O2, 4 I/O2, 5 VBUS, 6 I/O1): matches the datasheet pin table above — no differences found.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Peak pulse power (8/20 µs) | | 78 | W | [D1 p.2] |
| Peak pulse current (8/20 µs) | | 6 | A | [D1 p.2] |
| ESD IEC 61000-4-2, air discharge | | ±30 | kV | [D1 p.2] |
| ESD IEC 61000-4-2, contact discharge | | ±30 | kV | [D1 p.2] |
| Lead temperature, soldering 10 s | | 260 | °C | [D1 p.2] |
| Storage temperature | -55 | 150 | °C | [D1 p.2] |
| Operating temperature | -40 | 125 | °C | [D1 p.2] |

Note: the datasheet gives a ± sign only in the feature list; the table lists "30 kV". Maximum pin voltages are not specified [D1].

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Reverse working voltage VRWM | | | 5.0 | V | [D1 p.2] |
| Breakdown voltage VBR (IT = 1 mA) | 6.5 | | 9.0 | V | [D1 p.2] |
| Leakage IR (VRWM = 5 V) | | | 100 | nA | [D1 p.2] |
| Clamping voltage I/O-GND (IPP = 6 A, 8/20 µs) | | 11.0 | 13.0 | V | [D1 p.2] |
| Clamping voltage VDD-GND (IPP = 8 A, 8/20 µs) | | 11.0 | 13.0 | V | [D1 p.2] |
| Capacitance I/O to I/O (VR = 0 V, 1 MHz) | | 0.4 | 0.5 | pF | [D1 p.2] |
| Capacitance I/O to GND (VR = 0 V, 1 MHz) | | 0.8 | 1.0 | pF | [D1 p.2] |
| Response time | | < 1 | | ns | [D1 p.1] |

## Typical application circuit

The datasheet gives no application circuit (only "USB2.0 power and data lines protection" [D1 p.1]). Assumption (standard use, matches the pin function): connect the device in-line between the USB connector and the ESP32-S3:
- Pin 2 (GND) to the ground plane (connector shield/GND).
- Pin 5 (VBUS) to the connector VBUS net, as requested.
- D+ from the connector to pin 1 and/or 6 (one net, e.g. pin 6 on the connector side, pin 1 pass-through trace on the MCU side, or simply both pads on the same track).
- D- from the connector to pin 3 and/or 4 likewise.
- Place the device directly at the USB connector, before any series resistors/MCU. ESP32-S3 GPIO19 = D-, GPIO20 = D+ (assumption from ESP32-S3 knowledge, not in D1).

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| U_ESD | USBLC6-2SC6 | — | SOT-23-6 | ESD protection of D+/D- and VBUS | [D1 p.1-2] |
| C_VBUS (optional) | capacitor X7R | 4.7 µF | 10 V, 0805 | VBUS bulk decoupling (assumption, not in D1) | assumption |

## Design equations

- Added line capacitance per data line to GND: 0.8 pF typ, 1.0 pF max [D1 p.2]; between D+ and D-: 0.4 pF typ, 0.5 pF max [D1 p.2].
- Total added capacitance per line: C_line = Cj(I/O-GND) [D1 p.2].
- Example: C_line = 1.0 pF max per line (D+ and D- each) [D1 p.2]; negligible for 12 Mb/s Full-Speed USB (assumption, USB spec not in D1). Chosen: no extra components.

## Required external components

- No external components required by D1.
- Series resistors / common-mode choke: not specified [D1]. ESP32-S3 USB D+/D- typically need none (assumption).
- VBUS decoupling near pin 5: assumption (optional).

## Layout guidelines

The datasheet has no layout section [D1 p.3 contains only package outline]. Assumptions (general ESD practice):
- Place the part as close as possible to the USB connector; route D+/D- through the pads (stub-free) rather than branching off a stub.
- Short, wide connection of pin 2 to the solid GND plane with at least one via right at the pad.
- Keep D+/D- as a 90 Ω differential pair, equal length, with the clamp pads on the track.
- Keep pin 5 trace short to VBUS.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SOT23-6L | 2.81–3.03 (D) × 1.50–1.70 (E), height 1.05–1.15 (A), overall width E1 2.65–2.95 [D1 p.3] | 0.95 typ (B1) [D1 p.3] | none | Power_Protection:USBLC6-2SC6 | Package_TO_SOT_SMD:SOT-23-6 |

Lead width/length: L2 0.30–0.60 mm, lead thickness C 0.10–0.20 mm [D1 p.3]. The datasheet gives no land pattern; the standard KiCad SOT-23-6 (0.95 mm pitch, 6 pads) matches pad count and pitch; I did not compare dimensions with the library file. Pin 1 is at the dot [D1 p.2].

## Errata and pitfalls

- The linked PDF is by Slkor (not ST). Values (e.g. clamp 11 V typ at 6 A) are Slkor's; ST's original device has different specs. If the BOM uses the ST part, check ST's datasheet.
- The datasheet shows ±30 kV ESD, which is unusually high for this device class; treat as manufacturer claim, not verified.
- Pins 1/6 and 3/4 are shorted internally: do not connect different nets to them.
- Do not use for VBUS > 5.0 V (VRWM).
- Not verified: pin-1 marking orientation on the package, land pattern, surge ratings beyond 8/20 µs.

## Sources

- [D1] Slkor USBLC6-2SC6 datasheet, Rev.1 (21 November 2018), https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7833/USBLC6-2SC6%20SOT-23-6L.PDF, accessed 2026-11-04
