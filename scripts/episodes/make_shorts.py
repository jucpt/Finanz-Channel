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

# ---------------- S01 ----------------
z = Z['S01']
E['S01'] = dict(id='S01', format='short', series='wasserfall', tag='Brutto → Netto',
  hooks=[('Von 3.000 € brutto bleiben dir 2.065 €.', 9), ('3.000 brutto. 935 € sind weg.', 8), ('Wo sind 935 € deines Gehalts?', 7), ('Ein Drittel vom Brutto ist weg?', 6), ('Brutto 3.000. Was kommt an?', 6),
         ('Dein Gehaltszettel, nachgerechnet.', 4), ('So wenig bleibt von 3.000 brutto.', 6), ('935 € Abzüge – wofür eigentlich?', 7), ('Netto ist nicht Brutto. Hier ist der Unterschied.', 3), ('Rate mal: Was bleibt von 3.000 €?', 7)],
  question='Hättest du mehr oder weniger geschätzt?',
  sources=SRC_STEUER,
  rechenweg=[f"Brutto {eur(3000)}", f"− Rentenversicherung 9,3 %: {eur(z['sv_rv'])}", f"− Arbeitslosenvers. 1,3 %: {eur(z['sv_av'])}", f"− Krankenvers. 7,3 % + 1,45 %: {eur(z['sv_kv'])}",
             f"− Pflegevers. 1,8 % + 0,6 % (kinderlos): {eur(z['sv_pv'])}", f"− Lohnsteuer (Modell § 32a, Vorsorgepauschale): {eur(z['lohnsteuer'])}", f"= Netto {eur(z['netto'])}"],
  scenes=[
    dict(id='s01', text='Von 3.000 Euro brutto bleiben dir 2.065 Euro. Wo ist der Rest?', visual=dict(type='title', kicker='BRUTTO 3.000 €', title='Netto bleiben 2.065 €.', sub='Wo sind die anderen 935 €?')),
    dict(id='s02', text=f"Rentenversicherung: 279 Euro. Kranken- und Pflegeversicherung: 334,50. Arbeitslosenversicherung: 39. Und Lohnsteuer: 282,50 Euro.",
         visual=dict(type='waterfall', title='GEHALT DEZ 2026 · KLASSE I', basis=BASIS_GEHALT, items=[
           dict(label='Brutto', value=3000, kind='start'), dict(label='Rente', value=z['sv_rv'], kind='minus'), dict(label='Arbeitslos', value=z['sv_av'], kind='minus'),
           dict(label='Kranken', value=z['sv_kv'], kind='minus'), dict(label='Pflege', value=z['sv_pv'], kind='minus'), dict(label='Lohnsteuer', value=z['lohnsteuer'], kind='minus'),
           dict(label='NETTO', value=z['netto'], kind='total')], decimals=2)),
    dict(id='s03', text='Zusammen 935 Euro, fast ein Drittel. Gut zwei Drittel davon sind Sozialversicherung, nicht Steuer.',
         visual=dict(type='bignum', label='Abzüge zusammen', value=z['abzuege'], suffix=' €', tone='minus', sub=f"= {de(z['abzug_quote'],1)} % vom Brutto", note='davon 70 % Sozialversicherung')),
    dict(id='s04', text='Weg ist das Geld trotzdem nicht ganz: Davon entstehen Rentenansprüche, Krankenversicherung und Schutz bei Arbeitslosigkeit.',
         visual=dict(type='list', title='Wofür die Sozialabgaben sind', items=['Rentenansprüche', 'Kranken- & Pflegeschutz', 'Arbeitslosengeld-Anspruch'])),
    dict(id='s05', text='Hättest du mehr oder weniger geschätzt? Jeden Euro nachgerechnet gibt es Sonntag im Langvideo.', visual=dict(type='cta', question='Mehr oder weniger geschätzt?', sub='Ganzes Gehalt: Langvideo Sonntag')),
  ])

# ---------------- S02 ----------------
z = Z['S02']
E['S02'] = dict(id='S02', format='short', series='mythos', tag='Mythos-Akte #1',
  hooks=[('„Mehr Brutto bringt weniger Netto.“ Nachgerechnet.', 9), ('Gehaltserhöhung – und weniger Netto?', 8), ('100 € mehr brutto. Was bleibt?', 7), ('Lohnt sich die Gehaltserhöhung überhaupt?', 6), ('Höhere Steuerstufe = weniger Geld?', 7),
         ('Der Steuer-Mythos, den jeder glaubt.', 5), ('Nein, du rutschst nicht in die Falle.', 4), ('Warum dein Netto immer mitwächst.', 5), ('Steuerprogression in 30 Sekunden.', 3), ('Mehr verdienen kann sich nicht lohnen?', 6)],
  question='Welchen Geld-Mythos sollen wir als Nächstes nachrechnen?', sources=SRC_STEUER,
  rechenweg=[f"Netto bei 3.000 €: {eur(z['netto_3000'],2)}", f"Netto bei 3.100 €: {eur(z['netto_3100'],2)}", f"Plus netto: {eur(z['plus_netto'],2)} von 100 € brutto", f"Abgaben auf die Erhöhung: {de(z['grenzbelastung'],2)} %"],
  scenes=[
    dict(id='s01', text='„Mehr Brutto bringt weniger Netto.“ Hört man ständig. Nachgerechnet.', visual=dict(type='title', kicker='MYTHOS-AKTE #1', title='„Mehr Brutto bringt weniger Netto.“', size=96)),
    dict(id='s02', text=f"Falsch, zumindest beim Lohn. Beispiel: 3.000 auf 3.100 Euro brutto. Netto steigt um 56,83 Euro.",
         visual=dict(type='myth', no='#1', myth='Durch eine Gehaltserhöhung hast du am Ende weniger Netto.', verdict='FALSCH', fact=f"+100 € brutto = +{eur(z['plus_netto'],2)} netto", factSize=72, note='Ausnahme: wegfallende Sozialleistungen (z. B. Wohngeld)')),
    dict(id='s03', text='Der Grund: Der höhere Steuersatz gilt nur für die zusätzlichen Euros, nicht für dein ganzes Gehalt.',
         visual=dict(type='steps', title='Nachgerechnet', basis=BASIS_GEHALT, lines=[dict(t='Netto bei 3.000 €', v=eur(z['netto_3000'],2)), dict(t='Netto bei 3.100 €', v=eur(z['netto_3100'],2)), dict(t='Plus', v='+' + eur(z['plus_netto'],2), total=True, tone='plus')])),
    dict(id='s04', text='Von der Erhöhung gehen 43 Prozent an Steuer und Sozialabgaben. Weniger als vorher wird es dadurch nie.',
         visual=dict(type='bignum', label='Abgaben auf die 100 € Erhöhung', value=z['grenzbelastung'], decimals=2, suffix=' %', tone='minus', sub='Rest bleibt bei dir: 56,83 €')),
    dict(id='s05', text='Welchen Geld-Mythos sollen wir als Nächstes nachrechnen? Schreib ihn in die Kommentare.', visual=dict(type='cta', question='Welchen Mythos rechnen wir als Nächstes nach?', sub='Schreib ihn in die Kommentare')),
  ])

# ---------------- S03 ----------------
z = Z['S03']
E['S03'] = dict(id='S03', format='short', series='kaufkraft', tag='Damals vs. Heute',
  hooks=[('Mindestlohn plus 51 %? Real nur plus 17 %.', 9), ('8,50 € von 2015 sind heute 10,96 €.', 8), ('Der Mindestlohn ist kaum gestiegen?', 6), ('Mindestlohn: Schlagzeile vs. Kaufkraft.', 6), ('Plus 51 % – oder doch nicht?', 7),
         ('Wie viel mehr ist der Mindestlohn wirklich wert?', 6), ('Mindestlohn 2015 vs. 2025, nachgerechnet.', 6), ('Inflation frisst den Mindestlohn auf?', 6), ('Real ist es ein Drittel davon.', 5), ('12,82 € klingt nach viel. Ist es?', 7)],
  question='Was ist bei dir am stärksten teurer geworden?', sources=SRC_VPI + ['MiLoG / Mindestlohnanpassungsverordnungen (8,50 € 2015, 12,82 € 2025)'],
  rechenweg=[f"Nominal: 12,82 ÷ 8,50 − 1 = +{de(z['nominal_plus'],1)} %", f"Preise: 121,9 ÷ 94,5 − 1 = +{de(z['preise_plus'],1)} %", f"8,50 € × 121,9 ÷ 94,5 = {eur(z['ml2015_in_preisen_2025'],2)} (in Preisen 2025)", f"Real: 12,82 ÷ {de(z['ml2015_in_preisen_2025'],2)} − 1 = +{de(z['real_plus'],1)} %"],
  scenes=[
    dict(id='s01', text='Der Mindestlohn ist seit 2015 um 51 Prozent gestiegen. Real ist es deutlich weniger.', visual=dict(type='title', kicker='2015 → 2025', title='Mindestlohn: plus 51 %?', sub='2025 = letzter vollständiger Jahreswert')),
    dict(id='s02', text='2015 waren es 8,50 Euro pro Stunde, 2025 dann 12,82 Euro. Nominal ein Plus von 50,8 Prozent.',
         visual=dict(type='compare', left=dict(label='2015', value=8.50, decimals=2, suffix=' €/h'), right=dict(label='2025', value=12.82, decimals=2, suffix=' €/h', dark=True), delta=f"+{de(z['nominal_plus'],1)} % nominal", deltaTone='plus')),
    dict(id='s03', text='Aber im selben Zeitraum sind die Verbraucherpreise um 29 Prozent gestiegen.',
         visual=dict(type='bignum', label='Verbraucherpreise 2015 → 2025', value=z['preise_plus'], decimals=1, prefix='+', suffix=' %', tone='minus', basis='VPI 2020 = 100: 2015 = 94,5 · 2025 = 121,9 (Destatis)')),
    dict(id='s04', text='Die 8,50 Euro von 2015 entsprechen in Preisen von 2025 rund 10,96 Euro. Real bleibt ein Plus von 16,9 Prozent.',
         visual=dict(type='compare', title='In Preisen von 2025', left=dict(label='2015 (umgerechnet)', value=z['ml2015_in_preisen_2025'], decimals=2, suffix=' €/h'), right=dict(label='2025', value=12.82, decimals=2, suffix=' €/h', dark=True),
                     delta=f"+{de(z['real_plus'],1)} % real", deltaTone='plus', note='Real gestiegen – aber nur ein Drittel der Schlagzeile')),
    dict(id='s05', text='Was ist bei dir am stärksten teurer geworden? Schreib es in die Kommentare.', visual=dict(type='cta', question='Was ist bei dir am stärksten teurer geworden?')),
  ])

# ---------------- S04 ----------------
z = Z['S04']
k25 = [[25 + j, w] for j, w in z['kurve25']]
k35 = [[35 + (j - 10), w] for j, w in z['kurve35']]
E['S04'] = dict(id='S04', format='short', series='wachstum', tag='Zinseszins-Uhr',
  hooks=[('„Zehn Jahre später anfangen ist egal.“ 36.777 € Unterschied.', 9), ('Start mit 35 statt 25: 36.777 € weniger.', 8), ('Nur 6.000 € weniger eingezahlt – 36.777 € weniger.', 8), ('Wann du anfängst, kostet dich so viel.', 6), ('50 € im Monat: 25 vs. 35.', 6),
         ('Zehn Jahre warten – was kostet das?', 7), ('Früh anfangen lohnt sich? Nachgerechnet.', 6), ('Der teuerste Fehler beim Sparen?', 4), ('Das Modell, das keiner zeigt.', 3), ('Mit 25 oder 35 – rate mal.', 5)],
  question='Mit wie vielen Jahren hast du angefangen?', sources=['Eigene Modellrechnung: monatl. Einzahlung am Monatsende, konformer Monatszins, ohne Kosten/Steuern/Inflation'],
  rechenweg=[f"Start 25 bis 67: 504 Monate × 50 € = {eur(z['start25_eingezahlt'])} eingezahlt → Modellwert {eur(z['start25_wert'],2)}", f"Start 35 bis 67: 384 Monate × 50 € = {eur(z['start35_eingezahlt'])} → {eur(z['start35_wert'],2)}",
             f"Differenz: {eur(z['differenz_wert'],2)} bei nur {eur(z['differenz_eingezahlt'])} weniger eingezahlt", 'Annahme 5 % p. a. konstant – keine Garantie'],
  scenes=[
    dict(id='s01', text='„Zehn Jahre später anfangen ist egal.“ Im Modell sind es 36.777 Euro Unterschied.', visual=dict(type='title', kicker='MODELLRECHNUNG', title='Start mit 25 oder mit 35?', sub='36.777 € Unterschied')),
    dict(id='s02', text='Zwei Leute legen 50 Euro im Monat zur Seite, bis 67. Die eine ab 25, der andere ab 35. Angenommen sind 5 Prozent im Jahr, keine Garantie.',
         visual=dict(type='line', title='50 € im Monat bis 67', xTicks=[25, 35, 45, 55, 67], xLabel='Alter', basis='Modell: 5 % p. a. konstant · ohne Kosten, Steuern, Inflation · keine Garantie',
                     series=[dict(name='Start 35', color='muted', dash=True, points=k35), dict(name='Start 25', color='plus', fill=True, points=k25)])),
    dict(id='s03', text=f"Start mit 25: rund 82.982 Euro Modellwert. Start mit 35: 46.206. Nur 6.000 Euro weniger eingezahlt, aber 36.777 Euro weniger am Ende.",
         visual=dict(type='compare', left=dict(label='Start 25', value=z['start25_wert'], suffix=' €', sub='eingezahlt 25.200 €'), right=dict(label='Start 35', value=z['start35_wert'], suffix=' €', sub='eingezahlt 19.200 €', dark=True),
                     delta=f"−{eur(z['differenz_wert'])}", deltaTone='minus')),
    dict(id='s04', text='Der Grund: Die ersten Euros haben am längsten Zeit, sich zu vermehren.', visual=dict(type='title', title='Die ersten Euros arbeiten am längsten.', size=88, note='Zeit schlägt Betrag – im Modell')),
    dict(id='s05', text='Mit wie vielen Jahren hast du angefangen? Und wenn noch gar nicht: kein Druck, das ist nur Mathe.', visual=dict(type='cta', question='Mit wie vielen Jahren hast du angefangen?', sub='Modellrechnung · keine Anlageberatung')),
  ])

# ---------------- S05 Azubi ----------------
z = Z['S05_azubi']
E['S05'] = dict(id='S05', format='short', series='wasserfall', tag='Azubi-Gehalt',
  hooks=[('Von 1.100 € Azubi-Gehalt bleiben 867,35 €.', 9), ('Azubi mit 1.100 € – null Lohnsteuer?', 8), ('Warum Azubis meist keine Lohnsteuer zahlen.', 7), ('1.100 brutto. 232,65 € weg.', 7), ('Dein erster Gehaltszettel, nachgerechnet.', 6),
         ('Azubi-Gehalt: Was kommt wirklich an?', 7), ('Azubi? Das wird dir abgezogen.', 6), ('Lohnsteuer 0 € – trotzdem weniger Netto?', 7), ('So viel nimmt der Staat Azubis.', 4), ('Erste Ausbildungsvergütung? Schau das.', 5)],
  question='Was verdienst du in der Ausbildung?', sources=SRC_STEUER,
  rechenweg=[f"Brutto 1.100 €", f"− RV {eur(z['sv_rv'],2)} − AV {eur(z['sv_av'],2)} − KV {eur(z['sv_kv'],2)} − PV {eur(z['sv_pv'],2)} (unter 23: kein Kinderlosenzuschlag)",
             f"Lohnsteuer: zu versteuerndes Einkommen ca. {eur(z['zve'])} im Jahr < Grundfreibetrag 12.348 € → 0 €", f"= Netto {eur(z['netto'],2)}"],
  scenes=[
    dict(id='s01', text='Von 1.100 Euro Azubi-Gehalt bleiben dir 867,35 Euro. Und Lohnsteuer zahlst du null.', visual=dict(type='title', kicker='AZUBI · 1.100 € BRUTTO', title='Netto: 867,35 €.', sub='Lohnsteuer: 0 €')),
    dict(id='s02', text='Abgezogen werden nur Sozialversicherungen: Rente 102,30, Krankenversicherung 96,25, Pflege 19,80 und Arbeitslosenversicherung 14,30 Euro.',
         visual=dict(type='waterfall', title='AUSBILDUNG · KLASSE I', basis='Modell 2026 · unter 23 · Klasse I · ohne Kirchensteuer · Ø-Zusatzbeitrag 2,9 %', decimals=2, items=[
           dict(label='Brutto', value=1100, kind='start'), dict(label='Rente', value=z['sv_rv'], kind='minus'), dict(label='Kranken', value=z['sv_kv'], kind='minus'),
           dict(label='Pflege', value=z['sv_pv'], kind='minus'), dict(label='Arbeitslos', value=z['sv_av'], kind='minus'), dict(label='Lohnsteuer', value=0, kind='minus'), dict(label='NETTO', value=z['netto'], kind='total')])),
    dict(id='s03', text='Warum keine Steuer? Aufs Jahr gerechnet bleibt dein zu versteuerndes Einkommen unter dem Grundfreibetrag von 12.348 Euro.',
         visual=dict(type='compare', left=dict(label='Dein zvE (Jahr, Modell)', value=z['zve'], suffix=' €'), right=dict(label='Grundfreibetrag 2026', value=12348, suffix=' €', dark=True), delta='→ 0 € Lohnsteuer', deltaTone='plus')),
    dict(id='s04', text='Unterm Strich gehen 21 Prozent ab. Und ab 23 kommt bei Kinderlosen noch ein kleiner Pflegezuschlag dazu.',
         visual=dict(type='bignum', label='Abzüge gesamt', value=1100 - z['netto'], decimals=2, suffix=' €', tone='minus', sub=f"= {de(z['abzug_quote'],1)} % vom Brutto", note='ab 23, kinderlos: +0,6 % Pflege')),
    dict(id='s05', text='Was verdienst du in der Ausbildung? Und wie viel davon bleibt?', visual=dict(type='cta', question='Was verdienst du in der Ausbildung?', sub='Ganzes Gehalt: Langvideo Sonntag')),
  ])

# ---------------- S06 ----------------
z = Z['S06']; q = Z['S06_quoten']
E['S06'] = dict(id='S06', format='short', series='mythos', tag='Mythos-Akte #2',
  hooks=[('„Weihnachtsgeld wird fast komplett weggesteuert.“', 9), ('Von 1.500 € Weihnachtsgeld bleiben 851,75 €.', 8), ('Warum dein Weihnachtsgeld so klein wirkt.', 7), ('Weihnachtsgeld: 43 % weg?', 7), ('Wird Weihnachtsgeld höher besteuert?', 7),
         ('Das passiert mit deinem Weihnachtsgeld.', 5), ('Weihnachtsgeld nachgerechnet.', 4), ('Der Staat feiert mit.', 3), ('Weniger als die Hälfte bleibt? Falsch.', 6), ('1.500 € Bonus – rate mal, was bleibt.', 6)],
  question='Bekommst du Weihnachtsgeld?', sources=SRC_STEUER + ['§ 39b Abs. 3 EStG (sonstige Bezüge, Jahreslohnsteuer-Prinzip)'],
  rechenweg=[f"Lohnsteuer Jahr ohne WG (36.000 €): {eur(lambda_x) if False else ''}".strip(), f"Lohnsteuer auf WG = LSt(37.500 €) − LSt(36.000 €) = {eur(z['lohnsteuer'])}", f"Sozialabgaben 21,75 % von 1.500 € = {eur(z['sv'],2)}", f"Netto: 1.500 − {eur(z['lohnsteuer'])} − {eur(z['sv'],2)} = {eur(z['netto'],2)}",
             f"Steuersatz auf das WG: {de(q['grenz'],1)} % vs. Durchschnitt auf das Gehalt: {de(q['durchschnitt'],1)} %"],
  scenes=[
    dict(id='s01', text='„Weihnachtsgeld wird fast komplett weggesteuert.“ Stimmt das?', visual=dict(type='title', kicker='MYTHOS-AKTE #2', title='„Weihnachtsgeld wird fast komplett weggesteuert.“', size=88)),
    dict(id='s02', text='Falsch. Beispiel: 3.000 Euro im Monat, dazu 1.500 Euro Weihnachtsgeld. Es bleiben 851,75 Euro, also 57 Prozent.',
         visual=dict(type='myth', no='#2', myth='Weihnachtsgeld wird fast komplett weggesteuert.', verdict='FALSCH', fact=f"Von 1.500 € bleiben {eur(z['netto'],2)} – {de(z['netto_quote'],0)} %", factSize=66)),
    dict(id='s03', text='Lohnsteuer 322 Euro, Sozialabgaben 326,25 Euro. Der Rest landet bei dir.',
         visual=dict(type='waterfall', title='WEIHNACHTSGELD', basis='Modell 2026 · Klasse I · kinderlos · ohne KiSt · Jahresbrutto 36.000 €', decimals=2, items=[
           dict(label='Weihnachtsgeld', value=1500, kind='start'), dict(label='Lohnsteuer', value=z['lohnsteuer'], kind='minus'), dict(label='Sozialabgaben', value=z['sv'], kind='minus'), dict(label='NETTO', value=z['netto'], kind='total')])),
    dict(id='s04', text='Warum es sich nach mehr anfühlt: Auf die Extra-Zahlung wirkt dein höchster Steuersatz, hier 21,5 Prozent, statt deines Durchschnitts von 9,4.',
         visual=dict(type='steps', title='Warum es mehr wirkt', lines=[dict(t='Steuer aufs Gehalt (Ø)', v=f"{de(q['durchschnitt'],1)} %"), dict(t='Steuer aufs Weihnachtsgeld', v=f"{de(q['grenz'],1)} %", tone='minus'), dict(t='Grund: Progression', v='', total=True)])),
    dict(id='s05', text='Bekommst du Weihnachtsgeld? Schreib es in die Kommentare.', visual=dict(type='cta', question='Bekommst du Weihnachtsgeld?')),
  ])
E['S06']['rechenweg'] = [r for r in E['S06']['rechenweg'] if r]

# ---------------- S07 ----------------
z = Z['S07']
E['S07'] = dict(id='S07', format='short', series='wachstum', tag='Zinseszins-Uhr',
  hooks=[('48.000 € eingezahlt, 148.252 € im Modell?', 9), ('100 € im Monat. 40 Jahre. Rate mal.', 7), ('Woher kommen 100.000 € extra?', 8), ('100 € im Monat – das Modell.', 4), ('2 % oder 5 %: 75.000 € Unterschied.', 8),
         ('So rechnet Zinseszins wirklich.', 5), ('Eingezahlt vs. Modellwert: der Unterschied.', 5), ('Was 100 € im Monat werden könnten.', 6), ('Der Zinseszins-Effekt in Zahlen.', 4), ('Warum am Ende alles explodiert.', 5)],
  question='Wie viel legst du monatlich zurück?', sources=['Eigene Modellrechnung (s. Rechenweg)', 'Inflationsannahme 2 % = EZB-Zielwert'],
  rechenweg=[f"Einzahlung: 480 Monate × 100 € = {eur(z['eingezahlt'])}", f"Modellwert bei 5 % p. a.: {eur(z['wert'],2)}", f"Modellwert bei 2 % p. a.: {eur(z['wert_2pct'],2)}", f"5 %-Wert in heutiger Kaufkraft (2 % Inflation): {eur(z['wert'],2)} ÷ 1,02^40 = {eur(z['wert_heutige_kaufkraft_2pct'],2)}", DISC_SPAR],
  scenes=[
    dict(id='s01', text='48.000 Euro eingezahlt, 148.252 Euro im Modell. Woher kommt der Rest?', visual=dict(type='title', kicker='100 € × 40 JAHRE', title='48.000 € rein. 148.252 € raus?', sub='Modellrechnung')),
    dict(id='s02', text='100 Euro im Monat, 40 Jahre lang. Bei angenommenen 2 Prozent im Jahr werden daraus 73.144 Euro, bei 5 Prozent 148.252.',
         visual=dict(type='line', title='100 € im Monat', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: Zins konstant · ohne Kosten & Steuern · keine Garantie',
                     series=[dict(name='Eingezahlt', color='muted', dash=True, points=z['eing']), dict(name='2 %', color='#B35C00', points=z['kurve_2pct']), dict(name='5 %', color='plus', fill=True, points=z['kurve'])])),
    dict(id='s03', text='Bei 5 Prozent sind gut 100.000 Euro davon Zinsen auf Zinsen. Der größte Teil entsteht in den letzten zehn Jahren.',
         visual=dict(type='bignum', label='Zinsen & Zinseszins (5 %-Modell)', value=z['zinsen'], suffix=' €', tone='plus', sub='eingezahlt: 48.000 €')),
    dict(id='s04', text='Aber: Bei 2 Prozent Inflation sind die 148.252 Euro in heutiger Kaufkraft nur etwa 67.142 Euro.',
         visual=dict(type='compare', left=dict(label='Modellwert in 40 Jahren', value=z['wert'], suffix=' €'), right=dict(label='in heutiger Kaufkraft', value=z['wert_heutige_kaufkraft_2pct'], suffix=' €', dark=True), delta='Inflation 2 % p. a. angenommen', deltaTone='minus')),
    dict(id='s05', text='Wie viel legst du monatlich zurück? Steuern und Inflation rechnen wir Sonntag komplett durch.', visual=dict(type='cta', question='Wie viel legst du monatlich zurück?', sub='Langvideo Sonntag: inkl. Steuern')),
  ])

# ---------------- S08 ----------------
z = Z['S08']
E['S08'] = dict(id='S08', format='short', series='kaufkraft', tag='Damals vs. Heute',
  hooks=[('Deine 1.000 € von 2020 sind nur noch 820 € wert.', 9), ('1.000 € von 2020: 180 € Kaufkraft weg.', 8), ('Seit 2020 ist alles 21,9 % teurer.', 7), ('Was 2020 1.000 € kostete, kostet jetzt 1.219 €.', 7), ('Inflation seit 2020 in einer Zahl.', 6),
         ('Wie viel ist dein Geld noch wert?', 6), ('5 Jahre Inflation, nachgerechnet.', 5), ('Dein Erspartes schrumpft. So viel.', 6), ('Kaufkraft-Check: 2020 vs. 2025.', 5), ('Rate: Was sind 1.000 € heute wert?', 6)],
  question='Wofür gibst du heute mehr aus als 2020?', sources=SRC_VPI,
  rechenweg=['Kaufkraft = Betrag × Index alt ÷ Index neu', f"1.000 € × 100 ÷ 121,9 = {eur(z['wert'],2)}", 'Umgekehrt: 1.000 € × 121,9 ÷ 100 = 1.219 €', 'Durchschnittlicher Warenkorb – dein persönlicher kann abweichen'],
  scenes=[
    dict(id='s01', text='Deine 1.000 Euro von 2020 sind nur noch 820 Euro wert. Stand 2025.', visual=dict(type='title', kicker='KAUFKRAFT · STAND 2025', title='1.000 € von 2020 = 820 € heute', size=96)),
    dict(id='s02', text='Jedes Jahr ein Stück weniger. Am stärksten 2022 und 2023, mit 6,9 und 5,9 Prozent Inflation.',
         visual=dict(type='bars', title='Was 1.000 € von 2020 wert sind', suffix=' €', max=1000, basis='VPI 2020 = 100 (Destatis): 2021 103,1 · 2022 110,2 · 2023 116,7 · 2024 119,3 · 2025 121,9',
                     items=[dict(label=y, value=v, highlight=(y == '2025')) for y, v in z['wert_reihe'].items()])),
    dict(id='s03', text='Die Rechnung: 1.000 mal 100, geteilt durch 121,9. Macht 820,34 Euro.',
         visual=dict(type='steps', title='Rechenweg', lines=[dict(t='Betrag 2020', v='1.000 €'), dict(t='× Index 2020', v='100,0'), dict(t='÷ Index 2025', v='121,9'), dict(t='= Kaufkraft', v=eur(z['wert'],2), total=True, tone='minus')])),
    dict(id='s04', text='Umgekehrt: Was 2020 im Schnitt 1.000 Euro gekostet hat, kostet 2025 rund 1.219 Euro.',
         visual=dict(type='compare', left=dict(label='Warenkorb 2020', value=1000, suffix=' €'), right=dict(label='derselbe Korb 2025', value=1219, suffix=' €', dark=True), delta='+21,9 %', deltaTone='minus', note='Durchschnitt – dein Korb kann abweichen')),
    dict(id='s05', text='Wofür gibst du heute am meisten mehr aus als 2020?', visual=dict(type='cta', question='Wofür gibst du heute mehr aus als 2020?')),
  ])

# ---------------- S09 ----------------
z = Z['S09']
E['S09'] = dict(id='S09', format='short', series='mythos', tag='Mythos-Akte #3',
  hooks=[('„Mit 25 € im Monat bringt Sparen nichts.“', 9), ('25 € im Monat: 37.063 € im Modell.', 8), ('Kleine Beträge lohnen sich nicht?', 7), ('Faktor 3,09 – egal wie viel.', 6), ('Sparen erst ab 100 €? Falsch.', 7),
         ('Zu wenig Geld zum Sparen?', 6), ('Der Mythos, der dich teuer kommt.', 4), ('25 € vs. 100 €: gleicher Effekt.', 6), ('Kleingeld-Sparen nachgerechnet.', 4), ('Lohnen sich 25 € überhaupt?', 6)],
  question='Was hält dich vom Sparen ab?', sources=['Eigene Modellrechnung (s. Rechenweg)'],
  rechenweg=[f"25 € × 480 Monate = {eur(z['eingezahlt'])} eingezahlt", f"Modellwert 5 % p. a., 40 Jahre: {eur(z['wert'],2)}", f"Faktor: {de(z['faktor'],2)} (bei 100 €/Monat ebenfalls {de(z['faktor_100'],2)})", DISC_SPAR],
  scenes=[
    dict(id='s01', text='„Mit 25 Euro im Monat bringt Sparen nichts.“ Nachgerechnet.', visual=dict(type='title', kicker='MYTHOS-AKTE #3', title='„Mit 25 € im Monat bringt Sparen nichts.“', size=92)),
    dict(id='s02', text='Falsch. 25 Euro im Monat, 40 Jahre, angenommen 5 Prozent: 37.063 Euro Modellwert. Eingezahlt hast du 12.000.',
         visual=dict(type='myth', no='#3', myth='Mit 25 € im Monat bringt Sparen nichts.', verdict='FALSCH', fact=f"25 €/Monat × 40 Jahre: {eur(z['wert'])} Modellwert", factSize=64, note='Annahme 5 % p. a. – keine Garantie')),
    dict(id='s03', text='Der Prozent-Effekt ist für kleine Beträge genau gleich groß: Faktor 3,09, egal ob 25 oder 100 Euro.',
         visual=dict(type='steps', title='Gleicher Faktor', basis='Modell: 5 % p. a., 40 Jahre, ohne Kosten & Steuern', lines=[dict(t='25 €/Monat → 12.000 € rein', v=eur(z['wert'])), dict(t='100 €/Monat → 48.000 € rein', v=eur(Z['S07']['wert'])), dict(t='Faktor jeweils', v=de(z['faktor'],2), total=True, tone='plus')])),
    dict(id='s04', text='Mehr Geld ergibt natürlich mehr Ergebnis. Aber „lohnt sich nicht“ stimmt mathematisch nicht.', visual=dict(type='title', title='Kleiner Betrag ≠ kein Effekt.', size=96, note='Prozente wirken auf jeden Euro')),
    dict(id='s05', text='Was hält dich vom Sparen ab? Ehrliche Antworten in die Kommentare.', visual=dict(type='cta', question='Was hält dich vom Sparen ab?', sub='Langvideo Sonntag: 100 € im Monat')),
  ])

# ---------------- S10 Geldgeschenk ----------------
z = Z['S10_geschenk']
E['S10'] = dict(id='S10', format='short', series='kaufkraft', tag='Damals vs. Heute',
  hooks=[('Dein 50-€-Geschenk von 2015 wäre heute 64,50 €.', 9), ('Oma schenkt immer noch 50 €? Rechne nach.', 8), ('50 € von 2015 = 38,76 € heute.', 8), ('Das Geldgeschenk schrumpft jedes Jahr.', 6), ('Warum 50 € nicht mehr 50 € sind.', 7),
         ('Weihnachtsgeld vom Patenonkel, nachgerechnet.', 4), ('50 € unterm Baum – wie viel wert?', 6), ('Inflation unterm Weihnachtsbaum.', 5), ('Gleiches Geschenk, weniger wert.', 6), ('Rate: Was sind 50 € von 2015 heute?', 6)],
  question='Gibt es bei euch Geld zu Weihnachten?', sources=SRC_VPI + ['VPI 2015 = 94,5 (Basis 2020 = 100), Sekundärquelle → docs/recherche-vpi-zinsen.md [PRÜFEN]'],
  rechenweg=[f"Gleiche Kaufkraft: 50 € × 121,9 ÷ 94,5 = {eur(z['noetig_2025'],2)}", f"Wert der 50 € heute: 50 € × 94,5 ÷ 121,9 = {eur(z['wert_2015er_50_heute'],2)}", 'Stand: Jahresdurchschnitt 2025'],
  scenes=[
    dict(id='s01', text='Dein 50-Euro-Geschenk von 2015 müsste heute 64,50 Euro sein. Sonst ist es weniger wert.', visual=dict(type='title', kicker='GELDGESCHENK · 2015 → 2025', title='50 € von damals = 64,50 € heute.', size=96)),
    dict(id='s02', text='Seit 2015 sind die Verbraucherpreise um 29 Prozent gestiegen. Wer jedes Jahr gleich viel schenkt, schenkt real weniger.',
         visual=dict(type='compare', left=dict(label='2015', value=50, suffix=' €', sub='im Umschlag'), right=dict(label='2025 nötig', value=z['noetig_2025'], decimals=2, suffix=' €', sub='für dieselbe Kaufkraft', dark=True), delta='+29 % Preise', deltaTone='minus')),
    dict(id='s03', text='Andersrum: Die gleichen 50 Euro kaufen heute nur noch so viel wie 38,76 Euro im Jahr 2015.',
         visual=dict(type='bignum', label='50 € heute, in Preisen von 2015', value=z['wert_2015er_50_heute'], decimals=2, suffix=' €', tone='minus', basis='VPI 2020 = 100: 2015 = 94,5 · 2025 = 121,9')),
    dict(id='s04', text='Die Formel für jeden Betrag: Betrag mal Index heute, geteilt durch Index damals.',
         visual=dict(type='steps', title='Selbst nachrechnen', lines=[dict(t='Betrag damals', v='50 €'), dict(t='× Index 2025', v='121,9'), dict(t='÷ Index 2015', v='94,5'), dict(t='= nötig heute', v=eur(z['noetig_2025'],2), total=True)])),
    dict(id='s05', text='Gibt es bei euch Geld zu Weihnachten? Und wird es mehr? Frohe Feiertage.', visual=dict(type='cta', question='Gibt es bei euch Geld zu Weihnachten?', sub='Frohe Feiertage')),
  ])

# ---------------- S11 ----------------
z = Z['S11']
E['S11'] = dict(id='S11', format='wachstum' and 'short', series='wachstum', tag='Zinseszins-Uhr',
  hooks=[('„Inflation von 2,6 % ist harmlos.“ Halbierung in 27 Jahren.', 9), ('In 27 Jahren ist dein Geld halb so viel wert.', 8), ('Die 72er-Regel in 30 Sekunden.', 6), ('72 geteilt durch Inflation – rechne mit.', 6), ('Wann verdoppelt sich Geld? Wann halbiert es sich?', 7),
         ('2,6 % klingen klein. Sind sie nicht.', 8), ('Eine Rechnung für den Kopf: die 72.', 5), ('So schnell schrumpft Kaufkraft.', 6), ('Der Trick mit der Zahl 72.', 6), ('Inflation über 30 Jahre, nachgerechnet.', 5)],
  question='Kanntest du die 72er-Regel?', sources=['Inflation Nov. 2026: 2,6 % (Destatis, vorläufig)', 'EZB-Inflationsziel: 2 % mittelfristig', 'Mathematik: exakt ln 2 ÷ ln(1 + r)'],
  rechenweg=[f"72 ÷ 5 = {de(z['verdopplung_5']['regel'],1)} Jahre (exakt {de(z['verdopplung_5']['exakt'],1)})", f"72 ÷ 2,6 = {de(z['halbierung_inflation_2_6']['regel'],1)} Jahre (exakt {de(z['halbierung_inflation_2_6']['exakt'],1)})", f"72 ÷ 2 = 36 Jahre (exakt {de(z['ezb_ziel_2'],1)})", 'Annahme: Rate bleibt konstant'],
  scenes=[
    dict(id='s01', text='„2,6 Prozent Inflation sind harmlos.“ Dann halbiert sich dein Geld in 27 Jahren.', visual=dict(type='title', kicker='72ER-REGEL', title='2,6 % klingen klein.', sub='Halbierung in 27 Jahren')),
    dict(id='s02', text='Die 72er-Regel: 72 geteilt durch den Prozentsatz ergibt grob die Jahre bis zur Verdopplung. Bei 5 Prozent sind das gut 14 Jahre.',
         visual=dict(type='steps', title='72 ÷ Prozent = Jahre', lines=[dict(t='Verdopplung bei 5 %', v=f"{de(z['verdopplung_5']['regel'],1)} J."), dict(t='exakt gerechnet', v=f"{de(z['verdopplung_5']['exakt'],1)} J."), dict(t='Faustregel passt', v='✓', total=True, tone='plus')])),
    dict(id='s03', text='Bei Inflation funktioniert sie umgekehrt. Mit 2,6 Prozent, der vorläufigen Rate vom November, halbiert sich die Kaufkraft in etwa 27 Jahren.',
         visual=dict(type='line', title='Kaufkraft von 100 €', xTicks=[0, 10, 20, 27, 40], xLabel='Jahre', unit='€', yMax=100, basis='Inflation 2,6 % p. a. konstant angenommen (Nov. 2026, Destatis, vorläufig)',
                     series=[dict(name='Kaufkraft', color='minus', fill=True, points=z['kurve_kaufkraft'])])),
    dict(id='s04', text='Selbst beim EZB-Ziel von 2 Prozent sind es 35 Jahre. Für dein Rentenalter ist das sehr relevant.',
         visual=dict(type='bignum', label='Halbierung bei 2 % Inflation (EZB-Ziel)', value=z['ezb_ziel_2'], suffix=' Jahre', tone='minus', sub='72 ÷ 2 = 36 (Faustregel)')),
    dict(id='s05', text='Kanntest du die 72er-Regel? Rechne sie mit deinem Sparzins nach.', visual=dict(type='cta', question='Kanntest du die 72er-Regel?')),
  ])

# ---------------- S12 ----------------
z = Z['S12']
E['S12'] = dict(id='S12', format='short', series='wasserfall', tag='Was ändert sich 2027',
  hooks=[('Ab Januar: 30 € mehr im Minijob.', 9), ('Minijob-Grenze steigt auf 633 €.', 8), ('Mindestlohn 14,60 €: 121 € mehr im Monat.', 8), ('Das ändert sich ab Januar wirklich.', 6), ('Neues Jahr, neuer Gehaltszettel.', 5),
         ('2027: fest oder nur geplant?', 7), ('Was du ab Januar mehr bekommst.', 6), ('3 Änderungen, die sicher kommen.', 6), ('Steuerreform 2027? Noch nicht fix.', 6), ('Warum genau 633 €?', 7)],
  question='Welche Änderung betrifft dich?', sources=['5. Mindestlohnanpassungsverordnung (14,60 € ab 01.01.2027)', '§ 8 Abs. 1a SGB IV (Minijob-Grenze = Mindestlohn × 130 ÷ 3)', 'SV-Rechengrößenverordnung 2027 (laut DRV-Bericht)', 'Einkommensteuerreformgesetz 2027: Entwurf BT-Drs. 21/8235 [PRÜFEN Stand vor Upload]'],
  rechenweg=[f"Minijob: 14,60 × 130 ÷ 3 = {de(Z['S10']['rechnung'],2)} → aufgerundet 633 € (2026: 603 €)", f"Mindestlohn Vollzeit: (14,60 − 13,90) × 40 h × 52 ÷ 12 = {eur(z['mindestlohn_plus_monat_40h'],2)} brutto mehr/Monat", 'BBG RV 8.450 → 8.850 €/Monat, KV 5.812,50 → 6.375 €/Monat (beschlossen laut Bericht)', 'Grundfreibetrag 12.564 €: nur Entwurf, Stand 09.12.2026'],
  check_before_upload='Stand Einkommensteuerreform 2027 (Bundestag/Bundesrat) prüfen und Szene s04 ggf. anpassen.',
  scenes=[
    dict(id='s01', text='Ab Januar darfst du im Minijob 30 Euro mehr verdienen. Und das ist nicht die einzige Änderung.', visual=dict(type='title', kicker='AB 01.01.2027', title='Minijob: 633 € statt 603 €.', sub='+30 € im Monat')),
    dict(id='s02', text='Die Grenze hängt am Mindestlohn: 14,60 Euro mal 130, geteilt durch 3, aufgerundet. Macht 633 Euro.',
         visual=dict(type='steps', title='Minijob-Formel', basis='§ 8 Abs. 1a SGB IV · Mindestlohn 2027: 14,60 €', lines=[dict(t='Mindestlohn 2027', v='14,60 €'), dict(t='× 130 ÷ 3', v=de(Z['S10']['rechnung'],2) + ' €'), dict(t='aufgerundet', v='633 €', total=True, tone='plus')])),
    dict(id='s03', text='Der Mindestlohn steigt von 13,90 auf 14,60 Euro. In Vollzeit sind das rund 121 Euro mehr brutto im Monat.',
         visual=dict(type='bignum', label='Mindestlohn Vollzeit (40 h): mehr pro Monat', value=z['mindestlohn_plus_monat_40h'], decimals=2, prefix='+', suffix=' €', tone='plus', sub='brutto · 13,90 € → 14,60 €')),
    dict(id='s04', text='Fest beschlossen sind auch höhere Beitragsgrenzen für Gutverdiener. Die Steuerreform mit höherem Grundfreibetrag war dagegen am 9. Dezember noch nicht beschlossen.',
         visual=dict(type='list', title='Stand 09.12.2026', items=['Fest: Mindestlohn 14,60 €', 'Fest: Minijob 633 €', 'Fest: höhere Beitragsgrenzen', 'Offen: Steuerreform 2027'])),
    dict(id='s05', text='Welche Änderung betrifft dich? Und was bleibt von deinem Gehalt: im Langvideo.', visual=dict(type='cta', question='Welche Änderung betrifft dich?', sub='Brutto-Netto: Langvideo')),
  ])

os.makedirs(os.path.join(ROOT, 'md'), exist_ok=True)
for k, e in E.items():
    e['format'] = 'short'
    json.dump(e, open(os.path.join(ROOT, 'episodes', f'{k}.json'), 'w'), ensure_ascii=False, indent=1)
    best = max(e['hooks'], key=lambda h: h[1])
    words = sum(len(s['text'].split()) for s in e['scenes'])
    md = [f"# {k} · {e['tag']}", '', f"**Serie:** {e['series']} · **Wörter:** {words} (≈ {words/2.5:.0f} s bei 150 W/Min)", '',
          f"**Hook (gewählt, Score {best[1]}/10):** {best[0]}", '', '## Szenen', '| # | Sprechtext | Bild |', '|---|---|---|']
    for s in e['scenes']:
        v = s['visual']; desc = v['type'] + ': ' + ', '.join(str(v.get(x)) for x in ('title', 'label', 'myth', 'question') if v.get(x))
        md.append(f"| {s['id']} | {s['text']} | {desc}{' · Annahmen: ' + v['basis'] if v.get('basis') else ''} |")
    md += ['', f"**Outro-Frage:** {e['question']}", '', '## Rechenweg (aus scripts/calc)', *[f"- {r}" for r in e['rechenweg']], '', '## Quellen', *[f"- {q}" for q in e['sources']], '',
           '## Hook-Varianten (Score) – Verlierer = A/B-Reserve', *[f"- {h} ({sc}/10)" for h, sc in sorted(e['hooks'], key=lambda h: -h[1])]]
    if e.get('check_before_upload'):
        md += ['', f"**⚠ Vor Upload prüfen:** {e['check_before_upload']}"]
    md += ['', '_Untertitel: automatisch aus dem Sprechtext (scripts/build_props.py). Keine Anlageberatung. Modellrechnung._']
    open(os.path.join(ROOT, 'md', f'{k}.md'), 'w').write('\n'.join(md) + '\n')
    print(k, words, 'Wörter', best[0])
