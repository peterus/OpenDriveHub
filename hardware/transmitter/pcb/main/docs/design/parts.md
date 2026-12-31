---
doc: parts
status: draft
user_edited: false
approved_at:
---
# Parts

Every part of the main PCB with its order number. Prices and stock change and are
not listed; check them when ordering. Numbers were checked at Mouser between
2026-12-05 and 2026-12-31.

## Main parts

| Ref | Part | Mouser | Role | Notes |
|---|---|---|---|---|
| U301 | ESP32-S3-WROOM-1U-N16R8 (Espressif) | 356-ESP32S3WM1UN16R8 | controller | [notes](../parts/ESP32-S3-WROOM-1U-N16R8/notes.md) |
| U201 | BQ24074RGTR (TI) | 595-BQ24074RGTR | charger with power path | [notes](../parts/BQ24074RGTR/notes.md) |
| U202 | TPS63000DRCR (TI) | 595-TPS63000DRCR | 3.3 V buck-boost | [notes](../parts/TPS63000DRCR/notes.md) |
| L201 | SRN3012BTA-2R2M (Bourns) | 652-SRN3012BTA-2R2M | 2.2 µH for U202 | own footprint; [notes](../parts/SRN3012BTA-2R2M/notes.md) |
| U203 | MCP6562T-E/SN (Microchip) | 579-MCP6562T-E/SN | comparator for the USB source | [notes](../parts/MCP6562T-E_SN/notes.md) |
| U204 | 74LVC1G32GW,125 (Nexperia) | 771-74LVC1G32GW-G | OR gate for the USB source | [notes](../parts/74LVC1G32GW/notes.md) |
| Q201, Q203 | DMP2045U-7 (Diodes) | 621-DMP2045U-7 | wrong polarity; battery divider switch | [notes](../parts/DMP2045U-7/notes.md) |
| Q202, Q204, Q205, Q206 | 2N7002-7-F (Diodes) | 621-2N7002-F | small switches | |
| U302 | USBLC6-2SC6Y (ST) | 511-USBLC6-2SC6Y | ESD protection of USB | [notes](../parts/USBLC6-2SC6/notes.md) use the datasheet of another maker |
| U501, U601, U701 | MCP23017-E/SO (Microchip) | 579-MCP23017-E/SO | inputs and LEDs of the controls | [notes](../parts/MCP23017/notes.md) |
| U602, U702 | ADS1115IDGST (TI) | 595-ADS1115IDGST | joystick axes | [notes](../parts/ADS1115/notes.md); the same chip on a full reel, ADS1115IDGSR, was out of stock |
| U401 | PCF85263AT/AJ (NXP) | 771-PCF85263AT/AJ | clock | [notes](../parts/PCF85263AT/notes.md) |
| Y401 | LFXTAL084885 (IQD) | 449-LFXTAL084885 | crystal 32.768 kHz, 6 pF | |
| BT401 | 500 (Keystone) | 534-500 | holder for CR1220 | [notes](../parts/500/notes.md); CR1220 is not on Keystone's list, check the fit |
| J201 | S2B-XH-A(LF)(SN) (JST) | 306-S2B-XH-ALFSN | battery | |
| J202, J501–J504, J611, J711 | B2B-XH-A(LF)(SN) (JST) | 306-B2BXHALFSNP | power button, nav keys, joystick buttons | |
| J601–J603, J608–J610, J701–J703, J708–J710 | B3B-XH-A(LF)(SN) (JST) | 306-B3BXHALFSNP | toggle switches, joystick axes | |
| J604–J606, J704–J706 | B4B-XH-A(LF)(SN) (JST) | 306-B4BXHALFSN | illuminated buttons | |
| J607, J707 | B5B-XH-A(LF)(SN) (JST) | 306-B5BXHALFSN | encoders | |
| J302 | GT-USB-7010ASV (G-Switch) | - | USB-C | only at LCSC/JLCPCB, C2988369; [notes](../parts/GT-USB-7010ASV/notes.md) |
| J402 | DM3AT-SF-PEJM5 (Hirose) | 798-DM3AT-SF-PEJM5 | microSD | |

## Small parts

Passives are 0805 for hand assembly; C210 is 1206. Thin film where accuracy
matters. Capacitors on VBUS are rated for 16 V or more.

| Refs | Value | Package | MPN (manufacturer) | Mouser |
|---|---|---|---|---|
| C201, C207, C212, C213, C303, C401, C402, C403, C501, C601–C605, C701–C705 | 100 nF, 100 V, X7R | 0805 | C0805C104K1RACTU (KEMET) | 80-C0805C104K1R |
| C211 | 10 nF, 50 V, X7R | 0805 | C0805C103K5RACTU (KEMET) | 80-C0805C103K5R |
| C202, C301 | 1 µF, 25 V, X7R | 0805 | C0805C105K3RACTU (KEMET) | 80-C0805C105K3R |
| C203, C204 | 4.7 µF, 16 V, X7R | 0805 | GRM21BR71C475KE51L (Murata) | 81-GRM21BR71C475KE1L |
| C205 | 2.2 pF, 50 V, C0G | 0805 | C0805C229C5GACTU (KEMET) | 80-C0805C229C5G |
| C206, C404 | 10 µF, 16 V, X5R | 0805 | GRM21BR61C106KE15L (Murata) | 81-GRM21BR61C106KE15 |
| C208, C209 | 10 µF, 16 V, X7S | 0805 | GRM21BC71C106KE11L (Murata) | 81-GRM21BC71C106KE1L |
| C210 | 22 µF, 16 V, X7R | 1206 | GRM31CZ71C226ME15L (Murata) | 81-GRM31CZ71C226ME5L |
| C302 | 22 µF, 16 V, X5R | 0805 | CL21A226MOQNNNE (Samsung) | 187-CL21A226MOQNNNE |
| R201, R202, R217 | 100 kΩ, 0.1 %, thin film | 0805 | ERA-6AEB104V (Panasonic) | 667-ERA-6AEB104V |
| R203 | 1.15 kΩ, 0.1 %, thin film | 0805 | ERA-6AEB1151V (Panasonic) | 667-ERA-6AEB1151V |
| R204 | 887 Ω, 0.1 %, thin film | 0805 | ERA-6AEB8870V (Panasonic) | 667-ERA-6AEB8870V |
| R209 | 1 MΩ, 1 %, thin film | 0805 | RT0805FRE071ML (Yageo) | 603-RT0805FRE071ML |
| R210 | 178 kΩ, 0.1 %, thin film | 0805 | ERA-6AEB1783V (Panasonic) | 667-ERA-6AEB1783V |
| R218 | 15.8 kΩ, 0.1 %, thin film | 0805 | ERA-6AEB1582V (Panasonic) | 667-ERA-6AEB1582V |
| R222 | 2.21 kΩ, 0.1 %, thin film | 0805 | ERA-6AEB2211V (Panasonic) | 667-ERA-6AEB2211V |
| R207, R208, R212, R214, R215, R216, R219, R220, R221, R224 | 100 kΩ, 1 % | 0805 | RC0805FR-07100KL (Yageo) | 603-RC0805FR-07100KL |
| R205, R213, R301, R403–R408, R503–R508, R601–R613, R621, R701–R713, R721 | 10 kΩ, 1 % | 0805 | RC0805FR-0710KL (Yageo) | 603-RC0805FR-0710KL |
| R206 | 68.1 kΩ, 1 % | 0805 | RC0805FR-0768K1L (Yageo) | 603-RC0805FR-0768K1L |
| R211, R225 | 100 Ω, 1 % | 0805 | RC0805FR-10100RL (Yageo) | 603-RC0805FR-10100RL |
| R223 | 220 Ω, 1 % | 0805 | RC0805FR-13220RL (Yageo) | 603-RC0805FR-13220RL |
| R302, R303 | 5.1 kΩ, 1 % | 0805 | RC0805FR-075K1L (Yageo) | 603-RC0805FR-075K1L |
| R304, R305 | 33 Ω, 1 % | 0805 | RC0805FR-0733RL (Yageo) | 603-RC0805FR-0733RL |
| R501, R502 | 2.2 kΩ, 1 % | 0805 | RC0805FR-072K2L (Yageo) | 603-RC0805FR-072K2L |
| R614–R616, R714–R716 | 270 Ω, 1 % | 0805 | RC0805FR-07270RL (Yageo) | 603-RC0805FR-07270RL |
| R617–R619, R717–R719 | 1 kΩ, 1 % | 0805 | RC0805FR-071KL (Yageo) | 603-RC0805FR-071KL |
| R401, R402 | 4.7 kΩ, 1 % | 0805 | RC0805FR-074K7L (Yageo) | 603-RC0805FR-074K7L |
| D201, D202 | 1N4148WS | SOD-323 | 1N4148WS (onsemi) | 512-1N4148WS |
| D203 | TVS 5 V, unidirectional | SOD-123F | SMF5.0A RQG (Taiwan Semiconductor) | 821-SMF5.0ARQG |
| J301, J303 | pin header 1x4, 2.54 mm; for tests only, DNP | THT | 61300411121 (Würth) | 710-61300411121 |
| J401 | JST GH 1x15, 1.25 mm, vertical | SMD | BM15B-GHS-TBT(LF)(SN) (JST) | 306-BM15BGHSTBTLFSNN |
| SW301, SW302 | push button (KMR2) | SMD | KMR221G LFS (C&K) | 611-KMR221G-LFS |

The effective output capacitance of U202 (C208, C209, C302) is estimated at 22 to
26 µF under bias; the datasheet asks for 15 µF.

## Not on the board

| Part | Type |
|---|---|
| Display | Waveshare 3.5inch Capacitive Touch LCD, SKU 29318 |
| Battery | 18650 pack 1S2P, 3.7 V, 5200 mAh, XH2.54-2P, 68 x 37 x 19 mm |
| Joystick, 2 x | JH-D400X-R4, [notes](../parts/JH-D400X-R4/notes.md) |

Display cable, 100 mm long, GH to GH, 15 wires, wired by
signal name: contact n of one housing to contact 16 - n of the other, see
[architecture.md](architecture.md#display-j401). The cable that comes with the
display ends in Dupont sockets and does not fit.

| Part | MPN | Mouser | Per cable |
|---|---|---|---|
| Housing | GHR-15V-S (JST) | 306-GHR-15V-S | 2 |
| Crimp contact | MINI-SSHL-002T-P0.2 (JST) | 306-MINISSHL002TP0.2 | 30 |
| Wire | AWG 30 to 26, insulation 0.76 to 1.0 mm | - | 15 |

JST also sells crimped wires (AGHGH28K51), but at 51 mm they are too short:
the cable is 100 mm long, see [decisions.md](decisions.md).
