#!/usr/bin/env python3
"""Langvideo in Szenen-Chunks rendern (fortsetzbar) und mit ffmpeg zusammenfügen.
  python3 scripts/render_long.py LV1 [--chunk-sec 75] [--concurrency 3]
Ergebnis: videos/langvideos/<Datum>_<ID>.mp4 (< 95 MB, sonst automatisch stärker komprimiert)."""
import argparse, csv, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RM = os.path.join(ROOT, 'remotion')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell')
ap = argparse.ArgumentParser(); ap.add_argument('id'); ap.add_argument('--chunk-sec', type=float, default=75); ap.add_argument('--concurrency', type=int, default=3)
a = ap.parse_args()
subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_props.py'), os.path.join(ROOT, 'scripts', 'episodes', a.id + '.json')], check=True)
props_path = os.path.join(RM, 'out', 'props', a.id + '.json')
P = json.load(open(props_path)); fps = P['fps']
# Chunks an Szenengrenzen
chunks, cur = [], None
for sc in P['scenes']:
    if cur is None or (sc['startFrame'] - cur[0]) / fps >= a.chunk_sec:
        if cur: chunks.append(cur)
        cur = [sc['startFrame'], sc['startFrame'] + sc['durationInFrames'] - 1]
    else:
        cur[1] = sc['startFrame'] + sc['durationInFrames'] - 1
chunks.append(cur)
cdir = os.path.join(RM, 'out', 'chunks', a.id); os.makedirs(cdir, exist_ok=True)
sig = json.dumps(P, sort_keys=True)
sigf = os.path.join(cdir, 'props.sig')
if os.path.exists(sigf) and open(sigf).read() != sig:   # Props geändert → alte Chunks verwerfen
    for f in os.listdir(cdir): os.remove(os.path.join(cdir, f))
open(sigf, 'w').write(sig)
files = []
for i, (f0, f1) in enumerate(chunks):
    out = os.path.join(cdir, f'{i:03d}.mp4'); files.append(out)
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        print(f'Chunk {i} vorhanden'); continue
    tmp = out + '.part.mp4'
    subprocess.run(['npx', 'remotion', 'render', 'src/index.ts', 'Long', tmp, f'--props={props_path}', f'--frames={f0}-{f1}', '--muted', f'--browser-executable={CHROME}',
                    f'--concurrency={a.concurrency}', '--crf=23', '--log=error'], cwd=RM, check=True)
    os.rename(tmp, out); print(f'Chunk {i}/{len(chunks)-1} fertig ({(f1-f0+1)/fps:.0f}s)', flush=True)
lst = os.path.join(cdir, 'list.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
video = os.path.join(cdir, 'video.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', video], check=True)
# Tonspur aus Szenen-WAVs exakt an Szenenstart
ins, flt, n = [], [], 0
for sc in P['scenes']:
    if sc.get('audio'):
        ins += ['-i', os.path.join(RM, 'public', sc['audio'])]
        ms = int(round(sc['startFrame'] / fps * 1000)); flt.append(f'[{n}:a]adelay={ms}|{ms}[a{n}]'); n += 1
total = P['durationInFrames'] / fps
fc = ';'.join(flt) + ';' + ''.join(f'[a{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f}[out]'
audio = os.path.join(cdir, 'audio.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', '-ac', '1', audio], check=True)
datum = [r['datum'] for r in csv.DictReader(open(os.path.join(ROOT, 'plan.csv'))) if r['id'] == a.id][0]
odir = os.path.join(ROOT, 'videos', 'langvideos'); os.makedirs(odir, exist_ok=True)
final = os.path.join(odir, f'{datum}_{a.id}.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', final], check=True)
mb = os.path.getsize(final) / 1e6
if mb > 95:   # nachkomprimieren auf Zielbitrate
    kbps = int(90e6 * 8 / total / 1000) - 170
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-b:v', f'{kbps}k', '-maxrate', f'{int(kbps*1.5)}k', '-bufsize', f'{kbps*2}k',
                    '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', final], check=True)
    mb = os.path.getsize(final) / 1e6
print(f'FERTIG {final} · {total/60:.1f} min · {mb:.1f} MB')
