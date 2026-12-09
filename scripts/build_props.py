#!/usr/bin/env python3
"""Episode-JSON (scripts/episodes/*.json) -> Remotion-Props (remotion/out/props/<id>.json).

Szenendauer: aus Audio (remotion/public/audio/<id>/<szene>.(mp3|wav)) per ffprobe,
sonst Schaetzung aus Wortzahl (Tempo aus voice.config.json, Standard 150 W/Min).
Untertitel: Text in Haeppchen (<= 5 Woerter / 34 Zeichen) zerlegt, Timing proportional
zur Zeichenzahl innerhalb der Szenendauer (bei Audio = echte Sprechdauer).
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30


def cfg():
    p = os.path.join(ROOT, 'voice.config.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def audio_for(ep, sc):
    for ext in ('wav', 'mp3'):
        rel = f"audio/{ep}/{sc}.{ext}"
        p = os.path.join(ROOT, 'remotion', 'public', rel)
        if os.path.exists(p):
            return rel, p
    return None, None


def dur_of(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout
    return float(out.strip())


WEAK = set('in der die das den dem des ein eine einen einem von zu mit auf für und oder im am vom zum zur bei aus nach als wie an ab bis um je pro diesem dieser dieses deinem deiner deine dein meinem meine sein seine ihr ihre ist sind hat'.split())


def chunks(text, max_chars=38):
    """Untertitel nach Sinn: erst an Satzzeichen trennen, lange Teile ausgewogen an Wortgrenzen teilen,
    nie mit einem schwachen Wort (Artikel/Praeposition) enden."""
    clauses = [c.strip() for c in re.split(r'(?<=[.!?:;,–])\s+', text) if c.strip()]
    out = []
    for c in clauses:
        words = c.split()
        while len(' '.join(words)) > max_chars:
            n = len(words)
            best, bi = 1e9, 1
            for i in range(1, n):
                l = len(' '.join(words[:i]))
                if l > max_chars:
                    break
                score = abs(l - len(' '.join(words)) / 2) + (40 if words[i - 1].lower() in WEAK else 0)
                if score < best:
                    best, bi = score, i
            out.append(' '.join(words[:bi])); words = words[bi:]
        if words:
            out.append(' '.join(words))
    # sehr kurze Reste an Nachbarn haengen
    merged = []
    for c in out:
        if merged and len(c) <= 8 and len(merged[-1]) + len(c) + 1 <= max_chars + 6:
            merged[-1] += ' ' + c
        else:
            merged.append(c)
    return merged


def weight(c):
    return len(c) + (6 if re.search(r'[.!?:]$', c) else 3 if c.endswith(',') else 0)


def check(ep):
    """Pflicht-Check: Wasserfall-Summen muessen aufgehen (Start - Minus + Plus = Total)."""
    for sc in ep['scenes']:
        v = sc['visual']
        if v.get('type') == 'waterfall':
            run = None
            for it in v['items']:
                if it['kind'] == 'start':
                    run = it['value']
                elif it['kind'] == 'minus':
                    run -= abs(it['value'])
                elif it['kind'] == 'plus':
                    run += it['value']
                elif it['kind'] == 'total':
                    assert abs(run - it['value']) < 0.51, f"{ep['id']}/{sc['id']}: Wasserfall geht nicht auf ({run} vs {it['value']})"
                    run = it['value']


def build(path, captions_on=True):
    ep = json.load(open(path))
    check(ep)
    c = cfg()
    wpm = c.get('wpm_estimate', 150)
    eid = ep['id']
    t = 0
    scenes = []
    for sc in ep['scenes']:
        text = sc['text']
        rel, ap = audio_for(eid, sc['id'])
        lead = 0.15
        if ap:
            speech = dur_of(ap)
            sec = lead + speech + sc.get('tail', 0.35)
        else:
            # Schaetzung ohne Audio: Zeichen-basiert, Ziffern zaehlen mehr (werden ausgesprochen)
            digits = len(re.findall(r'\d', text))
            chars = len(re.sub(r'\d', '', text)) + digits * 5
            speech = max(len(text.split()) / (wpm / 60.0), chars / c.get('chars_per_sec', 15.0))
            sec = lead + speech + sc.get('tail', 0.45)
        sec = max(sec, sc.get('minSec', 2.0))
        n = int(round(sec * FPS))
        caps = []
        parts = chunks(sc.get('caption', text))
        tot = sum(weight(p) for p in parts) or 1
        cur = lead * FPS
        for p in parts:
            d = weight(p) / tot * speech * FPS
            caps.append({'text': p, 'from': int(round(cur)), 'to': int(round(cur + d))})
            cur += d
        if caps:
            caps[-1]['to'] = n
        scenes.append({'id': sc['id'], 'startFrame': t, 'durationInFrames': n, 'audio': rel, 'visual': sc['visual'], 'captions': caps, **({'series': sc['series']} if sc.get('series') else {})})
        t += n
    props = {'format': ep['format'], 'series': ep['series'], 'episodeId': eid, 'title': ep.get('tag', ''), 'fps': FPS,
             'durationInFrames': t, 'scenes': scenes, 'showCaptions': captions_on}
    outdir = os.path.join(ROOT, 'remotion', 'out', 'props')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, f'{eid}.json')
    json.dump(props, open(out, 'w'), ensure_ascii=False, indent=1)
    return out, t / FPS


if __name__ == '__main__':
    for p in sys.argv[1:]:
        out, sec = build(p)
        print(f'{out}\t{sec:.1f}s')
