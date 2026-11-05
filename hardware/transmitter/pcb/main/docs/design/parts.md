---
doc: parts
status: draft
user_edited: false
approved_at:
---
# Parts

## Key parts

Quelle der Baseline: BOM.md vom 2026-08-08 und Brief. Gilt nur, soweit neu bestätigt. Mouser-Daten (Preise in EUR, Stand 2026-11-05) über die Mouser-API.

| Role | MPN | Rationale | Status | Notes |
|---|---|---|---|---|
| MCU (Main) | ESP32-S3-WROOM-1U-N16R2 | U.FL-Antenne; Quad-PSRAM, GPIO35–37 bleiben frei | placed | U301; Mouser 356-ESP32S3WM1UN16R2, 727 auf Lager, ab 5,40 €; Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U`; [Notizen](../parts/ESP32-S3-WROOM-1U-N16R2/notes.md) |
| 3,3-V-Buck (Main) | TPS62933FDRLR | FCCM-Variante, hat der Nutzer vorrätig | placed | U201; Mouser 595-TPS62933FDRLR, nur 1 auf Lager (8000 am 2026-12-03 erwartet), ab 1,46 €; Symbol `Regulator_Switching:TPS62933F`, `Package_TO_SOT_SMD:SOT-583-8`; [Notizen](../parts/TPS62933FDRLR/notes.md) und [PFM-Notizen](../parts/TPS62933/notes.md) |
| Induktivität Buck | SRP7028A-4R7M (Bourns) | 4,7 µH, Isat 10 A, Irms 5,5 A, DCR 37 mΩ, 7,3 × 6,6 × 2,8 mm | placed | L201; Mouser 652-SRP7028A-4R7M, 1326 auf Lager, ab 0,946 €; Footprint `Inductor_SMD:L_Bourns_SRP7028A_7.3x6.6mm` (Pads 2,95 mm, Datenblatt 2,5 mm empfohlen); Alternative bei Platzmangel: Coilcraft XAL5030-472MEC (nicht verifiziert); [Notizen](../parts/SRP7028A-4R7M/notes.md) |
| RTC (Main) | PCF85263AT/AJ (NXP) | SO-8, Quarz 32,768 kHz (Last intern 6/7/12,5 pF wählbar), Batterie-Umschaltung eingebaut, 0x51, 320 nA | placed | U401; Mouser 771-PCF85263AT/AJ, 154761 auf Lager, ab 1,30 €; Symbol `Timer_RTC:PCF85263AT`, Footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`; C401/C403 100 nF; INTA unbenutzt (Standard nach Reset: 32,768 kHz); [Notizen](../parts/PCF85263AT/notes.md); Alternative MCP7940N-I/SN (Mouser 579-MCP7940N-I/SN, ab 0,731 €, [Notizen](../parts/MCP7940N/notes.md)) |
| Quarz RTC | LFXTAL084885 (IQD) | 32,768 kHz, 6 pF, 3,2 × 1,5 mm | placed | Y401; Mouser 449-LFXTAL084885, 32845 auf Lager, ab 0,783 €; Footprint `Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm`; Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF) |
| Batteriehalter RTC | Keystone 500 (12 mm, THT) | CR1220 | placed | BT401; Mouser 534-500, 33911 auf Lager, ab 1,27 €; Footprint `Battery:BatteryHolder_Keystone_500` passt bei Abstand (9,98 mm) und Bohrung (1,0 mm); Keystone nennt als Zellen BR1212, CR1216, CL1220 und CR1225 (CR1220 nicht ausdrücklich, Passform prüfen); Pad 1 = Plus nicht belegt |
| Verpolschutz (Main) | SI2369BDS-T1-GE3 (Vishay) | P-FET im VBAT-Pfad | placed | Q201; AO3401A ist bei Mouser nicht gelistet. Mouser 78-SI2369BDS-T1-GE3, 312431 auf Lager, ab 0,636 €; Rds(on) max. 39 mΩ bei −4,5 V, Vgs −20/+16 V; Symbol `Transistor_FET:AO3401A` (Pins G=1, S=2, D=3 stimmen), Footprint `Package_TO_SOT_SMD:SOT-23`; Gate an GND; [Notizen](../parts/SI2343CDS-T1-BE3/notes.md) (Vergleich) |
| Speisedioden (Main) | SS24 (Taiwan Semiconductor) | Oder-Verknüpfung Akku/VBUS | placed | D201 (Akku), D202 (VBUS); Mouser 821-SS24, 19696 auf Lager, ab 0,413 €; TVS D203 SMF5.0A (SOD-123F) auf VBUS |
| Akku-Stecker | XT30PW-M | 2S-LiPo | placed | J201, Footprint `Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal`; Schalter-XH J202 |
| USB-C (Main) | GT-USB-7010ASV (G-Switch) | Nutzerwahl, 16P, SMD, Right-Angle | placed | J302; Symbol `Connector:USB_C_Receptacle_USB2.0_16P`, Footprint `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` (vom Nutzer bestätigt, passt); LCSC/JLCPCB C2988369, nicht bei Mouser gefunden; [Notizen](../parts/GT-USB-7010ASV/notes.md) |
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
| Charger | BQ25798RQMR / IP5389 | Laden in V1 gestrichen | rejected | |
| Audio | MAX98357AETE+T | in V1 weggelassen | rejected | evtl. später |
| Balancer-Anschluss | JST-XH 3-polig | wird nicht gebraucht | rejected | |
| I²C-Mux | TCA9548APWR | Module entfallen | rejected | |
| Modul-I/O-Expander | PCF8574A | Module entfallen | rejected | durch MCP23017 ersetzt |
| Modul-Sockets | JST-XH 5-polig ×8 | Module entfallen | rejected | |
| RTC DS3231SN | DS3231SN# | kein eigenes KiCad-Symbol | rejected | |
| RTC DS3231MZ+ | DS3231MZ+ | ±5 ppm | rejected | etwa 13 € bei Mouser, durch PCF85263AT ersetzt |
| P-FET AO3401A | AO3401A | Verpolschutz | rejected | bei Mouser nicht gelistet, durch SI2369BDS-T1-GE3 ersetzt |
| Buck PFM | TPS62933DRLR | hat der Nutzer nicht | rejected | durch die F-Variante ersetzt |

## Open points

### Recherchiert (Notizen vorhanden)
ESP32-S3-WROOM-1U-N16R2, TPS62933, DS3231SN, ADS1115, MCP23017, JH-D400X-R4 (unter `docs/parts/<MPN>/notes.md`).

### KiCad-Bibliothek geprüft
- ESP32: Symbol `RF_Module:ESP32-S3-WROOM-1`, Footprint `RF_Module:ESP32-S3-WROOM-1U` (41 Pads) vorhanden.
- TPS62933: `Regulator_Switching:TPS62933` mit `Package_TO_SOT_SMD:SOT-583-8` vorhanden.
- MCP23017: `Interface_Expansion:MCP23017x-x-SO` mit `Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm` vorhanden.
- ADS1115: `Analog_ADC:ADS1115IDGS` mit `Package_SO:TSSOP-10_3x3mm_P0.5mm` (der KiCad-Footprint verweist auf das ADS1115-Datenblatt).
- DS3231: `Timer_RTC:DS3231M` (SOIC-16W) und `Timer_RTC:DS3231MZ` (SOIC-8) vorhanden; für den DS3231SN gibt es kein eigenes Symbol, Pinbelegung gegen das Datenblatt prüfen.
- XT30: `Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal` oder `AMASS_XT30UPB-M_1x02_P5.0mm_Vertical` vorhanden, kein lokaler Footprint nötig.
- USB-C: `Connector:USB_C_Receptacle_USB2.0_16P`, Footprints z. B. `Connector_USB:USB_C_Receptacle_GCT_USB4110`.

### Offen
- USB-C-Buchse wählen (MPN), Schottky-Dioden für den Speisepfad auswählen (Strom ≥ 1,5 A).
- RTC-Variante (SN oder MZ).
- Induktivität 4,7 µH (Sättigung ≥ 5,8 A empfohlen) und Kondensatoren für den Buck als Mouser-MPN.
- Ein/Aus-Schiebeschalter am Gehäuse: Typ, Stromfestigkeit.
- Joystick-Aderzahl und Stecker; Display-Modul und Header.
- LED-Typ der beleuchteten Taster.
- MPN der Taster, Schalter, Drehgeber (nur für die Gehäuseseite, kein Footprint nötig).
