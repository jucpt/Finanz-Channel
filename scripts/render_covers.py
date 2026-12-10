#!/usr/bin/env python3
"""Cover (1080x1920), Thumbnails (1920x1080), Profilbild, Banner als Standbilder → covers/"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RM = os.path.join(ROOT, 'remotion'); OUT = os.path.join(ROOT, 'covers'); os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell')
data = json.load(open(os.path.join(ROOT, 'scripts', 'covers.json')))
only = sys.argv[1:]
def still(comp, out, props=None):
    cmd = ['npx', 'remotion', 'still', 'src/index.ts', comp, out, f'--browser-executable={CHROME}', '--image-format=jpeg', '--jpeg-quality=92', '--log=error']
    if props is not None:
        pf = os.path.join(RM, 'out', 'cover_props.json'); json.dump(props, open(pf, 'w'), ensure_ascii=False); cmd.append(f'--props={pf}')
    subprocess.run(cmd, cwd=RM, check=True); print(out)
for k, p in data.items():
    if only and k not in only: continue
    if k.startswith('S'): still('Cover', os.path.join(OUT, f'{k}_cover.jpg'), p)
    else: still('Thumb', os.path.join(OUT, f'{k}_thumbnail.jpg'), p)
if not only or 'brand' in only:
    still('Profile', os.path.join(OUT, 'profilbild.jpg')); still('Banner', os.path.join(OUT, 'banner.jpg'))
