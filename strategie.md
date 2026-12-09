# Strategie – Finanz-Channel „NACHGERECHNET“

> Keine Anlageberatung, keine Rechtsberatung. Detail-Recherche: `docs/recherche-markt.md`, `docs/recherche-werte.md`, `docs/recherche-compliance.md`.

---

## Phase 1 – Winkel & Markt

### Marktlage DACH (Kurzfassung)
- **Anlage-Content ist übersättigt**: ETF-Sparplan, Broker, Aktien, Krypto. Die großen Kanäle zeigen ihr Gesicht (Finanzfluss ca. 1,7 Mio. YouTube-Abos, Finanztip ca. 593.000). Dazu kommt mehr Regulierung: ESMA/BaFin-Factsheet für Finfluencer (01/2026), BaFin-Hinweise (08/2026). Quellen in `docs/recherche-markt.md`.
- **Lücken (Hinweise, kein harter Beweis)**: Rund um Brutto-Netto gibt es viel Nachfrage. Die oft genannten 1,5–1,8 Mio. pro Monat sind aber geschätzter Traffic EINER Rechner-Domain, kein Keyword-Volumen [PRÜFEN: Keyword Planner]. Wer „Rechner“ sucht, will meist ein Tool. Erklärvideos sind dort trotzdem kaum zu finden [PRÜFEN: eigene YouTube-Suche]. Kaufkraft mit Destatis-Zahlen und Steuern für Berufseinsteiger: ebenfalls kaum Videos (Hinweis). Die Mythen-Videos der Verbraucherzentrale NRW („Faktencheck Finanzen“) verlieren am 31.12.2026 ihre Förderung.
- **Monetarisierung**: Shorts bringen in Deutschland nur Cent-Beträge pro 1.000 Aufrufe. Geld kommt realistisch aus Langvideos und später aus Affiliate-Links. Dass Finanz-Werbepreise höher liegen, ist eine Schätzung aus Anbieter-Blogs mit überwiegend US-Daten [PRÜFEN].

### YouTube-Regeln ab 01.02.2027 (Plan-Grundlage)
Für neue Kanäle: 1.000 Abos plus **8.000 Wiedergabestunden in 365 Tagen** oder **20 Mio. Shorts-Aufrufe in 90 Tagen**. Anteil an der Shorts-Werbung erst ab **10 Mio. Shorts-Aufrufen in 90 Tagen**. Bestätigt im YouTube-Blog (blog.youtube, „YouTube Partner Program updates 2027“). Die Hilfeseite war hier nicht abrufbar [PRÜFEN: support.google.com/youtube/answer/72851].
→ **Folge:** Langvideos sind der Weg zur Monetarisierung. Shorts sollen Abonnenten bringen und Zuschauer zu den Langvideos schicken.

### Bewertung der Winkel (1–10, 10 = jeweils am besten; Risiko 10 = gering, Aufwand 10 = gering)
| Winkel | Nachfrage | Wettbewerb | Faceless/Code | Evergreen | Monet. | Risiko | Aufwand | Σ |
|---|---|---|---|---|---|---|---|---|
| Kaufkraft/Inflation in Zahlen | 6 | 8 | 10 | 9 | 5 | 9 | 8 | 55 |
| Brutto-Netto & Steuern | 8 | 6 | 10 | 6 | 7 | 8 | 6 | 51 |
| ETF/Zinseszins | 9 | 2 | 9 | 9 | 9 | 4 | 8 | 50 |
| „Nachgerechnet“: Mythen mit Zahlen prüfen | 7 | 8 | 9 | 7 | 6 | 7 | 5 | 49 |
| Berufseinsteiger/Azubis | 7 | 6 | 8 | 7 | 5 | 7 | 7 | 47 |
| Haushalt/Sparquote/Fixkosten | 6 | 5 | 7 | 8 | 5 | 9 | 7 | 47 |
| „Deutschland in Zahlen“ (Geld) | 5 | 7 | 10 | 6 | 4 | 9 | 6 | 47 |

Hinweis: In der Recherche ergibt eine **gewichtete** Summe (Nachfrage und Monetarisierung doppelt) eine andere Reihenfolge: Brutto-Netto 70, ETF 68, Nachgerechnet 62. Das spricht gegen eine reine Format-Wahl. Deshalb verbindet die Entscheidung unten das Format mit dem Brutto-Netto-Thema.

### Entscheidung: EIN Winkel
**Positionierung: „Wir rechnen nach, was dir über Geld erzählt wird.“** Format vor Thema.
Kern ist das Format **„Nachgerechnet“**: Behauptung → Annahme → Ergebnis → Quelle. Die Themen sind Säulen, die das Format trägt.
- **Säulen (Rangfolge):**
  1. Gehalt & Steuern: Brutto-Netto, Abzüge, Weihnachtsgeld, Minijob.
  2. Kaufkraft im Alltag der Zielgruppe: Mindestlohn, Warenkorb seit 2020, Inflation. Keine DM-Nostalgie.
  3. Zinseszins-Mathematik als Baustein: Zeit, Rate, Verdopplung. Keine Produkte, keine Strategien, keine Aufforderung „spar jetzt in X“.
  4. Mythen & Spar-Fehler: nur Behauptungen widerlegen, nie Personen.
- **Zielgruppe:** 18–30, Deutschland. Azubis, Studierende, erste Vollzeitstelle. Laut Postbank (10/2025) informieren sich 76 % der 18–34-Jährigen über Finanzthemen. Laut IU (2025) sagen 21 % der Gen Z, dass Social Media ihre Finanzentscheidungen beeinflusst, bei Gen X sind es 10 % [PRÜFEN: Originalstudie].
- **Warum:** Brutto-Netto liegt gewichtet vorn, Kaufkraft ungewichtet. Beide sind code-tauglich und tragen das Format. „Nachgerechnet“ grenzt den Kanal von Meinungs-Finfluencern ab. Mit dem Förderende des VZ-NRW-„Faktencheck Finanzen“ wird ein formatnaher Platz frei. Das Risiko ist mittel (Matrix 7), nicht null, und Rechenfehler wären fatal. Deshalb rechnet jede Folge im Code (`scripts/calc/finanz.py`), und vor jedem Upload läuft ein unabhängiger Nachrechen-Check.
- **Shorts vs. Langvideo:** Ein Short zeigt Behauptung, Ergebnis und höchstens EINE Rechenzeile. Der vollständige Rechenweg steht im angepinnten Kommentar und im Langvideo.
- **Bewusst NICHT:** Einzelaktien, Krypto, Broker-Vergleiche, Trading, Kursprognosen. Gründe: MAR Art. 20, KWG und harte Konkurrenz.
- **Später:** Österreich und Schweiz als eigene Reihe, weil dort anderes Steuerrecht gilt. Zum Start nur Deutschland, das steht auch im Profil.
- **Taktung:** 6 Shorts + 1 Langvideo pro Woche sind fest vorgegeben. Der Kritiker riet zu 3–4 Shorts. Das prüft die Entscheidungsregel nach 2 Wochen (Phase 3).

### 5 Referenzkanäle (Format analysieren, nichts kopieren)
| Kanal | Was wir lernen |
|---|---|
| Finanzfluss (DE, YouTube) | Sachlichkeit und Quellen schaffen Vertrauen. Klare Kapitel. Langvideo → Shorts-Ableger. |
| Finanztip (DE) | Saisonale Pflichtformate („Was ändert sich 2027“) als jährliche Traffic-Anker. |
| Simplicissimus (DE, faceless) | Ohne Gesicht geht Millionenreichweite, wenn Stimme und Look konsequent gleich bleiben. |
| Verbraucherzentrale NRW – „Faktencheck Finanzen“ (DE, TikTok/YouTube) | Formatnächstes Vorbild: kurze Mythen-Checks. Förderende 31.12.2026, danach ist die Lücke frei. |
| The Swedish Investor (SE, faceless) | Schlichte Visuals reichen, wenn Skript und Struktur stark sind. Lieber wenige Evergreens als Masse. |
Größen und Format-Details: `docs/recherche-markt.md` [PRÜFEN: selbst ansehen].

### Compliance-Checkliste [PRÜFEN] – keine Rechtsberatung
Vollständig mit Quellen: `docs/recherche-compliance.md`. Kurzfassung:
- [ ] **Keine Anlageempfehlung:** keine Einzeltitel, keine Kursziele, keine „Kauf jetzt“-Aussagen. Sonst greifen MAR Art. 20 (Offenlegungspflichten) und die BaFin. Der Satz „keine Anlageberatung“ allein schützt nicht (ESMA).
- [ ] **Modellrechnung kennzeichnen:** Rendite-Annahmen als Annahme zeigen („5 % p. a. angenommen“), nie als Erwartung oder Versprechen. Dazu immer den Hinweis „Vergangene Entwicklung ist keine Garantie“.
- [ ] **Affiliate:** Jeder Link mit „Werbung“/„Anzeige“ kennzeichnen (§ 5a Abs. 4 UWG). **Keine Broker- oder Depot-Affiliates**, bis die Erlaubnisfrage geklärt ist: Provision pro Depoteröffnung kann Anlagevermittlung nach KWG sein, ob die Tippgeber-Ausnahme greift, ist offen [PRÜFEN: Fachanwalt]. Unkritischere Kandidaten: Bücher, Haushaltsbuch-Apps, Steuersoftware [PRÜFEN].
- [ ] **TikTok:** Branded Content für Finanzprodukte und Investment ist verboten. Dort gibt es keine Werbung.
- [ ] **Quellenpflicht:** Jede Zahl mit Quelle (Destatis, BMF, DRV, Gesetzestext). Entwürfe (z. B. Steuerreform 2027) immer als „geplant“ kennzeichnen.
- [ ] **KI-Kennzeichnung:** KI-Stimme auf TikTok und Instagram kennzeichnen. Auf YouTube „veränderte/synthetische Inhalte“ im Zweifel aktivieren. AI Act Art. 50 (seit 02.08.2026): Skripte von einem Menschen prüfen lassen und das dokumentieren.
- [ ] **Impressum (§ 5 DDG)** spätestens ab Monetarisierung auf allen Profilen. Gewerbe und Steuern prüfen (Kleinunternehmergrenzen 25.000/100.000 €).
- [ ] **Nur Behauptungen widerlegen, nie Personen oder Kanäle namentlich „debunken“.** Grund: Abmahnrisiko.
- [ ] **Beispielrechnung statt Einzelfallberatung:** Immer „Beispiel: Steuerklasse I, kinderlos, ohne Kirchensteuer, Jahr X“ dazuschreiben. Keine individuelle Steuerberatung (Abgrenzung zum Steuerberatungsgesetz) [PRÜFEN].
- [ ] **Keine Handlungsaufforderung nach Sparrechnungen** („fang jetzt mit ETF X an“ ist tabu). Erlaubt ist nur eine Frage an die Zuschauer.
- [ ] **Edge-TTS:** Kommerzielle Nutzung ungeklärt (hohes Risiko). Für veröffentlichte Videos nur eine lizenzklare Stimme verwenden (Phase 5).
- [ ] **YouTube „Inauthentic content“:** Jede Folge braucht eigenen Mehrwert. Wechselnde Formate und Layouts, kein Fließband-Look.

---

## Phase 2 – Marke

### Name
**NACHGERECHNET** (Handle-Wunsch: `@nachgerechnet`, Ersatz: `@nachgerechnet.de`, `@nachgerechnet_de`, `@nachgerechnet.geld`)
- Warum: Das Wort ist das Versprechen („Zahlen statt Meinung“), auf Deutsch, merkbar und funktioniert als Verb im Outro („Nachgerechnet.“).
- Risiko: Das Wort ist generisch, Medien nutzen es als Rubrik. Eine Marke daran ist schwach schützbar, Konflikt aber unwahrscheinlich [PRÜFEN: DPMA-Register, EUIPO]. Kein Kanal dieses Namens per Websuche gefunden. Das ist kein Beweis, die Suche in den Apps ist nötig.

Alternativen:
| Name | Pro | Contra |
|---|---|---|
| Zahlenklar | positiv, kurz | weniger Verb-Kraft |
| Rechenweg | zeigt das Prinzip | klingt nach Schule |
| Netto-Klartext | Brutto-Netto-Bezug | engt thematisch ein |
(„Kassensturz“ verworfen: bekanntes SRF-Verbrauchermagazin → Konflikt.)

**Handle prüfen am iPhone (5 Min.):** 1) TikTok-App → Lupe → `nachgerechnet` → Reiter „Nutzer“. 2) Instagram → Lupe → Name eingeben → „Accounts“. 3) YouTube → Lupe → `@nachgerechnet` → „Kanäle“. 4) Safari → `register.dpma.de` → Marke „Nachgerechnet“ suchen. 5) Ist ein Handle vergeben: Ersatz aus der Liste oben nehmen, auf allen Plattformen GLEICH.

### Claim
**„Zahlen statt Meinung.“** (Unterzeile: „Geld-Fragen, nachgerechnet – mit Rechenweg.“)

### Bios
- **YouTube (Kanalbeschreibung):** „Geld-Fragen für Berufseinsteiger in Deutschland, nachgerechnet: Brutto-Netto, Steuern, Kaufkraft, Sparen. Jede Zahl mit Rechenweg und Quelle. Zahlen statt Meinung. Modellrechnungen, keine Anlageberatung. Stimme KI-generiert. Impressum: [LINK]“
- **TikTok (80 Zeichen):** „Geld-Fragen nachgerechnet 🧮 Zahlen statt Meinung · keine Anlageberatung“
- **Instagram (150 Zeichen):** „Brutto-Netto, Steuern, Kaufkraft – nachgerechnet. Mit Rechenweg & Quelle. Zahlen statt Meinung. Keine Anlageberatung · KI-Stimme · Impressum ↓“

### Farben (Barrierefreiheit: Text immer Schwarz auf Hell oder Weiß auf Dunkel)
| Rolle | Hex | Einsatz |
|---|---|---|
| Papier | #F5F2EA | Grundfläche „Karopapier“ |
| Kästchen | #C9D6E8 | Rasterlinien |
| Tinte | #121212 | Text, Achsen |
| Textmarker | #FFE14D | Untertitel-Hinterlegung, Ergebnisse, Akzent |
| Minus | #D7261E | Abzüge, Verluste, „FALSCH“ |
| Plus | #0B7A4B | Wachstum, „STIMMT“ |
| Nacht | #141414 | dunkle Serien |

### Schriften (alle SIL Open Font License, lokal eingebunden)
- **Archivo** (variabel, breit 108–120 %): Titel und große Zahlen
- **IBM Plex Mono:** Rechenweg, Kassenbon, Achsen
- **Caveat:** handschriftliche Randnotizen („Lehrer-Rotstift“), sparsam

### Bildstil
„Rechenheft trifft Kassenbon“: Karopapier, Textmarker, Rotstift-Notizen, Stempel. Flache Flächen, keine Fotos, keine Personen, keine Logos. Jede Zahl wird im Bild animiert (zählt hoch, Balken wachsen). Bewegung nur, wo sie eine Zahl erklärt.

### Sprecher-Charakter
**„Der Nachrechner“:** ruhig, trocken, leicht ironisch, nie Hype. Er duzt, spricht kurze Sätze und nennt Annahmen offen („Annahme: 5 Prozent im Jahr – kann auch weniger sein“). Kein „Leute“, kein „krass“, keine Versprechen. Er sagt Unsicheres auch so („geplant, noch nicht beschlossen“). Tempo ca. 150 Wörter/Min. in Shorts, ca. 140 in Langvideos.

### Profilbild & Banner (Umsetzung in Phase 7)
- **Profilbild:** gelbes Textmarker-Quadrat, darauf in Archivo Black ein großes „=“ mit Rotstift-Haken. Lesbar bis 48 px und rund beschnitten.
- **Banner (2560×1440, Safe Area 1546×423):** Karopapier, links „NACHGERECHNET“ in Tinte, darunter „Zahlen statt Meinung.“ mit Textmarker, rechts eine Zinseszins-Kurve als Rotstift-Skizze.

### Intro / Outro
- **Shorts:** kein Intro. Sekunde 0 ist der Hook, die Marke steht klein in der Kopfzeile. Outro: Frage-Karte plus „Rechenweg im angepinnten Kommentar“, 2–3 s.
- **Langvideo:** Cold Open (Hook, max. 30 s), dann ein 2-s-Stempel „NACHGERECHNET“ (Stempel-Animation, ohne Musik). Outro: Zusammenfassung, Quellenkarte, Endscreen-Fläche (20 s) mit Platzhalter für „Nächstes Video“ und Abo-Button.

### 4 feste Serienformate (eigener Look UND eigenes Layout)
| Serie | Fläche | Layout | Hauptgrafik | Themen |
|---|---|---|---|---|
| **1 · Zinseszins-Uhr** | Karopapier hell | Kurve über die volle Breite, Ergebnis-Zähler gekoppelt an die Linie | Linie „eingezahlt vs. Modellwert“, Annahme immer im Bild | Zeit, Rate, Verdopplung |
| **2 · Gehalts-Bon** | dunkler Tisch | schmaler Kassenbon hochkant in der Mitte, leicht schräg | Wasserfall auf dem Bon, Netto wird aus den Zeilen berechnet | Brutto-Netto, Abzüge, Steuern |
| **3 · Damals vs. Heute** | Textmarker-Gelb | zwei Preisschilder mit Loch und Faden, Untertitel schwarz mit gelber Schrift | Vorher/Nachher-Schilder, Balken | Kaufkraft, Inflation, Mindestlohn |
| **4 · Mythos-Akte** | Akten-Rot (#9E1B16) | beige Aktenmappe mit Reiter, Stempel quer | Mythos-Zitat → Stempel FALSCH/STIMMT/JEIN → Fakt | Spar-Fehler, virale Behauptungen |

**Gemeinsame Markenzeichen:**
- Kopfzeile „NACHGERECHNET“
- in jeder Folge mindestens eine **Rotstift-Randnotiz** (Caveat), z. B. die Annahme
- Textmarker-Untertitel mit unruhiger Kante
- **„=“-Stempel** als Schluss-Marke im Outro, derselbe wie im Profilbild

**Varianz-Regeln gegen Massenware (YouTube „inauthentic content“):**
1. Zwei aufeinanderfolgende Shorts haben nie dieselbe Serie.
2. Kein Short hat dieselbe Szenenfolge wie der vorige.
3. Jede Folge hat eine eigene Hauptgrafik mit eigener Rechnung, kein reines Austauschen von Zahlen.
4. Hooks rotieren zwischen 4 Hook-Typen: Zahl, Behauptung, Frage, Vergleich.

**Qualitätsregeln fürs Bild:**
- Text in Shorts mindestens 40 px.
- Inhalt vertikal zentriert zwischen y 300 und y 1500.
- Fortschrittsbalken unterhalb y 300.
- Y-Achsen mit runden Werten.
- Untertitel nach Sinnabschnitten trennen, maximal 2 Zeilen.
- Ergebnis-Zahlen erscheinen als Endwert, sobald die Animation fertig ist. Ein angehaltenes Bild zeigt nie eine falsche Endzahl als Ergebnis.
- **Pflicht-Check vor dem Rendern:** Summen im Code prüfen (`assert`), also Brutto − Abzüge = Netto.

**KI-Kennzeichnung:** standardmäßig auf allen Plattformen setzen (Stimme).
