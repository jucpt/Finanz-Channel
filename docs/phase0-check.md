# Phase 0 – Vorab-Check (09.12.2026, ca. 21:00)

## Abhängigkeitsliste (Phase 1–8)
| Phase | braucht |
|---|---|
| 1–4 | Websuche, Dateien, git, Python (Nachrechnen), Subagenten (Kritiker/Faktencheck) |
| 2/7 | Schriften (lokal via npm @fontsource), Bild-Render (Remotion Still / Chromium) |
| 5 | TTS: Edge-TTS (speech.platform.bing.com), Piper (pip + Stimmen von huggingface.co), ElevenLabs (api.elevenlabs.io + API-Key), ffmpeg (Loudnorm) |
| 6 | Node, npm (Remotion), Headless-Chromium, ffmpeg, RAM/CPU/Disk |
| 8 | git push (Auslieferung), Download-Weg aufs iPhone |
| Fakten | Lesezugriff auf Primärquellen (destatis.de, bundesbank.de, bundesfinanzministerium.de, support.google.com) |

## Ergebnisse
| Punkt | Status | Detail |
|---|---|---|
| Git-Remote | OK | origin = github.com/jucpt/Finanz-Channel, Branch claude/cool-brown-km5z9w, Testcommit lokal OK |
| git push | BLOCKIERT | 403: Claude GitHub App hat keinen Zugriff auf das Repo. API-Schreiben ebenfalls gesperrt. |
| npm-Registry / PyPI | OK | registry.npmjs.org, pypi.org |
| Chromium | OK | vorinstalliert (/opt/pw-browsers, Headless Shell 1243) – kein Download nötig |
| Google Fonts | eingeschränkt | fonts.googleapis.com erreichbar; Lösung: Schriften lokal per npm (@fontsource) |
| Edge-TTS | BLOCKIERT | speech.platform.bing.com nicht erlaubt (Paket installiert, Synthese scheitert) |
| Piper | eingeschränkt | Paket installiert, Stimmen (huggingface.co) blockiert |
| ElevenLabs | BLOCKIERT | kein Connector-Tool in dieser Sitzung, api.elevenlabs.io blockiert, kein Key -> Guthaben nicht abfragbar -> laut Regel NICHT nutzen |
| Websuche | OK | funktioniert |
| WebFetch | eingeschränkt | nur erlaubte Hosts; destatis, BMF, Bundesbank, support.google.com blockiert |
| Node / Python | OK | Node 22.23, Python 3.13 |
| ffmpeg/ffprobe | OK | 6.1.1 |
| Ressourcen | OK | 4 CPU, 15 GB RAM, ca. 61 GB frei |
| Remotion-Test | OK | 3 s 1080x1920: 21 s (inkl. Bundling), 3 s 1920x1080: 9 s, 15 s 1080x1920 (Concurrency 4): 20 s |
| Hochrechnung | OK | 12 Shorts (~10 Min Material) ca. 25–40 Min; 2 Langvideos (~20 Min) ca. 50–80 Min |
| apt-get | BLOCKIERT | kein espeak-ng |
| Subagenten | OK | Test-Subagent lief (sein Abruf scheiterte nur am Netz) |
| Freigaben | OK | Paketinstallation, Netzwerk, Subagent liefen ohne Rückfrage; push scheitert technisch, nicht an Rückfrage |
| Hintergrundprozess | OK | nohup-Prozess läuft weiter, Log wächst |
| Download-Weg | OK (Fallback) | Claude-Artifact mit Videodateien: Test-Upload eines MP4 erfolgreich (max. 32 MB/Datei, 64 MB/Upload) |
