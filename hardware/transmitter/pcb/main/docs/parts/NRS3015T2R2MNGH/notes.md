---
mpn: NRS3015T2R2MNGH
manufacturer: Taiyo Yuden
datasheet: datasheet.pdf (Spec sheet of successor LSXND3030QKT2R2MNG, previous PN NRS3015T2R2MNGH, dated 2024-02-28; characteristics data 2021-08-04)
user_edited: false
---

# NRS3015T2R2MNGH — 2.2 µH ±20 % wire-wound ferrite power inductor, 3.0 × 3.0 × 1.5 mm (now LSXND3030QKT2R2MNG)

## Summary

Shielded wire-wound ferrite SMD inductor, 2.2 µH ±20 % at 100 kHz, 3.0 × 3.0 mm, 1.5 mm max height. The datasheet in this folder is the Taiyo Yuden spec sheet of the renamed part LSXND3030QKT2R2MNG (previous PN NRS3015T2R2MNGH) [D1 p.1]. Isat is only 1.48 A max / 1.7 A typ (ΔL = 30 %) [D1 p.1], so it is NOT suitable where a 2.0 A peak current limit (e.g. TPS63000, 1.8 A typ / 2.0 A max switch limit, as given in the request, not re-verified here) must stay below saturation. Inductance falls to about 1.3 µH at 1.8 A per the DC-bias curve (read from graph, approximate) [D1 p.2]. It is a two-terminal part, no polarity.

## Packages and pinout

### 3.0 × 3.0 mm, 2-terminal wire-wound

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | Terminal 1 | passive | Inductor end (no polarity; either way round) [D1 p.1] | n/a — always connected |
| 2 | Terminal 2 | passive | Inductor end [D1 p.1] | n/a — always connected |

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| Operating temperature incl. self-heating | -25 | +120 | °C | [D1 p.1] |
| DC current for rated Irms (ΔT = 40 °C) | | 1.5 (max) / 1.8 (typ) | A | [D1 p.1] |
| Saturation current (ΔL = 30 %) | | 1.48 (max) / 1.7 (typ) | A | [D1 p.1] |
| Other absolute maximum ratings (voltage, storage temp) | not specified [D1] | | | |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Inductance (100 kHz) | 1.76 | 2.2 | 2.64 | µH | [D1 p.1] (±20 %) |
| DC resistance | | 58 | 69.6 | mΩ | [D1 p.1] |
| Rated current (max) | | | 1.48 | A | [D1 p.1] |
| Saturation current Isat, ΔL = 30 % | | 1.7 | 1.48 (guaranteed value) | A | [D1 p.1] |
| Temp-rise current Irms, ΔT = 40 °C | | 1.8 | 1.5 | A | [D1 p.1] |
| Self-resonant frequency | 64 | | | MHz | [D1 p.1] |
| Inductance temperature characteristic | | | ±20 | % | [D1 p.1] |

## Typical application circuit

Discrete power inductor; no fixed application circuit. For a buck-boost such as the TPS63000 connect it between L1 and L2. Operating-point notes: the converter's peak inductor current must stay below Isat (1.48 A guaranteed). With a 2.0 A max limit the inductor will saturate (about 30 % L loss) before the limit is reached.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| L1 | NRS3015T2R2MNGH / LSXND3030QKT2R2MNG | 2.2 µH ±20 % | Isat 1.48 A max, Irms 1.5 A max, DCR 69.6 mΩ max | converter inductor | [D1 p.1] |

## Design equations

- Conduction loss: P = Irms² × DCR(max), Irms = RMS inductor current, DCR in Ω [D1 p.1].
- Example: at 1.5 A, P = 1.5² × 0.0696 = 0.157 W.
- Headroom check: Ipeak = Iout_avg + ΔIL/2 must be < Isat.
- Example: for a 2.0 A limit, 2.0 A > 1.48 A (max) and > 1.7 A (typ), so this part is insufficient; choose Isat ≥ 2.3 A (assumption: ≥ 15 % margin over the converter limit).

## Required external components

- No external parts are needed for the inductor itself.
- Place it adjacent to the switching IC's inductor pins (assumption: general practice).
- Keep the loop with the input and output capacitors short; the sheet gives no further rules [D1].

## Layout guidelines

- Land pattern per Taiyo Yuden: two pads 0.8 mm wide × 2.7 mm high, 2.2 mm centre-to-centre [D1 p.1] (reflow only).
- Keep other switching or sensitive nodes out from under the body (assumption: good practice; the sheet gives no keep-out).
- Use wide traces on both pads for heat dissipation; self-heating is 40 °C at 1.8 A typ [D1 p.1].
- Mounting: reflow soldering only [D1 p.1].

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| 3030, 2-terminal | 3.0 ±0.1 × 3.0 ±0.1 × 1.5 max; terminal e = 0.9 ±0.2, f = 1.9 ±0.2 [D1 p.1] | 2.2 pad centres | none | Device:L | Inductor_SMD:L_Taiyo-Yuden_NR-30xx |

KiCad footprint check [D2]: pads at x = ±1.1 mm, 0.8 × 2.7 mm each, courtyard 3.6 × 3.6 mm. This equals the datasheet land pattern (2.2 mm centres, 0.8 × 2.7 mm) → match.

### Comparison with Bourns (Mouser data / secondary sources only; Bourns datasheet not downloaded)

- SRN3015BTA-2R2M: Mouser lists "3x3x1.3 mm, 2.2 µH ±20 %, 2.5 A" [D3]. Isat/DCR/Irms split and the "2.1 A typ" figure in the request could NOT be verified. Mouser datasheet: https://www.mouser.com/catalog/specsheets/Bourns_08042023_SRN3015BTA_datasheet.pdf (not retrievable). Check its land pattern before using the NR-30xx footprint.
- SRN3015TA-2R2M (different series): 0.06 Ω, Irms 1.7 A, Isat 1.7 A (secondary listings, Mouser "1.7 A" [D3]).
- For ≥ 2 A saturation the Bourns BTA (if its Isat ≥ 2.0 A is confirmed in the Bourns datasheet) is better than the Taiyo part (1.48 A max / 1.7 A typ).

## Errata and pitfalls

- NRS3015T2R2MNGH is renamed LSXND3030QKT2R2MNG; Mouser lists it as Active with that replacement [D3].
- Isat 1.48 A is the guaranteed (max) value, whereas 1.7 A is typical; a 2 A converter limit will drive it into saturation.
- A downloaded alternative PDF (Coilank NR3015M120AS) is a different 12 µH part; ignore it.
- Third-party listings give "58 mΩ" as typ, but 69.6 mΩ max is the worst case; use it for loss budgets.

## Sourcing (Mouser, as of 2026-11-14)

- NRS3015T2R2MNGH: lifecycle Active, suggested replacement 963-LSXND3030QKT2R2M; Mouser PN 963-NRS3015T2R2MNGH; stock 2886; lead time 63 days; min order 1 / multiple 1; prices EUR: 1 → 0.195, 10 → 0.162, 100 → 0.133, 1000 → 0.11, 2000 → 0.103, 4000 → 0.099, 10000 → 0.095. No datasheet link given by Mouser.
- LSXND3030QKT2R2MNG (successor): Active; Mouser PN 963-LSXND3030QKT2R2M; stock 12274 (28000 on order, 2027-01-25); lead time 63 days; min 1; EUR: 1 → 0.195, 10 → 0.162, 100 → 0.133, 1000 → 0.104, 2000 → 0.097, 4000 → 0.094, 10000 → 0.093; datasheet https://www.mouser.com/catalog/specsheets/Taiyo Yuden_LSX01_e.pdf
- Bourns SRN3015BTA-2R2M: Active; Mouser PN 652-SRN3015BTA-2R2M; stock 13671; lead time 84 days; min 1; EUR: 1 → 0.355, 10 → 0.289, 100 → 0.238, 250 → 0.237, 500 → 0.215, 1000 → 0.195, 2000 → 0.155, 4000 → 0.152.

## Sources

- [D1] Taiyo Yuden LSXND3030QKT2R2MNG (previous PN NRS3015T2R2MNGH) spec sheet, 2024-02-28, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6025/LSXND3030QKT2R2MNG_SS.pdf, accessed 2026-11-14
- [D2] KiCad footprint Inductor_SMD:L_Taiyo-Yuden_NR-30xx, https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Inductor_SMD.pretty/L_Taiyo-Yuden_NR-30xx.kicad_mod, accessed 2026-11-14
- [D3] Mouser catalogue data via mouser_part, 2026-11-14
