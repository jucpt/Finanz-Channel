# STATUS – Finanz-Channel
Zuletzt aktualisiert: 10.12.2026

## Erledigt
- Phase 0: Vorab-Check (docs/phase0-check.md). GitHub-Push funktioniert seit 09.12. Die Umgebung „Finanz-Channel“ gibt TTS- und Quellen-Hosts frei.
- Phase 1–3: Winkel, Marke NACHGERECHNET, Content-Plan (strategie.md, plan.csv)
- Phase 4: 12 Short-Skripte und 2 Langvideo-Skripte (scripts/episodes/*.json, lesbar in scripts/md/), mit Faktencheck und 2 Kritik-Runden (kritik-log.md)
- Phase 5: Stimme Piper thorsten-medium (CC0), austauschbare Pipeline, alle 134 Szenen vertont und geprüft (voice-wechsel.md, docs/audio-pruefung-piper.json), Aufnahme-Skripte in scripts/aufnahme/, ElevenLabs-Skript scripts/voice/elevenlabs_alle.sh
- Phase 6 (laufend): Render-Skripte scripts/render_shorts.sh und scripts/render_long.py (Chunks + ffmpeg)

## Offen
- Phase 6: alle 12 Shorts fertig rendern und Standbilder prüfen, dann LV1, dann LV2
- Phase 7: Upload-Texte (upload/texte/), Cover und Thumbnails (scripts/covers.json → Remotion-Stills), Profilbild, Banner
- Phase 8: Tagesordner, Checkliste, iPhone-Anleitung, Impressum-Vorlage, 00_README.md
- Gesamt-Review (Zuschauer- und Algorithmus-Sicht), Download-Seite, Abschlussbericht

## BLOCKIERT
| Was | Warum | Was du tun musst | Fallback |
|---|---|---|---|
| ElevenLabs | Kein API-Key in der Sitzung, Restguthaben nicht abfragbar | optional: siehe voice-wechsel.md, Abschnitt 3 | Piper (CC0), Wechsel jederzeit nur per Audio |
| BMF-Website | antwortet mit 503 (Bot-Schutz) | – | Websuche plus [PRÜFEN]-Markierung |

## Vor dem Upload prüfen (Auszug)
- Vorsorgepauschale-Deckel 1.900 € mit dem BMF-Abgabenrechner gegenprüfen (S01, S02, S06, LV1)
- Stand Steuerreform 2027 (nur Entwurf) → angepinnter Kommentar S12/LV1
- VPI 2015 = 94,5 in der Destatis-Tabelle bestätigen (S03, S10)
- Inflation November 2026 endgültig (Destatis, 10.12.) → S11

## Nächster Schritt
Shorts-Render abschließen → Standbilder prüfen → LV1 rendern → Cover und Upload-Paket
