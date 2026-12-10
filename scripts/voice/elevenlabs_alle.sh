#!/usr/bin/env bash
# Erzeugt alle Szenen mit ElevenLabs neu und rendert die Videos neu. Kostet NUR Audio-Guthaben.
# Voraussetzung: ELEVENLABS_API_KEY als Umgebungsvariable bzw. Netzwerk-Secret (nie in Dateien!),
# voice_id in voice.config.json eingetragen, Host api.elevenlabs.io freigegeben.
# Nutzung: bash scripts/voice/elevenlabs_alle.sh [S01 S02 …]   (ohne Argumente: alle Folgen)
set -e
cd "$(dirname "$0")/../.."
if [ $# -gt 0 ]; then FILES=$(for i in "$@"; do echo scripts/episodes/$i.json; done); else FILES="--all"; fi
python3 scripts/voice/tts.py $FILES --provider elevenlabs --nur-zeichen
python3 scripts/voice/tts.py $FILES --provider elevenlabs      # prüft Restguthaben, bricht ab bei > 50 %
bash scripts/render_shorts.sh ${@:-}
echo "Langvideos: bash scripts/render_long.sh LV1 (bzw. LV2)"
