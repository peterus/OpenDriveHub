---
mpn: SRN3012BTA-2R2M
manufacturer: Bourns
datasheet: datasheet.pdf (Bourns SRN3012BTA series, REV. 08/23, copy hosted by hestore.hu)
user_edited: false
---

# SRN3012BTA-2R2M — 2.2 µH, 3.0 × 3.0 × 1.0 mm semi-shielded wirewound power inductor (AEC-Q200)

## Summary

Bourns SRN3012BTA series, 2.2 µH ±20 % (100 kHz / 1 V), ferrite drum core, semi-shielded, AEC-Q200. Isat = 2.4 A typ (L drops 30 %), Irms = 2.9 A typ (40 °C rise), DCR 75 mΩ typ / 90 mΩ max [D1 p.2]. Body 3.0 × 3.0 × 1.0 mm. Intended use: TPS63000 buck-boost, VOUT 3.3 V, switch current limit 1.8 A typ / 2.0 A max: Isat 2.4 A typ is only ~20 % above the 2.0 A max limit (Isat is typ, not min; no tolerance given). The Mouser link given in the request (SRN3015BTA) was not used; the SRN3012BTA datasheet is the source. Alternatives are compared in "Errata and pitfalls".

## Packages and pinout

### 1212 / 3030 metric (2 terminals, 3.0 × 3.0 mm)

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | 1 | passive | Inductor terminal, non-polarised [D1 p.2] | n/a — always connected |
| 2 | 2 | passive | Inductor terminal, non-polarised [D1 p.2] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature (incl. self-heating) | -55 | +125 | °C | [D1 p.2] |
| Storage, on board | -55 | +125 | °C | [D1 p.2] |
| Storage, tape and reel | -10 | +40 (50–60 % RH) | °C | [D1 p.2] |
| Reflow | | 260 (peak, <30 s within 5 °C), 3 reflows max | °C | [D1 p.3] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Inductance @100 kHz/1 V | 1.76 | 2.2 | 2.64 | µH (±20 %) | [D1 p.2] |
| DC current for 30 % L drop (Isat) | | 2.4 | | A | [D1 p.2] |
| Irms (40 °C rise) | | 2.9 | | A | [D1 p.2] |
| DCR @25 °C | | 75 | 90 | mΩ | [D1 p.2] |
| SRF | | 95 | | MHz (typ) | [D1 p.2] |
| Q @1 MHz | 10 | | | | [D1 p.2] |

Note: the series table lists the SRF column value 95 for 2R2M; read order in the table is L, Tol, Q min 10, SRF 95, DCR 75/90, Irms 2.9, Isat 2.4 [D1 p.2].

## Typical application circuit

Not an IC. Place as the energy inductor of the TPS63000 buck-boost between L1 and L2 pins (2.2 µH). Isat 2.4 A typ vs current limit 2.0 A max leaves little margin; inductance at 2.0 A is about 1.4–1.5 µH on the L-vs-I curve (read off graph, approximate) [D1 p.3].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| L1 | SRN3012BTA-2R2M | 2.2 µH ±20 % | Isat 2.4 A typ, Irms 2.9 A, DCR 90 mΩ max | buck-boost inductor | [D1 p.2] |

## Design equations

- Conduction loss: P = I² × DCR (I = DC/RMS inductor current, DCR in Ω) [D1 p.2].
- Example: (2.0 A)² × 0.090 Ω = 0.36 W worst case; 0.30 W with 75 mΩ typ; chosen part SRN3012BTA-2R2M.

## Required external components

- None required for the inductor itself.
- Place it directly at the IC L1/L2 pins, short wide traces.
- Choose current limit margin: Isat 2.4 A typ vs 2.0 A max limit.

## Layout guidelines

- Recommended land pattern [D1 p.2]: overall 3.5 mm × 3.5 mm, gap between pads 0.9 mm (label "0.9" at the central gap); derived: two pads each 1.3 mm (along current axis) × 3.5 mm, pad centres at ±1.1 mm. The "0.9" gap interpretation is from the drawing only (not text) — verify visually.
- No thermal pad; use wide copper at both terminals for heat (40 °C rise at 2.9 A) [D1 p.2].
- No paste/mask guidance given in the datasheet: not specified [D1].
- Semi-shielded: keep sensitive analog/feedback traces away from the top of the inductor.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| 3030 metric | 3.0 ± 0.2 × 3.0 ± 0.2 × 1.0 ± 0.2 (+0.1 mm with terminations) [D1 p.2] | n/a | none | Device:L | no exact match — closest: Inductor_SMD:L_Taiyo-Yuden_NR-30xx (pads 0.8 × 2.7 mm at x = ±1.1 mm, courtyard 3.6 × 3.6 mm; pad centres match, but Bourns recommends 1.3 × 3.5 mm pads); custom footprint with 1.3 × 3.5 mm pads at ±1.1 mm recommended |

## Errata and pitfalls

- Isat 2.4 A is typical only; TPS63000 peak current limit max 2.0 A (request) → ~17 % margin. 30 % drop rating; real inductance at peak current 1.5–1.7 µH.
- Alternatives (Mouser as of 2026-11-14, prices EUR @1):
    - Bourns SRN3015C-2R2M (652-SRN3015C-2R2M): Isat 2.1 A, Irms 2.5 A, DCR 60/72 mΩ; 3.0×3.0×1.3; 35120 pcs; €0.32; layout 3.2×2.7 mm total, 1.2 gap [D3 p.1]. Fails Isat ≥ 2.3 A.
    - Bourns SRP3012TA-2R2M (652-SRP3012TA-2R2M): metal-alloy, Isat 3.4 A, Irms 2.7 A, DCR 98/115 mΩ, 3.5×3.2×1.0 mm; 3974 pcs; €0.835 (€0.545 @100); layout total width 4.1 mm, labels 1.9 / 1.45 mm [D2 p.1] (drawing ambiguous). No standard KiCad footprint verified.
    - TDK VLS3012HBX-2R2M-N (810-VLS3012HBX2R2M-N): 3.1 A, 106 mΩ (Mouser description; Isat/Irms split not verified); 38 pcs in stock; €0.426. Low stock.
    - TDK VLS3012CX-2R2M-1: 1.70 A, 74 mΩ — too low. TDK VLS3015CX-2R2M-H: 1.48 A, 60 mΩ — too low.
    - Murata LQH3NPZ2R2MMEL: distributors list Isat 1.8 A, DCR 78 mΩ max (conflicting, datasheet not read) — too low. 5847 pcs, €0.32.
    - Taiyo Yuden NRS3015T2R2MNGH(8/V): 1.7 A, 58 mΩ per Mouser — too low (Isat not verified).
    - Coilcraft LPS3015-222MRC (994-LPS3015-222MRC): DCR 110 mΩ, Isat/Irms not verified; €1.36 @1; 4914 pcs.
    - Bourns SRP3015CT / SRP3012CT-2R2M: not found at Mouser.
- KiCad pad sizes of Inductor_SMD:L_Taiyo-Yuden_NR-30xx read from the GitLab master file (2026-11-14), not verified against local KiCad install.

## Sourcing (Mouser, as of 2026-11-14)

- SRN3012BTA-2R2M — Mouser 652-SRN3012BTA-2R2M, Active, no replacement suggested. Datasheet: https://www.mouser.com/catalog/specsheets/Bourns_08042023_SRN3012BTA_datasheet.pdf. Stock 13712; 15000 on order (2027-01-28); lead time 84 days; MOQ 1, multiple 1. Price breaks (EUR): 1 = 0.258; 10 = 0.209; 100 = 0.172; 1000 = 0.141; 3000 = 0.129; 6000 = 0.117; 9000 = 0.116.

## Sources

- [D1] Bourns SRN3012BTA series datasheet REV. 08/23, copy at https://www.hestore.hu/prod_getfile.php?id=21504 (Mouser URL not downloadable), accessed 2026-11-14
- [D2] Bourns SRP3012TA series datasheet, https://www.bourns.com/docs/product-datasheets/srp3012ta.pdf, accessed 2026-11-14
- [D3] Bourns SRN3015C series datasheet, https://www.bourns.com/docs/product-datasheets/srn3015c.pdf, accessed 2026-11-14
- Mouser API data (2026-11-14); KiCad footprint file https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Inductor_SMD.pretty/L_Taiyo-Yuden_NR-30xx.kicad_mod
