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
  thumbs=['Kassenbon „3.000 → 2.054“ mit rotem Pfeil, Text „WO SIND 946 €?“', 'Gelbe Textmarker-Zahl „−31 %“ auf dunklem Tisch, kleiner Bon', 'Split: links „BRUTTO 3.000“, rechts „NETTO 2.065“, Stempel „NACHGERECHNET“',
          'Torte aus Kassenbon-Streifen (RV/KV/PV/AV/LSt) mit „=“-Stempel', 'Azubi-Bon „1.100 → 867“ vs. „4.000 → 2.606“, Text „WER ZAHLT WAS?“'],
  sources=['§ 32a EStG, Tarif 2026 (Steuerfortentwicklungsgesetz, BGBl. 2024 I Nr. 449)', '§ 39b EStG (Lohnsteuerabzug, Vorsorgepauschale, sonstige Bezüge)', 'Beitragssätze SV 2026: DRV, GKV-Spitzenverband, BMG', 'SV-Rechengrößen 2027 (DRV-Meldung 20.11.2026, laut Bericht)', '5. Mindestlohnanpassungsverordnung; § 8 Abs. 1a SGB IV', 'Einkommensteuerreformgesetz 2027: BT-Drs. 21/8235 (Entwurf) [PRÜFEN Stand vor Upload]'],
  chapters=[], scenes=[])

def add(ep, sid, text, visual, chapter=None):
    if chapter:
        ep['chapters'].append(dict(scene=sid, title=chapter))
    ep['scenes'].append(dict(id=sid, text=text, visual=visual))

A = LV1
add(A, 'c00', 'Von 3.000 Euro brutto kommen bei dir 2.054 Euro an. 946 Euro gehen vorher weg. In diesem Video rechnen wir jeden einzelnen Euro nach: wohin er geht, warum, und was davon zurückkommt.',
    dict(type='title', kicker='BRUTTO 3.000 €', title='Netto 2.054 €. Wo sind 946 €?', sub='Jeder Euro, nachgerechnet'), 'Intro')
add(A, 'c01', 'Dazu schauen wir uns Gehälter von 1.100 bis 4.000 Euro an, die Arbeitgeberseite, zwei verbreitete Mythen und das, was sich ab Januar 2027 sicher ändert. Alles sind Beispielrechnungen, keine Steuerberatung.',
    dict(type='list', title='Heute', items=['Die Abzüge, Zeile für Zeile', 'Lohnsteuer verstehen', '1.100 bis 4.000 € im Vergleich', 'Arbeitgeberseite & Mythen', '2027: was fest ist']))
add(A, 'c02', 'Unser Standardbeispiel: Steuerklasse eins, kinderlos, keine Kirchensteuer, durchschnittlicher Zusatzbeitrag der Krankenkasse, Rechtsstand 2026.',
    dict(type='steps', title='Annahmen', lines=[dict(t='Jahr', v='2026'), dict(t='Steuerklasse', v='I'), dict(t='Kinder', v='keine'), dict(t='Kirchensteuer', v='nein'), dict(t='KV-Zusatzbeitrag', v='2,9 % (Ø)')]))
add(A, 'c03', 'Erst das Gesamtbild. Vom Brutto gehen vier Sozialversicherungen ab und die Lohnsteuer. Solidaritätszuschlag fällt bei diesem Gehalt nicht an.',
    dict(type='waterfall', title='GEHALT 3.000 € · KLASSE I', width=1100, decimals=2, basis=BASIS_GEHALT, items=[dict(label='Brutto', value=3000, kind='start'), dict(label='Rentenversicherung', value=n3['sv_rv'], kind='minus'),
      dict(label='Arbeitslosenversicherung', value=n3['sv_av'], kind='minus'), dict(label='Krankenversicherung', value=n3['sv_kv'], kind='minus'), dict(label='Pflegeversicherung', value=n3['sv_pv'], kind='minus'),
      dict(label='Lohnsteuer', value=n3['lohnsteuer'], kind='minus'), dict(label='NETTO', value=n3['netto'], kind='total')]), 'Die Abrechnung im Überblick')
add(A, 'c04', 'Zusammen sind das 946 Euro, also 31,5 Prozent. Und jetzt kommt das, was viele überrascht: Der größte Block ist nicht die Steuer. Es sind die Sozialabgaben mit 652,50 Euro.',
    dict(type='bars', title='Wohin die 946 € gehen', suffix=' €', decimals=2, items=[dict(label='Sozialversicherung', value=n3['sv_summe'], highlight=True), dict(label='Lohnsteuer', value=n3['lohnsteuer'])]))
add(A, 'c05', 'Fangen wir mit der Sozialversicherung an. Das Prinzip: Für jede Versicherung gibt es einen Beitragssatz, und den teilen sich meist du und dein Arbeitgeber zur Hälfte.',
    dict(type='chapter', no=1, title='Sozialversicherung'), 'Kapitel 1: Sozialversicherung')
add(A, 'c06', 'Rentenversicherung: 18,6 Prozent, deine Hälfte sind 9,3 Prozent, also 279 Euro. Arbeitslosenversicherung: 2,6 Prozent, deine Hälfte 1,3 Prozent, 39 Euro.',
    dict(type='steps', title='Rente & Arbeitslosigkeit', basis='Beitragssätze 2026 · Hälfte trägt der Arbeitgeber', lines=[dict(t='RV 18,6 % ÷ 2 = 9,3 % von 3.000 €', v=eur(n3['sv_rv'], 2)), dict(t='AV 2,6 % ÷ 2 = 1,3 % von 3.000 €', v=eur(n3['sv_av'], 2))]))
add(A, 'c07', 'Krankenversicherung: allgemeiner Satz 14,6 Prozent plus Zusatzbeitrag der Kasse. Im Schnitt sind das 2,9 Prozent. Deine Hälfte: 8,75 Prozent, also 262,50 Euro. Bei einer teureren Kasse wird es mehr.',
    dict(type='steps', title='Krankenversicherung', basis='Zusatzbeitrag: rechnerischer Durchschnitt 2026, deine Kasse kann abweichen', lines=[dict(t='14,6 % ÷ 2', v='7,30 %'), dict(t='+ Zusatz 2,9 % ÷ 2', v='1,45 %'), dict(t='= 8,75 % von 3.000 €', v=eur(n3['sv_kv'], 2), total=True)]))
add(A, 'c08', 'Pflegeversicherung: 3,6 Prozent, deine Hälfte 1,8. Ab 23 und ohne Kinder kommen 0,6 Prozentpunkte dazu, die du allein trägst. Macht 2,4 Prozent, also 72 Euro.',
    dict(type='steps', title='Pflegeversicherung', basis='Kinderlosenzuschlag ab 23 · in Sachsen abweichende Aufteilung', lines=[dict(t='3,6 % ÷ 2', v='1,8 %'), dict(t='+ Kinderlos-Zuschlag', v='0,6 %'), dict(t='= 2,4 % von 3.000 €', v=eur(n3['sv_pv'], 2), total=True)]))
add(A, 'c09', 'Summe Sozialversicherung: 652,50 Euro, das sind 21,75 Prozent. Diese Quote bleibt bis zur Beitragsbemessungsgrenze fast gleich, egal ob du 2.000 oder 4.000 Euro verdienst.',
    dict(type='bignum', label='Sozialversicherung gesamt', value=n3['sv_summe'], decimals=2, suffix=' €', tone='minus', sub='= 21,75 % vom Brutto (kinderlos, ab 23)'))
add(A, 'c10', 'Und das Geld ist nicht einfach weg: Daraus entstehen Rentenpunkte, dein Krankenversicherungsschutz und ein Anspruch auf Arbeitslosengeld.',
    dict(type='list', title='Was du dafür bekommst', items=['Rentenansprüche', 'Kranken- & Pflegeschutz', 'Arbeitslosengeld-Anspruch']))
add(A, 'c11', 'Jetzt zur Lohnsteuer. Sie ist komplizierter, weil sie nicht einfach ein Prozentsatz vom Brutto ist.',
    dict(type='chapter', no=2, title='Lohnsteuer'), 'Kapitel 2: Lohnsteuer')
add(A, 'c12', 'Zuerst wird vom Jahresbrutto einiges abgezogen: 1.230 Euro Arbeitnehmer-Pauschbetrag, 36 Euro Sonderausgaben-Pauschale und die sogenannte Vorsorgepauschale. Die bildet deine Sozialbeiträge ab, hier 7.254 Euro. Die Arbeitslosenversicherung zählt dabei nur bis zu einer Höchstgrenze mit.',
    dict(type='waterfall', title='VOM BRUTTO ZUM STEUERPFLICHTIGEN', width=1100, basis='Modell Lohnsteuerabzug 2026 (vereinfacht) · Vorsorgepauschale inkl. AV ab 2026 [PRÜFEN Details]', items=[
      dict(label='Jahresbrutto', value=36000, kind='start'), dict(label='Arbeitnehmer-Pauschbetrag', value=1230, kind='minus'), dict(label='Sonderausgaben-Pauschale', value=36, kind='minus'),
      dict(label='Vorsorgepauschale', value=n3['vorsorgepauschale'], kind='minus'), dict(label='zu versteuern', value=n3['zve_jahr'], kind='total')]))
add(A, 'c13', 'Auf diese 27.480 Euro wird der Einkommensteuertarif angewendet. Die ersten 12.348 Euro, der Grundfreibetrag, sind steuerfrei. Das sind gut 1.000 Euro im Monat.',
    dict(type='compare', left=dict(label='zu versteuern (Jahr)', value=n3['zve_jahr'], suffix=' €'), right=dict(label='davon steuerfrei', value=12348, suffix=' €', dark=True), delta='Grundfreibetrag 2026', deltaTone='plus'))
add(A, 'c14', 'Danach steigt der Steuersatz stufenlos, von 14 Prozent bis 42 Prozent. Wichtig sind zwei Kurven: der Grenzsteuersatz, also die Steuer auf den nächsten Euro, und der Durchschnittssteuersatz auf alles.',
    dict(type='line', title='Steuersatz nach zu versteuerndem Einkommen', unit='', yFormat='pct', yMax=45, xTicks=[10000, 30000, 50000, 70000, 90000], xFormat='{x}', xLabel='zu versteuerndes Einkommen (€/Jahr)', basis='§ 32a EStG 2026 · ohne Soli',
         series=[dict(name='Grenzsteuersatz', color='minus', points=L1['kurve_grenz']), dict(name='Durchschnitt', color='plus', points=L1['kurve_avg'])]))
add(A, 'c15', f"In unserem Beispiel liegt der Grenzsteuersatz bei 27 Prozent. Der Durchschnitt aber nur bei 12,8 Prozent: 3.517 Euro Steuer im Jahr, also gut 293 Euro im Monat.",
    dict(type='steps', title='Lohnsteuer bei 3.000 €', basis='Modell, weicht vom amtlichen Programmablaufplan um wenige Euro ab', lines=[dict(t='zu versteuern', v=eur(n3['zve_jahr'])), dict(t='Steuer laut Tarif (Jahr)', v=eur(n3['est_jahr'])), dict(t='÷ 12 Monate', v=eur(n3['lohnsteuer'], 2), total=True, tone='minus'), dict(t='Durchschnitt auf zvE', v=f"{de(n3['durchschnittsteuersatz_zve'],1)} %")]))
add(A, 'c16', 'Genau diese Lücke zwischen Grenz- und Durchschnittssteuersatz erklärt gleich zwei Mythen. Aber vorher: Wie sieht das bei anderen Gehältern aus?',
    dict(type='title', title='Grenzsteuersatz ≠ Durchschnittssteuersatz', size=84, note='merken – kommt gleich wieder'))
add(A, 'c17', 'Vier Beispiele. Ein Azubi mit 1.100 Euro zahlt keine Lohnsteuer, weil er unter dem Grundfreibetrag bleibt. Ihm bleiben 867,35 Euro. Bei 2.000 Euro bleiben 1.477, bei 3.000 bleiben 2.054, bei 4.000 sind es 2.606 Euro.',
    dict(type='bars', title='Netto im Vergleich (Klasse I)', suffix=' €', decimals=2, basis='1.100 €: Azubi unter 23 (kein Kinderlos-Zuschlag) · übrige: kinderlos ab 23', items=[
      dict(label='1.100 € brutto', value=n1['netto']), dict(label='2.000 € brutto', value=n2['netto']), dict(label='3.000 € brutto', value=n3['netto'], highlight=True), dict(label='4.000 € brutto', value=n4['netto'])]), 'Kapitel 3: 1.100 bis 4.000 € im Vergleich')
add(A, 'c18', f"Die Abzugsquote steigt mit dem Gehalt: von 21 Prozent beim Azubi über 26,2 und 31,5 bis 34,9 Prozent bei 4.000 Euro. Der Grund ist allein die Steuer, die Sozialabgaben bleiben prozentual fast gleich.",
    dict(type='bars', title='Abzüge in % vom Brutto', suffix=' %', decimals=1, max=40, items=[dict(label='1.100 €', value=round((1100 - n1['netto']) / 1100 * 100, 1)), dict(label='2.000 €', value=round((2000 - n2['netto']) / 2000 * 100, 1)),
      dict(label='3.000 €', value=round((3000 - n3['netto']) / 3000 * 100, 1), highlight=True), dict(label='4.000 €', value=round((4000 - n4['netto']) / 4000 * 100, 1))]))
add(A, 'c19', 'Jetzt die andere Seite. Dein Arbeitgeber zahlt auf dein Brutto noch einmal seinen Anteil obendrauf.',
    dict(type='chapter', no=4, title='Die Arbeitgeberseite'), 'Kapitel 4: Arbeitgeberseite')
add(A, 'c20', 'Rente 279, Krankenversicherung 262,50, Pflege 54, Arbeitslosenversicherung 39 Euro. Zusammen 634,50 Euro. Ohne Umlagen und Unfallversicherung, die echten Kosten liegen also eher höher.',
    dict(type='waterfall', title='ARBEITGEBER-KOSTEN', width=1100, decimals=2, basis='2026 · ohne Umlagen U1–U3, Insolvenzgeld, Unfallversicherung', items=[dict(label='Dein Brutto', value=3000, kind='start'),
      dict(label='+ Rente (AG)', value=ag['rv'], kind='plus'), dict(label='+ Kranken (AG)', value=ag['kv'], kind='plus'), dict(label='+ Pflege (AG)', value=ag['pv'], kind='plus'), dict(label='+ Arbeitslos (AG)', value=ag['av'], kind='plus'),
      dict(label='Kosten gesamt', value=3000 + ag['summe'], kind='total')]))
add(A, 'c21', 'Dein Arbeitsplatz kostet also mindestens 3.634,50 Euro im Monat. Bei dir kommen 2.054 an. Von jedem Euro, den du kostest, landen rund 57 Cent auf deinem Konto.',
    dict(type='compare', left=dict(label='Kosten Arbeitgeber', value=3000 + ag['summe'], decimals=2, suffix=' €'), right=dict(label='bei dir netto', value=n3['netto'], suffix=' €', dark=True), delta='≈ 57 Cent pro Euro', deltaTone='minus'))
add(A, 'c22', 'Zwei Mythen, die du sicher schon gehört hast.',
    dict(type='chapter', no=5, title='Zwei Gehalts-Mythen'), 'Kapitel 5: Zwei Mythen')
g = L1['grenz_3000_3100']
add(A, 'c23', f"Mythos eins: Mit einer Gehaltserhöhung rutschst du in eine höhere Stufe und hast weniger Netto. Falsch. Von 100 Euro mehr bleiben dir gut 56 Euro. Der höhere Satz gilt nur für die zusätzlichen Euros.",
    dict(type='myth', no='#1', myth='Mit einer Gehaltserhöhung hast du weniger Netto.', verdict='FALSCH', fact=f"+100 € brutto = +{eur(g['plus_netto'],2)} netto", note='Ausnahme: wegfallende Sozialleistungen'), None)
w = Z['S06']
add(A, 'c24', 'Mythos zwei: Weihnachtsgeld wird höher besteuert. Halb wahr. Von 1.500 Euro bleiben rund 844 Euro. Auf die Einmalzahlung wirkt die Progression wie auf jeden zusätzlichen Euro, hier 22 Prozent Lohnsteuer statt knapp 10 im Durchschnitt. Einen Sondertarif gibt es aber nicht.',
    dict(type='myth', no='#2', myth='Weihnachtsgeld wird höher besteuert.', verdict='HALB WAHR', fact=f"Von 1.500 € bleiben {eur(w['netto'],2)} ({de(w['netto_quote'],0)} %)"))
add(A, 'c25', 'Zum Schluss: Was ändert sich ab Januar 2027? Hier trennen wir sauber zwischen beschlossen und geplant. Stand dieses Videos ist der 9. Dezember 2026.',
    dict(type='chapter', no=6, title='2027: fest oder geplant?'), 'Kapitel 6: 2027 – fest oder geplant?')
add(A, 'c26', 'Fest sind: Der Mindestlohn steigt auf 14,60 Euro, die Minijob-Grenze auf 633 Euro. Die Beitragsbemessungsgrenzen steigen, in der Rentenversicherung auf 8.850 Euro im Monat. Das betrifft nur Gutverdiener.',
    dict(type='list', title='Beschlossen', items=['Mindestlohn 14,60 € (statt 13,90 €)', 'Minijob-Grenze 633 € (statt 603 €)', 'BBG Rente 8.850 €/Monat (statt 8.450 €)', 'BBG Kranken 6.375 €/Monat (laut Bericht)']))
add(A, 'c27', 'Geplant, aber noch nicht beschlossen: eine Einkommensteuerreform mit höherem Grundfreibetrag von 12.564 Euro und ein höherer Pflegezuschlag für Kinderlose. Kommt die Reform nicht, gilt der Tarif von 2026 weiter, und unsere Rechnung bleibt die Basis.',
    dict(type='list', title='Nur geplant (Stand 09.12.2026)', items=['Grundfreibetrag 12.564 € (Entwurf)', 'AN-Pauschbetrag 1.430 € (Entwurf)', 'Pflege-Kinderlosenzuschlag 0,9 % (Entwurf)'], note='vor Upload Stand prüfen'))
add(A, 'c28', 'Zusammengefasst: Von 3.000 Euro brutto bleiben 2.054. Rund 70 Prozent der Abzüge sind Sozialversicherung, nur 30 Prozent Steuer. Der Steuersatz steigt mit dem Einkommen, aber immer nur auf die zusätzlichen Euros.',
    dict(type='list', title='Merken', items=['3.000 € brutto → 2.054 € netto', '≈ 70 % der Abzüge: Sozialversicherung', 'Höherer Satz nur auf zusätzliche Euros', 'Arbeitgeber zahlt ≈ 21 % obendrauf']), 'Zusammenfassung')
add(A, 'c29', 'Deine eigene Zahl kannst du mit dem offiziellen Abgabenrechner des Finanzministeriums prüfen. Alle Quellen und unseren Rechenweg findest du in der Beschreibung.',
    dict(type='sources', lines=['§ 32a EStG (Tarif 2026)', 'Beitragssätze SV 2026 (DRV, GKV-Spitzenverband)', 'SV-Rechengrößen 2027 (laut DRV-Bericht)', 'Eigene Modellrechnung, Rechenweg in der Beschreibung', 'Keine Steuerberatung · Beispielrechnung']))
add(A, 'c30', 'Welche Zeile auf deinem Gehaltszettel hat dich am meisten überrascht? Schreib es in die Kommentare. Im nächsten Video rechnen wir nach, was aus 100 Euro im Monat wirklich wird.',
    dict(type='cta', question='Welche Zeile hat dich überrascht?', sub='Nächstes Video: 100 € im Monat', size=70), 'Endscreen')
add(A, 'c31', 'Nachgerechnet.', dict(type='title', title='', sub=''), None)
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
add(B, 'c00', '„100 Euro im Monat machen dich reich.“ Liest man ständig. Wir rechnen nach, mit Zinseszins, Inflation und Steuern. Und am Ende stehen zwei Zahlen, die beide stimmen: 148.252 Euro und 58.879 Euro.',
    dict(type='title', kicker='MODELLRECHNUNG', title='„100 € im Monat machen dich reich.“', sub='148.252 € oder 58.879 €?'), 'Intro')
add(B, 'c01', 'Vorab: Das ist eine Modellrechnung. Keine Anlageberatung, kein Produkt, keine Garantie. Wir zeigen nur die Mathematik dahinter, mit offenen Annahmen.',
    dict(type='list', title='Spielregeln', items=['Modellrechnung, keine Garantie', 'Keine Produkte, keine Empfehlung', 'Alle Annahmen offen', 'Rechenweg in der Beschreibung']))
add(B, 'c02', 'Kapitel eins: Wie Zinseszins rechnet.', dict(type='chapter', no=1, title='Wie Zinseszins rechnet'), 'Kapitel 1: Zinseszins')
add(B, 'c03', 'Du legst jeden Monat 100 Euro zur Seite. Im Modell wächst das Geld mit 5 Prozent im Jahr, umgerechnet auf Monate. Nach einem Jahr hast du 1.200 Euro eingezahlt und 1.227 Euro Modellwert.',
    dict(type='steps', title='Jahr 1', basis='Monatszins = 1,05^(1/12) − 1 ≈ 0,407 % · Einzahlung am Monatsende', lines=[dict(t='12 × 100 €', v='1.200 €'), dict(t='Zinsen im 1. Jahr', v=eur(L2['ein_jahr_5pct'] - 1200, 2), tone='plus'), dict(t='Modellwert', v=eur(L2['ein_jahr_5pct'], 2), total=True)]))
add(B, 'c04', '27 Euro, das klingt nach nichts. Aber Zinsen bekommst du im nächsten Jahr auch auf die Zinsen. Nach 10 Jahren sind es 15.436 Euro, nach 30 Jahren 81.538, nach 40 Jahren 148.252 Euro. Eingezahlt hast du 48.000.',
    dict(type='line', title='100 € im Monat, 5 % Modell', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: 5 % p. a. konstant · ohne Kosten & Steuern · keine Garantie',
         series=[dict(name='Eingezahlt', color='muted', dash=True, points=L2['eing_kurve']), dict(name='Modellwert', color='plus', fill=True, points=L2['5pct']['kurve'])]))
add(B, 'c05', 'Achte auf die Form der Kurve. Der größte Zuwachs passiert am Ende. Zwischen Jahr 30 und 40 kommen fast 67.000 Euro dazu, davon nur 12.000 Euro eigene Einzahlung.',
    dict(type='compare', left=dict(label='Jahr 30', value=L2['wert_30j_5pct'], suffix=' €'), right=dict(label='Jahr 40', value=L2['5pct']['wert'], suffix=' €', dark=True), delta=f"+{eur(L2['5pct']['wert'] - L2['wert_30j_5pct'])} in 10 Jahren", deltaTone='plus'))
add(B, 'c06', 'Faustregel dazu: die 72er-Regel. 72 geteilt durch den Zinssatz ergibt die Jahre, bis sich Geld verdoppelt. Bei 5 Prozent rund 14 Jahre.',
    dict(type='steps', title='72er-Regel', lines=[dict(t='72 ÷ 5', v='14,4 Jahre'), dict(t='exakt', v=f"{de(L2['verdopplung_5'],1)} Jahre", total=True)]))
add(B, 'c07', 'Kapitel zwei: Die Annahme entscheidet alles.', dict(type='chapter', no=2, title='Die Annahme entscheidet'), 'Kapitel 2: Drei Szenarien')
add(B, 'c08', 'Niemand weiß, welcher Zins oder welche Rendite in 40 Jahren herauskommt. Deshalb drei Szenarien: Bei 3 Prozent werden aus 48.000 Euro 91.719 Euro. Bei 5 Prozent 148.252. Bei 7 Prozent 247.154 Euro.',
    dict(type='line', title='Drei Annahmen, 100 € im Monat', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Modell: jeweils konstant · in der Realität schwanken Renditen · keine Garantie',
         series=[dict(name='3 %', color='muted', points=L2['3pct']['kurve']), dict(name='5 %', color='plus', points=L2['5pct']['kurve']), dict(name='7 %', color='#B35C00', points=L2['7pct']['kurve'])]))
add(B, 'c09', 'Wichtig: In der Realität kommt keine Rendite gleichmäßig. Es gibt gute und schlechte Jahre, und die Reihenfolge spielt eine Rolle. Unser Modell glättet das bewusst.',
    dict(type='title', title='Echte Renditen schwanken.', size=88, note='das Modell glättet – die Realität nicht'))
add(B, 'c10', 'Und Kosten fehlen noch. Schon 1 Prozentpunkt Kosten pro Jahr macht aus 5 Prozent effektiv 4. Das kostet im Modell 32.146 Euro Endwert.',
    dict(type='compare', left=dict(label='5 % p. a.', value=L2['5pct']['wert'], suffix=' €'), right=dict(label='4 % p. a. (nach 1 % Kosten)', value=L2['4pct']['wert'], suffix=' €', dark=True), delta=f"−{eur(L2['kosten_effekt'])}", deltaTone='minus'))
add(B, 'c11', 'Kapitel drei: Inflation.', dict(type='chapter', no=3, title='Inflation'), 'Kapitel 3: Inflation')
add(B, 'c12', '148.252 Euro in 40 Jahren sind nicht 148.252 Euro von heute. Nehmen wir das Inflationsziel der EZB von 2 Prozent im Jahr an, entspricht das in heutiger Kaufkraft etwa 67.142 Euro.',
    dict(type='line', title='Nominal vs. heutige Kaufkraft (5 %-Modell)', xTicks=[0, 10, 20, 30, 40], xLabel='Jahre', basis='Inflation 2 % p. a. angenommen (EZB-Ziel)',
         series=[dict(name='nominal', color='plus', points=L2['5pct']['kurve']), dict(name='in heutiger Kaufkraft', color='minus', points=L2['real_kurve_5pct'])]))
add(B, 'c13', 'Zum Vergleich: Liegen die 48.000 Euro 40 Jahre unverzinst herum, sind sie in heutiger Kaufkraft nur noch 21.739 Euro wert. Zur Erinnerung: Allein von 2020 bis 2025 stiegen die Preise um 21,9 Prozent.',
    dict(type='compare', left=dict(label='48.000 € ohne Zins', value=48000, suffix=' €'), right=dict(label='heutige Kaufkraft', value=L2['nur_sparen_0pct']['real_2pct'], suffix=' €', dark=True), delta='2 % Inflation, 40 Jahre', deltaTone='minus'))
add(B, 'c14', 'Kapitel vier: Steuern.', dict(type='chapter', no=4, title='Steuern'), 'Kapitel 4: Steuern')
add(B, 'c15', 'Auf Kapitalerträge fallen in Deutschland 25 Prozent Abgeltungsteuer plus Solidaritätszuschlag an, zusammen 26,375 Prozent, ohne Kirchensteuer. 1.000 Euro Gewinn pro Jahr bleiben steuerfrei, der Sparerpauschbetrag.',
    dict(type='steps', title='Die Regeln (vereinfacht)', basis='§ 32d, § 20 EStG · § 20 InvStG', lines=[dict(t='Abgeltungsteuer + Soli', v='26,375 %'), dict(t='Sparerpauschbetrag (ledig)', v='1.000 €/Jahr'), dict(t='Teilfreistellung Aktienfonds', v='30 %')]))
add(B, 'c16', 'Für Aktienfonds gilt zusätzlich eine Teilfreistellung: 30 Prozent der Gewinne sind steuerfrei. In unserem vereinfachten Modell wird alles nach 40 Jahren auf einmal verkauft.',
    dict(type='waterfall', title='STEUER-MODELL BEI VERKAUF', width=1100, decimals=0, basis='Vereinfachung: Verkauf am Ende in einem Jahr, Vorabpauschale ignoriert, keine Kirchensteuer', items=[
      dict(label='Gewinn', value=st['gewinn'], kind='start'), dict(label='Teilfreistellung 30 %', value=st['gewinn'] * 0.3, kind='minus'), dict(label='Sparerpauschbetrag', value=1000, kind='minus'), dict(label='steuerpflichtig', value=st['steuerpflichtig'], kind='total')]))
add(B, 'c17', 'Auf die steuerpflichtigen 69.177 Euro fallen rund 18.245 Euro Steuer an. Nach Steuer bleiben 130.007 Euro.',
    dict(type='steps', title='Nach Steuer', lines=[dict(t='steuerpflichtig', v=eur(st['steuerpflichtig'])), dict(t='× 26,375 %', v='−' + eur(st['steuer']), tone='minus'), dict(t='Modellwert nach Steuer', v=eur(st['nach_steuer']), total=True)]))
add(B, 'c18', 'Kapitel fünf: Alles zusammen.', dict(type='chapter', no=5, title='Alles zusammen'), 'Kapitel 5: Ergebnis')
add(B, 'c19', 'Eingezahlt 48.000 Euro. Modellwert 148.252. Nach Steuer 130.007. Und in heutiger Kaufkraft bei 2 Prozent Inflation: 58.879 Euro. Das ist die ehrlichste der vier Zahlen.',
    dict(type='waterfall', title='100 € × 40 JAHRE · 5 %-MODELL', width=1100, decimals=0, basis='5 % p. a., 2 % Inflation, Steuer-Vereinfachung wie oben · keine Garantie', items=[
      dict(label='Modellwert', value=L2['5pct']['wert'], kind='start'), dict(label='Steuer (Modell)', value=st['steuer'], kind='minus'), dict(label='nach Steuer', value=st['nach_steuer'], kind='total'),
      dict(label='Inflation 40 Jahre', value=st['nach_steuer'] - st['nach_steuer_real_2pct'], kind='minus'), dict(label='heutige Kaufkraft', value=st['nach_steuer_real_2pct'], kind='total')]))
add(B, 'c20', 'Also: Machen 100 Euro im Monat reich? Jein. Aus 48.000 eingezahlten Euro werden im Modell real etwa 59.000. Das ist ein Plus, aber kein Reichtum. Der Hebel sind Zeit und Höhe der Rate.',
    dict(type='myth', no='#LV2', myth='100 € im Monat machen dich reich.', verdict='JEIN', fact='48.000 € rein → ≈ 58.879 € heutige Kaufkraft (Modell)', factSize=48))
add(B, 'c21', 'Und noch einmal, was nicht im Modell steckt: schwankende Renditen, Kosten, geänderte Steuerregeln und deine persönliche Situation. Darum ist das keine Empfehlung, sondern eine Rechnung zum Nachvollziehen.',
    dict(type='list', title='Nicht im Modell', items=['Schwankungen & Verlustjahre', 'Produktkosten', 'Künftige Steuerregeln', 'Deine persönliche Lage']), 'Grenzen des Modells')
add(B, 'c22', 'Alle Formeln und Quellen stehen in der Beschreibung. Rechne gern selbst nach.',
    dict(type='sources', lines=['Eigene Modellrechnung: konformer Monatszins, Einzahlung Monatsende', '§ 32d, § 20 EStG; § 20 InvStG', 'EZB-Inflationsziel 2 %', 'Destatis VPI 2020 = 100 (2025: 121,9)', 'Keine Anlageberatung · keine Garantie']))
add(B, 'c23', 'Welche der vier Zahlen hättest du erwartet? Schreib es in die Kommentare. Und wie viel von deinem Gehalt überhaupt ankommt, haben wir im letzten Video nachgerechnet.',
    dict(type='cta', question='Welche der vier Zahlen hättest du erwartet?', sub='Brutto-Netto: letztes Video', size=70), 'Endscreen')
add(B, 'c24', 'Nachgerechnet.', dict(type='title', title='', sub=''), None)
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
