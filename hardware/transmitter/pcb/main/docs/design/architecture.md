---
doc: architecture
status: draft
user_edited: false
approved_at:
---
# Architecture

## Blocks

- Main-PCB
  - Akku-Stecker JST-XH 2-polig (J201) für den 1S2P-18650-Pack (3,7 V, 5200 mAh), Verpolschutz: P-FET DMP2045U-7 (Q201, Gate an GND)
  - Lader mit Power-Path BQ24074RGTR (U201): IN = VBUS, BAT = Akku (hinter Q201), OUT = VSYS; ISET 887 Ω (etwa 1,0 A), TMR 68,1 kΩ (etwa 9,1 h), TS 10 kΩ fest; CHG_N und PGOOD_N an den ESP32
  - ILIM-Umschaltung nach Quelle (CC-Erkennung, ohne ESP32): ILIM-Kette R203 1,15 kΩ + R222 2,21 kΩ nach GND, Q205 (2N7002) überbrückt R222; CC-Komparator U203 MCP6562 (aus VBUS; CC1/CC2 gegen etwa 0,68 V, VREF_CC über R217 100 kΩ / R218 15,8 kΩ) und ODER-Gatter U204 74LVC1G32 schalten Q205. Quelle 1,5 A oder mehr: ILIM 1,15 kΩ (etwa 1,40 A typ.); Standard-USB: 3,36 kΩ (etwa 0,45 A)
  - 3,3-V-Buck-Boost TPS63000DRCR (U202) an VSYS, Induktivität L201 SRN3012BTA-2R2M (2,2 µH, Isat 2,4 A typ.; Footprint `OpenDriveHub:L_Bourns_SRN3012BTA`)
  - Ein/Aus: Taster extern per Kabel (J202, XH 2-polig) mit Soft-Latch: Dioden D201/D202 (1N4148WS, Si, wenig Leckstrom), Q202 (2N7002) für BTN_N mit R213 10 kΩ an BTN, R212 100 kΩ und C210 22 µF am EN-Knoten PWR_EN
  - Schaltbarer Akku-Spannungsteiler R201/R202 100 kΩ / 100 kΩ zum ADC: Q203 (DMP2045U-7) schaltet R201 oben, Q204 (2N7002) zieht das Gate, Steuerleitung VBAT_MEAS_EN (IO47)
  - ESP32-S3-WROOM-1U-N16R8 (16 MB Flash, 8 MB Octal-PSRAM), U.FL-Antenne
  - USB-C-Buchse GT-USB-7010ASV direkt auf der Platine (CC1/CC2 je 5,1 kΩ, ESD USBLC6-2SC6, TVS SMF5.0A D203 auf VBUS; Programmieren, Debuggen und Laden), UART0-Header, BOOT/RESET
  - Display: Waveshare 3.5inch Capacitive Touch LCD (IPS 480×320, ST7796S über SPI, FT6336U-Touch über I²C) an J401 (JST GH 1,25 mm, 15-polig, BM15B-GHS-TBT, Belegung wie am Modul)
  - microSD (J402 Hirose DM3AT-SF-PEJM5): 10 kΩ Pull-ups nach 3V3 an CS, CMD/MOSI, DAT0/MISO, DAT1, DAT2; 100 nF + 10 µF an VDD. TFT_CS hat ebenfalls 10 kΩ nach 3V3 (beide CS beim Boot inaktiv)
  - RTC PCF85263AT (NXP, I²C 0x51) mit Quarz 32,768 kHz (IQD LFXTAL084885, 6 pF) und CR1220 (Keystone 500)
  - Link-Stecker zur IO-PCB
- IO-PCB
  - Link-Stecker
  - 3 × MCP23017 (29 digitale Eingänge + 6 LED-Ausgänge auf GPA7/GPB7)
  - 2 × ADS1115 (6 analoge Eingänge)
  - 25 JST-XH-Stecker: 6 Kippschalter (3-polig), 6 beleuchtete Taster (4-polig), 3 Nav (2-polig), 2 Drehgeber (5-polig), 2 Joysticks mit je 3 × 3-polig (Achsen) + 1 × 2-polig (Taster)
  - LED-Vorwiderstände
- Nicht in V1: Audio, Balancer, Hardware-Unterspannungswächter.
- Layout: An der PCB-Kante mit J201 liegt kein weiterer Anschluss; J202 liegt an einer anderen Kante.

## Power tree

- Akku 1S2P (3,0–4,2 V) → J201 (XH-2) → P-FET Q201 DMP2045U-7 → VBAT_PROT → BQ24074 (BAT)
- USB-C VBUS → TVS D203 → BQ24074 (IN)
- USB-C CC1/CC2 (Rp der Quelle gegen 5,1 kΩ Rd) → CC-Komparator U203 (aus VBUS) → ODER U204 → ILIM_HI → Q205 → ILIM-Widerstand des BQ24074 (1,15 kΩ oder 3,36 kΩ); unabhängig vom ESP32 und vom Sender-Zustand
- BQ24074 (OUT) → VSYS (4,4 V bei USB, sonst Akku) → Buck-Boost TPS63000 (VIN 1,8–5,5 V) → 3V3: ESP32, Display, SD, RTC, IO-PCB (Link)
- Soft-Latch: Taster J202 legt VSYS über D201 auf PWR_EN (EN des TPS63000); ESP32 hält über IO17 (PWR_HOLD) und D202; C210 22 µF und R212 100 kΩ (τ = 2,2 s nominal, Haltezeit mindestens etwa 1,2 s) überbrücken Boot und Watchdog-Reset. USB-Einstecken schaltet nicht ein.
- VBAT_PROT → Q203 (schaltet R201 oben, Steuerung VBAT_MEAS_EN an IO47 über Q204) → Teiler 100 k / 100 k (+100 nF) → ADC1 (IO9), Vbat = Vadc × 2. Aus: kein Teilerstrom, keine Rückspeisung über IO9.
- Laden bei laufendem Sender (Power-Path): Ladestrom etwa 1,0 A, Eingangsstrom nach Quelle etwa 1,40 A typ. (1,5 A oder mehr) oder etwa 0,45 A (Standard-USB), Timer etwa 9,1 h.
- Unterspannungsschutz: Firmware schaltet bei etwa 3,3 V über PWR_HOLD ab, dazu die Schutzplatine im Pack (unverifiziert). Kein Hardware-Wächter. Strombudget je Schiene: offen.

## Sheets

Main-PCB (hierarchisch, Sheets Power, MCU, Display_SD_RTC, Link):
1. Power: Akku-Stecker J201, Verpolschutz Q201, Lader BQ24074 mit ILIM-Umschaltung (CC-Komparator U203, ODER U204, Q205), Buck-Boost TPS63000 mit L201, Taster-Anschluss J202 mit Soft-Latch, schaltbarer Akku-Messteiler (Q203/Q204); Sheet-Pins CHG_N, PGOOD_N, PWR_HOLD, BTN_N, CC1, CC2, VBAT_MEAS_EN zum MCU-Sheet
2. MCU: ESP32-S3, USB-C, Debug, Taster
3. Display, SD, RTC
4. Link zur IO-PCB

IO-PCB (eigenes KiCad-Projekt, eigener Ordner unter `hardware/transmitter/pcb/`, noch nicht angelegt):
1. Link und I²C-Pull-ups
2. Expander
3. ADC
4. Stecker

## Interfaces between blocks

- Main ↔ IO: Link-Bus I²C (SDA/SCL an IO4/IO5), /INT (wired-OR der Expander, an IO6), 3V3, GND.
- Lokaler I²C-Bus an IO15/IO16 für Touch und RTC (zwei I²C-Busse, Entscheidung des Nutzers).
- ESP32 ↔ Display/SD: SPI2; Touch (0x38) am lokalen Bus.
- ESP32 ↔ RTC: I²C 0x51 am lokalen Bus.
- I²C-Adressen: MCP23017 0x20/0x21/0x22 und ADS1115 0x48/0x49 (IO-PCB, Link-Bus); Touch 0x38 und RTC 0x51 (lokaler Bus). Keine Kollision.
- Power-Sheet ↔ ESP32: CHG_N (IO8, Eingang, low = lädt), PGOOD_N (IO2, Eingang, low = USB-Eingang gültig), PWR_HOLD (IO17, Ausgang, hält den Wandler an), BTN_N (IO18, Eingang, low = Taster gedrückt, 100 kΩ Pull-up nach 3V3), VBAT_ADC (IO9), VBAT_MEAS_EN (IO47, Ausgang, high = Akku-Messteiler an).
- Sheet-Pins CC1 und CC2 (Power ↔ MCU, passiv): führen die CC-Leitungen der USB-C-Buchse (MCU-Sheet, Rd 5,1 kΩ) zum CC-Komparator auf dem Power-Sheet; sie gehen nicht an den ESP32.
- USB-C VBUS → BQ24074 IN (Laden); D+/D− an IO20/IO19.

### GPIO-Pinmap der Main-PCB (Vorschlag)
Quelle: decisions.md, "GPIO-Pinmap der Main-PCB geprüft (Stand Schaltplan 2026-11-05)"; gegen das Espressif-Datenblatt v1.8 geprüft, ohne Konflikt. Ergänzt am 2026-11-14 um IO2, IO8, IO17, IO18 (Stromversorgung) und IO47 (VBAT_MEAS_EN, zweite Runde); Modulpins gegen den Schaltplan, U301, geprüft (IO47 = Pin 24, Netz VBAT_MEAS_EN, im Schaltplan bestätigt; nicht gegen das Modul-Datenblatt geprüft). Modul: ESP32-S3-WROOM-1U-N16R2. Noch nicht freigegeben.

| Funktion | GPIO | Modulpin | Anmerkung |
|---|---|---|---|
| BOOT | IO0 | 27 | Strapping; interner Pull-up und Taster |
| Akku-ADC (ADC1_CH8) | IO9 | 17 | ADC1, da ADC2 mit Wi-Fi kollidiert; Teiler 100 k / 100 k (schaltbar über IO47), Vbat = Vadc × 2 |
| PGOOD_N (BQ24074) | IO2 | 38 | Eingang, low = USB-Eingang gültig; 100 kΩ Pull-up nach 3V3 |
| I²C Link SDA | IO4 | 4 | Bus zur IO-PCB (Pull-up 4,7 kΩ) |
| I²C Link SCL | IO5 | 5 | Bus zur IO-PCB (Pull-up 4,7 kΩ) |
| /INT von der IO-PCB | IO6 | 6 | 10 kΩ Pull-up |
| Touch-INT | IO7 | 7 | |
| CHG_N (BQ24074) | IO8 | 12 | Eingang, low = lädt; 100 kΩ Pull-up nach 3V3 |
| Display DC | IO3 | 15 | normaler GPIO; Strapping-Pin, der Display-Eingang ist beim Reset hochohmig |
| Display CS | IO10 | 18 | SPI2 FSPICS0 |
| SPI2 MOSI | IO11 | 19 | IO-MUX FSPID |
| SPI2 SCK | IO12 | 20 | IO-MUX FSPICLK |
| SPI2 MISO | IO13 | 21 | IO-MUX FSPIQ; nur microSD (am Display offen) |
| SD CS | IO14 | 22 | FSPIWP; in der Software normaler GPIO |
| I²C lokal SDA | IO15 | 8 | Touch 0x38, RTC 0x51 |
| I²C lokal SCL | IO16 | 9 | Touch 0x38, RTC 0x51 |
| PWR_HOLD | IO17 | 10 | Ausgang, high = Sender bleibt an (Soft-Latch); RTC-GPIO, kein Strapping-Pin |
| PWR_OFF | IO38 | 31 | Ausgang, high = Abschalten (Q206 entlädt C210 über R223); nach Reset Eingang ohne Pull, R224 100 kΩ hält Q206 aus. Firmware: erst nach dem Herunterfahren und wenn BTN_N high ist |
| BTN_N | IO18 | 11 | Eingang, low = Taster gedrückt; externer 100 kΩ Pull-up, kein interner Pull; RTC-GPIO |
| Display RST und Touch-RST | IO21 | 23 | geteilt (J401 Pin 10 und 15) |
| Backlight | IO48 | 25 | PWM; high = an (Transistor SS8050 auf dem Modul) |
| USB D− | IO19 | 13 | keine Serienwiderstände nötig |
| USB D+ | IO20 | 14 | keine Serienwiderstände nötig |
| UART0 TX | IO43 | 37 | |
| UART0 RX | IO44 | 36 | |
| VBAT_MEAS_EN | IO47 | 24 | Ausgang, high = Akku-Messung an (Q204 schaltet Q203); Firmware: vor der Messung high, mindestens 25 ms warten (τ 5 ms, siehe simulation.md), messen, low |

Hinweise:
- Frei, mit No-Connect markiert: IO1, IO39–42, IO45, IO46. IO35–37 sind beim N16R8 vom Octal-PSRAM belegt (No-Connect, nicht nutzen), IO26–32 sind am Modul nicht herausgeführt.
- Strapping-Pins: IO0, IO3, IO45, IO46. IO0 hat internen Pull-up und den BOOT-Taster; IO3 treibt Display-DC (nur Eingang am Display), IO45 und IO46 bleiben offen. Auf IO45 und IO46 darf beim Reset nichts High treiben.
- IO17 hält im Deep-Sleep nur mit Pad-Hold (`rtc_gpio_hold_en()` bzw. `gpio_hold_en()` + `gpio_deep_sleep_hold_en()`); nach jedem Reset fällt der Hold weg, C210 22 µF am EN-Knoten überbrückt mindestens etwa 1,2 s (decisions.md, 2026-11-14).
- ADC2 (IO11–IO20) kollidiert mit Wi-Fi; die Akku-Messung liegt deshalb auf ADC1 (IO9, ADC1_CH8).
- IO39–42 sind JTAG-Pins; als No-Connect unkritisch.
- Interne Pull-ups (etwa 45 kΩ) sind zu schwach, die Schaltung hat externe Pull-ups.
- SPI2 läuft über den IO-MUX, die GPIO-Matrix wird nicht gebraucht.

## Open points

- Erledigt: Zwei I²C-Busse (Nutzer). Link-Bus IO4/IO5 mit /INT an IO6; lokaler Bus (Touch 0x38, RTC PCF85263AT 0x51) an IO15/IO16. Pull-ups 4,7 kΩ je Bus auf der Main-PCB.
- Erledigt: Geprüfte GPIO-Pinmap als Tabelle (Funktion, GPIO, Modulpin, Anmerkung); seit 2026-11-14 mit IO2 PGOOD_N, IO8 CHG_N, IO17 PWR_HOLD, IO18 BTN_N (decisions.md, Eintrag zur Stromversorgung) und IO47 VBAT_MEAS_EN.
- Erledigt: Sheets Power, MCU, Display_SD_RTC, Link und die Verbindungen auf dem Root-Sheet sind im Schaltplan angelegt, Titelblöcke gesetzt (Rev. 0.1, 2026-11-05).
- Erledigt (2026-11-14): Blocks, Power tree, Sheets, Interfaces und Pinmap sind an den Schaltplan mit 1S2P-Pack, BQ24074, TPS63000 und Soft-Latch angepasst.
- Erledigt: Akku-Teiler R201/R202 100 kΩ / 100 kΩ mit 100 nF (2,10 V bei 4,2 V), ADC1 an IO9, 12 dB, Vbat = Vadc × 2.
- Erledigt (2026-11-14): Eingangsstrom des Laders nach Quelle: CC-Komparator U203 (MCP6562) und ODER-Gatter U204 schalten ILIM zwischen etwa 0,45 A (Standard-USB) und etwa 1,40 A typ. (Quelle bietet 1,5 A oder mehr); funktioniert ohne ESP32 (decisions.md).
- Erledigt (2026-11-14): Akku-Teiler schaltbar: Q203/Q204, GPIO IO47 (VBAT_MEAS_EN, high = Messung an); kein Teilerstrom und keine Rückspeisung über IO9 bei ausgeschaltetem Sender.
- Erledigt (2026-11-14, zweite Runde): Pinmap und Power tree in architecture.md nennen IO47 (VBAT_MEAS_EN) und die CC-Erkennung (früher offener Punkt).
- Offen: MCP6562-Datenblatt nicht geladen: Eingangsbereich (Rail-to-Rail), Hysterese, Eingangsschutz und Pinbelegung prüfen (Notizen docs/parts/MCP6562T-E_SN fehlen).
- Offen: Ladezeit mit Standard-USB (etwa 0,45 A Eingangsstrom) und TMR 68,1 kΩ (etwa 9,1 h) abstimmen; Timeout-Verhalten (CHG blinkt) in der Firmware beachten. Schwelle des CC-Komparators (0,68 V aus VBUS) hat an der Spezifikationsgrenze (0,66 V / 0,70 V) keine sichere Trennung; reale Quellen liegen bei 0,41 V und 0,92 V.
- Erledigt (2026-12-08): J401 passt zum Waveshare-3,5"-Modul (JST GH 15-polig, Belegung wie am Modul):

  | J401 Pin | Modul | Netz |
  |---|---|---|
  | 1 | VCC | +3V3 |
  | 2 | 3V3 | +3V3 |
  | 3 | GND | GND |
  | 4 | MISO | offen |
  | 5 | MOSI | SPI_MOSI (IO11) |
  | 6 | SCLK | SPI_SCK (IO12) |
  | 7 | SD_CS (Karte auf dem Modul) | offen, auf dem Modul hochgezogen |
  | 8 | LCD_CS | TFT_CS (IO10) |
  | 9 | LCD_DC | TFT_DC (IO3) |
  | 10 | LCD_RST | TFT_RST (IO21) |
  | 11 | LCD_BL | TFT_BL (IO48) |
  | 12 | TP_SDA | I2C_LOC_SDA (IO15) |
  | 13 | TP_SCL | I2C_LOC_SCL (IO16) |
  | 14 | TP_INT | TOUCH_INT (IO7) |
  | 15 | TP_RST | TFT_RST (IO21) |

  MISO bleibt offen: Der Pegelwandler TXS0108E des Moduls hängt sonst am MISO der microSD (J402); das Display wird nur beschrieben. VCC und 3V3 liegen beide an +3V3 (LDO ME6217 auf dem Modul fällt dann im Dropout auf etwa 3,2 V; Modul laut Waveshare 3,3 V/5 V). Strom etwa 63 mA bei 3,3 V (Waveshare).
- Offen: Kein Hardware-Unterspannungsschutz in V1: Die Firmware schaltet bei etwa 3,3 V über PWR_HOLD ab; zusätzlich schützt die Schutzplatine im Pack (unverifiziert). Der BQ24074 hat keine Tiefentladungsabschaltung und muss einen tiefentladenen Pack nicht wieder anladen (Nutzer).
- Offen: Pack-Daten (Kapazität, Schutz, Steckerpolung) sind nur Händlerangaben; Nutzer: nicht streng, mit den vorhandenen Daten arbeiten.
- Offen: Layout-Randbedingung: An der PCB-Kante mit dem Akku-Stecker J201 liegt kein weiterer Anschluss; J202 (Taster) liegt an einer anderen Kante.
- Offen: Kabellänge zum Link, ESD-Schutz und Serienwiderstände am Link-Stecker.
- Offen: Strombudget je Schiene (Buck-Boost, ESP32, Display-Hintergrundbeleuchtung, IO-PCB); Eingangsstrom des Laders etwa 0,45 A oder 1,40 A (ILIM, nach Quelle).
- Offen: VBUS-Erkennung am ESP32: PGOOD_N (IO2) zeigt an, ob der USB-Eingang gültig ist; USB-Serial-JTAG-Nutzung nicht geprüft.
- Offen: Das IO-PCB-Projekt ist noch nicht angelegt (neuer Ordner unter hardware/transmitter/pcb/).
- Erledigt: Footprint von L201 (SRN3012BTA-2R2M): `OpenDriveHub:L_Bourns_SRN3012BTA`.
