# NACHGERECHNET – Finanz-Kanal (Content-Studio)

Ein gesichtsloser Finanz-Kanal für DACH, Positionierung „Zahlen statt Meinung.“ Hier liegen 14 Tage postfertiger Content: 12 Shorts und 2 Langvideos, alles per Code erzeugt.

## Auf einen Blick
| Datei / Ordner | Inhalt |
|---|---|
| `STATUS.md` | erledigt / offen / blockiert / nächster Schritt. Weiter mit „Mach weiter laut STATUS.md“ |
| `strategie.md` | Phase 1–3: Winkel, Markt, Marke, Content-Plan, Hashtags, KPIs, Backlog |
| `plan.csv` | 14-Tage-Plan (Datum, Plattform-Uhrzeiten, Hook, CTA, Bauform, Bezug zum Langvideo) |
| `kritik-log.md` | jede Kritik-Runde: was schwach war, was geändert wurde |
| `voice-wechsel.md` | Stimmenwahl, Lizenzen, Wechsel zu ElevenLabs oder eigener Stimme |
| `upload/` | **ein Ordner pro Tag** (Video, Cover, Texte), Checkliste, iPhone-Anleitung, Impressum-Vorlage, Wochen-Review |
| `videos/` | alle fertigen Videos (`shorts/`, `langvideos/`) |
| `covers/` | Cover 1080×1920, Thumbnails 1920×1080, Profilbild, Banner |
| `scripts/` | Skripte (`episodes/*.json` = Quelle, `md/` = lesbar, `aufnahme/` = zum Selbst-Einsprechen), Rechenkern `calc/`, Stimme `voice/` |
| `remotion/` | Video-Template (eine neue Folge braucht nur ein JSON) |
| `docs/` | Recherchen, Faktenchecks, Kritik-Berichte, Audio-Prüfung |

## Annahmen (selbst entschieden)
- **Start: Montag, 14.12.2026.** 6 Shorts Mo–Sa, 1 Langvideo So (20.12. und 27.12.). Die Uhrzeiten in `plan.csv` sind Hypothesen für A/B-Tests ab Woche 5.
- **Name: NACHGERECHNET**, Alternativen in strategie.md. Handle und Marke sind **nicht** geprüft [PRÜFEN], siehe `upload/iphone-anleitung.md`.
- **Rechtsstand 2026**, Steuerklasse I, kinderlos, ohne Kirchensteuer, durchschnittlicher Zusatzbeitrag 2,9 %. Jede Zahl ist in `scripts/calc/` berechnet und doppelt nachgerechnet. Die Steuerreform 2027 ist nur ein Entwurf und wird nirgends als Fakt verkauft.
- **Stimme: Piper thorsten-medium (CC0)**, eine KI-Stimme. Empfehlung: Langvideos selbst einsprechen (voice-wechsel.md).
- **Keine Musik im Video.** Leise Musik legst du beim Upload aus der App-Bibliothek darunter.
- **Keine Anlageberatung:** keine Produkte, keine Broker, keine Renditeversprechen. Alles ist als Modellrechnung gekennzeichnet.
- **YouTube-Regeln ab 01.02.2027** (laut Auftrag): 1.000 Abos plus 8.000 Wiedergabestunden in 365 Tagen oder 20 Mio. Shorts-Aufrufe in 90 Tagen. [PRÜFEN gegen die offizielle YouTube-Hilfe, die Seite war aus der Sitzung nicht lesbar]

## Download aufs iPad/iPhone (Schritt für Schritt)
Die Dateien liegen im GitHub-Repo `jucpt/Finanz-Channel`, Branch `claude/cool-brown-km5z9w`.

**Einzelne Dateien (empfohlen, pro Tag):**
1. In Safari github.com öffnen und anmelden. Die GitHub-App kann keine Dateien speichern, deshalb Safari.
2. Repo `jucpt/Finanz-Channel` öffnen. Oben links auf den Branch-Namen tippen und `claude/cool-brown-km5z9w` wählen.
3. Ordner `upload` → Tagesordner, z. B. `2026-12-14_Mo_S01`, öffnen.
4. Auf das Video (`.mp4`) tippen, dann oben rechts auf „…“ bzw. das Download-Symbol („Download raw file“).
5. Das Video öffnet sich in Safari: Teilen-Symbol → „In Dateien sichern“ (oder „Video sichern“ → Fotos).
6. Genauso Cover (`.jpg`) → „Zu Fotos hinzufügen“. Den Text aus `texte.md` kopierst du direkt aus der GitHub-Ansicht.

**Alles auf einmal (ZIP):**
1. Repo-Startseite → grüner Button „Code“ → „Download ZIP“.
2. Safari lädt die ZIP in „Downloads“. In der Dateien-App einmal antippen, dann wird sie entpackt.
3. Die ZIP ist groß (alle Videos, mehrere hundert MB). Nur im WLAN laden.

Alle Dateien sind kleiner als 95 MB, damit GitHub sie annimmt.

## Was du selbst tun musst (Kurzliste)
1. Handle und Marke prüfen, Accounts anlegen, Warm-up machen (`upload/iphone-anleitung.md`).
2. Impressum ausfüllen und online stellen (`upload/impressum-vorlage.md`).
3. Die [PRÜFEN]-Punkte in `STATUS.md` vor dem jeweiligen Upload abhaken.
4. Uploads nach `upload/checkliste.md`. Das KI-Label immer setzen.
5. Nach 7 und 14 Tagen das Wochen-Review ausfüllen (`upload/wochen-review.md`).

## Hinweis Gewerbe und Steuern (keine Rechts- oder Steuerberatung)
- Sobald Einnahmen geplant sind (Werbung, Affiliate), handelt es sich meist um eine gewerbliche Tätigkeit. Dann sind in der Regel nötig: **Gewerbeanmeldung** beim Gewerbeamt, **steuerliche Erfassung** beim Finanzamt (ELSTER-Fragebogen) und die Wahl der **Kleinunternehmerregelung** (§ 19 UStG, Umsatzgrenzen prüfen). Bei Gewinn kommt die Einkommensteuer dazu. [PRÜFEN]
- **Minderjährige** brauchen für Gewerbe und Verträge die Zustimmung der Eltern, bei einem Gewerbe meist auch das Familiengericht. [PRÜFEN]
- **Impressumspflicht:** Bei geschäftsmäßigen Online-Angeboten besteht in Deutschland in der Regel Impressumspflicht nach § 5 DDG, auch für Social-Media-Profile. [PRÜFEN]
- **Affiliate bei Finanzprodukten:** Werbung für Broker, Depots oder Kredite kann erlaubnispflichtig sein (Anlagevermittlung nach KWG/GewO). Deshalb gibt es bisher **keine** Finanz-Affiliates, nur Platzhalter. Jede Werbung wird als „Anzeige/Werbung“ gekennzeichnet. [PRÜFEN mit Fachanwalt]

## Neue Folge erstellen (für später)
1. JSON in `scripts/episodes/` anlegen (Vorlage: eine bestehende Folge). Zahlen kommen aus `scripts/calc/`.
2. `python3 scripts/voice/tts.py scripts/episodes/NEU.json`
3. `bash scripts/render_shorts.sh NEU` (bzw. `python3 scripts/render_long.py NEU`).
4. Cover: Eintrag in `scripts/covers.json` → `python3 scripts/render_covers.py NEU`.

Lizenzen: Remotion ist für Einzelpersonen und Firmen bis 3 Personen kostenlos [PRÜFEN remotion.dev/license]. Die Schriften (Archivo, IBM Plex Mono, Caveat) stehen unter der SIL Open Font License. Die Stimme thorsten-medium ist CC0. Es gibt keine fremden Bilder, Logos oder Musik.
