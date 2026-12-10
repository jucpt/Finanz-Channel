# Stimme: Auswahl, Pipeline, Wechsel

## 1. Getestete Optionen (gleicher Testtext, 10.12.2026)

Gemessen wurde die Verständlichkeit: Eine Spracherkennung (Whisper „small“) hat die Ausgabe zurückgeschrieben, verglichen wurde die Fehlerquote (WER) gegen den Originaltext. Je kleiner, desto besser.

| Stimme | Anbieter | WER | Lizenz für kommerzielle Nutzung |
|---|---|---|---|
| de-DE-ChristophNeural | Edge-TTS | 7,7 % | **Grauzone**: inoffizielle Nutzung des Microsoft-Vorlesedienstes, keine Lizenz |
| de-DE-TanjaNeural | Edge-TTS | 7,7 % | Grauzone (wie oben), spricht deutlich langsamer |
| thorsten-high | Piper (lokal) | 12,8 % | Grauzone: Datensatz CC0, aber Basismodell „lessac“ mit Blizzard-Lizenz |
| thorsten-medium (Tempo 1,08) | Piper (lokal) | 10,3 % | **CC0**: Datensatz Thorsten-Voice CC0, Basismodell rdh CC0 |
| ElevenLabs | Cloud | – | ab Bezahl-Abo kommerziell erlaubt; nicht getestet: Restguthaben nicht abfragbar, also nicht genutzt |

Hinweis: Die Edge-Stimmen Conrad, Killian und Florian liefert der Dienst nicht mehr aus. Verfügbar sind nur Christoph und Tanja (DE), Jonas und Ingrid (AT), Jan und Leni (CH).

**Gewählt: Piper thorsten-medium.** Sie ist nur wenig schlechter verständlich als Edge, aber als einzige Option lizenzrechtlich sauber für einen Kanal, der Geld verdienen soll. Zusätzlich läuft sie lokal, also ohne Ausfall- und Sperr-Risiko. Edge bleibt als Option in der Konfiguration, wird aber für Veröffentlichungen **nicht empfohlen**.

Ehrliche Einschätzung: Ich konnte die Stimme nicht anhören, nur technisch messen. Klingt sie für dich zu roboterhaft, sind die Hebel `length_scale` (Tempo), `sentence_silence` (Pausen) und Satzzeichen im Skript. Für die Langvideos ist der Wechsel unten der bessere Weg.

## 2. Pipeline (austauschbar)

1. `voice.config.json`: Anbieter, Stimme, Tempo, Lautheit (Ziel −16 LUFS, True Peak −1,5 dB).
2. `scripts/voice/aussprache.json`: Ersetzungen vor der Ausgabe, z. B. ETF → „E-T-F“, § → „Paragraf“, EStG → „Einkommensteuergesetz“. Zahlen, Datumsangaben und Euro/Cent schreibt `tts.py` automatisch aus. Die Untertitel bleiben im Original.
3. `python3 scripts/voice/tts.py --all` erzeugt **eine WAV pro Szene** in `remotion/public/audio/<Folge>/`. Dabei werden Stille getrimmt, auf −16 LUFS normalisiert und Prüfwerte gemessen (`docs/audio-pruefung-<anbieter>.json`).
4. `python3 scripts/build_props.py scripts/episodes/<Folge>.json`: Szenenlängen und Untertitel-Timing kommen aus dem Audio.
5. Rendern: `bash scripts/render_shorts.sh` bzw. `bash scripts/render_long.sh LV1`.

Prüfergebnis (Piper, alle 134 Szenen): Fast alle liegen bei −16 ±0,5 LUFS und True Peak −1,5 dB. Zwei sehr kurze Kapitel-Szenen in LV2 liegen bei −19 LUFS, das ist unkritisch. Es gibt keine Pausen über 0,9 s. Die fertigen Videos messen ca. −16 LUFS integriert.

## 3. Wechsel zu ElevenLabs (kostet nur Audio, keine neuen Videos)

1. In ElevenLabs eine Stimme mit **kommerzieller Nutzung** wählen (ab Starter-Abo; Stimmen aus der Voice Library: Lizenz der Stimme prüfen) und die Voice-ID notieren.
2. `voice.config.json` → `elevenlabs.voice_id` eintragen.
3. Den API-Schlüssel **nie** in Dateien schreiben. In Claude Code im Web: Umgebung „Finanz-Channel“ → Netzwerk-Secret für `api.elevenlabs.io` (Header `xi-api-key`) hinzufügen. Alternativ sage mir „richte ElevenLabs ein“, dann bekommst du ein sicheres Eingabefeld.
4. Kosten vorab prüfen: `python3 scripts/voice/tts.py --all --provider elevenlabs --nur-zeichen` (alle 14 Folgen ≈ 27.900 Zeichen).
5. `bash scripts/voice/elevenlabs_alle.sh` (oder nur einzelne Folgen, z. B. `… S01 S02`). Das Skript fragt das Restguthaben ab und **bricht ab, wenn mehr als 50 %** verbraucht würden.

Eigene Stimme statt KI: Aufnahme-Skripte pro Folge liegen in `scripts/aufnahme/` (Text, Dateiname, Ziel-Länge). Die Dateien kommen in denselben Ordner, danach Schritt 4 und 5 wie oben.

## 4. Empfehlung: Langvideos selbst einsprechen

- YouTube kann Inhalte, die überwiegend auf synthetischen Stimmen und Vorlagen beruhen, als „inauthentisch / massenproduziert“ einstufen. Das Geld kommt laut Strategie aber gerade über die Langvideos ins YPP. **[PRÜFEN: aktuelle YPP-Richtlinie „Inauthentic content“]**
- Empfehlung: **Langvideos mit eigener Stimme** aufnehmen (iPhone reicht, ca. 10 Min. Text pro Video). Die Shorts können mit KI-Stimme laufen.
- Kompromiss: ElevenLabs mit Bezahl-Abo für die Langvideos.

## 5. KI-Kennzeichnung (immer setzen)

- YouTube: Beim Upload „Veränderte oder synthetische Inhalte“ = **Ja**, weil die Stimme realistisch synthetisch ist. Zusätzlich in jeder Beschreibung: „Stimme: KI-generiert (Text-to-Speech).“
- TikTok: Schalter „KI-generierter Inhalt“ **an**.
- Instagram: „KI-Info“ / „Mit KI erstellt“ **an**.
- Die Grafiken sind per Code gezeichnet (keine generative KI). Die Kennzeichnung betrifft vor allem die Stimme.

## 6. Lizenz-Grauzonen (keine Rechtsberatung)

- **Edge-TTS**: nutzt den Vorlesedienst von Microsoft ohne Vertrag. Für kommerzielle Kanäle nicht empfohlen. [PRÜFEN]
- **Piper thorsten-high**: Basismodell mit eingeschränkter Lizenz, deshalb nicht genutzt.
- **Piper thorsten-medium**: CC0-Kette laut Model Card. [PRÜFEN: Model Card bei Hugging Face rhasspy/piper-voices]
- **ElevenLabs Free**: keine kommerzielle Nutzung. Erst ab Bezahl-Abo erlaubt, Stimmen aus der Voice Library haben eigene Bedingungen.

## Nachbesserung 10.12.2026: undeutliche Wörter
Rückmeldung nach dem ersten Anhören: Einzelne Wörter klingen verschluckt. Vorgehen:
1. **Automatische Diagnose:** `scripts/voice/diagnose.py` transkribiert jede Szene mit Whisper und vergleicht Wort für Wort mit dem Sprechtext. Ergebnis: `docs/aussprache-diagnose.md`. Vorher: 205 Verdachtsfälle, viele davon nur Schreibweisen (%, €, Bindestriche).
2. **Echte Problemwörter:** brutto („Proto“), Azubi („A zu B“), Mythen („Mütten“), Zinseszins, Jobticket, Modellwert, rutschst.
3. **Getestete Schreibweisen** (je 4 Durchläufe, Whisper-Erkennung): Bruhtto 4/4 (statt 0/4), Atzuhbi 4/4 (statt 1/4), Mühten 4/4 (statt 1/4), Job-Ticket 4/4, Modell-Wert 4/4, Zinses-Zins 2/4 (statt 1/4). Eingetragen in `scripts/voice/aussprache.json`; die Untertitel bleiben korrekt geschrieben. „rutschst du“ → „kommst du“.
4. **Stimmeinstellung:** noise_scale 0,5 → 0,35, noise_w 0,333 → 0,15 (gleichmäßigere Aussprache, im Test ~20 % weniger Fehlerwörter). Langsamer (length_scale 1,16) war schlechter.
5. Offen: „Jein“ erkennt Whisper oft als „ja ein“. Bitte bei S09 (Anfang) und LV2 (Ende) selbst anhören.

Neue Problemwörter: Stelle in `docs/aussprache-diagnose.md` suchen oder selbst notieren → Regel in `aussprache.json` ergänzen → `python3 scripts/voice/tts.py <Folge>` → neu rendern.
