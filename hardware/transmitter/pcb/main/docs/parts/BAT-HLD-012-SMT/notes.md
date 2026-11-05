---
mpn: BAT-HLD-012-SMT
manufacturer: TE Connectivity (Linx)
datasheet: not stored (download failed: te.com 403, mouser.com PDF failed) 
user_edited: false
---

# BAT-HLD-012-SMT — SMT holder for 12 mm coin cells (listed for CR1216 / CR1225)

## Summary

TE/Linx SMT retainer for one 12.0 mm coin cell, height above board 0.140" (3.55 mm), -30 to 70 °C [D2]. Distributors list compatible cells as CR1216 and CR1225 only [D2][D3]; CR1220 is not listed. The KiCad footprint description claims CR1216/1220/1225 [D4]. CR1220 has the same 12.5 mm diameter as CR1216/1225 (2.0 mm thick, between the two), so it very likely fits, but this is NOT verified in the TE datasheet (could not be read). Variant -TR is tape and reel. Digi-Key had 1,739 pcs in stock (2026-11-04) [D2]; Mouser availability not verified.

## Packages and pinout

### SMT retainer (KiCad footprint pads, from [D4])

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | Pad 1 (two rectangular pads, 2.5 × 5.1 mm at x = ±7.6 mm, same net) | power | Per the KiCad footprint pad 1 is the side tabs. Polarity of the side tabs vs. the centre pad is NOT verified in a TE document. Typical for this type: side tabs = "+" (cell top clip), centre = "-" (cell bottom). | n/a — always connected |
| 2 | Pad 2 (circle Ø10.2 mm at 0,0, no paste) | power | Centre contact. See polarity caveat above. | n/a — always connected |

### Keystone 500 (THT, for comparison, 2 pins)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | Pad 1 | power | Square 2.54 × 2.54 mm, drill 1.016 mm at (0,0) [D5]. Polarity not verified | n/a — always connected |
| 2 | Pad 2 | power | Round 2.54 mm, drill 1.016 mm at x = 9.9822 mm [D5]. Polarity not verified | n/a — always connected |

No datasheet page references available (datasheet D1 not obtained; "[D1 p.n]" not verifiable).

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature | -30 | 70 | °C | [D2] |
| Reflow profile | not specified (datasheet not read) | | | |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Cell diameter | | 12.0 (listed "12.0 mm") | | mm | [D2] |
| Height above board | | 3.55 | | mm | [D2] |

## Typical application circuit

Series connection of cell to backup supply (e.g. RTC VBAT) through a Schottky diode and/or 1 kΩ resistor; not from a datasheet. Holder has no electrical function beyond contacts. assumption: wire pad 1 to "+" only after verifying polarity against the TE drawing.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| BT1 | BAT-HLD-012-SMT | — | — | CR1216/1225 (CR1220 unverified) holder | [D2] |

## Design equations

- Backup-path series resistor: R = (VBAT − VRTC_min) / I; not from a datasheet [D1 p.n/a].
- Example: 3 V cell, 1 µA RTC drain, 0.1 V allowed drop → R ≤ 100 kΩ; typical choice 1 kΩ (E24).

## Required external components

- Series protection: 1 kΩ 0603 resistor in the "+" line (assumption).
- Reverse-polarity protection: Schottky diode, e.g. BAT54, if the cell feeds a shared rail (assumption).
- Decoupling at the RTC VBAT pin: 100 nF X7R 16 V 0402 (assumption).
- Verify polarity before first power-up.

## Layout guidelines

- Use the manufacturer's land pattern; the KiCad one has paste only on the two side pads [D4]. TE drawing (Mouser ENG_CD_C_BAT_HLD_012_SMT_pp_A) not read; not verified.
- Place the holder at a board edge or with ≥ 1 mm clearance to tall parts so the cell can be replaced (assumption).
- Keep ground-plane pours off the pad 1 side tabs unless they are the "-" net (assumption).
- Keep traces off the keep-out under the cell on the top layer except for pad 2 connection (the cell sits above the Ø10.2 mm centre pad).

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SMT 12 mm retainer | ~15.2 span between pads (±7.6 mm) | n/a | n/a | Device:Battery_Cell | Battery:BatteryHolder_LINX_BAT-HLD-012-SMT |

## Errata and pitfalls

- TE/Linx list CR1216/CR1225, not CR1220: mismatch with the KiCad description [D2][D4]. Confirm in the TE drawing before ordering.
- Keystone 500 is a different (THT) part; its pad spacing 9.98 mm is not compatible with the Linx footprint.
- Alternative SMT holders listed for CR1220 explicitly: Keystone 2894 (SMT locking, CR1220) and Keystone 1056 (compact SMD), MYOUNG MY-1220-03 family [D6]. Mouser stock and KiCad footprint match for these NOT verified.

## Sources

- [D1] TE datasheet (not obtained): https://www.te.com/commerce/DocumentDelivery/DDEController?Action=srchrtrv&DocNm=BAT-HLD-012-SMT-TR&DocType=Data%20Sheet&DocLang=English&DocFormat=pdf&PartCntxt=BAT-HLD-012-SMT-TR
- [D2] Digi-Key listing, https://www.digikey.com/en/products/detail/te-connectivity-linx/BAT-HLD-012-SMT-TR/5361776, accessed 2026-11-04
- [D3] Farnell, https://ie.farnell.com/te-connectivity/bat-hld-012-smt-tr/battery-holder-cr1216-1225-smd/dp/4203658, accessed 2026-11-04 (search snippet)
- [D4] KiCad footprint BatteryHolder_LINX_BAT-HLD-012-SMT, https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Battery.pretty/BatteryHolder_LINX_BAT-HLD-012-SMT.kicad_mod, accessed 2026-11-04
- [D5] KiCad footprint BatteryHolder_Keystone_500, https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Battery.pretty/BatteryHolder_Keystone_500.kicad_mod, accessed 2026-11-04
- [D6] Search results (LCSC/Future/Globalspec) for Keystone 2894/1056, MY-1220, accessed 2026-11-04
