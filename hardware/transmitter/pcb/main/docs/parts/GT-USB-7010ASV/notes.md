---
mpn: GT-USB-7010ASV
manufacturer: G-Switch
datasheet: not downloaded (manufacturer PDF returned 403 from LCSC/JLCPCB)
user_edited: false
---

# GT-USB-7010ASV — USB Type-C receptacle, 16-pin, USB 2.0, SMT right-angle

## Summary

Black USB Type-C female receptacle, 16 contacts (USB 2.0 only, no SSTX/SSRX), SMT right-angle, 24 V / 3 A, -40…+85 °C, 10 000 mating cycles, length 7.35 mm, centre height 1.68 mm [D1]. The datasheet PDF could NOT be downloaded; mechanical drawing, land pattern and pad numbering of this exact part are therefore NOT verified. Pin functions below follow the standard USB Type-C 16P USB2.0 receptacle pinout [D2] (general knowledge, not from G-Switch drawing). Verify the mechanical drawing before ordering PCBs.

## Packages and pinout

### USB-C 16P SMT right-angle (16 contacts + shield tabs)

Pad numbering of the KiCad symbol USB_C_Receptacle_USB2.0_16P: A1B12/B1A12 = GND, A4B9/B4A9 = VBUS (assumption: standard, [D2]).

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| A1B12, B1A12 | GND | ground | Return, joined internally | n/a — always connected |
| A4B9, B4A9 | VBUS | power | 5 V bus, both pairs joined, 3 A rating [D1] | n/a — always connected |
| A5 | CC1 | I/O | Config channel. Device (sink): 5.1 kΩ to GND [D2] | must be connected (Rd) for a device |
| B5 | CC2 | I/O | As CC1, own 5.1 kΩ to GND (one resistor per pin, never shared) [D2] | must be connected (Rd) |
| A6 | D+ (DP1) | I/O | USB2 data; A6 and B6 joined to one D+ net [D2] | leave open only if data unused |
| A7 | D− (DN1) | I/O | USB2 data; A7 and B7 joined to one D− net [D2] | as above |
| B6 | D+ (DP2) | I/O | Same net as A6 | connect to A6 |
| B7 | D− (DN2) | I/O | Same net as A7 | connect to A7 |
| A8 | SBU1 | I/O | Sideband, unused in USB2 | leave open |
| B8 | SBU2 | I/O | Sideband, unused in USB2 | leave open |
| SHIELD (S1…S4) | Shell | ground | Housing/mounting tabs, mechanical retention | connect to GND (directly or via 1 MΩ ∥ 4.7 nF to GND) |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Rated voltage | | 24 | V | [D1] |
| Rated current per VBUS contact set | | 3 | A | [D1] |
| Operating temperature | -40 | 85 | °C | [D1] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| VBUS | | 5 | 5.5 (assumption: USB spec) | V | [D2] |
| Mating cycles | | 10000 | | cycles | [D1] |

## Typical application circuit

USB 2.0 device port: VBUS → fuse/PTC (optional) → TVS → load. CC1 and CC2 each get 5.1 kΩ 1 % to GND. A6+B6 to D+, A7+B7 to D−, through a USB ESD array (e.g. TI TPD2E2U06, Nexperia PRTR5V0U2X, or Semtech/ST USBLC6-2SC6) placed right at the connector. SBU unconnected. Shield to GND.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| R1, R2 | resistor | 5.1 kΩ ±1 % | 0402, 0.063 W | Rd on CC1 / CC2 | [D2] |
| U1 | ESD array | USBLC6-2SC6 or equivalent, ≤ 3.5 pF/line | VRWM ≥ 5.5 V | D+/D− ESD (IEC 61000-4-2) | assumption |
| D1 | TVS | ≥ 5.5 V standoff, SMF5.0A-class | | VBUS surge | assumption |
| C1 | capacitor X7R | 4.7 nF + 1 MΩ | 2 kV/optional | shell to GND (optional) | assumption |

## Design equations

- None required. Example: CC pull-down Rd = 5.1 kΩ (E24 5.1k) per CC pin [D2].

## Required external components

- Rd 5.1 kΩ on each of CC1/CC2 for a sink/device; without them a Type-C host supplies no VBUS.
- ESD protection on D+/D−, VBUS TVS; keep within a few mm of the connector.

## Layout guidelines

- D+/D− as 90 Ω differential pair, short, matched; stub-free, route ESD array in-line (pads on the trace) [D2].
- Connect A6/B6 and A7/B7 on the same layer close to the pads to keep stubs short.
- Connector overhang over board edge, pad pitch (0.5 mm signal contacts typical), shell tab sizes: not verified — use the datasheet drawing/footprint.
- Wide copper for VBUS (3 A) and GND; stitch shield pads to GND.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| USB-C 16P SMT right-angle | length 7.35 [D1]; width/height not verified | not verified (standard 0.5 mm signal) | none | Connector:USB_C_Receptacle_USB2.0_16P | Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV (named in request; existence/match not verified) |

## Errata and pitfalls

- Datasheet not read: compare KiCad footprint against the G-Switch drawing (overhang, shell pad positions, SMT vs. THT tabs) before layout.
- Name the A6/B6 etc. pads per symbol; do not short CC1 and CC2 together.
- Availability: DigiKey forum says DigiKey does not carry it [D3]; JLCPCB/LCSC part C2988369 [D1]. Mouser listing not verified.

## Sources

- [D1] JLCPCB part page GT-USB-7010ASV (C2988369), https://jlcpcb.com/partdetail/GT-USB-7010ASV/C2988369, accessed 2026-10-22
- [D2] USB Type-C Cable and Connector Specification (general knowledge, not fetched)
- [D3] https://forum.digikey.com/t/alternative-for-gt-usb-7010asv-from-g-switch/66542, accessed 2026-10-22
