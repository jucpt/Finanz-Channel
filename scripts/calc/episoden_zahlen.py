"""Berechnet alle Zahlen fuer S01–S12, LV1, LV2 und schreibt sie nach scripts/calc/zahlen.json.
Jede Zahl im Skript/Video muss hier entstehen."""
import json, math
from finanz import *

Z = {}
r2 = lambda x: round(x, 2)

# S01: Brutto-Netto 3.000
n = netto_monat(3000)
Z['S01'] = {k: r2(v) for k, v in n.items()}
Z['S01']['abzuege'] = r2(3000 - n['netto'])
Z['S01']['abzug_quote'] = r2((3000 - n['netto']) / 3000 * 100)

# S02: Mythos mehr Brutto weniger Netto: 3.000 -> 3.100
n1, n2 = netto_monat(3000), netto_monat(3100)
Z['S02'] = dict(netto_3000=r2(n1['netto']), netto_3100=r2(n2['netto']), plus_netto=r2(n2['netto'] - n1['netto']),
               grenzbelastung=r2((100 - (n2['netto'] - n1['netto'])) / 100 * 100))

# S03: Mindestlohn 2015 8,50 vs 2025 12,82, VPI 2015=94,5 2025=121,9
ml15, ml25 = 8.50, 12.82
vpi15, vpi25 = 94.5, 121.9
real15_in_25 = ml15 * vpi25 / vpi15
Z['S03'] = dict(ml2015=ml15, ml2025=ml25, nominal_plus=r2((ml25 / ml15 - 1) * 100), ml2015_in_preisen_2025=r2(real15_in_25),
               real_plus=r2((ml25 / real15_in_25 - 1) * 100), preise_plus=r2((vpi25 / vpi15 - 1) * 100))

# S04: Start 25 vs 35 bis 67, 50 €/Monat, 5 %
a = sparplan(50, 0.05, 42); b = sparplan(50, 0.05, 32)
Z['S04'] = dict(start25_eingezahlt=a[-1][1], start25_wert=r2(a[-1][2]), start35_eingezahlt=b[-1][1], start35_wert=r2(b[-1][2]),
               differenz_wert=r2(a[-1][2] - b[-1][2]), differenz_eingezahlt=a[-1][1] - b[-1][1],
               kurve25=[[j, round(w)] for j, e, w in a], kurve35=[[j + 10, round(w)] for j, e, w in b])

# S05neu: Azubi 1.100 €
Z['S05_azubi'] = {k: r2(v) for k, v in netto_monat(1100, kinderlos=False).items()}  # unter 23: kein Kinderlosenzuschlag
Z['S05_azubi']['abzug_quote'] = r2((1100 - netto_monat(1100, kinderlos=False)['netto']) / 1100 * 100)
Z['S05_azubi']['lst_grenze_hinweis'] = 'Lohnsteuer 0, weil zvE unter Grundfreibetrag'
Z['S05_azubi']['zve'] = r2(1100 * 12 - 1230 - 36 - vorsorgepauschale_jahr(1100 * 12, kinderlos=False))
# S10neu: Geldgeschenk 50 € von 2015
Z['S10_geschenk'] = dict(betrag=50, vpi2015=94.5, vpi2025=121.9, noetig_2025=r2(50 * 121.9 / 94.5), wert_2015er_50_heute=r2(kaufkraft(50, 94.5, 121.9)))
# S05alt: Arbeitgeberkosten (jetzt in LV1)
ag = sv_ag(3000)
Z['S05'] = dict(ag_rv=r2(ag['rv']), ag_av=r2(ag['av']), ag_kv=r2(ag['kv']), ag_pv=r2(ag['pv']), ag_summe=r2(ag['summe']),
               ag_kosten=r2(3000 + ag['summe']), netto=r2(netto_monat(3000)['netto']),
               netto_anteil=r2(netto_monat(3000)['netto'] / (3000 + ag['summe']) * 100))

# S06: Weihnachtsgeld 1.500 bei 3.000/Monat (Jahresbrutto 36.000)
wg = 1500
lst = sonstiger_bezug_steuer(36000, wg)
so = soli(lohnsteuer_jahr(36000 + wg)) - soli(lohnsteuer_jahr(36000))
sv = sv_an(3000 + wg)['summe'] - sv_an(3000)['summe']  # unter BBG -> proportional
netto_wg = wg - lst - so - sv
Z['S06_quoten'] = dict(grenz=r2(lst / wg * 100), durchschnitt=r2(lohnsteuer_jahr(36000) / 36000 * 100))
Z['S06'] = dict(weihnachtsgeld=wg, lohnsteuer=lst, soli=r2(so), sv=r2(sv), netto=r2(netto_wg), netto_quote=r2(netto_wg / wg * 100))

# S07: 100 €/Monat 40 Jahre 5 %; Inflation 2 % -> Kaufkraft
c = sparplan(100, 0.05, 40)
c2 = sparplan(100, 0.02, 40)
Z['S07'] = dict(wert_2pct=r2(c2[-1][2]), kurve_2pct=[[j, round(w)] for j, e, w in c2], eingezahlt=c[-1][1], wert=r2(c[-1][2]), zinsen=r2(c[-1][2] - c[-1][1]),
               wert_heutige_kaufkraft_2pct=r2(c[-1][2] / 1.02 ** 40), kurve=[[j, round(w)] for j, e, w in c], eing=[[j, round(e)] for j, e, w in c])

# S08: 1.000 € 2020 -> 2025
Z['S08'] = dict(wert=r2(kaufkraft(1000, 100.0, 121.9)), preise_plus=r2((121.9 / 100 - 1) * 100),
               reihe={y: VPI_2020[y] for y in VPI_2020}, wert_reihe={y: r2(kaufkraft(1000, 100.0, VPI_2020[y])) for y in VPI_2020})

# S09: 25 €/Monat 40 Jahre 5 %
d = sparplan(25, 0.05, 40)
Z['S09'] = dict(eingezahlt=d[-1][1], wert=r2(d[-1][2]), faktor=r2(d[-1][2] / d[-1][1]), faktor_100=r2(c[-1][2] / c[-1][1]))

# S10: Minijob 2027
Z['S10'] = dict(mindestlohn=14.60, rechnung=r2(14.60 * 130 / 3), grenze=minijob_grenze(14.60), grenze_2026=minijob_grenze(13.90),
               stunden=r2(633 / 14.60), jahr=633 * 12)

# S11: 72er-Regel
Z['S11'] = dict(verdopplung_5=dict(regel=r2(72 / 5), exakt=r2(verdopplung_exakt(0.05))),
               halbierung_inflation_2_6=dict(regel=r2(72 / 2.6), exakt=r2(verdopplung_exakt(0.026))),
               halbierung_inflation_2=dict(regel=36.0, exakt=r2(verdopplung_exakt(0.02))))

Z['S11']['kurve_kaufkraft'] = [[y, r2(100 / 1.026 ** y)] for y in range(0, 41)]
Z['S11']['ezb_ziel_2'] = r2(verdopplung_exakt(0.02))

# S12: 2027 fest vs geplant
Z['S12'] = dict(mindestlohn_alt=13.90, mindestlohn_neu=14.60, mindestlohn_plus_monat_40h=r2((14.60 - 13.90) * 40 * 52 / 12),
               minijob_alt=603, minijob_neu=633, bbg_rv_alt=8450, bbg_rv_neu=8850, bbg_kv_alt=5812.50, bbg_kv_neu=6375,
               grundfreibetrag_entwurf=12564, grundfreibetrag_2026=12348)

# LV1: Brutto-Netto fuer 2.000/3.000/4.000 + Grenzbelastung + AG-Kosten
Z['LV1'] = {str(b): {k: r2(v) for k, v in netto_monat(b).items()} for b in (2000, 2500, 3000, 3500, 4000)}
for b in (2000, 3000, 4000):
    zve = b * 12 - 1230 - 36 - vorsorgepauschale_jahr(b * 12)
    Z['LV1'][str(b)]['zve_jahr'] = r2(zve)
    Z['LV1'][str(b)]['est_jahr'] = est_2026(zve)
    Z['LV1'][str(b)]['vorsorgepauschale'] = r2(vorsorgepauschale_jahr(b * 12))
    Z['LV1'][str(b)]['durchschnittsteuersatz_zve'] = r2(est_2026(zve) / zve * 100)
Z['LV1']['azubi_1100'] = {k: r2(v) for k, v in netto_monat(1100).items()}
Z['LV1']['ag_3000'] = {k: r2(v) for k, v in sv_ag(3000).items()}
Z['LV1']['grenz_3000_3100'] = Z['S02']
Z['LV1']['kinder_vs_kinderlos_3000'] = r2(netto_monat(3000, kinderlos=False)['netto'] - netto_monat(3000)['netto'])

# LV2: 100 €/Monat 40 J, Szenarien 3/5/7 %, Inflation 2 %, Steuer am Ende (vereinfachtes Modell)
lv2 = {}
for r in (0.03, 0.05, 0.07):
    s = sparplan(100, r, 40)
    lv2[f'{int(r*100)}pct'] = dict(wert=r2(s[-1][2]), eingezahlt=s[-1][1], kurve=[[j, round(w)] for j, e, w in s])
s5 = sparplan(100, 0.05, 40)[-1]
gewinn = s5[2] - s5[1]
stpfl = gewinn * 0.7 - 1000  # Teilfreistellung 30 % (Aktienfonds), Sparerpauschbetrag einmalig im Verkaufsjahr
steuer = max(0, stpfl) * 0.26375
lv2['steuer_modell_5pct'] = dict(gewinn=r2(gewinn), steuerpflichtig=r2(stpfl), steuer=r2(steuer), nach_steuer=r2(s5[2] - steuer),
                                 nach_steuer_real_2pct=r2((s5[2] - steuer) / 1.02 ** 40))
lv2['nur_sparen_0pct'] = dict(wert=48000, real_2pct=r2(48000 / 1.02 ** 40))
tg = sparplan(100, 0.005, 40)[-1]
lv2['tagesgeld_0_5pct'] = dict(wert=r2(tg[2]))
lv2['verdopplung_5'] = r2(verdopplung_exakt(0.05))
Z['LV2'] = lv2

json.dump(Z, open('zahlen.json', 'w'), ensure_ascii=False, indent=1)
for k, v in Z.items():
    if k in ('S04', 'S07', 'S08', 'LV2'):
        print(k, {a: b for a, b in v.items() if not isinstance(b, (list, dict))} if isinstance(v, dict) else v)
    else:
        print(k, v)
print('LV2', {k: (v if not isinstance(v, dict) else {a: b for a, b in v.items() if a != 'kurve'}) for k, v in Z['LV2'].items()})

# ---- Zusatz LV1: Steuerkurve (Durchschnitts- und Grenzsteuersatz auf zvE) ----
def grenz_analytisch(x):
    """Grenzsteuersatz in % = Ableitung der Tarifformel § 32a EStG 2026 (ohne Abrundung, daher keine Treppen)."""
    if x <= 12348:
        return 0.0
    if x <= 17799:
        return (2 * 914.51 * (x - 12348) / 10000 + 1400) / 100
    if x <= 69878:
        return (2 * 173.10 * (x - 17799) / 10000 + 2397) / 100
    if x <= 277825:
        return 42.0
    return 45.0
kurve_avg, kurve_grenz = [], []
for x in range(10000, 90001, 2000):
    st = est_2026(x)
    kurve_avg.append([x, r2(st / x * 100)])
    kurve_grenz.append([x, r2(grenz_analytisch(x))])
# Sprung am Grundfreibetrag sichtbar machen (0 % bis 12.348 €, ab 12.349 € 14 %)
kurve_grenz += [[12348, 0.0], [12349, r2(grenz_analytisch(12349))]]
kurve_grenz.sort()
Z['LV1']['kurve_avg'] = kurve_avg
Z['LV1']['kurve_grenz'] = kurve_grenz
Z['LV1']['grenz_bei_zve'] = r2(grenz_analytisch(Z['LV1']['3000']['zve_jahr']))
Z['LV1']['monatlich_grundfreibetrag'] = r2(12348 / 12)
# ---- Zusatz LV2: Kosten-Szenario 4 % (5 % minus 1 % Kosten, vereinfachend) ----
s4 = sparplan(100, 0.04, 40)
Z['LV2']['4pct'] = dict(wert=r2(s4[-1][2]))
Z['LV2']['kosten_effekt'] = r2(Z['LV2']['5pct']['wert'] - s4[-1][2])
Z['LV2']['ein_jahr_5pct'] = r2(sparplan(100, 0.05, 1)[-1][2])
Z['LV2']['wert_10j_5pct'] = r2(sparplan(100, 0.05, 10)[-1][2])
Z['LV2']['wert_30j_5pct'] = r2(sparplan(100, 0.05, 30)[-1][2])
Z['LV2']['eing_kurve'] = [[j, 1200 * j] for j in range(41)]
Z['LV2']['real_kurve_5pct'] = [[j, round(w / 1.02 ** j)] for j, e, w in sparplan(100, 0.05, 40)]
json.dump(Z, open('zahlen.json', 'w'), ensure_ascii=False, indent=1)
print('LV-Zusatz', Z['LV1']['grenz_bei_zve'], Z['LV1']['monatlich_grundfreibetrag'], Z['LV2']['4pct'], Z['LV2']['kosten_effekt'], Z['LV2']['ein_jahr_5pct'], Z['LV2']['wert_10j_5pct'], Z['LV2']['wert_30j_5pct'])

# --- Runde-2-Zusatzwerte (Kritik Shorts R1) ---
from finanz import sparplan as _sp
_k = _sp(100, 0.05, 40)
_w = {j: w for j, e, w in _k}
_e = {j: e for j, e, w in _k}
Z['S07']['zinsen_j1_30'] = r2(_w[30] - _e[30])
Z['S07']['zinsen_j31_40'] = r2((_w[40] - _w[30]) - (_e[40] - _e[30]))
Z['S04']['aufhol_rate_start35'] = r2(50 * Z['S04']['start25_wert'] / Z['S04']['start35_wert'])
_s9 = _sp(25, 0.02, 40)[-1][2]
Z['S09']['wert_2pct'] = r2(_s9)
Z['S09']['wert_real_2pct'] = r2(Z['S09']['wert'] / 1.02 ** 40)
Z['S09']['eingezahlt_real_2pct'] = r2(Z['S09']['wert_2pct'] / 1.02 ** 40)  # = Barwert der Einzahlungen bei 2 % Inflation
Z['S09']['real_faktor_5pct'] = r2(Z['S09']['wert_real_2pct'] / Z['S09']['eingezahlt_real_2pct'])
Z['S12']['minijob_rv_eigenanteil'] = r2(633 * 0.036)
Z['S12']['minijob_netto_mit_rv'] = r2(633 - 633 * 0.036)
json.dump(Z, open('zahlen.json', 'w'), ensure_ascii=False, indent=1)
print('R2', Z['S07']['zinsen_j1_30'], Z['S07']['zinsen_j31_40'], Z['S04']['aufhol_rate_start35'], Z['S09']['wert_2pct'], Z['S09']['wert_real_2pct'], Z['S12']['minijob_rv_eigenanteil'])

# --- Runde-3-Zusatzwerte (Langvideos LV1/LV2 erweitert) ---
from finanz import P2026 as _P, sv_an as _sv_an, est_2026 as _est
def _vsp_teile(brutto_jahr, p=_P, kinderlos=True):
    """Zerlegung der Vorsorgepauschale wie in finanz.vorsorgepauschale_jahr (AV nur bis KV+PV+AV <= 1.900 €)."""
    rv = min(brutto_jahr, p['bbg_rv_monat'] * 12) * p['rv'] / 2
    av = min(brutto_jahr, p['bbg_rv_monat'] * 12) * p['av'] / 2
    kvb = min(brutto_jahr, p['bbg_kv_monat'] * 12)
    kv = kvb * (p['kv_erm'] + p['kv_zusatz']) / 2
    pv = kvb * (p['pv'] / 2 + (p['pv_kinderlos_zuschlag'] if kinderlos else 0))
    av_ansatz = max(0.0, min(av, 1900 - (kv + pv)))
    return dict(rv=r2(rv), kv=r2(kv), pv=r2(pv), kv_pv=r2(kv + pv), av_voll=r2(av), av_ansatz=r2(av_ansatz), summe=r2(rv + kv + pv + av_ansatz))
Z['LV1']['vsp_teile'] = {str(b): _vsp_teile(b * 12) for b in (2000, 3000)}
assert abs(Z['LV1']['vsp_teile']['2000']['summe'] - Z['LV1']['2000']['vorsorgepauschale']) < 0.01
assert abs(Z['LV1']['vsp_teile']['3000']['summe'] - Z['LV1']['3000']['vorsorgepauschale']) < 0.01
Z['LV1']['grenz_bei_zve_2000'] = r2(grenz_analytisch(Z['LV1']['2000']['zve_jahr']))
Z['LV1']['jahresbrutto_2000'] = 2000 * 12
Z['LV1']['ueber_gfb_2000'] = r2(Z['LV1']['2000']['zve_jahr'] - 12348)
_kv_an_satz = (_P['kv'] + _P['kv_zusatz']) / 2
_rv_an_satz = _P['rv'] / 2
Z['LV1']['bbg'] = dict(kv_max_an_2026=r2(_P['bbg_kv_monat'] * _kv_an_satz), rv_max_an_2026=r2(_P['bbg_rv_monat'] * _rv_an_satz),
                       kv_max_an_2027=r2(P2027_FEST['bbg_kv_monat'] * _kv_an_satz),  # 2027: BBG laut Bericht, Zusatzbeitrag 2,9 % laut Bericht
                       sv_7000=r2(_sv_an(7000)['summe']), sv_quote_7000=r2(_sv_an(7000)['summe'] / 7000 * 100),
                       sv_quote_3000=r2(_sv_an(3000)['summe'] / 3000 * 100))
Z['LV1']['bbg']['kv_plus_2027'] = r2(Z['LV1']['bbg']['kv_max_an_2027'] - Z['LV1']['bbg']['kv_max_an_2026'])
Z['LV1']['entwurf_2027'] = dict(gfb_plus=P2027_ENTWURF['grundfreibetrag'] - 12348, gfb_monat=r2(P2027_ENTWURF['grundfreibetrag'] / 12),
                               an_pausch_plus=P2027_ENTWURF['an_pauschbetrag'] - 1230, pv_zuschlag_plus_3000=r2(3000 * (0.009 - 0.006)))
Z['LV1']['pv_kinderlos_zuschlag_3000'] = r2(3000 * _P['pv_kinderlos_zuschlag'])
Z['LV1']['netto_3000_mit_kind'] = r2(netto_monat(3000, kinderlos=False)['netto'])
Z['LV1']['sv_zu_lst_2000'] = r2(Z['LV1']['2000']['sv_summe'] / Z['LV1']['2000']['lohnsteuer'])
Z['LV1']['azubi_jahresbrutto'] = 1100 * 12
# LV2
_k5 = sparplan(100, 0.05, 40); _w5 = {j: w for j, e, w in _k5}
Z['LV2']['zinsen_jahr1'] = r2(_w5[1] - 1200)
Z['LV2']['zinsen_jahr40'] = r2(_w5[40] - _w5[39] - 1200)
Z['LV2']['zuwachs_j31_40'] = r2(_w5[40] - _w5[30])
Z['LV2']['erstes_jahr_zinsen_ueber_1200'] = next(j for j in range(1, 41) if _w5[j] - _w5[j - 1] - 1200 > 1200)
Z['LV2']['regel72'] = {str(p): dict(regel=r2(72 / p), exakt=r2(verdopplung_exakt(p / 100))) for p in (3, 5, 7)}
Z['LV2']['sparrate'] = {str(r): r2(sparplan(r, 0.05, 40)[-1][2]) for r in (25, 50, 100)}
_tg = sparplan(100, 0.005, 40); _wt = {j: w for j, e, w in _tg}
Z['LV2']['tagesgeld_0_5pct'].update(zinsen=r2(_wt[40] - 48000), real_2pct=r2(_wt[40] / 1.02 ** 40),
                                     max_zinsen_jahr=r2(max(_wt[j] - _wt[j - 1] - 1200 for j in range(1, 41))))
Z['LV2']['kosten_anteil_endwert'] = r2(Z['LV2']['kosten_effekt'] / Z['LV2']['5pct']['wert'] * 100)
Z['LV2']['inflation_faktor_40j'] = r2(1.02 ** 40)
_rm = 1.05 ** (1 / 12) - 1  # konformer Monatszins wie in finanz.sparplan
Z['LV2']['monatszins_5pct_pct'] = round(_rm * 100, 3)
Z['LV2']['zinsen_monat2'] = r2(100 * _rm)
Z['LV2']['wert_monat2'] = r2(100 * (1 + _rm) + 100)
assert abs(sparplan(100, 0.05, 1)[-1][2] - Z['LV2']['ein_jahr_5pct']) < 0.01
Z['LV2']['kosten_vs_einzahlung'] = r2(Z['LV2']['kosten_effekt'] / 48000 * 100)
Z['LV2']['kaufkraft_1eur_40j'] = r2(1 / 1.02 ** 40)
_st = Z['LV2']['steuer_modell_5pct']
_st['teilfreistellung'] = r2(_st['gewinn'] * 0.3)
_st['nach_teilfreistellung'] = r2(_st['gewinn'] * 0.7)
_st['steuer_anteil_gewinn'] = r2(_st['steuer'] / _st['gewinn'] * 100)
json.dump(Z, open('zahlen.json', 'w'), ensure_ascii=False, indent=1)
print('R3', Z['LV1']['vsp_teile'], Z['LV1']['grenz_bei_zve_2000'], Z['LV1']['bbg'], Z['LV1']['entwurf_2027'])
print('R3', {k: Z['LV2'][k] for k in ('zinsen_jahr1', 'zinsen_jahr40', 'erstes_jahr_zinsen_ueber_1200', 'regel72', 'sparrate', 'tagesgeld_0_5pct', 'kosten_anteil_endwert', 'inflation_faktor_40j', 'kaufkraft_1eur_40j')}, _st)

# --- Runde-4-Zusatzwerte (Kritik Langvideos R1) ---
# LV1: Lohnsteuer/Monat wie im PAP = Jahressteuer / 12, auf Cent abgerundet; Netto entsprechend
def _pap(b, kinderlos=True):
    lst_j = lohnsteuer_jahr(b * 12, kinderlos=kinderlos)
    lst = math.floor(round(lst_j / 12 * 100, 6)) / 100
    so = math.floor(round(soli(lst_j) / 12 * 100, 6)) / 100
    sv = sv_an(b, kinderlos=kinderlos)['summe']
    nt = r2(b - sv - lst - so)
    return dict(lohnsteuer=lst, soli=so, sv_summe=r2(sv), netto=nt, abzuege=r2(b - nt), abzug_quote=r2((b - nt) / b * 100))
Z['LV1']['pap'] = {'1100': _pap(1100, kinderlos=False), '2000': _pap(2000), '3000': _pap(3000), '4000': _pap(4000),
                   '3000_mit_kind': _pap(3000, kinderlos=False), '3100': _pap(3100)}
_pp = Z['LV1']['pap']
_pp['kind_plus_3000'] = r2(_pp['3000_mit_kind']['netto'] - _pp['3000']['netto'])
_pp['plus_netto_3100'] = r2(_pp['3100']['netto'] - _pp['3000']['netto'])
_pp['sv_zu_lst_2000'] = r2(_pp['2000']['sv_summe'] / _pp['2000']['lohnsteuer'])
_pp['sv_anteil_abzuege_3000'] = r2(_pp['3000']['sv_summe'] / _pp['3000']['abzuege'] * 100)
_pp['lst_anteil_abzuege_3000'] = r2(100 - _pp['sv_anteil_abzuege_3000'])
Z['LV1']['midijob_obergrenze_2026'] = 2000  # docs/recherche-werte.md: Midijob-Obergrenze 2.000 € (amtlich belegt)
Z['LV1']['grenz_analytisch_3000'] = r2(grenz_analytisch(Z['LV1']['3000']['zve_jahr']))
# LV2: Einzahlungen in heutiger Kaufkraft (Barwert bei 2 % Inflation, monatlich konform abgezinst)
_ri = 1.02 ** (1 / 12) - 1
_bw = sum(100 / (1 + _ri) ** m for m in range(1, 481))
assert abs(_bw - sparplan(100, 0.02, 40)[-1][2] / 1.02 ** 40) < 0.01
_l2 = Z['LV2']; _st = _l2['steuer_modell_5pct']
_l2['einzahlungen_real_2pct'] = r2(_bw)
_l2['real_faktor_nach_steuer'] = r2(_st['nach_steuer_real_2pct'] / _bw)
_l2['real_plus_nach_steuer'] = r2(_st['nach_steuer_real_2pct'] - _bw)
_l2['tagesgeld_0_5pct']['real_minus_vs_einz'] = r2(_l2['tagesgeld_0_5pct']['real_2pct'] - _bw)
_l2['real_5pct_vor_steuer'] = r2(_l2['5pct']['wert'] / 1.02 ** 40)
# LV2: Schwankungs-Beispiel: Einbruch -30 % zu Beginn des letzten Jahres (Jahr 40), danach wieder 5 % p. a.
_rm5 = 1.05 ** (1 / 12) - 1
_w39 = sparplan(100, 0.05, 39)[-1][2]
_w = _w39 * 0.7
_pfad = [[39, round(_w39)], [39.05, round(_w)]]
for _mo in range(1, 13):
    _w = _w * (1 + _rm5) + 100
_l2['einbruch'] = dict(prozent=30, wert_j39=r2(_w39), verlust_im_einbruch=r2(_w39 * 0.3), endwert=r2(_w),
                       minus_vs_modell=r2(_l2['5pct']['wert'] - _w), minus_pct=r2((1 - _w / _l2['5pct']['wert']) * 100),
                       kurve_modell=[[j, round(w)] for j, e, w in sparplan(100, 0.05, 40) if j >= 30],
                       kurve_einbruch=[[j, round(w)] for j, e, w in sparplan(100, 0.05, 39) if j >= 30] + [[39.05, round(_w39 * 0.7)], [40, round(_w)]])
_l2['einbruch']['endwert_vs_einzahlung'] = r2(_w / 48000)
# LV2: Inflation 2020–2025 im Schnitt pro Jahr (VPI 2020 = 100, 2025 = 121,9) und Sensitivität 3 % Inflation
_l2['inflation_schnitt_2020_2025'] = r2(((121.9 / 100) ** (1 / 5) - 1) * 100)
_l2['nach_steuer_real_3pct'] = r2(_st['nach_steuer'] / 1.03 ** 40)
# LV2: Steuer ohne Teilfreistellung (z. B. Zinsprodukt), sonst gleiche Vereinfachung
_st['steuer_ohne_tfs'] = r2((_st['gewinn'] - 1000) * 0.26375)
json.dump(Z, open('zahlen.json', 'w'), ensure_ascii=False, indent=1)
print('R4', _pp, Z['LV1']['grenz_bei_zve'], Z['LV1']['grenz_bei_zve_2000'])
print('R4', {k: _l2[k] for k in ('einzahlungen_real_2pct', 'real_faktor_nach_steuer', 'real_plus_nach_steuer', 'real_5pct_vor_steuer', 'inflation_schnitt_2020_2025', 'nach_steuer_real_3pct')},
      {k: v for k, v in _l2['einbruch'].items() if 'kurve' not in k}, _l2['tagesgeld_0_5pct'], _st['steuer_ohne_tfs'])
print('R4 kurve_grenz', Z['LV1']['kurve_grenz'])
