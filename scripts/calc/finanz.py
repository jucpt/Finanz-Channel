"""Rechenkern fuer alle Folgen. Jede Zahl im Video stammt aus diesen Funktionen.

Quellen der Parameter: docs/recherche-werte.md (Stand 09.12.2026).
Vereinfachungen sind bei jeder Funktion dokumentiert. Keine Anlageberatung.
"""
import math

# ---------- Parameter 2026 (amtlich belegt laut docs/recherche-werte.md) ----------
P2026 = dict(
    grundfreibetrag=12348,
    an_pauschbetrag=1230,
    sonderausgaben_pausch=36,
    rv=0.186, av=0.026, kv=0.146, kv_erm=0.140, kv_zusatz=0.029,
    pv=0.036, pv_kinderlos_zuschlag=0.006,
    bbg_rv_monat=8450.0, bbg_kv_monat=5812.50,
    soli_freigrenze=20350,
    mindestlohn=13.90,
)
# 2027: nur beschlossene Werte (laut Bericht) + gekennzeichnete Entwuerfe
P2027_FEST = dict(mindestlohn=14.60, bbg_rv_monat=8850.0, bbg_kv_monat=6375.0)  # BBG: "beschlossen laut Bericht"
P2027_ENTWURF = dict(grundfreibetrag=12564, an_pauschbetrag=1430)  # Einkommensteuerreformgesetz 2027: NICHT beschlossen


def est_2026(zve: float) -> int:
    """Einkommensteuer-Grundtarif 2026, § 32a Abs. 1 EStG (Steuerfortentwicklungsgesetz)."""
    x = math.floor(zve)
    if x <= 12348:
        st = 0.0
    elif x <= 17799:
        y = (x - 12348) / 10000
        st = (914.51 * y + 1400) * y
    elif x <= 69878:
        z = (x - 17799) / 10000
        st = (173.10 * z + 2397) * z + 1034.87
    elif x <= 277825:
        st = 0.42 * x - 11135.63
    else:
        st = 0.45 * x - 19470.38
    return math.floor(st)


def soli(est: float, freigrenze=20350) -> float:
    """Soli 5,5 % mit Freigrenze und Milderungszone (11,9 % des Ueberschusses)."""
    if est <= freigrenze:
        return 0.0
    return min(0.055 * est, 0.119 * (est - freigrenze))


def sv_an(brutto_monat: float, p=P2026, kinderlos=True):
    """Arbeitnehmer-Anteile Sozialversicherung pro Monat (allg. Fall, nicht Sachsen, keine Midijob-Regel).
    KV: halber allg. Satz + halber durchschnittl. Zusatzbeitrag. PV: halber Satz, Kinderlose ab 23 tragen den Zuschlag allein."""
    rv_basis = min(brutto_monat, p['bbg_rv_monat'])
    kv_basis = min(brutto_monat, p['bbg_kv_monat'])
    rv = rv_basis * p['rv'] / 2
    av = rv_basis * p['av'] / 2
    kv = kv_basis * (p['kv'] + p['kv_zusatz']) / 2
    pv = kv_basis * (p['pv'] / 2 + (p['pv_kinderlos_zuschlag'] if kinderlos else 0))
    return dict(rv=rv, av=av, kv=kv, pv=pv, summe=rv + av + kv + pv)


def sv_ag(brutto_monat: float, p=P2026):
    """Arbeitgeber-Anteile (ohne Umlagen U1/U2/U3 und Unfallversicherung -> Untergrenze)."""
    rv_basis = min(brutto_monat, p['bbg_rv_monat'])
    kv_basis = min(brutto_monat, p['bbg_kv_monat'])
    rv = rv_basis * p['rv'] / 2
    av = rv_basis * p['av'] / 2
    kv = kv_basis * (p['kv'] + p['kv_zusatz']) / 2
    pv = kv_basis * p['pv'] / 2
    return dict(rv=rv, av=av, kv=kv, pv=pv, summe=rv + av + kv + pv)


def vorsorgepauschale_jahr(brutto_jahr: float, p=P2026, kinderlos=True) -> float:
    """Vereinfachte Vorsorgepauschale (§ 39b Abs. 2 Satz 5 Nr. 3 EStG): RV-AN-Anteil + KV (ermaessigter Satz/2 + Zusatz/2)
    + PV-AN-Anteil + AV-AN-Anteil (ab 2026 einbezogen) [PRUEFEN: Details PAP 2026]."""
    rv_basis = min(brutto_jahr, p['bbg_rv_monat'] * 12)
    kv_basis = min(brutto_jahr, p['bbg_kv_monat'] * 12)
    rv = rv_basis * p['rv'] / 2
    av = rv_basis * p['av'] / 2
    kv = kv_basis * (p['kv_erm'] + p['kv_zusatz']) / 2
    pv = kv_basis * (p['pv'] / 2 + (p['pv_kinderlos_zuschlag'] if kinderlos else 0))
    # Ab 2026: AV-Teilbetrag nur, soweit KV+PV+AV zusammen 1.900 EUR nicht uebersteigen (KV+PV-Basis immer voll).
    # Quelle: BMF-Schreiben 14.08.2025 lt. Haufe/Deloitte [PRUEFEN mit BMF-Abgabenrechner].
    av_ansatz = max(0.0, min(av, p.get('vsp_hoechst', 1900) - (kv + pv)))
    return rv + kv + pv + av_ansatz


def lohnsteuer_jahr(brutto_jahr: float, p=P2026, kinderlos=True) -> int:
    """Modell-Lohnsteuer Steuerklasse I: ESt auf (Brutto - AN-Pauschbetrag - Sonderausgaben-Pauschbetrag - Vorsorgepauschale).
    Weicht vom amtlichen Programmablaufplan um wenige Euro ab (Rundungen)."""
    zve = brutto_jahr - p['an_pauschbetrag'] - p['sonderausgaben_pausch'] - vorsorgepauschale_jahr(brutto_jahr, p, kinderlos)
    return est_2026(max(0, zve))


def netto_monat(brutto_monat: float, p=P2026, kinderlos=True):
    """Netto Steuerklasse I, keine Kirchensteuer, kinderlos (Standard), durchschnittl. Zusatzbeitrag 2,9 %."""
    lst_j = lohnsteuer_jahr(brutto_monat * 12, p, kinderlos)
    so_j = soli(lst_j)
    sv = sv_an(brutto_monat, p, kinderlos)
    lst, so = lst_j / 12, so_j / 12
    netto = brutto_monat - sv['summe'] - lst - so
    return dict(brutto=brutto_monat, lohnsteuer=lst, soli=so, **{f'sv_{k}': v for k, v in sv.items()}, netto=netto)


def sonstiger_bezug_steuer(jahresbrutto: float, bezug: float, p=P2026, kinderlos=True) -> int:
    """Lohnsteuer auf Einmalzahlung (Weihnachtsgeld) nach Jahrestabellen-Prinzip: LSt(Jahr+Bezug) - LSt(Jahr)."""
    return lohnsteuer_jahr(jahresbrutto + bezug, p, kinderlos) - lohnsteuer_jahr(jahresbrutto, p, kinderlos)


def sparplan(rate_monat: float, zins_pa: float, jahre: int, start_kapital=0.0):
    """Monatliche Einzahlung am Monatsende, monatliche Verzinsung mit (1+r)^(1/12)-1 (konformer Zins).
    Liefert Liste (jahr, eingezahlt, wert). Keine Kosten, keine Steuern (Modell)."""
    rm = (1 + zins_pa) ** (1 / 12) - 1
    wert, eing = start_kapital, start_kapital
    out = [(0, eing, wert)]
    for j in range(1, jahre + 1):
        for _ in range(12):
            wert = wert * (1 + rm) + rate_monat
            eing += rate_monat
        out.append((j, eing, wert))
    return out


def kaufkraft(betrag: float, index_alt: float, index_neu: float) -> float:
    """Was ist ein Betrag (alte Preise) zu neuen Preisen noch wert? betrag * index_alt / index_neu."""
    return betrag * index_alt / index_neu


def verdopplung_exakt(r: float) -> float:
    return math.log(2) / math.log(1 + r)


def minijob_grenze(mindestlohn: float) -> int:
    """§ 8 Abs. 1a SGB IV: Mindestlohn * 130 / 3, auf volle Euro aufgerundet."""
    return math.ceil(mindestlohn * 130 / 3)


VPI_2020 = {2020: 100.0, 2021: 103.1, 2022: 110.2, 2023: 116.7, 2024: 119.3, 2025: 121.9}  # Destatis, s. recherche-werte.md

if __name__ == '__main__':
    for b in (2000, 3000, 4000):
        n = netto_monat(b)
        print(b, {k: round(v, 2) for k, v in n.items()})
    print('Minijob 2026/2027:', minijob_grenze(13.90), minijob_grenze(14.60))
    print('Sparplan 100/5%/30:', round(sparplan(100, 0.05, 30)[-1][2], 2))
