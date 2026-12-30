---
doc: parts
status: draft
user_edited: false
approved_at:
---
# Parts

## Key parts

Quelle der Baseline: BOM.md vom 2026-08-08 (gelöscht 2026-12-05, veraltet) und Brief. Gilt nur, soweit neu bestätigt. Mouser-Daten (Preise in EUR, Stand 2026-11-05 bis 2026-11-14) über die Mouser-API. Stand 2026-11-14: Stromversorgung auf einen 1S2P-18650-Pack (3,7 V, 5200 mAh) umgestellt, Laden über USB-C.

| Role | MPN | Rationale | Status | Notes |
|---|---|---|---|---|
| MCU (Main) | ESP32-S3-WROOM-1U-N16R8 | U.FL-Antenne; 16 MB Flash, 8 MB Octal-PSRAM (belegt GPIO35–37 intern) | placed | U301; Mouser 356-ESP32S3WM1UN16R8, 6549 auf Lager, 6,00 € (2026-12-08); vorher N16R2 (2 MB Quad-PSRAM), gleiches Gehäuse und gleiche Pinbelegung; Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U`; [Notizen](../parts/ESP32-S3-WROOM-1U-N16R2/notes.md) |
| Akku-Pack | PALO 18650 1S2P, 3,7 V, 5200 mAh (Amazon) | ein Pack, XH2.54-2P, 68 × 37 × 19 mm, nach Händlerangabe mit Schutzschaltung | chosen | keine MPN; Angaben unverifiziert (Kapazität, Schutz-Abschaltspannungen, Polung des Steckers mit Multimeter prüfen) |
| Lader mit Power-Path | BQ24074RGTR (TI) | USB-C-Laden bei laufendem Sender, OUT 4,4 V bei USB, sonst Akku | placed | U201; Mouser 595-BQ24074RGTR, 5196 auf Lager, ab 2,08 €; ISET 887 Ω (etwa 1,0 A), TMR 68,1 kΩ (etwa 9,1 h), TS 10 kΩ fest, ITERM offen, CE an GND, EN1 = GND, EN2 = VSYS, CHG/PGOOD 100 kΩ Pull-up; **ILIM umschaltbar nach Quelle** (siehe Zeile USB-C-Stromerkennung): R203 1,15 kΩ in Reihe mit R222 2,21 kΩ, Q205 überbrückt R222; Quelle 1,5 A oder mehr: 1,15 kΩ (etwa 1,40 A typ., KILIM 1610 AΩ), Standard-USB: 3,36 kΩ (etwa 0,45 A); Symbol `Battery_Management:BQ24074RGT`, Footprint `Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm`; [Notizen](../parts/BQ24074RGTR/notes.md) |
| 3,3-V-Buck-Boost (Main) | TPS63000DRCR (TI) | VIN 1,8–5,5 V, 3,3 V über FB-Teiler 1,0 MΩ / 178 kΩ, 1,8 A Schalter | placed | U202; Mouser 595-TPS63000DRCR, 7766 auf Lager, ab 2,30 €; Symbol `Regulator_Switching:TPS63000`, Footprint `Package_SON:Texas_DRC0010J_ThermalVias`; TPS63802 hat in KiCad kein Symbol; [Notizen](../parts/TPS63000DRCR/notes.md) |
| Induktivität Buck-Boost | SRN3012BTA-2R2M (Bourns) | 2,2 µH, 3,0 × 3,0 × 1,0 mm; Isat 2,4 A typ (Reserve etwa 20 % über der 2,0-A-Stromgrenze des TPS63000), Irms 2,9 A typ, DCR 75 mΩ typ / 90 mΩ max | placed | L201; Mouser 652-SRN3012BTA-2R2M, 13712 auf Lager, ab 0,258 €; Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` (Pads 1,3 × 3,5 mm bei ±1,1 mm nach dem Bourns-Land-pattern); [Notizen](../parts/SRN3012BTA-2R2M/notes.md) |
| Verpolschutz (Main) | DMP2045U-7 (Diodes) | P-FET im Akkupfad, Rds(on) max 58 mΩ bei −2,5 V (Vgs −3 V bei leerem Akku) | placed | Q201; Mouser 621-DMP2045U-7, 186 k auf Lager (2026-12-05), ab 0,391 €; Vgs max ±8 V, Vds −20 V; ersetzt DMP2035U-7 (0 auf Lager); Symbol `Transistor_FET:AO3401A` (Pins G=1, S=2, D=3), Footprint `Package_TO_SOT_SMD:SOT-23`; Gate an GND; [Notizen](../parts/DMP2045U-7/notes.md) |
| Soft-Latch Ein/Aus | 1N4148WS (onsemi), 2N7002-7-F (Diodes) | Taster auf EN des TPS63000, Halten über IO17 (PWR_HOLD), Tasterstatus an IO18 (BTN_N) | placed | D201/D202 Si-Schaltdiode SOD-323 (100 V, 150 mA, IR im nA-Bereich; ersetzt NSR0530HT3G wegen Leckstrom bei Wärme, Review 2026-12-05); Mouser 512-1N4148WS, 257503 auf Lager (2026-12-05); Q202 Mouser 621-2N7002-F, 809101 auf Lager; **Abschalten per Firmware:** IO38 (PWR_OFF) schaltet Q206 (2N7002-7-F), der C210 über R223 220 Ω entlädt (τ ≈ 4,8 ms), R224 100 kΩ hält Q206 beim Boot aus; R212 100 kΩ und C210 22 µF (GRM31CZ71C226ME15L, X7R, 16 V, 1206) an PWR_EN (τ = 2,2 s nominal, Haltezeit mindestens etwa 1,2 s), R213 10 kΩ an BTN, R214 100 kΩ Pull-up |
| Akku-Stecker | S2B-XH-A(LF)(SN) (JST) | XH 2-polig liegend, Pack mit XH2.54-2P | placed | J201; Mouser 306-S2B-XH-ALFSN, 51794 auf Lager (2026-12-05); Footprint `Connector_JST:JST_XH_S2B-XH-A_1x02_P2.50mm_Horizontal` (Entscheidung 2026-12-01); Buchse muss in die Akkubox schauen, an dieser Kante keine weiteren Anschlüsse |
| Taster-Stecker | B2B-XH-A(LF)(SN) (JST) | Taster extern per Kabel (Soft-Latch), ohne Polarität | placed | J202; Mouser 306-B2BXHALFSNP, 134191 auf Lager (2026-12-05); liegt an einer anderen Kante als J201 |
| USB-C (Main) | GT-USB-7010ASV (G-Switch) | Nutzerwahl, 16P, SMD, Right-Angle | placed | J302; Symbol `Connector:USB_C_Receptacle_USB2.0_16P`, Footprint `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` (vom Nutzer bestätigt, passt); LCSC/JLCPCB C2988369, nicht bei Mouser gefunden; [Notizen](../parts/GT-USB-7010ASV/notes.md); TVS D203 SMF5.0A (SOD-123F) auf VBUS |
| RTC (Main) | PCF85263AT/AJ (NXP) | SO-8, Quarz 32,768 kHz (Last intern 6/7/12,5 pF wählbar), Batterie-Umschaltung eingebaut, 0x51, 320 nA | placed | U401; Mouser 771-PCF85263AT/AJ, 154761 auf Lager, ab 1,30 €; Symbol `Timer_RTC:PCF85263AT`, Footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`; C401/C403 100 nF; INTA unbenutzt (Standard nach Reset: 32,768 kHz); [Notizen](../parts/PCF85263AT/notes.md); Alternative MCP7940N-I/SN (Mouser 579-MCP7940N-I/SN, ab 0,731 €, [Notizen](../parts/MCP7940N/notes.md)) |
| Quarz RTC | LFXTAL084885 (IQD) | 32,768 kHz, 6 pF, 3,2 × 1,5 mm | placed | Y401; Mouser 449-LFXTAL084885, 32845 auf Lager, ab 0,783 €; Footprint `Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm`; Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF) |
| Batteriehalter RTC | Keystone 500 (12 mm, THT) | CR1220 | placed | BT401; Mouser 534-500, 33911 auf Lager, ab 1,27 €; Footprint `Battery:BatteryHolder_Keystone_500` passt bei Abstand (9,98 mm) und Bohrung (1,0 mm); Keystone nennt als Zellen BR1212, CR1216, CL1220 und CR1225 (CR1220 nicht ausdrücklich, Passform prüfen); Pad 1 = Plus nicht belegt |
| USB-ESD | USBLC6-2SC6Y (ST) | Schutz D+/D−, Pin 5 an VBUS | placed | U302; Mouser 511-USBLC6-2SC6Y, 86607 auf Lager (2026-12-30; USBLC6-2SC6 bei Mouser 0, 175 Tage); Automotive-Variante, gleiches Gehäuse und gleiche Pinbelegung; SOT-23-6; Werte aus Slkor-Datenblatt (Rev.1), ST-Datenblatt nicht geprüft; [Notizen](../parts/USBLC6-2SC6/notes.md) |
| Antenne | U.FL | 2,4 GHz extern | candidate | am Modul integriert (-1U), kein eigenes Symbol |
| Display / Touch | Waveshare 3.5inch Capacitive Touch LCD (SKU 29318; ST7796S / FT6336U, IPS 480×320) | Modul, nicht auf der PCB | gewählt | an J401 (JST GH 15-polig); Bezug bei Waveshare, etwa 19 $ (nicht bei Mouser); das beigelegte GH1.25-Kabel endet auf Dupont-Buchsen und passt nicht, Kabel selbst crimpen (siehe Display-Kabel) |
| microSD | DM3AT-SF-PEJM5 (Hirose) | geteilter SPI2 | placed | J402; Mouser 798-DM3AT-SF-PEJM5, 83734 auf Lager (2026-12-05); 10 kΩ Pull-ups R403–R407 an CS, CMD, DAT0, DAT1, DAT2, C402 100 nF + C404 10 µF an VDD; Nutzer hat funktionierendes Symbol und Footprint, wird später getauscht (Standard-Symbol ist Platzhalter) |
| Link-Stecker (Main) | B5B-XH-A(LF)(SN) (JST) | 3V3, GND, SDA, SCL, /INT | placed | J501; Mouser 306-B5BXHALFSN, 27622 auf Lager (2026-12-05) |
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
| P-FET SI2369BDS | SI2369BDS-T1-GE3 | Rds(on) nur bei −4,5/−10 V spezifiziert, bei −3 V etwa 0,2 Ω (Schätzung) | rejected | ersetzt durch DMP2035U-7, später DMP2045U-7; [Notizen](../parts/SI2369BDS-T1-GE3/notes.md) |
| Charger BQ25798/IP5389 | BQ25798RQMR / IP5389 | zu komplex, durch BQ24074 ersetzt | rejected | |
| Schottky BAT54J | BAT54J,115 | bei Mouser nicht lieferbar (Lieferzeit 365 Tage) | rejected | ersetzt durch NSR0530HT3G, dann durch 1N4148WS |
| Schottky NSR0530HT3G | NSR0530HT3G (onsemi) | Leckstrom 10 µA max bei 25 °C, bei 85 °C 30–100-mal höher; hebt BTN über R213 bis zur Gate-Schwelle von Q202 (falscher Tastendruck) | rejected | war D201/D202, ersetzt durch 1N4148WS (Review 2026-12-05) |
| Audio | MAX98357AETE+T | in V1 weggelassen | rejected | evtl. später |
| Balancer-Anschluss | JST-XH 3-polig | wird nicht gebraucht | rejected | |
| I²C-Mux | TCA9548APWR | Module entfallen | rejected | |
| Modul-I/O-Expander | PCF8574A | Module entfallen | rejected | durch MCP23017 ersetzt |
| Modul-Sockets | JST-XH 5-polig ×8 | Module entfallen | rejected | |
| RTC DS3231SN | DS3231SN# | kein eigenes KiCad-Symbol | rejected | |
| RTC DS3231MZ+ | DS3231MZ+ | ±5 ppm | rejected | etwa 13 € bei Mouser, durch PCF85263AT ersetzt |
| P-FET AO3401A | AO3401A | Verpolschutz | rejected | bei Mouser nicht gelistet |
| Buck PFM | TPS62933DRLR | hat der Nutzer nicht | rejected | |
| USB-C-Stromerkennung (CC) | MCP6562T-E/SN (Microchip), 74LVC1G32GW,125 (Nexperia) | Rp am CC erkennen und ILIM des BQ24074 zwischen etwa 0,45 A und 1,3 A umschalten | placed | U203, U204; Mouser 579-MCP6562T-E/SN, 10812 auf Lager, 0,666 €; Mouser 771-74LVC1G32GW-G, 160858 auf Lager, 0,089 €; Symbole `Comparator:MCP6562` (SOIC-8) und `74xGxx:74LVC1G32` (`Package_TO_SOT_SMD:SOT-353_SC-70-5`); R219/R220 100 kΩ, R217 100 kΩ / R218 15,8 kΩ, R221 100 kΩ, R222 2,21 kΩ, Q205 2N7002-7-F; MCP6562-Datenblatt DS20002139E geprüft (decisions.md 2026-11-14) |
| Schaltbarer Akku-Teiler | DMP2045U-7 (Q203), 2N7002-7-F (Q204) | High-Side-Schalter für R201 mit IO47 (VBAT_MEAS_EN) | placed | R215/R216 100 kΩ; spart den Teilerstrom (etwa 21 µA) bei ausgeschaltetem Sender und verhindert Rückspeisung über IO9 |

## Passives and small parts (MPN, Stand 2026-12-05)

Kauf bei Mouser, Bestückung selbst (Heizplatte und Schablone). Nummern und Lagerstand am 2026-12-05 mit eigenem Mouser-API-Key geprüft (Werte gerundet). Alle normalen Passive in 0805 (Handlöten, Vorrat zuhause), 1206 nur wo Wert oder Spannung es verlangen (C210). Dünnschicht (0,1 % bzw. 1 %) dort, wo die Genauigkeit zählt (ISET, ILIM, FB-Teiler, VREF_CC, Akku-Messteiler).

| Refs | Wert | Bauform | MPN (Hersteller) | Mouser | Lager |
|---|---|---|---|---|---|
| C201, C207, C212, C213, C303, C401, C402, C403 | 100 nF, 100 V, X7R | 0805 | C0805C104K1RACTU (KEMET) | 80-C0805C104K1R | 587 k |
| C211 | 10 nF, 50 V, X7R | 0805 | C0805C103K5RACTU (KEMET) | 80-C0805C103K5R | 1.04 M |
| C202, C301 | 1 µF, 25 V, X7R | 0805 | C0805C105K3RACTU (KEMET) | 80-C0805C105K3R | 507 k |
| C203, C204 | 4,7 µF, 16 V, X7R | 0805 | GRM21BR71C475KE51L (Murata) | 81-GRM21BR71C475KE1L | 382 k |
| C205 | 2,2 pF, 50 V, C0G | 0805 | C0805C229C5GACTU (KEMET) | 80-C0805C229C5G | 1,4 k |
| C206, C404 | 10 µF, 16 V, X5R | 0805 | GRM21BR61C106KE15L (Murata) | 81-GRM21BR61C106KE15 | 2,4 Mio. |
| C208, C209 | 10 µF, 16 V, X7S | 0805 | GRM21BC71C106KE11L (Murata) | 81-GRM21BC71C106KE1L | 2,5 k |
| C210 | 22 µF, 16 V, X7R | 1206 | GRM31CZ71C226ME15L (Murata) | 81-GRM31CZ71C226ME5L | 79 k |
| C302 | 22 µF, 16 V, X5R | 0805 | CL21A226MOQNNNE (Samsung) | 187-CL21A226MOQNNNE | 290 k |
| R201, R202, R217 | 100 kΩ, 0,1 %, Dünnschicht | 0805 | ERA-6AEB104V (Panasonic) | 667-ERA-6AEB104V | 458 k |
| R203 | 1,15 kΩ, 0,1 %, Dünnschicht | 0805 | ERA-6AEB1151V (Panasonic) | 667-ERA-6AEB1151V | 1,4 k |
| R204 | 887 Ω, 0,1 %, Dünnschicht | 0805 | ERA-6AEB8870V (Panasonic) | 667-ERA-6AEB8870V | 2,1 k |
| R209 | 1 MΩ, 1 %, Dünnschicht | 0805 | RT0805FRE071ML (Yageo) | 603-RT0805FRE071ML | 16 k |
| R210 | 178 kΩ, 0,1 %, Dünnschicht | 0805 | ERA-6AEB1783V (Panasonic) | 667-ERA-6AEB1783V | 4,8 k |
| R218 | 15,8 kΩ, 0,1 %, Dünnschicht | 0805 | ERA-6AEB1582V (Panasonic) | 667-ERA-6AEB1582V | 10 k |
| R222 | 2,21 kΩ, 0,1 %, Dünnschicht | 0805 | ERA-6AEB2211V (Panasonic) | 667-ERA-6AEB2211V | 13 k |
| R207, R208, R212, R214, R215, R216, R219, R220, R221, R224 | 100 kΩ, 1 % | 0805 | RC0805FR-07100KL (Yageo) | 603-RC0805FR-07100KL | 1,4 Mio. |
| R205, R213, R301, R403–R408, R503 | 10 kΩ, 1 % | 0805 | RC0805FR-0710KL (Yageo) | 603-RC0805FR-0710KL | 4,2 Mio. |
| R206 | 68,1 kΩ, 1 % | 0805 | RC0805FR-0768K1L (Yageo) | 603-RC0805FR-0768K1L | 48 k |
| R211 | 100 Ω, 1 % | 0805 | RC0805FR-10100RL (Yageo) | 603-RC0805FR-10100RL | 41 k (2026-12-30; RC0805FR-07100RL bei Mouser 0, 112 Tage) |
| R223 | 220 Ω, 1 % | 0805 | RC0805FR-13220RL (Yageo) | 603-RC0805FR-13220RL | 49 k |
| R302, R303 | 5,1 kΩ, 1 % | 0805 | RC0805FR-075K1L (Yageo) | 603-RC0805FR-075K1L | 120 k |
| R401, R402, R501, R502 | 4,7 kΩ, 1 % | 0805 | RC0805FR-074K7L (Yageo) | 603-RC0805FR-074K7L | 162 k |
| D201, D202 | 1N4148WS | SOD-323 | 1N4148WS (onsemi) | 512-1N4148WS | 258 k |
| D203 | TVS 5 V uni | SOD-123F | SMF5.0A RQG (Taiwan Semiconductor) | 821-SMF5.0ARQG | 5,8 k |
| J301 | Stiftleiste 1x4, 2,54 mm | THT | 61300411121 (Würth) | 710-61300411121 | 111 k |
| J401 | JST GH 1x15, 1,25 mm, stehend | SMD | BM15B-GHS-TBT(LF)(SN) (JST) | 306-BM15BGHSTBTLFSNN | 3,4 k |
| SW301, SW302 | Taster SMD (KMR2) | SMD | KMR221G LFS (C&K) | 611-KMR221G-LFS | 36 k |

Hinweise:
- Effektive Ausgangskapazität des TPS63000 (Ziel ≥ 15 µF, SLVS520C 8.2.2.3.2): C208/C209 (2 × 10 µF X7S 0805, bei 3,3 V etwa 6–7 µF je Stück) plus C302 (22 µF X5R 0805, bei 3,3 V etwa 10–12 µF) liegen zusammen bei etwa 22–26 µF (Schätzung aus typischen DC-Bias-Kurven, nicht gemessen).
- VBUS-Kondensatoren C202 (25 V), C212/C213 (100 V) sind ≥ 16 V.
- Q201, Q203: DMP2035U-7 war am 2026-12-05 bei Mouser 0 auf Lager; ersetzt durch DMP2045U-7 (gleicher Hersteller, gleiche Pinbelegung SOT-23 G/S/D, 186 k auf Lager). Q201 bei 3,0 V Akku und 2 A: etwa 0,14 V Abfall, 0,28 W.
- USB-C J302 (GT-USB-7010ASV) gibt es weiterhin nur beim Fab (bekannte Ausnahme).

## Display-Kabel (Zubehör, nicht auf der PCB)

GH auf GH, 15-polig, Pin 1 auf Pin 1 (gleichsinnig), Ziel ≤ 50 mm. Das beigelegte Waveshare-Kabel endet auf Dupont-Buchsen und passt nicht. Crimpwerkzeug und Kontakte kommen als Set (Amazon) vom Nutzer.

| Teil | MPN | Mouser | Menge je Kabel | Stand 2026-12-08 |
|---|---|---|---|---|
| Gehäuse | GHR-15V-S (JST) | 306-GHR-15V-S | 2 | 0,16 €, 3,5 k auf Lager |
| Fertig gecrimpte Ader GH–GH, 51 mm (2"), 28 AWG | AGHGH28K51 (JST) | 306-AGHGH28K51 | 15 | 0,38 €, 24 k auf Lager; ohne Crimpen, nur einclipsen |
| oder Crimpkontakt GH | MINI-SSHL-002T-P0.2 (JST, lose Menge von SSHL-002T-P0.2) | 306-MINISSHL002TP0.2 | 30 | 0,19 € ab 25, 90 k auf Lager |
| und Litze | AWG 30 bis 26, Isolation Ø 0,76 bis 1,0 mm (JST eGH) | – | 15 Adern | normales Flachbandkabel 1,27 mm ist dafür zu breit je Ader |

## Open points

### Recherchiert (Notizen vorhanden)
ESP32-S3-WROOM-1U-N16R2 (gilt auch für N16R8, außer PSRAM und GPIO35–37), BQ24074RGTR, TPS63000DRCR, DMP2045U-7, SRN3012BTA-2R2M, PCF85263AT, USBLC6-2SC6, GT-USB-7010ASV, ADS1115, MCP23017, JH-D400X-R4 (unter `docs/parts/<MPN>/notes.md`). Verworfene Teile mit Notizen: SRN3015BTA-2R2M, TPS62933FDRLR, SRP7028A-4R7M, SI2369BDS-T1-GE3, DS3231SN, DMP2035U-7 (nicht lieferbar).

### KiCad-Bibliothek geprüft
- ESP32: Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U` (41 Pads) vorhanden.
- BQ24074: `Battery_Management:BQ24074RGT` mit `Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm`.
- TPS63000: `Regulator_Switching:TPS63000` mit `Package_SON:Texas_DRC0010J_ThermalVias`. TPS63802 hat kein KiCad-Symbol.
- DMP2045U-7: Symbol `Transistor_FET:AO3401A` (G=1, S=2, D=3), `Package_TO_SOT_SMD:SOT-23`.
- L201 SRN3012BTA-2R2M: kein passender KiCad-Footprint; eigener Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` nach dem Bourns-Land-pattern.
- MCP23017: `Interface_Expansion:MCP23017x-x-SO` mit `Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm` vorhanden.
- ADS1115: `Analog_ADC:ADS1115IDGS` mit `Package_SO:TSSOP-10_3x3mm_P0.5mm` (der KiCad-Footprint verweist auf das ADS1115-Datenblatt).
- USB-C: `Connector:USB_C_Receptacle_USB2.0_16P` mit `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` (vom Nutzer bestätigt).

### Offen
- Induktivität L201 SRN3012BTA-2R2M: Isat 2,4 A typ. (nur typisch angegeben) hat etwa 20 % Reserve über der Stromgrenze des TPS63000 (2,0 A max.). Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` ist zugeordnet. Alternative mit mehr Reserve: SRP3012TA-2R2M (Isat 3,4 A, Land pattern unklar, kein KiCad-Footprint).
- MCP6562 (U203): erledigt, Datenblatt DS20002139E geprüft (decisions.md, 2026-11-14).
- Taster für J202 (Ein/Aus, extern): Typ und MPN offen, nur Gehäuseseite.
- Akku-Pack: Kapazität, Schutz, Polung des XH-Steckers unverifiziert; Passform in der Akkubox prüfen.
- Joystick-Aderzahl und Stecker.
- LED-Typ der beleuchteten Taster.
- MPN der Taster, Schalter, Drehgeber (nur für die Gehäuseseite, kein Footprint nötig).
