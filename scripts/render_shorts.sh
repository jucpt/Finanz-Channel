#!/usr/bin/env bash
# Rendert Shorts: bash scripts/render_shorts.sh S01 S02 …  (ohne Argumente: alle)
set -e
cd "$(dirname "$0")/../remotion"
B=${CHROME:-/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell}
IDS=${@:-S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12}
mkdir -p ../videos/shorts
for id in $IDS; do
  python3 ../scripts/build_props.py ../scripts/episodes/$id.json >/dev/null
  npx remotion render src/index.ts Short out/$id.mp4 --props=out/props/$id.json --browser-executable=$B --concurrency=4 --crf=20 --log=error
  D=$(python3 -c "import csv;print([r['datum'] for r in csv.DictReader(open('../plan.csv')) if r['id']=='$id'][0])")
  cp out/$id.mp4 ../videos/shorts/${D}_${id}.mp4
  echo "$(date +%H:%M:%S) fertig $id"
done
