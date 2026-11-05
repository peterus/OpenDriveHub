---
doc: architecture
status: draft
user_edited: false
approved_at:
---
# Architecture

## Blocks

- Main-PCB
  - XT30 (Akku), Verpolschutz, Anschluss für Ein/Aus-Schiebeschalter (Gehäuse)
  - Akku-Spannungsteiler zum ADC
  - USB-Speisepfad (VBUS neben dem Akkupfad, Umsetzung offen)
  - 3,3-V-Buck (TPS62933)
  - ESP32-S3-WROOM-1U, U.FL-Antenne
  - USB-C-Buchse (Panel-Pigtail), UART0-Header, BOOT/RESET
  - Display-Header 1x14 (ST7796 + FT6236)
  - microSD
  - RTC DS3231 mit CR1220
  - Link-Stecker zur IO-PCB
- IO-PCB
  - Link-Stecker
  - 3 × MCP23017 (29 digitale Eingänge + 6 LED-Ausgänge auf GPA7/GPB7)
  - 2 × ADS1115 (6 analoge Eingänge)
  - 25 JST-XH-Stecker: 6 Kippschalter (3-polig), 6 beleuchtete Taster (4-polig), 3 Nav (2-polig), 2 Drehgeber (5-polig), 2 Joysticks mit je 3 × 3-polig (Achsen) + 1 × 2-polig (Taster)
  - LED-Vorwiderstände
- Nicht in V1: Audio, Charger, Balancer.

## Power tree

- 2S-LiPo (6,0–8,4 V) → XT30 → Verpolschutz → Schiebeschalter → VBAT
- VBAT → Buck → 3V3: ESP32, Display, SD, RTC, IO-PCB (über den Link)
- VBAT → Teiler → ADC (Akkuspannung)
- Kein Laden auf der Platine. Strombudget je Schiene: offen.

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

- Main ↔ IO: I²C (SDA, SCL), /INT (wired-OR der Expander), 3V3, GND.
- ESP32 ↔ Display/SD: SPI2; Touch über I²C (0x38).
- ESP32 ↔ RTC: I²C (0x68).
- I²C-Adressen: MCP23017 0x20/0x21/0x22, ADS1115 0x48/0x49, Touch 0x38, RTC 0x68. Keine Kollision.

### GPIO-Pinmap der Main-PCB (Vorschlag)
Quelle: Recherche zum Espressif-Datenblatt v1.8. Nicht freigegeben, kann sich mit dem Display ändern.

| Funktion | GPIO |
|---|---|
| SPI2 SCK / MOSI / MISO | IO12 / IO11 / IO13 |
| Display-CS / SD-CS | IO10 / IO14 |
| DC / RST / Backlight | IO9 / IO21 / IO38 |
| Touch-INT | IO7 |
| I²C SDA / SCL | IO4 / IO5 |
| /INT von der IO-PCB | IO6 |
| Akku-ADC (ADC1_CH0) | IO1 |
| UART0 TX / RX | IO43 / IO44 |
| USB D− / D+ | IO19 / IO20 |
| BOOT | IO0 |

Nicht verwenden: IO3 (JTAG-Quelle, offen lassen), IO45 (Strapping, Pull-down), IO46 (Strapping, Pull-down). IO35–37 sind bei Quad-PSRAM frei.

## Open points

- Erledigt: Zwei I²C-Busse (Nutzer). Link-Bus IO4/IO5 mit /INT an IO6; lokaler Bus (Touch 0x38, RTC PCF85263AT 0x51) an IO15/IO16. Pull-ups 4,7 kΩ je Bus auf der Main-PCB. Die Pinmap-Tabelle oben ist noch nicht angepasst (dort steht ein Bus an IO4/IO5, IO15/IO16 als Spare).
- Erledigt: Sheets Power, MCU, Display_SD_RTC, Link und die Verbindungen auf dem Root-Sheet sind im Schaltplan angelegt.
- Offen: Touch-RST (Display-Header) teilt sich IO21 mit TFT_RST; die Pinmap hat keinen eigenen Pin. Bestätigen oder eigenen Pin zuweisen.
- Offen: Display-Header J401 ist ein Platzhalter (Pin 14 = GND). Belegung und Backlight-Treiber hängen vom gewählten Modul ab.
- Erledigt: Akku-Teiler R201 100 kΩ / R202 33 kΩ (2,08 V bei 8,4 V, 1,59 V bei 6,4 V), ADC1 an IO1, 12 dB. Umrechnung Vbat = Vadc × 133/33.
- Offen: Hardware-Unterspannungsschutz entfällt in V1 (nur Firmware, Schwelle etwa 6,4 V). Für V2 vorgemerkt: Spannungswächter mit Hysterese, der Q201 sperrt (siehe decisions.md).
- Offen: Kabellänge zum Link, ESD-Schutz und Serienwiderstände am Link-Stecker.
- Offen: Strombudget je Schiene (Buck, ESP32, Display-Hintergrundbeleuchtung, IO-PCB).
- Offen: Das IO-PCB-Projekt ist noch nicht angelegt (neuer Ordner unter hardware/transmitter/pcb/).
- Offen: Titelblöcke der Schaltplan-Blätter (wartet auf die Funktion).
