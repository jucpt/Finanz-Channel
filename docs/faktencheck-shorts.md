# Faktencheck Shorts S01–S12

Stand: 09.12.2026 · unabhängige Nachrechnung (eigenes Skript, siehe Anhang; **nicht** scripts/calc/finanz.py oder zahlen.json) · keine Rechts- oder Steuerberatung.

Legende: **OK** = stimmt · **FEHLER** = falsch oder irreführend, vor Upload ändern · **[PRÜFEN]** = plausibel, aber Quelle/Formulierung absichern.

## Zentraler Befund: Vorsorgepauschale 2026 (betrifft S01, S02, S06)

Die Skripte setzen den neuen **AV-Teilbetrag** (1,3 %) **immer voll** in der Vorsorgepauschale an. Nach § 39b Abs. 2 Satz 5 Nr. 3 EStG n. F. / BMF-Schreiben vom 14.08.2025 wird der AV-Teilbetrag aber **nur angesetzt, soweit er zusammen mit den Teilbeträgen für Kranken- und Pflegeversicherung 1.900 € nicht übersteigt** (so Haufe „Neue Regeln zur Vorsorgepauschale beim Lohnsteuerabzug ab 2026“ und weitere Sekundärquellen; Primärtext nicht abrufbar, haufe.de/lohn-info.de im Netz der Session gesperrt → Gegenprobe mit BMF-Lohnsteuerrechner empfohlen).
Bei 3.000 € brutto liegen KV+PV schon bei 3.906 €/Jahr → **AV-Teilbetrag = 0**. Folge: Lohnsteuer **293,08 €** statt 282,50 €, Netto **2.054,42 €** statt 2.065 €.
Hinweis: Auch die Prüfvorgabe für diesen Faktencheck nannte „+ AV-AN“ ohne Deckel. Das Skript rechnet deshalb beide Varianten („voll“ = Skript-Modell, „gedeckelt“ = Rechtslage laut Quellen). Unter dem Skript-Modell stimmen die Zahlen bis auf 1 Cent (S02).

Weitere Rechenregeln (eigene Umsetzung): Jahreshochrechnung × 12, AN-Pauschbetrag 1.230 €, SA-Pauschbetrag 36 €, Vorsorgepauschale auf volle € aufgerundet, KV mit ermäßigtem Satz 14,0 %/2 + 1,45 %, ESt nach § 32a abgerundet, Monats-LSt = Jahres-LSt ÷ 12 auf Cent **abgerundet**, kein Soli (Freigrenze 20.350 €), keine KiSt.

---

## S01 · Brutto → Netto — Note **6/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| s02 Rente | 279 € | 279,00 € (9,3 %) | OK |
| s02 Kranken + Pflege | 334,50 € (262,50 + 72) | 262,50 + 72,00 = 334,50 € | OK |
| s02 Arbeitslos | 39 € | 39,00 € | OK |
| s02 Lohnsteuer | 282,50 € | **293,08 €** (AV-Teilbetrag gedeckelt, VSP 7.254 €, zvE 27.480 €, ESt 3.517 €). Skript-Modell (AV voll) ergäbe 282,50 € | **FEHLER** |
| s01/Bild/Hook Netto | 2.065 € | **2.054,42 €** (≈ „rund 2.054 €“) | **FEHLER** |
| s03 Abzüge zusammen | 935 €, 31,2 % | **945,58 €, 31,5 %** | **FEHLER** |
| s03 „fast ein Drittel“ | – | 31,5 % → passt | OK |
| s03 „gut zwei Drittel SV“ / Bild „70 %“ | 70 % | 652,50 ÷ 945,58 = 69,0 % → „gut zwei Drittel“ OK, Bild „69 %“ | OK (Bild anpassen) |
| SV-Sätze 2026 (RV 18,6, AV 2,6, KV 14,6 + Ø 2,9, PV 3,6 + 0,6) | – | lt. recherche-werte.md amtlich | OK |
| s04 Gegenleistung der SV | – | sachlich korrekt | OK |
| Hook-Varianten „935 €“ | 935 € | 945,58 € → „946 €“ | **FEHLER** (Reserve-Hooks) |

## S02 · Mythos-Akte #1 — Note **6/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Netto 3.000 € | 2.065,00 € | **2.054,42 €** | **FEHLER** (Folgefehler S01) |
| Netto 3.100 € | 2.121,83 € | **2.110,75 €** (LSt 315,00 €). Skript-Modell ergäbe 2.121,84 € (LSt 3.647 ÷ 12 = 303,916… wird abgerundet auf 303,91, nicht 303,92) | **FEHLER** |
| s02/Bild Plus netto | 56,83 € | **56,33 €** | **FEHLER** |
| s04/Bild Abgaben auf +100 € | 43 % / 43,17 % | **43,67 % → „44 Prozent“** | **FEHLER** |
| s03 „höherer Steuersatz nur für zusätzliche Euros“ | – | korrekt (Grenzsteuersatz ca. 27,3–27,7 %) | OK |
| s04 „Weniger als vorher wird es dadurch nie“ | – | beim Lohn korrekt (Übergangsbereich/Soli-Milderungszone ohne Sprung). Ausnahme Transferleistungen nur im Bild genannt | [PRÜFEN] Ausnahme kurz mitsprechen |
| Mythos-Urteil „Falsch“ | – | korrekt | OK |

## S03 · Damals vs. Heute (Mindestlohn) — Note **8/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Mindestlohn 2015 / 2025 | 8,50 € / 12,82 € | MiLoG 2014 / 4. MiLoV; bestätigt (Websuche, recherche-vpi-zinsen.md) | OK |
| s01 „ist seit 2015 um 51 % gestiegen“ (Präsens) | 51 % | Stand Dez. 2026 gilt **13,90 €** → +63,5 %. 51 % gilt nur **bis 2025** | **FEHLER** (irreführend) → „ist von 2015 bis 2025 um 51 % gestiegen“ |
| s02 Nominal | +50,8 % | 12,82 ÷ 8,50 − 1 = 50,82 % | OK |
| s03 Preise | +29 % / 28,99 | 121,9 ÷ 94,5 − 1 = 28,99 % | OK |
| s04 8,50 € in Preisen 2025 | 10,96 € | 10,9646 € | OK |
| s04 real | +16,9 %, Hook „17 %“ | 16,92 % | OK |
| Bild „nur ein Drittel der Schlagzeile“ | – | 16,92 ÷ 50,82 = 0,333 | OK |
| VPI 2015 = 94,5 | – | nur Sekundärquelle (recherche-vpi-zinsen.md) | [PRÜFEN] |

## S04 · Zinseszins-Uhr (25 vs. 35) — Note **10/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Laufzeiten | 504 / 384 Monate | 42 J. / 32 J. bis 67 | OK |
| Start 25 | 82.982,11 € | 82.982,11 € | OK |
| Start 35 | 46.205,54 € | 46.205,54 € | OK |
| Differenz | 36.776,57 € / „36.777“ | 36.776,57 € | OK |
| Einzahlungen | 25.200 / 19.200, „6.000 weniger“ | korrekt | OK |
| Chart-Stützstellen | 614 … 82.982 | identisch | OK |
| Annahmen gesprochen („5 %, keine Garantie“) + Bild | – | vorhanden, kein Produkt genannt | OK |

## S05 · Azubi-Gehalt — Note **10/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| RV / KV / PV / AV | 102,30 / 96,25 / 19,80 / 14,30 | identisch (unter 23: kein Zuschlag) | OK |
| Netto | 867,35 € | 867,35 € | OK |
| Lohnsteuer | 0 € | VSP 2.753 € (AV hier voll, da KV+PV+AV = 1.524,60 € < 1.900 €), zvE 9.181 € < 12.348 € | OK |
| Bild zvE | 9.181,80 € | 9.181 € (VSP wird aufgerundet) – vernachlässigbar | OK |
| s04 „21 Prozent“ | 21,1 % | 21,15 % | OK |
| Übergangsbereich gilt nicht für Azubis | – | korrekt volle Sätze (§ 20 Abs. 2 SGB IV) | OK |
| „ab 23 Pflegezuschlag für Kinderlose“ | 0,6 % | § 55 Abs. 3 SGB XI; 2027 ggf. 0,9 % (PNOG, Entwurf) | OK |

## S06 · Mythos-Akte #2 (Weihnachtsgeld) — Note **5/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Methode sonstiger Bezug (§ 39b Abs. 3) | LSt(37.500) − LSt(36.000) | korrekt | OK |
| s03 Lohnsteuer auf WG | 322 € | **330 €** (3.847 − 3.517; AV-Teilbetrag gedeckelt) | **FEHLER** |
| s03 Sozialabgaben | 326,25 € | 21,75 % × 1.500 = 326,25 € (Dez.-Brutto 4.500 € < BBG) | OK |
| s02 Netto | 851,75 €, 57 % | **843,75 €, 56 %** (56,25 %) | **FEHLER** |
| s04 Satz aufs WG | 21,5 % | **22,0 %** | **FEHLER** |
| s04 Ø-Satz Gehalt | 9,4 % | **9,8 %** (3.517 ÷ 36.000) | **FEHLER** |
| s04 „dein **höchster** Steuersatz, hier 21,5 %“ | – | Begriff falsch: Grenzsteuersatz liegt bei ca. 27,3 %; 21,5 % bzw. 22 % ist der effektive LSt-Satz aufs WG (weil SV-Anteile die Bemessung mindern) → „auf die Extra-Zahlung wirkt die Progression: effektiv 22 % statt Ø 9,8 %“ | **FEHLER** (Formulierung) |
| Rechenweg-Zeile „Lohnsteuer Jahr ohne WG (36.000 €):“ | leer | Wert fehlt (3.517 €) | [PRÜFEN] |
| Hook-Reserve „43 % weg?“ | 43 % | 43,75 % → „44 %“ | **FEHLER** (Reserve) |

## S07 · Zinseszins-Uhr (100 €/40 J.) — Note **8/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Einzahlung | 48.000 € | 480 × 100 € | OK |
| 5 % | 148.252,46 € | 148.252,46 € | OK |
| 2 % | 73.144,43 € | 73.144,43 € | OK |
| Bild Zinsen gesamt | 100.252,46 € | 100.252,46 € | OK |
| s03 „gut 100.000 Euro davon **Zinsen auf Zinsen**“ | – | Nur ca. 53.400 € sind Zinseszins, ca. 46.800 € einfache Zinsen auf die Einzahlungen | **FEHLER** → „Zinsen und Zinseszinsen“ (wie im Bild) |
| s03 „größter Teil in den letzten zehn Jahren“ | – | 54.715 € von 100.252 € = 54,6 % | OK |
| s04 Kaufkraft | 67.142,12 € | 148.252,46 ÷ 1,02^40 = 67.142,12 € | OK |
| Hook-Reserve „75.000 € Unterschied“ | – | 75.108 € | OK |
| Titel „148.252 € raus?“ | – | mit „?“ und „Modellrechnung“ vertretbar; „keine Garantie“ nur im Bild | [PRÜFEN] mündlich ergänzen |

## S08 · Damals vs. Heute (1.000 € von 2020) — Note **10/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Kaufkraft 2025 | 820,34 € | 820,34 € | OK |
| Balken 2021–2024 | 969,93 / 907,44 / 856,90 / 838,22 | identisch | OK |
| Inflation 2022 / 2023 | 6,9 % / 5,9 % | 6,89 % / 5,90 % (Destatis) | OK |
| Umgekehrt | 1.219 € | 1.219,00 € | OK |
| „Stand 2025“ genannt | – | korrekt eingeordnet | OK |
| Hook-Reserve „Seit 2020 ist **alles** 21,9 % teurer“ | – | Durchschnitt, nicht „alles“ | [PRÜFEN] (Reserve) |

## S09 · Mythos-Akte #3 (25 €) — Note **9/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Modellwert | 37.063,11 € | 37.063,11 € | OK |
| Einzahlung | 12.000 € | 12.000 € | OK |
| Faktor | 3,09 | 3,0886 (identisch bei 100 €) | OK |
| s03 „genau gleich groß“ | – | im Modell ohne Kosten korrekt; in der Praxis machen Mindest-/Fixgebühren kleine Raten relativ teurer | [PRÜFEN] „im Modell, ohne Kosten“ mitsprechen |
| Renditeannahme | „angenommen 5 %“ | gekennzeichnet, kein Produkt genannt | OK |

## S10 · Damals vs. Heute (50-€-Geschenk) — Note **9/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Gleiche Kaufkraft | 64,50 € | 64,497 € | OK |
| Wert in 2015-Preisen | 38,76 € | 38,761 € | OK |
| Preisanstieg | 29 % | 28,99 % | OK |
| Formel | Betrag × Index heute ÷ Index damals | korrekt | OK |
| „heute“ / „seit 2015“ | 2025-Jahreswerte | Video im Dez. 2026: „heute“ meint 2025 (laut Bild); mit 2026er-Preisen läge der Wert höher (ca. 66 €) | [PRÜFEN] „Stand 2025“ sagen |
| VPI 2015 = 94,5 | – | Sekundärquelle | [PRÜFEN] (bereits markiert) |

## S11 · Zinseszins-Uhr (72er-Regel) — Note **9/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| 72 ÷ 5 | 14,4 J. (exakt 14,2) | 14,40 / 14,21 → „gut 14 Jahre“ | OK |
| 72 ÷ 2,6 | 27,7 (exakt 27,0) | 27,69 / 27,00 → „etwa 27 Jahre“ | OK |
| 72 ÷ 2 | 36 (exakt 35,0) | 36,00 / 35,00 | OK |
| Kurve Kaufkraft | 97,47 … 50,01 (J. 27) … 35,82 | identisch | OK |
| Inflation Nov. 2026 | 2,6 % vorläufig | Destatis PM 417 vom 30.11.2026 bestätigt; endgültig am 10.12.2026 | OK / [PRÜFEN] Endwert vor Upload |
| EZB-Ziel 2 % | – | korrekt | OK |
| s01 „halbiert sich **dein Geld**“ | – | gemeint ist die Kaufkraft (s03 sagt es richtig) | [PRÜFEN] → „die Kaufkraft deines Geldes“ |

## S12 · Was ändert sich 2027 — Note **9/10**

| Aussage | Skript | Ergebnis | Status |
|---|---|---|---|
| Minijob 2027 | 14,60 × 130 ÷ 3 = 632,67 → 633 € | korrekt, § 8 Abs. 1a SGB IV | OK |
| Minijob 2026 | 603 € | 602,33 → 603 € | OK |
| „30 Euro mehr“ | +30 € | korrekt | OK |
| Mindestlohn 13,90 → 14,60 € | – | 5. MiLoV (BGBl. 2025 I Nr. 268) | OK |
| Vollzeit-Plus | 121,33 € | 0,70 × 40 × 52 ÷ 12 = 121,33 € (Annahme 40 h im Bild) | OK |
| „Fest beschlossen“: höhere BBG | RV 8.850 / KV 6.375 € | laut DRV-Meldung/DATEV Bundesrat 20.11.2026; BGBl. nicht gesehen | [PRÜFEN] |
| Steuerreform 2027 nicht beschlossen (Stand 09.12.) | – | deckt sich mit recherche-werte.md | OK / [PRÜFEN] vor Upload |

---

## Compliance / Formulierungen (alle Shorts)

- Keine Einzelprodukte, keine Kauf-/Verkaufsaufforderung → keine Anlageempfehlung i. S. v. MAR Art. 20 erkennbar. Renditen sind als Annahme gekennzeichnet (S04 auch mündlich „keine Garantie“).
- Empfehlung: In S07 und S09 „keine Garantie“ bzw. „im Modell“ auch mündlich sagen. S07-Titel „148.252 € raus?“ nicht ohne Fragezeichen/Modell-Hinweis in Thumbnails verwenden (YouTube-Spam-Richtlinie, Renditeversprechen).
- Zeitbezug: Bei Veröffentlichung im Dez. 2026 „heute/seit“ mit 2025-Werten vermeiden (S03, S10). In S08 sauber gelöst („Stand 2025“).

## Notenübersicht

| Short | Note | Hauptgrund |
|---|---|---|
| S01 | 6 | Lohnsteuer/Netto (Vorsorgepauschale) |
| S02 | 6 | Folgefehler: +56,33 €, 44 % |
| S03 | 8 | „ist seit 2015 um 51 % gestiegen“ (heute 13,90 €) |
| S04 | 10 | – |
| S05 | 10 | – |
| S06 | 5 | LSt 330 €, Netto 843,75 €, 56 %, 22 % / 9,8 %, „höchster Steuersatz“ |
| S07 | 8 | „Zinsen auf Zinsen“ |
| S08 | 10 | – |
| S09 | 9 | Kostenhinweis fehlt |
| S10 | 9 | „heute“ = 2025 |
| S11 | 9 | „dein Geld halbiert sich“ |
| S12 | 9 | BBG-Status nur laut Bericht |

## Quellen der Prüfung
- docs/recherche-werte.md, docs/recherche-vpi-zinsen.md, docs/recherche-compliance.md
- Websuche: Haufe „Neue Regeln zur Vorsorgepauschale beim Lohnsteuerabzug ab 2026“ (https://www.haufe.de/steuern/finanzverwaltung/vorsorgepauschale-im-lohnsteuerabzugsverfahren-ab-2026_164_658714.html), BMF-Schreiben 14.08.2025 IV C 5 – S 2367/00012/004/033 (https://www.otto-schmidt.de/news/steuerrecht/vorsorgepauschale-im-lohnsteuerabzugsverfahren-ab-2026-2025-08-22.html)
- Destatis PM 417 vom 30.11.2026 (https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_417_611.html)
- 5. MiLoV (https://www.gesetze-im-internet.de/milov5/BJNR10C0A0025.html), Bundesregierung Mindestlohn (https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010)

## Anhang: Prüfskript (faktencheck.py)

```python
"""Unabhängige Nachrechnung der Shorts S01–S12 (Stand 09.12.2026).
Eigene Implementierung, nutzt NICHT scripts/calc/finanz.py oder zahlen.json."""
import math
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR, ROUND_CEILING

def c(x):   # kaufm. Rundung auf Cent
    return float(Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP))

# ---------- § 32a EStG 2026 ----------
def est2026(zve):
    x = math.floor(zve)
    if x <= 12348: e = 0
    elif x <= 17799:
        y = (x - 12348) / 10000; e = (914.51 * y + 1400) * y
    elif x <= 69878:
        z = (x - 17799) / 10000; e = (173.10 * z + 2397) * z + 1034.87
    elif x <= 277825: e = 0.42 * x - 11135.63
    else: e = 0.45 * x - 19470.38
    return math.floor(e)

# ---------- SV 2026, AN-Anteile ----------
RV, AV, KV, ZB, PV, PVK = .186, .026, .146, .029, .036, .006
def sv_monat(brutto, kinderlos_ab23=True):
    rv = c(brutto * RV / 2); av = c(brutto * AV / 2)
    kv = c(brutto * (KV + ZB) / 2)
    pv = c(brutto * (PV / 2 + (PVK if kinderlos_ab23 else 0)))
    return dict(rv=rv, av=av, kv=kv, pv=pv, summe=c(rv + av + kv + pv))

# ---------- Vorsorgepauschale (Lohnsteuerabzug, StKl I) ----------
def vsp(jahreslohn, kinderlos_ab23=True, av_modus="gedeckelt"):
    """av_modus: 'voll'      = AV-Teilbetrag immer voll (Vorgabe/Skript)
                 'gedeckelt' = AV nur, soweit KV+PV+AV <= 1.900 € (§ 39b Abs. 2 S. 5 Nr. 3 EStG n.F.,
                               BMF 14.08.2025 laut Haufe/Sekundärquellen)"""
    rv = jahreslohn * RV / 2
    kv = jahreslohn * (0.140 / 2 + ZB / 2)                 # ermäßigter Satz 14,0 %
    pv = jahreslohn * (PV / 2 + (PVK if kinderlos_ab23 else 0))
    av = jahreslohn * AV / 2
    if av_modus == "voll":
        av_ans = av
    else:
        av_ans = max(0.0, min(av, 1900 - (kv + pv)))
    return math.ceil(round(rv + kv + pv + av_ans, 6))   # Summe auf volle € aufrunden

def lst_jahr(jahreslohn, av_modus="gedeckelt", kinderlos_ab23=True):
    zve = jahreslohn - 1230 - 36 - vsp(jahreslohn, kinderlos_ab23, av_modus)
    return est2026(max(0, zve)), zve

def lst_monat(brutto, **kw):
    j, _ = lst_jahr(12 * brutto, **kw)
    return float(Decimal(str(j / 12)).quantize(Decimal("0.01"), ROUND_FLOOR))

def netto(brutto, **kw):
    sv = sv_monat(brutto, kw.get("kinderlos_ab23", True))
    l = lst_monat(brutto, **kw)
    return c(brutto - sv["summe"] - l), sv, l

# ---------- Sparplan ----------
def fv_sparplan(rate, p, monate):
    rm = (1 + p) ** (1 / 12) - 1
    return rate * ((1 + rm) ** monate - 1) / rm

VPI = {2015: 94.5, 2020: 100.0, 2021: 103.1, 2022: 110.2, 2023: 116.7, 2024: 119.3, 2025: 121.9}

def pct(a): return f"{a*100:.2f} %"

if __name__ == "__main__":
    print("=== S01 / S02 Brutto-Netto ===")
    for modus in ("voll", "gedeckelt"):
        for b in (3000, 3100):
            n, sv, l = netto(b, av_modus=modus)
            j, zve = lst_jahr(12 * b, av_modus=modus)
            print(f"[{modus}] {b}: SV {sv} LSt/M {l} (Jahr {j}, zvE {zve}, VSP {vsp(12*b, av_modus=modus)}) Netto {n} "
                  f"Abzüge {c(b-n)} = {pct((b-n)/b)}; SV-Anteil an Abzügen {pct(sv['summe']/(b-n))}")
        n0 = netto(3000, av_modus=modus)[0]; n1 = netto(3100, av_modus=modus)[0]
        print(f"[{modus}] +netto {c(n1-n0)}  Abgabenquote auf +100: {pct((100-(n1-n0))/100)}")

    print("=== S05 Azubi 1.100, unter 23 ===")
    for modus in ("voll", "gedeckelt"):
        n, sv, l = netto(1100, av_modus=modus, kinderlos_ab23=False)
        j, zve = lst_jahr(13200, av_modus=modus, kinderlos_ab23=False)
        print(f"[{modus}] SV {sv} LSt {l} zvE {zve} Netto {n} Abzugsquote {pct((1100-n)/1100)}")

    print("=== S06 Weihnachtsgeld (sonstiger Bezug, § 39b Abs. 3) ===")
    for modus in ("voll", "gedeckelt"):
        l0, _ = lst_jahr(36000, av_modus=modus); l1, _ = lst_jahr(37500, av_modus=modus)
        sv = c(1500 * (RV/2 + AV/2 + (KV+ZB)/2 + PV/2 + PVK))
        lw = l1 - l0
        print(f"[{modus}] LSt Jahr 36.000: {l0} (Ø {pct(l0/36000)}), 37.500: {l1}; LSt WG {lw} ({pct(lw/1500)}); "
              f"SV {sv}; Netto {c(1500-lw-sv)} = {pct((1500-lw-sv)/1500)}; Monatsbrutto Dez 4.500 < BBG KV 5.812,50")

    print("=== S03 Mindestlohn real ===")
    nom = 12.82 / 8.50 - 1; pr = VPI[2025] / VPI[2015] - 1
    umg = 8.50 * VPI[2025] / VPI[2015]; real = 12.82 / umg - 1
    print(f"nominal {pct(nom)}, Preise {pct(pr)}, 8,50 in 2025-Preisen {umg:.4f}, real {pct(real)}, "
          f"real/nominal {real/nom:.3f}; Stand Dez 2026: 13,90/8,50-1 = {pct(13.90/8.5-1)}")

    print("=== S04 ===")
    a = fv_sparplan(50, .05, 504); b = fv_sparplan(50, .05, 384)
    print(f"Start25 {a:.2f}  Start35 {b:.2f}  Diff {a-b:.2f}  Einz. {50*504}/{50*384}")
    pts = [round(fv_sparplan(50, .05, 12*k)) for k in range(0, 43)]
    print("Chart-Stützstellen (Jahre 0..42):", pts[:6], "...", pts[-3:])

    print("=== S07 ===")
    f5 = fv_sparplan(100, .05, 480); f2 = fv_sparplan(100, .02, 480)
    print(f"5 %: {f5:.2f}  2 %: {f2:.2f}  Zinsen 5 %: {f5-48000:.2f}  real {f5/1.02**40:.2f}  Diff 5-2: {f5-f2:.2f}")
    # einfache (nicht verzinste) Zinsen auf Einzahlungen bei konformem Monatszins -> Anteil echter Zinseszins
    rm = 1.05 ** (1/12) - 1
    einfach = sum(100 * rm * (480 - k) for k in range(1, 481))
    print(f"einfache Zinsen ohne Zinseszins ≈ {einfach:.0f}, Zinseszins-Anteil ≈ {f5-48000-einfach:.0f}")
    z30 = fv_sparplan(100, .05, 360) - 36000
    print(f"Zinsen bis Jahr 30: {z30:.0f}; in den letzten 10 Jahren: {f5-48000-z30:.0f} = {pct((f5-48000-z30)/(f5-48000))}")
    for p, last in ((.02, 73144), (.05, 148252)):
        print(" Chart", p, [round(fv_sparplan(100, p, 12*k)) for k in (1, 10, 20, 30, 40)])

    print("=== S08 ===")
    for y in range(2020, 2026): print(y, c(1000 * 100 / VPI[y]))
    print("Raten", {y: pct(VPI[y]/VPI[y-1]-1) for y in range(2021, 2026)}, "umgekehrt", c(1000*VPI[2025]/100))

    print("=== S09 ===")
    f = fv_sparplan(25, .05, 480); print(f"{f:.2f}  Faktor {f/12000:.4f}  /100€: {fv_sparplan(100,.05,480)/48000:.4f}")

    print("=== S10 ===")
    print(c(50 * VPI[2025] / VPI[2015]), c(50 * VPI[2015] / VPI[2025]))

    print("=== S11 ===")
    for p in (5, 2.6, 2):
        print(p, "72er", round(72 / p, 2), "exakt", round(math.log(2) / math.log(1 + p/100), 2))
    print("Kaufkraft 100 € J1/J27/J40:", [round(100/1.026**k, 2) for k in (1, 27, 40)])

    print("=== S12 ===")
    for ml in (13.90, 14.60):
        print(ml, ml*130/3, math.ceil(round(ml*130/3, 6)))
    print("Vollzeit +", c((14.60-13.90)*40*52/12))
```
