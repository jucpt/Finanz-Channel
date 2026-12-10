# STATUS – Finanz-Channel
Zuletzt aktualisiert: 10.12.2026

## Erledigt
- Phase 0: Vorab-Check (docs/phase0-check.md). GitHub-Push funktioniert seit 09.12. Die Umgebung „Finanz-Channel“ gibt TTS- und Quellen-Hosts frei.
- Phase 1–3: Winkel, Marke NACHGERECHNET, Content-Plan (strategie.md, plan.csv)
- Phase 4: 12 Short-Skripte und 2 Langvideo-Skripte (scripts/episodes/*.json, lesbar in scripts/md/), Faktencheck und je 2 Kritik-Runden (kritik-log.md)
- Phase 5: Stimme Piper thorsten-medium (CC0), austauschbare Pipeline, alle 134 Szenen vertont und geprüft (voice-wechsel.md, docs/audio-pruefung-piper.json), Aufnahme-Skripte (scripts/aufnahme/), ElevenLabs-Skript (scripts/voice/elevenlabs_alle.sh)
- Phase 6: 12 Shorts (je 27–41 s) und 2 Langvideos (LV1 11:54, LV2 10:06; je ~32 MB, −16 LUFS) gerendert und per Standbild geprüft (videos/)
- Phase 7: Upload-Texte (upload/texte/), Cover, Thumbnails, Profilbild, Banner (covers/)
- Phase 8: Tagesordner (upload/2026-12-14_…/ usw.), Checkliste, iPhone-Anleitung, Impressum-Vorlage, README mit Download-Weg
- Gesamt-Review (docs/gesamt-review.md)

## Offen
- **LV1, Kapitel 2027 (c37/c40/c41):** Gesprochen wird „Stand 10. Dezember“, der Upload ist am 20.12., nach der Bundesratssitzung am 18.12. Danach den Text in scripts/episodes/make_long.py anpassen und dann ausführen: `python3 scripts/episodes/make_long.py && python3 scripts/voice/tts.py scripts/episodes/LV1.json && python3 scripts/render_long.py LV1 && python3 scripts/make_upload_package.py`. LV1 wird dabei komplett neu gerendert (ca. 13 Min.). Achtung: make_upload_package.py überschreibt die Tagesordner-Texte; die Zeitstempel der Info-Karten (Tabelle „Karten“) danach neu eintragen.
- Woche 3–4: Ideen aus dem Backlog (strategie.md) mit den Verbesserungen aus docs/gesamt-review.md: keine Zahl doppelt, ein eigenes Bildelement pro Short, End-Card variieren

## BLOCKIERT
| Was | Warum | Was du tun musst | Fallback |
|---|---|---|---|
| ElevenLabs | Kein API-Key in der Sitzung, Restguthaben nicht abfragbar | optional: siehe voice-wechsel.md, Abschnitt 3 | Piper (CC0), Wechsel jederzeit, kostet nur neues Audio |
| BMF-Website | antwortet mit 503 (Bot-Schutz) | – | Websuche plus [PRÜFEN]-Markierung |

## Vor dem Upload prüfen (nur du kannst das)
- Handles und Markenkonflikte in den Apps prüfen (upload/iphone-anleitung.md)
- Impressum ausfüllen (upload/impressum-vorlage.md), [PRÜFEN] Impressumspflicht
- Vorsorgepauschale-Deckel 1.900 € mit dem BMF-Abgabenrechner gegenprüfen (S01, S02, S06, LV1)
- Stand Steuerreform 2027 (nur Entwurf) → angepinnter Kommentar S12/LV1
- VPI 2015 = 94,5 in der Destatis-Tabelle bestätigen (S03, S10)
- Inflation November 2026 endgültig (Destatis) → S11
- KI-Label bei jedem Upload setzen (Stimme ist KI)

## Nächster Schritt
Du: Download wie in 00_README.md beschrieben, Accounts anlegen, ab Mo 14.12. nach upload/checkliste.md posten.
Claude (bei „Mach weiter laut STATUS.md“): LV1-Kapitel 2027 nach dem 18.12. aktualisieren, danach Woche 3–4 vorbereiten.
