---
mpn: SRP7028A-4R7M
manufacturer: Bourns
datasheet: datasheet.pdf (SRP7028A series, REV. 06/24)
user_edited: false
---

# SRP7028A-4R7M — 4.7 µH ±20 %, shielded power inductor, 7.3 × 6.6 × 2.8 mm

## Summary

Shielded lead-frame power inductor with carbonyl powder core, AEC-Q200. 4.7 µH ±20 % at 100 kHz/1 V, Isat 10 A (L drops 20 %), Irms 5.5 A (40 °C rise), DCR 37 mΩ typ / 40 mΩ max [D1 p.1]. Notes cover the 4R7M value for a 3.3 V / 1 A, 500 kHz buck (VIN 4.4–8.4 V). It is a 2-terminal, non-polarised part. It is large (7.3 × 6.6 mm) for a 1 A converter but has big current margin.

## Packages and pinout

### Lead-frame SMD (2 terminals, 7.3 × 6.6 × 2.8 mm)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | 1 | passive | Inductor terminal (not polarised; symmetrical) [D1 p.1] | n/a — always connected |
| 2 | 2 | passive | Inductor terminal (not polarised) [D1 p.1] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature (incl. self-heating) | -55 | 150 | °C | [D1 p.1] |
| Storage temperature | -55 | 150 | °C | [D1 p.1] |
| Reflow peak | | 260 (10 s max, 3 reflows max) | °C | [D1 p.3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Inductance (100 kHz, 1 V, 25 °C) | 3.76 | 4.7 | 5.64 | µH | [D1 p.1] (±20 %) |
| DC current for 20 % L drop (Isat) | | | 10 | A | [D1 p.1] |
| Rated current Irms (40 °C rise) | | | 5.5 | A | [D1 p.1] |
| DCR | | 37 | 40 | mΩ | [D1 p.1] |
| SRF | | 21 | | MHz | [D1 p.1] |
| Q min @100 kHz | 20 | | | – | [D1 p.1] |

## Typical application circuit

Series inductor between the buck switch node (SW) and the output capacitor/VOUT. Operating point: VIN max 8.4 V, VOUT 3.3 V, IOUT 1 A, fsw 500 kHz.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| L201 | SRP7028A-4R7M | 4.7 µH ±20 % | Isat 10 A, Irms 5.5 A, 40 mΩ max | buck output inductor | [D1 p.1] |

## Design equations

- Ripple: ΔIL = VOUT·(1 − VOUT/VIN) / (L·fsw); peak = IOUT + ΔIL/2.
- Example: VIN 8.4 V, L 4.7 µH (use 3.76 µH worst case → 1.07 A), fsw 500 kHz: ΔIL = 3.3·(1−0.393)/(4.7e-6·5e5) = 0.85 A p-p; peak 1.43 A (1.54 A at 3.76 µH) ≪ Isat 10 A. (calculation, not from datasheet)
- Conduction loss: P = Irms²·DCR = (1.02 A)²·0.040 Ω ≈ 42 mW. (calculation)
- Isat 10 A and Irms 5.5 A exceed the requested ≥ 5.8 A Isat only for Isat (10 > 5.8 OK); Irms is not a limit here.

## Required external components

- No external components needed for the inductor itself (no decoupling, pull-ups or protection).
- Isat definition: inductance drops 20 % [D1 p.1]. L-vs-I chart for 4R7M: ~4.8 µH at 0 A, ~3.9 µH at 10 A [D1 p.3].
- Output capacitor and input decoupling belong to the buck converter notes, not to this part.

## Layout guidelines

- Shielded construction; keep SW node copper small, place inductor adjacent to the IC SW pin. (general practice; datasheet gives no layout text)
- Recommended land pattern [D1 p.1]: two pads each 2.5 mm (along length) × 3.5 mm, overall outer span 8.4 mm, pad pitch (centre-centre) 5.9 mm, gap between pads 3.4 mm.
- Datasheet temperature rise depends on PCB copper; verify in application [D1 p.1].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| SRP7028A | 7.3 ±0.3 × 6.6 ±0.3 × 2.8 ±0.2 max height (terminal width 3.0 ±0.3, terminal length 1.8 ±0.3, 6.7 ±0.3 between terminal outer features) [D1 p.1] | 5.9 (pad centres) | none | Device:L | Inductor_SMD:L_Bourns_SRP7028A_7.3x6.6mm |

KiCad footprint (read from KiCad repo, D2): pads at x = ±2.725 mm, each 2.95 × 3.5 mm, courtyard 8.9 × 7.1 mm. Outer span 8.4 mm and height 3.5 mm match D1; but pad width is 2.95 mm vs 2.5 mm in D1, so the gap between pads is 2.5 mm vs 3.4 mm in D1 (pads extend 0.45 mm... inward by 0.9 mm total). Usable, slightly more solder fillet area toward body; the body terminals are on the bottom/ends so no short risk was identified, but not verified.

## Errata and pitfalls

- Isat is the 20 % inductance-drop point, not a thermal limit; Irms is the 40 °C-rise limit [D1 p.1].
- ±20 % tolerance: use 3.76 µH for worst-case ripple.
- Height 2.8 mm max; MSL 1; 1000 pcs/13" reel [D1 p.1, p.4].
- Footprint/land-pattern discrepancy described above.

## Sources

- [D1] Bourns SRP7028A series datasheet, REV. 06/24, https://www.bourns.com/docs/Product-Datasheets/SRP7028A.pdf, accessed 2026-11-04
- [D2] KiCad footprint L_Bourns_SRP7028A_7.3x6.6mm.kicad_mod, https://gitlab.com/kicad/libraries/kicad-footprints, accessed 2026-11-04
