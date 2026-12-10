#!/usr/bin/env python3
"""Erzeugt S01–S12.json (Remotion-Input) + scripts/md/Sxx.md (lesbares Skript).
Alle Zahlen kommen aus scripts/calc/zahlen.json (berechnet in episoden_zahlen.py)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = json.load(open(os.path.join(ROOT, 'calc', 'zahlen.json')))


def de(x, d=0):
    s = f"{x:,.{d}f}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


def eur(x, d=None):
    if d is None:
        d = 0 if abs(x - round(x)) < 1e-9 else 2
    return de(x, d) + ' €'


BASIS_GEHALT = 'Modell 2026 · Steuerklasse I · kinderlos · ohne Kirchensteuer · Ø-Zusatzbeitrag 2,9 %'
SRC_STEUER = ['§ 32a EStG (Tarif 2026, Steuerfortentwicklungsgesetz)', 'Beitragssätze SV 2026: DRV, GKV-Spitzenverband, BMG (docs/recherche-werte.md)']
SRC_VPI = ['Destatis, Verbraucherpreisindex 2020 = 100 (Jahreswerte; 2025 = 121,9)']
DISC_SPAR = 'Modellrechnung, keine Anlageberatung, keine Garantie'

E = {}
BAUFORM = {'A': 'Cold Open in der Grafik (ab Frame 0, keine Titelkarte)', 'B': 'Schätz-Open (Frage → Pause → Auflösung)', 'C': 'Urteil zuerst (Stempel in Sekunde 1)', 'D': 'Loop (Schlusssatz mündet in den Hook)'}

# ---------------- S01 · A ----------------
z = Z['S01']
E['S01'] = dict(id='S01', series='wasserfall', tag='Brutto → Netto', bauform='A',
  hook='Von 3.000 € brutto bleiben dir 2.054 €.',
  hooks=[('Von 3.000 € brutto bleiben dir 2.054 €.', 8), ('3.000 brutto. 946 € sind weg.', 8), ('Wo sind 946 € deines Gehalts?', 7), ('Ein Drittel vom Brutto ist weg?', 6), ('Brutto 3.000. Was kommt an?', 6),
         ('Dein Gehaltszettel, nachgerechnet.', 4), ('So wenig bleibt von 3.000 brutto.', 5), ('946 € Abzüge – wofür eigentlich?', 7), ('Netto ist nicht Brutto.', 3), ('Rate mal: Was bleibt von 3.000 €?', 7)],
  question='Wie viel Prozent vom Brutto kommen bei dir an?', sources=SRC_STEUER + ['BMF-Schreiben 14.08.2025: Vorsorgepauschale ab 2026 (AV-Teilbetrag gedeckelt) [PRÜFEN mit BMF-Abgabenrechner]'],
  rechenweg=[f"Brutto {eur(3000)}", f"− Rentenversicherung 9,3 %: {eur(z['sv_rv'])}", f"− Arbeitslosenvers. 1,3 %: {eur(z['sv_av'])}", f"− Krankenvers. 7,3 % + 1,45 %: {eur(z['sv_kv'])}",
             f"− Pflegevers. 1,8 % + 0,6 % (kinderlos): {eur(z['sv_pv'])}", f"− Lohnsteuer (Modell § 32a, Vorsorgepauschale): {eur(z['lohnsteuer'],2)}", f"= Netto {eur(z['netto'],2)}",
             f"Abzüge {eur(z['abzuege'],2)} = {de(z['abzug_quote'],1)} %, davon Sozialversicherung {de(z['sv_summe']/z['abzuege']*100,0)} %"],
  scenes=[
    dict(id='s01', text='Von 3.000 Euro brutto bleiben dir 2.054 Euro. Rente 279, Krankenkasse 263, Pflege 72, Arbeitslosenversicherung 39 Euro. Und 293 Euro Lohnsteuer.',
         visual=dict(type='waterfall', title='GEHALT · KLASSE I · 2026', basis=BASIS_GEHALT, decimals=2, items=[
           dict(label='Brutto', value=3000, kind='start'), dict(label='Rente', value=z['sv_rv'], kind='minus'), dict(label='Kranken', value=z['sv_kv'], kind='minus'),
           dict(label='Pflege', value=z['sv_pv'], kind='minus'), dict(label='Arbeitslos', value=z['sv_av'], kind='minus'), dict(label='Lohnsteuer', value=z['lohnsteuer'], kind='minus'),
           dict(label='NETTO', value=z['netto'], kind='total')])),
    dict(id='s02', text='Zusammen 946 Euro, fast ein Drittel. Und gut zwei Drittel davon sind Sozialversicherung, nicht Steuer.',
         visual=dict(type='bignum', label='Abzüge zusammen', value=z['abzuege'], decimals=2, suffix=' €', tone='minus', sub=f"= {de(z['abzug_quote'],1)} % vom Brutto", note=f"davon {de(z['sv_summe']/z['abzuege']*100,0)} % Sozialversicherung")),
    dict(id='s03', text='Weg ist das Geld trotzdem nicht ganz: Daraus entstehen Rentenansprüche, Krankenversicherung und Schutz bei Arbeitslosigkeit.',
         visual=dict(type='list', title='Wofür die Sozialabgaben sind', items=['Rentenansprüche', 'Kranken- & Pflegeschutz', 'Arbeitslosengeld-Anspruch'])),
    dict(id='s04', text='Wie viel Prozent vom Brutto kommen bei dir an? Nur die Zahl, in die Kommentare.', visual=dict(type='cta', question='Wie viel % kommen bei dir an?', sub='Nur die Zahl')),
  ])

# ---------------- S02 · C ----------------
z = Z['S02']
E['S02'] = dict(id='S02', series='mythos', tag='Mythos-Akte #1', bauform='C',
  hook='„Mehr Brutto, weniger Netto?“ Falsch.',
  hooks=[('„Mehr Brutto, weniger Netto?“ Falsch.', 8), ('Gehaltserhöhung – und weniger Netto?', 8), ('100 € mehr brutto. Was bleibt?', 7), ('Lohnt sich die Gehaltserhöhung überhaupt?', 6), ('Höhere Steuerstufe = weniger Geld?', 7),
         ('Der Steuer-Mythos, den jeder glaubt.', 5), ('Nein, du rutschst nicht in die Falle.', 4), ('Warum dein Netto immer mitwächst.', 5), ('Steuerprogression in 30 Sekunden.', 3), ('Mehr verdienen lohnt sich nicht?', 6)],
  question='Welchen Geld-Mythos sollen wir als Nächstes nachrechnen?', sources=SRC_STEUER,
  rechenweg=[f"Netto bei 3.000 €: {eur(z['netto_3000'],2)}", f"Netto bei 3.100 €: {eur(z['netto_3100'],2)}", f"Plus netto: {eur(z['plus_netto'],2)} von 100 € brutto", f"Abgaben auf die Erhöhung: {de(z['grenzbelastung'],2)} %",
             'Ausnahme außerhalb des Lohns: wegfallende Sozialleistungen (Wohngeld, BAföG, Kinderzuschlag)'],
  scenes=[
    dict(id='s01', text='„Mehr Brutto, weniger Netto.“ Falsch. Zumindest beim Lohn.',
         visual=dict(type='myth', no='#1', myth='Durch eine Gehaltserhöhung hast du am Ende weniger Netto.', verdict='FALSCH', stampFirst=True, fact=f"+100 € brutto = +{eur(z['plus_netto'],2)} netto", factSize=72)),
    dict(id='s02', text='Beispiel: 3.000 auf 3.100 Euro brutto. Netto steigt um 56 Euro.',
         visual=dict(type='steps', title='Nachgerechnet', basis=BASIS_GEHALT, lines=[dict(t='Netto bei 3.000 €', v=eur(z['netto_3000'],2)), dict(t='Netto bei 3.100 €', v=eur(z['netto_3100'],2)), dict(t='Plus', v='+' + eur(z['plus_netto'],2), total=True, tone='plus')])),
    dict(id='s03', text='Der höhere Steuersatz gilt nur für die zusätzlichen Euros. Von den 100 Euro gehen 44 an Steuer und Sozialabgaben.',
         visual=dict(type='bignum', label='Abgaben auf die 100 € Erhöhung', value=z['grenzbelastung'], decimals=2, suffix=' %', tone='minus', sub=f"bei dir bleiben {eur(z['plus_netto'],2)}")),
    dict(id='s04', text='Knapp wird es nur, wenn dadurch Wohngeld oder BAföG wegfallen. Am Lohn selbst verlierst du nichts.',
         visual=dict(type='title', title='Ausnahme: wegfallende Sozialleistungen', size=80, note='nicht die Lohnsteuer')),
    dict(id='s05', text='Welchen Geld-Mythos sollen wir als Nächstes nachrechnen? Schreib ihn in die Kommentare.', visual=dict(type='cta', question='Welchen Mythos rechnen wir als Nächstes nach?')),
  ])

# ---------------- S03 · D ----------------
z = Z['S03']
E['S03'] = dict(id='S03', series='kaufkraft', tag='Damals vs. Heute', bauform='D',
  hook='Mindestlohn 2015–2025: +51 %. Real ein Drittel.',
  hooks=[('Mindestlohn 2015–2025: +51 %. Real ein Drittel.', 8), ('Mindestlohn +51 %. Real bleibt ein Drittel.', 7), ('Mindestlohn plus 51 %? Real nur plus 17 %.', 7), ('Der Mindestlohn ist kaum gestiegen?', 5), ('Plus 51 % – oder doch nicht?', 7),
         ('Wie viel mehr ist der Mindestlohn wirklich wert?', 6), ('Mindestlohn 2015 vs. 2025, nachgerechnet.', 5), ('Inflation frisst den Mindestlohn auf?', 6), ('Real ist es ein Drittel davon.', 5), ('12,82 € klingt nach viel. Ist es?', 6)],
  question='Was ist bei dir am stärksten teurer geworden?', sources=SRC_VPI + ['MiLoG / Mindestlohnanpassungsverordnungen (8,50 € 2015, 12,82 € 2025)', 'VPI 2015 = 94,5: Sekundärquelle [PRÜFEN Destatis-Tabelle 61111-0001]'],
  rechenweg=[f"Nominal: 12,82 ÷ 8,50 − 1 = +{de(z['nominal_plus'],1)} %", f"Preise: 121,9 ÷ 94,5 − 1 = +{de(z['preise_plus'],1)} %", f"8,50 € × 121,9 ÷ 94,5 = {eur(z['ml2015_in_preisen_2025'],2)} (in Preisen 2025)",
             f"Real: 12,82 ÷ {de(z['ml2015_in_preisen_2025'],2)} − 1 = +{de(z['real_plus'],1)} % (≈ ein Drittel von {de(z['nominal_plus'],1)} %)", 'Zeitraum 2015–2025 (letzte vollständige Jahreswerte)'],
  scenes=[
    dict(id='s01', text='Mindestlohn von 2015 bis 2025: plus 51 Prozent. Real bleibt davon ein Drittel.',
         visual=dict(type='compare', title='Mindestlohn 2015 → 2025', left=dict(label='2015', value=8.50, decimals=2, suffix=' €/h'), right=dict(label='2025', value=12.82, decimals=2, suffix=' €/h', dark=True), delta=f"+{de(z['nominal_plus'],1)} % nominal", deltaTone='plus')),
    dict(id='s02', text='Denn von 2015 bis 2025 sind die Verbraucherpreise um 29 Prozent gestiegen.',
         visual=dict(type='bignum', label='Verbraucherpreise 2015 → 2025', value=z['preise_plus'], decimals=1, prefix='+', suffix=' %', tone='minus', basis='VPI 2020 = 100: 2015 = 94,5 · 2025 = 121,9 (Destatis)')),
    dict(id='s03', text='Die 8,50 Euro von 2015 sind in Preisen von 2025 rund 10,96 Euro. Gegen 12,82 Euro bleibt real ein Plus von 17 Prozent.',
         visual=dict(type='compare', title='In Preisen von 2025', left=dict(label='2015 (umgerechnet)', value=z['ml2015_in_preisen_2025'], decimals=2, suffix=' €/h'), right=dict(label='2025', value=12.82, decimals=2, suffix=' €/h', dark=True),
                     delta=f"+{de(z['real_plus'],1)} % real", deltaTone='plus')),
    dict(id='s04', text='Real also gestiegen, aber viel weniger als die Schlagzeile. Wenn du nur die liest, siehst du nur das:',
         visual=dict(type='title', title='Schlagzeile ≠ Kaufkraft', size=96, note='Was ist bei dir am meisten teurer geworden?')),
  ])

# ---------------- S04 · D ----------------
z = Z['S04']
k25 = [[25 + j, w] for j, w in z['kurve25']]
k35 = [[35 + (j - 10), w] for j, w in z['kurve35']]
E['S04'] = dict(id='S04', series='wachstum', tag='Zinseszins-Uhr', bauform='D',
  hook='Nur 6.000 € weniger eingezahlt – 36.777 € weniger.',
  hooks=[('Nur 6.000 € weniger eingezahlt – 36.777 € weniger.', 8), ('„Zehn Jahre später anfangen ist egal.“', 6), ('Start mit 35 statt 25: 36.777 € weniger.', 7), ('Spätstarter müssen fast doppelt so viel sparen.', 7), ('50 € im Monat: 25 vs. 35.', 5),
         ('Zehn Jahre warten – was kostet das?', 7), ('Früh anfangen lohnt sich? Nachgerechnet.', 5), ('Der teuerste Fehler beim Sparen?', 4), ('Das Modell, das keiner zeigt.', 3), ('Mit 25 oder 35 – rate mal.', 5)],
  question='Mit wie vielen Jahren hast du angefangen?', sources=['Eigene Modellrechnung: monatl. Einzahlung am Monatsende, konformer Monatszins, ohne Kosten/Steuern/Inflation'],
  rechenweg=[f"Start 25 bis 67: 504 Monate × 50 € = {eur(z['start25_eingezahlt'])} → Modellwert {eur(z['start25_wert'],2)}", f"Start 35 bis 67: 384 Monate × 50 € = {eur(z['start35_eingezahlt'])} → {eur(z['start35_wert'],2)}",
             f"Differenz: {eur(z['differenz_wert'],2)} bei nur {eur(z['differenz_eingezahlt'])} weniger eingezahlt", f"Aufholrate Start 35: 50 € × {de(z['start25_wert'],2)} ÷ {de(z['start35_wert'],2)} = {eur(z['aufhol_rate_start35'],2)}/Monat", 'Annahme 5 % p. a. konstant – keine Garantie'],
  scenes=[
    dict(id='s01', text='Nur 6.000 Euro weniger eingezahlt. Aber 36.777 Euro weniger. Im Modell.',
         visual=dict(type='line', title='50 € im Monat bis 67', xTicks=[25, 35, 45, 55, 67], xLabel='Alter', basis='Modell: 5 % p. a. konstant · ohne Kosten, Steuern, Inflation · keine Garantie',
                     series=[dict(name='Start 35', color='muted', dash=True, points=k35), dict(name='Start 25', color='plus', fill=True, points=k25)])),
    dict(id='s02', text='Du legst 50 Euro im Monat zurück, bis 67, angenommen 5 Prozent im Jahr, keine Garantie. Startest du mit 25, stehen am Ende rund 83.000 Euro. Startest du mit 35, rund 46.000.',
         visual=dict(type='compare', left=dict(label='Start 25', value=z['start25_wert'], suffix=' €', sub='eingezahlt 25.200 €'), right=dict(label='Start 35', value=z['start35_wert'], suffix=' €', sub='eingezahlt 19.200 €', dark=True),
                     delta=f"−{eur(z['differenz_wert'])}", deltaTone='minus')),
    dict(id='s03', text='Um gleichzuziehen, müsstest du mit 35 fast 90 Euro im Monat zurücklegen statt 50. Zehn Jahre Vorsprung lassen sich nur mit mehr Geld aufholen.',
         visual=dict(type='bignum', label='Nötige Rate bei Start mit 35', value=z['aufhol_rate_start35'], decimals=2, suffix=' €', tone='minus', sub='pro Monat statt 50 € – für denselben Endwert')),
    dict(id='s04', text='Das Verrückte: Wer zehn Jahre später startet, hat',
         visual=dict(type='title', title='Zeit schlägt Betrag.', size=100, note='Mit wie vielen Jahren hast du angefangen?')),
  ])

# ---------------- S05 · A ----------------
z = Z['S05_azubi']
E['S05'] = dict(id='S05', series='wasserfall', tag='Azubi-Gehalt', bauform='A',
  hook='Azubi mit 1.100 € – null Lohnsteuer?',
  hooks=[('Azubi mit 1.100 € – null Lohnsteuer?', 8), ('Von 1.100 € Azubi-Gehalt bleiben 867 €.', 7), ('Warum Azubis meist keine Lohnsteuer zahlen.', 7), ('1.100 brutto. 233 € weg.', 6), ('Dein erster Gehaltszettel, nachgerechnet.', 6),
         ('Azubi-Gehalt: Was kommt wirklich an?', 7), ('Azubi? Das wird dir abgezogen.', 5), ('Lohnsteuer 0 € – trotzdem weniger Netto?', 7), ('So viel nimmt der Staat Azubis.', 3), ('Erste Ausbildungsvergütung? Schau das.', 4)],
  question='Was verdienst du in der Ausbildung?', sources=SRC_STEUER,
  rechenweg=[f"Brutto 1.100 €", f"− RV {eur(z['sv_rv'],2)} − AV {eur(z['sv_av'],2)} − KV {eur(z['sv_kv'],2)} − PV {eur(z['sv_pv'],2)} (unter 23: kein Kinderlosenzuschlag)",
             f"Lohnsteuer: zu versteuerndes Einkommen ca. {eur(z['zve'])} im Jahr < Grundfreibetrag 12.348 € → 0 €", f"= Netto {eur(z['netto'],2)}"],
  scenes=[
    dict(id='s01', text='Azubi mit 1.100 Euro brutto: null Lohnsteuer. Trotzdem kommen nur 867 Euro an.',
         visual=dict(type='waterfall', title='AUSBILDUNG · KLASSE I · 2026', basis='Modell 2026 · unter 23 · Klasse I · ohne Kirchensteuer · Ø-Zusatzbeitrag 2,9 %', decimals=2, items=[
           dict(label='Brutto', value=1100, kind='start'), dict(label='Rente', value=z['sv_rv'], kind='minus'), dict(label='Kranken', value=z['sv_kv'], kind='minus'),
           dict(label='Pflege', value=z['sv_pv'], kind='minus'), dict(label='Arbeitslos', value=z['sv_av'], kind='minus'), dict(label='Lohnsteuer', value=0, kind='minus'), dict(label='NETTO', value=z['netto'], kind='total')])),
    dict(id='s02', text='Warum keine Steuer? Aufs Jahr gerechnet liegt dein zu versteuerndes Einkommen bei gut 9.000 Euro. Steuerfrei sind bis 12.348 Euro.',
         visual=dict(type='compare', left=dict(label='Dein zvE (Jahr, Modell)', value=int(z['zve']), suffix=' €'), right=dict(label='Grundfreibetrag 2026', value=12348, suffix=' €', dark=True), delta='→ 0 € Lohnsteuer', deltaTone='plus')),
    dict(id='s03', text='Abgezogen werden also nur Sozialversicherungen, zusammen 21 Prozent. Ab 23 und ohne Kinder kommt ein kleiner Pflegezuschlag dazu.',
         visual=dict(type='bignum', label='Abzüge gesamt', value=1100 - z['netto'], decimals=2, suffix=' €', tone='minus', sub=f"= {de(z['abzug_quote'],1)} % vom Brutto", note='ab 23, kinderlos: +0,6 % Pflege')),
    dict(id='s04', text='Was verdienst du in der Ausbildung, und in welchem Beruf? Schreib es in die Kommentare.', visual=dict(type='cta', question='Was verdienst du in der Ausbildung?', sub='Beruf + Betrag')),
  ])

# ---------------- S06 · C (HALB WAHR) ----------------
z = Z['S06']; q = Z['S06_quoten']
E['S06'] = dict(id='S06', series='mythos', tag='Mythos-Akte #2', bauform='C',
  hook='Wird Weihnachtsgeld höher besteuert?',
  hooks=[('Wird Weihnachtsgeld höher besteuert?', 8), ('Von 1.500 € Weihnachtsgeld bleiben 844 €.', 7), ('Warum dein Weihnachtsgeld so klein wirkt.', 7), ('Weihnachtsgeld: 44 % weg?', 6), ('„Weihnachtsgeld wird fast komplett weggesteuert.“', 5),
         ('Das passiert mit deinem Weihnachtsgeld.', 5), ('Weihnachtsgeld nachgerechnet.', 4), ('Der Staat feiert mit.', 3), ('Weniger als die Hälfte bleibt? Falsch.', 5), ('1.500 € Bonus – rate mal, was bleibt.', 6)],
  question='Mehr oder weniger als die Hälfte vom Weihnachtsgeld bekommen?', sources=SRC_STEUER + ['§ 39b Abs. 3 EStG (sonstige Bezüge, Jahreslohnsteuer-Prinzip)'],
  rechenweg=[f"Lohnsteuer auf WG = LSt(37.500 €) − LSt(36.000 €) = {eur(z['lohnsteuer'])}", f"Sozialabgaben 21,75 % von 1.500 € = {eur(z['sv'],2)}", f"Netto: 1.500 − {eur(z['lohnsteuer'])} − {eur(z['sv'],2)} = {eur(z['netto'],2)} ({de(z['netto_quote'],1)} %)",
             f"Lohnsteuer-Satz auf das WG: {de(q['grenz'],1)} % (effektiv) vs. Durchschnitt auf das Gehalt: {de(q['durchschnitt'],1)} %"],
  scenes=[
    dict(id='s01', text='Wird Weihnachtsgeld höher besteuert? Halb wahr. Von 1.500 Euro bleiben dir rund 844 Euro.',
         visual=dict(type='myth', no='#2', myth='Weihnachtsgeld wird höher besteuert.', verdict='HALB WAHR', stampFirst=True, fact=f"Von 1.500 € bleiben {eur(z['netto'],2)} ({de(z['netto_quote'],0)} %)", factSize=64)),
    dict(id='s02', text='Lohnsteuer 330 Euro, Sozialabgaben 326 Euro. Beispiel: 3.000 Euro im Monat, Steuerklasse eins.',
         visual=dict(type='waterfall', title='WEIHNACHTSGELD', basis='Modell 2026 · Klasse I · kinderlos · ohne KiSt · Jahresbrutto 36.000 €', decimals=2, items=[
           dict(label='Weihnachtsgeld', value=1500, kind='start'), dict(label='Lohnsteuer', value=z['lohnsteuer'], kind='minus'), dict(label='Sozialabgaben', value=z['sv'], kind='minus'), dict(label='NETTO', value=z['netto'], kind='total')])),
    dict(id='s03', text='Wahr ist: Auf die Extra-Zahlung fallen hier 22 Prozent Lohnsteuer, auf dein normales Gehalt im Schnitt nur knapp 10. Das fühlt sich nach Strafe an.',
         visual=dict(type='steps', title='Der wahre Teil', lines=[dict(t='Lohnsteuer aufs Gehalt (Ø)', v=f"{de(q['durchschnitt'],1)} %"), dict(t='Lohnsteuer aufs Weihnachtsgeld', v=f"{de(q['grenz'],1)} %", tone='minus', total=True)])),
    dict(id='s04', text='Falsch ist: Es gibt keinen Sondertarif. Es ist dieselbe Progression wie bei jeder Gehaltserhöhung aus Mythos-Akte eins. Mehr Netto hast du trotzdem.',
         visual=dict(type='title', title='Kein Sondertarif. Nur Progression.', size=92, note='gleiche Regel wie bei jeder Erhöhung')),
    dict(id='s05', text='Hast du mehr oder weniger als die Hälfte rausbekommen? Schreib es in die Kommentare.', visual=dict(type='cta', question='Mehr oder weniger als die Hälfte?')),
  ])

# ---------------- S07 · D ----------------
z = Z['S07']
E['S07'] = dict(id='S07', series='wachstum', tag='Zinseszins-Uhr', bauform='D',
  hook='10 Jahre bringen mehr Zinsen als 30.',
  hooks=[('10 Jahre bringen mehr Zinsen als 30.', 8), ('48.000 € eingezahlt, 148.252 € im Modell?', 7), ('100 € im Monat. 40 Jahre. Rate mal.', 6), ('Woher kommen 100.000 € extra?', 7), ('2 % oder 5 %: 75.000 € Unterschied.', 7),
         ('So rechnet Zinseszins wirklich.', 4), ('Die letzten 10 Jahre zählen am meisten.', 7), ('Was 100 € im Monat werden könnten.', 5), ('Der Zinseszins-Effekt in Zahlen.', 4), ('Warum am Ende alles schneller geht.', 5)],
  question='Wie viele Jahre hast du noch bis 67?', sources=['Eigene Modellrechnung (s. Rechenweg)', 'Inflationsannahme 2 % = EZB-Zielwert'],
  rechenweg=[f"Einzahlung: 480 Monate × 100 € = {eur(z['eingezahlt'])}", f"Modellwert bei 5 % p. a.: {eur(z['wert'],2)} → Zinsen gesamt {eur(z['zinsen'],2)}",
             f"Zinsen Jahr 1–30: Wert(30) − Einzahlungen(30) = {eur(z['zinsen_j1_30'],2)}", f"Zinsen Jahr 31–40: Zuwachs − Einzahlungen = {eur(z['zinsen_j31_40'],2)}",
             f"5 %-Wert in heutiger Kaufkraft (2 % Inflation): {eur(z['wert'],2)} ÷ 1,02^40 = {eur(z['wert_heutige_kaufkraft_2pct'],2)}", DISC_SPAR],
  scenes=[
    dict(id='s01', text='Zehn Jahre bringen mehr Zinsen als dreißig. Im Modell.',
         visual=dict(type='line', title='100 € im Monat, 5 %-Modell', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: 5 % p. a. konstant · ohne Kosten & Steuern · keine Garantie',
                     series=[dict(name='Eingezahlt', color='muted', dash=True, points=z['eing']), dict(name='Modellwert', color='plus', fill=True, points=z['kurve'])])),
    dict(id='s02', text='Du legst 40 Jahre lang 100 Euro im Monat zurück, angenommen 5 Prozent, keine Garantie. In den ersten 30 Jahren entstehen rund 45.500 Euro Zinsen. In den letzten zehn fast 55.000.',
         visual=dict(type='bars', title='Zinsen im Modell', suffix=' €', decimals=0, items=[dict(label='Jahr 1–30', value=z['zinsen_j1_30']), dict(label='Jahr 31–40', value=z['zinsen_j31_40'], highlight=True)])),
    dict(id='s03', text='Aus 48.000 Euro werden so 148.252. Bei 2 Prozent Inflation sind das in heutiger Kaufkraft etwa 67.000 Euro.',
         visual=dict(type='compare', left=dict(label='Modellwert in 40 Jahren', value=z['wert'], suffix=' €'), right=dict(label='in heutiger Kaufkraft', value=z['wert_heutige_kaufkraft_2pct'], suffix=' €', dark=True), delta='Inflation 2 % p. a. angenommen', deltaTone='minus')),
    dict(id='s04', text='Die letzten Jahre bekommst du aber nur, wenn du früh anfängst. Zeit ist der Hebel. Oder anders gesagt:',
         visual=dict(type='title', title='Zeit ist der Hebel.', size=100, note='Wie viele Jahre hast du noch bis 67?')),
  ])

# ---------------- S08 · B ----------------
z = Z['S08']
E['S08'] = dict(id='S08', series='kaufkraft', tag='Damals vs. Heute', bauform='B',
  hook='Schätz: Was sind 1.000 € von 2020 wert?',
  hooks=[('Schätz: Was sind 1.000 € von 2020 wert?', 8), ('Deine 1.000 € von 2020 sind nur noch 820 € wert.', 7), ('1.000 € von 2020: 180 € Kaufkraft weg.', 7), ('Seit 2020 ist alles 21,9 % teurer.', 6), ('Was 2020 1.000 € kostete, kostet jetzt 1.219 €.', 6),
         ('Wie viel ist dein Geld noch wert?', 5), ('5 Jahre Inflation, nachgerechnet.', 4), ('Dein Erspartes schrumpft. So viel.', 5), ('Kaufkraft-Check: 2020 vs. 2025.', 4), ('Rate: Was sind 1.000 € heute wert?', 7)],
  question='Was hast du geschätzt?', sources=SRC_VPI,
  rechenweg=['Kaufkraft = Betrag × Index alt ÷ Index neu', f"1.000 € × 100 ÷ 121,9 = {eur(z['wert'],2)}", 'Umgekehrt: 1.000 € × 121,9 ÷ 100 = 1.219 €', 'Stand: Jahresdurchschnitt 2025 · Durchschnitts-Warenkorb, deiner kann abweichen'],
  scenes=[
    dict(id='s01', text='Schätz mal: Was sind 1.000 Euro von 2020 wert? Gemeint: in Preisen von 2025. Drei Sekunden.', minSec=6.2, tail=3.0,
         visual=dict(type='title', kicker='SCHÄTZ MAL', title='1.000 € von 2020 = ? €', size=110, sub='in Preisen von 2025', countdown=3)),
    dict(id='s02', text='820 Euro. Fast ein Fünftel weniger Kaufkraft in nur fünf Jahren.',
         visual=dict(type='bignum', label='Kaufkraft von 1.000 € (2020)', value=z['wert'], decimals=2, suffix=' €', tone='minus', sub='Stand: Preise 2025 · −18 %')),
    dict(id='s03', text='Jedes Jahr ein Stück weniger. Am stärksten 2022 und 2023, mit 6,9 und 5,9 Prozent Inflation.',
         visual=dict(type='bars', title='Was 1.000 € von 2020 wert sind', suffix=' €', max=1000, basis='VPI 2020 = 100 (Destatis): 2021 103,1 · 2022 110,2 · 2023 116,7 · 2024 119,3 · 2025 121,9',
                     items=[dict(label=y, value=v, highlight=(y == '2025')) for y, v in z['wert_reihe'].items()])),
    dict(id='s04', text='Die Rechnung: 1.000 mal 100, geteilt durch 121,9. Das gilt für den Durchschnitts-Warenkorb, deiner kann abweichen.',
         visual=dict(type='steps', title='Rechenweg', lines=[dict(t='Betrag 2020', v='1.000 €'), dict(t='× Index 2020', v='100,0'), dict(t='÷ Index 2025', v='121,9'), dict(t='= Kaufkraft', v=eur(z['wert'],2), total=True, tone='minus')])),
    dict(id='s05', text='Was hast du geschätzt? Lag deine Zahl drüber oder drunter?', visual=dict(type='cta', question='Was hast du geschätzt?')),
  ])

# ---------------- S09 · C (JEIN) ----------------
z = Z['S09']
E['S09'] = dict(id='S09', series='mythos', tag='Mythos-Akte #3', bauform='C',
  hook='„25 € im Monat bringen nichts.“ Jein.',
  hooks=[('„25 € im Monat bringen nichts.“ Jein.', 8), ('25 € im Monat: Was real übrig bleibt.', 7), ('Kleine Beträge lohnen sich nicht?', 7), ('Zurücklegen erst ab 100 €?', 6), ('Zu wenig Geld zum Zurücklegen?', 6),
         ('Der Mythos mit den 25 €.', 4), ('25 € – was daraus werden kann.', 5), ('Kleingeld nachgerechnet.', 3), ('Lohnen sich 25 € überhaupt?', 6), ('12.000 € rein. Was kommt raus?', 6)],
  question='Was hält dich vom Zurücklegen ab?', sources=['Eigene Modellrechnung (s. Rechenweg)', 'Inflationsannahme 2 % = EZB-Zielwert'],
  rechenweg=[f"25 € × 480 Monate = {eur(z['eingezahlt'])} eingezahlt (nominal)", f"Einzahlungen in heutiger Kaufkraft (2 % Inflation): {eur(z['eingezahlt_real_2pct'],2)}",
             f"Modellwert 2 % p. a.: {eur(z['wert_2pct'],2)} → real {eur(z['eingezahlt_real_2pct'],2)} = genau die realen Einzahlungen (Zins = Inflation)",
             f"Modellwert 5 % p. a.: {eur(z['wert'],2)} → real {eur(z['wert_real_2pct'],2)} = Faktor {de(z['real_faktor_5pct'],2)} auf die realen Einzahlungen", DISC_SPAR],
  scenes=[
    dict(id='s01', text='„25 Euro im Monat bringen nichts.“ Jein. Es hängt an einer einzigen Zahl.',
         visual=dict(type='myth', no='#3', myth='Mit 25 € im Monat bringt Zurücklegen nichts.', verdict='JEIN', stampFirst=True, fact='Entscheidend: Zins minus Inflation', factSize=64)),
    dict(id='s02', text='Du legst 40 Jahre lang 25 Euro im Monat zurück, zusammen 12.000 Euro. Bei angenommenen 2 Prozent im Jahr werden gut 18.000 daraus, bei 5 Prozent rund 37.000. Keine Garantie.',
         visual=dict(type='steps', title='25 € × 40 Jahre (Modell)', basis='Zins konstant · ohne Kosten & Steuern · keine Garantie', lines=[dict(t='eingezahlt', v='12.000 €'), dict(t='bei 2 % p. a.', v=eur(z['wert_2pct'])), dict(t='bei 5 % p. a.', v=eur(z['wert']), total=True, tone='plus')])),
    dict(id='s03', text='Jetzt mit 2 Prozent Inflation, alles in heutiger Kaufkraft. Bei 2 Prozent Zins hast du real genau das, was du eingezahlt hast. Kein Plus. Bei 5 Prozent etwa doppelt so viel, wie du real eingezahlt hast.',
         visual=dict(type='bars', title='In heutiger Kaufkraft (2 % Inflation)', suffix=' €', decimals=0, items=[dict(label='eingezahlt (real)', value=z['eingezahlt_real_2pct']), dict(label='Modell 2 %', value=round(z['wert_2pct'] / 1.02 ** 40, 2)), dict(label='Modell 5 %', value=z['wert_real_2pct'], highlight=True)])),
    dict(id='s04', text='Also: Kleine Beträge wirken genauso wie große, prozentual. Ob real etwas übrig bleibt, entscheidet der Zins nach Inflation.',
         visual=dict(type='title', title='Nicht der Betrag entscheidet. Zins minus Inflation.', size=80)),
    dict(id='s05', text='Was hält dich vom Zurücklegen ab? Ehrliche Antworten in die Kommentare.', visual=dict(type='cta', question='Was hält dich vom Zurücklegen ab?')),
  ])

# ---------------- S10 · A ----------------
z = Z['S10_geschenk']
E['S10'] = dict(id='S10', series='kaufkraft', tag='Damals vs. Heute', bauform='A',
  hook='Oma schenkt immer noch 50 €? Rechne nach.',
  hooks=[('Oma schenkt immer noch 50 €? Rechne nach.', 8), ('Dein 50-€-Geschenk von 2015 wäre 2025 64,50 €.', 7), ('50 € von 2015 = 38,76 € im Jahr 2025.', 6), ('Das Geldgeschenk schrumpft jedes Jahr.', 6), ('Warum 50 € nicht mehr 50 € sind.', 6),
         ('Weihnachtsgeld vom Patenonkel, nachgerechnet.', 4), ('50 € unterm Baum – wie viel wert?', 6), ('Inflation unterm Weihnachtsbaum.', 5), ('Gleiches Geschenk, weniger wert.', 6), ('Schätz: Was sind 50 € von 2015 wert?', 6)],
  question='Wie viel gibt es bei euch zu Weihnachten?', sources=SRC_VPI + ['VPI 2015 = 94,5 (Basis 2020 = 100), Sekundärquelle → docs/recherche-vpi-zinsen.md [PRÜFEN]'],
  rechenweg=[f"Gleiche Kaufkraft: 50 € × 121,9 ÷ 94,5 = {eur(z['noetig_2025'],2)}", f"Wert der 50 € in Preisen von 2015: 50 € × 94,5 ÷ 121,9 = {eur(z['wert_2015er_50_heute'],2)}", 'Vergleichsjahr: Jahresdurchschnitt 2025 (letzter vollständiger Wert)'],
  scenes=[
    dict(id='s01', text='Oma schenkt immer noch 50 Euro? Für dieselbe Kaufkraft wie 2015 müssten es 2025 schon 64,50 sein.',
         visual=dict(type='compare', title='Gleiche Kaufkraft', left=dict(label='2015', value=50, suffix=' €', sub='im Umschlag'), right=dict(label='2025 nötig', value=z['noetig_2025'], decimals=2, suffix=' €', dark=True), delta='+29 % Preise', deltaTone='minus')),
    dict(id='s02', text='Andersrum: Deine 50 Euro kaufen 2025 nur noch so viel wie knapp 39 Euro im Jahr 2015. Rund 11 Euro sind einfach weg.',
         visual=dict(type='bignum', label='50 € (2025) in Preisen von 2015', value=z['wert_2015er_50_heute'], decimals=2, suffix=' €', tone='minus', basis='VPI 2020 = 100: 2015 = 94,5 · 2025 = 121,9')),
    dict(id='s03', text='Die Formel für jedes Geschenk: Betrag mal Index neu, geteilt durch Index alt. Die Indexwerte veröffentlicht das Statistische Bundesamt.',
         visual=dict(type='steps', title='Selbst nachrechnen', lines=[dict(t='Betrag damals', v='50 €'), dict(t='× Index 2025', v='121,9'), dict(t='÷ Index 2015', v='94,5'), dict(t='= nötig 2025', v=eur(z['noetig_2025'],2), total=True)])),
    dict(id='s04', text='Wie viel gibt es bei euch zu Weihnachten, und seit wann gleich viel? Frohe Feiertage.', visual=dict(type='cta', question='Seit wann gibt es gleich viel?', sub='Frohe Feiertage')),
  ])

# ---------------- S11 · D ----------------
z = Z['S11']
E['S11'] = dict(id='S11', series='kaufkraft', tag='72er-Regel', bauform='D',
  hook='2,6 % klingen klein. Sind sie nicht.',
  hooks=[('2,6 % klingen klein. Sind sie nicht.', 8), ('„Inflation von 2,6 % ist harmlos.“', 6), ('In 27 Jahren ist deine Kaufkraft halbiert.', 7), ('Die 72er-Regel in 30 Sekunden.', 5), ('72 geteilt durch Inflation – rechne mit.', 6),
         ('Wann halbiert sich deine Kaufkraft?', 7), ('Eine Rechnung für den Kopf: die 72.', 5), ('So schnell schrumpft Kaufkraft.', 6), ('Der Trick mit der Zahl 72.', 6), ('Inflation über 30 Jahre, nachgerechnet.', 4)],
  question='Kanntest du die 72er-Regel?', sources=['Inflation Nov. 2026: 2,6 % (Destatis, vorläufig) [PRÜFEN endgültiger Wert 10.12.]', 'EZB-Inflationsziel: 2 % mittelfristig', 'Mathematik: exakt ln 2 ÷ ln(1 + r)'],
  rechenweg=[f"72 ÷ 2,6 = {de(z['halbierung_inflation_2_6']['regel'],1)} Jahre (Faustregel) · exakt ln 2 ÷ ln 1,026 = {de(z['halbierung_inflation_2_6']['exakt'],1)} Jahre", f"72 ÷ 2 = 36 Jahre (exakt {de(z['ezb_ziel_2'],1)})", 'Annahme: Rate bleibt konstant'],
  scenes=[
    dict(id='s01', text='2,6 Prozent Inflation klingen klein. Sind sie nicht.',
         visual=dict(type='line', title='Kaufkraft von 100 €', xTicks=[0, 10, 20, 27, 40], xLabel='Jahre', unit='€', yMax=100, basis='Inflation 2,6 % p. a. konstant angenommen (Nov. 2026, Destatis, vorläufig)',
                     series=[dict(name='Kaufkraft', color='minus', fill=True, points=z['kurve_kaufkraft'])])),
    dict(id='s02', text='Rechne mit der 72er-Regel: 72 geteilt durch 2,6 ergibt knapp 28. Exakt gerechnet sind es 27 Jahre, bis sich die Kaufkraft deines Geldes halbiert. Wenn die Rate so bleibt.',
         visual=dict(type='steps', title='72 ÷ Prozent = Jahre', lines=[dict(t='Faustregel 72 ÷ 2,6', v=f"{de(z['halbierung_inflation_2_6']['regel'],1)} J."), dict(t='exakt gerechnet', v=f"{de(z['halbierung_inflation_2_6']['exakt'],1)} J.", total=True, tone='minus')])),
    dict(id='s03', text='Selbst beim EZB-Ziel von 2 Prozent sind es 35 Jahre. Heißt für dich: Bis zur Rente halbiert sich die Kaufkraft mindestens einmal.',
         visual=dict(type='bignum', label='Halbierung bei 2 % Inflation (EZB-Ziel)', value=z['ezb_ziel_2'], suffix=' Jahre', tone='minus', sub='72 ÷ 2 = 36 (Faustregel)')),
    dict(id='s04', text='Merk dir die 72. Und den Satz:',
         visual=dict(type='title', title='72 ÷ Prozent = Jahre', size=104, note='Kanntest du die Regel?')),
  ])

# ---------------- S12 · A ----------------
z = Z['S12']
E['S12'] = dict(id='S12', series='wasserfall', tag='Minijob 2027', bauform='A',
  hook='Ab Januar: 30 € mehr im Minijob.',
  hooks=[('Ab Januar: 30 € mehr im Minijob.', 8), ('Minijob-Grenze steigt auf 633 €.', 7), ('Mindestlohn 14,60 €: 121 € mehr im Monat.', 7), ('633 € Minijob – und 23 € für die Rente?', 7), ('Neues Jahr, neuer Minijob-Zettel.', 5),
         ('Warum genau 633 €?', 6), ('Was du ab Januar mehr bekommst.', 5), ('Minijob 2027, nachgerechnet.', 4), ('Im Minijob Rentenbeitrag zahlen?', 6), ('Dein Minijob ab Januar.', 4)],
  question='Minijob, Midijob oder Vollzeit?', sources=['5. Mindestlohnanpassungsverordnung (14,60 € ab 01.01.2027)', '§ 8 Abs. 1a SGB IV (Minijob-Grenze = Mindestlohn × 130 ÷ 3)', '§ 6 Abs. 1b SGB VI (RV-Pflicht im Minijob, Befreiung auf Antrag); RV-Eigenanteil 3,6 % (18,6 % − 15 % AG-Pauschale; 18,6 % für 2027 laut Rentenversicherungsbericht 2026)'],
  rechenweg=[f"Minijob: 14,60 × 130 ÷ 3 = {de(Z['S10']['rechnung'],2)} → aufgerundet 633 € (2026: 603 €)", f"RV-Eigenanteil: 633 € × 3,6 % = {eur(z['minijob_rv_eigenanteil'],2)} → netto {eur(z['minijob_netto_mit_rv'],2)}",
             f"Mindestlohn Vollzeit: (14,60 − 13,90) × 40 h × 52 ÷ 12 = {eur(z['mindestlohn_plus_monat_40h'],2)} brutto mehr/Monat"],
  check_before_upload='RV-Beitragssatz 2027 = 18,6 % laut Rentenversicherungsbericht 2026 (Kabinett 18.11.2026) – Verordnung bestätigen; bis 31.12.2026 posten. Status Steuerreform 2027 nur im angepinnten Kommentar pflegen.',
  scenes=[
    dict(id='s01', text='Ab Januar: 30 Euro mehr im Minijob. Die Grenze steigt auf 633 Euro. Davon gehen knapp 23 Euro in die Rente, außer du lässt dich befreien.',
         visual=dict(type='waterfall', title='MINIJOB · JAN 2027', basis='Rentenversicherungspflicht mit Befreiungsmöglichkeit · AG zahlt Pauschalen extra', decimals=2, items=[
           dict(label='Minijob-Lohn', value=633, kind='start'), dict(label='Rente 3,6 %', value=z['minijob_rv_eigenanteil'], kind='minus'), dict(label='AUSZAHLUNG', value=z['minijob_netto_mit_rv'], kind='total')])),
    dict(id='s02', text='Die Grenze hängt am Mindestlohn: 14,60 Euro mal 130, geteilt durch 3, aufgerundet. Macht 633 Euro.',
         visual=dict(type='steps', title='Minijob-Formel', basis='§ 8 Abs. 1a SGB IV · Mindestlohn 2027: 14,60 €', lines=[dict(t='Mindestlohn 2027', v='14,60 €'), dict(t='× 130 ÷ 3', v=de(Z['S10']['rechnung'],2) + ' €'), dict(t='aufgerundet', v='633 €', total=True, tone='plus')])),
    dict(id='s03', text='Der Mindestlohn steigt von 13,90 auf 14,60 Euro. In Vollzeit sind das rund 121 Euro mehr brutto im Monat.',
         visual=dict(type='bignum', label='Mindestlohn Vollzeit (40 h): mehr pro Monat', value=z['mindestlohn_plus_monat_40h'], decimals=2, prefix='+', suffix=' €', tone='plus', sub='brutto · 13,90 € → 14,60 €')),
    dict(id='s04', text='Minijob, Midijob oder Vollzeit? Schreib, was du hast.', visual=dict(type='cta', question='Minijob, Midijob oder Vollzeit?', sub='Schreib, was du hast')),
  ])

os.makedirs(os.path.join(ROOT, 'md'), exist_ok=True)
for k, e in E.items():
    e['format'] = 'short'
    json.dump(e, open(os.path.join(ROOT, 'episodes', f'{k}.json'), 'w'), ensure_ascii=False, indent=1)
    best = (e['hook'], dict(e['hooks']).get(e['hook'], '?'))
    reserve = [h for h, _ in sorted(e['hooks'], key=lambda h: -h[1]) if h != e['hook']][:2]
    words = sum(len(s['text'].split()) for s in e['scenes'])
    md = [f"# {k} · {e['tag']}", '', f"**Serie:** {e['series']} · **Wörter:** {words} (≈ {words/2.5:.0f} s bei 150 W/Min, {words/2.9:.0f} s bei 175 W/Min)", '',
          f"**Bauform:** {e['bauform']} – {BAUFORM[e['bauform']]}", '', f"**Hook (gewählt):** {best[0]}", f"**A/B-Reserve:** {' | '.join(reserve)}", '', '## Szenen', '| # | Sprechtext | Bild |', '|---|---|---|']
    for s in e['scenes']:
        v = s['visual']; desc = v['type'] + ': ' + ', '.join(str(v.get(x)) for x in ('title', 'label', 'myth', 'question') if v.get(x))
        md.append(f"| {s['id']} | {s['text']} | {desc}{' · Annahmen: ' + v['basis'] if v.get('basis') else ''} |")
    md += ['', f"**Outro-Frage:** {e['question']}", '', '## Rechenweg (aus scripts/calc)', *[f"- {r}" for r in e['rechenweg']], '', '## Quellen', *[f"- {q}" for q in e['sources']], '',
           '## Hook-Varianten (Ersteinschätzung 1–10, nach 48 h durch Swipe-Rate ersetzen)', *[f"- {h} ({sc}/10)" for h, sc in sorted(e['hooks'], key=lambda h: -h[1])]]
    if e.get('check_before_upload'):
        md += ['', f"**⚠ Vor Upload prüfen:** {e['check_before_upload']}"]
    md += ['', '_Untertitel: automatisch aus dem Sprechtext (scripts/build_props.py). Keine Anlageberatung. Modellrechnung._']
    open(os.path.join(ROOT, 'md', f'{k}.md'), 'w').write('\n'.join(md) + '\n')
    print(k, words, 'Wörter', best[0])
