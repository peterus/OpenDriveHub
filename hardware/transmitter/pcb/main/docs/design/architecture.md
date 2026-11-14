---
doc: architecture
status: draft
user_edited: false
approved_at:
---
# Architecture

## Blocks

- Main-PCB
  - XT30 (Akku, J201), Verpolschutz: P-FET SI2369BDS-T1-GE3 (Q201, Gate an GND), Ein/Aus-Schiebeschalter am Gehäuse (Anschluss 2-poliger XH, J202)
  - Akku-Spannungsteiler zum ADC
  - USB-Speisepfad: VBUS über Schottky SS24 (D202) auf VIN, TVS SMF5.0A (D203) auf VBUS; Akkupfad über Schottky SS24 (D201)
  - 3,3-V-Buck (TPS62933)
  - ESP32-S3-WROOM-1U, U.FL-Antenne
  - USB-C-Buchse GT-USB-7010ASV direkt auf der Platine (CC1/CC2 je 5,1 kΩ, ESD USBLC6-2SC6, nur Programmieren und Debuggen, kein Laden), UART0-Header, BOOT/RESET
  - Display-Header 1x14 (ST7796 + FT6236)
  - microSD
  - RTC PCF85263AT (NXP, I²C 0x51) mit Quarz 32,768 kHz (IQD LFXTAL084885, 6 pF) und CR1220 (Keystone 500)
  - Link-Stecker zur IO-PCB
- IO-PCB
  - Link-Stecker
  - 3 × MCP23017 (29 digitale Eingänge + 6 LED-Ausgänge auf GPA7/GPB7)
  - 2 × ADS1115 (6 analoge Eingänge)
  - 25 JST-XH-Stecker: 6 Kippschalter (3-polig), 6 beleuchtete Taster (4-polig), 3 Nav (2-polig), 2 Drehgeber (5-polig), 2 Joysticks mit je 3 × 3-polig (Achsen) + 1 × 2-polig (Taster)
  - LED-Vorwiderstände
- Nicht in V1: Audio, Charger, Balancer.

## Power tree

- 2S-LiPo (6,0–8,4 V) → XT30 → Schiebeschalter (Gehäuse, 2-poliger XH) → P-FET Q201 → Netz VBAT_SW → Schottky D201 → VIN
- VBUS (USB-C) → TVS D203 und Schottky D202 → VIN
- VIN → Buck TPS62933F (EN-Teiler 187 k / 76,8 k, kein 6-V-UVLO) → 3V3: ESP32, Display, SD, RTC, IO-PCB (Link)
- VBAT_SW → Teiler 100 k / 33 k (+100 nF) → ADC1 (IO1)
- Kein Laden auf der Platine. Strombudget je Schiene: offen. Hardware-Unterspannungsschutz entfällt in V1 (Firmware-Schwelle etwa 6,4 V), für V2 vorgemerkt (siehe decisions.md).

## Sheets

Main-PCB (hierarchisch):
1. Power: Akku, Schutz, Schalteranschluss, Buck, Messung
2. MCU: ESP32-S3, USB-C, Debug, Taster
3. Display, SD, RTC
4. Link zur IO-PCB

IO-PCB (eigenes KiCad-Projekt, eigener Ordner unter `hardware/transmitter/pcb/`):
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
### GPIO-Pinmap der Main-PCB (Vorschlag)
Quelle: decisions.md, "GPIO-Pinmap der Main-PCB geprüft (Stand Schaltplan 2026-11-05)"; gegen das Espressif-Datenblatt v1.8 geprüft, ohne Konflikt. Modul: ESP32-S3-WROOM-1U-N16R2. Noch nicht freigegeben.

| Funktion | GPIO | Modulpin | Anmerkung |
|---|---|---|---|
| BOOT | IO0 | 27 | Strapping; interner Pull-up und Taster |
| Akku-ADC (ADC1_CH0) | IO1 | 39 | ADC1, da ADC2 mit Wi-Fi kollidiert |
| I²C Link SDA | IO4 | 4 | Bus zur IO-PCB (Pull-up 4,7 kΩ) |
| I²C Link SCL | IO5 | 5 | Bus zur IO-PCB (Pull-up 4,7 kΩ) |
| /INT von der IO-PCB | IO6 | 6 | 10 kΩ Pull-up |
| Touch-INT | IO7 | 7 | |
| Display DC | IO9 | 17 | SPI2 FSPIHD; in der Software normaler GPIO |
| Display CS | IO10 | 18 | SPI2 FSPICS0 |
| SPI2 MOSI | IO11 | 19 | IO-MUX FSPID |
| SPI2 SCK | IO12 | 20 | IO-MUX FSPICLK |
| SPI2 MISO | IO13 | 21 | IO-MUX FSPIQ |
| SD CS | IO14 | 22 | FSPIWP; in der Software normaler GPIO |
| I²C lokal SDA | IO15 | 8 | Touch 0x38, RTC 0x51 |
| I²C lokal SCL | IO16 | 9 | Touch 0x38, RTC 0x51 |
| Display RST und Touch-RST | IO21 | 23 | geteilt (Annahme, offen) |
| Backlight | IO38 | 31 | |
| USB D− | IO19 | 13 | keine Serienwiderstände nötig |
| USB D+ | IO20 | 14 | keine Serienwiderstände nötig |
| UART0 TX | IO43 | 37 | |
| UART0 RX | IO44 | 36 | |

Hinweise:
- Frei, mit No-Connect markiert: IO2, IO3, IO8, IO17, IO18, IO35–37, IO39–42, IO45–48. IO35–37 sind bei Quad-PSRAM (N16R2) frei, IO26–32 sind am Modul nicht herausgeführt.
- Strapping-Pins: IO0, IO3, IO45, IO46. IO0 hat internen Pull-up und den BOOT-Taster; IO3, IO45, IO46 bleiben offen. Auf IO45 und IO46 darf beim Reset nichts High treiben.
- ADC2 (IO11–IO20) kollidiert mit Wi-Fi; die Akku-Messung liegt deshalb auf ADC1 (IO1).
- IO39–42 sind JTAG-Pins; als No-Connect unkritisch.
- Interne Pull-ups (etwa 45 kΩ) sind zu schwach, die Schaltung hat externe Pull-ups.
- SPI2 läuft über den IO-MUX, die GPIO-Matrix wird nicht gebraucht.

## Open points

- Erledigt: Zwei I²C-Busse (Nutzer). Link-Bus IO4/IO5 mit /INT an IO6; lokaler Bus (Touch 0x38, RTC PCF85263AT 0x51) an IO15/IO16. Pull-ups 4,7 kΩ je Bus auf der Main-PCB.
- Erledigt: Der Abschnitt "GPIO-Pinmap der Main-PCB (Vorschlag)" war veraltet. Er enthält jetzt die geprüfte Pinmap (Funktion, GPIO, Modulpin, Anmerkung) aus decisions.md, "GPIO-Pinmap der Main-PCB geprüft (Stand Schaltplan 2026-11-05)". Neu seit 2026-11-14: IO2 PGOOD_N, IO8 CHG_N, IO17 PWR_HOLD, IO18 BTN_N (siehe decisions.md, Eintrag zur Stromversorgung).
- Erledigt: Sheets Power, MCU, Display_SD_RTC, Link und die Verbindungen auf dem Root-Sheet sind im Schaltplan angelegt, Titelblöcke gesetzt (Rev. 0.1, 2026-11-05).
- Offen: Der Abschnitt Blocks und Power tree nennt noch 2S-LiPo, XT30, Schiebeschalter, TPS62933F und kein Laden. Stand im Schaltplan seit 2026-11-14: ein 1S2P-18650-Pack (XH-2) → Q201 DMP2035U-7 → BQ24074 (USB-C-Laden, Power-Path, VSYS) → TPS63000 Buck-Boost (3,3 V); Ein/Aus über Taster mit Soft-Latch (J202, IO17 hält, IO18 liest). Anpassung in einer eigenen Session, requirements.md braucht erneute Freigabe.
- Offen: Touch-RST (Display-Header) teilt sich IO21 mit TFT_RST; die Pinmap hat keinen eigenen Pin. Bestätigen oder eigenen Pin zuweisen.
- Offen: Display-Header J401 ist ein Platzhalter (Pin 14 = GND). Belegung und Backlight-Treiber hängen vom gewählten Modul ab.
- Erledigt: Akku-Teiler R201/R202 100 kΩ / 100 kΩ mit 100 nF (2,10 V bei 4,2 V), ADC1 an IO1, 12 dB. Umrechnung Vbat = Vadc × 2.
- Offen: Kein Hardware-Unterspannungsschutz in V1: Die Firmware schaltet bei etwa 3,3 V über PWR_HOLD ab; zusätzlich schützt die Schutzplatine im Pack (unverifiziert). Der BQ24074 hat keine Tiefentladungsabschaltung.
- Offen: Pack-Daten (Kapazität, Schutz, Steckerpolung) und das Wiederanladen eines tiefentladenen Packs durch den BQ24074 sind nicht geprüft.
- Offen: Layout-Randbedingung: An der PCB-Kante mit dem Akku-Stecker J201 liegt kein weiterer Anschluss; J202 (Taster) liegt an einer anderen Kante.
- Offen: Kabellänge zum Link, ESD-Schutz und Serienwiderstände am Link-Stecker.
- Offen: Strombudget je Schiene (Buck-Boost, ESP32, Display-Hintergrundbeleuchtung, IO-PCB); Eingangsstrom des Laders etwa 1,3 A (ILIM).
- Offen: VBUS-Erkennung am ESP32: PGOOD_N (IO2) zeigt jetzt an, ob USB-Eingang gültig ist; USB-Serial-JTAG-Nutzung nicht geprüft.
- Offen: Das IO-PCB-Projekt ist noch nicht angelegt (neuer Ordner unter hardware/transmitter/pcb/).
- Erledigt: Blocks, Power tree und Interfaces an den Schaltplan angepasst (2026-11-05, Stand vor 1S2P).
