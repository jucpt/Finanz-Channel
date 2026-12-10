#!/usr/bin/env python3
"""Erzeugt Aufnahme-Skripte pro Folge (scripts/aufnahme/<Folge>.md) zum Selbst-Einsprechen."""
import glob, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rep = {}
p = os.path.join(ROOT, 'docs', 'audio-pruefung-piper.json')
if os.path.exists(p):
    rep = {(r['folge'], r['szene']): r['dauer'] for r in json.load(open(p))}
os.makedirs(os.path.join(ROOT, 'scripts', 'aufnahme'), exist_ok=True)
for f in sorted(glob.glob(os.path.join(ROOT, 'scripts', 'episodes', '[SL]*[0-9].json'))):
    e = json.load(open(f))
    L = [f"# Aufnahme-Skript {e['id']} · {e.get('tag', '')}", '',
         'So geht’s: iPhone-App „Sprachmemos“, ruhiger Raum (Kleiderschrank/Decke dämpft), 15–20 cm Abstand, eine Datei pro Szene.',
         f"Dateiname exakt wie angegeben (WAV oder M4A), ablegen in `remotion/public/audio/{e['id']}/`. M4A vorher umwandeln: `ffmpeg -i s01.m4a s01.wav`.",
         'Danach: `python3 scripts/build_props.py scripts/episodes/' + e['id'] + '.json` und neu rendern. Längen dürfen abweichen – das Video passt sich an.', '',
         '| Datei | Text (so sprechen) | KI-Länge |', '|---|---|---|']
    for s in e['scenes']:
        L.append(f"| `{s['id']}.wav` | {s['text']} | {rep.get((e['id'], s['id']), 0):.1f} s |")
    L += ['', 'Tipps: Zahlen deutlich, nach jeder Zahl minimal Pause. Hook (erste Zeile) mit Energie, nicht schreien. Lieber 3 Takes, den besten behalten.']
    open(os.path.join(ROOT, 'scripts', 'aufnahme', f"{e['id']}.md"), 'w').write('\n'.join(L) + '\n')
print('ok')
