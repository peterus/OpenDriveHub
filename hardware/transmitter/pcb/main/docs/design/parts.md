---
doc: parts
status: draft
user_edited: false
approved_at:
---
# Parts

## Key parts

Quelle der Baseline: BOM.md vom 2026-08-08 und Brief. Gilt nur, soweit neu bestätigt. Mouser-Daten (Preise in EUR, Stand 2026-11-05 bis 2026-11-14) über die Mouser-API. Stand 2026-11-14: Stromversorgung auf einen 1S2P-18650-Pack (3,7 V, 5200 mAh) umgestellt, Laden über USB-C.

| Role | MPN | Rationale | Status | Notes |
|---|---|---|---|---|
| MCU (Main) | ESP32-S3-WROOM-1U-N16R2 | U.FL-Antenne; Quad-PSRAM, GPIO35–37 bleiben frei | placed | U301; Mouser 356-ESP32S3WM1UN16R2, 727 auf Lager, ab 5,40 €; Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U`; [Notizen](../parts/ESP32-S3-WROOM-1U-N16R2/notes.md) |
| Akku-Pack | PALO 18650 1S2P, 3,7 V, 5200 mAh (Amazon) | ein Pack, XH2.54-2P, 68 × 37 × 19 mm, nach Händlerangabe mit Schutzschaltung | chosen | keine MPN; Angaben unverifiziert (Kapazität, Schutz-Abschaltspannungen, Polung des Steckers mit Multimeter prüfen) |
| Lader mit Power-Path | BQ24074RGTR (TI) | USB-C-Laden bei laufendem Sender, OUT 4,4 V bei USB, sonst Akku | placed | U201; Mouser 595-BQ24074RGTR, 5196 auf Lager, ab 2,08 €; ISET 887 Ω (etwa 1,0 A), TMR 68,1 kΩ (etwa 9,1 h), TS 10 kΩ fest, ITERM offen, CE an GND, EN1 = GND, EN2 = VSYS, CHG/PGOOD 100 kΩ Pull-up; **ILIM umschaltbar nach Quelle** (siehe Zeile USB-C-Stromerkennung): R203 1,15 kΩ in Reihe mit R222 2,21 kΩ, Q205 überbrückt R222; Quelle 1,5 A oder mehr: 1,15 kΩ (etwa 1,3 A), Standard-USB: 3,36 kΩ (etwa 0,45 A); Symbol `Battery_Management:BQ24074RGT`, Footprint `Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm`; [Notizen](../parts/BQ24074RGTR/notes.md) |
| 3,3-V-Buck-Boost (Main) | TPS63000DRCR (TI) | VIN 1,8–5,5 V, 3,3 V über FB-Teiler 1,0 MΩ / 178 kΩ, 1,8 A Schalter | placed | U202; Mouser 595-TPS63000DRCR, 7766 auf Lager, ab 2,30 €; Symbol `Regulator_Switching:TPS63000`, Footprint `Package_SON:Texas_DRC0010J_ThermalVias`; TPS63802 hat in KiCad kein Symbol; [Notizen](../parts/TPS63000DRCR/notes.md) |
| Induktivität Buck-Boost | SRN3012BTA-2R2M (Bourns) | 2,2 µH, 3,0 × 3,0 × 1,0 mm; Isat 2,4 A typ (Reserve etwa 20 % über der 2,0-A-Stromgrenze des TPS63000), Irms 2,9 A typ, DCR 75 mΩ typ / 90 mΩ max | placed | L201; Mouser 652-SRN3012BTA-2R2M, 13712 auf Lager, ab 0,258 €; Footprint vorläufig `Inductor_SMD:L_Taiyo-Yuden_NR-30xx` (Pads 0,8 × 2,7 mm; Bourns empfiehlt etwa 1,3 × 3,5 mm bei ±1,1 mm), **eigener Footprint nötig** vor dem Layout; [Notizen](../parts/SRN3012BTA-2R2M/notes.md) |
| Verpolschutz (Main) | DMP2035U-7 (Diodes) | P-FET im Akkupfad, Rds(on) max 45 mΩ bei −2,5 V (Vgs −3 V bei leerem Akku) | placed | Q201; Mouser 621-DMP2035U-7, 1905 auf Lager, ab 0,613 €; Vgs max ±10 V, Vds −20 V; Symbol `Transistor_FET:AO3401A` (Pins G=1, S=2, D=3), Footprint `Package_TO_SOT_SMD:SOT-23`; Gate an GND; [Notizen](../parts/DMP2035U-7/notes.md) |
| Soft-Latch Ein/Aus | NSR0530HT3G (onsemi), 2N7002-7-F (Diodes) | Taster auf EN des TPS63000, Halten über IO17 (PWR_HOLD), Tasterstatus an IO18 (BTN_N) | placed | D201/D202 (SOD-323, 30 V, 0,5 A; BAT54J ist bei Mouser nicht lieferbar), Q202; Mouser 863-NSR0530HT3G, 40847 auf Lager, 0,151 €; Mouser 621-2N7002-F, 198045 auf Lager, 0,186 €; R212 100 kΩ und C210 10 µF an PWR_EN (τ etwa 1 s, etwa 1 s Überbrückung für Boot und Watchdog-Reset, Aus-Tastendruck wirkt nach etwa 1–2 s), R213 100 kΩ an BTN, R214 100 kΩ Pull-up |
| Akku-Stecker | B2B-XH-A(LF)(SN) (JST) | XH 2-polig, Pack mit XH2.54-2P | placed | J201; Mouser 306-B2BXHALFSNP, 151154 auf Lager, ab 0,089 €; Footprint `Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical`; Buchse muss in die Akkubox schauen, an dieser Kante keine weiteren Anschlüsse |
| Taster-Stecker | B2B-XH-A(LF)(SN) (JST) | Taster extern per Kabel (Soft-Latch), ohne Polarität | placed | J202; liegt an einer anderen Kante als J201 |
| USB-C (Main) | GT-USB-7010ASV (G-Switch) | Nutzerwahl, 16P, SMD, Right-Angle | placed | J302; Symbol `Connector:USB_C_Receptacle_USB2.0_16P`, Footprint `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` (vom Nutzer bestätigt, passt); LCSC/JLCPCB C2988369, nicht bei Mouser gefunden; [Notizen](../parts/GT-USB-7010ASV/notes.md); TVS D203 SMF5.0A (SOD-123F) auf VBUS |
| RTC (Main) | PCF85263AT/AJ (NXP) | SO-8, Quarz 32,768 kHz (Last intern 6/7/12,5 pF wählbar), Batterie-Umschaltung eingebaut, 0x51, 320 nA | placed | U401; Mouser 771-PCF85263AT/AJ, 154761 auf Lager, ab 1,30 €; Symbol `Timer_RTC:PCF85263AT`, Footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`; C401/C403 100 nF; INTA unbenutzt (Standard nach Reset: 32,768 kHz); [Notizen](../parts/PCF85263AT/notes.md); Alternative MCP7940N-I/SN (Mouser 579-MCP7940N-I/SN, ab 0,731 €, [Notizen](../parts/MCP7940N/notes.md)) |
| Quarz RTC | LFXTAL084885 (IQD) | 32,768 kHz, 6 pF, 3,2 × 1,5 mm | placed | Y401; Mouser 449-LFXTAL084885, 32845 auf Lager, ab 0,783 €; Footprint `Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm`; Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF) |
| Batteriehalter RTC | Keystone 500 (12 mm, THT) | CR1220 | placed | BT401; Mouser 534-500, 33911 auf Lager, ab 1,27 €; Footprint `Battery:BatteryHolder_Keystone_500` passt bei Abstand (9,98 mm) und Bohrung (1,0 mm); Keystone nennt als Zellen BR1212, CR1216, CL1220 und CR1225 (CR1220 nicht ausdrücklich, Passform prüfen); Pad 1 = Plus nicht belegt |
| USB-ESD | USBLC6-2SC6 (ST) | Schutz D+/D−, Pin 5 an VBUS | placed | U302; Mouser 511-USBLC6-2SC6, 168029 auf Lager, ab 0,464 €; SOT-23-6; Werte aus Slkor-Datenblatt (Rev.1), ST-Datenblatt nicht geprüft; [Notizen](../parts/USBLC6-2SC6/notes.md) |
| Antenne | U.FL | 2,4 GHz extern | candidate | am Modul integriert (-1U), kein eigenes Symbol |
| Display / Touch | ST7796 / FT6236 | Platzhalter-Header | placed | J401 1x14; Pin 13 (Touch-RST) teilt sich TFT_RST (IO21); Pin 14 = GND (Platzhalter) |
| microSD | Hirose DM3AT-SF-PEJM5 (Footprint) | geteilter SPI2 | placed | J402; Nutzer hat funktionierendes Symbol und Footprint, wird später getauscht (Standard-Symbol und Footprint sind Platzhalter) |
| Link-Stecker (Main) | JST B5B-XH-A | 3V3, GND, SDA, SCL, /INT | placed | J501 |
| Element-Stecker (IO) | JST-XH (B2B/B3B/B4B/B5B-XH-A) | Nutzer hat XH vorrätig; crimpbar, polarisiert | chosen | 25 Stück: 2-, 3-, 4-, 5-polig |
| Digital-Expander (IO) | MCP23017-E/SO | 16 I/O, /INT; 3 Stück für 35 I/O | candidate | [Notizen](../parts/MCP23017/notes.md); GPA7/GPB7 nur Ausgang; `Interface_Expansion:MCP23017x-x-SO` |
| ADC (IO) | ADS1115IDGSR | 4 Kanäle, 16 Bit; 2 Stück für 6 Achsen | candidate | [Notizen](../parts/ADS1115/notes.md); `Analog_ADC:ADS1115IDGS`, `Package_SO:TSSOP-10_3x3mm_P0.5mm`; Mouser 595-ADS1115IDGSR (nicht geprüft) |
| Joystick | JH-D400X-R4 | Vorgabe, Poti 10 kΩ, mit Taster | chosen | [Notizen](../parts/JH-D400X-R4/notes.md); kein Footprint nötig |
| Bedienelemente | Kippschalter, beleuchtete Taster, Tact, EC11 | Panel-Montage, per Kabel | chosen | kein Footprint; Details im Brief (§4) |
| 3,3-V-Buck | TPS62933FDRLR | 2S-Konzept, durch TPS63000 ersetzt (1S-Pack braucht Buck-Boost) | rejected | war U201, hat der Nutzer vorrätig; [Notizen](../parts/TPS62933FDRLR/notes.md) |
| Induktivität Buck | SRP7028A-4R7M | gehörte zum TPS62933F | rejected | [Notizen](../parts/SRP7028A-4R7M/notes.md) |
| Induktivität Buck-Boost (alt) | SRN3015BTA-2R2M (Bourns) | Isat nur 2,1 A typ, knapp über der 2,0-A-Stromgrenze des TPS63000; ersetzt durch SRN3012BTA-2R2M | rejected | war L201; Mouser 652-SRN3015BTA-2R2M, 13671 auf Lager, ab 0,355 €; 3 × 3 × 1,3 mm, Irms 2,5 A, DCR 72 mΩ max; [Notizen](../parts/SRN3015BTA-2R2M/notes.md) |
| Speisedioden | SS24 | Power-Path-Lader mischt USB und Akku selbst | rejected | waren D201/D202 |
| Akku-Stecker XT30 | XT30PW-M | 2S-LiPo entfällt, Pack hat XH | rejected | |
| P-FET SI2369BDS | SI2369BDS-T1-GE3 | Rds(on) nur bei −4,5/−10 V spezifiziert, bei −3 V etwa 0,2 Ω (Schätzung) | rejected | ersetzt durch DMP2035U-7; [Notizen](../parts/SI2369BDS-T1-GE3/notes.md) |
| Charger BQ25798/IP5389 | BQ25798RQMR / IP5389 | zu komplex, durch BQ24074 ersetzt | rejected | |
| Schottky BAT54J | BAT54J,115 | bei Mouser nicht lieferbar (Lieferzeit 365 Tage) | rejected | ersetzt durch NSR0530HT3G |
| Audio | MAX98357AETE+T | in V1 weggelassen | rejected | evtl. später |
| Balancer-Anschluss | JST-XH 3-polig | wird nicht gebraucht | rejected | |
| I²C-Mux | TCA9548APWR | Module entfallen | rejected | |
| Modul-I/O-Expander | PCF8574A | Module entfallen | rejected | durch MCP23017 ersetzt |
| Modul-Sockets | JST-XH 5-polig ×8 | Module entfallen | rejected | |
| RTC DS3231SN | DS3231SN# | kein eigenes KiCad-Symbol | rejected | |
| RTC DS3231MZ+ | DS3231MZ+ | ±5 ppm | rejected | etwa 13 € bei Mouser, durch PCF85263AT ersetzt |
| P-FET AO3401A | AO3401A | Verpolschutz | rejected | bei Mouser nicht gelistet |
| Buck PFM | TPS62933DRLR | hat der Nutzer nicht | rejected | |
| USB-C-Stromerkennung (CC) | MCP6562T-E/SN (Microchip), 74LVC1G32GW,125 (Nexperia) | Rp am CC erkennen und ILIM des BQ24074 zwischen etwa 0,45 A und 1,3 A umschalten | placed | U203, U204; Mouser 579-MCP6562T-E/SN, 10812 auf Lager, 0,666 €; Mouser 771-74LVC1G32GW-G, 160858 auf Lager, 0,089 €; Symbole `Comparator:MCP6562` (SOIC-8) und `74xGxx:74LVC1G32` (`Package_TO_SOT_SMD:SOT-353_SC-70-5`); R219/R220 100 kΩ, R217 100 kΩ / R218 15,8 kΩ, R221 100 kΩ, R222 2,21 kΩ, Q205 2N7002-7-F; MCP6562-Datenblatt nicht geladen, Werte unverifiziert |
| Schaltbarer Akku-Teiler | DMP2035U-7 (Q203), 2N7002-7-F (Q204) | High-Side-Schalter für R201 mit IO47 (VBAT_MEAS_EN) | placed | R215/R216 100 kΩ; spart den Teilerstrom (etwa 21 µA) bei ausgeschaltetem Sender und verhindert Rückspeisung über IO1 |

## Open points

### Recherchiert (Notizen vorhanden)
ESP32-S3-WROOM-1U-N16R2, BQ24074RGTR, TPS63000DRCR, DMP2035U-7, SRN3012BTA-2R2M, PCF85263AT, USBLC6-2SC6, GT-USB-7010ASV, ADS1115, MCP23017, JH-D400X-R4 (unter `docs/parts/<MPN>/notes.md`). Verworfene Teile mit Notizen: SRN3015BTA-2R2M, TPS62933FDRLR, SRP7028A-4R7M, SI2369BDS-T1-GE3, DS3231SN.

### KiCad-Bibliothek geprüft
- ESP32: Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U` (41 Pads) vorhanden.
- BQ24074: `Battery_Management:BQ24074RGT` mit `Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm`.
- TPS63000: `Regulator_Switching:TPS63000` mit `Package_SON:Texas_DRC0010J_ThermalVias`. TPS63802 hat kein KiCad-Symbol.
- DMP2035U-7: Symbol `Transistor_FET:AO3401A` (G=1, S=2, D=3), `Package_TO_SOT_SMD:SOT-23`.
- L201 SRN3012BTA-2R2M: kein passender KiCad-Footprint; vorläufig `Inductor_SMD:L_Taiyo-Yuden_NR-30xx`, eigener Footprint nach dem Bourns-Land-pattern vor dem Layout.
- MCP23017: `Interface_Expansion:MCP23017x-x-SO` mit `Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm` vorhanden.
- ADS1115: `Analog_ADC:ADS1115IDGS` mit `Package_SO:TSSOP-10_3x3mm_P0.5mm` (der KiCad-Footprint verweist auf das ADS1115-Datenblatt).
- USB-C: `Connector:USB_C_Receptacle_USB2.0_16P` mit `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` (vom Nutzer bestätigt).

### Offen
- Induktivität L201 SRN3012BTA-2R2M: Isat 2,4 A typ. (nur typisch angegeben) hat etwa 20 % Reserve über der Stromgrenze des TPS63000 (2,0 A max.); eigenen Footprint nach dem Bourns-Land-pattern (etwa 1,3 × 3,5 mm Pads bei ±1,1 mm, aus der Zeichnung gelesen, prüfen) vor dem Layout anlegen; bis dahin NR-30xx. Alternative mit mehr Reserve: SRP3012TA-2R2M (Isat 3,4 A, Land pattern unklar, kein KiCad-Footprint).
- MCP6562 (U203): Datenblatt nicht geladen, keine Notizen; Eingangsbereich, Hysterese, Eingangsschutz und Pinbelegung prüfen.
- Taster für J202 (Ein/Aus, extern): Typ und MPN offen, nur Gehäuseseite.
- Akku-Pack: Kapazität, Schutz, Polung des XH-Steckers unverifiziert; Passform in der Akkubox prüfen.
- Joystick-Aderzahl und Stecker; Display-Modul und Header.
- LED-Typ der beleuchteten Taster.
- MPN der Taster, Schalter, Drehgeber (nur für die Gehäuseseite, kein Footprint nötig).
