---
doc: simulation
status: draft
user_edited: false
---
# Simulation

The simulations run on the real schematic (single source of truth), with
KiCad's simulator (ngspice). Simulation-only sources sit on the Power sheet
in the box "Simulation sources (not on PCB)" (V201 to V206); they are off the board and out
of the BOM. Parts without a model (ICs, connectors, crystal, coin cell) are
excluded from simulation. The saved analysis opens in KiCad's Simulator
(`main.wbk`).

## Models

Stored in `sim/models/` with source and licence notes.

| Part | Model | Source |
|---|---|---|
| Q202, Q204, Q205 (2N7002-7-F) | `N7002` | Diodes Inc. SPICE model, downloaded by the user (2026-12-06) |
| Q201, Q203 (DMP2045U-7) | `DMP2045U` | Diodes Inc. SPICE model, downloaded by the user (2026-12-06) |
| D201, D202 (onsemi 1N4148WS) | `1N4148WS` | Diodes Inc. model of the same type; onsemi publishes none. Used with the user's OK. One stray text line in the file was commented out. |

TPS63000 EN thresholds (TI datasheet, electrical characteristics): VIL 0.4 V
max, VIH 1.2 V min, input current 0.1 µA max (neglected).

## Soft-latch (J202, D201, D202, R212, C210, Q202)

Sources: V201 VSYS (DC), V202 +3V3 (DC), V203 button on BTN (PWL), V204
PWR_HOLD from the ESP32 (PWL). The saved analysis is a full on/off cycle:
press 100 ms at 0.1 s, PWR_HOLD high at 0.5 s, second press at 3.0 s, PWR_HOLD
low at 3.05 s, `.tran 1m 8`.

| Case | Result |
|---|---|
| Press 100 ms, VSYS 3.0 V | EN peak 2.58 V; EN stays above 1.2 V for 1.68 s after release |
| Press 100 ms, VSYS 4.2 V | EN peak 3.76 V; above 1.2 V for 2.51 s after release |
| Tap 20 ms, VSYS 3.0 V | EN peak 2.53 V; above 1.2 V for 1.64 s after release |
| Worst case: VSYS 3.0 V, C210 −20 % (17.6 µF), R212 −1 % | above 1.2 V for 1.33 s after release |
| Held by PWR_HOLD (3.3 V) | EN 2.87 V; during boot (PWR_HOLD at 0.5 s) EN min 2.25 V |
| Switch-off (PWR_HOLD low while pressed, release at 3.1 s) | EN < 1.2 V after 1.87 s, < 0.4 V after 4.28 s |
| BTN_N | 0.1 mV while pressed, 3.3 V idle |

Conclusions:
- Firmware must set PWR_HOLD within about 1.3 s after the button is
  released (worst case). The ESP32-S3 boots well within that.
- Switch-off is slow: EN passes the undefined range 1.2 V to 0.4 V over about
  2.4 s, and the datasheet gives no EN hysteresis. The 3.3 V rail may stutter
  while it switches off. Firmware should shut everything down (backlight off,
  deep sleep) before it drops PWR_HOLD. A hardware fix (faster discharge or a
  Schmitt trigger) is open.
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

## Open

- CC current detection (U203 MCP6562, U204 74LVC1G32): needs the Microchip and
  a 74LVC1G32 model.
