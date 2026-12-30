---
mpn: BQ24074RGTR
manufacturer: Texas Instruments
datasheet: datasheet.pdf (SLUS810N, rev N, October 2021; BQ24072/73/74/75/79 shared datasheet)
user_edited: false
---

# BQ24074RGTR — 1-cell Li-Ion linear charger with power path, 1.5 A, OUT 4.4 V, OVP 10.5 V, programmable termination

## Summary

Standalone linear charger for one Li-Ion cell (4.2 V) with dynamic power-path management (DPPM): the system on OUT is fed from IN (regulated 4.4 V) and the battery is charged independently with what is left; the battery supplements OUT if the source is too weak. IN abs. max 28 V, OVP 10.5 V, fast charge up to 1.5 A, input current limit by EN1/EN2 (100 mA / 500 mA) or by resistor (up to 1.5 A) [D1 p.1, 12]. BQ24074 differs from 72/73/75 by OVP 10.5 V, OUT 4.4 V and the ITERM pin (pin 15) [D1 p.6]. RGT = VQFN-16 3x3 mm, 0.5 mm pitch, orderable -RGTR = 3000-pc reel. Examples below: 1S2P 18650 pack (5200 mAh, protection PCB, no NTC), USB 5 V, OUT feeds TPS63802 buck-boost (3.3 V, ~0.6 A), ICHG ≈ 1 A.

## Packages and pinout

### VQFN-16 RGT0016B/C (16 pins, 3 x 3 mm, EP) — BQ24074 pin map [D1 p.7-9]

| Pin | Name | Type | Function | If unused |
|---|---|---|---|---|
| 1 | TS | analog in | NTC input; sources 75 µA; valid window 0.3 V (hot) … 2.1 V (cold). No TS-disable function on BQ24074 [D1 p.8, 13] | Must be connected: 10 kΩ resistor to VSS (≈0.75 V) [D1 p.8, 29, 35] |
| 2, 3 | BAT | power I/O | Battery +; charge output and sense. 4.7–47 µF ceramic to VSS [D1 p.8] | n/a — always connected (both pins) |
| 4 | CE | input | Active-low charge enable; high = charging off, OUT stays active. Internal ≈285 kΩ pulldown; do not leave open [D1 p.8] | Tie to VSS (charging enabled) |
| 5 | EN2 | input | Input-current-limit select with EN1; internal pulldown ≈285 kΩ [D1 p.8-9] | Tie to VSS or VOUT per mode; do not float |
| 6 | EN1 | input | See EN1/EN2 table [D1 p.9] | Tie to VSS or VOUT per mode; do not float |
| 7 | PGOOD | open-drain out | Low when VBAT+VIN(DT) < VIN < VOVP; sink max 15 mA [D1 p.8, 10, 28] | Leave open |
| 8 | VSS | ground | Ground, also internally tied to EP; must always be grounded [D1 p.9] | n/a — always connected |
| 9 | CHG | open-drain out | Low while charging (first cycle); Hi-Z when done/disabled; 2 Hz flash = timer fault [D1 p.8, 28] | Leave open |
| 10, 11 | OUT | power out | System supply; 4.7–47 µF to VSS [D1 p.8] | n/a — always connected (both pins) |
| 12 | ILIM | analog in | RILIM to VSS sets input limit when EN2=1, EN1=0; 1.1–8 kΩ. Open = all charging disabled [D1 p.8] | Needed in resistor mode; in USB100/500 mode a resistor is still recommended (short/open checked at start-up [D1 p.12, 19]) |
| 13 | IN | power in | Supply input, 4.35–26 V recommended, 28 V abs max; 1–10 µF to VSS [D1 p.8, 10] | n/a — always connected |
| 14 | TMR | analog in | RTMR to VSS sets safety timers (18–72 kΩ). Open = default timers; short to VSS = timers off [D1 p.9] | Leave open (default 0.5 h / 5 h) |
| 15 | ITERM | analog in | RITERM to VSS sets termination current (0–15 kΩ); open = default 10 % of ICHG [D1 p.8] | Leave open |
| 16 | ISET | analog I/O | RISET to VSS sets fast-charge current (590 Ω–8.9 kΩ); open = charging disabled; VISET = ICHG/400 × RISET monitor [D1 p.8, 25] | Must be connected |
| EP | Thermal pad | ground | Internally connected to VSS; solder to GND with vias [D1 p.9, 40] | n/a — always connected |

Other variants (same package): BQ24072/73 pin 15 = TD (termination disable); BQ24075/79 pin 15 = SYSOFF; pin 15 is the only functional difference in the pin map [D1 p.7-8]. Check that the KiCad symbol is the BQ24074 one (pin 15 = ITERM).

EN1/EN2 [D1 p.9]: EN2=0,EN1=0: 100 mA (USB100); 0,1: 500 mA (USB500); 1,0: set by RILIM; 1,1: standby (suspend; OUT from BAT).

## Absolute maximum ratings

| Parameter | Min | Max | Unit | Source |
|---|---|---|---|---|
| IN to VSS | -0.3 | 28 | V | [D1 p.10] |
| BAT to VSS | -0.3 | 5 | V | [D1 p.10] |
| OUT, EN1, EN2, CE, TS, ISET, PGOOD, CHG, ILIM, TMR, ITERM to VSS | -0.3 | 7 | V | [D1 p.10] |
| IN input current | | 1.6 | A | [D1 p.10] |
| OUT current continuous | | 5 | A | [D1 p.10] |
| BAT current discharge / charge | | 5 / 1.5 | A | [D1 p.10] |
| CHG, PGOOD sink current | | 15 | mA | [D1 p.10] |
| Junction temperature | -40 | 150 | °C | [D1 p.10] |
| ESD HBM / CDM | ±2000 / ±500 | | V | [D1 p.10] |

## Recommended operating conditions

| Parameter | Min | Typ | Max | Unit | Source |
|---|---|---|---|---|---|
| IN voltage range | 4.35 | | 26 | V | [D1 p.10] |
| IN operating range (BQ24074; 72/73/75/79: 6.4 V) | 4.35 | | 10.2 | V | [D1 p.10] |
| IN OVP threshold (BQ24074) | 10.2 | 10.5 | 10.8 | V | [D1 p.12] |
| UVLO (rising) | 3.2 | 3.3 | 3.4 | V | [D1 p.12] |
| Input current IN / OUT / BAT charge | | | 1.5 / 4.5 / 1.5 | A | [D1 p.10] |
| RILIM / RISET / RITERM / RTMR | 1.1 k / 590 / 0 / 18 k | | 8 k / 8.9 k / 15 k / 72 k | Ω | [D1 p.10] |
| Junction temperature | -40 | | 125 | °C | [D1 p.10] |
| VBAT(REG) | 4.16 | 4.20 | 4.23 | V | [D1 p.13] |
| VO(REG) on OUT with input present (BQ24074) | 4.3 | 4.4 | 4.5 | V | [D1 p.12] |
| Pre-charge → fast-charge threshold VLOWV | 2.9 | 3.0 | 3.1 | V | [D1 p.13] |
| Recharge threshold VRCH | VBAT(REG)-140 mV | -100 mV | -60 mV | V | [D1 p.13] |
| Input current limit USB100 / USB500 | 90 / 450 | 95 / 475 | 100 / 500 | mA | [D1 p.12] |
| KILIM (200 mA–500 mA / 500 mA–1.5 A) | 1330 / 1500 | 1525 / 1610 | 1720 | AΩ | [D1 p.12] |
| VIN-DPM | 4.35 | 4.5 | 4.63 | V | [D1 p.12] |
| VDPPM (BQ24074) | VO(REG)-180 mV | VO(REG)-100 mV | VO(REG)-30 mV | V | [D1 p.12] |
| Thermal regulation / shutdown / hysteresis | | 125 / 155 / 20 | | °C | [D1 p.13] |
| Logic VIL / VIH (EN1, EN2, CE) | | 0.4 / 1.4 | | V | [D1 p.14] |

## Typical application circuit

Linear charger: IN (USB-C VBUS 5 V) → internal FET Q1 → OUT (system) ; OUT → BAT FET Q2/charger → BAT. System load on OUT has priority (DPPM). Without input, OUT = VBAT − ≤100 mV (Q2 on, 50–100 mV at 1 A) [D1 p.12, 24]. With input present, OUT is regulated to 4.4 V (ITERM variant, fixed) [D1 p.6]; if system + charge current exceed the input limit, OUT falls to VDPPM ≈ 4.3 V and charge current is reduced; if the load alone exceeds the limit, OUT drops below VBAT and the battery supplements (VBSUP1 ≤ VOUT−40 mV…) [D1 p.22]. Battery termination is disabled during DPPM/supplement/thermal/VIN-DPM [D1 p.22, 25].

Connections for the question (1S2P 18650 with protection PCB, no NTC, USB-C 5 V sink, OUT → TPS63802 VIN):
- IN ← VBUS (after USB-C connector, ESD/fuse as needed); C1 at IN. IN → 5 V only in this design, well below the 10.2 V operating limit.
- OUT → TPS63802 VIN (+ its input capacitor); C2 at OUT.
- BAT ← pack + (2-wire pack, protection PCB inside); C3 at BAT. Battery detection pulls 7.5 mA briefly when VBAT < VRCH; works with protector (tries precharge to close it) [D1 p.27].
- TS: 10 kΩ 1 % to VSS (no NTC). (On BQ24072/73 TS could instead be left open with TD high; not possible on BQ24074.) [D1 p.29, 35]
- CE → VSS. TMR: 68.1 kΩ to VSS. ITERM: open (default 10 % of ICHG ≈ 100 mA) or 2.94 kΩ. ISET: 887 Ω 1 % to VSS. ILIM: 1.15 kΩ to VSS.
- EN1/EN2: USB500 (default for a USB-C source that only advertises default USB power): EN2=0, EN1=1. 1.5 A source advertised (Rp 22 kΩ/56 kΩ on source CC): EN2=1, EN1=0 (ILIM resistor). Without a PD/CC controller the IC cannot detect the advertised current: use jumper/GPIO (internal ≈285 kΩ pulldowns, so floating = USB100, not recommended [D1 p.8]). Standby is EN1=EN2=1.
- PGOOD, CHG: open-drain; pull up 100 kΩ to the MCU logic rail (the pull-up rail must be ≤ 7 V), or LED + 1.5 kΩ from OUT [D1 p.35].

| Ref | Part | Value | Rating | Purpose | Source |
|---|---|---|---|---|---|
| C1 | ceramic X5R/X7R | 1 µF (1–10 µF) | ≥16 V, 0603/0805 | IN decoupling; keep small for USB inrush (<10 µF total) | [D1 p.8, 21, 33, 35] |
| C2 | ceramic X5R/X7R | 4.7 µF (4.7–47 µF) | ≥10 V, 0603/0805 | OUT decoupling (TPS63802 input cap counts to this) | [D1 p.8, 33] |
| C3 | ceramic X5R/X7R | 4.7 µF (4.7–47 µF) | ≥10 V, 0603/0805 | BAT decoupling, at BAT pin | [D1 p.8, 33] |
| R_ISET | resistor 1 % | 887 Ω | 0.1 W | ICHG ≈ 1.00 A | [D1 p.25, 34] |
| R_ILIM | resistor 1 % | 1.15 kΩ | 0.1 W | IIN(max) ≈ 1.3 A typ (1.30–1.5 A with KILIM tolerance) | [D1 p.21, 34] |
| R_TS | resistor 1 % | 10 kΩ | 0.1 W | replaces NTC (TS ≈ 0.75 V) | [D1 p.8, 35] |
| R_TMR | resistor 1 % | 68.1 kΩ | 0.1 W | tPRECHG ≈ 54 min, tMAXCHG ≈ 9.1 h | [D1 p.27] |
| R_ITERM (optional) | resistor 1 % | 2.94 kΩ | 0.1 W | ITERM ≈ 100 mA (EN1≠EN2 modes); omit = default | [D1 p.27] |
| R_PU | resistor | 100 kΩ | 0.1 W | pull-ups CHG, PGOOD to MCU rail | [D1 p.35] |

## Design equations

- Fast-charge current: ICHG = KISET / RISET, KISET = 890 AΩ (797–975), RISET 590 Ω–8.9 kΩ [D1 p.13, 25]. Example: 1 A → 890/1.0 = 890 Ω → 887 Ω (E96) gives 1.003 A typ (±9.5 % from KISET spread). 5200 mAh → 0.19 C.
- Input limit (resistor mode): IIN-MAX = KILIM / RILIM, KILIM = 1610 AΩ typ (1500–1720) for 0.5–1.5 A [D1 p.12, 21]. Example: datasheet example uses 1550 AΩ/1.3 A = 1.192 kΩ → 1.18 kΩ [D1 p.34]; here 1550/1.15 kΩ = 1.35 A (typ 1.40; worst-case 1.72/1.15 = 1.50 A ≤ 1.5 A recommended max) → 1.15 kΩ.
- Pre-charge current: IPRECHG = KPRECHG / RISET, KPRECHG = 88 AΩ (70–106) [D1 p.13]. Example: 88/887 = 99 mA.
- Termination (BQ24074): ITERM = 0.03 × RITERM / RISET (EN1≠EN2), 0.01 × RITERM / RISET in USB100 mode; RITERM <15 kΩ, max 50 % of ICHG; open = 10 % of ICHG (3.3 % in USB100) [D1 p.27, 13]. Example: ITERM = 100 mA → RITERM = 0.1 × 887/0.03 = 2.96 kΩ → 2.94 kΩ.
- Timers: tPRECHG = KTMR × RTMR; tMAXCHG = 10 × KTMR × RTMR; KTMR = 48 s/kΩ (36–60); RTMR 18–72 kΩ; open = 30 min / 5 h; short = off [D1 p.13, 27]. Example: ICHG 1 A on a 5.2 Ah pack needs >5 h in CC, so the 5 h default would trip. Target 9 h: 9×3600/(10×48) = 67.5 kΩ → 68.1 kΩ gives 32 688 s = 9.1 h (maximum possible with 72 kΩ = 9.6 h). Timers run slower when charge current is reduced by DPPM/VIN-DPM/thermal loop [D1 p.28]. tMAXCHG minimum (KTMR 36) = 6.8 h.
- Charge monitor: VISET = ICHG/400 × RISET [D1 p.25].
- Example: RISET = 890 AΩ / 1.0 A = 890 Ω → 887 Ω (E96); RILIM = 1550 AΩ / 1.35 A = 1.148 kΩ → 1.15 kΩ (E96); RTMR = 9 h × 3600 / (10 × 48 s/kΩ) = 67.5 kΩ → 68.1 kΩ (E96).
- Power dissipation: P = (VIN − VOUT) × (IOUT + IBAT) + (VOUT − VBAT) × IBAT [D1 p.42]. Example (worst case, VBAT 3.5 V, VIN 5 V, VOUT 4.4 V, IBAT 1 A, TPS63802 load ≈ 0.5 A at 4.4 V for 3.3 V/0.6 A at ≈90 %: assumption): 0.6 V × 1.5 A + 0.9 V × 1 A = 1.8 W → ΔT = 1.8 × 44.5 K/W ≈ 80 K at the datasheet RθJA (JEDEC board; real board may differ) → thermal regulation likely. Reduce ICHG (e.g. 0.8 A, RISET 1.13 kΩ) or accept thermal throttling.
- Input budget: IIN = IOUT + ICHG(+) ; with load ≈0.5 A, ILIM 1.35 A leaves ≈0.85 A for charging; in USB500 mode (500 mA) the 0.5 A load takes all input, charge ≈0, battery supplements peaks (supplement current unregulated) [D1 p.22].

## Required external components

- Decoupling per table above; place C1 between IN and EP/VSS, C2 on OUT, C3 on BAT as close as possible with short traces [D1 p.40].
- ISET, ILIM must not be open/shorted at start-up (short check with 1.3 mA / 520 mV threshold) [D1 p.12, 19]; open ISET disables charging, open ILIM disables charging.
- Input capacitance and OUT capacitance should be small enough for USB inrush compliance (<10 µF hard-start); the IC itself limits start-up to 100 mA first [D1 p.19, 21].
- No pack NTC: 10 kΩ TS to VSS (1 % recommended).
- CHG/PGOOD pull-ups to a rail ≤ 7 V; 1–100 kΩ [D1 p.8].

## Layout guidelines

- IN, OUT decoupling caps as close as possible to the IC with short traces to IN, OUT and GND (thermal pad) [D1 p.40].
- Single-point ground joining small-signal ground (ISET, ILIM, TMR, TS, ITERM resistors) and power ground; keep low-current grounds out of the battery charge/discharge path [D1 p.40].
- Size IN, OUT and BAT traces for 1.5 A charge (and up to 4.5 A OUT) [D1 p.40].
- Thermal pad soldered to a GND plane with several vias directly under the IC (example layout shows 7 vias under the pad, large GND copper pours on top) [D1 p.41-42]. Pad is the main ground [D1 p.9].
- Resistors on ISET/ILIM/TMR/ITERM/TS close to their pins, connected to the ground return.

## Package and footprint

| Package | Body (mm) | Pitch (mm) | Thermal pad | KiCad symbol | KiCad footprint |
|---|---|---|---|---|---|
| VQFN-16 (RGT0016C/B) | 3.0 (2.9–3.1) × 3.0, max height 1.0 | 0.5; pad 0.18–0.30 wide, 0.3–0.5 long | 1.68 ± 0.07 × 1.68 mm, connect to VSS | not verified (project library not readable; expected `Battery_Management:BQ24074RGT` — check pin 15 = ITERM) | Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm |

KiCad footprint matches pitch, body and EP size of the package outline [D1 p.52]; its pad lengths/outer span may differ from TI's example land pattern below (TI: 2.8 mm outer span, 0.6 × 0.24 mm pads) — use the Land pattern table if TI's pattern is wanted. Pin 1 index at top-left corner; pad numbering counter-clockwise (1–4 left, top to bottom; 5–8 bottom, left to right; 9–12 right, bottom to top; 13–16 top, right to left) [D1 p.7, 52, 53]. EP = pad 17 in TI's drawings [D1 p.54]. Solderability: MSL 2, 260 °C peak, NiPdAu lead finish [D1 addendum p.1]. Hotplate/reflow: allowed if the profile stays ≤260 °C and the exposed pad is wetted (note 3: the pad must be soldered [D1 p.51]); leadless QFN with 0.5 mm pitch: apply paste with stencil, no hand-iron on the pad. Use TI's QFN/SON PCB attachment guideline for the stencil (not read).

## Land pattern

TI "Example Board Layout" RGT0016C (drawing 4222419/E, 07/2025), top view, origin = package centre, x right, y down. TI calls it an example; the datasheet gives only these dimensions (outer span 2.8 mm, pad 0.6 × 0.24, pitch 0.5, EP 1.68 square), the pad centres below are derived from them (outer span 2.8 → pad centre at ±1.1 mm). [D1 p.53]

| Pad | X (mm) | Y (mm) | W (mm) | H (mm) | Drill (mm) | Source |
|---|---|---|---|---|---|---|
| 1 | -1.10 | -0.75 | 0.60 | 0.24 | - | [D1 p.53] |
| 2 | -1.10 | -0.25 | 0.60 | 0.24 | - | [D1 p.53] |
| 3 | -1.10 | 0.25 | 0.60 | 0.24 | - | [D1 p.53] |
| 4 | -1.10 | 0.75 | 0.60 | 0.24 | - | [D1 p.53] |
| 5 | -0.75 | 1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 6 | -0.25 | 1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 7 | 0.25 | 1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 8 | 0.75 | 1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 9 | 1.10 | 0.75 | 0.60 | 0.24 | - | [D1 p.53] |
| 10 | 1.10 | 0.25 | 0.60 | 0.24 | - | [D1 p.53] |
| 11 | 1.10 | -0.25 | 0.60 | 0.24 | - | [D1 p.53] |
| 12 | 1.10 | -0.75 | 0.60 | 0.24 | - | [D1 p.53] |
| 13 | 0.75 | -1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 14 | 0.25 | -1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 15 | -0.25 | -1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 16 | -0.75 | -1.10 | 0.24 | 0.60 | - | [D1 p.53] |
| 17 (EP, VSS) | 0.00 | 0.00 | 1.68 | 1.68 | - | [D1 p.52, 53] |

- Pad corners R0.05 mm; optional thermal vias Ø0.2 mm (TI shows 4, in the EP, positions about ±0.58 mm from centre; tent/plug/fill them) [D1 p.53].
- Solder mask: non-solder-mask-defined preferred, mask opening ≤0.07 mm larger all around the copper (solder-mask-defined: mask opening ≥0.07 mm smaller) [D1 p.53].
- Paste: 0.125 mm stencil; pad apertures same as pads (0.6 × 0.24, R0.05); EP aperture 1.55 × 1.55 mm (≈85 % coverage) [D1 p.54].
- Courtyard: not specified [D1 p.53] (assumption: 0.25 mm beyond copper, i.e. ≈3.3 × 3.3 mm).
- Body: 3.0 × 3.0 mm nominal (2.9–3.1), height 0.8–1.0 mm; terminals 0.18–0.30 wide × 0.3–0.5 long, EP 1.68 ± 0.07 square [D1 p.52].

## Errata and pitfalls

- BQ24074-specific: no TD pin, so TS cannot be disabled — must have the 10 kΩ to VSS or NTC, else charging stops/fault [D1 p.8, 29].
- Default 5 h timer is too short for 1 A into 5.2 Ah: set RTMR (68.1 kΩ) or timers expire and CHG flashes at 2 Hz (fault cleared by toggling CE, input or EN suspend) [D1 p.28].
- If ICHG > input limit the charger runs at the input limit minus system load and timers slow down [D1 p.25]. In USB500 mode the 0.6 A load exceeds the 0.5 A limit → battery supplements, charge current ≈0; charge a switched-off/low-load device for fastest charge.
- Termination off during DPPM/thermal/VIN-DPM: with a constant 0.5 A load the pack may never reach termination → CHG stays low until timer expiry [D1 p.25].
- Do not leave CE, EN1, EN2 unconnected (≈285 kΩ pulldown) [D1 p.8].
- OVP: 10.5 V typ; IN survives 28 V but OVP turns charge off and OUT is fed from BAT [D1 p.21]. Not relevant for 5 V USB-C.
- Without input, OUT = VBAT, including during a short circuit supplement (>250 mV drop for 250 µs turns OUT off, retry after 60 ms) [D1 p.24]. A protector trip on the pack removes OUT; OUT is not isolated from the battery (no SYSOFF on '74).
- Thermal loop: Tj reg 125 °C; shutdown 155 °C then hiccup [D1 p.28].
- Variant comparison [D1 p.6]: BQ24072 OUT = VBAT+225 mV (min 3.4 V), VDPPM = VOREG−100 mV, TD; BQ24073 OUT 4.4 V, TD, OVP 6.6 V; BQ24074 OUT 4.4 V, OVP 10.5 V, ITERM; BQ24075 OUT 5.5 V, VDPPM 4.3 V, SYSOFF (battery disconnect), OVP 6.6 V. Operating IN max 6.4 V (72/73/75/79) vs 10.2 V ('74) [D1 p.10]. For TPS63802 (VIN max 5.5 V, value from the request, not verified here): BQ24074 (4.4 V ±2.3 %, 1.1 V margin) or BQ24072 (tracks battery, lowest dissipation, 4.2+0.225 = 4.43 V max) are suitable; BQ24075 gives 5.4–5.6 V on OUT — above 5.5 V max possible — avoid it. Final recommendation: BQ24074 if a programmable termination current is wanted; BQ24072 if lowest heat is more important (it has TD, so TS could also be disabled).

## Sourcing (Mouser, as of 2026-11-12)

- BQ24074RGTR: Mouser 595-BQ24074RGTR, lifecycle Active (Mouser lists 595-BQ24074RGTT as "suggested replacement" — this is the 250-pc small-reel version of the same device), stock 5196, on order 6000 (2026-12-31), lead time 182 days, min order 1, multiple 1; datasheet link not provided by Mouser. Price breaks (EUR): 1: 2.08; 10: 1.55; 25: 1.42; 100: 1.26; 250: 1.18; 500: 1.17; 1000: 1.14; 3000: 1.07; 6000: 1.04. Mouser product page: https://www.mouser.at/de/ProductDetail/Texas-Instruments/BQ24074RGTR?qs=ZV%2Fxhq4oszp2Nll7fIx5wg%3D%3D

## Sources

- [D1] Texas Instruments BQ24072/73/74/75/79 datasheet, SLUS810N rev N (October 2021, package addendum dated 18-Sep-2026), https://www.ti.com/lit/ds/symlink/bq24074.pdf, accessed 2026-11-12. Page numbers refer to the PDF (cover = p.1).
- Mouser product data via API, as of 2026-11-12.
