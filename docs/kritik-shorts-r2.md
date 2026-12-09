# Kritik Shorts S01–S12 · Runde 2

Stand: 09.12.2026 · Grundlage: `scripts/md/S01–S12.md`, `scripts/episodes/S01–S12.json`, Renderer `remotion/src` (nur gelesen)
Maßstab wie R1: skeptisch, 8 = „kann so raus“. Risiko: 10 = kein Risiko.
Alle Zahlen unabhängig nachgerechnet (eigenes Skript im Anhang, ohne `finanz.py`/`zahlen.json`).

## 1. Scores

| Short | Hook | Orig. | Klarheit | Fakten | Zielgr. | Marke | Plattform | Risiko | **Min** | Ø |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 Brutto→Netto | 7 | **5** | 6 | 9 | 9 | 9 | 7 | 9 | **5** | 7,6 |
| S02 Mythos #1 | 8 | **6** | 8 | 8 | 8 | 9 | 8 | 9 | **6** | 8,0 |
| S03 Mindestlohn real | 8 | 7 | 8 | 8 | 7 | 8 | 7 | 9 | **7** | 7,8 |
| S04 Start 25 vs. 35 | 7 | **5** | 8 | 9 | 7 | 8 | 7 | 8 | **5** | 7,4 |
| S05 Azubi-Netto | 8 | 7 | 8 | 9 | 9 | 8 | 8 | 9 | **7** | 8,3 |
| S06 Mythos #2 Weihnachtsgeld | 8 | 7 | 7 | 7 | 7 | 7 | **6** | 9 | **6** | 7,3 |
| S07 Zinsen J. 31–40 | 8 | 7 | 7 | 7 | 7 | **6** | 8 | 8 | **6** | 7,3 |
| S08 1.000 € von 2020 | 7 | **5** | 8 | 7 | 8 | 8 | 6 | 10 | **5** | 7,4 |
| S09 Mythos #3 25 € | 7 | 6 | 7 | **5** | 8 | 6 | 8 | 6 | **5** | 6,6 |
| S10 Oma 50 € | 8 | 6 | **6** | 7 | 8 | 8 | 6 | 10 | **6** | 7,4 |
| S11 72er-Regel | 8 | 7 | 6 | **5** | 7 | **5** | 6 | 9 | **5** | 6,6 |
| S12 Minijob 2027 | 8 | 7 | 8 | 7 | 9 | 8 | 7 | 7 | **7** | 7,6 |

Fortschritt gegenüber R1 ist echt: Ø-Minimum von 5,0 auf 5,8, die Steuer-Zahlen (AV-Deckel) stimmen jetzt alle. Trotzdem erreicht **kein Short überall 8**. Neue Fehler sind dazugekommen (S11-Rundung, S09-Realrechnung, S07-Schlussmoral).

## 2. Prüfung der R1-Kritikpunkte

| Punkt | Status | Befund |
|---|---|---|
| Bauformen A–D zugewiesen | **teilweise** | A: S01, S05, S12 · B: S08, S10 · C: S02, S06, S09 · D: S03, S04, S07, S11. **B ist nicht umgesetzt:** s01 ist in S08/S10 wieder eine statische `TitleCard` (Kicker „SCHÄTZ MAL“). Es gibt keinen Zähler und keine 1,5-s-Pause (weder im Renderer noch in `build_props.py`). Das ist genau die Titelkarte, die G2 abschaffen sollte. |
| Stempel in Sekunde 1 (C) | **erledigt** | `stampFirst` → Stempel ab Frame 3 (`Cards.tsx`). Aber S02 und S09 lassen die KI-Stimme den Mythos weiter als Aussage sprechen („Mehr Brutto, weniger Netto.“ mit Punkt). Mit Fragezeichen wäre es sauberer. |
| Loops (D): Schluss mündet grammatisch in den Hook | **2 von 4** | S03 ok („Die lautet nämlich: Mindestlohn plus 51 Prozent.“). S04 ok, solange die TTS „Der Spätstarter hat“ nicht mit fallender Satzmelodie abschließt (Szenen werden einzeln vertont → Bruch hörbar, testen). S07 ist grammatisch ok, inhaltlich aber falsch (siehe S07). **S11 ist kaputt:** „Denn auch 2,6 Prozent Inflation klingen klein.“ ergibt keinen Sinn. |
| CTAs ohne Plattform/Wochentag | **erledigt** | Kein „Sonntag“, „Langvideo“, „abonnieren“ oder Plattformname in den 12 JSON. Neues Problem: 5/12 CTAs mit der Schablone „Nur die Zahl“/„deine Zahl“ (S01, S05, S06, S08, S10). S01 und S05 haben den Wortlaut identisch. S11 ist eine Ja/Nein-Frage (gegen G4). |
| Sachfehler S07 („Zinsen auf Zinsen“) | **erledigt** | Satz entfernt, neuer Hook J. 31–40 stimmt (54.714,87 vs. 45.537,59 €). |
| Sachfehler S11 („dein Geld halbiert sich“) | **erledigt, aber neuer Fehler** | Kaufkraft korrekt benannt. Dafür jetzt „72 geteilt durch 2,6 ergibt rund 27“. Falsch: 72 ÷ 2,6 = 27,69, also ≈ 28. |
| Sachfehler S12 (BBG, Steuerreform) | **erledigt** | BBG und Reform raus, Minijob-Bon drin. Offen: RV-Satz 2027 unbestätigt. |
| Sachfehler S03 (Zeitbezug 51 %) | **weitgehend** | s02 nennt „von 2015 bis 2025“, das Bild auch. Der gesprochene Hook „Mindestlohn plus 51 Prozent“ ist im Dez. 2026 (13,90 € = +63,5 %) ohne Jahr aber missverständlich. |
| Faktencheck S01/S02/S06 (AV-Deckel) | **erledigt** | 293,08 / 2.054,42 / 56,33 / 43,67 % / 330 / 843,75 / 22,0 % / 9,8 % stimmen alle. |
| G5 Hook-Scores nicht selbst vergeben | **nicht erledigt** | Weiterhin 10 Hooks mit Selbstnote pro Short. Jeder gewählte Hook hat wieder 8/10. |
| G9 kein „Sparen“ bei 5 % | **nicht erledigt** | S09: Mythos, Stempeltext und CTA sprechen von „Sparen“. Der Reserve-Hook in S04 auch („fast doppelt so viel sparen“). |
| Hart codierte Farbe `#B35C00` | **nicht erledigt** | Steht jetzt im Myth-Stempel für HALB WAHR/JEIN (`Cards.tsx`, Z. 70). |

## 3. Formale Prüfung (Hook, Du, Länge)

| Short | Hook-Feld (W.) | 1. Sprechsatz (W.) | Du-Ansprache gesprochen | Wörter | s @150 | s @175 | Szenen |
|---|---|---|---|---|---|---|---|
| S01 | 6 | 8 | ja | 66 | 26,4 | 22,6 | 4 |
| S02 | 5 | 5 | ja | 66 | 26,4 | 22,6 | 5 |
| S03 | 6 | 4 | **nein** | 56 | 22,4 | **19,2** | 4 |
| S04 | 6 | **11** | **nein** | 55 | 22,0 | **18,9** | 4 |
| S05 | 5 | 7 | ja | 63 | 25,2 | 21,6 | 4 |
| S06 | 4 | 4 | ja | 73 | 29,2 | 25,0 | 5 |
| S07 | 7 | **10** | **nein** (nur Overlay) | 63 | 25,2 | 21,6 | 4 |
| S08 | 7 | **11** | ja | 57 | 22,8 | **19,5** | 5 |
| S09 | 6 | **9** | ja | 70 | 28,0 | 24,0 | 4 |
| S10 | 7 | 8 | ja | 71 | 28,4 | 24,3 | 5 |
| S11 | 6 | 5 | ja | 57 | 22,8 | **19,5** | 4 |
| S12 | 6 | **13** | ja | 69 | 27,6 | 23,7 | 4 |

- Keine Begrüßung. „Frohe Feiertage“ (S10) ist eine Verabschiedung und datiert das Video.
- Hook-Feld ist überall ≤ 8 Wörter. Aber in 5 Shorts weicht der **gesprochene** Hook ab und ist länger (S04, S07, S08, S09, S12). Wer nur hört, bekommt den langen Satz.
- **4 Shorts liegen bei 175 W/Min unter 20 s** (S03, S04, S08, S11). Die Schätz-Pause in S08 würde das retten, existiert aber nicht.

### Sind die 12 noch zu gleichförmig? Ja, weniger als in R1, aber sichtbar.
- **Länge:** Alle 55–73 Wörter (19–29 s), alle 4–5 Szenen. Kein Short mit 3 oder 6 Szenen, keiner über 30 s. Die in R1 geforderte Spreizung (20–40 s, 3–6 Szenen) fehlt.
- **Loops:** Alle 4 enden mit derselben Mechanik: statische `title`-Karte + Note als Frage.
- **S08 und S10** sind weiter derselbe Short: Serie kaufkraft, Bauform B, Kicker „SCHÄTZ MAL“, VPI-Dreisatz, Steps-Karte, identische CTA „Was hast du geschätzt?“.
- **„Von X bleiben (dir) Y“** steht weiter in S01 (Hook) und S06 (s01).
- **CTA-Schablone** „Nur die Zahl“ fünfmal (siehe oben).
- **Fix:** S10 als Bauform A bauen (Umschlag/Preisschild ab Frame 0, kein Schätzen). S08 behält B. Ein Short bekommt 6 Szenen und 35–40 s (Kandidat S06 mit Lohnzettel-Vergleich), einer 3 Szenen unter 20 s (Kandidat S11 nach Fix). CTAs: höchstens 2× „Nur die Zahl“.

## 4. Schwächen und Fixes je Short

### S01 · Brutto → Netto (Min 5)
- **Originalität 5 / Hook 7:** Der Hook ist wieder die „Von X bleiben Y“-Schablone. Der R1-Twist (nur ein Drittel der Abzüge ist Steuer) steckt erst in s02.
  - Hook neu: „3.000 brutto: Nur 293 € davon sind Steuer.“ (7 W.)
  - s01 neu: „Von 3.000 Euro brutto sind nur 293 Euro Lohnsteuer. Trotzdem kommen nur 2.054 an.“
- **Klarheit 6:** Fünf Beträge in zwei Sätzen, davon vier in einem (gegen G7, max. 2 Zahlen pro Satz).
  - s01-Rest neu: „Den Rest holen sich Rente und Krankenkasse, zusammen 542 Euro. Pflege und Arbeitslosenversicherung noch mal 111.“
  - Die Einzelwerte bleiben auf dem Bon. Gerechnet: 279 + 262,50 = 541,50 ≈ 542; 72 + 39 = 111.
- **Plattform 7:** Die CTA fragt nach einem Prozentwert, nennt aber den Vergleichswert nicht. Die gleiche Formel wie in S05 („Nur die Zahl, in die Kommentare“).
  - s04 neu: „Hier kommen 68 Prozent an. Und bei dir?“ (2.054,42 ÷ 3.000 = 68,48 %)

### S02 · Mythos-Akte #1 (Min 6)
- **Fakten 8 / Klarheit:** „Knapp wird es nur, wenn …“ verharmlost. Fällt Wohngeld oder BAföG weg, kann das Netto-Plus komplett verschwinden oder negativ werden.
  - s04 neu: „Weniger wird es nur, wenn dadurch Wohngeld oder BAföG sinken. Am Lohn selbst verlierst du nie.“ (Geprüft: Netto steigt bei 2.001–8.000 € in jedem 1-€-Schritt.)
- **Originalität 6:** Das ist der Standard-Progressions-Erklärer. Der R1-Vorschlag mit dem Steuerklassen-Irrtum fehlt noch.
  - s03 ergänzen: „Und nein, in eine höhere Steuerklasse rutschst du dadurch nicht. Die hängt am Familienstand.“
- **Illusory Truth:** Die Stimme spricht den Mythos als Aussage mit Punkt.
  - s01 neu: „Mehr Brutto, weniger Netto? Falsch. Zumindest beim Lohn.“

### S03 · Mindestlohn real (Min 7)
- **Zielgruppe 7:** Der Sprechtext enthält kein einziges „du“.
  - s03-Ende neu: „Gegen 12,82 bleibt dir real ein Plus von 17 Prozent.“
- **Fakten 8:** Der Hook „Mindestlohn plus 51 Prozent“ wird im Dez. 2026 ohne Jahr für aktuell gehalten (heute 13,90 € = +63,5 %).
  - s01 neu: „Mindestlohn bis 2025: plus 51 Prozent. Real bleibt davon ein Drittel.“ Der Loop bleibt intakt: „Die lautet nämlich: Mindestlohn bis 2025 …“
- **Plattform 7:** 19,2 s bei 175 W/Min, unter dem Minimum.
  - s02 ergänzen: „… um 29 Prozent gestiegen. Fast ein Drittel mehr für denselben Einkauf.“ (+7 W.)

### S04 · Start 25 vs. 35 (Min 5)
- **Originalität 5:** Das „Anna vs. Ben“-Motiv ist geblieben. Die Aufholrate (89,80 €) ist der eigene Winkel und gehört nach vorn.
  - Hook neu: „Start mit 35? Dann 90 statt 50 €.“ (7 W.)
  - Oder den aktuellen Hook behalten und s01 auf ≤ 8 W. kürzen: „6.000 weniger eingezahlt. 36.777 Euro weniger.“
- **Zielgruppe 7 / Plattform 7:** Kein „du“ im Sprechtext, 18,9 s bei 175 W/Min.
  - s03 neu: „Startest du erst mit 35, brauchst du fast 90 Euro im Monat statt 50 – für dasselbe Ergebnis.“
- **Risiko 8 / Konsistenz G9:** Inflation wird nur im Bild genannt, nicht gesprochen.
  - s02 ergänzen: „… keine Garantie, ohne Inflation gerechnet.“
  - Den Reserve-Hook „Spätstarter müssen fast doppelt so viel sparen“ streichen („sparen“ bei 5 %).
  - Loop-Naht: s04 und s01 testweise in einem TTS-Durchgang erzeugen, damit „Der Spätstarter hat“ nicht abfällt.

### S05 · Azubi-Netto (Min 7)
- **Originalität 7:** „Steuerfrei bis 12.348“ ist Lehrbuch. Nützlicher und neu: die Brutto-Schwelle.
  - s02 neu: „Lohnsteuer zahlst du in Klasse eins erst ab rund 1.430 Euro brutto im Monat.“ (Gerechnet: erste Lohnsteuer bei 1.427 €, 0,16 €.)
- **Marke 8 / Konsistenz:** Das Bild zeigt das zvE 9.181,80 €, die eigene Methode rundet die Vorsorgepauschale auf (zvE 9.181 €).
  - Bild auf „9.181 €“ setzen.
  - CTA nicht wortgleich mit S01: „Welches Ausbildungsjahr, welche Branche? Wir rechnen dein Netto nach.“
- **Fakten:** Es fehlt ein Satz zu Nebenjob/Steuerklasse VI.
  - Nur im Bild: „gilt in Klasse I, nicht für Zweitjob“.

### S06 · Mythos-Akte #2 (Min 6)
- **Fakten 7 / Marke 7:** Der „wahre Teil“ (22 % vs. Ø 9,8 %) ist reine Progression, also genau das, was S02 als harmlos erklärt. Damit widersprechen sich zwei Akten.
  - s03 neu: „Wahr ist: Von jedem Extra-Euro behält die Lohnsteuer hier 22 Cent. Vom normalen Gehalt im Schnitt knapp 10.“
  - s04 neu: „Falsch ist: Es gibt keinen Sondertarif. 1.500 Euro mehr Gehalt im Jahr würden genauso besteuert.“ (Gerechnet: LSt-Differenz identisch, 330 €.)
- **Plattform 6:** Weihnachtsgeld kam meist mit dem Novemberlohn, am 09.12. ist der Anlass halb vorbei. Mit 29 s ist es auch der längste und textlastigste Short.
  - Sofort posten oder auf Nov. 2027 schieben.
  - s02 kürzen auf: „Lohnsteuer 330, Sozialabgaben 326. Bei 3.000 im Monat, Klasse eins.“
- **Zielgruppe 7:** Viele 18–30-Jährige bekommen kein Weihnachtsgeld.
  - CTA neu: „Weihnachtsgeld, Bonus oder gar nichts? Schreib die Zahl, die ankam.“

### S07 · Zinsen Jahr 31–40 (Min 6)
- **Marke 6 / Fakten 7:** Die Schlussmoral „Darum zählt beim Zinseszins vor allem das Ende“ ist falsch herum. Die letzten 10 Jahre bringen viel, *weil* 30 Jahre vorher liefen. Das widerspricht S04 („Zeit schlägt Betrag“) und lädt zum Spätstart ein.
  - s04 neu (Loop bleibt grammatisch): „Darum zählt beim Zinseszins vor allem, wie lange du dabeibleibst:“ → „Zehn Jahre bringen hier mehr Zinsen als die dreißig davor.“
  - Titelkarte neu: „Das Ende lebt vom Anfang.“
- **Zielgruppe 7:** Kein „du“ gesprochen. Der Hook ist 10 W. statt 7 und weicht vom Hook-Feld ab („hier“, „die dreißig davor“).
  - s01 neu: „Letzte 10 Jahre: mehr Zinsen als 30 davor.“ (8 W., eindeutig welche 10)
- **Klarheit 7:** Der Kaufkraftsatz in s03 ist ein zweites Thema in 25 s.
  - Entweder streichen (spart 15 W.)
  - oder kurz: „In heutiger Kaufkraft, bei 2 Prozent Inflation: rund 67.000.“

### S08 · 1.000 € von 2020 (Min 5)
- **Plattform 6:** Bauform B gibt es nur auf dem Papier. s01 ist eine statische Titelkarte ohne Zähler und Pause, und das Video ist 19,5 s lang bei 175 W/Min.
  - Im Renderer einen Countdown (1,5 s, Ziffern rollen 1.000 → ?) als `pause`-Feld der Szene einbauen.
  - s01 neu: „Schätz mal: Was waren 1.000 Euro von 2020 Ende 2025 noch wert?“ (oder kurz: „1.000 Euro von 2020: Was sind sie wert?“, 8 W.)
- **Fakten 7:** „heute noch wert“ (s01), dann „Stand 2025“ (s02): Das widerspricht sich im Dez. 2026. Mit 2026er-Preisen läge der Wert unter 820 €.
  - s02 neu: „820 Euro. Gerechnet bis 2025, dem letzten vollen Jahr.“
- **Originalität 5:** Der Short ist mechanisch derselbe wie S10 (siehe Abschnitt 3).
  - Personalisieren mit Hook: „Dein Abi-Geld von 2020: 180 € weniger wert.“ (1.000 − 820,34 = 179,66 ≈ 180)
  - S10 auf Bauform A umbauen.

### S09 · Mythos-Akte #3 (Min 5)
- **Fakten 5 (Fehler):** „Immer noch mehr, als du eingezahlt hast“ vergleicht reale 16.786 € mit nominalen 12.000 €. Sauber gerechnet: Die Einzahlungen sind in heutiger Kaufkraft 8.281,60 € wert, das 5-%-Modell also rund das Doppelte. Und im eigenen 2-%-Beispiel bei 2 % Inflation bleibt **real exakt null** übrig (8.281,60 = 8.281,60). Das Urteil FALSCH hält also nur mit Schwankungsrisiko.
  - Urteil auf **JEIN** ändern (Renderer kann das).
  - s03 neu: „Ehrlich: Bei 2 Prozent Zins und 2 Prozent Inflation bleibt real genau nichts übrig. Bei 5 Prozent hast du in heutiger Kaufkraft rund doppelt so viel wie eingezahlt – mit Schwankungen.“
- **Risiko 6:** Bild und Ton nennen in Sekunde 1–3 „37.063,11 €“ bzw. „über 37.000 Euro“, bevor die 5-%-Annahme fällt. Das wirkt wie ein Renditeversprechen.
  - s01 neu: „‚25 Euro im Monat bringen nichts?‘ Jein. Kommt auf den Zins an.“
  - Bild-Fakt: „2 % oder 5 %? 18.286 € oder 37.063 € (Modell)“.
- **Marke 6 (G9):** „Sparen“ steht in Mythos, Stempeltext und CTA, obwohl 5 % angenommen sind.
  - Mythos neu: „Mit 25 € im Monat lohnt sich Anlegen nicht.“
  - CTA neu: „Wie viel legst du im Monat zur Seite? Nur die Zahl.“ (oder offene Frage ohne „Sparen“)

### S10 · Oma 50 € (Min 6)
- **Klarheit 6:** Zwei Rechenrichtungen (64,50 und knapp 39) plus gesprochene Formel in 24 s. R1 hatte nur eine Richtung verlangt.
  - s03 streichen. Die Formel nur im Bild.
  - s04 neu: „Zeig das Oma lieber nicht. Oder doch?“
- **Fakten 7:** „seit 2015 um 29 Prozent“ und „heute“ meinen 2025. Im Dez. 2026 ist der wahre Wert höher, grob 66 € bei ~2,2 % Inflation 2026 [PRÜFEN].
  - s02 neu: „64,50 Euro, gerechnet bis 2025. Die Preise sind von 2015 bis 2025 um 29 Prozent gestiegen.“
- **Plattform 6 / Originalität 6:** Statische Titelkarte, Zwilling von S08.
  - Als Bauform A bauen: Ein Umschlag mit 50-€-Schein öffnet sich ab Frame 0, das Preisschild wird überklebt.
  - Posten bis 20.12.
  - „Frohe Feiertage“ aus dem Ton ins Overlay verschieben, damit der Short nach Weihnachten nicht veraltet klingt.

### S11 · 72er-Regel (Min 5)
- **Fakten 5 (Fehler):**
  - „72 geteilt durch 2,6 ergibt rund 27“ ist falsch (27,69 ≈ 28). Exakt sind es 27,0 Jahre, das Bild zeigt es richtig, der Ton nicht.
  - „35 Jahre … ungefähr die Zeit bis zu deiner Rente“ stimmt für 18–30-Jährige nicht (bis 67 sind es 37–49 Jahre).
  - s02 neu: „Die 72er-Regel: 72 durch 2,6 ergibt knapp 28. Exakt sind es 27 Jahre, bis dein Geld nur noch halb so viel kauft.“
  - s03 neu: „Selbst beim EZB-Ziel von 2 Prozent sind es 35 Jahre. Mit 30 wärst du dann 65.“
- **Plattform 6 / Loop kaputt:** „Merk dir die 72. Denn auch“ → „2,6 Prozent Inflation klingen klein.“ ist grammatisch möglich, aber sinnlos.
  - Hook bleibt („2,6 Prozent Inflation klingen klein. Sind sie nicht.“).
  - s04 neu: „Merk dir die 72. Und denk dran:“ → Loop: „Und denk dran: 2,6 Prozent Inflation klingen klein. Sind sie nicht.“
  - Overlay-CTA statt Ja/Nein: „Bei 3 % Inflation: nach wie vielen Jahren halbiert? Nur die Zahl.“ (72 ÷ 3 = 24, exakt 23,45)
- **Marke 5:** Weiter in Serie „wachstum“/„Zinseszins-Uhr“, obwohl es um Kaufkraftverlust geht (R1-Punkt offen).
  - Serie auf „kaufkraft“ umstellen und mit Abstand zu S08/S10 posten, oder die Uhr sichtbar rückwärts laufen lassen.
  - Inflationsrate Nov. 2026 (2,6 %, vorläufig) am 10.12. gegen den Endwert prüfen.

### S12 · Minijob 2027 (Min 7)
- **Fakten 7 / Risiko 7:** „knapp 23 Euro“ gilt nur bei RV-Satz 18,6 % in 2027. Laut eigener Recherche nur „erwartet“ [PRÜFEN]. Bei 18,8 % wären es 24,05 €. Außerdem klingt „Außer, du lässt dich befreien“ wie ein Tipp, ohne den Preis zu nennen.
  - s01-Ende neu: „Außer, du lässt dich befreien. Dann fehlen dir aber diese Rentenmonate.“
- **Hook / Plattform 7:** Der gesprochene Hook hat 13 W.
  - s01 neu: „Ab Januar: 30 Euro mehr im Minijob. 633 statt 603.“
  - Verfallsdatum: Nur bis 31.12. posten, danach auf privat stellen oder „Seit Januar“ neu vertonen.
- **Klarheit 8:** In s02 und s03 steckt zweimal der Mindestlohn. Ok, aber „Midijob“ in der CTA wird nirgends erklärt.
  - CTA neu: „Minijob, Teilzeit oder Vollzeit? Schreib, was du hast.“

## 5. Nachrechen-Ergebnis

Methode: § 32a EStG 2026 (GFB 12.348), SV 2026 AN-Anteile (RV 9,3 · AV 1,3 · KV 7,3 + 1,45 · PV 1,8 + 0,6 kinderlos ab 23). Vorsorgepauschale = RV + KV (7,0 + 1,45) + PV + AV nur soweit KV+PV+AV ≤ 1.900 €, aufgerundet. AN-Pauschbetrag 1.230, SA-Pauschbetrag 36. Monats-LSt = Jahres-LSt ÷ 12 abgerundet. Sparplan mit konformem Monatszins, Einzahlung Monatsende. VPI 2020 = 100.

| Short | Zahl (Ton / Bild) | Nachgerechnet | Status |
|---|---|---|---|
| S01 | 279 / 262,50 („263“) / 72 / 39 / LSt 293,08 („293“) | 279,00 / 262,50 / 72,00 / 39,00 / 293,08 (VSP 7.254, AV-Teil 0, zvE 27.480, ESt 3.517) | OK |
| S01 | Netto 2.054,42 („2.054“), Abzüge 945,58 („946“), 31,5 %, „fast ein Drittel“, SV 69 % („gut zwei Drittel“) | 2.054,42 / 945,58 / 31,52 % / 69,01 % · Summe der gesprochenen Rundwerte 946 → 3.000 − 946 = 2.054 konsistent | OK |
| S02 | 2.054,42 / 2.110,75 / +56,33 („56“) / 43,67 % („44“) | 2.054,42 / 2.110,75 (LSt 315,00) / 56,33 / 43,67 % | OK |
| S02 | „Am Lohn selbst verlierst du nichts“ | Netto in 1-€-Schritten 2.001–8.000 € streng monoton | OK |
| S03 | +51 % (50,8) / +29 % (28,99) / 10,96 / +17 % (16,9) / „ein Drittel“ | 50,82 % / 28,99 % / 10,9646 / 16,92 % / 0,333 | OK (Hook-Zeitbezug s. o.) |
| S04 | 82.982,11 („rund 83.000“) / 46.205,54 („46.000“) / 36.776,57 („36.777“) / 25.200 / 19.200 / „6.000 weniger“ / 89,80 („fast 90“) | identisch; Chart-Stützstellen (beide Kurven) identisch | OK |
| S05 | 102,30 / 96,25 / 19,80 / 14,30 / Netto 867,35 („867“) / 232,65 / 21,1 % („21“) / LSt 0 | identisch; VSP 2.753 (AV voll, KV+PV+AV 1.524,60 < 1.900) | OK |
| S05 | zvE 9.181,80 („gut 9.000“) | 9.181 (VSP aufgerundet); 9.181,80 nur ohne Aufrundung | **Abweichung klein** (Bild) |
| S06 | LSt 330 / SV 326,25 („326“) / Netto 843,75 („rund 844“) / 56 % / 22,0 % / Ø 9,8 % („knapp 10“) | LSt 37.500 = 3.847, 36.000 = 3.517 → 330 / 326,25 / 843,75 / 56,25 % / 22,00 % / 9,77 % | OK |
| S07 | 148.252,46 / Zinsen J. 1–30 45.537,59 („rund 45.500“) / J. 31–40 54.714,87 („fast 55.000“) / 48.000 / Kaufkraft 67.142,12 („etwa 67.000“) | identisch; Chart identisch | OK |
| S08 | 820,34 („820“) / 969,93 / 907,44 / 856,90 / 838,22 / 6,9 % / 5,9 % / −18 % | identisch; 6,89 % / 5,90 % / 17,97 % | OK (Zeitbezug „heute“ s. o.) |
| S09 | 12.000 / 18.286,11 („gut 18.000“) / 37.063,11 („über/rund 37.000“) / 16.785,53 („knapp 16.800“) | identisch | Zahlen OK |
| S09 | „Immer noch mehr, als du eingezahlt hast“ | Einzahlungen in heutiger Kaufkraft: 8.281,60 €. 2-%-Fall real: 8.281,60 € = **real null Ertrag**. 5-%-Fall: Faktor 2,03 | **FEHLER (irreführend)** |
| S10 | 64,50 / 38,76 („knapp 39“) / 29 % | 64,497 / 38,761 / 28,99 % | OK (Zeitbezug „heute“ = 2025) |
| S11 | „72 durch 2,6 ergibt rund 27“ | 72 ÷ 2,6 = **27,69 ≈ 28**; exakt ln 2/ln 1,026 = 27,00 | **FEHLER** |
| S11 | Bild 27,7 / 27,0 · 72 ÷ 2 = 36 / exakt 35 · Kurve 97,47 … 50,01 (J. 27) … 35,82 | identisch | OK |
| S11 | „35 Jahre … ungefähr die Zeit bis zu deiner Rente“ | Zielgruppe 18–30: 37–49 Jahre bis 67 | **ungenau** |
| S12 | 633 / 603 / +30 / 632,67 / 22,79 („knapp 23“) / 610,21 / 121,33 („rund 121“) | 632,6667 → 633 · 602,3333 → 603 · 22,79 · 610,21 · 121,33 | OK unter RV 18,6 % · bei 18,8 %: 24,05 € → „knapp 23“ falsch [PRÜFEN] |

**Abweichungen gesamt:** 2 echte Fehler (S11-Rundung „rund 27“, S09-Real-/Nominalvergleich), 1 Ungenauigkeit (S11 „bis zur Rente“), 1 Bild-Kleinigkeit (S05 zvE 9.181,80 statt 9.181), 3 Zeitbezüge „heute“ = 2025 (S03-Hook, S08, S10), 1 ungesicherte Annahme (S12 RV-Satz 2027). Alle Steuer- und Sparplan-Kernzahlen stimmen auf den Cent.

## Anhang A: Skript-Ausgabe

```
== S01 3.000 € ==
{'rv': 279.0, 'av': 39.0, 'kv': 262.5, 'pv': 72.0, 'sv': 652.5, 'lst': 293.08, 'lst_jahr': 3517, 'zve': 27480, 'vsp': 7254, 'soli': 0, 'netto': 2054.42}
Abzüge 945.58 31.52 % SV-Anteil 69.01 % Summe gesprochener Rundwerte 946 -> 3000-946 = 2054
VSP-Teile {'rv': 3348.0, 'kv': 3042.0, 'pv': 864.0, 'av': 468.0, 'av_ans': 0.0}
== S02 3.000 -> 3.100 ==
{'rv': 288.3, 'av': 40.3, 'kv': 271.25, 'pv': 74.4, 'sv': 674.25, 'lst': 315.0, 'lst_jahr': 3780, 'zve': 28438, 'vsp': 7496, 'soli': 0, 'netto': 2110.75}
plus netto 56.33 Abgaben auf +100: 43.67 % Grenz-LSt-Satz Jahr 21.92 %
Netto monoton steigend 2.001-8.000 €: True
== S03 Mindestlohn ==
nominal 50.82 %, Preise 28.99 %, 8,50 in 2025-Preisen 10.9646, real 16.92 %, Anteil 0.333
Stand Dez. 2026: 13,90/8,50-1 = 63.53 %
== S04 ==
Start25 82982.11  Start35 46205.54  Diff 36776.57  Aufholrate 89.80  Einzahl. 25200/19200
Chart Start25 Abweichungen: []
Chart Start35 Abweichungen: []
== S05 Azubi 1.100, unter 23 ==
{'rv': 102.3, 'av': 14.3, 'kv': 96.25, 'pv': 19.8, 'sv': 232.65, 'lst': 0.0, 'lst_jahr': 0, 'zve': 9181, 'vsp': 2753, 'soli': 0, 'netto': 867.35}
VSP-Teile {'rv': 1227.6, 'kv': 1115.4, 'pv': 237.6, 'av': 171.6, 'av_ans': 171.6} KV+PV+AV 1524.6 zvE ungerundet 9181.8 Quote 21.15 % Abzüge 232.65
== S06 Weihnachtsgeld 1.500 bei 36.000 ==
LSt 36.000 3517 (zvE 27480, VSP 7254) / 37.500 3847 (zvE 28677, VSP 7557); LSt WG 330 = 22.00 %; SV 326.25; Netto 843.75 = 56.25 %; Ø-Satz Gehalt 9.77 %
Vergleich: Dez-Lohn 4.500 als laufender Lohn hochgerechnet: 650.16 vs. 3.000: 293.08
== S07 100 €/40 J. ==
5 %: 148252.46  Zinsen 100252.46  J1-30 45537.59  J31-40 54714.87  real 67142.12  2 %: 73144.43
Kaufkraft der Einzahlungen (2 % Inflation): 33126.41
Chart Abweichungen: []
== S08 1.000 € von 2020 ==
{2020: 1000.0, 2021: 969.93, 2022: 907.44, 2023: 856.9, 2024: 838.22, 2025: 820.34} {2021: '3.10 %', 2022: '6.89 %', 2023: '5.90 %', 2024: '2.23 %', 2025: '2.18 %'} Verlust 17.97 %
== S09 25 €/40 J. ==
5 %: 37063.11  2 %: 18286.11  5 % real: 16785.53  2 % real: 8281.60  Einzahlungen in Kaufkraft heute: 8281.60  Faktor real 5 %: 2.027
== S10 50 € von 2015 ==
64.5 38.76 28.99 %
== S11 72er-Regel ==
2.6 72/r = 27.69  exakt 27.0
2.0 72/r = 36.0  exakt 35.0
3.0 72/r = 24.0  exakt 23.45
Chart Abweichungen: []
Jahre bis 67 für Alter 18/25/30: [49, 42, 37]
== S12 Minijob / Mindestlohn ==
13.9 602.3333 603
14.6 632.6667 633
RV-Eigenanteil 3,6 %: 22.79 netto 610.21 | falls RV 2027 = 18,8 %: 24.05 | Vollzeit + 121.33
== Wortzahl / Dauer / Hook ==
S01: 66 W = 26.4 s @150 / 22.6 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 8 W: Von 3.000 Euro brutto bleiben dir 2.054 Euro.
S02: 66 W = 26.4 s @150 / 22.6 s @175 · Szenen 5 · Hook-Wörter 5 · erster Sprechsatz 5 W: „Mehr Brutto, weniger Netto.“ Falsch.
S03: 56 W = 22.4 s @150 / 19.2 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 4 W: Mindestlohn plus 51 Prozent.
S04: 55 W = 22.0 s @150 / 18.9 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 11 W: Nur 6.000 Euro weniger eingezahlt, aber am Ende 36.777 Euro weniger.
S05: 63 W = 25.2 s @150 / 21.6 s @175 · Szenen 4 · Hook-Wörter 5 · erster Sprechsatz 7 W: Azubi mit 1.100 Euro brutto: null Lohnsteuer.
S06: 73 W = 29.2 s @150 / 25.0 s @175 · Szenen 5 · Hook-Wörter 4 · erster Sprechsatz 4 W: Wird Weihnachtsgeld höher besteuert?
S07: 63 W = 25.2 s @150 / 21.6 s @175 · Szenen 4 · Hook-Wörter 7 · erster Sprechsatz 10 W: Zehn Jahre bringen hier mehr Zinsen als die dreißig davor.
S08: 57 W = 22.8 s @150 / 19.5 s @175 · Szenen 5 · Hook-Wörter 7 · erster Sprechsatz 11 W: Schätz mal: Was sind 1.000 Euro von 2020 heute noch wert?
S09: 70 W = 28.0 s @150 / 24.0 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 9 W: „Mit 25 Euro im Monat bringt Sparen nichts.“ Falsch.
S10: 71 W = 28.4 s @150 / 24.3 s @175 · Szenen 5 · Hook-Wörter 7 · erster Sprechsatz 8 W: Oma schenkt seit 2015 jedes Jahr 50 Euro.
S11: 57 W = 22.8 s @150 / 19.5 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 5 W: 2,6 Prozent Inflation klingen klein.
S12: 69 W = 27.6 s @150 / 23.7 s @175 · Szenen 4 · Hook-Wörter 6 · erster Sprechsatz 13 W: Ab Januar darfst du im Minijob 633 Euro verdienen, 30 mehr als bisher.
== Zusatz: ab welchem Monatsbrutto fällt Lohnsteuer an (Kl. I)? ==
unter 23 1427 0.16
PV-Zuschlag 1427 0.16
```

## Anhang B: Prüfskript (nachrechnen_r2.py)

Aufruf: `python3 -I nachrechnen_r2.py <Repo-Wurzel>` · liest nur die Episoden-JSON (Text, Chart-Punkte), rechnet alles selbst.

```python
"""Nachrechnung Shorts S01-S12, Kritik Runde 2 (Stand 09.12.2026).
Eigene Implementierung. Importiert NICHT scripts/calc/finanz.py und liest NICHT zahlen.json.
Liest nur die Episoden-JSON (Sprechtext/Visuals) fuer Wortzahl und Abgleich."""
import json, math, re, sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
def cent(x): return float(Decimal(repr(x)).quantize(Decimal("0.01"), ROUND_HALF_UP))
def cent_down(x): return float(Decimal(repr(x)).quantize(Decimal("0.01"), ROUND_FLOOR))

# --- § 32a EStG, Tarif 2026 ---
def est(zve):
    x = math.floor(zve)
    if x <= 12348: return 0
    if x <= 17799:
        y = (x - 12348) / 1e4; return math.floor((914.51 * y + 1400) * y)
    if x <= 69878:
        z = (x - 17799) / 1e4; return math.floor((173.10 * z + 2397) * z + 1034.87)
    if x <= 277825: return math.floor(0.42 * x - 11135.63)
    return math.floor(0.45 * x - 19470.38)

# --- SV 2026, AN-Anteile (Monat) ---
def sv(b, zuschlag):
    rv = cent(b * .186 / 2); av = cent(b * .026 / 2)
    kv = cent(b * (.146 + .029) / 2); pv = cent(b * (.036 / 2 + (.006 if zuschlag else 0)))
    return rv, av, kv, pv

# --- Vorsorgepauschale: RV + KV(14,0/2 + Zusatz/2) + PV + AV nur soweit KV+PV+AV <= 1.900 ---
def vsp(j, zuschlag):
    rv = j * .093; kv = j * (.07 + .0145); pv = j * (.018 + (.006 if zuschlag else 0)); av = j * .013
    av_ans = max(0.0, min(av, 1900 - kv - pv))
    return math.ceil(round(rv + kv + pv + av_ans, 6)), dict(rv=rv, kv=kv, pv=pv, av=av, av_ans=av_ans)

def lst_jahr(j, zuschlag=True):
    v, _ = vsp(j, zuschlag); zve = j - 1230 - 36 - v
    return est(max(0, zve)), zve, v

def monat(b, zuschlag=True):
    rv, av, kv, pv = sv(b, zuschlag); s = cent(rv + av + kv + pv)
    lj, zve, v = lst_jahr(12 * b, zuschlag); l = cent_down(lj / 12)
    soli = 0 if lj <= 20350 else None
    return dict(rv=rv, av=av, kv=kv, pv=pv, sv=s, lst=l, lst_jahr=lj, zve=zve, vsp=v, soli=soli, netto=cent(b - s - l))

def fv(rate, p, n):
    i = (1 + p) ** (1 / 12) - 1
    return rate * ((1 + i) ** n - 1) / i

def pv_ann(rate, p, n):          # Barwert der Einzahlungen (Kaufkraft der Einzahlungen)
    i = (1 + p) ** (1 / 12) - 1
    return rate * (1 - (1 + i) ** -n) / i

VPI = {2015: 94.5, 2020: 100.0, 2021: 103.1, 2022: 110.2, 2023: 116.7, 2024: 119.3, 2025: 121.9}
out = []
def p(*a): print(*a); out.append(" ".join(str(x) for x in a))

p("== S01 3.000 € ==")
m = monat(3000); p(m); ab = cent(3000 - m["netto"])
p("Abzüge", ab, f"{ab/3000*100:.2f} %", "SV-Anteil", f"{m['sv']/ab*100:.2f} %",
  "Summe gesprochener Rundwerte", 279 + 263 + 72 + 39 + 293, "-> 3000-946 =", 3000 - 946)
_, d = vsp(36000, True); p("VSP-Teile", {k: round(v, 2) for k, v in d.items()})

p("== S02 3.000 -> 3.100 ==")
m2 = monat(3100); p(m2); plus = cent(m2["netto"] - m["netto"])
p("plus netto", plus, "Abgaben auf +100:", f"{100 - plus:.2f} %",
  "Grenz-LSt-Satz Jahr", f"{(m2['lst_jahr'] - m['lst_jahr']) / 1200 * 100:.2f} %")
# Sprunggrenzen-Check: Netto monoton in 1-€-Schritten 604..8000?
prev = None; mono = True
for b in range(2001, 8001):
    n = monat(b)["netto"]
    if prev is not None and n < prev: mono = False; p("NICHT monoton bei", b)
    prev = n
p("Netto monoton steigend 2.001-8.000 €:", mono)

p("== S03 Mindestlohn ==")
nom = 12.82 / 8.50 - 1; pr = VPI[2025] / VPI[2015] - 1; umg = 8.50 * VPI[2025] / VPI[2015]; real = 12.82 / umg - 1
p(f"nominal {nom*100:.2f} %, Preise {pr*100:.2f} %, 8,50 in 2025-Preisen {umg:.4f}, real {real*100:.2f} %, Anteil {real/nom:.3f}")
p(f"Stand Dez. 2026: 13,90/8,50-1 = {(13.90/8.5-1)*100:.2f} %")

p("== S04 ==")
a = fv(50, .05, 504); b = fv(50, .05, 384)
p(f"Start25 {a:.2f}  Start35 {b:.2f}  Diff {a-b:.2f}  Aufholrate {50*a/b:.2f}  Einzahl. {50*504}/{50*384}")
js = json.load(open(f"{ROOT}/scripts/episodes/S04.json"))
pts = js["scenes"][0]["visual"]["series"][1]["points"]
p("Chart Start25 Abweichungen:", [(x, y, round(fv(50, .05, 12*(x-25)))) for x, y in pts if y != round(fv(50, .05, 12*(x-25)))])
pts35 = js["scenes"][0]["visual"]["series"][0]["points"]
p("Chart Start35 Abweichungen:", [(x, y) for x, y in pts35 if y != round(fv(50, .05, 12*(x-35)))])

p("== S05 Azubi 1.100, unter 23 ==")
m5 = monat(1100, zuschlag=False); p(m5); _, d5 = vsp(13200, False)
p("VSP-Teile", {k: round(v, 2) for k, v in d5.items()}, "KV+PV+AV", round(d5['kv']+d5['pv']+d5['av'], 2),
  "zvE ungerundet", 13200 - 1266 - sum(d5[k] for k in ('rv','kv','pv','av_ans')),
  "Quote", f"{(1100-m5['netto'])/1100*100:.2f} %", "Abzüge", cent(1100 - m5['netto']))

p("== S06 Weihnachtsgeld 1.500 bei 36.000 ==")
l0, z0, v0 = lst_jahr(36000); l1, z1, v1 = lst_jahr(37500); lw = l1 - l0
s6 = cent(1500 * (.093 + .013 + .0875 + .024)); n6 = cent(1500 - lw - s6)
p(f"LSt 36.000 {l0} (zvE {z0}, VSP {v0}) / 37.500 {l1} (zvE {z1}, VSP {v1}); LSt WG {lw} = {lw/15:.2f} %; "
  f"SV {s6}; Netto {n6} = {n6/15:.2f} %; Ø-Satz Gehalt {l0/360:.2f} %")
p("Vergleich: Dez-Lohn 4.500 als laufender Lohn hochgerechnet:", monat(4500)["lst"], "vs. 3.000:", m["lst"])

p("== S07 100 €/40 J. ==")
f5 = fv(100, .05, 480); f2 = fv(100, .02, 480); w30 = fv(100, .05, 360)
p(f"5 %: {f5:.2f}  Zinsen {f5-48000:.2f}  J1-30 {w30-36000:.2f}  J31-40 {f5-w30-12000:.2f}  real {f5/1.02**40:.2f}  2 %: {f2:.2f}")
p(f"Kaufkraft der Einzahlungen (2 % Inflation): {pv_ann(100, .02, 480):.2f}")
js = json.load(open(f"{ROOT}/scripts/episodes/S07.json"))
pts = js["scenes"][0]["visual"]["series"][1]["points"]
p("Chart Abweichungen:", [(x, y) for x, y in pts if y != round(fv(100, .05, 12*x))])

p("== S08 1.000 € von 2020 ==")
p({y: cent(1000 * 100 / VPI[y]) for y in range(2020, 2026)},
  {y: f"{(VPI[y]/VPI[y-1]-1)*100:.2f} %" for y in range(2021, 2026)}, "Verlust", f"{(1-100/121.9)*100:.2f} %")

p("== S09 25 €/40 J. ==")
g5 = fv(25, .05, 480); g2 = fv(25, .02, 480)
p(f"5 %: {g5:.2f}  2 %: {g2:.2f}  5 % real: {g5/1.02**40:.2f}  2 % real: {g2/1.02**40:.2f}  "
  f"Einzahlungen in Kaufkraft heute: {pv_ann(25, .02, 480):.2f}  Faktor real 5 %: {g5/1.02**40/pv_ann(25,.02,480):.3f}")

p("== S10 50 € von 2015 ==")
p(cent(50 * VPI[2025] / VPI[2015]), cent(50 * VPI[2015] / VPI[2025]), f"{(VPI[2025]/VPI[2015]-1)*100:.2f} %")

p("== S11 72er-Regel ==")
for r in (2.6, 2.0, 3.0):
    p(r, "72/r =", round(72 / r, 2), " exakt", round(math.log(2) / math.log(1 + r / 100), 2))
js = json.load(open(f"{ROOT}/scripts/episodes/S11.json"))
pts = js["scenes"][0]["visual"]["series"][0]["points"]
p("Chart Abweichungen:", [(x, y) for x, y in pts if abs(y - round(100 / 1.026 ** x, 2)) > 0.005])
p("Jahre bis 67 für Alter 18/25/30:", [67 - a for a in (18, 25, 30)])

p("== S12 Minijob / Mindestlohn ==")
for ml in (13.90, 14.60): p(ml, round(ml * 130 / 3, 4), math.ceil(round(ml * 130 / 3, 6)))
p("RV-Eigenanteil 3,6 %:", cent(633 * .036), "netto", cent(633 - cent(633 * .036)),
  "| falls RV 2027 = 18,8 %:", cent(633 * .038), "| Vollzeit +", cent(0.70 * 40 * 52 / 12))

p("== Wortzahl / Dauer / Hook ==")
for i in range(1, 13):
    e = json.load(open(f"{ROOT}/scripts/episodes/S{i:02d}.json"))
    txt = " ".join(s["text"] for s in e["scenes"])
    w = len([t for t in re.split(r"\s+", txt) if re.search(r"\w", t)])
    first = re.split(r"(?<=[.?!])\s+", e["scenes"][0]["text"])[0]
    hw = len([t for t in e["hook"].split() if re.search(r"\w", t)])
    fw = len([t for t in first.split() if re.search(r"\w", t)])
    p(f"S{i:02d}: {w} W = {w/150*60:.1f} s @150 / {w/175*60:.1f} s @175 · Szenen {len(e['scenes'])} · "
      f"Hook-Wörter {hw} · erster Sprechsatz {fw} W: {first}")

p("== Zusatz: ab welchem Monatsbrutto fällt Lohnsteuer an (Kl. I)? ==")
for z in (False, True):
    b = next(b for b in range(1000, 3000) if monat(b, z)["lst"] > 0)
    p("PV-Zuschlag" if z else "unter 23", b, monat(b, z)["lst"])
```
