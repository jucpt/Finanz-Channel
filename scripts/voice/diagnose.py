#!/usr/bin/env python3
"""Findet undeutliche Wörter im erzeugten Audio.
Jede Szenen-WAV wird mit Whisper transkribiert und Wort für Wort mit dem Sprechtext verglichen.
Markiert: Wörter, die anders erkannt werden, und Wörter mit niedriger Erkennungssicherheit.
  python3 scripts/voice/diagnose.py [S01 LV1 …]   (ohne Angabe: alle Folgen)
Ergebnis: docs/aussprache-diagnose.md + docs/aussprache-diagnose.json"""
import difflib, glob, json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'voice'))
from tts import sprechtext  # gleiche Textaufbereitung wie bei der Erzeugung

def norm(w):
    w = re.sub(r'[^a-zäöüß0-9]', '', w.lower())
    return GLEICH.get(w, w)

# Lautschrift aus aussprache.json (z. B. Bruhtto) gilt als richtig erkannt, wenn Whisper das echte Wort hört
GLEICH = {}
for a, b in json.load(open(os.path.join(ROOT, 'scripts', 'voice', 'aussprache.json')))['ersetzen']:
    wort = re.sub(r'\\b|\[|\]|\^|\$', '', a)
    if re.fullmatch(r'[A-Za-zÄÖÜäöüß]+', wort or '') and re.fullmatch(r'[A-Za-zÄÖÜäöüß-]+', b):
        GLEICH[re.sub(r'[^a-zäöüß]', '', b.lower())] = wort.lower()
GLEICH.update({'bruhtto': 'brutto', 'bruto': 'brutto', 'jain': 'jein'})

def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

eps = sys.argv[1:] or sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(ROOT, 'scripts', 'episodes', '*.json')))
from collections import namedtuple
Wort = namedtuple('Wort', 'word probability start')
model = WhisperModel('small', device='cpu', compute_type='int8')
funde = []
for ep in eps:
    E = json.load(open(os.path.join(ROOT, 'scripts', 'episodes', ep + '.json')))
    for sc in E['scenes']:
        wav = os.path.join(ROOT, 'remotion', 'public', 'audio', ep, sc['id'] + '.wav')
        if not os.path.exists(wav): continue
        soll_text = sprechtext(sc.get('speech') or sc['text'])
        soll = [w for w in soll_text.split() if norm(w)]
        segs, _ = model.transcribe(load(wav), language='de', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        roh = [w for s in segs for w in s.words if norm(w.word)]
        # Whisper schreibt Zahlen als Ziffern und trennt sie ("3" + " .000") → zusammenfügen und wie das Skript in Wörter umwandeln
        merged = []
        for w in roh:
            t = w.word.strip()
            if merged and re.match(r'^[.,]\d', t) and re.search(r'\d$', merged[-1][0]):
                merged[-1] = (merged[-1][0] + t, min(merged[-1][1], w.probability), merged[-1][2])
            else:
                merged.append((t, w.probability, w.start))
        ist = []
        for t, prob, start in merged:
            for x in (sprechtext(t).split() if re.search(r'\d', t) else [t]):
                if norm(x): ist.append(Wort(x, prob, start))
        sm = difflib.SequenceMatcher(a=[norm(w) for w in soll], b=[norm(w.word) for w in ist], autojunk=False)
        for op, a0, a1, b0, b1 in sm.get_opcodes():
            if op == 'equal':
                for k in range(a1 - a0):
                    w = ist[b0 + k]
                    if w.probability < 0.25 and len(norm(w.word)) >= 4:
                        funde.append(dict(folge=ep, szene=sc['id'], sek=round(w.start, 1), soll=soll[a0 + k], gehoert=w.word.strip(), sicherheit=round(w.probability, 2), art='unsicher'))
            else:
                gehoert = ' '.join(w.word.strip() for w in ist[b0:b1])
                sek = round(ist[b0].start, 1) if b0 < len(ist) else None
                funde.append(dict(folge=ep, szene=sc['id'], sek=sek, soll=' '.join(soll[a0:a1]), gehoert=gehoert,
                                  sicherheit=round(min([w.probability for w in ist[b0:b1]] or [0]), 2), art='abweichung'))
        print(ep, sc['id'], sum(1 for f in funde if f['folge'] == ep and f['szene'] == sc['id']), flush=True)

json.dump(funde, open(os.path.join(ROOT, 'docs', 'aussprache-diagnose.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, 'docs', 'aussprache-diagnose.md'), 'w') as f:
    f.write('# Aussprache-Diagnose (automatisch, Whisper small)\n\nJede Zeile ist ein Verdachtsfall, nicht automatisch ein Fehler. Whisper irrt sich selbst manchmal.\n\n')
    f.write('| Folge | Szene | Sek. | Soll | Gehört | Sicherheit | Art |\n|---|---|---|---|---|---|---|\n')
    for x in funde:
        f.write(f"| {x['folge']} | {x['szene']} | {x['sek']} | {x['soll']} | {x['gehoert']} | {x['sicherheit']} | {x['art']} |\n")
print(len(funde), 'Verdachtsfälle')
