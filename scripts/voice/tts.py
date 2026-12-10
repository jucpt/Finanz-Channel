#!/usr/bin/env python3
"""Anbieter-austauschbare Sprachausgabe: eine Audiodatei pro Szene.

  python3 scripts/voice/tts.py scripts/episodes/S01.json [...]      # einzelne Folgen
  python3 scripts/voice/tts.py --all                               # alle Folgen
  python3 scripts/voice/tts.py --all --provider elevenlabs         # Anbieter überschreiben

Ausgabe: remotion/public/audio/<Folge>/<Szene>.wav (48 kHz mono, -16 LUFS, True Peak <= -1,5 dB).
Danach: python3 scripts/build_props.py <Folge.json>  → Szenenlängen + Untertitel-Timing kommen aus dem Audio.
Konfiguration: voice.config.json · Aussprache: scripts/voice/aussprache.json
Schlüssel werden NIE gespeichert: ElevenLabs liest ELEVENLABS_API_KEY aus der Umgebung.
"""
import argparse, glob, json, os, re, subprocess, sys, tempfile, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CFG = json.load(open(os.path.join(ROOT, 'voice.config.json')))
AUS = json.load(open(os.path.join(ROOT, 'scripts', 'voice', 'aussprache.json')))

try:
    from num2words import num2words
except ImportError:  # pragma: no cover
    sys.exit('Bitte installieren: pip install num2words')


def w(n: int) -> str:
    return num2words(n, lang='de')


def zahlen_zu_worten(t: str) -> str:
    """Deutsche Zahlen ausschreiben, damit jede Stimme sie gleich liest."""
    MON = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
    t = re.sub(r'\b(\d{1,2})\.(\d{1,2})\.(\d{4})\b', lambda m: f"{int(m[1])}. {MON[int(m[2]) - 1]} {m[3]}", t)   # 09.12.2026
    t = re.sub(r'(\d)\.(\d{3})(?!\d)', r'\1\2', t)                       # 36.777 → 36777
    t = re.sub(r'(\d)\.(\d{3})(?!\d)', r'\1\2', t)                       # 1.000.000
    t = re.sub(r'(\d+),(\d{2}) Euro', lambda m: f"{w(int(m[1]))} Euro {w(int(m[2]))}" if m[2] != '00' else f"{w(int(m[1]))} Euro", t)
    t = re.sub(r'(\d+),(\d+)', lambda m: f"{w(int(m[1]))} Komma {' '.join(w(int(c)) for c in m[2])}", t)
    t = re.sub(r'\b(am|vom|zum|bis zum|ab dem) (\d+)\. (?=[A-ZÄÖÜ][a-zäöü]+)', lambda m: f"{m[1]} {num2words(int(m[2]), lang='de', to='ordinal')}n ", t)  # am 9. Dezember
    t = re.sub(r'(\d+)\. (?=[A-ZÄÖÜ][a-zäöü]+ 20\d\d)', lambda m: num2words(int(m[1]), lang='de', to='ordinal') + ' ', t)
    t = re.sub(r'\d+', lambda m: w(int(m[0])), t)
    return t


def sprechtext(text: str) -> str:
    for a, b in AUS['ersetzen']:
        text = re.sub(a, b, text)
    text = re.sub(r'\s+', ' ', text)
    text = zahlen_zu_worten(text)
    return re.sub(r'\s+', ' ', text).strip()


# ---------------------------------------------------------------- Anbieter
def gen_piper(text, out_wav, c):
    model = os.path.join(ROOT, c['model'])
    if not os.path.exists(model):
        os.makedirs(os.path.dirname(model), exist_ok=True)
        for suf in ('', '.json'):
            subprocess.run(['curl', '-sSL', '--fail', '-o', model + suf, c['model_url'] + suf], check=True)
    subprocess.run([sys.executable, '-m', 'piper', '-m', model, '--length-scale', str(c['length_scale']), '--sentence-silence', str(c['sentence_silence']),
                    '--noise-scale', str(c['noise_scale']), '--noise-w-scale', str(c['noise_w']), '-f', out_wav], input=text.encode(), check=True, capture_output=True)


def gen_edge(text, out_wav, c):
    tmp = out_wav + '.mp3'
    cmd = ['edge-tts', '--voice', c['voice'], f"--rate={c['rate']}", '--text', text, '--write-media', tmp]
    if os.environ.get('HTTPS_PROXY'):
        cmd[1:1] = ['--proxy', os.environ['HTTPS_PROXY']]
    subprocess.run(cmd, check=True, capture_output=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, out_wav], check=True); os.remove(tmp)


def eleven_guthaben(key):
    import urllib.request
    req = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': key})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return d['character_limit'] - d['character_count']


def gen_elevenlabs(text, out_wav, c):
    import urllib.request
    key = os.environ.get(c['api_key_env'])
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{c['voice_id']}?output_format=mp3_44100_128", method='POST',
                                 data=json.dumps({'text': text, 'model_id': c['model_id'], 'voice_settings': {'stability': c['stability'], 'similarity_boost': c['similarity_boost']}}).encode(),
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    tmp = out_wav + '.mp3'
    open(tmp, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, out_wav], check=True); os.remove(tmp)


GEN = {'piper': gen_piper, 'edge': gen_edge, 'elevenlabs': gen_elevenlabs}


# ---------------------------------------------------------------- Nachbearbeitung + Prüfung
def normalisieren(src, dst):
    L = CFG['loudness']
    # Stille am Anfang/Ende trimmen, dann EBU-R128-Normalisierung (2 Durchgänge)
    pre = 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse'
    j = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', f"{pre},loudnorm=I={L['lufs']}:TP={L['true_peak']}:LRA=11:print_format=json", '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(j[j.rindex('{'):j.rindex('}') + 1])
    flt = (f"{pre},loudnorm=I={L['lufs']}:TP={L['true_peak']}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
           f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', flt, '-ar', str(L['sample_rate']), '-ac', '1', dst], check=True)


def messen(f):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    sil = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-45dB:d=0.9', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lange_pausen = len(re.findall(r'silence_end', sil))
    return dict(dauer=round(dur, 2), lufs=I, true_peak=tp, pausen_ueber_0_9s=lange_pausen)


def folge(path, provider, bericht):
    ep = json.load(open(path))
    c = CFG[provider]
    outdir = os.path.join(ROOT, 'remotion', 'public', 'audio', ep['id'])
    os.makedirs(outdir, exist_ok=True)
    tmpd = tempfile.mkdtemp()
    for sc in ep['scenes']:
        txt = sc.get('speech') or sc['text']
        if not txt.strip():
            continue
        st = sprechtext(txt)
        raw = os.path.join(tmpd, sc['id'] + '.wav')
        GEN[provider](st, raw, c)
        dst = os.path.join(outdir, sc['id'] + '.wav')
        normalisieren(raw, dst)
        r = messen(dst); r.update(folge=ep['id'], szene=sc['id'], zeichen=len(st), sprechtext=st)
        bericht.append(r)
        warn = []
        if r['lufs'] < -17.5 or r['lufs'] > -14.5: warn.append('LUFS')
        if r['true_peak'] > -1.0: warn.append('TruePeak')
        if r['pausen_ueber_0_9s']: warn.append('Pause>0,9s')
        print(f"{ep['id']}/{sc['id']}: {r['dauer']:.2f}s {r['lufs']:.1f} LUFS TP {r['true_peak']:.1f}{'  ⚠ ' + ','.join(warn) if warn else ''}")
    shutil.rmtree(tmpd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episodes', nargs='*'); ap.add_argument('--all', action='store_true'); ap.add_argument('--provider')
    ap.add_argument('--nur-zeichen', action='store_true', help='nur Zeichenzahl ausgeben (Kostenabschätzung ElevenLabs)')
    a = ap.parse_args()
    provider = a.provider or CFG['provider']
    files = sorted(glob.glob(os.path.join(ROOT, 'scripts', 'episodes', '[SL]*[0-9].json'))) if a.all else a.episodes
    if not files:
        ap.error('Folgen angeben oder --all')
    zeichen = sum(len(sprechtext(s.get('speech') or s['text'])) for f in files for s in json.load(open(f))['scenes'])
    print(f"Anbieter: {provider} · {len(files)} Folgen · {zeichen} Zeichen Sprechtext")
    if a.nur_zeichen:
        return
    if provider == 'elevenlabs':
        key = os.environ.get(CFG['elevenlabs']['api_key_env'])
        if not key:
            sys.exit('ELEVENLABS_API_KEY fehlt (als Umgebungsvariable/Netzwerk-Secret setzen, nie in Dateien).')
        rest = eleven_guthaben(key)
        limit = int(rest * CFG['elevenlabs']['max_anteil_guthaben'])
        print(f"ElevenLabs Restguthaben: {rest} Zeichen · erlaubt (max. {CFG['elevenlabs']['max_anteil_guthaben']:.0%}): {limit}")
        if zeichen > limit:
            sys.exit(f"Abbruch: {zeichen} Zeichen > erlaubte {limit}. Weniger Folgen wählen.")
    bericht = []
    for f in files:
        folge(f, provider, bericht)
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    rep = os.path.join(ROOT, 'docs', f'audio-pruefung-{provider}.json')
    alt = json.load(open(rep)) if os.path.exists(rep) else []
    ids = {(r['folge'], r['szene']) for r in bericht}
    json.dump([r for r in alt if (r['folge'], r['szene']) not in ids] + bericht, open(rep, 'w'), ensure_ascii=False, indent=1)
    print('Prüfbericht:', rep)


if __name__ == '__main__':
    main()
