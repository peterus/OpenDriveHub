---
doc: requirements
status: approved
user_edited: false
approved_at: 2026-11-14T22:03:27.869Z
---
# Requirements

> Stand 2026-11-14 (Stromversorgung auf 1S2P-Pack, USB-C-Laden, TPS63000 und Soft-Latch umgestellt, siehe Power). Zweite Runde 2026-11-14 (Schaltplan-Stand): Eingangsstrom des Laders nach Quelle (CC-Erkennung, ILIM-Umschaltung), schaltbarer Akku-Teiler (VBAT_MEAS_EN an IO47), L201 jetzt SRN3012BTA-2R2M. Stand 2026-12-05 (Review-Änderungen, vom Nutzer freigegeben): D201/D202 1N4148WS statt Schottky, R213 10 kΩ, C210 22 µF, Pull-ups und 10 µF am microSD, MPN für alle Bauteile (Kauf bei Mouser), Main-PCB so klein wie möglich (siehe decisions.md, 2026-12-05). Basis: Handoff vom 2026-08-08, BOM.md (gelöscht 2026-12-05, veraltet) und `hardware/transmitter/PCB_DESIGN_BRIEF.md`. Wo das Konzept geändert wurde, gilt dieses Dokument.

## Function

OpenDriveHub-Handsender (Mode 2, Querformat, Panel 280 × 130 mm, Gehäuse 286 × 136 mm) mit **zwei Platinen**:
- **Main-PCB**: ESP32-S3, Display mit Touch, microSD, RTC, USB-C (Programmieren und Laden), Akku-Versorgung (1S2P-18650-Pack, Lader mit Power-Path, Soft-Latch-Taster), 3,3-V-Schiene.
- **IO-PCB**: Anschluss aller Bedienelemente per Kabel. Sie trägt I²C-Expander und ADCs und hängt per I²C-Bus an der Main-PCB.

Die Bedienelemente selbst sind **nicht** auf einer Platine montiert (Panel-Montage am Gehäuse). Es gibt keine Sub-PCBs (toggle3, illum3, encoder1, nav3) und keine Modul-Sockets mehr. Grund: ein einfacheres System und weniger verschiedene Platinen. Version 1 enthält nur das Nötigste.

## Interfaces

### Main-PCB
- ESP32-S3-WROOM-1U mit externer U.FL-Antenne (2,4 GHz).
- **Display:** Waveshare 3.5inch Capacitive Touch LCD (SKU 29318): IPS 480×320, ST7796S über SPI, FT6336U-Touch über I²C (decisions.md 2026-12-08). Anschluss J401, JST GH 1,25 mm 15-polig in der Belegung des Moduls. Modul 61,00 × 92,44 mm, aktive Fläche 48,96 × 73,44 mm. Das Kabel soll ≤ 50 mm lang sein, daher die Main-PCB nahe am Display.
- microSD am SPI2 des Displays, eigene CS.
- **USB-C-Buchse direkt auf der Platine: G-Switch GT-USB-7010ASV** (16 Kontakte, USB 2.0, SMD, Right-Angle, 3 A, Länge 7,35 mm; erhältlich bei LCSC/JLCPCB C2988369). Bei Mouser nicht gefunden, die Bauteile-Regel "Mouser" wird hier durchbrochen (Bestellung über JLCPCB/LCSC).
  - GND: A1B12 und B1A12; VBUS: A4B9 und B4A9.
  - CC1 (A5) und CC2 (B5): je eigener 5,1 kΩ 1 % nach GND (Sink). Beide Leitungen gehen zusätzlich über die Sheet-Pins CC1 und CC2 an den CC-Komparator auf dem Power-Sheet (Stromerkennung, siehe Power); nicht an den ESP32.
  - D+: A6 und B6 zu einem Netz, D−: A7 und B7 zu einem Netz, an IO20 / IO19.
  - SBU1/SBU2 offen. Schirm an GND.
  - ESD-Schutz an D+/D−: USBLC6-2SC6 (ST) ist verbaut (Pin 5 an VBUS); TVS SMF5.0A auf VBUS. Die Werte stammen aus einem Slkor-Datenblatt, das ST-Datenblatt ist nicht geprüft.
  - **Programmieren, Debuggen und Laden des Akkus** (seit 2026-11-14). VBUS speist den Power-Path-Lader BQ24074 (siehe Power). USB-Einstecken schaltet den Sender **nicht** ein, es lädt nur.
  - Der KiCad-Footprint `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` ist vom Nutzer bestätigt (passt).
- UART0-Header 1x4 (3V3, TX43, RX44, GND), Taster BOOT (GPIO0) und RESET (EN) auf der Platine.
- RTC **PCF85263AT** (NXP, SO-8, I²C 0x51, Batterie-Umschaltung eingebaut) mit Quarz 32,768 kHz (IQD LFXTAL084885, 6 pF; CL im Chip auf 6 pF stellen, Standard 7 pF) und CR1220 (Keystone 500). Grund: DS3231MZ+ kostet bei Mouser etwa 13 €, für Zeitstempel reichen etwa ±20 ppm.
- **Akku-Eingang:** JST-XH 2-polig (J201, S2B-XH-A, liegend) für den 1S2P-18650-Pack. Der Stecker schaut in die Akkubox; an dieser PCB-Kante liegt kein weiterer Anschluss (auch kein USB-C, microSD, Display, Link, UART oder Taster).
- **Ein/Aus:** Taster am Gehäuse, extern per Kabel an J202 (JST-XH 2-polig, ohne Polarität, liegt an einer anderen Kante als J201). Soft-Latch, siehe Power. Kein Schiebeschalter mehr.
- **Power-Signale am ESP32:** PWR_HOLD (IO17, Ausgang), BTN_N (IO18, Eingang, low = Taster gedrückt), CHG_N (IO8, Eingang, low = lädt), PGOOD_N (IO2, Eingang, low = USB-Eingang gültig), VBAT_MEAS_EN (IO47, Ausgang, high = Akku-Messteiler an), VBAT_ADC (IO9, ADC1).
- **I²C: zwei Busse** (Entscheidung des Nutzers). Link zur IO-PCB: 5-poliger JST-XH (3V3, GND, SDA, SCL, /INT); der Bus liegt an IO4/IO5, /INT an IO6. Zusätzlich ein lokaler Bus an IO15/IO16 für Touch (0x38) und RTC (0x51). Pull-ups 4,7 kΩ je Bus auf der Main-PCB.
- **Entfällt in V1:** Audio, Balancer-Anschluss. (Der Lader ist seit 2026-11-14 wieder enthalten: BQ24074.)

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

> Stand 2026-11-14 (Umbau laut decisions.md, Eintrag "Stromversorgung auf 1S2P-Pack, USB-C-Laden (BQ24074), Buck-Boost (TPS63000), Soft-Latch"). Der Schaltplan ist maßgeblich.

### Akku
- Quelle: **ein 18650-Pack 1S2P** (PALO, 3,7 V nominal, 5200 mAh, XH2.54-2P, 68 × 37 × 19 mm; Spannungsbereich 3,0–4,2 V). Schutzschaltung im Pack nach Händlerangabe. Alle Pack-Angaben (Kapazität, Schutz-Abschaltspannungen, Polung des Steckers) sind unverifiziert; mit den vorhandenen Angaben wird gearbeitet.
- Anschluss: JST-XH 2-polig (J201). Der Stecker schaut in die Akkubox, an dieser Kante kein weiterer Anschluss. Q201 und Lader sollen nahe an J201 liegen, die ungeschützte Leitung J201–Q201 kurz.
- **Verpolschutz:** P-FET Q201 **DMP2045U-7** (Diodes), Drain an Akku+, Source an VBAT_PROT, Gate an GND (Dauer-Ein). Grund: Der Akku liefert nur 3,0–4,2 V (Vgs bis −3 V), und der SI2369BDS-T1-GE3 ist bei −3 V nicht spezifiziert. DMP2045U-7: Rds(on) max 58 mΩ bei −2,5 V (ersetzt am 2026-12-05 den nicht lieferbaren DMP2035U-7, 45 mΩ).
- Es gibt keinen Schiebeschalter und keinen XT30 mehr; der alte 2S-LiPo (6,0–8,4 V) entfällt.

### Laden über USB-C (in V1 enthalten)
- Power-Path-Lader **BQ24074RGTR** (TI): VBUS vom USB-C-Stecker auf IN, Ausgang VSYS (4,4 V bei USB, sonst Akku). **Der Sender läuft beim Laden weiter.**
- Ladestrom etwa 1,0 A (ISET 887 Ω), Sicherheits-Timer etwa 9,1 h (TMR 68,1 kΩ; Standard 5 h wäre für 1 A auf 5,2 Ah zu kurz), TS fest 10 kΩ (kein NTC im Pack), ITERM offen (10 % von ICHG), CE an GND, EN1 = GND, EN2 = VSYS.
- **Eingangsstrom nach Quelle (seit 2026-11-14, zweite Runde):** ILIM hängt an einer Kette aus R203 1,15 kΩ in Reihe mit R222 2,21 kΩ nach GND; Q205 (2N7002) überbrückt R222. Ein CC-Komparator (U203 MCP6562, aus VBUS versorgt) vergleicht CC1 und CC2 mit etwa 0,68 V (VREF_CC aus VBUS über R217 100 kΩ / R218 15,8 kΩ); ein ODER-Gatter (U204 74LVC1G32) schaltet Q205.
  - Quelle bietet 1,5 A oder mehr (CC über der Schwelle): ILIM = 1,15 kΩ, Eingangsstrom etwa 1,40 A typ. (1,30–1,50 A; KILIM 1610 AΩ typ. für 0,5–1,5 A).
  - Standard-USB (z. B. USB-A-Netzteil am A-auf-C-Kabel): ILIM = 3,36 kΩ, Eingangsstrom etwa 0,45 A.
  - Funktioniert ohne ESP32 und bei ausgeschaltetem Sender. Beide Stromwerte sind nach der Datenblatt-Formel berechnet, nicht gemessen.
- **Ladezeit mit Standard-USB:** Bei etwa 0,45 A Eingangsstrom lädt der Akku langsamer als mit 1,0 A; die Ladung kann länger dauern als der Timer von etwa 9,1 h. Bei Timeout blinkt CHG_N; die Firmware muss das beachten (siehe Open points). TMR bleibt vorerst bei 68,1 kΩ (Entscheidung des Nutzers, decisions.md).
- Kein PD-Controller; die CC-Widerstände 5,1 kΩ (Rd) bleiben, die Stromerkennung wertet nur Rp der Quelle aus.
- CHG_N (IO8) und PGOOD_N (IO2) gehen an den ESP32 (Status Laden / USB-Eingang gültig).
- **USB-Einstecken schaltet den Sender nicht ein**, es lädt nur.
- Ein tiefentladener Pack (Schutz ausgelöst) muss vom BQ24074 **nicht** wieder angeladen werden können (Entscheidung des Nutzers). Die Firmware soll Tiefentladung vermeiden; bei Bedarf externer Teiler oder Vorladung.
- Betrieb mit USB ohne Akku: siehe Open points (Taster beim Flashen gedrückt halten).

### 3,3-V-Schiene
- **TPS63000DRCR** (TI, Buck-Boost, VIN 1,8–5,5 V) an VSYS; 3,3 V über Feedback-Teiler 1,0 MΩ / 178 kΩ mit 2,2 pF (ca. 3,31 V). Induktivität L201 2,2 µH, **Bourns SRN3012BTA-2R2M** (Isat 2,4 A typ., Irms 2,9 A typ., DCR 75/90 mΩ, 3,0 × 3,0 × 1,0 mm; vorher SRN3015BTA-2R2M mit Isat 2,1 A, zu knapp über der Stromgrenze). Ausgang 2 × 10 µF, Eingang 10 µF, PS/SYNC an GND (Power-Save). Keine 5-V-Schiene.
- Stromgrenze des TPS63000: 1,8 A typ., 2,0 A max. Isat 2,4 A liegt 0,4 A (20 % der 2,0-A-Stromgrenze) darüber; Isat ist nur typisch angegeben.
- Der TPS62933F (und seine Induktivität SRP7028A-4R7M) sowie die Schottky-Dioden SS24 entfallen.
- ESP32-S3 braucht 3,0–3,6 V und mindestens 0,5 A. WLAN-Sendespitze 355 mA. Hinzu kommen Display und IO-PCB; Summe siehe Strombudget (etwa 240 mA typisch, 630 mA Spitze).
- Die IO-PCB wird über den Link mit 3,3 V versorgt.

### Ein/Aus: Taster mit Soft-Latch
- Taster (extern, J202, ohne Polarität) legt VSYS über eine Si-Schaltdiode mit wenig Leckstrom (D201, 1N4148WS) auf PWR_EN (EN des TPS63000). Der ESP32 hält EN über IO17 (PWR_HOLD) und eine zweite Diode (D202) aktiv; IO18 (BTN_N, über Q202 2N7002) liest den Taster. BTN hat 10 kΩ (R213) nach GND, damit Leckstrom von D201 bei Wärme keinen falschen Tastendruck erzeugt.
- 22 µF (C210, X7R, 16 V, 1206) und 100 kΩ (R212) am EN-Knoten überbrücken Boot und Watchdog-Reset (τ = 2,2 s nominal). EN startet nach einem Reset bei etwa 2,7 V (3,3 V − VF von D202 bei kleinem Strom) und darf ab 1,2 V abschalten: Haltezeit nominal 2,2 s · ln(2,7/1,2) ≈ 1,8 s, mit −20 % Toleranz und etwa −15 % DC-Bias mindestens etwa 1,2 s. Ein Aus-Tastendruck wirkt nach dem Loslassen mit etwa 2,5–5 s Verzögerung (EN fällt von etwa 3,7 V auf 1,2–0,4 V).
- Firmware: PWR_HOLD sofort nach dem Boot auf high; bei Einschalten ohne USB und mit zu niedriger Akkuspannung sofort wieder aus.
- **Abschalten (langer Tastendruck oder Unterspannung):** Firmware fährt herunter (Daten sichern, Funk und Backlight aus), wartet bis BTN_N high ist (Taster losgelassen), setzt PWR_HOLD low und danach PWR_OFF (IO38) high und hält es. Q206 entlädt C210 über R223; EN fällt in etwa 10 ms unter 0,4 V (simulation.md). Solange der Taster gedrückt ist, bleibt EN über D201 an (R223 dann etwa 50 mW). Hängt die Firmware, schaltet PWR_HOLD low allein langsam ab (etwa 4 s).

### Akku-Spannungsmessung und Akku-Schutz
- Teiler R201/R202 100 kΩ / 100 kΩ mit 100 nF am Knoten an ADC1 (IO9), 12 dB: 2,10 V bei 4,2 V, **Vbat = Vadc × 2**. Strom bei eingeschalteter Messung etwa 21 µA bei 4,2 V.
- **Schaltbarer Teiler (seit 2026-11-14, zweite Runde):** Q203 (P-FET DMP2045U-7) schaltet R201 oben, Q204 (2N7002) zieht das Gate von Q203 nach GND (R215, R216 je 100 kΩ). Steuerleitung **VBAT_MEAS_EN an IO47** (Ausgang des ESP32, high = Messung an). Bei ausgeschaltetem Sender fließt kein Teilerstrom und es gibt keine Rückspeisung über IO9.
- Firmware: vor der Messung IO47 high, mindestens 25 ms warten (τ = 50 kΩ · 100 nF = 5 ms; 25 ms für 1 %, 35 ms für 0,1 %, siehe simulation.md), messen, danach IO47 low.
- **Akkuschutz in der Firmware:** Spannung an IO9 (gefiltert, mit Hysterese) überwachen und bei etwa 3,3 V abschalten (PWR_HOLD low, dann PWR_OFF high). Zusätzlich schützt die Schutzplatine im Pack (unverifiziert).
- **Kein Hardware-Unterspannungsschutz auf der Platine.** Der BQ24074 hat keine Tiefentladungsabschaltung, der TPS63000 schützt den Akku nicht (UVLO 1,5–1,8 V). Die frühere V2-Idee (Spannungswächter, der das Gate von Q201 sperrt) entfällt.
- Risiko: Stürzt die Firmware ab oder bleibt der Sender an, schützt nur noch die Schutzplatine des Packs.

### Kapazität und Laufzeit
- Kapazität 5200 mAh nominal (Händlerangabe). Eine Laufzeitanforderung gibt es nicht.

### Strombudget (Papierrechnung 2026-12-08, nicht gemessen)

3,3-V-Schiene:

| Verbraucher | typisch | Dauer-Maximum | Spitze | Quelle |
|---|---|---|---|---|
| ESP32-S3: Funk in RX (ESP-NOW hört dauernd) | 95 mA | 95 mA | – | Modul-Datenblatt v1.8, Tab. 6-4 (RX, CPU idle) |
| ESP32-S3: CPU 240 MHz, zwei Kerne | +34 mA | +60 mA | +60 mA | Tab. 6-6 (Differenz zu WAITI, Peripherie an) |
| ESP32-S3: Flash und Octal-PSRAM | +15 mA | +20 mA | +20 mA | Schätzung (Tab. 6-6 Fußnote 3: Flash 10 mA) |
| ESP32-S3: Senden 50 Hz, etwa 1,1 ms je Paket (5,5 %) | +14 mA | +14 mA | 355 mA statt 95 mA | Tab. 6-4 (802.11b 1 Mbit/s, 20,5 dBm) |
| Display mit Backlight | 63 mA | 63 mA | 63 mA | Waveshare-Wiki |
| microSD | 5 mA | 20 mA | 100 mA | Schätzung; 100 mA = Grenze der SD-Spezifikation |
| IO-PCB (3 × MCP23017, 2 × ADS1115, 6 Potis 10 kΩ, LEDs je 5 mA) | 15 mA (2 LEDs an) | 36 mA (6 LEDs an) | 36 mA | Annahmen aus dieser Datei |
| Rest (RTC, Pull-ups, Teiler aus) | < 1 mA | < 1 mA | < 1 mA | |
| **Summe 3,3 V** | **etwa 240 mA (0,8 W)** | **etwa 310 mA (1,0 W)** | **etwa 630 mA (2,1 W)** | |

Akku (TPS63000-Wirkungsgrad angenommen: 90 % bei 3,7 V, 85 % bei 3,0 V; nicht aus den Datenblattkurven abgelesen):
- Typisch etwa 0,24 A, Dauer-Maximum etwa 0,31 A (bei 3,7 V); Spitze etwa 0,82 A (bei 3,0 V).
- Laufzeit mit etwa 90 % nutzbarer Kapazität (4,7 Ah bis zur Abschaltung bei 3,3 V): **etwa 19 h typisch, etwa 15 h im Dauer-Maximum.**

Prüfungen:
- TPS63000 im Boost bei 3,0 V und 630 mA: Spulenstrom etwa 0,82 A Mittel plus etwa 0,1 A halber Ripple, also etwa 0,93 A Spitze. Abstand zur Stromgrenze (1,8 A typ.) und zu Isat von L201 (2,4 A typ.) ist groß; L201 sättigt nur bei Kurzschluss oder Anlauf an der Stromgrenze.
- Lader (VSYS 4,4 V, linearer Pfad): Eingangsstrom typisch etwa 0,20 A, Dauer-Maximum etwa 0,26 A, Spitze etwa 0,56 A. Mit Standard-USB (0,45 A) und ohne Akku reicht das in der Spitze nicht (Senden, SD-Schreiben und alle LEDs gleichzeitig); mit Akku liefert der Akku die Differenz. Ohne Akku nur zum Flashen betreiben (deckt sich mit dem offenen Punkt „USB-Versorgung ohne Akku“).
- Laden während des Betriebs mit Standard-USB: für den Akku bleiben nur etwa 0,25 A. Mit einer 1,5-A-Quelle (1,40 A) bleibt der volle Ladestrom von 1,0 A.
- Link-Stecker J501 (XH) und Q201 (58 mΩ, etwa 40 mW in der Spitze) sind unkritisch.

## Environment

Nicht festgelegt.

## Mechanical

- Hohlraum des Oberteils ca. 268 × 122 × 27 mm. Gehäuse-Ecksäulen bei (±129, ±56) mm, dort keine Platine. Die Batterie liegt im Unterteil bei (0, −25).
- Die USB-C-Panelbuchse liegt bei (80, −Y-Wand), mit Biegeradius für das Kabel.
- **Main-PCB:** so klein wie möglich, Größe frei (Stand 2026-12-05). Es gibt noch kein Gehäuse für die Main-PCB; die früheren Maße (80 × 65 mm, dann 90 × 75 mm) gelten nicht mehr, das Board wird neu gemacht. Nahe am Display (Kabel ≤ 50 mm).
- **IO-PCB:** Größe offen. Sie soll klein sein und ins Gehäuse passen. Die Größe wird mit dem Gehäuse abgestimmt.
- Befestigung mit M2-Löchern in den Ecken.
- Elementpositionen: `hardware/transmitter/parts/layout_front.scad` (Quelle der Wahrheit für Maße, bei Widerspruch gilt .scad).

## Constraints

- Mehrere hierarchische Schaltplan-Sheets.
- Nur KiCad-10-Standardbibliotheken, keine eigenen Symbole oder Footprints, soweit möglich. Ausnahmen möglich: Footprint der Induktivität L201 (Bourns SRN3012BTA-2R2M; eigener Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` nach dem Land pattern des Bourns-Teils, im Schaltplan zugeordnet) und microSD (Nutzer tauscht später).
- Für die Bedienelemente gibt es keine Footprints, weil sie nicht auf der Platine sitzen.
- Fertigung bei JLCPCB; Bauteile von Mouser; Reflow mit Heizplatte und Schablone.
- **Layout und Platzierung macht CopperChat** in einer späteren Session. Der Brief (§9.5) nennt noch den Nutzer; das gilt nicht mehr.
- **Layout-Randbedingung Akku:** J201 (Akku) schaut in die Akkubox; an dieser PCB-Kante liegt kein weiterer Anschluss. Q201 und BQ24074 nahe an J201.
- Version 1 mit minimalem Umfang.

## Acceptance criteria

- ERC sauber, DRC sauber, Netz- und Footprint-Liste für beide Platinen.
- Es werden nur zwei Platinenarten bestellt (Main und IO).
- Alle 29 digitalen Eingänge, 6 LED-Ausgänge und 6 analogen Eingänge sind per Firmware-Test nutzbar.
- Akku-Spannung ist per Firmware lesbar (Vbat = Vadc × 2): IO47 (VBAT_MEAS_EN) high, mindestens 25 ms warten, IO9 lesen, IO47 low. Bei IO47 low fließt kein Teilerstrom aus dem Akku.
- Der Akku lädt über USB-C, und der Sender läuft dabei weiter; CHG_N (IO8) und PGOOD_N (IO2) sind per Firmware lesbar.
- Der Eingangsstrom des Laders richtet sich nach der Quelle, ohne ESP32: Quelle mit 1,5 A oder mehr: ILIM 1,15 kΩ (etwa 1,40 A typ., 1,30–1,50 A); Standard-USB: ILIM 3,36 kΩ (etwa 0,45 A). Beim ersten Aufbau mit beiden Quellentypen messen (die Werte sind berechnet, nicht gemessen).
- Einschalten per Taster (Soft-Latch): Der Sender bleibt nach dem Loslassen an (PWR_HOLD) und übersteht Boot und Watchdog-Reset; ein langer Tastendruck fährt die Firmware herunter, danach schaltet sie die Versorgung über PWR_OFF (IO38) in etwa 10 ms ab. USB-Einstecken allein schaltet nicht ein.
- Die Firmware schaltet bei etwa 3,3 V Akkuspannung ab (PWR_HOLD low, dann PWR_OFF high).
- Beide Platinen passen ins Gehäuse (Prüfung über STEP-Export und `assembly_check.scad`).

## Open points

### Annahmen (vom Nutzer freigegeben)
- **Link Main ↔ IO:** 5-poliger JST-XH (3V3, GND, SDA, SCL, /INT). Kabellänge offen.
- **LEDs der Taster:** 3,3 V, ca. 5 mA, Vorwiderstand 270 Ω (rot/gelb/grün; bei blau/weiß ändern).
- **Ein/Aus:** Taster am Gehäuse per Kabel (J202, 2-poliger XH) mit Soft-Latch (Nutzerentscheidung 2026-11-14); ersetzt den Schiebeschalter.
- **Joystick-Belegung** wird später gemessen; die Stecker pro Achse sind gleich belegt.
- **USB-C** direkt auf der Main-PCB (GT-USB-7010ASV), Laden über BQ24074 (seit 2026-11-14).
- **Display:** Waveshare 3,5" IPS (ST7796S + FT6336U) an J401 (JST GH 15-polig).
- **RTC:** PCF85263AT (NXP, SO-8, 0x51) mit Quarz LFXTAL084885 (6 pF) und CR1220 (Keystone 500). **Buck-Boost:** TPS63000DRCR.
- **Akku:** 1S2P-18650-Pack, 5200 mAh, Pack-Angaben unverifiziert (Nutzer: nicht streng).
- **Tiefentladener Pack:** Der BQ24074 muss ihn nicht wieder anladen (Nutzer).

### Offen
- **GT-USB-7010ASV:** Footprint vom Nutzer bestätigt. Offen bleibt nur der Bestellweg (LCSC/JLCPCB C2988369, nicht bei Mouser gefunden).
- **Display-Kabel:** selbst gecrimpt (GH auf GH, 15-polig, gleichsinnig), Länge nach Gehäuse; Teile siehe parts.md.
- **Analoge Eingänge** laufen über I²C-ADCs. Wenn die Latenz stört, gehen sie direkt an die Main-PCB.
- **Größe der IO-PCB und Position** im Gehäuse (25 Stecker). Klären, sobald das Gehäusemodell vorliegt.
- **Entprellung** von Tastern und Drehgebern (RC oder Firmware); externe Pull-ups bei langen Kabeln.
- **Akku-Schutz:** nur Firmware (Abschaltung bei etwa 3,3 V über PWR_HOLD) und Schutzplatine im Pack (unverifiziert); kein Hardware-Wächter (V2-Idee entfällt). Offen: Verhalten des Packs messen (Leerlaufspannung, Abschaltspannungen, Polung des XH-Steckers).
- **Batterie im Gehäuse:** Das Dokument nennt unter Mechanical die Batterie bei (0, −25); der Pack misst 68 × 37 × 19 mm (vorher 80 × 35 × 15 mm). Passform in der Akkubox prüfen.
- **Laufzeit und Strombudget:** auf dem Papier gerechnet (siehe Strombudget): etwa 15–19 h. Beim ersten Aufbau Strom aus dem Akku messen (Funk an, Display an, SD schreibt); Wirkungsgrad des TPS63000 ist angenommen.
- **Ladezeit mit Standard-USB:** Eingangsstrom nur etwa 0,45 A (ILIM 3,36 kΩ), Timer etwa 9,1 h (TMR 68,1 kΩ, vom Nutzer vorerst so belassen). Die Ladung kann länger als der Timer dauern; Timeout (CHG_N blinkt) in der Firmware beachten. Nach der ersten Messung mit Standard-USB neu bewerten.
- **CC-Komparator (U203 MCP6562, U204 74LVC1G32):** Die Schwelle 0,68 V (aus VBUS) liegt bei realen Quellen (etwa 0,41 V Standard, 0,92 V bei 1,5 A) etwa 0,25 V von beiden Werten entfernt; an der Spezifikationsgrenze (0,66 V / 0,70 V) ist die Trennung nicht sicher. Das MCP6562-Datenblatt ist geprüft (decisions.md 2026-11-14). Bei Bedarf feste Referenz nachrüsten.
- **USB-Versorgung ohne Akku (Papierprüfung 2026-11-14, nicht gemessen):** Mit USB allein liegt VSYS bei 4,4 V, der Taster startet den Sender. Der ROM-Bootloader setzt PWR_HOLD (IO17) nicht, EN fällt nach etwa 1,2 bis 1,8 s ab (Schätzung aus τ = 2,2 s). Beim ersten Flashen, im Download-Modus oder bei Recovery bleibt der Taster deshalb gedrückt (Entscheidung des Nutzers, kein Jumper). Weitere Flashes laufen per OTA. Beim ersten Aufbau messen: Strom aus dem USB-Port und VSYS bei WLAN-Last (ohne Akku kein Puffer für Lastspitzen); Verhalten von CHG_N ohne Akku (nur zur Information).
- **Induktivität L201:** SRN3012BTA-2R2M (Isat 2,4 A typ.) liegt 0,4 A (20 % der 2,0-A-Stromgrenze) über der Stromgrenze des TPS63000 (2,0 A max.); Isat ist nur typisch angegeben. Eigener Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` nach dem Land pattern des Bourns-Teils ist angelegt und zugeordnet. Alternative mit mehr Reserve: SRP3012TA-2R2M (Isat 3,4 A, Land pattern unklar).
- **Touch-RST** (J401 Pin 15) teilt sich IO21 mit TFT_RST (LCD-RST, Pin 10); keine eigene Pinmap-Zuordnung.
- **Quarz Y401:** Lastkapazität 6 pF; die Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF).
- **CR1220 im Keystone-500-Halter:** Passform offen (Keystone nennt BR1212, CR1216, CL1220, CR1225). Pad 1 = Plus ist nicht belegt.
- **Firmware Soft-Latch:** Halten von IO17 im Deep-Sleep (RTC-Hold) laut decisions.md geprüft, Light-Sleep-Pegel ist Annahme; Bootzeit messen.
- **VBUS-Erkennung am ESP32:** PGOOD_N (IO2) zeigt an, ob der USB-Eingang gültig ist; Nutzung mit USB-Serial-JTAG nicht geprüft.
- **Beleuchtete Taster:** Mouser-MPN fehlt.
- Umgebung, EMV, Zertifizierung.
