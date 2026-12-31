---
doc: simulation
status: draft
user_edited: false
---
# Simulation

The simulations run on the real schematic (single source of truth), with
KiCad's simulator (ngspice). Simulation-only sources sit on the Power sheet
in the box "Simulation sources (not on PCB)" (V201 to V208, I201); they are off the board and out
of the BOM. Parts without a model (ICs, connectors, crystal, coin cell) and
R304 and R305, which have nothing simulated around them, are excluded from simulation. The saved analysis opens in KiCad's Simulator
(`main.wbk`).

CI re-runs these cases on every hardware change with limits from the
requirements: `../../ci.yaml` (section `simulation`), run by
`tools/hardware_check/check_board.py`. Change a limit there only together
with the requirement it comes from.

## Models

Stored in `sim/models/` with source and licence notes.

| Part | Model | Source |
|---|---|---|
| Q202, Q204, Q205, Q206 (2N7002-7-F) | `N7002` | Diodes Inc. SPICE model, downloaded by the user (2026-12-06) |
| Q201, Q203 (DMP2045U-7) | `DMP2045U` | Diodes Inc. SPICE model, downloaded by the user (2026-12-06) |
| D201, D202 (onsemi 1N4148WS) | `1N4148WS` | Diodes Inc. model of the same type; onsemi publishes none. Used with the user's OK. One stray text line in the file was commented out. |
| U203 (MCP6562T-E/SN) | `MCP6562` in `MCP6562.lib`: two `MCP6561` macromodels | Microchip MCP6561/1R/1U/2/4 macromodel Rev B (`MCP6561.lib`), downloaded by the user (2026-12-06). Microchip licence: for use on Microchip products only. The dual wrapper is our own. |
| U204 (Nexperia 74LVC1G32GW) | `LVC1G32_IDEAL` in `74LVC1G32_ideal.lib` | Our own ideal OR gate (ngspice XSPICE), used with the user's OK: Nexperia publishes IBIS only. Thresholds 1.5 V / 3.5 V (0.3 / 0.7 × VCC at 5 V), output follows VCC, no delay. |

TPS63000 EN thresholds (TI datasheet, electrical characteristics): VIL 0.4 V
max, VIH 1.2 V min, input current 0.1 µA max (neglected).

## Soft-latch (J202, D201, D202, R212, C210, Q202, Q206, R223, R224)

Sources: V201 VSYS (DC), V202 +3V3 (DC), V203 button on BTN (PWL), V204
PWR_HOLD from the ESP32 (PWL), V208 PWR_OFF from the ESP32 (PWL). The saved
analysis is a full on/off cycle: press 100 ms at 0.1 s, PWR_HOLD high at
0.5 s, second press at 3.0 s, PWR_HOLD low at 3.05 s, PWR_OFF high from 3.2 s
to 3.25 s, `.tran 1m 8`.

| Case | Result |
|---|---|
| Press 100 ms, VSYS 3.0 V | EN peak 2.58 V; EN stays above 1.2 V for 1.68 s after release |
| Press 100 ms, VSYS 4.2 V | EN peak 3.76 V; above 1.2 V for 2.51 s after release |
| Tap 20 ms, VSYS 3.0 V | EN peak 2.53 V; above 1.2 V for 1.64 s after release |
| Worst case: VSYS 3.0 V, C210 −20 % (17.6 µF), R212 −1 % | above 1.2 V for 1.33 s after release |
| Held by PWR_HOLD (3.3 V) | EN 2.87 V; during boot (PWR_HOLD at 0.5 s) EN min 2.25 V |
| Switch-off without PWR_OFF (firmware hung; PWR_HOLD low while pressed, release at 3.1 s) | EN < 1.2 V after 1.87 s, < 0.4 V after 4.28 s |
| Switch-off with PWR_OFF at 3.2 s (button released) | EN < 1.2 V after 4.0 ms, < 0.4 V after 9.4 ms; I(R223) peak 12 mA, R223 at most 32 mW |
| Same, worst case C210 +20 % (26.4 µF), R223 +1 % | EN < 0.4 V after 11.4 ms |
| PWR_OFF while the button is still held (VSYS 4.2 V, release at 3.5 s) | EN stays on (D201); R223 about 52 mW (0805: 125 mW); EN < 0.4 V 10.4 ms after release |
| BTN_N | 0.1 mV while pressed, 3.3 V idle |

Conclusions:
- Firmware must set PWR_HOLD within about 1.3 s after the button is
  released (worst case). The ESP32-S3 boots well within that.
- Switch-off with PWR_HOLD alone is slow: EN passes the undefined range
  1.2 V to 0.4 V over about 2.4 s, and the datasheet gives no EN hysteresis;
  the 3.3 V rail may stutter. Fix (user decision 2026-12-06): after shutting
  down, the firmware sets PWR_OFF (IO38) high; Q206 empties C210 through R223
  (220 Ω, τ ≈ 4.8 ms) and EN crosses 1.2 V to 0.4 V in about 5 ms. PWR_HOLD
  alone stays as the fallback if the firmware hangs.
- Firmware order: shut down, wait for BTN_N high, PWR_HOLD low, PWR_OFF high
  and keep it high. While the button is held EN stays on through D201.
- With the ideal 0.1 ms source edges, BTN_N briefly reaches 4.2 V through the
  gate-drain capacitance of Q202 (a few pC, clamped by the ESP32 pin diode).
  Harmless; a small capacitor on BTN_N would also debounce.

## Switchable battery divider (Q203, Q204, R201, R202, R215, R216, C201)

Sources: V205 VBAT_PROT (DC), V206 VBAT_MEAS_EN from the ESP32 (PWL: high at
10 ms, low at 60 ms). `.tran 10u 100m`, swept over VBAT_PROT 3.0, 3.7 and
4.2 V. Settling is measured from the VBAT_MEAS_EN edge.

| Case | 3.0 V | 3.7 V | 4.2 V |
|---|---|---|---|
| VBAT_ADC settled (on) | 1.500 V | 1.850 V | 2.100 V |
| VBAT_ADC 5 ms after enable | 0.957 V (64 %) | 1.179 V | 1.338 V |
| VBAT_ADC 25 ms after enable | 1.490 V (−0.7 %) | 1.838 V | 2.086 V |
| Settled to 1 % | 23 ms | 23 ms | 23 ms |
| Settled to 0.1 % (4.2 V) | | | 34 ms |
| Battery current, on | 45 µA | 56 µA | 63 µA |
| Battery current, off | 0.14 µA | 0.14 µA | 0.14 µA |
| VBAT_ADC, off | 14 mV | 14 mV | 14 mV |

Conclusions:
- The node settles with τ = (R201 ∥ R202) · C201 = 50 kΩ · 100 nF = 5 ms. The
  documented wait of "about 5 ms" gives only 64 % of the value. Firmware must
  wait at least 25 ms (5τ, error below 1 %) or 35 ms (0.1 %) after
  VBAT_MEAS_EN high before it reads VBAT_ADC. A shorter wait would need a
  smaller C201 (for example 10 nF: τ 0.5 ms, wait 3.5 ms for 0.1 %).
- Measuring costs up to 63 µA (divider 21 µA plus 42 µA through R215 and Q204)
  only while VBAT_MEAS_EN is high.
- Off, the model gives 0.14 µA drain leakage through Q203, so VBAT_ADC sits at
  14 mV. Real parts at room temperature leak less. After switch-off the node
  decays through R202 with τ = 10 ms.
- The 100 nF gives a 1.1 mA charging peak through Q203 at switch-on. Harmless.

## USB-C current detection (R219, R220, U203, R217, R218, C211 10 nF, U204, Q205)

Sources: V207 VBUS (DC 5 V; a PWL ramp for the plug-in case), I201 the Rp
current of the source into CC1 (Type-C models Rp as a current source: default
USB 80 µA, 1.5 A 180 µA, 3.0 A 330 µA). Rd is R303 (5.1 kΩ) on CC1 and R302 on
CC2. U201 (BQ24074) has no model, so the ILIM pin is open in the simulation;
ILIM_HI (Q205 gate) is the result. `.dc I201 0 400u`.

| Case | Result |
|---|---|
| Threshold, VBUS 5.0 V | VREF_CC 0.682 V; ILIM_HI switches at 134.5 µA (CC 0.686 V) |
| Threshold, VBUS 4.75 / 5.25 / 5.5 V | VREF_CC 0.648 / 0.716 / 0.750 V; switches at 127.6 / 140.8 / 147.5 µA |
| Default source (80 µA, CC 0.41 V) | ILIM_HI 0 V: 3.36 kΩ on ILIM (about 0.5 A) |
| 1.5 A and 3.0 A source (CC 0.92 / 1.68 V) | ILIM_HI = VBUS: Q205 shorts R222, 1.15 kΩ on ILIM (about 1.4 A) |
| Flipped cable (source on CC2, 180 µA) | ILIM_HI = VBUS; CC1 open does not disturb it |
| Plug-in at a default source, C211 100 nF (before) | ILIM_HI high for 1.07 ms (0.72 ms at 64 µA, 1.55 ms at 96 µA) |
| Plug-in at a default source, C211 10 nF (now), VBUS rise 1 ms | ILIM_HI high for 0.03 ms at 80 µA, 0.16 ms at 96 µA; at 64 µA it stays below the gate threshold (peak 1.5 V) |
| Same, VBUS rise 0.1 ms | ILIM_HI high for 0.07 / 0.11 / 0.16 ms at 64 / 80 / 96 µA |

Type-C sink voltage ranges (Type-C specification, Rd 5.1 kΩ): default USB
0.25 V to 0.61 V, 1.5 A 0.70 V to 1.16 V, 3.0 A 1.31 V to 2.04 V. The CC
current tolerances are not swept.

Conclusions:
- The threshold (0.648 V to 0.750 V over VBUS 4.75 V to 5.5 V) lies between
  the default range (max 0.61 V) and the 1.5 A range (min 0.70 V). Margin to
  default: 38 mV at VBUS 4.75 V. At VBUS above about 5.13 V a 1.5 A source at
  the bottom of its range (0.70 V) reads as default. That is the safe
  direction (0.5 A instead of 1.4 A).
- Plug-in glitch: the source puts Rp on CC before it turns VBUS on, and
  VREF_CC lags VBUS through C211. With the original 100 nF (τ = 13.6 kΩ ·
  100 nF = 1.4 ms) U203 selected 1.4 A for about 1 ms, also at a 500 mA port.
  C211 is now 10 nF (τ 0.14 ms, user decision 2026-12-06): at most 0.16 ms.
  The threshold is unchanged (134.5 µA at VBUS 5.0 V). Whether the BQ24074
  draws input current that early (its input deglitch) is not checked.
- Delay from a CC change to ILIM_HI: a few µs; irrelevant.

## USB plug-in peak (D203, U203, U204)

A cable plugged into a live 5 V port rings with C202. This is a separate hand-written model,
`sim/usb_hot_plug.cir`, not part of the schematic and not run by CI. Assumed: cable 1 µH
and 0.15 Ω, C202 with 1 µF or 0.5 µF (loss under voltage), D203 with its breakdown of
6.4 to 7.0 V at 10 mA.

| Case, port 5.0 V | Peak at VBUS | Peak at U203 and U204 |
|---|---|---|
| As designed | 6.7 to 7.3 V | the same |
| 10 Ω between VBUS and their supply (with C212, C213) | 6.6 to 7.2 V | 5.1 to 5.6 V |
| 100 Ω at the same place | 6.7 to 7.3 V | 5.0 V |

With 0.3 µH or with 5.5 V at the port the peak as designed stays between 6.7 and 7.3 V.

Conclusions:
- U203 and U204 tolerate at most 6.5 V. D203 alone does not keep the peak below that,
  because it starts to conduct at 6.4 to 7.0 V. The charger U201 tolerates 28 V.
- A series resistor in the supply of U203 and U204 solves it. Not decided yet, see
  [board.md](board.md#open-points).
- The model is rough (cable and contact are assumed). The oscilloscope decides.

## Not simulated

| Circuit | Why |
|---|---|
| Charger U201, 3.3 V supply U202 | no model that ngspice can read is in the project; measured on the first board |
| SPI with R304, R305 and the display cable | cable and driver are not known well enough; the test with the display decides |
| RC filters of the joysticks, LED resistors, I²C pull-ups | a hand calculation is enough |

## Open

- ILIM current with the BQ24074 (no model): the values above come from
  KILIM and the datasheet, not from the simulation.
