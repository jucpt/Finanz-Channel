#!/usr/bin/env python3
"""Baut upload/<Datum>_<Tag>_<ID>/ mit Video, Cover/Thumbnail, texte.md (LV: echte Kapitel- und Karten-Zeitstempel)."""
import csv, json, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = os.path.join(ROOT, 'upload')
def mmss(sec): return f"{int(sec // 60):02d}:{int(sec % 60):02d}"
for r in csv.DictReader(open(os.path.join(ROOT, 'plan.csv'))):
    i, d, wt = r['id'], r['datum'], r['wochentag']
    od = os.path.join(U, f'{d}_{wt}_{i}'); os.makedirs(od, exist_ok=True)
    kind = 'shorts' if i.startswith('S') else 'langvideos'
    vid = os.path.join(ROOT, 'videos', kind, f'{d}_{i}.mp4')
    if os.path.exists(vid): shutil.copy2(vid, os.path.join(od, f'{d}_{i}.mp4'))
    else: print('FEHLT Video', vid)
    cov = os.path.join(ROOT, 'covers', f'{i}_cover.jpg' if i.startswith('S') else f'{i}_thumbnail.jpg')
    if os.path.exists(cov): shutil.copy2(cov, od)
    else: print('FEHLT Cover', cov)
    txt = open(os.path.join(U, 'texte', f'{i}.md')).read()
    if i.startswith('LV'):
        ep = json.load(open(os.path.join(ROOT, 'scripts', 'episodes', f'{i}.json')))
        P = json.load(open(os.path.join(ROOT, 'remotion', 'out', 'props', f'{i}.json')))
        start = {s['id']: s['startFrame'] / P['fps'] for s in P['scenes']}
        chap = [f"{mmss(start[c['scene']]) if k else '00:00'} {c['title']}" for k, c in enumerate(ep['chapters'])]
        open(os.path.join(od, 'kapitel.txt'), 'w').write('\n'.join(chap) + '\n')
        lines = txt.split('\n'); out, done = [], False
        for l in lines:
            if re.match(r'^(00:00|\[MM:SS\]) .*', l):
                if not done: out += chap; done = True
                continue
            if 'ZEITSTEMPEL' in l and 'nach dem Rendern' in l: continue
            out.append(l)
        txt = '\n'.join(out)
        # Info-Karten-Tabelle: Zeitpunkt der genannten Szene eintragen (+1 s, damit die Karte nach dem Szenenwechsel erscheint)
        txt = re.sub(r'\| \[MM:SS\] \| (c\d+)', lambda m: f"| {mmss(start[m.group(1)] + 1)} | {m.group(1)}", txt)
    open(os.path.join(od, 'texte.md'), 'w').write(txt)
    print('ok', od)
