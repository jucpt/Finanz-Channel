# Kritik & Faktencheck Langvideos – Runde 2 (LV1 Brutto→Netto, LV2 100 € im Monat)

Stand: 10.12.2026 · Prüfer: externer Kritiker, Entstehungsweg unbekannt · Grundlage: `scripts/md/LV1.md`, `scripts/md/LV2.md`, Visuals in `scripts/episodes/LV*.json`, Szenenzeiten aus `remotion/out/props/LV*.json`, Runde 1 (`docs/kritik-langvideos-r1.md`).

**Kurzurteil:** Die Rechnungen stimmen. Die meisten Fixes aus Runde 1 sind umgesetzt: keine `[PRÜFEN]`-Tags mehr im Bild, Kapitelkarte 4 ist da, „soweit“ und „ab dem Monat nach dem 23. Geburtstag“ stehen drin, der Real-mit-real-Vergleich und das Crash-Szenario auch. Was bleibt, sind Feinheiten mit Folgen. Erstens ist der LV1-Hook auf Zeilenebene angreifbar. Zweitens ist das 2027-Kapitel mit einem Datum aufgenommen, das am Upload-Tag schon veraltet ist. Drittens bremsen beide Videos in Minute 1 mit Technik statt Spannung. Viertens rechnet LV2 Tagesgeld mit einer schwachen Annahme klein. Hochladbar nach den Fixes unten. Bei LV1 ist die Aktualisierung von c37–c41 nach dem 18.12. Pflicht.

---

## 1. Scores (1–10)

| Kriterium | LV1 | LV2 | Begründung kurz |
|---|---|---|---|
| Hook-Stärke (erste 30 s) | **7** | **7** | LV1: Die Zahl kommt in 0–10 s, die Auflösung ab 0:32. Gut. Aber die Behauptung „der größte Abzug ist nicht die Steuer“ ist auf der Abrechnung falsch (s. Schwäche A1). Ab 0:45 kommen 17 s Agenda. LV2: Zitat plus „zwei Zahlen, beide stimmen“ ist ein guter Open Loop. Danach folgen aber 9 s Disclaimer (0:16–0:25) und 26 s konformer Monatszins (0:44–1:10). |
| Originalität | **6** | **7** | LV1: Brutto-Netto bleibt Massenware. Mitrechnen, Arbeitgeberseite und „fest vs. geplant“ heben es leicht ab. LV2: „vier Zahlen, eine ehrliche“, Real-mit-real-Vergleich und Crash-Beispiel sind eigenständiger als der übliche Sparplan-Rechner. |
| Klarheit | **7** | **7** | LV1: c15 (Vorsorgepauschale, 1.900-€-Deckel der Arbeitslosenversicherung) ist Lohnbüro-Wissen und verliert die Zielgruppe. Kapitel 3 hat weiter 7 Szenen. LV2: rund 50 verschiedene Zahlen in 10 min, dichte Stellen in c05, c15, c17, c19, c24, c27/c28. |
| Faktentreue | **9** | **9** | 24 + 19 Prüfungen, alle Rechenwerte korrekt. Abzüge: LV1-Hook (Formulierung), „14 bis 42 Prozent“ ohne 45 %. LV2: Gesprochen „rund 36 Jahre“, exakt sind es 35,0. Das Bild sagt selbst „exakt 35“. |
| Zielgruppen-Passung (18–30) | **7** | **8** | LV1: Azubi, 2.000 € und Mythen passen. Vorsorgepauschale-Mechanik, BBG 5.812,50 € und BBG 2027 für Gutverdiener (c11, c15, c39) gehen an 18–30 vorbei. LV2: „früh anfangen“ und „kleine Raten“ treffen genau. |
| Markenkonsistenz | **9** | **9** | Annahmen, Rechenweg und Status-Trennung sind konsequent. Kleiner Bruch: Upload-Text LV1 nennt „Stand 9. Dezember“, das Video sagt „10. Dezember“. |
| Plattform-Eignung (Langvideo, Retention) | **7** | **7** | Kapitel sind ok (Start 00:00, alle ≥ 10 s, Endscreen 20 s). Beide haben ein sichtbares Kapitel namens „Endscreen“. Bei LV2 passen die Kapitelnamen nicht zu den Kapitelkarten (c13, c30). Retention-Dellen: LV1 c15, c26/c27. LV2 c04, c08, c13/c14. |
| Risiko (10 = keins) | **9** | **8** | LV1: reine Steuerinfo mit Beispielkennzeichnung. Rest-Risiko: veralteter 2027-Status am Upload-Tag. LV2: Ausgewogener als in Runde 1. Aber das 5 %-Szenario wird ab c27 de facto zum Aktienfonds, und das Tagesgeld steht mit pessimistischen 0,5 % über 40 Jahre daneben. c32: „Im Tagesgeld-Szenario wäre real weniger übrig“. Das kippt die Balance (ESMA: Risiken und Alternativen gleichwertig darstellen). |
| **Ø** | **7,6** | **7,75** | Runde 1: 7,0 / 7,4 |

**Werte unter 8, klar benannt:**
- **LV1 Hook 7:** Die Hook-Behauptung ist angreifbar, und die Agenda in c04 steht in der ersten Minute.
- **LV1 Originalität 6:** Das Thema ist gesättigt. Den Unterschied macht nur die Ausführung.
- **LV1 Klarheit 7:** c15 und Kapitel 3 sind zu lang bzw. zu technisch.
- **LV1 Zielgruppe 7:** zu viel BBG- und Vorsorgepauschalen-Stoff.
- **LV1 Plattform 7:** Kapitel „Endscreen“, Dellen bei c15 und c26/c27.
- **LV2 Hook 7:** Disclaimer plus Monatszins-Mathe in den ersten 70 s.
- **LV2 Originalität 7:** Das Thema ist gesättigt, der Aufbau ist gut.
- **LV2 Klarheit 7:** Zahlendichte.
- **LV2 Plattform 7:** Kapitelnamen passen nicht zu den Karten, Kapitel „Endscreen“, zwei Exkurse (72er-Regel, Zins ≠ Rendite) als Absprungpunkte.

---

## 2. Nachgerechnete Zahlen (unabhängig in Python)

Methode: eigenes Skript (`/tmp/claude-0/s/349014416531/scratchpad/r2/check.py`), importiert `finanz.py` nicht.
- **Lohnsteuer:** § 32a EStG 2026 (Grundfreibetrag 12.348 €, Zonen bis 17.799 / 69.878 / 277.825 €, zvE und Steuer abgerundet). SV 2026: RV 18,6 %, AV 2,6 %, KV 14,6 % + 2,9 %, PV 3,6 % + 0,6 %, BBG 8.450 / 5.812,50 €. Vorsorgepauschale = RV + KV (14,0 + 2,9)/2 + PV + AV, Letztere nur soweit KV + PV + AV ≤ 1.900 €. Pauschbeträge 1.230 / 36 €. Monats-LSt = Jahressteuer/12, auf den Cent abgerundet. Weihnachtsgeld per Jahresmethode.
- **Sparplan:** konformer Monatszins, Einzahlung am Monatsende, 26,375 %, Teilfreistellung 30 %, Sparerpauschbetrag 1.000 €.
- **Gegencheck mit `finanz.py`:** Netto 2.000 / 3.000 / 4.000 €, Weihnachtsgeld-LSt, Sparplan 40 J., Minijob-Grenze, Verdopplungszeit. Alles identisch.

### LV1 (18 Prüfungen im Skript + 6 Nebenwerte, alle OK)

| # | Szene | Gesprochen/Bild | Nachgerechnet | Urteil |
|---|---|---|---|---|
| 1 | c03 | Abzüge 946 €, 31,5 % | 945,58 €, 31,52 % | OK |
| 2 | c14/c15 | Vorsorgepauschale 7.254 € (AV 0, weil KV + PV 3.906 € > 1.900 €) | 3.348 + 3.042 + 864 = 7.254 € | OK |
| 3 | c16/c19 | zvE 27.480 €, ESt 3.517 €, LSt 293,08 €/Monat | 27.480 / 3.517 / 293,08 € | OK |
| 4 | c19 | Grenzsteuersatz 27 %, Ø 12,8 % | 27,32 % / 12,80 % | OK |
| 5 | c09 | mit Kind: −18 € PV, netto rund +13 € | +13,08 € | OK |
| 6 | c17 | Azubi zvE rund 9.182 €, LSt 0 | 9.181,80 € (AV voll, da 1.524,60 € ≤ 1.900 €) | OK |
| 7 | c24 | 2.000 €: ESt 1.058 €, Grenzsatz 24 %, Ø 5,9 % | 1.058 € / 24,0 % / 5,91 % | OK |
| 8 | c29 | Netto 1.100 / 2.000 / 4.000 €: 867,35 / ≈1.477 / ≈2.606 € | 867,35 / 1.476,84 / 2.605,50 € | OK |
| 9 | c33 | 57 Cent pro Euro Arbeitgeberkosten | 2.054,42 / 3.634,50 = 56,5 Cent | OK (Rundung grenzwertig, aber korrekt) |
| 10 | c35 | +100 € brutto → gut 56 € netto | +56,33 € | OK |
| 11 | c36 | Weihnachtsgeld 1.500 €: LSt 22 % (330 €), netto ≈ 844 € | 330 € / 843,75 € | OK |
| 12 | c38 | Minijob 633 €, +121 €/Monat bei 40 h | ⌈14,60·130/3⌉ = 633 € · 121,33 € | OK |
| 13 | c39 | KV-Beitrag 2027 max. +49 € | (6.375 − 5.812,50) × 8,75 % = 49,22 € | OK |
| 14 | c42 | „gut zwei Drittel“ SV | 69,0 % | OK |

(Weitere OK ohne eigene Zeile: SV 652,50 €, Quote 21,75 %, max. KV 508,59 €, GFB/12 = 1.029 €, 4.000 €: 34,9 %, PV-Entwurf +9 €.)

### LV2 (19 Prüfungen, 17 OK, 2 kosmetisch)

| # | Szene | Gesprochen/Bild | Nachgerechnet | Urteil |
|---|---|---|---|---|
| 1 | c06 | 148.252 € nach 40 J. | 148.252,46 € | OK |
| 2 | c05 | Zinsen Jahr 40: rund 7.028 € | 7.028,46 € | OK |
| 3 | c10/c11 | A 82.982 €, B-Aufholrate knapp 90 € | 82.982,11 € / 89,80 € | OK |
| 4 | c15 | 3 % / 7 %: 91.719 / 247.154 € | 91.718,99 / 247.154,20 € | OK |
| 5 | c17 | −30 % zu Beginn von J. 40: rund 42.000 € weg, Endwert rund 104.000 € | 42.007 € / 104.145 € | OK |
| 6 | c18 | Tagesgeld 0,5 %: rund 53.000 € | 53.111,94 € | OK |
| 7 | c19 | 1 Pp Kosten: −32.146 €, rund 22 % | 32.146,08 € / 21,7 % | OK |
| 8 | c22 | real bei 2 %: 67.142 € | 67.142,12 € | OK |
| 9 | c24 | Einzahlungen real rund 33.000 € | 33.126,41 € | OK |
| 10 | c27/c28 | Steuer 18.245 €, ohne TFS 26.178 €, nach Steuer 130.007 € | 18.245,36 / 26.177,84 / 130.007,10 € | OK |
| 11 | c31 | real nach Steuer 58.879 €, bei 3 %: knapp 40.000 € | 58.878,97 / 39.854,57 € | OK |
| 12 | c32 | real/real knapp das 1,8-Fache | 1,777 | OK |
| 13 | c23 | „halbiert sich die Kaufkraft nach rund 36 Jahren“ | exakt 35,0 J. (72/2 = 36 ist nur die Faustregel) | **Abweichung, kosmetisch.** Sprechtext: „nach rund 35 Jahren, die Faustregel sagt 36“. |
| 14 | c08 | „Regel liegt jeweils nur wenige Monate daneben“ | 3 %: 6,6 Monate, 5 %: 2,3 Monate, 7 %: 0,6 Monate. Bei 2 % (c23) sind es 12 Monate | **Grenzfall.** Für 3–7 % ok, widerspricht aber c23. Lösung wie #13. |

**Zahlenfehler im engeren Sinn: keine.**

---

## 3. Restschwächen + konkrete Fixes

### LV1
1. **Hook auf Zeilenebene falsch verstanden (wichtigster Punkt).** „Der größte Abzug ist nicht die Steuer“: Auf der Abrechnung ist die Lohnsteuer mit 293,08 € die **größte Einzelzeile** (RV 279, KV 262,50). Stimmen tut es nur für die vier Versicherungen zusammen. Jemand, der den eigenen Zettel daneben legt, schreibt sofort „Falsch, Lohnsteuer ist am höchsten“. Für „Nachgerechnet“ ist das Gift. **Fix c00:** „…Und der größte Brocken ist nicht die Steuer, sondern die Sozialversicherung.“ c03 sagt bereits „Block“, also passt das.
2. **2027-Kapitel mit eingebranntem Datum.** c37 spricht „Stand ist der 10. Dezember 2026“, c40-Visual „Stand 10.12.2026“. Upload laut Plan: 20.12., also **nach** der Bundesratssitzung am 18.12. Falls die Reform dort durchgeht, sind c40/c41 am Upload-Tag falsch („nur Entwurf“, „ändert sich nichts“). **Fix:** c37/c40/c41 nach dem 18.12. neu sprechen und rendern, Datum = Render-Datum. Upload-Text LV1 nennt „Stand 9. Dezember“ und muss angeglichen werden.
3. **c15 (Vorsorgepauschale/AV-Deckel) raus oder ins Bild.** 70 Wörter Lohnbüro-Mechanik, die für 18–30 nichts ändert. **Fix:** Sprechtext auf „Die Vorsorgepauschale bildet deine Sozialbeiträge ab, Details im Bild“ kürzen. Die 1.900-€-Regel nur als Visual-Zeile.
4. **Erste Minute:** c01 (13 s Annahmen) plus c04 (17 s Agenda) sind 30 s ohne neue Information in den ersten 62 s. **Fix:** c04 auf einen Satz kürzen („Danach: jede Zeile, ein Gehalt zum Mitrechnen, zwei Mythen und 2027.“). Die Liste bleibt nur im Bild.
5. **Kapitel 3 weiter lang (c21–c27, 7 Szenen).** c26/c27 (Abrechnung lesen, Soli, Kirchensteuer) sind ein eigenes Thema und gehören in ein eigenes Kapitel „Deine Abrechnung lesen“. Das hilft auch als Suchkapitel.
6. **„von 14 bis 42 Prozent“ (c18):** Der Spitzensatz von 45 % ab 277.826 € fehlt. **Fix:** „…bis 42 Prozent, für sehr hohe Einkommen 45.“
7. **c39 ist für die Zielgruppe irrelevant** (nur Einkommen über 5.812,50 €). Auf einen Satz kürzen.
8. **Kapitel „Endscreen“** ist in der Kapitelliste für Zuschauer sichtbar. Umbenennen in „Deine Frage“ oder mit „Zusammenfassung“ zusammenlegen.

### LV2
1. **Erste 70 Sekunden.** c01 Disclaimer (9 s) direkt nach dem Hook, dann c04 mit 26 s konformem Monatszins und 41 Cent. Das ist die schwächste Stelle des Videos. **Fix:** c01 auf eine Einblendung plus einen Halbsatz reduzieren („Modellrechnung, keine Beratung, alle Annahmen offen.“). c04 als optionales „Für Nerds: Rechenweg in der Beschreibung“ auslagern oder hinter c06 schieben.
2. **Tagesgeld-Szenario einseitig.** 0,5 % konstant über 40 Jahre bei 2 % Inflation heißt dauerhaft −1,5 % real. Das 5 %-Szenario bekommt dagegen +3 % real. Die Gegenüberstellung in c18, c24 und c32 („real weniger als eingezahlt“) wirkt wie eine Lenkung weg vom Tagesgeld. **Fix:** Tagesgeld zusätzlich mit „Zins = Inflation (2 %)“ zeigen. Nachgerechnet: 73.144 € nominal, real **33.126 €**, also genau die realen Einzahlungen, vor Steuer. Satz: „Hält der Zins mit der Inflation Schritt, bleibt die Kaufkraft erhalten, mehr nicht.“ c32 entsprechend neutral formulieren.
3. **Wechsel „Rendite“ → „Aktienfonds“ in c27** passiert stillschweigend. **Fix:** ein Satz in c27: „Für die Steuer nehmen wir an, die 5 Prozent stammen aus einem Aktienfonds. Das ist eine Annahme, keine Empfehlung.“
4. **72er-Regel doppelt und widersprüchlich** (c08 „wenige Monate daneben“, c23 „rund 36“ statt 35). **Fix:** c23 „nach rund 35 Jahren“. Optional c08 streichen: Die Szene ist ein Exkurs mit Absprungrisiko und kommt in S11 ohnehin.
5. **Kapitelnamen ≠ Kapitelkarten:** YouTube „Kapitel 3: Szenarien, Schwankung & Kosten“ vs. Karte „Die Annahme entscheidet“, „Kapitel 6: Ergebnis“ vs. „Alles zusammen“. Vereinheitlichen. Kapitel „Endscreen“ umbenennen (wie LV1).
6. **c24 überladen:** 33.000 / 21.739 / 24.054 € plus der 4 %-Exkurs zu 2020–2025 in einer Szene. Die VPI-Zahl in eine eigene Kurzszene schieben oder nur im Bild zeigen.
7. **c13/c14 (Zins ≠ Rendite)** kommt nach c02 zum zweiten Mal. Zwei Szenen für einen Satz. Zu einer zusammenlegen.

### Beide
- Vor Upload die drei Stichproben im BMF-Abgabenrechner wirklich machen (2.000 / 3.000 / 4.000 €). Laut Quellenliste ist das weiter offen. Das Modell weicht nach eigener Angabe „um wenige Euro“ vom PAP ab. Der Kanal lebt davon, dass das stimmt.
- In `upload/texte/*.md` stehen noch viele `[PRÜFEN]`-Marker (u. a. LV1 Zeile 82 im Entwurf des angepinnten Kommentars). Vor dem Kopieren in YouTube entfernen.
