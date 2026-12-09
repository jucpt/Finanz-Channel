#!/usr/bin/env python3
"""Erzeugt LV1.json und LV2.json (16:9) + scripts/md/LV1.md, LV2.md. Zahlen aus scripts/calc/zahlen.json."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = json.load(open(os.path.join(ROOT, 'calc', 'zahlen.json')))
from make_shorts import de, eur, BASIS_GEHALT  # noqa: E402  (erzeugt beim Import auch die Shorts neu – gewollt)

L1 = Z['LV1']; n1, n2, n3, n4 = Z['S05_azubi'], L1['2000'], L1['3000'], L1['4000']; ag = L1['ag_3000']
LV1 = dict(id='LV1', format='long', series='wasserfall', tag='Brutto → Netto, komplett',
  titles=[('Brutto-Netto nachgerechnet: Wo jeder Euro deines Gehalts hingeht', 9), ('Von 3.000 € brutto bleiben 2.054 € – jeder Abzug erklärt', 9), ('Gehaltsabrechnung verstehen: Brutto, Netto, Steuer (mit Rechenweg)', 8),
          ('Warum dein Netto so niedrig ist – nachgerechnet', 7), ('Lohnsteuer & Sozialabgaben einfach erklärt (Beispiele 1.100 bis 4.000 €)', 8), ('Brutto-Netto 2026 und was sich 2027 sicher ändert', 8),
          ('So rechnet der Staat dein Gehalt – Schritt für Schritt', 7), ('Gehaltserhöhung, Weihnachtsgeld, Steuerklasse I: alles nachgerechnet', 6), ('Ein Drittel weg? Dein Gehalt, Zeile für Zeile', 7), ('Brutto netto erklärt für Berufseinsteiger', 7)],
  thumbs=['Kassenbon „3.000 → 2.054“ mit rotem Pfeil, Text „WO SIND 946 €?“', 'Gelbe Textmarker-Zahl „−31 %“ auf dunklem Tisch, kleiner Bon', 'Split: links „BRUTTO 3.000“, rechts „NETTO 2.054“, Stempel „NACHGERECHNET“',
          'Torte aus Kassenbon-Streifen (RV/KV/PV/AV/LSt) mit „=“-Stempel', 'Azubi-Bon „1.100 → 867“ vs. „4.000 → 2.606“, Text „WER ZAHLT WAS?“'],
  sources=['§ 32a EStG, Tarif 2026 (Steuerfortentwicklungsgesetz, BGBl. 2024 I Nr. 449)', '§ 39b EStG (Lohnsteuerabzug, Vorsorgepauschale, sonstige Bezüge)', 'Beitragssätze SV 2026: DRV, GKV-Spitzenverband, BMG', 'SV-Rechengrößen 2027 (DRV-Meldung 20.11.2026, laut Bericht)', '5. Mindestlohnanpassungsverordnung; § 8 Abs. 1a SGB IV', 'Einkommensteuerreformgesetz 2027: BT-Drs. 21/8235 (Entwurf) [PRÜFEN Stand vor Upload]'],
  chapters=[], scenes=[])

def add(ep, sid, text, visual, chapter=None):
    if chapter:
        ep['chapters'].append(dict(scene=sid, title=chapter))
    ep['scenes'].append(dict(id=sid, text=text, visual=visual))

def nid(ep):
    """Fortlaufende Szenen-ID (c00, c01, ...) in Reihenfolge der add()-Aufrufe."""
    return f"c{len(ep['scenes']):02d}"


A = LV1
vt2, vt3, bbg, e27 = L1['vsp_teile']['2000'], L1['vsp_teile']['3000'], L1['bbg'], L1['entwurf_2027']
add(A, nid(A), 'Von 3.000 Euro brutto kommen bei dir 2.054 Euro an. 946 Euro gehen vorher weg. In diesem Video rechnen wir jeden einzelnen Euro nach: wohin er geht, warum, und was davon zurückkommt.',
    dict(type='title', kicker='BRUTTO 3.000 €', title='Netto 2.054 €. Wo sind 946 €?', sub='Jeder Euro, nachgerechnet'), 'Intro')
add(A, nid(A), 'Dazu schauen wir uns Gehälter von 1.100 bis 4.000 Euro an, die Arbeitgeberseite, zwei verbreitete Mythen und das, was sich ab Januar 2027 sicher ändert. Alles sind Beispielrechnungen, keine Steuerberatung.',
    dict(type='list', title='Heute', items=['Die Abzüge, Zeile für Zeile', 'Lohnsteuer verstehen', '1.100 bis 4.000 € im Vergleich', 'Arbeitgeberseite & Mythen', '2027: was fest ist']))
add(A, nid(A), 'Unser Standardbeispiel: Steuerklasse eins, kinderlos, keine Kirchensteuer, durchschnittlicher Zusatzbeitrag der Krankenkasse, Rechtsstand 2026.',
    dict(type='steps', title='Annahmen', lines=[dict(t='Jahr', v='2026'), dict(t='Steuerklasse', v='I'), dict(t='Kinder', v='keine'), dict(t='Kirchensteuer', v='nein'), dict(t='KV-Zusatzbeitrag', v='2,9 % (Ø)')]))
add(A, nid(A), 'Kurz zur Steuerklasse. Eins ist die Klasse für Ledige, also für viele in deinem Alter. Zwei gilt für Alleinerziehende, drei, vier und fünf für Verheiratete, sechs für einen Zweitjob. Die Klasse steuert vor allem, wie viel Lohnsteuer jeden Monat einbehalten wird. Die anderen Klassen rechnen wir hier nicht durch. Und die Kirchensteuer ist in keinem Beispiel eingerechnet.',
    dict(type='list', title='Steuerklassen (nur Überblick)', items=['I: ledig ← unser Beispiel', 'II: alleinerziehend', 'III, IV, V: verheiratet', 'VI: Zweitjob'], note='Kirchensteuer: nicht eingerechnet'))
add(A, nid(A), 'Erst das Gesamtbild. Vom Brutto gehen vier Sozialversicherungen ab und die Lohnsteuer. Solidaritätszuschlag fällt bei diesem Gehalt nicht an.',
    dict(type='waterfall', title='GEHALT 3.000 € · KLASSE I', width=1100, decimals=2, basis=BASIS_GEHALT, items=[dict(label='Brutto', value=3000, kind='start'), dict(label='Rentenversicherung', value=n3['sv_rv'], kind='minus'),
      dict(label='Arbeitslosenversicherung', value=n3['sv_av'], kind='minus'), dict(label='Krankenversicherung', value=n3['sv_kv'], kind='minus'), dict(label='Pflegeversicherung', value=n3['sv_pv'], kind='minus'),
      dict(label='Lohnsteuer', value=n3['lohnsteuer'], kind='minus'), dict(label='NETTO', value=n3['netto'], kind='total')]), 'Die Abrechnung im Überblick')
add(A, nid(A), 'Zusammen sind das 946 Euro, also 31,5 Prozent. Und jetzt kommt das, was viele überrascht: Der größte Block ist nicht die Steuer. Es sind die Sozialabgaben mit 652,50 Euro.',
    dict(type='bars', title='Wohin die 946 € gehen', suffix=' €', decimals=2, items=[dict(label='Sozialversicherung', value=n3['sv_summe'], highlight=True), dict(label='Lohnsteuer', value=n3['lohnsteuer'])]))
# ---- Kapitel 1: Sozialversicherung ----
add(A, nid(A), 'Fangen wir mit der Sozialversicherung an. Das Prinzip: Für jede Versicherung gibt es einen Beitragssatz, und den teilen sich meist du und dein Arbeitgeber zur Hälfte.',
    dict(type='chapter', no=1, title='Sozialversicherung'), 'Kapitel 1: Sozialversicherung')
add(A, nid(A), 'Rentenversicherung: 18,6 Prozent, davon trägst du die Hälfte. Das sind 9,3 Prozent, also 279 Euro. Arbeitslosenversicherung: 2,6 Prozent, deine Hälfte sind 1,3 Prozent. Macht 39 Euro.',
    dict(type='steps', title='Rente & Arbeitslosigkeit', basis='Beitragssätze 2026 · Hälfte trägt der Arbeitgeber', lines=[dict(t='RV 18,6 % ÷ 2 = 9,3 % von 3.000 €', v=eur(n3['sv_rv'], 2)), dict(t='AV 2,6 % ÷ 2 = 1,3 % von 3.000 €', v=eur(n3['sv_av'], 2))]))
add(A, nid(A), 'Krankenversicherung: allgemeiner Satz 14,6 Prozent plus Zusatzbeitrag der Kasse. Im Schnitt sind das 2,9 Prozent. Deine Hälfte: 8,75 Prozent, also 262,50 Euro. Bei einer teureren Kasse wird es mehr.',
    dict(type='steps', title='Krankenversicherung', basis='Zusatzbeitrag: rechnerischer Durchschnitt 2026, deine Kasse kann abweichen', lines=[dict(t='14,6 % ÷ 2', v='7,30 %'), dict(t='+ Zusatz 2,9 % ÷ 2', v='1,45 %'), dict(t='= 8,75 % von 3.000 €', v=eur(n3['sv_kv'], 2), total=True)]))
add(A, nid(A), 'Pflegeversicherung: 3,6 Prozent, deine Hälfte 1,8. Ab 23 und ohne Kinder kommen 0,6 Prozentpunkte dazu, die du allein trägst. Macht 2,4 Prozent, also 72 Euro.',
    dict(type='steps', title='Pflegeversicherung', basis='Kinderlosenzuschlag ab 23 · in Sachsen abweichende Aufteilung', lines=[dict(t='3,6 % ÷ 2', v='1,8 %'), dict(t='+ Kinderlos-Zuschlag', v='0,6 %'), dict(t='= 2,4 % von 3.000 €', v=eur(n3['sv_pv'], 2), total=True)]))
add(A, nid(A), 'Warum ab 23? So steht es im Gesetz: Den Zuschlag zahlen Kinderlose ab dem 23. Geburtstag, vorher nicht. Mit Kind fällt er weg. Bei 3.000 Euro sind das 18 Euro weniger Pflegebeitrag. Netto bleiben aber nur rund 13 Euro mehr, weil die Lohnsteuer minimal steigt.',
    dict(type='compare', title='Kinderlos-Zuschlag bei 3.000 €', left=dict(label='kinderlos, ab 23', value=n3['netto'], decimals=2, suffix=' €'), right=dict(label='mit Kind', value=L1['netto_3000_mit_kind'], decimals=2, suffix=' €', dark=True),
         delta=f"+{eur(L1['kinder_vs_kinderlos_3000'], 2)} netto", deltaTone='plus', note=f"Pflege −{eur(L1['pv_kinderlos_zuschlag_3000'], 2)}, Lohnsteuer leicht höher"))
add(A, nid(A), 'Summe Sozialversicherung: 652,50 Euro, das sind 21,75 Prozent. Diese Quote bleibt bis zur Beitragsbemessungsgrenze fast gleich, egal ob du 2.000 oder 4.000 Euro verdienst.',
    dict(type='bignum', label='Sozialversicherung gesamt', value=n3['sv_summe'], decimals=2, suffix=' €', tone='minus', sub='= 21,75 % vom Brutto (kinderlos, ab 23)'))
add(A, nid(A), 'Was heißt Beitragsbemessungsgrenze? Bis zu dieser Grenze zahlst du Prozent vom Brutto, darüber nichts mehr. In der Kranken- und Pflegeversicherung liegt sie 2026 bei 5.812,50 Euro im Monat. Mehr als rund 509 Euro Krankenkassenbeitrag zahlst du also nicht, beim durchschnittlichen Zusatzbeitrag. In der Rente liegt die Grenze bei 8.450 Euro. Deshalb sinkt die Quote bei hohen Gehältern. Bei 7.000 Euro brutto liegt sie schon knapp unter 20 Prozent.',
    dict(type='steps', title='Beitragsbemessungsgrenzen 2026', basis='AN-Anteile · Ø-Zusatzbeitrag 2,9 % · kinderlos ab 23', lines=[dict(t='Grenze Kranken/Pflege', v='5.812,50 €'), dict(t='max. KV-Anteil (8,75 %)', v=eur(bbg['kv_max_an_2026'], 2)),
      dict(t='Grenze Rente/Arbeitslos', v='8.450 €'), dict(t='max. RV-Anteil (9,3 %)', v=eur(bbg['rv_max_an_2026'], 2)), dict(t='SV-Quote bei 7.000 €', v=f"{de(bbg['sv_quote_7000'], 1)} %", total=True)]))
add(A, nid(A), 'Und das Geld ist nicht einfach weg: Daraus entstehen Rentenpunkte, dein Krankenversicherungsschutz und ein Anspruch auf Arbeitslosengeld.',
    dict(type='list', title='Was du dafür bekommst', items=['Rentenansprüche', 'Kranken- & Pflegeschutz', 'Arbeitslosengeld-Anspruch']))
# ---- Kapitel 2: Lohnsteuer ----
add(A, nid(A), 'Jetzt zur Lohnsteuer. Sie ist komplizierter, weil sie nicht einfach ein Prozentsatz vom Brutto ist.',
    dict(type='chapter', no=2, title='Lohnsteuer'), 'Kapitel 2: Lohnsteuer')
add(A, nid(A), 'Zuerst wird vom Jahresbrutto einiges abgezogen: 1.230 Euro Arbeitnehmer-Pauschbetrag und 36 Euro Sonderausgaben-Pauschale. Dazu kommt die sogenannte Vorsorgepauschale. Sie bildet deine Sozialbeiträge ab, hier 7.254 Euro.',
    dict(type='waterfall', title='VOM BRUTTO ZUM STEUERPFLICHTIGEN', width=1100, basis='Modell Lohnsteuerabzug 2026 (vereinfacht) · Vorsorgepauschale inkl. AV-Regel ab 2026 [PRÜFEN Details]', items=[
      dict(label='Jahresbrutto', value=36000, kind='start'), dict(label='Arbeitnehmer-Pauschbetrag', value=1230, kind='minus'), dict(label='Sonderausgaben-Pauschale', value=36, kind='minus'),
      dict(label='Vorsorgepauschale', value=n3['vorsorgepauschale'], kind='minus'), dict(label='zu versteuern', value=n3['zve_jahr'], kind='total')]))
add(A, nid(A), 'Wie kommt diese Zahl zustande? Der Rentenbeitrag zählt voll. Bei der Krankenversicherung wird mit einem etwas niedrigeren Satz gerechnet, dazu kommt die Pflege. Die Arbeitslosenversicherung zählt seit 2026 nur, solange Kranken, Pflege und Arbeitslos zusammen 1.900 Euro im Jahr nicht übersteigen. Bei 3.000 Euro liegen Kranken und Pflege schon bei 3.906 Euro. Für die Arbeitslosenversicherung bleibt also null.',
    dict(type='steps', title='Vorsorgepauschale bei 3.000 €', basis='vereinfacht nach § 39b EStG · Höchstbetrag KV+PV+AV 1.900 €/Jahr ab 2026 [PRÜFEN mit BMF-Rechner]', lines=[
      dict(t='Rente 9,3 % von 36.000 €', v=eur(vt3['rv'])), dict(t='Kranken (14,0 % + 2,9 %) ÷ 2', v=eur(vt3['kv'])), dict(t='Pflege 2,4 %', v=eur(vt3['pv'])),
      dict(t=f"Arbeitslos {eur(vt3['av_voll'])}: KV+PV > 1.900 €", v=eur(vt3['av_ansatz']), tone='minus'), dict(t='= Vorsorgepauschale', v=eur(vt3['summe']), total=True)]))
add(A, nid(A), 'Auf diese 27.480 Euro wird der Einkommensteuertarif angewendet. Die ersten 12.348 Euro sind steuerfrei, das ist der Grundfreibetrag.',
    dict(type='compare', left=dict(label='zu versteuern (Jahr)', value=n3['zve_jahr'], suffix=' €'), right=dict(label='davon steuerfrei', value=12348, suffix=' €', dark=True), delta='Grundfreibetrag 2026', deltaTone='plus'))
add(A, nid(A), 'Warum gerade dieser Betrag? Der Grundfreibetrag soll das Existenzminimum steuerfrei lassen, also das, was du mindestens zum Leben brauchst. Geteilt durch 12 sind das rund 1.029 Euro im Monat. Weil vorher noch Pauschalen und Vorsorgepauschale abgehen, darf dein Brutto sogar höher liegen. Der Azubi mit 1.100 Euro kommt nur auf rund 9.182 Euro zu versteuerndes Einkommen im Jahr. Lohnsteuer: null.',
    dict(type='steps', title='Grundfreibetrag 2026', basis='Azubi unter 23: ohne Kinderlos-Zuschlag', lines=[dict(t='12.348 € ÷ 12', v=eur(L1['monatlich_grundfreibetrag']) + '/Monat'),
      dict(t='Azubi: 1.100 € × 12', v=eur(L1['azubi_jahresbrutto'])), dict(t='− Pauschalen & Vorsorgepauschale', v='−' + eur(L1['azubi_jahresbrutto'] - n1['zve'], 2)),
      dict(t='= zu versteuern', v=eur(n1['zve'], 2), total=True), dict(t='Lohnsteuer', v=eur(n1['lohnsteuer']), tone='plus')]))
add(A, nid(A), 'Danach steigt der Steuersatz stufenlos, von 14 Prozent bis 42 Prozent. Wichtig sind zwei Kurven: der Grenzsteuersatz, also die Steuer auf den nächsten Euro, und der Durchschnittssteuersatz auf alles.',
    dict(type='line', title='Steuersatz nach zu versteuerndem Einkommen', unit='', yFormat='pct', yMax=45, xTicks=[10000, 30000, 50000, 70000, 90000], xFormat='{x}', xLabel='zu versteuerndes Einkommen (€/Jahr)', basis='§ 32a EStG 2026 · ohne Soli',
         series=[dict(name='Grenzsteuersatz', color='minus', points=L1['kurve_grenz']), dict(name='Durchschnitt', color='plus', points=L1['kurve_avg'])]))
add(A, nid(A), 'In unserem Beispiel liegt der Grenzsteuersatz bei 27 Prozent. Der Durchschnitt aber nur bei 12,8 Prozent. Das sind 3.517 Euro Steuer im Jahr, also gut 293 Euro im Monat.',
    dict(type='steps', title='Lohnsteuer bei 3.000 €', basis='Modell, weicht vom amtlichen Programmablaufplan um wenige Euro ab', lines=[dict(t='zu versteuern', v=eur(n3['zve_jahr'])), dict(t='Steuer laut Tarif (Jahr)', v=eur(n3['est_jahr'])), dict(t='÷ 12 Monate', v=eur(n3['lohnsteuer'], 2), total=True, tone='minus'), dict(t='Durchschnitt auf zvE', v=f"{de(n3['durchschnittsteuersatz_zve'],1)} %")]))
add(A, nid(A), 'Genau diese Lücke zwischen Grenz- und Durchschnittssteuersatz erklärt gleich zwei Mythen. Aber vorher rechnest du einmal selbst mit.',
    dict(type='title', title='Grenzsteuersatz ≠ Durchschnittssteuersatz', size=84, note='merken – kommt gleich wieder'))
# ---- Kapitel 3: Zum Mitrechnen 2.000 € ----
add(A, nid(A), 'Stift raus. Wir rechnen 2.000 Euro brutto komplett von Hand durch, mit denselben Annahmen wie eben.',
    dict(type='chapter', no=3, title='Zum Mitrechnen: 2.000 €'), 'Kapitel 3: Zum Mitrechnen – 2.000 €')
add(A, nid(A), 'Schritt eins, die Sozialversicherung. 9,3 Prozent Rente sind 186 Euro. Arbeitslosenversicherung: 26 Euro. Krankenversicherung: 175 Euro. Pflege: 48 Euro. Zusammen 435 Euro im Monat.',
    dict(type='steps', title='Schritt 1: Sozialversicherung', basis=BASIS_GEHALT, lines=[dict(t='RV 9,3 % von 2.000 €', v=eur(n2['sv_rv'], 2)), dict(t='AV 1,3 %', v=eur(n2['sv_av'], 2)), dict(t='KV 8,75 %', v=eur(n2['sv_kv'], 2)),
      dict(t='PV 2,4 %', v=eur(n2['sv_pv'], 2)), dict(t='= Sozialversicherung', v=eur(n2['sv_summe'], 2), total=True, tone='minus')]))
add(A, nid(A), 'Schritt zwei, aufs Jahr hochrechnen: 24.000 Euro. Davon gehen die beiden Pauschalen ab und die Vorsorgepauschale von 4.836 Euro. Auch hier zählt die Arbeitslosenversicherung nicht mit. Bleiben 17.898 Euro zu versteuern.',
    dict(type='waterfall', title='SCHRITT 2: 2.000 € × 12', width=1100, basis=f"Vorsorgepauschale: Rente {eur(vt2['rv'])} + KV {eur(vt2['kv'])} + PV {eur(vt2['pv'])} · AV {eur(vt2['av_ansatz'])} (KV+PV > 1.900 €)", items=[
      dict(label='Jahresbrutto', value=L1['jahresbrutto_2000'], kind='start'), dict(label='Arbeitnehmer-Pauschbetrag', value=1230, kind='minus'), dict(label='Sonderausgaben-Pauschale', value=36, kind='minus'),
      dict(label='Vorsorgepauschale', value=n2['vorsorgepauschale'], kind='minus'), dict(label='zu versteuern', value=n2['zve_jahr'], kind='total')]))
add(A, nid(A), 'Schritt drei, der Tarif. Von den 17.898 Euro liegen nur rund 5.550 Euro über dem Grundfreibetrag. Auf diesen Teil steigen die Sätze von 14 auf 24 Prozent. Ergebnis: 1.058 Euro Steuer im Jahr. Durch 12 sind das rund 88 Euro im Monat.',
    dict(type='steps', title='Schritt 3: Lohnsteuer', basis=f"Grenzsteuersatz hier {de(L1['grenz_bei_zve_2000'], 0)} % · Durchschnitt auf zvE {de(n2['durchschnittsteuersatz_zve'], 1)} %", lines=[
      dict(t='zu versteuern', v=eur(n2['zve_jahr'])), dict(t='− Grundfreibetrag', v='−12.348 €'), dict(t='= über dem Freibetrag', v=eur(L1['ueber_gfb_2000'])),
      dict(t='Steuer laut Tarif (Jahr)', v=eur(n2['est_jahr'])), dict(t='÷ 12 Monate', v=eur(n2['lohnsteuer'], 2), total=True, tone='minus')]))
add(A, nid(A), 'Schritt vier, alles zusammen. Von 2.000 Euro gehen 435 Euro Sozialversicherung ab. Dazu rund 88 Euro Lohnsteuer. Es bleiben 1.476,83 Euro. Hier ist die Steuer nur ein kleiner Teil: Die Sozialversicherung ist fast fünfmal so groß.',
    dict(type='waterfall', title='GEHALT 2.000 € · KLASSE I', width=1100, decimals=2, basis=BASIS_GEHALT, note=f"SV ≈ {de(L1['sv_zu_lst_2000'], 1)} × Lohnsteuer", items=[dict(label='Brutto', value=2000, kind='start'),
      dict(label='Rentenversicherung', value=n2['sv_rv'], kind='minus'), dict(label='Arbeitslosenversicherung', value=n2['sv_av'], kind='minus'), dict(label='Krankenversicherung', value=n2['sv_kv'], kind='minus'),
      dict(label='Pflegeversicherung', value=n2['sv_pv'], kind='minus'), dict(label='Lohnsteuer', value=n2['lohnsteuer'], kind='minus'), dict(label='NETTO', value=n2['netto'], kind='total')]))
add(A, nid(A), 'So findest du das auf deiner Gehaltsabrechnung wieder. Oben steht das Gesamtbrutto. Dann das Steuer- und das Sozialversicherungs-Brutto, meist gleich, außer bei Extras wie Sachbezügen. Danach Lohnsteuer, Soli und Kirchensteuer. Dann die vier Versicherungen, jeweils nur dein Anteil. Darunter das Netto. Und ganz unten der Auszahlungsbetrag. Der kann kleiner sein, wenn zum Beispiel noch ein Jobticket abgeht.',
    dict(type='list', title='Deine Gehaltsabrechnung', size=44, items=['Gesamtbrutto', 'Steuer-Brutto & SV-Brutto', 'Lohnsteuer · Soli · Kirchensteuer', 'KV · RV · AV · PV (dein Anteil)', 'Nettoentgelt', 'Auszahlungsbetrag'], note='Bezeichnungen je nach Lohnprogramm verschieden'))
add(A, nid(A), 'Zwei Zeilen stehen bei dir vermutlich auf null. Der Soli greift erst, wenn deine Lohnsteuer im Jahr über 20.350 Euro liegt. Und die Kirchensteuer fällt nur an, wenn du Mitglied bist. In unseren Beispielen ist sie nicht eingerechnet.',
    dict(type='bignum', label='Soli-Freigrenze (Lohnsteuer pro Jahr)', value=20350, suffix=' €', sub=f"zum Vergleich bei 3.000 € brutto: {eur(n3['est_jahr'])}", note='Kirchensteuer: nicht eingerechnet'))
# ---- Kapitel 4: Vergleich ----
add(A, nid(A), 'Jetzt vier Gehälter im Vergleich. Ein Azubi mit 1.100 Euro zahlt keine Lohnsteuer, das hast du eben gesehen. Ihm bleiben 867,35 Euro. Bei 2.000 Euro bleiben rund 1.477. Bei 3.000 sind es 2.054. Und bei 4.000 rund 2.606 Euro.',
    dict(type='bars', title='Netto im Vergleich (Klasse I)', suffix=' €', decimals=2, basis='1.100 €: Azubi unter 23 (kein Kinderlos-Zuschlag) · übrige: kinderlos ab 23', items=[
      dict(label='1.100 € brutto', value=n1['netto']), dict(label='2.000 € brutto', value=n2['netto']), dict(label='3.000 € brutto', value=n3['netto'], highlight=True), dict(label='4.000 € brutto', value=n4['netto'])]), 'Kapitel 4: 1.100 bis 4.000 € im Vergleich')
add(A, nid(A), 'Die Abzugsquote steigt mit dem Gehalt. Beim Azubi sind es 21 Prozent. Bei 4.000 Euro schon 34,9 Prozent. Der Grund ist allein die Steuer, die Sozialabgaben bleiben prozentual fast gleich.',
    dict(type='bars', title='Abzüge in % vom Brutto', suffix=' %', decimals=1, max=40, items=[dict(label='1.100 €', value=round((1100 - n1['netto']) / 1100 * 100, 1)), dict(label='2.000 €', value=round((2000 - n2['netto']) / 2000 * 100, 1)),
      dict(label='3.000 €', value=round((3000 - n3['netto']) / 3000 * 100, 1), highlight=True), dict(label='4.000 €', value=round((4000 - n4['netto']) / 4000 * 100, 1))]))
# ---- Kapitel 5: Arbeitgeberseite ----
add(A, nid(A), 'Jetzt die andere Seite. Dein Arbeitgeber zahlt auf dein Brutto noch einmal seinen Anteil obendrauf.',
    dict(type='chapter', no=5, title='Die Arbeitgeberseite'), 'Kapitel 5: Arbeitgeberseite')
add(A, nid(A), 'Rente 279 Euro, Krankenversicherung 262,50. Dazu Pflege 54 und Arbeitslosenversicherung 39 Euro. Zusammen 634,50 Euro. Ohne Umlagen und Unfallversicherung, die echten Kosten liegen also eher höher.',
    dict(type='waterfall', title='ARBEITGEBER-KOSTEN', width=1100, decimals=2, basis='2026 · ohne Umlagen U1–U3, Insolvenzgeld, Unfallversicherung', items=[dict(label='Dein Brutto', value=3000, kind='start'),
      dict(label='+ Rente (AG)', value=ag['rv'], kind='plus'), dict(label='+ Kranken (AG)', value=ag['kv'], kind='plus'), dict(label='+ Pflege (AG)', value=ag['pv'], kind='plus'), dict(label='+ Arbeitslos (AG)', value=ag['av'], kind='plus'),
      dict(label='Kosten gesamt', value=3000 + ag['summe'], kind='total')]))
add(A, nid(A), 'Dein Arbeitsplatz kostet also mindestens 3.634,50 Euro im Monat. Bei dir kommen 2.054 an. Von jedem Euro, den du kostest, landen rund 57 Cent auf deinem Konto.',
    dict(type='compare', left=dict(label='Kosten Arbeitgeber', value=3000 + ag['summe'], decimals=2, suffix=' €'), right=dict(label='bei dir netto', value=n3['netto'], suffix=' €', dark=True), delta='≈ 57 Cent pro Euro', deltaTone='minus'))
# ---- Kapitel 6: Mythen ----
add(A, nid(A), 'Zwei Mythen, die du sicher schon gehört hast.',
    dict(type='chapter', no=6, title='Zwei Gehalts-Mythen'), 'Kapitel 6: Zwei Mythen')
g = L1['grenz_3000_3100']
add(A, nid(A), 'Mythos eins: Mit einer Gehaltserhöhung rutschst du in eine höhere Stufe und hast weniger Netto. Falsch. Von 100 Euro mehr bleiben dir gut 56 Euro. Der höhere Satz gilt nur für die zusätzlichen Euros.',
    dict(type='myth', no='#1', myth='Mit einer Gehaltserhöhung hast du weniger Netto.', verdict='FALSCH', fact=f"+100 € brutto = +{eur(g['plus_netto'],2)} netto", note='Ausnahme: wegfallende Sozialleistungen'))
w = Z['S06']
add(A, nid(A), 'Mythos zwei: Weihnachtsgeld wird höher besteuert. Halb wahr. Von 1.500 Euro bleiben rund 844 Euro. Auf die Einmalzahlung wirkt die Progression wie auf jeden zusätzlichen Euro, hier 22 Prozent Lohnsteuer statt knapp 10 im Durchschnitt. Einen Sondertarif gibt es aber nicht.',
    dict(type='myth', no='#2', myth='Weihnachtsgeld wird höher besteuert.', verdict='HALB WAHR', fact=f"Von 1.500 € bleiben {eur(w['netto'],2)} ({de(w['netto_quote'],0)} %)"))
# ---- Kapitel 7: 2027 ----
add(A, nid(A), 'Zum Schluss: Was ändert sich ab Januar 2027? Hier trennen wir sauber zwischen beschlossen und geplant. Stand dieses Videos ist der 9. Dezember 2026.',
    dict(type='chapter', no=7, title='2027: fest oder geplant?'), 'Kapitel 7: 2027 – fest oder geplant?')
add(A, nid(A), 'Amtlich fest ist: Der Mindestlohn steigt auf 14,60 Euro, die Minijob-Grenze auf 633 Euro. Bei 40 Stunden pro Woche sind das rund 121 Euro mehr brutto im Monat.',
    dict(type='steps', title='Amtlich beschlossen', basis='5. Mindestlohnanpassungsverordnung · § 8 Abs. 1a SGB IV', lines=[dict(t='Mindestlohn 13,90 € →', v='14,60 €'), dict(t='Minijob-Grenze 603 € →', v='633 €'),
      dict(t='+ brutto/Monat bei 40 h/Woche', v=eur(Z['S12']['mindestlohn_plus_monat_40h'], 2), total=True, tone='plus')]))
add(A, nid(A), 'Laut DRV-Meldung ebenfalls beschlossen: höhere Beitragsbemessungsgrenzen. In der Rente 8.850 Euro, in der Krankenversicherung 6.375 Euro im Monat. Das betrifft nur Gutverdiener. Wer über der Grenze liegt, zahlt beim durchschnittlichen Zusatzbeitrag bis zu 49 Euro mehr für die Krankenkasse.',
    dict(type='steps', title='Beschlossen laut Bericht', basis='SV-Rechengrößen 2027 laut DRV-Meldung · Ø-Zusatzbeitrag 2027 2,9 % laut Bericht · PV-Grenze [PRÜFEN]', lines=[
      dict(t='Grenze Rente 8.450 € →', v='8.850 €'), dict(t='Grenze Kranken 5.812,50 € →', v='6.375 €'), dict(t=f"max. KV-Anteil {eur(bbg['kv_max_an_2026'], 2)} →", v=eur(bbg['kv_max_an_2027'], 2)),
      dict(t='= mehr pro Monat (max.)', v='+' + eur(bbg['kv_plus_2027'], 2), total=True, tone='minus')]))
add(A, nid(A), 'Geplant, aber noch nicht beschlossen: die Einkommensteuerreform. Der Grundfreibetrag soll auf 12.564 Euro steigen. Das wären 216 Euro mehr steuerfrei im Jahr. Der Arbeitnehmer-Pauschbetrag soll um 200 auf 1.430 Euro wachsen. Was das netto bringt, hängt am ganzen neuen Tarif. Den rechnen wir erst durch, wenn er beschlossen ist.',
    dict(type='list', title='Nur Entwurf (Stand 09.12.2026)', items=[f"Grundfreibetrag 12.564 € (+{eur(e27['gfb_plus'])})", f"AN-Pauschbetrag 1.430 € (+{eur(e27['an_pausch_plus'])})", 'neuer, flacherer Tarif'], note='BT-Drs. 21/8235 · vor Upload Stand prüfen'))
add(A, nid(A), 'Ebenfalls nur Entwurf: Der Pflegezuschlag für Kinderlose soll von 0,6 auf 0,9 Prozentpunkte steigen. Bei 3.000 Euro brutto wären das 9 Euro mehr Pflegebeitrag im Monat. Kommt die Reform nicht, gilt der Tarif von 2026 weiter, und unsere Rechnung bleibt die Basis.',
    dict(type='compare', title='Pflege-Kinderlosenzuschlag', left=dict(label='2026', value=0.6, decimals=1, suffix=' %'), right=dict(label='Entwurf 2027', value=0.9, decimals=1, suffix=' %', dark=True),
         delta=f"+{eur(e27['pv_zuschlag_plus_3000'])}/Monat bei 3.000 € (Entwurf)", deltaTone='minus', note='Pflegeneuordnungsgesetz: nicht beschlossen'))
add(A, nid(A), 'Zusammengefasst: Von 3.000 Euro brutto bleiben 2.054. Rund 70 Prozent der Abzüge sind Sozialversicherung, nur 30 Prozent Steuer. Der Steuersatz steigt mit dem Einkommen, aber immer nur auf die zusätzlichen Euros.',
    dict(type='list', title='Merken', items=['3.000 € brutto → 2.054 € netto', '≈ 70 % der Abzüge: Sozialversicherung', 'Höherer Satz nur auf zusätzliche Euros', 'Arbeitgeber zahlt ≈ 21 % obendrauf']), 'Zusammenfassung')
add(A, nid(A), 'Deine eigene Zahl kannst du mit dem offiziellen Abgabenrechner des Finanzministeriums prüfen. Alle Quellen und unseren Rechenweg findest du in der Beschreibung.',
    dict(type='sources', lines=['§ 32a EStG (Tarif 2026)', 'Beitragssätze SV 2026 (DRV, GKV-Spitzenverband)', 'Vorsorgepauschale § 39b EStG (AV-Höchstbetrag 1.900 €) [PRÜFEN]', 'SV-Rechengrößen 2027 (laut DRV-Bericht)', 'Eigene Modellrechnung, Rechenweg in der Beschreibung', 'Keine Steuerberatung · Beispielrechnung']))
add(A, nid(A), 'Welche Zeile auf deinem Gehaltszettel hat dich am meisten überrascht? Schreib es in die Kommentare. Im nächsten Video rechnen wir nach, was aus 100 Euro im Monat wirklich wird.',
    dict(type='cta', question='Welche Zeile hat dich überrascht?', sub='Nächstes Video: 100 € im Monat', size=70), 'Endscreen')
add(A, nid(A), 'Nachgerechnet.', dict(type='title', title='', sub=''), None)
A['scenes'][-1]['minSec'] = 20  # Endscreen-Fläche

# ----------------------------- LV2 -----------------------------
L2 = Z['LV2']; st = L2['steuer_modell_5pct']
LV2 = dict(id='LV2', format='long', series='wachstum', tag='100 € im Monat, ehrlich',
  titles=[('100 € im Monat sparen: Was nach Inflation und Steuern wirklich bleibt', 9), ('„100 € im Monat machen dich reich“ – nachgerechnet', 9), ('Zinseszins ehrlich gerechnet: 48.000 € eingezahlt, und dann?', 8),
          ('100 € sparen für 40 Jahre: 3 Szenarien, Inflation, Steuern', 8), ('Was aus 100 € im Monat wird (mit Rechenweg)', 7), ('Die Zinseszins-Rechnung, die dir keiner zeigt', 6), ('Sparen mit wenig Geld: Modellrechnung ohne Schönfärben', 7),
          ('148.252 € oder 58.879 €? Beides stimmt.', 8), ('Zinseszins, Inflation, Abgeltungsteuer – einfach erklärt', 7), ('Lohnt sich 100 € im Monat zu sparen? Nachgerechnet', 8)],
  thumbs=['Zwei Kurven auf Karopapier, Endwerte „148.252 €“ vs. „58.879 €“, Text „BEIDES STIMMT?“', 'Stempel „JEIN“ über „100 € = REICH?“', 'Kassenbon: 148.252 − Steuer − Inflation = 58.879', 'Gelber Textmarker „100 €/MONAT“ + rote Rotstift-Notiz „nach Inflation?“', 'Uhr aus Münzen, Text „40 JAHRE“'],
  sources=['Eigene Modellrechnung (Rechenweg in der Beschreibung)', '§ 32d, § 20 EStG (Abgeltungsteuer 25 % + Soli, Sparerpauschbetrag 1.000 €)', '§ 20 InvStG (Teilfreistellung 30 % Aktienfonds)', 'EZB-Inflationsziel 2 %', 'Destatis: Inflation 2020–2025'],
  chapters=[], scenes=[])
B = LV2
tg, r72, S4 = L2['tagesgeld_0_5pct'], L2['regel72'], Z['S04']
add(B, nid(B), '„100 Euro im Monat machen dich reich.“ Liest man ständig. Wir rechnen nach, mit Zinseszins, Inflation und Steuern. Und am Ende stehen zwei Zahlen, die beide stimmen: 148.252 Euro und 58.879 Euro.',
    dict(type='title', kicker='MODELLRECHNUNG', title='„100 € im Monat machen dich reich.“', sub='148.252 € oder 58.879 €?'), 'Intro')
add(B, nid(B), 'Vorab: Das ist eine Modellrechnung. Keine Anlageberatung, kein Produkt, keine Garantie. Wir zeigen nur die Mathematik dahinter, mit offenen Annahmen.',
    dict(type='list', title='Spielregeln', items=['Modellrechnung, keine Garantie', 'Keine Produkte, keine Empfehlung', 'Alle Annahmen offen', 'Rechenweg in der Beschreibung']))
# ---- Kapitel 1: Zinseszins ----
add(B, nid(B), 'Kapitel eins: Wie Zinseszins rechnet.', dict(type='chapter', no=1, title='Wie Zinseszins rechnet'), 'Kapitel 1: Zinseszins')
add(B, nid(B), 'Du legst jeden Monat 100 Euro zur Seite. Im Modell wächst das Geld mit 5 Prozent im Jahr, umgerechnet auf Monate. Nach einem Jahr hast du 1.200 Euro eingezahlt und 1.227 Euro Modellwert.',
    dict(type='steps', title='Jahr 1', basis='Monatszins = 1,05^(1/12) − 1 ≈ 0,407 % · Einzahlung am Monatsende', lines=[dict(t='12 × 100 €', v='1.200 €'), dict(t='Zinsen im 1. Jahr', v=eur(L2['zinsen_jahr1'], 2), tone='plus'), dict(t='Modellwert', v=eur(L2['ein_jahr_5pct'], 2), total=True)]))
add(B, nid(B), 'Zum Mitrechnen: 5 Prozent im Jahr heißen nicht einfach ein Zwölftel davon pro Monat. Der passende Monatszins ist 1,05 hoch ein Zwölftel minus eins, rund 0,407 Prozent. Im ersten Monat zahlst du 100 Euro ein, Zinsen gibt es noch keine. Im zweiten Monat bringen diese 100 Euro rund 41 Cent Zinsen. Danach wächst jeder Betrag weiter, auch die Cents.',
    dict(type='steps', title='Zum Mitrechnen: die ersten Monate', basis='Einzahlung jeweils am Monatsende · konformer Monatszins', lines=[dict(t='Monatszins 1,05^(1/12) − 1', v=f"{de(L2['monatszins_5pct_pct'], 3)} %"),
      dict(t='Ende Monat 1: Einzahlung', v='100,00 €'), dict(t='Monat 2: Zinsen auf 100 €', v='+' + eur(L2['zinsen_monat2'], 2), tone='plus'), dict(t='+ Einzahlung Monat 2', v='100,00 €'),
      dict(t='= Stand nach Monat 2', v=eur(L2['wert_monat2'], 2), total=True)]))
add(B, nid(B), 'Die Zinsen im ersten Jahr: rund 27 Euro. Klingt nach nichts, und das hat einen Grund. Dein Geld kommt ja erst nach und nach dazu. Jetzt spulen wir vor ins Jahr 40. Die Einzahlung ist dieselbe, wieder 1.200 Euro. Aber die Zinsen in diesem einen Jahr: rund 7.028 Euro. Ab Jahr 15 bringen die Zinsen im Modell jedes Jahr mehr, als du selbst einzahlst.',
    dict(type='bars', title='Zinsen in einem einzigen Jahr (5 %-Modell)', suffix=' €', decimals=0, items=[dict(label='Jahr 1', value=L2['zinsen_jahr1']), dict(label='Jahr 40', value=L2['zinsen_jahr40'], highlight=True),
      dict(label='deine Einzahlung pro Jahr', value=1200, tone='muted')], note=f"ab Jahr {L2['erstes_jahr_zinsen_ueber_1200']}: Zinsen > Einzahlung"))
add(B, nid(B), 'Zinsen auf Zinsen, Jahr für Jahr. Nach zehn Jahren stehen im Modell 15.436 Euro da. Nach 40 Jahren 148.252 Euro. Eingezahlt hast du davon 48.000.',
    dict(type='line', title='100 € im Monat, 5 % Modell', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: 5 % p. a. konstant · ohne Kosten & Steuern · keine Garantie',
         series=[dict(name='Eingezahlt', color='muted', dash=True, points=L2['eing_kurve']), dict(name='Modellwert', color='plus', fill=True, points=L2['5pct']['kurve'])]))
add(B, nid(B), 'Achte auf die Form der Kurve. Der größte Zuwachs passiert am Ende. In den letzten zehn Jahren kommen fast 67.000 Euro dazu. Davon sind nur 12.000 Euro deine eigenen Einzahlungen.',
    dict(type='compare', left=dict(label='Jahr 30', value=L2['wert_30j_5pct'], suffix=' €'), right=dict(label='Jahr 40', value=L2['5pct']['wert'], suffix=' €', dark=True), delta=f"+{eur(L2['zuwachs_j31_40'])} in 10 Jahren", deltaTone='plus'))
add(B, nid(B), 'Eine Faustregel zum Kopfrechnen: die 72er-Regel. 72 geteilt durch den Zinssatz ergibt grob die Jahre, bis sich Geld verdoppelt. Bei 3 Prozent sind das 24 Jahre. Bei 5 Prozent gut 14 Jahre. Bei 7 Prozent gut 10. Exakt gerechnet liegt die Regel jeweils nur wenige Monate daneben.',
    dict(type='steps', title='72er-Regel: Jahre bis zur Verdopplung', lines=[dict(t=f"72 ÷ {p} = {de(r72[p]['regel'], 1)} Jahre", v=f"exakt {de(r72[p]['exakt'], 1)}", total=(p == '5')) for p in ('3', '5', '7')]))
# ---- Kapitel 2: Zeit oder Rate ----
add(B, nid(B), 'Kapitel zwei: Was wirkt stärker, früher anfangen oder mehr einzahlen?', dict(type='chapter', no=2, title='Zeit oder Rate?'), 'Kapitel 2: Zeit oder Rate?')
add(B, nid(B), 'Ein Beispiel mit 50 Euro im Monat, jeweils bis 67. Person A startet mit 25 und zahlt 25.200 Euro ein. Person B startet mit 35 und zahlt 19.200 Euro ein. Im 5-Prozent-Modell hat A am Ende rund 82.982 Euro. B kommt nur auf rund 46.206.',
    dict(type='line', title='50 € im Monat bis 67: Start mit 25 vs. 35', xTicks=[0, 10, 20, 30, 42], xLabel='Jahre ab Alter 25', basis='Modell: 5 % p. a. konstant · ohne Kosten & Steuern · keine Garantie',
         series=[dict(name='Start mit 25', color='plus', points=S4['kurve25']), dict(name='Start mit 35', color='minus', points=S4['kurve35'])]))
add(B, nid(B), 'Der Unterschied beim Einzahlen: 6.000 Euro. Der Unterschied am Ende: rund 36.777 Euro. Die zehn Jahre Vorsprung arbeiten also kräftig mit. Um gleichzuziehen, bräuchte B knapp 90 Euro im Monat. Fast doppelt so viel.',
    dict(type='compare', left=dict(label='Start mit 25', value=S4['start25_wert'], suffix=' €'), right=dict(label='Start mit 35', value=S4['start35_wert'], suffix=' €', dark=True),
         delta=f"B bräuchte {eur(S4['aufhol_rate_start35'], 2)}/Monat statt 50 €", deltaTone='minus'))
add(B, nid(B), 'Und die Rate? Die wirkt ganz linear. Doppelte Rate, doppelter Endwert. Aus 25 Euro im Monat werden im Modell rund 37.000 Euro. Aus 50 Euro rund 74.000. Aus 100 Euro rund 148.000. Zeit wirkt also exponentiell, die Rate nur linear. Kleine Raten folgen trotzdem derselben Mathematik.',
    dict(type='bars', title='40 Jahre, 5 %-Modell: Rate wirkt linear', suffix=' €', decimals=0, items=[dict(label='25 € im Monat', value=L2['sparrate']['25']), dict(label='50 € im Monat', value=L2['sparrate']['50']),
      dict(label='100 € im Monat', value=L2['sparrate']['100'], highlight=True)]))
# ---- Kapitel 3: Annahmen ----
add(B, nid(B), 'Kapitel drei: Die Annahme entscheidet alles.', dict(type='chapter', no=3, title='Die Annahme entscheidet'), 'Kapitel 3: Szenarien & Kosten')
add(B, nid(B), 'Kurz zu den Begriffen. Zins ist vorher fest vereinbart. Rendite ist das, was am Ende tatsächlich herauskommt, mit allen Gewinnen und Verlusten. Im Modell behandeln wir beides gleich: als festen Prozentsatz pro Jahr. Genau das ist die größte Vereinfachung in diesem Video.',
    dict(type='title', title='Zins ≠ Rendite', size=96, note='im Modell: beides als fester Satz pro Jahr'))
add(B, nid(B), 'Niemand weiß, welcher Zins oder welche Rendite in 40 Jahren herauskommt. Deshalb drei Szenarien. Bei 3 Prozent werden daraus rund 91.719 Euro. Bei 5 Prozent 148.252. Bei 7 Prozent sogar 247.154 Euro.',
    dict(type='line', title='Drei Annahmen, 100 € im Monat', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: jeweils konstant · in der Realität schwanken Renditen · keine Garantie',
         series=[dict(name='3 %', color='muted', points=L2['3pct']['kurve']), dict(name='5 %', color='plus', points=L2['5pct']['kurve']), dict(name='7 %', color='#B35C00', points=L2['7pct']['kurve'])]))
add(B, nid(B), 'Wichtig: In der Realität kommt keine Rendite gleichmäßig. Es gibt gute und schlechte Jahre, und die Reihenfolge spielt eine Rolle. Unser Modell glättet das bewusst.',
    dict(type='title', title='Echte Renditen schwanken.', size=88, note='das Modell glättet – die Realität nicht'))
add(B, nid(B), 'Und ohne Kursschwankungen? Nehmen wir ein Tagesgeld-Szenario mit angenommenen 0,5 Prozent Zins, und zwar über die ganze Zeit. Dann werden aus 48.000 Euro rund 53.112 Euro. In heutiger Kaufkraft sind das bei 2 Prozent Inflation nur etwa 24.054 Euro. Weniger Schwankung heißt hier: deutlich weniger Wachstum.',
    dict(type='bars', title='Nach 40 Jahren, 100 € im Monat (Modell)', suffix=' €', decimals=0, basis='Zinssätze über 40 Jahre konstant angenommen · keine Garantie', items=[
      dict(label='0 % (unverzinst)', value=L2['nur_sparen_0pct']['wert']), dict(label='0,5 % (Tagesgeld-Szenario)', value=tg['wert'], highlight=True), dict(label='3 %', value=L2['3pct']['wert']),
      dict(label='5 %', value=L2['5pct']['wert']), dict(label='7 %', value=L2['7pct']['wert'])]))
add(B, nid(B), 'Und Kosten fehlen noch. Die wirken leise, weil sie jedes Jahr auf das gesamte angesparte Geld anfallen, nicht nur auf deine Einzahlung. Nehmen wir 1 Prozentpunkt Kosten pro Jahr an. Vereinfacht wird aus 5 Prozent dann effektiv 4. Das kostet im Modell 32.146 Euro Endwert. Rund 22 Prozent weniger, nur durch einen Prozentpunkt. Das sind rund zwei Drittel von allem, was du in 40 Jahren selbst einzahlst.',
    dict(type='compare', left=dict(label='5 % p. a.', value=L2['5pct']['wert'], suffix=' €'), right=dict(label='4 % p. a. (nach 1 % Kosten)', value=L2['4pct']['wert'], suffix=' €', dark=True),
         delta=f"−{eur(L2['kosten_effekt'])} (−{de(L2['kosten_anteil_endwert'], 1)} %)", deltaTone='minus', note=f"vereinfacht: Rendite minus Kosten · = {de(L2['kosten_vs_einzahlung'], 0)} % der Einzahlungen"))
# ---- Kapitel 4: Inflation ----
add(B, nid(B), 'Kapitel vier: Inflation.', dict(type='chapter', no=4, title='Inflation'), 'Kapitel 4: Inflation')
add(B, nid(B), 'Warum rechnen wir überhaupt in heutiger Kaufkraft? Weil du in 40 Jahren keine Zahlen kaufst, sondern Miete, Essen und Fahrkarten. Und die kosten dann mehr. Die Frage ist also nicht, wie viele Euro auf dem Konto stehen. Sondern, was du dir davon kaufen kannst.',
    dict(type='title', title='Nominal ≠ real', size=96, note='real = in Preisen von heute'))
add(B, nid(B), 'Diese 148.252 Euro gibt es erst in 40 Jahren, und dann kaufen sie weniger als heute. Nehmen wir das Inflationsziel der EZB von 2 Prozent im Jahr an, entspricht das in heutiger Kaufkraft etwa 67.142 Euro.',
    dict(type='line', title='Nominal vs. heutige Kaufkraft (5 %-Modell)', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Inflation 2 % p. a. angenommen (EZB-Ziel)',
         series=[dict(name='nominal', color='plus', points=L2['5pct']['kurve']), dict(name='in heutiger Kaufkraft', color='minus', points=L2['real_kurve_5pct'])]))
add(B, nid(B), 'Was heißen 2 Prozent über 40 Jahre? Rechne 1,02 hoch 40. Ergebnis: rund 2,2. Die Preise haben sich dann mehr als verdoppelt. Ein Euro von heute kauft in 40 Jahren nur noch so viel wie heute etwa 45 Cent. Auch die Faustregel von vorhin passt: Bei 2 Prozent halbiert sich die Kaufkraft nach rund 36 Jahren.',
    dict(type='steps', title='2 % Inflation, 40 Jahre', basis='Inflation konstant angenommen', lines=[dict(t='1,02 ^ 40', v=de(L2['inflation_faktor_40j'], 2)), dict(t='1 € heute in 40 Jahren', v=eur(L2['kaufkraft_1eur_40j'], 2) + ' Kaufkraft', tone='minus'),
      dict(t='72 ÷ 2 = Halbierung nach', v=f"{de(Z['S11']['halbierung_inflation_2']['regel'], 0)} J. (exakt {de(Z['S11']['halbierung_inflation_2']['exakt'], 0)})", total=True)]))
add(B, nid(B), 'Zum Vergleich: Liegen die 48.000 Euro einfach unverzinst herum, sind sie am Ende nur noch rund 21.739 Euro heutige Kaufkraft wert. Zur Erinnerung: In den fünf Jahren bis 2025 stiegen die Preise um 21,9 Prozent.',
    dict(type='compare', left=dict(label='48.000 € ohne Zins', value=48000, suffix=' €'), right=dict(label='heutige Kaufkraft', value=L2['nur_sparen_0pct']['real_2pct'], suffix=' €', dark=True), delta='2 % Inflation, 40 Jahre', deltaTone='minus'))
# ---- Kapitel 5: Steuern ----
add(B, nid(B), 'Kapitel fünf: Steuern.', dict(type='chapter', no=5, title='Steuern'), 'Kapitel 5: Steuern')
add(B, nid(B), 'Auf Kapitalerträge fallen in Deutschland 25 Prozent Abgeltungsteuer plus Solidaritätszuschlag an, zusammen 26,375 Prozent, ohne Kirchensteuer. 1.000 Euro Gewinn pro Jahr bleiben steuerfrei, der Sparerpauschbetrag. Wichtig: Besteuert wird nur der Gewinn. Deine eingezahlten 48.000 Euro stammen ja schon aus versteuertem Netto.',
    dict(type='steps', title='Die Regeln (vereinfacht)', basis='§ 32d, § 20 EStG · § 20 InvStG', lines=[dict(t='Abgeltungsteuer + Soli', v='26,375 %'), dict(t='Sparerpauschbetrag (ledig)', v='1.000 €/Jahr'), dict(t='Teilfreistellung Aktienfonds', v='30 %')]))
add(B, nid(B), 'Für Aktienfonds gilt zusätzlich eine Teilfreistellung: 30 Prozent der Gewinne bleiben steuerfrei. Der Grund: Fonds zahlen auf einen Teil ihrer Erträge schon selbst Steuern. Rechnen wir mit. Im Modell wird alles nach 40 Jahren auf einmal verkauft. Gewinn: rund 100.252 Euro. Davon 30 Prozent steuerfrei, das sind rund 30.076 Euro. Dann noch der Sparerpauschbetrag. Steuerpflichtig bleiben rund 69.177 Euro.',
    dict(type='waterfall', title='STEUER-MODELL BEI VERKAUF', width=1100, decimals=0, basis='Vereinfachung: Verkauf am Ende in einem Jahr, Vorabpauschale ignoriert, keine Kirchensteuer', items=[
      dict(label='Gewinn', value=st['gewinn'], kind='start'), dict(label='Teilfreistellung 30 %', value=st['teilfreistellung'], kind='minus'), dict(label='Sparerpauschbetrag', value=1000, kind='minus'), dict(label='steuerpflichtig', value=st['steuerpflichtig'], kind='total')]))
add(B, nid(B), 'Darauf 26,375 Prozent: rund 18.245 Euro Steuer. Das sind gut 18 Prozent des Gewinns. Nach Steuer bleiben rund 130.007 Euro.',
    dict(type='steps', title='Nach Steuer', lines=[dict(t='steuerpflichtig', v=eur(st['steuerpflichtig'])), dict(t='× 26,375 %', v='−' + eur(st['steuer']), tone='minus'), dict(t='= Anteil am Gewinn', v=f"{de(st['steuer_anteil_gewinn'], 1)} %"),
      dict(t='Modellwert nach Steuer', v=eur(st['nach_steuer']), total=True)]))
add(B, nid(B), 'Eine Sache haben wir vereinfacht ignoriert: die Vorabpauschale. Sie besteuert bei Fonds schon während der Laufzeit einen Teil der Erträge und wird beim Verkauf wieder vom Gewinn abgezogen. Sie verschiebt Steuer also eher nach vorn. Und das Tagesgeld-Szenario? Zinsen sind voll steuerpflichtig, ohne Teilfreistellung. Im Modell bleiben sie aber jedes Jahr unter dem Sparerpauschbetrag, höchstens rund 261 Euro. Vorausgesetzt, du hast sonst keine Kapitalerträge.',
    dict(type='list', title='Vereinfacht & angenommen', items=['Vorabpauschale: ignoriert', 'Kirchensteuer: nicht eingerechnet', 'Verkauf komplett im Jahr 40', f"Tagesgeld-Zinsen: max. {eur(tg['max_zinsen_jahr'])}/Jahr < 1.000 €"], note='Keine Steuerberatung'))
# ---- Kapitel 6: Ergebnis ----
add(B, nid(B), 'Kapitel sechs: Alles zusammen. Jetzt stapeln wir Zinseszins, Steuern und Inflation aufeinander, alles im 5-Prozent-Modell.', dict(type='chapter', no=6, title='Alles zusammen'), 'Kapitel 6: Ergebnis')
add(B, nid(B), 'Eingezahlt 48.000 Euro. Modellwert 148.252. Nach Steuer 130.007. Und in heutiger Kaufkraft bei 2 Prozent Inflation: 58.879 Euro. Das ist die ehrlichste der vier Zahlen.',
    dict(type='waterfall', title='100 € × 40 JAHRE · 5 %-MODELL', width=1100, decimals=0, basis='5 % p. a., 2 % Inflation, Steuer-Vereinfachung wie oben · keine Garantie', items=[
      dict(label='Modellwert', value=L2['5pct']['wert'], kind='start'), dict(label='Steuer (Modell)', value=st['steuer'], kind='minus'), dict(label='nach Steuer', value=st['nach_steuer'], kind='total'),
      dict(label='Inflation 40 Jahre', value=st['nach_steuer'] - st['nach_steuer_real_2pct'], kind='minus'), dict(label='heutige Kaufkraft', value=st['nach_steuer_real_2pct'], kind='total')]))
add(B, nid(B), 'Also: Machen 100 Euro im Monat reich? Jein. Aus 48.000 eingezahlten Euro werden im Modell real etwa 59.000. Das ist ein Plus an Kaufkraft, aber kein Reichtum. Im Tagesgeld-Szenario wäre real sogar weniger übrig, als du eingezahlt hast. Die Hebel, die du beeinflussen kannst, sind Zeit, Höhe der Rate und Kosten. Die Rendite selbst hast du nicht in der Hand.',
    dict(type='myth', no='#LV2', myth='100 € im Monat machen dich reich.', verdict='JEIN', fact='48.000 € rein → ≈ 58.879 € heutige Kaufkraft (Modell)', factSize=48, note=f"Tagesgeld-Szenario real: {eur(tg['real_2pct'])}"))
add(B, nid(B), 'Und noch einmal, was nicht im Modell steckt: Renditen schwanken, Verlustjahre kommen vor. Die Inflation ist nicht jedes Jahr gleich. Kosten hängen vom Produkt ab. Steuerregeln können sich in 40 Jahren ändern. Und deine persönliche Lage kennt dieses Video nicht.',
    dict(type='list', title='Nicht im Modell', items=['Schwankungen & Verlustjahre', 'Schwankende Inflation', 'Produktkosten', 'Vorabpauschale & künftige Steuerregeln', 'Deine persönliche Lage']), 'Grenzen des Modells')
add(B, nid(B), 'Darum zum Schluss noch einmal klar: Das ist keine Anlageberatung und keine Empfehlung, sondern eine Rechnung zum Nachvollziehen. Alle Formeln und Quellen stehen in der Beschreibung. Rechne gern selbst nach.',
    dict(type='sources', lines=['Eigene Modellrechnung: konformer Monatszins, Einzahlung Monatsende', '§ 32d, § 20 EStG; § 20 InvStG', 'EZB-Inflationsziel 2 %', 'Destatis VPI 2020 = 100 (2025: 121,9)', 'Keine Anlageberatung · keine Garantie']))
add(B, nid(B), 'Welche der vier Zahlen hättest du erwartet? Schreib es in die Kommentare. Und wie viel von deinem Gehalt überhaupt ankommt, haben wir im letzten Video nachgerechnet.',
    dict(type='cta', question='Welche der vier Zahlen hättest du erwartet?', sub='Brutto-Netto: letztes Video', size=70), 'Endscreen')
add(B, nid(B), 'Nachgerechnet.', dict(type='title', title='', sub=''), None)
B['scenes'][-1]['minSec'] = 20

for e in (LV1, LV2):
    json.dump(e, open(os.path.join(ROOT, 'episodes', f"{e['id']}.json"), 'w'), ensure_ascii=False, indent=1)
    words = sum(len(s['text'].split()) for s in e['scenes'])
    md = [f"# {e['id']} · {e['tag']} (Langvideo 16:9)", '', f"**Wörter:** {words} (≈ {words/140:.1f} min bei 140 W/Min, plus Pausen/Endscreen)", '', '## Titel-Varianten (Score)', *[f"- {t} ({s}/10)" for t, s in sorted(e['titles'], key=lambda x: -x[1])],
          '', '## Thumbnail-Ideen', *[f"{i+1}. {t}" for i, t in enumerate(e['thumbs'])], '', '## Kapitel', *[f"- {c['title']} (ab Szene {c['scene']})" for c in e['chapters']], '', '## Skript', '| Szene | Sprechtext | Bild |', '|---|---|---|']
    for s in e['scenes']:
        v = s['visual']; md.append(f"| {s['id']} | {s['text']} | {v['type']}: {v.get('title') or v.get('label') or v.get('myth') or v.get('question') or ''}{' · Annahmen: ' + v['basis'] if v.get('basis') else ''} |")
    md += ['', '## Quellen', *[f"- {q}" for q in e['sources']], '', '## Platzhalter', '- Affiliate: [AFFILIATE-PLATZHALTER – nur nach Rechtsprüfung, KEIN Broker/Depot, als „Werbung“ kennzeichnen]', '- Endscreen: letzte 20 s (Szene „Nachgerechnet.“) – YouTube-Endscreen-Elemente in YouTube Studio setzen',
           '- Hinweis im Video und in der Beschreibung: „Keine Anlageberatung / keine Steuerberatung · Modellrechnung“']
    open(os.path.join(ROOT, 'md', f"{e['id']}.md"), 'w').write('\n'.join(md) + '\n')
    print(e['id'], words, 'Wörter', len(e['scenes']), 'Szenen')
