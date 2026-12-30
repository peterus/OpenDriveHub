---
doc: decisions
status: draft
user_edited: false
approved_at:
---
# Decisions

<!-- Append-only log. Each entry: date, title, decision, rationale, alternatives, session.
The agent adds entries with doc_append; the server formats them. -->

## 2026-10-20 — Module entfallen, Bedienelemente direkt auf die Hauptplatine
Entscheidung: Schalter, Sensoren und Ähnliches werden direkt auf der Hauptplatine bestückt. Die 8 Modul-Sockets samt TCA9548A, PCF8574A und Modul-/INT-Leitungen entfallen.
Grund: einfacheres System und weniger verschiedene Platinen zu bestellen.
Verworfen: die modulare Lösung des Handoffs vom 2026-08-08. Die Entscheidung "Dual-I²C-Isolation" aus dem Handoff ist damit überholt.

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — LiPo-Laden in Version 1 gestrichen
Entscheidung: Version 1 enthält keine Lade-Elektronik für den LiPo. Der BQ25798 steht damit zur Streichung an.
Grund: Reduktion auf das, was die erste Version unbedingt braucht.
Offen: wie der Sender stattdessen versorgt wird. Siehe Open points in requirements.md.

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — Versorgung bleibt 2S-LiPo, ohne Laden auf der Platine
Entscheidung: Der Sender wird weiter aus einem 2S-LiPo gespeist. Geladen wird der Akku nicht auf der Platine.
Grund: Zeit und Kosten in V1 sparen.
Folge: BQ25798 entfällt; der 3,3-V-Buck hängt direkt am Akku (hinter Verpolschutz).
Verworfen: Charger auf der Platine (Handoff 2026-08-08).

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — Joystick JH-D400X-R4, 2 Stück
Entscheidung: Zwei Joysticks vom Typ JH-D400X-R4 (Potentiometer, 10 kΩ je Achse, Litzenanschluss). Angebunden über ADC1 des ESP32-S3.
Rationale: Vorgabe des Nutzers. Das Datenblatt nennt keine Pinbelegung; durchmessen vor dem Verdrahten.

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — Zwei Platinen: Main-PCB und IO-PCB über I²C
Entscheidung: Das Gerät besteht aus Main-PCB und IO-PCB. Die IO-PCB trägt alle Element-Stecker, I²C-Expander und I²C-ADCs und hängt per I²C-Bus (plus 3V3, GND, /INT) an der Main-PCB.
Rationale: 19 Element-Stecker und rund 35 Signale passen schlecht auf die 80 × 100 mm große Main-PCB. Der I²C-Bus bleibt das Grundgerüst wie vorher, die Chips der alten Module sitzen jetzt gemeinsam auf der IO-PCB.
Verworfen: eine einzige große Platine; Direktanschluss der Taster an ESP32-GPIO (zu wenige Pins neben SPI und I²S); Modul-System mit Mux.

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — Bedienelemente: 3-stellige Schalter, Joystick Z und Taster genutzt
Entscheidung: Die 6 Schalter werden als 3-stellig geplant (je 2 Eingänge). Z-Achse und Taster der Joysticks werden genutzt. Je Element ein Stecker.
Folge: 29 digitale und 6 analoge Eingänge, also zwei Expander und zwei ADCs auf der IO-PCB.
Rationale: Vorgabe des Nutzers; ein 3-stelliger Schalter lässt sich nicht nachträglich auf 2 Eingänge reduzieren, ein 2-stelliger passt auf den 3-stelligen Platz.

*Session: Session 1 (#1, requirements)*

## 2026-10-20 — Layout macht CopperChat
Entscheidung: Platzierung und Routing erledigt CopperChat in einer späteren Session. Der Nutzer layoutet nicht selbst.
Folge: Die Aussage im alten Handoff (Layout durch den Nutzer in der GUI) gilt nicht mehr. Die Anforderungen müssen für den Layout-Schritt vollständig sein: Platinengröße, Steckerpositionen, Antennenbereich.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Ein einheitlicher Steckertyp: JST-XH
Entscheidung: Alle Element-Stecker auf der IO-PCB sind JST-XH (2,5 mm) mit je nach Element 2 bis 5 Polen. Ein Stecker pro Element.
Rationale: Vorgabe des Nutzers: leicht zu kaufen, crimpbar, polungssicher, ein Typ. XH ist stabiler als PH und steht schon im Brief (Sub-PCB-Stecker). Das Raster ist größer, die IO-PCB wird dadurch breiter.
Verworfen: JST-PH 2,0 mm (kleiner, aber filigraner zum Crimpen), gemischte Steckertypen. Auf Vorschlag; der Nutzer kann noch widersprechen.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Audio und Balancer-Anschluss entfallen in V1
Entscheidung: V1 hat weder Audio (MAX98357A, Lautsprecher) noch einen Balancer-Anschluss. Der Ein/Aus-Schiebeschalter sitzt am Gehäuse, nicht auf der Platine.
Rationale: Umfang reduzieren. Audio kann später mit einer 5-V- oder 3,3-V-Stufe nachgerüstet werden.
Folge: Die 5-V-Schiene entfällt ganz. Ohne Balancer-Anschluss gibt es keine Zellenüberwachung; nur die Gesamtspannung wird gemessen.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Drei Expander wegen LED-Ausgängen der Taster
Entscheidung (unter Annahme): Die 6 Taster sind die beleuchteten Taster aus dem Brief. Damit braucht die IO-PCB 29 Eingänge plus 6 LED-Ausgänge, also 35 I/O und drei MCP23017 statt zwei.
Rationale: 32 I/O reichen nicht. Alternative wäre ein separater LED-Treiber; drei Expander sind einfacher.
Offen: der Nutzer muss bestätigen, dass die Taster LEDs haben.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Joystick-Anschluss: Stecker pro Achse und für den Taster
Entscheidung (Vorschlag): Jeder JH-D400X-R4 bekommt 3 × 3-polige XH-Stecker (je Achse) und 1 × 2-poligen für den Taster. Damit hat die IO-PCB 25 Stecker, aber nur die Polzahlen 2 bis 5.
Rationale: Der Nutzer nannte zwei Stecker oder einen je Achse als Option. Die Aufteilung hält die Steckerzahl pro Typ klein und kommt ohne 9- bis 11-polige Stecker aus.
Verworfen: ein 11-poliger Stecker.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — MCP23017 und ADS1115 als Chips der IO-PCB
Entscheidung: 3 × MCP23017 (SOIC-28W) für Eingänge und LED-Ausgänge, 2 × ADS1115 (VSSOP-10) für die Joystick-Achsen.
Rationale: MCP23017 hat /INT, 16 I/O und Adressen 0x20–0x22; GPA7 und GPB7 sind nur Ausgänge, was zu den 6 LEDs passt. ADS1115 reicht mit etwa 250 Hz je Achse für 100 Hz Update. Beide laufen mit 400 kHz am selben I²C-Bus ohne Mux.
Offen: ADS1115-Datenblatt wurde nicht geladen, die Werte sind nicht verifiziert.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Joystick bleibt JH-D400X-R4 (Poti, 3 Achsen)
Entscheidung: Es bleibt beim analogen Poti-Joystick JH-D400X-R4 mit 3 Achsen und Taster.
Rationale: Hall-Gimbals (RadioMaster, FrSky, Jumper) liegen grob bei 15–40 € pro Stück (Schätzung, Preise nicht geprüft) und sind dem Nutzer zu teuer. Sie haben außerdem keine Z-Achse und keinen Taster. Thumbsticks (ALPS RKJXV1224005, PS2-Module) haben zu wenig Weg für große Griffe.
Verworfen: Hall-Gimbals, Thumbsticks.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — USB-C-Stecker direkt auf der Main-PCB, USB-Speisung per Dioden-Oder
Entscheidung: Auf der Main-PCB sitzt ein einfacher USB-C-Stecker (2.0, nur Programmieren und Debuggen, kein Laden). Das externe Panel-Pigtail aus dem Brief entfällt als Anforderung. VBUS speist den Buck über eine Diode, der Akkupfad ebenfalls über eine Diode (Oder-Verknüpfung).
Rationale: Wunsch des Nutzers; Programmieren ohne Akku. Die Diode im Akkupfad verhindert Rückspeisung in den Akku, weil der Verpolschutz-P-FET in beide Richtungen leitet.
Folge: Der EN-Teiler des TPS62933 darf kein 6-V-UVLO setzen, weil VIN bei USB nur etwa 4,5 V hat. Der Akkuschutz läuft über die Firmware (Messung am ADC).
Offen: Die Position der USB-C-Buchse muss zur Gehäuseöffnung passen; der Brief nennt (80, −Y-Wand). Die Buchse muss dann am Platinenrand dort liegen.

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Buck TPS62933F, RTC DS3231MZ, USB-C GT-USB-7010ASV, Display-Platzhalter
Entscheidung: Buck TPS62933FDRLR (FCCM; der Nutzer hat ihn vorrätig), RTC DS3231MZ+ (SO-8), USB-C-Buchse G-Switch GT-USB-7010ASV, für das Display zunächst ein Platzhalter-Header.
Rationale: Der F-Typ hat gleiche Pinbelegung und Auslegung wie die PFM-Variante, Ruhestrom 125 µA statt 12 µA und festen Takt. Für Ein/Aus und Akkubetrieb in V1 akzeptabel. Der MZ hat ±5 ppm, reicht für einen Sender, und sein KiCad-Symbol existiert. Das Display ist noch nicht gekauft.
Nachteil: Die USB-C-Buchse gibt es bei LCSC/JLCPCB (C2988369), nicht bei Mouser. Das Datenblatt war nicht ladbar, die Mechanik ist unverifiziert.
Verworfen: DS3231SN (kein eigenes KiCad-Symbol), PFM-Variante (der Nutzer hat nur den F).

*Session: Session 1 (#1, requirements)*

## 2026-10-22 — Zwei I²C-Busse auf der Main-PCB
Entscheidung (Nutzer): Ein Bus für die IO-PCB (I2C_IO_SDA/SCL an IO4/IO5, mit IO_INT an IO6, Link-Stecker J501), ein lokaler Bus für Touch (0x38) und RTC (0x68) (I2C_LOC_SDA/SCL an IO15/IO16). Pull-ups 4,7 kΩ je Bus auf der Main-PCB (R401/R402 lokal, R501/R502 Link); /INT 10 kΩ (R503).
Grund: Ein Kabelfehler zur IO-PCB blockiert Touch und RTC nicht.
Folge: architecture.md (Pinmap, Open points) nennt noch einen Bus an IO4/IO5; IO15/IO16 sind in der Pinmap bisher "Spare". IO15/IO16 sind auch die 32-kHz-Quarzpins des Moduls, am N16R2 aber frei.
Offen: Pinmap in architecture.md nachziehen.

*Session: Schenatic (#2, schematic)*

## 2026-10-22 — Main-Schaltplan: Annahmen bei Platzhalter-Display, Akku-ADC und USB-Pfad
Entscheidung (Annahmen, vom Nutzer nicht widersprochen, aber nicht freigegeben):
1. Touch-RST des Display-Headers (J401 Pin 13) teilt sich TFT_RST (IO21), da die Pinmap keinen eigenen Pin hat. Pin 14 des 1x14-Headers ist ein zweiter GND (Platzhalter).
2. Akku-Pfad: XT30 (J201) -> Schalter-XH (J202) -> AO3401A (Q201, Source zur Last, Gate an GND) -> Netz VBAT_SW -> Schottky SS24 (D201) -> VIN. VBUS -> TVS SMF5.0A (D203) und SS24 (D202) -> VIN. PWR_FLAG an VIN, +3V3, GND, VBAT_RTC.
3. Akku-Teiler R201 100 kΩ / R202 47 kΩ + 100 nF an VBAT_ADC (IO1): bei 8,4 V sind das 2,69 V. Die ESP32-Notizen nennen für 11 dB Dämpfung nur etwa 2,5 V als sicher (nicht geprüft). Vorschlag: R202 auf 39 kΩ ändern (8,4 V -> 2,36 V). Noch nicht geändert.
4. Induktivität L201: Footprint Bourns SRP7028A_7.3x6.6mm ist eine Annahme, MPN und Sättigungsstrom (>= 5,8 A empfohlen) sind offen.
5. USB-C: Schirm direkt an GND, CC1/CC2 je 5,1 kΩ, SBU offen; Pad-Mechanik nicht gegen die Herstellerzeichnung geprüft.
6. microSD: Footprint DM3AT hat 11 Pads, das Symbol 9 Pins (SHIELD als ein Pin); Zuordnung vor dem Layout prüfen. DAT1/DAT2 offen (SPI-Modus).
7. Ungenutzte ESP32-Pins (IO2, IO3, IO8, IO17, IO18, IO35-37, IO39-42, IO45-48) sind mit No-Connect markiert.
Grund: nichts erfinden, was die Docs nicht festlegen; Annahmen stehen hier zur Prüfung.

*Session: Schenatic (#2, schematic)*

## 2026-10-22 — Akku-Teiler R202 auf 39 kΩ geändert
Entscheidung: R202 (unterer Teilerwiderstand zum ADC IO1) ist jetzt 39 kΩ statt 47 kΩ, R201 bleibt 100 kΩ. Bei 8,4 V liegen damit 2,36 V am ADC (vorher 2,69 V), bei 6,0 V 1,68 V.
Grund: Die ESP32-Notizen nennen für 11 dB Dämpfung nur etwa 2,5 V als sicher (nicht gegen das Datenblatt geprüft).
Hinweis: Die Unterspannungsschwelle der Firmware (etwa 6,4 V) muss mit dem Teilerverhältnis 139/39 berechnet werden. Die ADC-Kalibrierung des Moduls ist offen.

*Session: Schenatic (#2, schematic)*

## 2026-11-04 — Akku-Teiler R202 auf 33 kΩ, Prüfungen von L201, AO3401A, USBLC6, DS3231, Batteriehalter
Entscheidung: R202 ist jetzt 33 kΩ (R201 bleibt 100 kΩ), vorher 39 kΩ. Bei 8,4 V liegen 2,08 V am IO1 (39 kΩ: 2,36 V), bei 6,4 V (Abschaltschwelle) 1,59 V, bei 6,0 V 1,50 V. Divisor 133/33 = 4,03.
Grund: Nach meiner Erinnerung (nicht aus dem Datenblatt geprüft) endet der ADC-Bereich des ESP32-S3 bei 12 dB Dämpfung bei etwa 2,45 V. 2,36 V lassen mit 1 %-Widerständen und 8,4 V bis 8,5 V Akku kaum Reserve. Der Teilerstrom beträgt 63 µA, 100 nF am Knoten bleibt.
Prüfung L201 (Quelle: Bourns-Datenblatt SRP7028A, Rev. 06/24): SRP7028A-4R7M hat 4,7 µH, Isat 10 A, Irms 5,5 A, DCR 37 mΩ typ., 7,3 × 6,6 × 2,8 mm. Rippel bei 8,4 V, 3,3 V, 500 kHz etwa 0,85 A, Spitze etwa 1,5 A. Der KiCad-Footprint L_Bourns_SRP7028A_7.3x6.6mm passt, die Pads sind aber 2,95 mm breit, das Datenblatt empfiehlt 2,5 mm. Mouser-Bestand war nicht abrufbar. Alternative bei Platzmangel: Coilcraft XAL5030-472MEC (5 × 5 mm, 5,9 A), unverifiziert.
Prüfung AO3401A: Vgs max ±12 V, bei 8,4 V (Vgs = −8,4 V) zulässig. Rds(on) 44 mΩ typ. bei −4,5 V, bei 1 A höchstens 55 mV Abfall. Pinbelegung G=1, S=2, D=3 stimmt mit dem KiCad-Symbol.
Prüfung USBLC6-2SC6: Pin 5 (VBUS) muss an VBUS, nicht an GND. Die Schaltung entspricht dem. Das Datenblatt war nicht ladbar, Pinbelegung und Werte stammen aus dem Gedächtnis, keine Notizen angelegt.
Prüfung DS3231MZ+: Das Datenblatt war nicht ladbar, keine Notizen angelegt.
Batteriehalter BT401: Footprint Keystone_500 ist laut KiCad-Beschreibung für CR1220 (THT, Pad-Abstand 9,98 mm). Polarität (Pad 1 = +) und Mouser-Bestand sind nicht geprüft. Der LINX BAT-HLD-012-SMT ist laut Händlern für CR1216/1225, nicht für CR1220.
Offen: Datenblätter von USBLC6-2SC6 und DS3231M liegen nicht vor. Wenn sie unter .kicad-agent/uploads/ abgelegt werden, lassen sich die Notizen erstellen.

*Session: Schenatic (#2, schematic)*

## 2026-11-04 — RTC: PCF85263AT statt DS3231MZ+
Entscheidung: Die RTC ist jetzt NXP PCF85263AT (SO-8) mit Quarz Y401 (32,768 kHz, Last 7 pF, Crystal_SMD_3215-2Pin_3.2x1.5mm). Der DS3231MZ+ entfällt.
Grund: Der DS3231MZ+ kostet bei Mouser etwa 13 €. Für Zeitstempel im Handsender reichen ±20 ppm. PCF85263AT und MCP7940N waren preislich gleich. Gewählt wurde der PCF85263AT: Lastkondensatoren sind intern (CL 6/7/12,5 pF wählbar), VDD 0,9–5,5 V, VBAT 0,9–5,5 V, Strom 320 nA typ., Batterie-Umschaltung eingebaut (Standard Vth = 1,5 V), I²C-Adresse 0x51. Beim MCP7940N hätte man zwei externe C0G-Kondensatoren (um 6,8 pF) gebraucht, und die Software muss VBATEN setzen. Quelle: NXP-Datenblatt Rev. 5.4 (Mouser-Link nicht ladbar), Notizen in docs/parts/PCF85263AT/notes.md.
Schaltung: SDA und SCL am Bus I2C_LOC (4,7 kΩ Pull-ups auf R401/R402), VDD an +3V3 mit C401, VBAT an CR1220 BT401 mit 100 nF C403, OSCI/OSCO am Quarz, INTA unbenutzt (No-Connect).
Hinweis für die Firmware: Nach dem Reset gibt INTA standardmäßig 32,768 kHz aus (INTAPM=00). Vor der Nutzung als Interrupt INTAPM=10 setzen oder die Ausgabe abschalten. Die I²C-Adresse 0x51 (RTC) ist neu, Touch 0x38 und die IO-PCB-Adressen bleiben ohne Kollision.
Offen: Quarz mit passender Lastkapazität (7 pF angenommen) aussuchen. Pull-up-Wert 4,7 kΩ statt der vorgeschlagenen etwa 2,7 kΩ bei 400 kHz ist unkritisch auf kurzem Bus.

*Session: Schenatic (#2, schematic)*

## 2026-11-04 — Unterspannungsschutz: V1 nur Firmware, Hardware-Wächter für V2
Entscheidung (Nutzer): In V1 gibt es keinen Hardware-Unterspannungsschutz für den Akku. Die Firmware warnt und schaltet unter etwa 6,4 V ab (Teilerverhältnis 133/33, ADC1 an IO1, 12 dB).
Grund: Der Aufwand für einen Spannungswächter mit Hysterese (etwa 7 bis 10 Teile) lohnt sich für V1 nicht.
Für V2 vorgemerkt (Variante A): Ein Spannungswächter oder Nanopower-Komparator sperrt den P-FET Q201 (Gate heute fest an GND) unter etwa 6,4 V, Wiedereinschalten bei etwa 7,0 V (Hysterese). Dazu ein N-FET (z. B. 2N7002) als Gate-Schalter mit Pull-up zur Source und ein Wächter am Akku vor dem FET. Der Schutz muss den Akku abtrennen, nicht den EN-Pin des Bucks, weil der Buck mit USB allein (etwa 4,4 V) starten muss. Ein passender Wächter ist noch nicht ausgesucht, MPN und Datenblatt fehlen.
Alternative zu V2: ein 2S-Schutzmodul am Akkukabel (keine Änderung am Schaltplan).
Risiko in V1: Stürzt die Firmware ab oder bleibt der Sender eingeschaltet, kann der Akku tiefentladen werden.

*Session: Schenatic (#2, schematic)*

## 2026-11-05 — Mouser-Prüfung: Q201 auf SI2369BDS, Quarz Y401 6 pF, Titelblöcke gesetzt
Entscheidung: (1) Q201 ist jetzt SI2369BDS-T1-GE3 (Vishay) statt AO3401A. Grund: AO3401A ist bei Mouser nicht gelistet. Der Vishay-Typ hat Vds −30 V, Rds(on) max. 39 mΩ bei −4,5 V (59 mV bei 1,5 A), Id −5,6 A, Vgs −20/+16 V, Pins G=1, S=2, D=3 und passt zum KiCad-Symbol Transistor_FET:AO3401A. Mouser 78-SI2369BDS-T1-GE3, 312431 auf Lager, ab 0,636 €. Alternative: SI2343CDS-T1-BE3 (Rds(on) 75 mΩ max., ab 0,817 €). Quelle: Vishay-Datenblätter Rev. B.
(2) Quarz Y401: IQD LFXTAL084885 (32,768 kHz, 6 pF, 3,2 × 1,5 mm, Mouser 449-LFXTAL084885, ab 0,783 €) statt 7 pF. Ein 7-pF-Quarz in 3,2 × 1,5 mm war bei Mouser nicht zu finden. Die Firmware muss CL im PCF85263A auf 6 pF stellen (Standard 7 pF).
(3) Batteriehalter BT401: Keystone 500 (Mouser 534-500, ab 1,27 €, 33911 auf Lager). Der Footprint passt bei Abstand und Bohrung. Keystone nennt als Zellen BR1212, CR1216, CL1220 und CR1225, CR1220 steht nicht ausdrücklich dabei. Pad 1 = Plus ist nicht belegt.
(4) Titelblöcke aller fünf Blätter gesetzt: Titel je Blatt, Rev. 0.1, Datum 2026-11-05, Firma OpenDriveHub, Kommentar 1 "Schaltplan V1, Entwurf".
(5) Mouser-Stand: SRP7028A-4R7M 1326 auf Lager, ab 0,946 €; PCF85263AT/AJ 154761 auf Lager, ab 1,30 €; USBLC6-2SC6 168029 auf Lager, ab 0,464 €; SS24 (Taiwan Semiconductor) 19696 auf Lager; ESP32-S3-WROOM-1U-N16R2 727 auf Lager, ab 5,40 €; TPS62933FDRLR nur 1 auf Lager (8000 erwartet am 2026-12-03), der Nutzer hat den Baustein vorrätig.

*Session: Schenatic (#2, schematic)*

## 2026-11-05 — GPIO-Pinmap der Main-PCB geprüft (Stand Schaltplan 2026-11-05)
Entscheidung: Die Pinmap im Schaltplan ist gegen das Espressif-Datenblatt v1.8 geprüft (Recherche-Agent) und ohne Konflikt. Sie ersetzt die Tabelle in architecture.md (dort noch alt, ein Bus an IO4/IO5; der Abschnitt liegt außerhalb des Schreibbereichs der Schaltplan-Session und muss in einer Architektur-Session angepasst werden).
Belegung (Funktion / GPIO / Modulpin): BOOT IO0 / 27; Akku-ADC (ADC1_CH0) IO1 / 39; I²C Link SDA/SCL IO4/IO5 / 4/5; /INT von der IO-PCB IO6 / 6 (10 kΩ Pull-up); Touch-INT IO7 / 7; Display DC IO9 / 17; Display CS IO10 / 18; SPI2 MOSI/SCK/MISO IO11/IO12/IO13 / 19/20/21; SD CS IO14 / 22; I²C lokal SDA/SCL IO15/IO16 / 8/9 (Touch 0x38, RTC 0x51); Display RST und Touch-RST IO21 / 23; Backlight IO38 / 31; USB D−/D+ IO19/IO20 / 13/14; UART0 TX/RX IO43/IO44 / 37/36. Frei mit No-Connect: IO2, IO3, IO8, IO17, IO18, IO35–37, IO39–42, IO45–48.
Prüfergebnis: Alle Pins sind am N16R2 frei nutzbar (IO35–37 bei Quad-PSRAM, IO26–32 nicht herausgeführt). Strapping (IO0 mit internem Pull-up und Taster; IO3, IO45, IO46 offen) ist unkritisch. SPI2 läuft über IO-MUX (FSPIHD IO9, FSPICS0 IO10, FSPID IO11, FSPICLK IO12, FSPIQ IO13, FSPIWP IO14), keine GPIO-Matrix nötig; DC (IO9) und SD_CS (IO14) sind in der Software normale GPIOs. USB braucht laut Datenblatt keine Serienwiderstände.
Bedenken: ADC2 (IO11–IO20) kollidiert mit Wi-Fi, die Akku-Messung liegt deshalb auf ADC1 (IO1). IO39–42 sind JTAG-Pins, als No-Connect unkritisch. Auf IO45 und IO46 darf beim Reset nichts High treiben. Interne Pull-ups (etwa 45 kΩ) sind zu schwach, externe Pull-ups sind vorhanden. VBUS-Erkennung am ESP32 fehlt (nicht nötig für USB-Serial-JTAG laut Annahme, nicht geprüft). Das Modul hat laut Notizen keinen 32k-Quarz an IO15/IO16 (keine Datenblattaussage).

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — Stromversorgung auf 1S2P-Pack, USB-C-Laden (BQ24074), Buck-Boost (TPS63000), Soft-Latch
**Entscheidung (Nutzer, 2026-11-14):** Ein 18650-Pack 1S2P (PALO 3,7 V, 5200 mAh, XH2.54-2P, 68 × 37 × 19 mm, nach Händlerangabe mit Schutzschaltung) statt 2S-LiPo mit XT30. Laden über USB-C ist in V1 dabei, der Sender läuft beim Laden weiter (Power-Path), Buck-Boost für 3,3 V. Ein/Aus über Taster mit Soft-Latch statt Schiebeschalter. Beim Einstecken von USB schaltet der Sender nicht automatisch ein (nur Laden).

**Umsetzung im Schaltplan (Power-Sheet, Sheets MCU und Root angepasst):**
- Akku (J201 XH-2) → Q201 DMP2045U-7 (P-FET, Drain an Akku+, Source VBAT_PROT, Gate GND; Rds(on) max 58 mΩ bei −2,5 V; bis 2026-12-05 DMP2035U-7, nicht lieferbar; SI2369BDS wegen fehlender Spezifikation bei −3 V verworfen) → BQ24074RGTR U201 (BAT).
- U201: IN = VBUS (1 µF, PWR_FLAG), OUT = VSYS (4,7 µF), BAT 4,7 µF, ISET 887 Ω (etwa 1,0 A), ILIM 1,15 kΩ mit EN2 = VSYS und EN1 = GND (Eingangsstrom etwa 1,3 A), TMR 68,1 kΩ (etwa 9,1 h, nötig weil der Standard von 5 h für 1 A auf 5,2 Ah zu kurz ist), TS 10 kΩ fest (kein NTC im Pack), ITERM offen (10 % von ICHG), CE GND, CHG und PGOOD mit 100 kΩ Pull-up nach +3V3.
- U202 TPS63000DRCR (Buck-Boost, 3,3 V): VIN = VSYS (10 µF), VINA über 100 Ω und 100 nF, PS/SYNC GND (Power-Save), L201 2,2 µH (Bourns SRN3015BTA-2R2M), FB-Teiler 1,0 MΩ / 178 kΩ mit 2,2 pF (3,31 V), Ausgang 2 × 10 µF. TPS63802 hat in KiCad kein Symbol. D201/D202 (SS24), TPS62933F und L201 SRP7028A wurden entfernt.
- Soft-Latch: J202 (XH-2, Taster ohne Polarität) legt VSYS über BTN und D201 (NSR0530HT3G) auf PWR_EN (EN des TPS63000, 100 kΩ nach GND, 2,2 µF); ESP32 hält über IO17 (PWR_HOLD) und D202 (EN muss innerhalb etwa 0,4 s nach dem Einschalten gesetzt sein). Tasterstatus: Q202 2N7002 (Gate BTN, Drain BTN_N mit 100 kΩ Pull-up nach +3V3) an IO18. Pegelwandlung, weil VSYS bis 4,4 V hat.
- Akku-Teiler R201/R202 100 kΩ / 100 kΩ mit 100 nF (2,10 V bei 4,2 V; Vbat = Vadc × 2), ADC1 an IO1. Laufender Strom etwa 21 µA bei 4,2 V.
- Neue Signale (Sheet-Pins, Root verdrahtet): CHG_N (IO8, Eingang, low = lädt), PGOOD_N (IO2, Eingang, low = USB-Eingang gültig), PWR_HOLD (IO17, Ausgang), BTN_N (IO18, Eingang, low = gedrückt).

**Firmware-Anforderungen:** PWR_HOLD sofort nach dem Booten auf high setzen; langer Tastendruck schaltet aus (PWR_HOLD low); Akku-Spannung (IO1, gefiltert, Hysterese) kontrollieren und bei etwa 3,3 V herunterfahren; beim Einschalten ohne USB und mit zu niedriger Spannung sofort wieder aus. Offen: Halten von IO17 im Deep-Sleep (RTC-Hold) im Datenblatt prüfen.

**Annahmen und offene Punkte:**
- Pack-Angaben (Kapazität, Schutzschaltung, Abschaltspannungen, Polung des XH-Steckers) sind unverifiziert: Leerlaufspannung und Verhalten am Labornetzteil messen, Polung mit Multimeter prüfen. Ob der BQ24074 einen tiefentladenen Pack (Schutz ausgelöst, 0 V) wieder anlädt, ist nicht geprüft.
- Der BQ24074 hat keine Tiefentladungsabschaltung, der TPS63000 schützt den Akku nicht (UVLO 1,5–1,8 V); der Schutz liegt in der Firmware und in der Schutzplatine des Packs.
- ILIM-Modus: etwa 1,3 A Eingangsstrom, ohne PD-Controller (USB-C mit 5,1 kΩ an CC liefert nur 0,5/1,5 A laut Quelle); CC-Widerstände unverändert.
- Induktivität: Isat 2,1 A typ (Agent, Bourns-Datenblatt) liegt nur knapp über der Stromgrenze des TPS63000 (1,8 A typ, 2,0 A max); Footprint vorläufig `Inductor_SMD:L_Taiyo-Yuden_NR-30xx` (Land pattern des Bourns-Teils prüfen oder eigenen Footprint). Alternative SRN3012BTA-2R2M.
- Layout-Randbedingungen (Nutzer): Der Akku-Stecker J201 schaut in die Akkubox (PCB-Kante dort). An dieser Kante liegt kein weiterer Anschluss, auch keine Buchsen von USB-C, microSD, Display, Link, UART oder Taster. Q201 und Lader nahe am J201 platzieren, Leitung zwischen J201 und Q201 kurz (ungeschützt).
- Layoutregeln TPS63000: PGND und GND an einem Punkt nahe dem GND-Pin verbinden, Thermal pad an PGND; BQ24074: Thermal pad an GND mit Vias, Kondensatoren dicht am IC.
- Q201: Gate an GND (Dauer-Ein); wegen Vgs −3 V bei leerem Akku nur Typen mit Rds(on) spezifiziert bei −2,5 V verwenden.
- Doku: requirements.md (freigegeben) und architecture.md (Power tree, Blocks) nennen noch 2S-LiPo, XT30, TPS62933F und kein Laden; sie müssen in einer eigenen Session angepasst werden (bei requirements.md mit erneuter Freigabe).
- Die Verwechslung der beiden XH-2-Stecker (Akku und Taster) bleibt möglich; J201 und J202 liegen auf verschiedenen Kanten.

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — IO17-Prüfung (PWR_HOLD) und Soft-Latch-Überbrückung C210 auf 10 µF
**Prüfung (Agent, Modul-Datenblatt p.11–14, ESP-IDF-Doku; Notizen in docs/parts/ESP32-S3-WROOM-1U-N16R2/notes.md):**
- IO17 und IO18 sind RTC-GPIOs (RTC_GPIO17/18), keine Strapping-Pins (nur IO0, IO3, IO45, IO46) und beim Quad-Flash/-PSRAM des N16R2 nicht belegt (nur IO35–37 bei Octal-Modulen).
- Halten im Deep-Sleep geht mit `rtc_gpio_hold_en()` oder `gpio_hold_en()` zusammen mit `gpio_deep_sleep_hold_en()`; Hold nach dem Aufwachen vor dem Umkonfigurieren lösen. Light-Sleep: Pegel in der Doku nicht ausdrücklich genannt, zusätzlich `gpio_hold_en` setzen (Annahme).
- Nach jedem Reset (auch Watchdog) werden alle Pad-Holds beim ROM-Boot aufgehoben: IO17 fällt auf den Reset-Standard zurück (Pull-Zustand laut Datenblatt-Tabelle nicht geprüft). Die Selbsthaltung bricht dadurch kurz weg.
- Bootzeit bis `app_main` ist nirgends angegeben (Schätzung einige hundert ms): messen.

**Folge:** C210 am Netz PWR_EN von 2,2 µF auf 10 µF (mit 100 kΩ: τ = 1 s). EN (Schwelle 1,2 V) bleibt nach dem Loslassen oder einem Reset etwa 1 s oben, beim Ausschalten fällt EN auf unter 0,4 V in etwa 2 s. Das überbrückt Boot und Watchdog-Reset; ein Aus-Tastendruck wirkt mit etwa 1 bis 2 s Verzögerung.

**Firmware-Hinweis:** Beim Start im Deep-Sleep-Fall Hold lösen, danach IO17 sofort auf high setzen; IO18 als Eingang ohne internen Pull (externer 100 kΩ Pull-up ist da).

**Nutzer-Entscheidungen zu den offenen Punkten (2026-11-14):** Pack-Daten sind nicht streng (mit den vorhandenen Angaben arbeiten); das Wiederanladen eines tiefentladenen Packs muss der BQ24074 nicht können (die Firmware soll Tiefentladung vermeiden, bei Bedarf externer Teiler/Vorladung); der Akkuschutz liegt in der Firmware.

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — Dokumente an die Stromversorgung 1S2P angepasst, Konsistenzprüfung
Entscheidung: requirements.md, architecture.md und parts.md sind an den Schaltplan vom 2026-11-14 (Commit fa60c8a9) angepasst. Requirements ist damit wieder Entwurf und braucht erneute Freigabe durch den Nutzer.
Berichtigungen zu älteren Einträgen (die Einträge selbst bleiben stehen):
- Der Eintrag \"Stromversorgung auf 1S2P-Pack ...\" nennt C210 mit 2,2 µF und EN-Überbrückung von etwa 0,4 s. Es gilt der Folgeeintrag \"IO17-Prüfung ...\": C210 10 µF, τ etwa 1 s.
- Die Einträge vom 2026-10-22 (Zwei I²C-Busse) nennen die RTC auf 0x68; es gilt PCF85263AT mit 0x51 (Eintrag 2026-11-04).
- Die Einträge \"LiPo-Laden in Version 1 gestrichen\", \"Versorgung bleibt 2S-LiPo\", \"USB-C-Stecker ... kein Laden\", \"Unterspannungsschutz: V1 nur Firmware, Hardware-Wächter für V2\" (Schwelle 6,4 V, V2-Wächter) und \"Mouser-Prüfung: Q201 auf SI2369BDS\" sind überholt: Laden mit BQ24074 ist in V1 dabei, Q201 ist DMP2035U-7, Firmware-Abschaltung bei etwa 3,3 V, die V2-Wächter-Idee entfällt.
Offene Widersprüche: parts.md, Abschnitt Open points, nennt noch Schottky-Dioden für den Speisepfad, Schiebeschalter, Induktivität 4,7 µH und den TPS62933 in der Bibliotheksliste (veraltet, in dieser Session nicht geändert).

*Session: Session 5 (#5, free)*

## 2026-11-14 — architecture.md: Pinmap-Tabelle und Angleichung an Schaltplan 2026-11-05 (überholt durch 1S2P)
Entscheidung: Die Pinmap-Tabelle in architecture.md (Funktion, GPIO, Modulpin, Anmerkung) folgt der geprüften Belegung vom 2026-11-05; die Überschrift behält "(Vorschlag)", bis die Pinmap freigegeben ist. Blocks, Power tree und Interfaces wurden an den Schaltplan vom 2026-11-05 angepasst (zwei I²C-Busse, RTC PCF85263AT 0x51, Adressliste je Bus).
Folge: Der Stand 2026-11-05 (2S-LiPo, XT30, Schiebeschalter, TPS62933F) ist durch den Eintrag zur Stromversorgung 1S2P vom 2026-11-14 überholt; architecture.md enthält inzwischen den 1S2P-Stand.
Hinweis: Beim Ersetzen eines Abschnitts mit Unterabschnitt löscht doc_patch_section den Unterabschnitt mit; er wurde wiederhergestellt. In der Quellenzeile der Pinmap stehen noch maskierte Anführungszeichen (\"), rein kosmetisch.
Offen: Die EN-Teilerwerte 187 k / 76,8 k des TPS62933 waren nur Nutzervorgabe und sind mit dem Wechsel auf den TPS63000 gegenstandslos.

*Session: Session 3 (#3, free)*

## 2026-11-14 — Session 3 closed
**Übergabe**

**Erledigt:**
- `architecture.md` enthält die geprüfte GPIO-Pinmap als Tabelle (Funktion, GPIO, Modulpin, Anmerkung) mit den Hinweisen aus `decisions.md`.
- Der Open-points-Eintrag zur veralteten Pinmap ist als erledigt markiert.
- Blocks, Power tree und Interfaces wurden an den Schaltplan vom 2026-11-05 angepasst. Session 5 hat sie danach auf den 1S2P-Stand mit BQ24074 und TPS63000 umgestellt.
- In `decisions.md` steht ein Eintrag zu diesen Änderungen. `parts.md` und `requirements.md` habe ich nicht angefasst.

**Offen:**
- In der Quellenzeile der Pinmap stehen noch maskierte Anführungszeichen (`\"`). Das ist nur kosmetisch.
- Die Pinmap ist nicht freigegeben, und Touch-RST teilt sich weiter IO21 mit TFT_RST.
- `requirements.md` ist seit Session 5 geändert und braucht erneute Freigabe.
- Die IO-PCB, das Display-Modul, das Strombudget und die Pack-Daten sind weiter offen.

**Nächste Session:** Den Schaltplan gegen die Doku prüfen und `requirements.md` zur Freigabe vorlegen. Danach die Pinmap freigeben lassen und das Layout (`board.md`) beginnen.

*Session: Session 3 (#3, free)*

## 2026-11-14 — requirements.md an Schaltplan-Stand 2026-11-05 nachgezogen (später durch Power-Umbau überholt)
Entscheidung: requirements.md wurde auf den Schaltplan-Stand 2026-11-05 gebracht, nur an den vom Nutzer genannten Stellen: USB-C-Footprint GT-USB-7010ASV vom Nutzer bestätigt; USBLC6-2SC6 (ST, Pin 5 an VBUS) und TVS SMF5.0A verbaut (Werte aus Slkor-Datenblatt, ST nicht geprüft); RTC PCF85263AT (0x51) mit Quarz LFXTAL084885 (6 pF, CL in der Firmware auf 6 pF) und CR1220/Keystone 500; zwei I²C-Busse (IO4/IO5 + IO6 für den Link, IO15/IO16 lokal für Touch 0x38 und RTC 0x51, 4,7 kΩ Pull-ups je Bus); Q201 SI2369BDS-T1-GE3, Akku-Teiler 100 kΩ/33 kΩ, L201 SRP7028A-4R7M, Unterspannungsschutz V1 Firmware / V2 Wächter.
Neue offene Punkte: Touch-RST an IO21 (Annahme), Quarz-CL, Passform CR1220 im Keystone-Halter, Pad 1 = Plus, VBUS-Erkennung.
Hinweis: Die Power-Aussagen (Q201, Teiler, Induktivität, V2-Wächter) wurden danach durch den Umbau auf 1S2P-Pack, BQ24074 und TPS63000 (Session 5, 2026-11-14) überholt; dort gilt der neue Stand. Die übrigen Änderungen (USB-C, ESD, RTC, I²C) sind im aktuellen Dokument erhalten.
Der Nutzer wurde gefragt, ob die Fassung erneut freigegeben werden soll; die Freigabe steht aus.

*Session: Session 4 (#4, free)*

## 2026-11-14 — Session 4 closed
**Übergabe**

**Erledigt:** `requirements.md` ist an den Schaltplan-Stand 2026-11-05 angepasst:
- USB-C-Footprint bestätigt
- ESD-Schutz USBLC6-2SC6 und TVS SMF5.0A
- RTC PCF85263AT mit Quarz 6 pF und CR1220
- zwei I²C-Busse
- neue offene Punkte

Die Power-Änderungen aus dieser Session (SI2369BDS, Teiler 100 kΩ/33 kΩ, SRP7028A, V2-Wächter) hat Session 5 danach durch den Umbau auf 1S2P-Pack, BQ24074 und TPS63000 überholt. Im aktuellen Dokument gilt der neue Power-Stand. Den habe ich nicht angefasst. Die übrigen Änderungen sind im aktuellen Dokument erhalten. Der Vorgang steht als Eintrag in `decisions.md`.

**Offen:**
- Freigabe von `requirements.md`: Das Dokument ist Entwurf, nur du kannst es im Docs-Panel erneut freigeben.
- Bestellweg GT-USB-7010ASV (LCSC/JLCPCB C2988369).
- Touch-RST an IO21 (Annahme).
- CL des Quarzes auf 6 pF in der Firmware stellen.
- Passform CR1220 im Keystone-500-Halter und Pad 1 = Plus.
- Nutzung von PGOOD_N (IO2) als USB-Erkennung.

**Nächste Session:**
- Prüfen, ob `requirements.md` und `architecture.md` zum aktuellen Schaltplan passen.
- Danach die Freigabe einholen.

*Session: Session 4 (#4, free)*

## 2026-11-14 — Betrieb mit USB ohne Akku: Taster halten statt Jumper
Entscheidung (Nutzer): Kein Jumper für PWR_EN. Beim ersten Flashen, im Download-Modus und als Recovery wird der Taster J202 während des Vorgangs gedrückt gehalten. Spätere Updates laufen per OTA, dort setzt die Firmware PWR_HOLD (IO17).
Grund: Mit USB allein liegt VSYS bei 4,4 V und der Taster startet den TPS63000. Der ROM-Bootloader setzt IO17 nicht, EN fällt nach etwa 1 bis 1,2 s ab (Schätzung aus R212 100 kΩ und C210 10 µF, nicht gemessen). Der Tasterhalt ist für diesen Fall ohne Hardwareänderung ausreichend und dient zugleich als Recovery.
Prüfung (Papier, Schaltplan und BQ24074-Notizen): Ohne Akku kein Laden. Ohne Akku fehlt ein Puffer für Lastspitzen; das Strombudget ist offen. Beim ersten Aufbau messen: USB-Strom und VSYS bei WLAN-Last, CHG_N ohne Akku (nur zur Information, kein bekannter Nachteil).
Verworfen: Jumper oder Lötbrücke, die PWR_EN dauerhaft auf VSYS legt (kein Schaltplanwechsel nötig).

*Session: Session 5 (#5, free)*

## 2026-11-14 — USB-C-Stromerkennung (Rp am CC) schaltet den ILIM des BQ24074; schaltbarer Akku-Teiler
**Entscheidung (Nutzer, 2026-11-14):** Variante A für den Eingangsstrom des Laders und ein schaltbarer Akku-Teiler.

**1. Eingangsstrom nach Quelle (Power-Sheet, hardware, ohne ESP32):**
- Die Quelle meldet ihre Stromstärke am CC-Pin über Rp gegen den 5,1 kΩ Rd (R302/R303 auf dem MCU-Sheet): etwa 0,4 V Standard-USB, 0,9 V bei 1,5 A, 1,7 V bei 3 A.
- U203 MCP6562 (Dual-Komparator, aus VBUS versorgt, 100 nF): + Eingänge an CC1 und CC2 über je 100 kΩ (R219, R220, Schutz gegen CC-Fehler), − Eingänge an VREF_CC (VBUS über R217 100 kΩ / R218 15,8 kΩ, 100 nF, etwa 0,68 V bei 5 V). Ausgänge (push-pull) an U204 74LVC1G32 (ODER, aus VBUS, 100 nF); Ausgang ILIM_HI.
- ILIM-Kette am BQ24074: R203 1,15 kΩ in Reihe mit R222 2,21 kΩ nach GND, Q205 (2N7002) überbrückt R222, Gate ILIM_HI (R221 100 kΩ nach GND). ILIM_HI high (CC über etwa 0,68 V): 1,15 kΩ, etwa 1,3 A. ILIM_HI low (Standard-USB, A-auf-C-Kabel, auch ohne VBUS-Versorgung der Komparatoren): 3,36 kΩ, etwa 0,45 A (KILIM 1525 AΩ typ.). Beide Werte nach Datenblatt-Formel IIN = KILIM / RILIM berechnet, nicht gemessen.
- Das funktioniert auch bei ausgeschaltetem Sender. Ein USB-A-Netzteil am A-auf-C-Kabel meldet Standard-Strom und lädt deshalb nur mit etwa 0,45 A (länger als der Timer von etwa 9,1 h möglich, CHG blinkt dann bei Timeout).
- Schwelle: VBUS-Referenz schwankt bei 4,75–5,25 V um etwa ±34 mV. Reale Quellen liegen bei 0,41 V und 0,92 V, also etwa 0,25 V von der Schwelle; an der Spezifikationsgrenze (0,66 V / 0,70 V) ist die Trennung nicht zuverlässig. Bei Bedarf feste Referenz nachrüsten.
- MCP6562: Das Datenblatt konnte nicht geladen werden (403/Timeouts). Eingangsbereich (Rail-to-Rail), Bias (etwa 1 pA), Hysterese (etwa 3 mV), Eingangsschutz und Pinbelegung (SOIC-8: 1 OUTA, 2 INA−, 3 INA+, 4 VSS, 5 INB+, 6 INB−, 7 OUTB, 8 VDD) sind Gedächtnis-/Händlerwerte und müssen geprüft werden. Notizen docs/parts/MCP6562 fehlen.
- Neue Sheet-Pins CC1 und CC2 (Power ↔ MCU, passiv). Teile: U203 (MCP6562T-E/SN, Mouser 579-MCP6562T-E/SN, 10812 auf Lager, 0,666 €), U204 (74LVC1G32GW,125 Nexperia, Mouser 771-74LVC1G32GW-G, 160858 auf Lager, 0,089 €), Q205 2N7002-7-F, R217–R222.

**2. Schaltbarer Akku-Teiler (VBAT_MEAS_EN, IO47):**
- Q203 (P-FET DMP2045U-7, Source VBAT_PROT) schaltet R201 oben; Gate über R215 100 kΩ nach VBAT_PROT (aus) und Q204 (2N7002, Gate VBAT_MEAS_EN, R216 100 kΩ nach GND) nach GND (an). Aus: R202 hält den ADC-Knoten (IO1) auf GND, kein Strom aus dem Akku, keine Rückspeisung über den IO1 auf die 3V3-Schiene bei ausgeschaltetem Sender.
- IO47 (Ausgang, high = Messung an). Firmware: vor der Messung IO47 high, etwa 5 ms warten (100 nF am Knoten), messen, danach low.

**Offen:** MCP6562-Datenblatt prüfen (siehe oben); Ladezeit mit Standard-USB (0,45 A) und TMR 68,1 kΩ (9,1 h) abstimmen; Firmware kann VBAT_MEAS_EN nutzen, IO47 ist bisher nicht in der Pinmap von architecture.md.

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — Induktivität L201: SRN3012BTA-2R2M statt SRN3015BTA-2R2M
**Entscheidung:** L201 (2,2 µH am TPS63000) ist jetzt Bourns SRN3012BTA-2R2M statt SRN3015BTA-2R2M. Der SRN3015BTA hat Isat nur 2,1 A typ, knapp über der Stromgrenze des TPS63000 (1,8 A typ, 2,0 A max).

**Daten (Bourns-Datenblatt SRN3012BTA, Rev. 08/23, Kopie von hestore.hu; Mouser-PDF war nicht ladbar; Notizen docs/parts/SRN3012BTA-2R2M/notes.md):** Isat 2,4 A typ (30 % Abfall), Irms 2,9 A typ, DCR 75 mΩ typ / 90 mΩ max, 3,0 × 3,0 × 1,0 mm. Isat ist nur typisch, die Reserve über 2,0 A beträgt etwa 20 %. Mouser 652-SRN3012BTA-2R2M, aktiv, 13712 auf Lager, ab 0,258 €.

**Footprint:** Kein passender KiCad-Footprint. Das empfohlene Land Pattern ist 3,5 × 3,5 mm gesamt mit 0,9 mm Abstand (zwei Pads etwa 1,3 × 3,5 mm bei x = ±1,1 mm, aus der Zeichnung gelesen). Im Schaltplan bleibt vorläufig `Inductor_SMD:L_Taiyo-Yuden_NR-30xx` (Pads 0,8 × 2,7 mm bei ±1,1 mm, gleiche Mitten, schmalere Pads); vor dem Layout durch einen eigenen Footprint ersetzen (vom Nutzer oder aus dem Land Pattern).

**Alternative bei mehr Reserve:** Bourns SRP3012TA-2R2M (Isat 3,4 A, DCR 98/115 mΩ, 3,5 × 3,2 × 1,0 mm, Mouser 3974 auf Lager, ab 0,835 €); Land Pattern uneindeutig, kein KiCad-Footprint gefunden. Verworfen: SRN3015C-2R2M (Isat 2,1 A), NRS3015T2R2MNGH (1,7 A), VLS3015CX-2R2M-H (1,48 A), LQH3NPZ2R2MMEL (laut Händlern 1,8 A, nicht geprüft). TDK VLS3012HBX-2R2M-N (3,1 A laut Mouser, Isat/Irms unklar, 38 auf Lager) nicht bestätigt.

**Folge für die Doku:** parts.md (Zeile Induktivität Buck-Boost), requirements.md (3,3-V-Schiene, Constraints, Open points) und architecture.md (Blocks) nennen noch den SRN3015BTA-2R2M.

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — Dokumente an Schaltplan-Stand 2026-11-14 (zweite Runde) angepasst
Entscheidung: requirements.md, architecture.md und parts.md sind an den Schaltplan (zweite Runde 2026-11-14) angepasst: ILIM-Umschaltung nach Quelle (R203 1,15 kΩ + R222 2,21 kΩ, Q205, U203 MCP6562, U204 74LVC1G32; etwa 1,3 A bei Quelle mit 1,5 A oder mehr, etwa 0,45 A bei Standard-USB), schaltbarer Akku-Teiler (Q203/Q204, VBAT_MEAS_EN an IO47, Modulpin 24), Sheet-Pins CC1, CC2, VBAT_MEAS_EN, L201 SRN3012BTA-2R2M statt SRN3015BTA-2R2M. requirements.md ist dadurch wieder Entwurf und braucht erneute Freigabe durch den Nutzer.
Berichtigung: Der Festwert "ILIM 1,15 kΩ, etwa 1,3 A" im Eintrag zur Stromversorgung 1S2P (und in älteren Fassungen der Dokumente) gilt nicht mehr überall; es gilt die Umschaltung. Der Eintrag zu L201 SRN3015BTA ist durch den Eintrag zu SRN3012BTA überholt.
Hinweise: Ladezeit mit Standard-USB (0,45 A) kann den Timer von etwa 9,1 h überschreiten (CHG_N blinkt bei Timeout). IO47 ist in architecture.md in der Pinmap mit Modulpin 24 eingetragen (Angabe aus der Aufgabe, nicht erneut gegen das Modul-Datenblatt geprüft).
Offene Widersprüche: (1) requirements.md, Interfaces/Main-PCB, Zeile "Power-Signale am ESP32" nennt IO47 (VBAT_MEAS_EN) noch nicht; der Abschnitt lag außerhalb des angepassten Bereichs. (2) Reserve von L201: decisions.md und Notizen nennen "etwa 20 %" (2,4 A gegenüber 2,0 A, bezogen auf die Stromgrenze) bzw. "etwa 17 %" (bezogen auf Isat); beides rechnerisch richtig, Bezugsgröße unterschiedlich. (3) requirements.md hat im Kopf noch die Zeile "Stand 2026-11-14 ..." ohne Hinweis auf die zweite Runde.
Verworfen: SRN3015BTA-2R2M (Isat nur 2,1 A).

*Session: Session 6 (#6, free)*

## 2026-11-14 — Sicherheits-Timer TMR bleibt bei 68,1 kΩ (etwa 9,1 h)
Entscheidung (Nutzer): Der Timer-Widerstand am TMR-Pin des BQ24074 bleibt bei 68,1 kΩ (tMAXCHG etwa 9,1 h). Keine Schaltplanänderung.
Rationale: Das Maximum (72 kΩ, etwa 9,6 h; E96: 71,5 kΩ, etwa 9,5 h) brächte nur etwa 5 % mehr Zeit und löst das Timeout-Problem bei Standard-USB (Eingangsstrom etwa 0,45 A) nicht. Die Timer laufen bei reduziertem Ladestrom langsamer; ob 5200 mAh in der Zeit reichen, ist nicht berechnet.
Folge: Bei Standard-USB kann die Ladung in den Timeout laufen (CHG_N blinkt mit 2 Hz). Die Firmware soll das als normalen Fall bei langsamer Ladung behandeln. Nach der ersten Messung mit Standard-USB neu bewerten und bei Bedarf zusammen mit einer anderen Schaltplanänderung anpassen.
Verworfen: TMR auf 71,5 kΩ oder 72 kΩ (zu geringer Gewinn).

*Session: Session 6 (#6, free)*

## 2026-11-14 — MCP6562: Datenblatt geprüft (DS20002139E), Werte bestätigt
Das Datenblatt DS20002139E (Microchip) wurde geladen; Notizen und PDF liegen unter docs/parts/MCP6562T-E_SN/. Damit sind die bisher als unverifiziert markierten Werte bestätigt (Seiten = PDF-Seiten):
- Pinbelegung SOIC-8 [p.15]: 1 OUTA, 2 −INA, 3 +INA, 4 VSS, 5 +INB, 6 −INB, 7 OUTB, 8 VDD; entspricht der Belegung des KiCad-Symbols `Comparator:MCP6562` (Symbol selbst nicht geöffnet).
- Versorgung 1,8–5,5 V, 6,5 V absolut max [p.3]. Eingangsbereich VSS−0,3 V bis VDD+0,3 V (Rail-to-Rail), 0,4–2,2 V am CC also unkritisch [p.3]. Bias 1 pA typ (5 nA max bei 125 °C), Offset ±3 mV typ / ±10 mV max, Hysterese 1–5 mV (Kurven etwa 3,5 mV bei 25 °C) [p.3, p.7–9].
- Versorgungsstrom 100 µA typ je Komparator [p.3]. Laufzeit 34/47 ns typ, 80 ns max [p.4]. Ausgang push-pull, VOH min VDD−0,7 V bei −8 mA, VOL max 0,6 V bei 8 mA [p.3].
- Eingänge dürfen VSS−1 V bis VDD+1 V, max ±2 mA Eingangsstrom [p.3, p.17]. Die 100 kΩ in Reihe an CC1/CC2 begrenzen einen 20-V-Fehler auf etwa 0,14 mA. Abblockung 0,01–0,1 µF nahe VDD [p.19]; C213 100 nF ist vorhanden.
- Nicht im Datenblatt: Ausgangszustand beim Hochfahren (Versorgungsstrom steigt erst ab etwa 1,2–1,5 V VDD [p.9]); unterhalb ist der Ausgang undefiniert. Folge: Beim Einstecken kann ILIM_HI kurz zufällig sein, der BQ24074 startet ohnehin mit 100 mA und begrenzt am Eingang (VIN-DPM).
- Fehlertoleranz der Schwelle: 0,68 V Referenz ±10 mV Offset ±etwa 3,5 mV Hysterese gegenüber ±34 mV Schwankung der VBUS-Referenz; unkritisch für reale Quellen (0,41 V / 0,92 V).
Offen: Eingangspegel des 74LVC1G32 bei 5 V (VIH) gegen VOH des MCP6562 (min VDD−0,7 V bei −8 mA, unbelastet etwa VDD) nicht gegen das 74LVC1G32-Datenblatt geprüft.

*Session: Schenatic (#2, schematic)*

## 2026-11-14 — 74LVC1G32: Datenblatt geprüft, Pegel zum MCP6562 passen
Datenblatt Nexperia 74LVC1G32 Rev. 11 (2016, Spiegel; Rev. 12 von 2018 nicht gelesen), Notizen und PDF in docs/parts/74LVC1G32GW/. Seiten = PDF-Seiten.
- Pinbelegung SOT353 [p.3]: 1 = B, 2 = A, 3 = GND, 4 = Y, 5 = VCC (nicht "1 A, 2 B"); die ODER-Funktion ist symmetrisch, das KiCad-Symbol `74xGxx:74LVC1G32` passt. Footprint `Package_TO_SOT_SMD:SOT-353_SC-70-5` ist in der Bibliothek vorhanden.
- VCC 1,65–5,5 V, absolut max 6,5 V [p.4–5]. Bei VCC 4,5–5,5 V: VIH ≥ 0,7 × VCC (3,5 V bei 5 V), VIL ≤ 0,3 × VCC [p.5]. Eingänge 5,5-V-tolerant, Leckstrom ±0,1 µA typ [p.1, 4–5]. Ausgang VOH ≥ 3,8 V bei −32 mA, VOL ≤ 0,55 V bei 32 mA (VCC 4,5 V) [p.5].
- Pegel zum MCP6562 (VOH ≥ VDD−0,7 V, VOL ≤ 0,6 V): bei 5 V mindestens 0,8 V (high) und 0,9 V (low) Reserve. Bei VCC = 4,35 V gibt es keine Tabellenzeile; extrapoliert (0,7/0,3 × VCC) bleiben etwa 0,6 V und 0,7 V Reserve (Extrapolation, nicht aus dem Datenblatt).
- Q205/2N7002: Y liefert ≥ VCC−0,1 V (etwa 4,25 V bei 4,35 V VCC) gegen Vgs(th) max 2,5 V, im Low-Zustand ≤ 0,1 V; Gate zieht keinen Gleichstrom (2N7002-Datenblatt nicht geprüft).
- Keine Abblockempfehlung im Datenblatt; C212 100 nF ist Annahme (gute Praxis).
Damit ist der offene Punkt aus dem MCP6562-Eintrag erledigt.

*Session: Schenatic (#2, schematic)*

## 2026-12-01 — Main-PCB: 90 x 75 mm, Platzierung freigegeben
Entscheidung (Nutzer, 2026-12-01): Main-PCB 90 x 75 mm statt 80 x 65 mm, 4 Lagen JLCPCB, alle SMD oben. Grund: bei 80 x 65 mm Courtyard-Füllung 39,5 % und der Floorplan ging nicht auf; bei 90 x 75 mm 30 %. J201 jetzt liegender XH (S2B-XH-A), Gehäuse etwa zur Hälfte über der oberen Kante, Öffnung nach außen. Platzierung freigegeben (Placement-Hash 9ae722b0). Offene Reviews: M9 (C209 5,4 mm, L201 5,2 mm von U202), M10 (H4 in Link-Hülle), J302-Footprint Hole-Clearance 0,194 mm (Klärung in S8).

*Session: Session 8 (#8, board)*

## 2026-12-05 — Review-Änderungen am Schaltplan (Rev 0.3)
Entscheidung (Nutzer, 2026-12-05, alle Punkte aus docs/review/2026-12-05-schematic-review.md freigegeben):
- D201/D202: 1N4148WS (onsemi, Si-Schaltdiode, SOD-323) statt NSR0530HT3G. Grund: Leckstrom der Schottky-Diode bei Wärme (10 µA max bei 25 °C, bei 85 °C 30–100-mal mehr) hob BTN über R213 bis zur Gate-Schwelle von Q202, die Firmware hätte einen Tastendruck gesehen. VF 0,7 V ist egal, EN schaltet ab 1,2 V.
- R213 (BTN nach GND): 10 kΩ statt 100 kΩ (zusätzliche Reserve gegen Leckstrom; 0,44 mA bei gedrücktem Taster).
- C210: 22 µF, X7R, 16 V, 1206 (GRM31CZ71C226ME15L) statt 10 µF. τ = 2,2 s nominal. EN startet nach einem Reset bei etwa 2,7 V und darf ab 1,2 V abschalten: Haltezeit nominal etwa 1,8 s, mit −20 % Toleranz und etwa −15 % DC-Bias mindestens etwa 1,2 s (vorher 0,4–0,6 s real). Folge: Ein Aus-Tastendruck wirkt nach dem Loslassen erst nach etwa 2,5–5 s. Bootzeit beim ersten Aufbau messen; PWR_HOLD in der Firmware so früh wie möglich setzen.
- microSD J402: 10 kΩ Pull-ups nach +3V3 an SD_CS (R403), CMD/SPI_MOSI (R404), DAT0/SPI_MISO (R405), DAT1 (R406), DAT2 (R407); TFT_CS mit 10 kΩ (R408); C404 10 µF an VDD neben C402 100 nF. Grund: SD-Spezifikation und Espressif-Hinweise; beide CS sind beim Boot sonst offen.
- MPN für jedes Bauteil, Kauf bei Mouser (Tabelle in parts.md). Normale Passive in 0805 (Handlöten, Vorrat zuhause; 2026-12-05 von 0603 zurück), 1206 wo Wert oder Spannung es verlangen; Dünnschicht für ISET, ILIM, FB-Teiler, VREF_CC und Akku-Messteiler. VBUS-Kondensatoren ≥ 16 V. Ausnahme bleibt USB-C GT-USB-7010ASV (nur beim Fab).
- Schaltplan neu gezeichnet (Blöcke in Rechtecken, kleine Passiv-Symbole, Power-Symbole), Netzliste bis auf diese Änderungen gleich.
- Main-PCB: Größe frei, so klein wie möglich, es gibt noch kein Gehäuse. Die Größe 90 × 75 mm aus dem Eintrag vom 2026-12-01 gilt nicht mehr; das Board wird neu gemacht.
Berichtigungen: Eingangsstrom bei Quelle ≥ 1,5 A ist etwa 1,40 A typ. (KILIM 1610 AΩ für 0,5–1,5 A, 1,30–1,50 A), nicht 1,3 A (KILIM 1525 gilt nicht für diesen Bereich). J201 ist S2B-XH-A (liegend). L201 hat den Footprint `OpenDriveHub:L_Bourns_SRN3012BTA`. BOM.md (altes 2S-Konzept) ist gelöscht; es gilt parts.md.
Grenze des Konzepts (Review, Hinweis 2): Der Verpolschutz Q201 wirkt nicht, wenn gleichzeitig USB steckt; nur bei falsch konfektioniertem Pack relevant (XH ist verpolsicher).

*Session: Schaltplan Rev 0.3*

## 2026-12-05: Passive 0805, P-FET DMP2045U-7

- Alle normalen Passive zurück auf 0805 (Handlöten, Vorrat zuhause); 1206 nur C210. Mouser-Nummern mit eigenem API-Key neu geprüft.
- Q201/Q203: DMP2035U-7 bei Mouser 0 auf Lager → DMP2045U-7 (Diodes, gleiche Pinbelegung, Rds(on) max 58 mΩ bei −2,5 V, Vgs max ±8 V). Q201 bei 3,0 V und 2 A etwa 0,14 V / 0,28 W, unkritisch.

## 2026-12-06: Pin-Tausch für das Layout, J401-Reihenfolge, J301 gedreht

- Display DC IO9 → IO3 (Modulpin 15), Akku-ADC IO1 → IO9 (Modulpin 17, ADC1_CH8), Backlight IO38 → IO48 (Modulpin 25). Grund: der SPI-/Display-Bus läuft so als Treppe ohne Kreuzung vom ESP32 zu J401 und J402. IO1 und IO38 sind jetzt frei. IO3 ist Strapping-Pin; der DC-Eingang des Displays ist beim Reset hochohmig, also unkritisch. ADC1 bleibt (kein Konflikt mit Wi-Fi).
- J401 (Display-Header, Platzhalter) Pins 3–8: TFT_DC, TFT_CS, SPI_MOSI, SPI_SCK, SPI_MISO, TFT_RST; Pins 9–13 unverändert (BL, SDA, SCL, TOUCH_INT, RST). Das Display-Kabel muss dazu passen.
- J301 (UART-Header) um 180° gedreht, Netzliste gleich.
- Firmware für den neuen Sender (ESP32-S3) muss diese Pins nutzen; die heutige Firmware (esp32dev) ist davon nicht betroffen.

*Session: Main-PCB Layout*

## 2026-12-06: C211 (VREF_CC-Filter) 10 nF statt 100 nF

Entscheidung (Nutzer): C211 ist jetzt 10 nF, 50 V, X7R (C0805C103K5RACTU, KEMET), vorher 100 nF.
- Grund: Simulation (simulation.md, USB-C current detection). Beim Einstecken liegt CC vor VBUS an; VREF_CC lief mit 100 nF (τ 1,4 ms) hinterher, U203 wählte dadurch auch an einer Default-Quelle (500 mA) etwa 1 ms lang 1,4 A. Mit 10 nF (τ 0,14 ms) höchstens 0,16 ms.
- Schwelle unverändert (0,682 V bei VBUS 5,0 V). 50 V reicht an VBUS (≥ 16 V gefordert).
- Offen: Eingangs-Entprellung des BQ24074 nicht geprüft.

*Session: Simulation*

## 2026-12-06: Abschalten per Firmware über IO38 (PWR_OFF)

Entscheidung (Nutzer): Langer Tastendruck → ESP32 fährt herunter → danach schaltet er die Versorgung selbst ab.
- IO38 (Modulpin 31, frei seit dem Pin-Tausch) wird PWR_OFF. Q206 (2N7002-7-F) entlädt C210 über R223 220 Ω (τ ≈ 4,8 ms); R224 100 kΩ hält das Gate beim Boot low (IO38 hat nach Reset keinen Pull, ESP32-S3-Datenblatt Tabelle 2-4).
- Grund: Mit PWR_HOLD allein lief EN etwa 2,4 s durch den undefinierten Bereich 1,2–0,4 V (keine EN-Hysterese im Datenblatt), die 3,3-V-Schiene konnte dabei stottern. Mit PWR_OFF ist EN in etwa 10 ms unter 0,4 V (simulation.md). Ein Schmitt-Trigger wäre die Alternative gewesen; ein freier GPIO an guter Stelle war vorhanden.
- R223 220 Ω statt 100 Ω: wird PWR_OFF bei gedrücktem Taster gesetzt, hält D201 EN an VSYS; 100 Ω hätte etwa 0,14 W bedeutet, 220 Ω etwa 52 mW (0805: 125 mW).
- Firmware: herunterfahren, auf BTN_N high warten, PWR_HOLD low, dann PWR_OFF high und halten. PWR_HOLD allein bleibt Rückfall, wenn die Firmware hängt.
- CI-Tests `pwr_off` und `pwr_off_pressed` in ci.yaml.

*Session: Simulation*

## 2026-12-08: ESP32-S3-WROOM-1U-N16R8 statt N16R2

Entscheidung (Nutzer): U301 ist jetzt ESP32-S3-WROOM-1U-N16R8 (Mouser 356-ESP32S3WM1UN16R8, 6,00 €), vorher N16R2.
- Grund: 8 MB Octal-PSRAM statt 2 MB Quad-PSRAM für LVGL-Puffer, Schriften und Fahrzeugbilder mit Licht-Ebenen im RAM. Flash bleibt 16 MB.
- Gleiches Gehäuse, gleicher Footprint, gleiche Pinbelegung. GPIO35–37 sind jetzt intern vom PSRAM belegt; sie waren schon frei mit No-Connect, an der Verdrahtung ändert sich nichts.
- Firmware des neuen Senders: Octal-PSRAM einstellen (PlatformIO `board_build.arduino.memory_type = qio_opi`).

## 2026-12-08: Display Waveshare 3,5" IPS (ST7796S, FT6336U) über SPI

Entscheidung (Nutzer): Display ist das Waveshare 3.5inch Capacitive Touch LCD (480×320, IPS, ST7796S über SPI, FT6336U-Touch über I²C).
- Geprüft und verworfen: EVE-Module (FT813/BT817, 75–150 €), RGB-Panels mit ESP32-S3 (Pixeltakt, Pins, Expander, Boost) oder ESP32-P4 (nicht lieferbar), DWIN/HMI über UART (Grafik, Tempo). Ziel war einfach und günstig; über 100 € kam nicht in Frage.
- 4,0"-SPI-Module gibt es praktisch nur als TN mit etwa 300 cd/m²; deshalb 3,5" IPS. Nicht sonnenlesbar; im Schatten gut.
- Folgen: Frontplatten-Ausschnitt in der Mechanik auf 3,5" (Modul 61,00 × 92,44 mm, aktive Fläche 48,96 × 73,44 mm).
- J401 ist jetzt JST GH 15-polig stehend (BM15B-GHS-TBT, Mouser 306-BM15BGHSTBTLFSNN) in der Pinfolge des Moduls (architecture.md). Liegende Variante SM15B-GHS-TB war nicht lieferbar.
- MISO und SD_CS des Moduls bleiben offen: Der TXS0108E auf dem Modul sitzt sonst am MISO der eigenen microSD; die TF-Karte des Moduls wird nicht gebraucht (SD_CS ist auf dem Modul hochgezogen). LCD- und Touch-Reset teilen IO21. Backlight direkt von IO48 (auf dem Modul schaltet ein SS8050, high = an).
- VCC und 3V3 des Moduls liegen beide an +3V3.

## 2026-12-30: Bestellvorbereitung Main-PCB

Entscheidungen (Nutzer) nach dem Fertigungs-Review (.backplane/review.md):
- U302: USBLC6-2SC6Y (ST, Mouser 511-USBLC6-2SC6Y) statt USBLC6-2SC6; die Standardvariante ist bei Mouser nicht auf Lager (175 Tage). Gleiches SOT-23-6, gleiche Pinbelegung.
- R211: RC0805FR-10100RL (Yageo, Mouser 603-RC0805FR-10100RL) statt RC0805FR-07100RL (bei Mouser 0, 112 Tage). Gleicher Wert, 1 %, 0805; nur andere Verpackung.
- Silk: alle 316 Footprint-Silk-Linien von 0,12 mm auf 0,15 mm (Mindestbreite des Fertigers).
- J302: Abstand der GND-Pads zu den NPTH-Stiften 0,194 mm (Fertiger 0,2 mm) wird akzeptiert; es ist das Land Pattern des Herstellers, Regel J302_vendor_pattern bleibt. (Überholt am selben Tag, siehe nächster Punkt.)
- Vor der Bestellung korrigiert (Nutzer: "Fix them first"): GND-Pads von J302 auf der Lochseite um 0,02 mm gekürzt (Abstand 0,21 mm, nur auf der Platine; Regel bleibt), offene Via-Löcher aus den SMD-Pads gerückt (Lot zieht auf der Heizplatte sonst ins Loch).
- Schablone wird mit den Platinen bestellt.
- Oberfläche ENIG (flach für Pastendruck mit 0,5-mm-QFN und ESP32-Modul), in main.fab.json.
- CI auf KiCad 10.99.0-bp.17.4 (Dateien sind jetzt mit dieser Version gespeichert).
- Größe und Lage im Gehäuse: das neue Gehäuse liegt nicht im Repo; das klärt die Mechanik-Session.
