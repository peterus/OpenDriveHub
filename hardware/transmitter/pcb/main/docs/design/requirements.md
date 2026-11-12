---
doc: requirements
status: approved
user_edited: false
approved_at: 2026-11-12T21:07:36.111Z
---
# Requirements

> Stand 2026-10-22. Basis: Handoff vom 2026-08-08, BOM.md und `hardware/transmitter/PCB_DESIGN_BRIEF.md`. Wo das Konzept geändert wurde, gilt dieses Dokument.

## Function

OpenDriveHub-Handsender (Mode 2, Querformat, Panel 280 × 130 mm, Gehäuse 286 × 136 mm) mit **zwei Platinen**:
- **Main-PCB**: ESP32-S3, Display mit Touch, microSD, RTC, USB-C, Akku-Versorgung, 3,3-V-Schiene.
- **IO-PCB**: Anschluss aller Bedienelemente per Kabel. Sie trägt I²C-Expander und ADCs und hängt per I²C-Bus an der Main-PCB.

Die Bedienelemente selbst sind **nicht** auf einer Platine montiert (Panel-Montage am Gehäuse). Es gibt keine Sub-PCBs (toggle3, illum3, encoder1, nav3) und keine Modul-Sockets mehr. Grund: ein einfacheres System und weniger verschiedene Platinen. Version 1 enthält nur das Nötigste.

## Interfaces

### Main-PCB
- ESP32-S3-WROOM-1U mit externer U.FL-Antenne (2,4 GHz).
- **Display (Platzhalter):** Es gibt noch kein Modul. Der Schaltplan bekommt einen **Platzhalter-Header** mit der Standardbelegung eines ST7796-SPI-Moduls samt FT6236-Touch (GND, 3V3, SCK, MOSI, MISO, CS, DC, RESET, Backlight, Touch SDA/SCL/INT/RST). Die endgültige Belegung wird angepasst, sobald ein Modul gewählt ist. Das Kabel soll ≤ 50 mm lang sein, daher die Main-PCB nahe am Display. Modul ca. 99 × 64 × 5 mm.
- microSD am SPI2 des Displays, eigene CS.
- **USB-C-Buchse direkt auf der Platine: G-Switch GT-USB-7010ASV** (16 Kontakte, USB 2.0, SMD, Right-Angle, 3 A, Länge 7,35 mm; erhältlich bei LCSC/JLCPCB C2988369). Bei Mouser nicht gefunden, die Bauteile-Regel "Mouser" wird hier durchbrochen (Bestellung über JLCPCB/LCSC).
  - GND: A1B12 und B1A12; VBUS: A4B9 und B4A9.
  - CC1 (A5) und CC2 (B5): je eigener 5,1 kΩ 1 % nach GND (Sink).
  - D+: A6 und B6 zu einem Netz, D−: A7 und B7 zu einem Netz, an IO20 / IO19.
  - SBU1/SBU2 offen. Schirm an GND.
  - ESD-Schutz an D+/D−: USBLC6-2SC6 (ST) ist verbaut (Pin 5 an VBUS); TVS SMF5.0A auf VBUS. Die Werte stammen aus einem Slkor-Datenblatt, das ST-Datenblatt ist nicht geprüft.
  - Nur Programmieren und Debuggen, auch ohne Akku. Kein Laden.
  - Der KiCad-Footprint `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` ist vom Nutzer bestätigt (passt).
- UART0-Header 1x4 (3V3, TX43, RX44, GND), Taster BOOT (GPIO0) und RESET (EN) auf der Platine.
- RTC **PCF85263AT** (NXP, SO-8, I²C 0x51, Batterie-Umschaltung eingebaut) mit Quarz 32,768 kHz (IQD LFXTAL084885, 6 pF; CL im Chip auf 6 pF stellen, Standard 7 pF) und CR1220 (Keystone 500). Grund: DS3231MZ+ kostet bei Mouser etwa 13 €, für Zeitstempel reichen etwa ±20 ppm.
- Akku-Eingang XT30. Ein/Aus: Schiebeschalter am Gehäuse (2-poliger XH).
- **I²C: zwei Busse** (Entscheidung des Nutzers). Link zur IO-PCB: 5-poliger JST-XH (3V3, GND, SDA, SCL, /INT); der Bus liegt an IO4/IO5, /INT an IO6. Zusätzlich ein lokaler Bus an IO15/IO16 für Touch (0x38) und RTC (0x51). Pull-ups 4,7 kΩ je Bus auf der Main-PCB.
- **Entfällt in V1:** Audio, Balancer-Anschluss, Charger.

### IO-PCB
**Alle Stecker vom selben Typ**: JST-XH (Raster 2,5 mm, liegt beim Nutzer bereits vor) in den Polzahlen 2, 3, 4 und 5. Er ist crimpbar und verpolsicher. Jede Leitung hat einen eigenen Stecker.

| Element | Anzahl | Stecker je Element | Signale je Element |
|---|---|---|---|
| Kippschalter, 3-stellig (long bat) | 6 | 1 × 3-polig (Mitte, 2 Seiten) | 2 digital |
| Beleuchteter Taster mit LED | 6 | 1 × 4-polig (2 Kontakte, LED+, LED−) | 1 digital + 1 LED-Ausgang |
| Nav-Taster (Tact) | 3 | 1 × 2-polig | 1 digital |
| Drehgeber EC11 mit Taster | 2 | 1 × 5-polig (A, B, C, 2 × Taster) | 3 digital |
| Joystick JH-D400X-R4 | 2 | 3 × 3-polig (je Achse: 3V3, Schleifer, GND) + 1 × 2-polig (Taster) | 3 analog + 1 digital |

Summe: **29 digitale Eingänge, 6 LED-Ausgänge, 6 analoge Eingänge**, **25 Stecker** (6 + 6 + 3 + 2 + 8).

Joystick-Stecker (Vorschlag; der Nutzer nannte beide Varianten): pro Achse ein eigener 3-poliger Stecker und für den Taster ein 2-poliger. Damit sind nur die Polzahlen 2 bis 5 nötig. Alternative: zwei Stecker mit mehr Polen (9 + 2).

**Chips auf der IO-PCB**
- **Digital: 3 × MCP23017** (0x20, 0x21, 0x22), 16 I/O mit /INT. **GPA7 und GPB7 sind nur Ausgänge** (Rev D), daher sind es genau 6 Pins, die auf die 6 LEDs gehen. Die 29 Eingänge liegen auf den übrigen 42 Pins. Gehäuse für Reflow: SOIC-28W (MCP23017-E/SO) oder SSOP-28.
  - /INT: MIRROR = 1, ODR = 1, nur INTA; alle 3 INTA-Leitungen auf eine gemeinsame Leitung mit Pull-up. Interrupt löschen: erst INTCAP, dann GPIO lesen.
  - RESET mit 10 kΩ an 3,3 V, nie offen lassen.
  - Strom: max. 25 mA je Pin; LED-Ströme 3–8 mA (Annahme).
  - I²C bei 3,3 V max. 400 kHz. Der Chip entprellt nicht (nur 150-ns-Glitchfilter). Bei langen Kabeln externe Pull-ups 4,7–10 kΩ und RC prüfen.
- **Analog: 2 × ADS1115** (0x48, 0x49), VSSOP-10. 6 von 8 Kanälen belegt. Messbereich ±4,096 V (begrenzt auf VDD), Potis aus derselben 3,3 V (ratiometrisch). Filter 1 kΩ + 100 nF. Laut Recherche etwa 250 Hz je Achse bei 860 SPS im Continuous-Modus, genug für ca. 100 Hz. Die Angaben stammen aus dem Gedächtnis des Researchers und sind nicht gegen das Datenblatt geprüft.
- Ein Mux ist nicht nötig, solange die Adressen eindeutig sind.
- Joystick JH-D400X-R4 (`docs/parts/JH-D400X-R4/notes.md`): Potentiometer, 10 kΩ je Achse, Taster im Stick, Litzen AWG28, Pinbelegung nicht im Datenblatt. Vor dem Verdrahten durchmessen.

## Power

- Quelle: 2S-LiPo (6,0–8,4 V, 2000 mAh nominal, 80 × 35 × 15 mm) über XT30. Der Akku wird **nicht** auf der Platine geladen (extern oder Austausch). Das spart Zeit und Geld in V1.
- Entfällt: IP5389 aus dem Brief und BQ25798 aus dem Handoff.
- Ein/Aus über Schiebeschalter am Gehäuse (Kabel, 2-poliger XH) im Akkupfad. Danach Verpolschutz (P-FET Q201): SI2369BDS-T1-GE3 (Vishay), da AO3401A bei Mouser nicht gelistet ist.
- **USB-Versorgung** (bestätigt): VBUS vom USB-C-Stecker auf der Platine speist die Schiene auch ohne Akku und bei ausgeschaltetem Schalter, damit Programmieren möglich ist.
  - Oder-Verknüpfung per Schottky-Diode (oder Ideal-Diode, Strom ≥ 1,5 A) vom Akkupfad und von VBUS auf VIN des Bucks. Die Diode im Akkupfad verhindert, dass VBUS in den Akku zurückspeist (der P-FET leitet in beide Richtungen).
  - VIN liegt bei USB nur bei etwa 4,4–4,5 V.
- **Akku-Spannungsmessung** über einen Teiler an einen ADC1-Eingang des ESP32 (IO1): 100 kΩ / 33 kΩ mit 100 nF am Knoten, 2,08 V am ADC bei 8,4 V, 12 dB Dämpfung. Die Firmware schaltet bei Unterspannung ab (Schwelle etwa 6,4 V, d. h. 3,2 V je Zelle; Vbat = Vadc × 133/33), damit der Akku nicht tiefentladen wird.
- **Hardware-Unterspannungsschutz:** V1 nur Firmware. Für V2 vorgemerkt: Spannungswächter mit Hysterese, der Q201 sperrt (Details in decisions.md, Eintrag 2026-11-04).
- **3,3-V-Schiene: TPS62933FDRLR** (FCCM-Variante, 3,8–30 V, 3 A, SOT-583-8; der Nutzer hat das Teil vorrätig). Keine 5-V-Schiene.
  - Auslegung für 3,3 V bei 1 A, 500 kHz (gleich wie bei der PFM-Variante): Feedback 31,6 kΩ (oben) / 10 kΩ (unten), Induktivität 4,7 µH: gewählt Bourns SRP7028A-4R7M (Isat 10 A, Irms 5,5 A), Ausgang 2 × 22 µF X7R ≥ 10 V, Eingang 2 × 10 µF X7R ≥ 25 V + 100 nF am Pin, Bootstrap 100 nF, Soft-Start 33 nF (≈ 4,8 ms; SS darf nicht offen bleiben).
  - **EN-Teiler ohne 6-V-UVLO** (damit USB allein startet): 187 kΩ von VIN nach EN, 76,8 kΩ von EN nach GND. Start bei ca. 4,0 V, Stopp bei ca. 3,6 V, bei 8,4 V liegen 2,45 V an EN (Limit 5,5 V). Der Schutz des Akkus bleibt in der Firmware.
  - Minimale Eingangsspannung für 3,3 V bei 1 A: rechnerisch ca. 3,7 V, Anlauf erst ab ca. 3,8 V. Bei USB mit Diode (ca. 4,4 V) bleibt etwa 0,6 V Reserve.
  - Die F-Variante hat festen Takt: Ruhestrom ca. 125 µA statt 12 µA, geringere Welligkeit, schlechterer Wirkungsgrad bei Leichtlast. Der Induktorstrom darf negativ werden, die Dioden am Eingang blockieren die Rückspeisung.
- ESP32-S3 braucht 3,0–3,6 V und mindestens 0,5 A. WLAN-Sendespitze 355 mA. Hinzu kommen Display-Hintergrundbeleuchtung und die IO-PCB; das Strombudget ist noch offen.
- Die IO-PCB wird über den Link mit 3,3 V versorgt.

## Environment

Nicht festgelegt.

## Mechanical

- Hohlraum des Oberteils ca. 268 × 122 × 27 mm. Gehäuse-Ecksäulen bei (±129, ±56) mm, dort keine Platine. Die Batterie liegt im Unterteil bei (0, −25).
- Die USB-C-Panelbuchse liegt bei (80, −Y-Wand), mit Biegeradius für das Kabel.
- **Main-PCB:** so klein wie möglich. Der Plan nannte 80 × 100 mm (Spec), der Brief 80 × 60 mm. Maßgeblich ist, was ins Gehäuse passt. Nahe am Display (Kabel ≤ 50 mm).
- **IO-PCB:** Größe offen. Sie soll klein sein und ins Gehäuse passen. Die Größe wird mit dem Gehäuse abgestimmt.
- Befestigung mit M2-Löchern in den Ecken.
- Elementpositionen: `hardware/transmitter/parts/layout_front.scad` (Quelle der Wahrheit für Maße, bei Widerspruch gilt .scad).

## Constraints

- Mehrere hierarchische Schaltplan-Sheets.
- Nur KiCad-10-Standardbibliotheken, keine eigenen Symbole oder Footprints, soweit möglich (XT30 ggf. Ausnahme).
- Für die Bedienelemente gibt es keine Footprints, weil sie nicht auf der Platine sitzen.
- Fertigung bei JLCPCB; Bauteile von Mouser; Reflow mit Heizplatte und Schablone.
- **Layout und Platzierung macht CopperChat** in einer späteren Session. Der Brief (§9.5) nennt noch den Nutzer; das gilt nicht mehr.
- Version 1 mit minimalem Umfang.

## Acceptance criteria

- ERC sauber, DRC sauber, Netz- und Footprint-Liste für beide Platinen.
- Es werden nur zwei Platinenarten bestellt (Main und IO).
- Alle 29 digitalen Eingänge, 6 LED-Ausgänge und 6 analogen Eingänge sind per Firmware-Test nutzbar.
- Akku-Spannung ist per Firmware lesbar.
- Beide Platinen passen ins Gehäuse (Prüfung über STEP-Export und `assembly_check.scad`).

## Open points

### Annahmen (vom Nutzer freigegeben)
- **Link Main ↔ IO:** 5-poliger JST-XH (3V3, GND, SDA, SCL, /INT). Kabellänge offen.
- **LEDs der Taster:** 3,3 V, ca. 5 mA, Vorwiderstand 270 Ω (rot/gelb/grün; bei blau/weiß ändern).
- **Ein/Aus:** Einfacher Schiebeschalter am Gehäuse per Kabel (2-poliger XH), schaltet den Akku direkt.
- **Joystick-Belegung** wird später gemessen; die Stecker pro Achse sind gleich belegt.
- **USB-C** direkt auf der Main-PCB (GT-USB-7010ASV), Dioden-Oder mit dem Akkupfad.
- **Display:** Platzhalter-Header (ST7796 + FT6236), endgültig mit dem gewählten Modul.
- **RTC:** PCF85263AT (NXP, SO-8, 0x51) mit Quarz LFXTAL084885 (6 pF) und CR1220 (Keystone 500). **Buck:** TPS62933FDRLR (der Nutzer hat ihn).

### Offen
- **GT-USB-7010ASV:** Footprint vom Nutzer bestätigt. Offen bleibt nur der Bestellweg (LCSC/JLCPCB C2988369, nicht bei Mouser gefunden).
- **Display-Modul** auswählen, danach Header-Belegung anpassen.
- **Analoge Eingänge** laufen über I²C-ADCs. Wenn die Latenz stört, gehen sie direkt an die Main-PCB.
- **Größe der IO-PCB und Position** im Gehäuse (25 Stecker). Klären, sobald das Gehäusemodell vorliegt.
- **Entprellung** von Tastern und Drehgebern (RC oder Firmware); externe Pull-ups bei langen Kabeln.
- **Hardware-Unterspannungsschutz:** V1 nur Firmware-Abschaltung (etwa 6,4 V). V2: Spannungswächter mit Hysterese, der Q201 sperrt; ein Wächter-Typ (MPN, Datenblatt) ist noch nicht ausgesucht.
- **Touch-RST** (J401 Pin 13) teilt sich IO21 mit TFT_RST (Annahme, keine eigene Pinmap-Zuordnung).
- **Quarz Y401:** Lastkapazität 6 pF; die Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF).
- **CR1220 im Keystone-500-Halter:** Passform offen (Keystone nennt BR1212, CR1216, CL1220, CR1225). Pad 1 = Plus ist nicht belegt.
- **VBUS-Erkennung am ESP32** fehlt (nicht geprüft, ob nötig).
- **Beleuchtete Taster:** Mouser-MPN fehlt.
- Umgebung, EMV, Zertifizierung.
- Strombudget und Laufzeit.
