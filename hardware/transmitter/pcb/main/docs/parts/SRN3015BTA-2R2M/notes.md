---
mpn: SRN3015BTA-2R2M
manufacturer: Bourns
datasheet: datasheet.pdf (SRN3015BTA series, REV. 06/25)
user_edited: false
---

# SRN3015BTA-2R2M — 2.2 µH ±20 %, semi-shielded SMD power inductor, 3.0 × 3.0 × 1.3 mm

## Summary

Wirewound ferrite drum-core, semi-shielded, AEC-Q200 inductor, 2.2 µH ±20 % at 100 kHz/1 V. Irms (heating, 40 °C rise) = 2.5 A typ; Isat (L drops 30 %) = 2.1 A typ; DCR 60 mΩ typ / 72 mΩ max [D1 p.1]. Rated currents are typical values, not minimum. For a 2.0 A peak switch limit (TPS63000) Isat has only ~5 % margin: marginal, see pitfalls.

## Packages and pinout

### 2-terminal SMD (3.0 × 3.0 × 1.3 mm)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | 1 | passive | Inductor terminal; non-polarised, symmetric [D1 p.1] | n/a — always connected |
| 2 | 2 | passive | Inductor terminal; non-polarised, symmetric [D1 p.1] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature (incl. self-heating) | -55 | 125 | °C | [D1 p.1] |
| Storage, on board | -55 | 125 | °C | [D1 p.1] |
| Storage, tape and reel | -10 | 40 | °C (50–60 % RH) | [D1 p.1] |
| Reflow peak body temperature | | 260 (<30 s within 5 °C, max 3 reflows) | °C | [D1 p.2] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Inductance (100 kHz, 1 V) | 1.76 | 2.2 | 2.64 | µH (±20 %) | [D1 p.1] |
| Q at 1 MHz | 10 | | | | [D1 p.1] |
| SRF | | 96 | | MHz | [D1 p.1] |
| DCR @ 25 °C | | 60 | 72 | mΩ | [D1 p.1] |
| Irms (≈40 °C rise) | | 2.5 | | A | [D1 p.1] |
| Isat (L −30 %) | | 2.1 | | A | [D1 p.1] |
| Inductance at 2.0 A (graph read, approx.) | | ~1.6 | | µH | [D1 p.2] |

## Typical application circuit

Not a circuit component with its own application circuit; used as energy-storage inductor of a switching converter (e.g. between L1 and L2 of a buck-boost). Value 2.2 µH is set by the converter datasheet, not by this part.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| L1 | SRN3015BTA-2R2M | 2.2 µH ±20 % | Isat 2.1 A, Irms 2.5 A, 72 mΩ max | converter inductor | [D1 p.1] |

## Design equations

- Conduction loss: P = Irms² × DCR, with Irms the inductor RMS current and DCR the winding resistance [D1 p.1].
- Example: assumed inductor RMS 1.5 A (estimate, verify in application) → P = 1.5² × 0.072 Ω = 0.16 W worst case.
- Rated current: Isat is where L has dropped 30 %; Irms is where temperature rises 40 °C [D1 p.1].

## Required external components

- None required for the inductor itself.
- Place close to the converter switch pins (L1/L2), short wide traces.
- Input/output capacitors are dictated by the converter datasheet, not this part.

## Layout guidelines

- Recommended land pattern: two pads, each 0.9 mm (along the length) × 3.5 mm, outer-to-outer span 3.5 mm in the other direction, i.e. 3.5 × 3.5 mm overall; pad gap = 3.5 − 2 × 0.9 = 1.7 mm [D1 p.1; read from drawing].
- Terminal width 0.9 ± 0.3 mm, bottom terminals [D1 p.1].
- Semi-shielded: keep sensitive analog/feedback traces away from the top and sides; do not route under the part.
- Temperature rise depends on copper area; verify in the end application [D1 p.1 note 1].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| 2-terminal SMD | 3.0 × 3.0 × 1.3 (+0.1 mm with termination) [D1 p.1] | n/a | none | Device:L | no exact match verified — could not check the KiCad library (no access); closest likely a generic 3.0 mm-class pad set, e.g. Inductor_SMD:L_Taiyo-Yuden_NR-30xx; verify pad size 0.9 × 3.5 mm, span 3.5 mm. Otherwise create custom footprint from the land pattern above |

Tape: 8 mm, 2000 pcs per 7" reel [D1 p.4].

## Errata and pitfalls

- Isat 2.1 A is typical, not min, and only 5 % above the 2.0 A converter current limit; at the limit L ≈ 1.6 µH (−30 %), which increases ripple/peak current. Acceptable for short peaks at ≈0.6 A load, but there is little margin over tolerance/temperature (assumption).
- 2.5 A is Irms (heating current), NOT saturation current [D1 p.1].
- Part is AEC-Q200 "TA" suffix = automotive grade; do not confuse with SRN3015TA (Isat/Irms differ, 1.7 A class).
- Alternatives at Mouser (specs from Mouser descriptions only, datasheets not read — verify Isat): Bourns SRN3012BTA-2R2M (3×3×1 mm, "2.9 A", 652-SRN3012BTA-2R2M), Bourns SRP3012TA-2R2M (2.7 A, 652-SRP3012TA-2R2M), Murata LQH3NPZ2R2MMEL (81-LQH3NPZ2R2MMEL), Coilcraft XFL3012-222MEC (1.9 A, no stock until 2027, not better).

## Sourcing (Mouser, as of 2026-11-14)

- SRN3015BTA-2R2M: Active, no replacement suggested. Mouser 652-SRN3015BTA-2R2M. Datasheet https://www.mouser.com/catalog/specsheets/Bourns_08042023_SRN3015BTA_datasheet.pdf. Stock 13671, lead time 84 days, MOQ 1, multiple 1. Price (EUR): 1 → 0.355; 10 → 0.289; 100 → 0.238; 250 → 0.237; 500 → 0.215; 1000 → 0.195; 2000 → 0.155; 4000 → 0.152.

## Sources

- [D1] Bourns SRN3015BTA series datasheet, REV. 06/25, https://www.bourns.com/docs/Product-Datasheets/SRN3015BTA.pdf, accessed 2026-11-14
- Mouser catalogue data via mouser_part, 2026-11-14
