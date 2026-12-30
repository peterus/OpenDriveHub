# Review Main-PCB Schaltplan und Board (2026-12-05)

Stand: Branch `review/main-pcb` (von `main-pcb-schematic`, Commit e760f84). Am Design wurde nichts geändert.
Grundlage: `docs/design/*.md` (Stand 2026-11-14), `docs/parts/*/notes.md`, Datenblätter (TI SLUS810N BQ2407x, TI SLVS520C TPS6300x, onsemi NSR0530H Rev. 1, ST USBLC6-2, Espressif ESP32-S3 und ESP32-S3-WROOM-1/1U, Diodes DMP2035U, Diodes 2N7002 DS11303, NXP PCF85263A Rev. 5.4 aus den Notizen).
BOM.md ist veraltet (altes 2S/BQ25798-Konzept) und wurde nicht geprüft. Sie sollte gelöscht oder neu erzeugt werden.

## 1. Dateiformat

- Die Schaltpläne hatten `(version 20261106)`. Unser KiCad (10.99.0-bp.13.5) schreibt `20261025` (geprüft mit einem leeren Testschaltplan und `kicad-cli sch upgrade`).
- Geändert wurde nur die Versionszeile in allen 5 `.kicad_sch` (20261106 → 20261025). Danach laden alle Sheets.
- Verlustfrei: Speichert man die Dateien mit unserem KiCad erneut, sind sie byteweise gleich. Einzige Ausnahme: `(embedded_fonts no)` in main.kicad_sch fällt weg, das ist der Standardwert. Andere Konstrukte mussten nicht entfernt werden.
- Commit b6973ad auf `review/main-pcb`. Das Board (`version 20261031`) lud schon vorher.

## 2. ERC / DRC

- **ERC:** 0 Fehler, 0 Warnungen. Im Projekt abgeschaltet: single_global_label, four_way_junction, simulation_model_issue, footprint_filter. Die Netzliste hat kein Netz mit nur einem Pin.
- **DRC** (mit Schaltplan-Parität):
  - 106 unverbunden: 71 davon GND, weil es noch keine Kupferfläche gibt (außer dem Antennen-Keepout ist keine Zone vorhanden, auch nicht die GND-Lage In1 laut board.md). Der Rest sind ungeroutete Signale (I²C, SPI, ILIM_MID, PGOOD_N, BTN_N, VBAT_MEAS_EN, PWR_HOLD, L1 usw.). Das Board ist teilweise geroutet: 358 Segmente, 78 Vias.
  - 4 × hole_clearance an J302: GND-Pads A1/A12/B1/B12 liegen 0,194 mm von den NPTH-Löchern (Regel 0,25 mm). Bekannter Fehler des Footprints.
  - 2 × lib_footprint_mismatch: U201 (Pads identisch mit der Bibliothek, Unterschied liegt woanders, unkritisch) und J402 (microSD-Platzhalter).
  - 107 Silk-Warnungen (52 overlap, 48 over copper, 7 edge clearance).
  - **Schaltplan-Parität: 0 Abweichungen.** Board und Schaltplan passen zusammen (Bauteile, Footprints, Netze).

## 3. Befunde

### Fehler (Board funktioniert nicht oder wird beschädigt)

Keine gefunden. Alle Pinbelegungen und Grundschaltungen stimmen mit den Datenblättern überein (siehe Abschnitt 4).

### Sollte geändert werden

1. **Power, D201/R213/Q202: Leckstrom von D201 erzeugt bei Wärme einen falschen Tastendruck.**
   Wenn der Sender läuft, liegt PWR_EN auf etwa 3,0 V und BTN auf GND (nur R213 100 kΩ). D201 (Schottky NSR0530H) sperrt dabei etwa 3 V. Laut Datenblatt (S. 2, Tabelle und Fig. 2) beträgt IR 1,4 µA typ. / 10 µA max. bei 10 V und 25 °C. Bei 85 °C ist er etwa 30- bis 100-mal höher. Schon 10 µA heben BTN über R213 auf 1 V. Das ist die minimale Gate-Schwelle des 2N7002 (Vgs(th) 1,0–2,5 V, DS11303 S. 3). BTN_N fällt dann, und die Firmware sieht einen Tastendruck (lang = Ausschalten). Bei Raumtemperatur ist das unkritisch, in einem warmen Gehäuse (Sonne, Auto) nicht.
   Vorschlag: D201 (und gleich auch D202) gegen eine Si-Diode mit wenig Leckstrom tauschen (z. B. 1N4148WS/BAS16, IR im nA-Bereich; VF 0,7 V ist hier egal, weil EN schon ab 1,2 V schaltet). Oder R213 auf 10 kΩ verkleinern (0,44 mA bei gedrücktem Taster).

2. **Power, C210 (10 µF): Haltezeit für den Boot ist kleiner als gerechnet.**
   τ = 1 s gilt nur für die Nennkapazität. EN startet nach einem Reset bei etwa 3,0 V (3,3 V − VF D202). Der TPS63000 darf ab 1,2 V abschalten (VIH min 1,2 V, VIL max 0,4 V; SLVS520C, Electrical Characteristics). Die garantierte Zeit ist also 0,92·τ. Ein 10-µF-Kondensator in 0805 (X5R, 6,3/10 V) hat bei 3–4 V DC-Bias oft nur noch 40–60 % seiner Kapazität, dazu kommen ±20 % Toleranz. Damit bleiben eher 0,4–0,6 s statt 0,9 s. Das ist knapp für ROM-Boot + Bootloader + App bis PWR_HOLD, die Bootzeit ist noch nicht gemessen.
   Vorschlag: C210 mit Typ festlegen (MPN, X7R, ≥ 16 V, 1206) oder auf 22 µF erhöhen. Bootzeit messen. In der Firmware PWR_HOLD so früh wie möglich setzen (Bootloader-Hook).

3. **Display_SD_RTC, J402 (microSD): Pull-ups und Bulk-Kondensator fehlen.**
   CMD (MOSI), DAT0 (MISO), DAT3/CS sowie DAT1/DAT2 (offen) haben keine Pull-ups. Die SD-Spezifikation und die Espressif-Hinweise zu SD/SPI verlangen 10–50 kΩ auf allen Datenleitungen. Offene DAT1/DAT2 können im SPI-Modus Probleme machen. SD_CS und TFT_CS sind während des ESP-Boots offen, weil die IOs ohne Pull starten (ESP32-S3-Datenblatt, Tabelle der IO-MUX-Reset-Zustände). Am Kartenslot sitzt nur C402 100 nF. Das Stecken einer Karte kann die 3V3-Schiene kurz einbrechen lassen.
   Vorschlag: 10 kΩ nach 3V3 an SD_CS, MOSI, MISO, DAT1, DAT2 (und an TFT_CS), dazu 10 µF an J402-VDD.

4. **Alle Sheets: MPN und Spannung fehlen bei 56 Bauteilen.**
   Ohne MPN sind alle C, alle R, D203 (SMF5.0A), J301, J401, J402, J501, SW301 und SW302. Die Kondensatoren haben keine Angabe zu Spannung und Dielektrikum. Wichtig sind hier: C202/C212/C213 an VBUS (beim Einstecken bis etwa 2 × 5 V Überschwinger, BQ24074-IN verträgt 26 V; SLUS810N 10.2.2.5 empfiehlt ausreichend Spannungsfestigkeit), C210 (siehe Punkt 2) sowie C208/C209/C302 (die effektive Ausgangskapazität des TPS63000 soll 15 µF nominal erreichen, SLVS520C 8.2.2.3.2).
   Vorschlag: MPN-Felder ergänzen (kistack:kicad-bom), VBUS-Kondensatoren mit ≥ 16 V.

5. **Board, U201 (BQ24074): keine Thermal-Vias im Exposed Pad.**
   Beim Laden mit Power-Path verliert der BQ24074 (VIN−VOUT)·IIN + (VOUT−VBAT)·ICHG ≈ 0,6 V·1,4 A + (4,4−3,2) V·1 A ≈ 2 W. Das Thermal Pad muss deshalb gut an GND angebunden sein (SLUS810N, Layout Guidelines). Der Footprint (Standard-VQFN-16) hat keine Vias, und auf dem Board gibt es noch keine. Ohne gute Anbindung regelt der Chip den Ladestrom über die Temperaturbegrenzung (125 °C) herunter.
   Vorschlag: 4–5 Vias (0,3 mm) im EP auf die GND-Lage In1 und GND-Kupfer auf Top/Bottom. Beim Routing beachten.

6. **Board, J302: hole_clearance 0,194 mm** (bekannt, board.md). Mit dem Fab klären, ob 0,19 mm NPTH-zu-Pad geht. Sonst den Footprint anpassen. Vor der Bestellung entscheiden.

### Hinweise

1. **Power, U201 ILIM: Eingangsstrom bei Quelle ≥ 1,5 A ist etwa 1,4 A, nicht 1,3 A.** Für 0,5–1,5 A gilt KILIM = 1610 AΩ typ. (1500–1720), nicht 1525 (SLUS810N, Electrical Characteristics). 1610/1150 Ω = 1,40 A (1,30–1,50 A), knapp an den 1,5 A der Quelle. Der Standard-USB-Wert mit 3,36 kΩ ist richtig: 0,45 A (0,40–0,51 A). Die Doku sollte das korrigieren. Wer mehr Abstand will, nimmt R203 = 1,24 kΩ (1,30 A typ.).
2. **Power, Q201: Verpolschutz wirkt nicht, wenn USB steckt.** Steckt ein falsch gepolter Akku und gleichzeitig USB, legt der BQ24074 Spannung an BAT/VBAT_PROT (Akku-Erkennung, Laden). Q201 (Gate an GND) schaltet dann ein, und der Lader treibt Strom in den verpolten Akku. Der BAT-Pin sieht dabei negative Spannung. Nur bei falsch konfektioniertem Pack relevant (XH ist verpolsicher). In der Doku als Grenze des Konzepts vermerken.
3. **Power, PWR_EN: langsame Flanke an EN.** EN fällt mit τ ≈ 1 s durch den Bereich 1,2–0,4 V, der Abschaltpunkt ist dort nicht definiert. Startet der ESP32 in dieser Phase neu (Brownout) und setzt PWR_HOLD sofort, geht der Sender wieder an. Firmware-Vorschlag: PWR_HOLD beim Boot nur setzen, wenn BTN_N low ist oder der Reset-Grund WDT/SW/Deep-Sleep ist. Beim ersten Aufbau testen.
4. **Power, U203/U204 an VBUS:** Beide vertragen absolut max. 6,5 V. D203 (SMF5.0A, VBR min 6,4 V) klemmt bei Spitzenstrom erst bei etwa 9 V. Kurze Überschwinger beim Einstecken können darüber liegen. Bisher kein Fehler, beim ersten Aufbau VBUS-Einschaltspitze messen (bei Bedarf 1–10 Ω vor VDD von U203/U204).
5. **MCU, J301 (UART-Header) Pin 1 = 3V3:** Ein USB-UART-Adapter, der 3V3 liefert, speist die 3V3-Schiene im ausgeschalteten Zustand rück. Pin 1 beim Anschluss offen lassen oder kennzeichnen.
6. **Display_SD_RTC, U401 INTA:** Nach dem Reset gibt Pin 7 einen 32,768-kHz-Takt aus (INTAPM = 00, Notizen). Ohne Pull-up fließt kein Strom, die Firmware sollte den Takt trotzdem abschalten (COF).
7. **Display_SD_RTC, J402 Pad 9/10:** Die Kontakte der Kartenerkennung sind nicht beschaltet. Gewollt? Sonst einen IO vorsehen.
8. **Display_SD_RTC, SPI-Bus:** Manche ST7796-Module schalten MISO bei CS high nicht hochohmig. Dann stört das Display die SD-Karte. Beim Modulkauf prüfen (gehört zum offenen Punkt Display).
9. **Doku-Widersprüche:** requirements.md und parts.md nennen J201 noch als B2B-XH-A (vertikal), Schaltplan und Board haben S2B-XH-A (liegend, Entscheidung 2026-12-01). requirements.md, parts.md und architecture.md nennen für L201 noch den vorläufigen Footprint NR-30xx, verwendet wird schon `OpenDriveHub:L_Bourns_SRN3012BTA` (Pads 1,3 × 3,5 mm bei ±1,1 mm, passt zum Bourns-Land-pattern laut Notizen). board.md nennt im Summary 80 × 65 mm, gilt sind 90 × 75 mm. Die fp-lib-table-Beschreibung lautet "CopperChat local footprints".
10. **Board:** Es gibt noch keine GND-Fläche (In1 laut Stackup). L201/C209 liegen 5,2/5,4 mm von U202 (bekannt, M9). Der Hot-Loop des TPS63000 soll kurz sein (SLVS520C, Layout).

## 4. Geprüft und in Ordnung

- **BQ24074 (U201):** Pinbelegung RGT inkl. EP (Pad 17 an GND) passt zum Footprint. ISET 887 Ω → 1,00 A (KISET 890). TMR 68,1 kΩ → 9,1 h (KTMR 48 s/kΩ, Bereich 18–72 kΩ). TS 10 kΩ fest ist laut Pin-Beschreibung der richtige Weg ohne NTC. ITERM offen = 10 % (BQ24074 Pin 15). CE an GND. EN2 = VSYS / EN1 = GND = ILIM-Modus (VIH 1,4 V). RILIM 1,15 kΩ und 3,36 kΩ liegen im Bereich 1,1–8 kΩ. Die ILIM-Kette ist nie offen. Kondensatoren IN 1 µF, OUT 4,7 µF (+10 µF), BAT 4,7 µF entsprechen den Vorgaben. CHG/PGOOD mit 100 kΩ (zulässig 1–100 kΩ).
- **CC-Erkennung:** VREF_CC 0,68 V, R219/R220 begrenzen den Eingangsstrom, Push-Pull-Ausgänge auf das ODER-Gatter, Q205 mit R221 sicher aus ohne VBUS. Pinbelegung MCP6562 SOIC-8 und 74LVC1G32 SOT-353 passt.
- **TPS63000 (U202):** Pinbelegung DRC passt zum Footprint, Thermal Pad an PGND mit Vias. FB 1 MΩ / 178 kΩ → 3,31 V (R2 im Bereich 200 kΩ empfohlen). Cff 2,2 pF = 2,2 µs / R1 (Gl. 2). VINA über 100 Ω / 100 nF wie im Referenzdesign. PS/SYNC an GND = Power-Save. CIN 10 µF (≥ 4,7 µF), COUT 2 × 10 µF wie in Table 1. Lastabtrennung im Shutdown, Shutdown-Strom 1 µA max.
- **L201:** Footprint `OpenDriveHub:L_Bourns_SRN3012BTA` ist zugeordnet und wird auf dem Board verwendet (1,3 × 3,5 mm, Abstand 0,9 mm). 2,2 µH entspricht der Empfehlung.
- **Soft-Latch, Grundfunktion:** Taster → D201 → EN ein. IO17 → D202 hält. Loslassen/Reset wird durch C210/R212 überbrückt. IO17 und IO47 starten ohne Pull (ESP32-S3-Datenblatt, Reset-Zustände), D202 sperrt. Im ausgeschalteten Zustand gibt es keinen Pfad von VSYS/USB oder IO17 nach PWR_EN: EN bleibt durch R212 auf GND, USB-Einstecken schaltet nicht ein. BTN_N-Pegelwandlung über Q202 passt (Vgs bis 4,4 V).
- **Q201 DMP2035U:** Drain an Akku+, Source an VBAT_PROT, Gate GND. Die Body-Diode zeigt in die richtige Richtung, Rds(on) 45 mΩ max bei −2,5 V. SOT-23-Pads G/S/D passen.
- **Schaltbarer Teiler Q203/Q204:** Aus heißt kein Strom, Body-Diode sperrt Richtung R201, R202 hält IO1 auf GND (keine Rückspeisung). Ein: Vgs = −VBAT. 100k/100k → 2,1 V bei 4,2 V, liegt im 12-dB-Bereich.
- **USB-C:** CC1/CC2 je 5,1 kΩ. A6/B6 und A7/B7 jeweils verbunden. USBLC6-2SC6 nach ST-Pinout (1/6 I/O1, 3/4 I/O2, 2 GND, 5 VBUS), Durchgang richtig (Buchse → 1/3, ESP → 6/4). SMF5.0A mit Kathode an VBUS. D+ → IO20 (Modulpin 14), D− → IO19 (13). SBU offen, Schirm an GND. Pad-Zuordnung des GT-USB-7010ASV-Footprints entspricht dem 16P-Standard.
- **ESP32-S3-WROOM-1U-N16R2:** Alle Modulpins entsprechen der Pinmap in architecture.md (IO1, 2, 4–18, 21, 38, 43, 44, 47). Strapping: IO0 mit BOOT-Taster und internem Pull-up. IO3, IO45, IO46 offen (IO45/46 mit internem Pull-down → 3,3-V-Flash, Boot normal). Keine Flash/PSRAM-Pins benutzt (IO26–32 nicht herausgeführt, IO35–37 frei bei Quad-PSRAM). EN mit 10 kΩ / 1 µF (Modul-Datenblatt-Empfehlung) und RESET-Taster. 22 µF + 100 nF an 3V3.
- **PCF85263AT (U401):** SO-8-Pinbelegung passt (1 OSCI, 2 OSCO, 3 VBAT, 4 VSS, 5 SDA, 6 SCL, 7 INTA/CLK, 8 VDD). Quarz direkt ohne Lastkondensatoren (intern). 100 nF an VDD und VBAT. CR1220 an VBAT.
- **Display-Header J401, I²C, Link:** Beide Busse mit 4,7 kΩ, IO_INT mit 10 kΩ, Adressen ohne Kollision. Link J501: 3V3, GND, SDA, SCL, /INT wie vorgegeben. Header-Belegung entspricht dem Platzhalter laut requirements.md.

## 5. Offene Punkte, die die Doku schon nennt

- Display-Modul fehlt (Header-Belegung, Backlight-Treiber, Touch-RST teilt IO21).
- Passform CR1220 im Keystone 500, Polarität Pad 1 nicht bestätigt.
- Akku-Pack-Daten unverifiziert. Kein Hardware-Unterspannungsschutz (nur Firmware + Pack).
- CC-Schwelle aus VBUS ohne sichere Trennung an der Spezifikationsgrenze.
- Ladezeit mit Standard-USB gegenüber Timer 9,1 h.
- Betrieb ohne Akku: Taster beim Flashen halten.
- Bootzeit, Light-Sleep-Hold von IO17 messen.
- Strombudget und Laufzeit nicht berechnet.
- Link: Kabellänge, ESD, Serienwiderstände.
- J302-Hole-Clearance, M9/M10 aus dem Placement-Review.
- Quarz-CL in der Firmware auf 6 pF setzen.
