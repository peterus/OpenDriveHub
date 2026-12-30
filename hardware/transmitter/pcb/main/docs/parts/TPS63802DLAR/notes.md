---
mpn: TPS63802DLAR
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SLVSEU9D, rev D, January 2021; package addendum 2025)
user_edited: false
---

# TPS63802DLAR — 1.3–5.5 V in, 1.8–5.2 V adjustable out, 2 A buck-boost, 11 µA Iq, VSON-HR-10 (2 × 3 mm)

## Summary

Four-switch synchronous buck-boost converter. It runs in boost, 3-cycle buck-boost or buck mode depending on VIN [D1 p.9, p.14-15]. VIN 1.3–5.5 V (start-up needs VIN > 1.8 V) [D1 p.5]; 2 A at VO = 3.3 V for VI ≥ 2.3 V [D1 p.1, p.6]. Iq is 11 µA typ (MODE = low, no load) [D1 p.6]. DLAR is the 3000-piece reel variant (DLAT = 250 pieces). Examples below use VOUT = 3.3 V, VIN 3.0–5.5 V, 0.15 A average and 0.6 A peak load. VIN absolute maximum is only 6 V, so USB-side voltage needs care (see Pitfalls). Pinout, electrical limits and the TI reference circuit are cited from D1. Comparison with other parts is at the end of Pitfalls.

## Packages and pinout

### VSON-HR DLA (10 pins, 3.0 × 2.0 mm, pitch 0.5 mm, no exposed pad; pin 8 is a large GND pad) [D1 p.4, p.35]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | EN | input | Enable. High = on, low = shutdown. Threshold 1.1 V rising / 1.0 V falling, VIH ≥ 1.2 V, VIL ≤ 0.4 V. Must not float [D1 p.4, p.6, p.10] | tie to VIN (do not leave open) |
| 2 | MODE | input | Low = power-save (PFM/PWM auto), high = forced PWM. Must not float [D1 p.4, p.11] | tie to GND for PFM (low Iq) |
| 3 | AGND | ground | Analog ground, FB divider return [D1 p.4, p.17] | n/a — always connected |
| 4 | FB | analog | Feedback input, VFB = 500 mV; IFB ≤ 100 nA [D1 p.4, p.6] | must be connected to the divider |
| 5 | PG | output | Open-drain power good, high-Z when VOUT > 95 %, low when < 90 %; sinks 1 mA; pull-up to a rail < 5.5 V [D1 p.4, p.12] | leave open |
| 6 | VOUT | power | Power-stage output, also senses OVP [D1 p.4] | n/a — always connected |
| 7 | L2 | power | Inductor connection (output side) [D1 p.4] | n/a — always connected |
| 8 | GND | ground | Power ground, large pad in the middle of the right row [D1 p.4, p.35] | n/a — always connected |
| 9 | L1 | power | Inductor connection (input side) [D1 p.4] | n/a — always connected |
| 10 | VIN | power | Supply input [D1 p.4] | n/a — always connected |

Pin 1 is at the top left, pins 1–5 run down the left side and pins 6–10 up the right side. Pin 10 is opposite pin 1.

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| VIN, L1, L2, EN, MODE, VOUT, FB, PG | -0.3 | 6 | V | [D1 p.5] |
| L1, L2 (AC, < 10 ns) | -3 | 9 | V | [D1 p.5] |
| Junction temperature TJ | -40 | 150 | °C | [D1 p.5] |
| Storage temperature | -65 | 150 | °C | [D1 p.5] |
| ESD HBM / CDM | ±2000 / ±500 | | V | [D1 p.5] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| Input voltage VI | 1.3 (start-up > 1.8) | | 5.5 | V | [D1 p.5] |
| Output voltage VO | 1.8 | | 5.2 | V | [D1 p.5] |
| Effective CIN | 4 | 5 | | µF | [D1 p.5] |
| Effective inductance L | 0.37 | 0.47 | 0.57 | µH | [D1 p.5] |
| Effective CO (VO > 2.3 V) | 7 | 8.2 | no upper limit | µF | [D1 p.5, p.19] |
| Junction temperature | -40 | | 125 | °C | [D1 p.5] |

Key electrical values [D1 p.6-7]:
- Iq into VIN: 11 µA typ (VIN = 3.6 V, VOUT = 3.3 V, not switching).
- Shutdown current into VIN: 45 nA typ, 600 nA max (EN low, VIN = 3.6 V, VOUT = 0 V).
- UVLO: 1.7 V rising (max 1.79 V), 1.25 V falling.
- VFB accuracy: ±1 % (PWM).
- Peak switch current limit: boost 5 A (4–5.75 A), buck 3.8 A.
- Switching frequency, MODE high, no load: 2.1 MHz boost, 1.4 MHz buck-boost, 1.6 MHz buck.
- PFM entry at 1.06 A peak inductor current (VIN = 3.6 V).
- OVP threshold: 5.7 V (5.5–5.9 V) on VOUT and VIN.
- Soft-start: 321 µs enable delay plus 224 µs current ramp.
- RthJA = 81 °C/W.

Output current:
- 2 A at VIN ≥ 2.3 V, VO = 3.3 V [D1 p.6]. So 3.0 V input supports the 0.6 A peak load with large margin.
- Figure 10-2 shows roughly 2–2.9 A in the 3.0 V region [D1 p.22]. Read from the graph, not a specification.

Efficiency at 0.15 A, VO = 3.3 V, MODE = low [D1 p.22, Fig. 10-5/10-7]:
- About 90–93 % at VIN = 3.0–4.2 V.
- About 91 % at VIN = 3.6 V.
- About 86–88 % at VIN = 1.8 V.
- Read from graphs.

## Typical application circuit

The 3.3 V circuit is Figure 10-1 [D1 p.17].
- VIN: C1 to GND.
- EN: tied to VIN.
- MODE: tied to GND for PFM/PWM auto mode.
- L1 pin 9 and L2 pin 7: L1 between them.
- VOUT: C2 to GND, plus the FB divider.
- FB: R1 from VOUT, R2 to AGND.
- PG: R3 (100 kΩ) pull-up to VOUT; unconnected if unused.
- GND (pin 8) and AGND (pin 3): joined near the IC.

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | MLCC X5R/X7R | 10 µF | 6.3 V min (10 V for 5.5 V rail margin), 0603, e.g. GRM188R60J106ME84 | input decoupling at VIN/GND | [D1 p.17, p.19-20] |
| C2 | MLCC X5R/X7R | 22 µF | 6.3 V, 0603, e.g. GRM188R60J226MEA0 | output filter; 1×22 µF for VO ≤ 3.6 V; effective ≥ 7 µF after DC bias | [D1 p.19-20] |
| L1 | inductor | 0.47 µH | Isat 5.4 A, DCR 7.6 mΩ (Coilcraft XFL4015-471ME, 4×4×2 mm); alternative Isat 5.5 A, DCR 26 mΩ (Toko DFE201612E, 2.0×1.6×1.2 mm) | energy storage | [D1 p.17, p.19] |
| R1 | resistor 1 % | 511 kΩ | 0603 | FB divider, high side (VOUT to FB) | [D1 p.17, p.20] |
| R2 | resistor 1 % | 91 kΩ | 0603 | FB divider, low side (FB to AGND), must be ≤ 100 kΩ | [D1 p.17, p.19-20] |
| R3 | resistor | 100 kΩ | 0603 | PG pull-up (optional) | [D1 p.17] |

## Design equations

- Feedback divider: R1 = R2 × (VOUT / VFB − 1), VFB = 500 mV, R2 ≤ 100 kΩ [D1 p.19].
- Example: VOUT = 3.3 V, R2 = 91 kΩ gives R1 = 91 k × (3.3/0.5 − 1) = 509.6 kΩ, so E96 511 kΩ (matches Table 10-5 [D1 p.20]; other rows: 2.5 V 365 k, 3.6 V 562 k, 5 V 806 k, each with R2 = 91 k).
- Boost duty D = (VOUT − VIN)/VOUT; inductor peak IPEAK = Iout/(η(1 − D)) + VIN×D/(2×f×L), evaluated at the minimum VIN in boost mode; choose Isat ≥ 1.2 × IPEAK [D1 p.18].
- Example: VIN = 2.5 V (low battery edge, boost), 0.6 A, η = 0.9, f = 2.1 MHz, L = 0.47 µH gives D = 0.242 and IPEAK = 0.6/(0.9×0.758) + 2.5×0.242/(2×2.1e6×0.47e-6) = 0.88 + 0.31 = 1.19 A, so Isat ≥ 1.4 A. The 0.15 A average load is far below this. At VIN = 3.0 V, 0.6 A it is about 1.0 A. An inductor of 0.47 µH with Isat ≥ 2 A is therefore enough; the TI-listed parts (5.4 A) are generous. Effective L varies +20 %/−30 % with tolerance and current [D1 p.17].
- EN divider for UVLO or delay: Figure 9-2 [D1 p.10]; the threshold is 1.1 V.

## Required external components

- CIN 10 µF X5R/X7R (effective ≥ 4 µF) as close as possible to VIN and GND [D1 p.19].
- COUT 22 µF X5R/X7R (effective ≥ 7 µF) as close as possible to VOUT and GND; 2×22 µF if VO > 3.6 V [D1 p.19].
- Account for DC-bias derating of 0603 MLCCs: the datasheet notes up to −50 % capacitance [D1 p.17].
- L 0.47 µH only; other values are outside the specified range [D1 p.5].
- EN and MODE must be driven or tied; never leave floating [D1 p.4].

## Layout guidelines

- Place input and output capacitors as close to the IC as possible, with short, wide, direct traces [D1 p.28].
- Use a common ground node for power ground (pin 8) and a separate one for control ground (AGND, pin 3). Join them at one place close to a ground pin of the IC [D1 p.28].
- Use separate traces for the supply of the power stage and the analog stage [D1 p.28].
- Keep the FB sense trace away from the L1 and L2 nodes [D1 p.28].
- The example layout (Figure 12-1) places L1 on top, directly at pins 7/9, with C1, C2, R1, R2 beside the IC [D1 p.28].
- There is no exposed thermal pad; the heat path is via pin 8 (GND) and the pads. RθJA is 81 °C/W [D1 p.5].
- Thermal estimate (assumption): at 0.6 A peak and ~90 % efficiency the loss is under 0.25 W, so rise is modest.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| VSON-HR-10 (DLA0010A) | 2.0 × 3.0 (1.9–2.1 × 2.9–3.1), max height 1.0 | 0.5 | none; pin 8 is a 1.2 × 0.25 mm GND pad, pin 1 pad is square | Regulator_Switching:TPS63802 (not verified; cannot read KiCad libraries) | no exact match known; check for a library footprint such as Package_SON:*; otherwise create from the DLA0010A land pattern |

Land pattern [D1 p.36, example, non-solder-mask-defined preferred]:
- Pads 1–5: 0.6 × 0.25 mm on the left row. Pads 6, 7, 9, 10: 0.9 × 0.25 mm on the right row. Pad 8: 1.3 × 0.25 mm.
- Row spacing 0.5 mm. Pad 1 to pad 5 spans 2.0 mm.
- Stencil: 0.1 mm thick [D1 p.37]. Pad 8 gets two 0.55 × 0.25 mm apertures (83 % coverage); the others get 1:1 apertures. Laser-cut trapezoidal apertures are suggested.
- Assumption: the left pad lengths as read from the drawing (0.6 mm) are approximate; verify against the TI drawing before releasing the footprint.
- MSL 1, 260 °C peak reflow [D1 p.31 addendum]. Pin-1 index is the dotted area at the top left of the package.

## Errata and pitfalls

- VIN absolute maximum is 6 V; recommended 5.5 V [D1 p.5]. 5.5 V from a USB/charger OUT is allowed but has no margin; hot-plug ringing or charger OUT overshoot > 6 V would exceed the rating, and VIN > 5.7 V triggers the input-overvoltage protection [D1 p.6]. Assumption: verify the charger OUT clamps below 5.5 V (e.g. a TVS or OVP), otherwise reconsider.
- Below VIN 1.8 V start-up is not guaranteed; UVLO on rising VIN is 1.7 V [D1 p.5-6].
- EN and MODE are not internally pulled; floating inputs are forbidden [D1 p.4].
- MODE high (forced PWM) allows reverse current from VOUT to VIN [D1 p.13]. Use MODE low if the input source cannot sink current.
- The TI application section is not part of the specification; validate the design [D1 p.17].
- Comparison (only partly verified):
  - TPS63000DRCR (VSON-10 3 × 3 mm with exposed pad): older, adjustable, with PS/SYNC and VINA pins. Datasheet not downloaded here; values from memory, unverified (about 1.2 A class, Iq ~50 µA, 2.2 µH). It is the easier part for hotplate soldering (larger pads, exposed pad) but has lower current and higher Iq than the TPS63802.
  - TPS63805 (adjustable) and TPS63810/TPS63811 (fixed 3.3 V/3.45 V or I²C, 15 µA, Co,eff ≥ 16 µF) are WCSP parts [D1 p.3]. TPS63807YFFR is a WCSP part per Mouser ("2 A, 11 µA"). TPS63811YBGR was not found at Mouser. WCSP parts need a fine stencil and are hard to rework on a hotplate.
  - Recommendation for hotplate soldering with stencil: TPS63802DLAR (leadless, 0.5 mm pitch, 0.1 mm stencil, no balls). It is harder than a QFN with EP because the joints are under the body, but easier than WCSP. The extra current capability of the TPS63802 is not needed for 0.6 A, but its 11 µA Iq and 2 A rating make it a good fit.
  - Not verified: pin-compatibility of the KiCad symbol and the part-by-part datasheets of the other parts.

## Sourcing (Mouser, as of 2026-11-12)

- TPS63802DLAR: Active, Mouser no. 595-TPS63802DLAR, stock 7263 (21000 on order, 2026-11-25), lead time 182 days, MOQ 1, multiple 1. Prices (EUR): 1 pc 2.92; 10 pcs 2.19; 25 pcs 2.01; 100 pcs 1.76; 250 pcs 1.67; 500 pcs 1.63; 1000 pcs 1.59; 3000 pcs 1.47. Suggested companion: 595-TPS63802DLAT (250 pcs reel). Datasheet link: not given by Mouser.
- TPS63000DRCR: Active, 595-TPS63000DRCR, stock 7766, EUR 2.30 at 1 pc, 1.72 at 10 pcs.
- TPS63807YFFR: Active, 595-TPS63807YFFR, stock 5219, EUR 2.61 at 1 pc, 1.96 at 10 pcs.

## Sources

- [D1] Texas Instruments TPS63802 datasheet, SLVSEU9D rev D (January 2021, addendum 2025), https://www.ti.com/lit/ds/symlink/tps63802.pdf, accessed 2026-11-12
- Mouser catalogue data via mouser_part, 2026-11-12
