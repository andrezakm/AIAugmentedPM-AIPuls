#!/usr/bin/env python3
"""Prüft die Abnahmekriterien, die ein Skript prüfen kann (docs/03-spezifikation.md, Abschnitt 5).

Aufruf: python3 scripts/pruefen.py
Baut zuerst die Seiten neu, prüft dann Runden und Seiten. Exit-Code 0, wenn alles grün ist.
Kriterien mit G (Gutachter) werden aufgelistet, aber nicht geprüft.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATEI = {"startumfrage": "startumfrage.csv", "stimmung": "stimmung.csv", "kanal": "kanal.csv",
         "retro-slot": "retro-slot.md", "nutzung": "nutzung.csv", "feedback": "feedback.md"}
KRITERIEN = {"nutzung": "fortschritt", "austausch": "fortschritt", "zuversicht": "stimmung", "klarheit": "stimmung"}
ENTSCHEIDUNGEN = {"angenommen", "abgelehnt", "zurückgestellt"}
RANKING = [r"\bRang\b", r"\bRanking\b", r"\bPlatz \d", r"\bBestenliste", r"\bSpitzenreiter", r"\bTop[ -]?\d", r"\bam (meisten|wenigsten) (genutzt|aktiv)"]

ergebnisse = []


def melde(ak, ok, text):
    ergebnisse.append((ak, ok, text))


def team():
    text = (ROOT / "context" / "team.md").read_text(encoding="utf-8")
    abschnitt = text.split("## Personen", 1)[1].split("##", 1)[0]
    kuerzel, namen = [], []
    for zeile in abschnitt.splitlines():
        teile = [t.strip() for t in zeile.strip().strip("|").split("|")]
        if len(teile) >= 3 and teile[0] not in ("Kürzel", "") and not set(teile[0]) <= set("-"):
            kuerzel.append(teile[0])
            if len(teile) >= 4:
                namen.append(teile[3])
    return kuerzel, [n for n in namen if n]


def sichtbarer_text(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def abschnitte(h):
    return re.findall(r'<section class="runde" id="runde-(\d+)".*?</section>', h, flags=re.S), \
        re.findall(r'(<section class="runde".*?</section>)', h, flags=re.S)


def main():
    bau = subprocess.run([sys.executable, str(ROOT / "scripts" / "seiten.py")], capture_output=True, text=True)
    melde("AK-12", bau.returncode == 0, "seiten.py läuft ohne Fehler" if bau.returncode == 0 else bau.stderr.strip()[-300:])
    if bau.returncode != 0:
        return ausgabe()

    runden = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "runden").glob("runde-*/runde.json"))]
    team_html = (ROOT / "output" / "team.html").read_text(encoding="utf-8")
    tl_html = (ROOT / "output" / "teamleitung.html").read_text(encoding="utf-8")
    text = sichtbarer_text(team_html)
    kuerzel, namen = team()
    nummern, sektionen = abschnitte(team_html)

    # AK-12: offline
    extern = re.findall(r'(?:src|href)\s*=\s*"(https?://[^"]+)"', team_html + tl_html) + re.findall(r"@import\s+url\(", team_html + tl_html)
    melde("AK-12", not extern, "Seiten laden nichts aus dem Internet" if not extern else f"Externe Ressourcen: {extern[:3]}")

    # AK-01: zwei getrennte Bereiche, Kriterien in der richtigen Ebene
    ok = len(sektionen) == len(runden)
    for s in sektionen:
        f = s.find('data-ebene="fortschritt"')
        st = s.find('data-ebene="stimmung"')
        if f < 0 or st < 0 or st < f:
            ok = False
            continue
        teil_f, teil_s = s[f:st], s[st:]
        for k, ebene in KRITERIEN.items():
            if f'data-kriterium="{k}"' not in (teil_f if ebene == "fortschritt" else teil_s):
                ok = False
    melde("AK-01", ok, "Fortschritt und Stimmung getrennt, Kriterien richtig zugeordnet")

    # AK-02: keine Kürzel, Namen, Zitate
    treffer = [k for k in kuerzel if re.search(rf"(?<![\w-]){re.escape(k)}(?![\w-])", text)]
    treffer += [n for n in namen if n in text]
    melde("AK-02", not treffer, "Keine Kürzel oder Namen auf der Team-Seite" if not treffer else f"Gefunden: {treffer}")
    zitate = [b["zitat"] for r in runden for liste in r["raster"].values() for t in liste for b in t["belege"]]
    zitate += [g["beleg"]["zitat"] for r in runden for g in r["geloest"]]
    saetze = set()
    # feedback.md ist eine Entscheidung des Teams, keine Aussage einer Person (Ziel und Begründungen stehen dort wörtlich, AK-09)
    for f in (ROOT / "input").rglob("*"):
        if f.suffix in (".csv", ".md") and f.name != "feedback.md":
            for satz in re.split(r'(?<=[.!?])\s+|[\n"]', f.read_text(encoding="utf-8")):
                satz = satz.strip()
                if len(satz) >= 30 and not satz.startswith(("#", "|", "Datum:")):
                    saetze.add(satz)
    gefunden = [z for z in zitate if z in text] + [s for s in saetze if s in text]
    melde("AK-02", not gefunden, f"Kein wörtliches Zitat aus input/ auf der Team-Seite ({len(zitate)} Zitate, {len(saetze)} Sätze geprüft)"
          if not gefunden else f"Zitate gefunden: {gefunden[:3]}")

    # AK-03 (Skript-Teil): keine Rangfolge
    rang = [m for p in RANKING for m in re.findall(p, sichtbarer_text(team_html) + sichtbarer_text(tl_html))]
    reihen_ok = all(list((r.get("nutzung_nach_gruppe") or {}).keys()) == sorted((r.get("nutzung_nach_gruppe") or {}).keys()) for r in runden)
    melde("AK-03", not rang and reihen_ok, "Keine Ranking-Begriffe, Gruppen in fester Reihenfolge" if not rang and reihen_ok else f"Ranking-Hinweise: {rang} / feste Reihenfolge: {reihen_ok}")

    # AK-04: jede Runde anwählbar, mit Ziel, Vorschlägen und Status
    knoepfe = len(re.findall(r"<nav class=\"runden\".*?</nav>", team_html, flags=re.S)[0].split("<button")) - 1
    ok = knoepfe == len(runden) and [int(n) for n in nummern] == [r["runde"] for r in runden]
    for r, s in zip(runden, sektionen):
        ok &= 'class="ziel"' in s
        for v in r["vorschlaege"]:
            ok &= f'data-vorschlag="{v["id"]}"' in s and ('class="tag ' in s)
    melde("AK-04", ok, f"{len(runden)} Runden anwählbar, jede mit Ziel, Vorschlägen und Status")

    # AK-05: Kriterium je Vorschlag, Rückblick ab Runde 2
    ok, fehlt = True, []
    for i, r in enumerate(runden):
        for v in r["vorschlaege"]:
            if v.get("kriterium") not in KRITERIEN or not v.get("annahme"):
                ok = False
                fehlt.append(v["id"])
        if i > 0:
            ids = {x["vorschlag"]: x for x in r["rueckblick"]}
            for v in runden[i - 1]["vorschlaege"]:
                x = ids.get(v["id"])
                if not x or x.get("bewegt") not in ("ja", "nein", "nicht bewertbar") or x.get("kriterium") != v["kriterium"]:
                    ok = False
                    fehlt.append(f"Rückblick {v['id']}")
    melde("AK-05", ok, "Jeder Vorschlag nennt ein Kriterium, ab Runde 2 mit Rückblick" if ok else f"Fehlt: {fehlt}")

    # AK-06: Belege oder „nicht messbar“, Werte gleich zahlen.json
    ok, probleme = True, []
    for r in runden:
        z = json.loads((ROOT / "runden" / f"runde-{r['runde']:02d}" / "zahlen.json").read_text(encoding="utf-8"))
        for k in KRITERIEN:
            kr = r["kriterien"].get(k)
            if kr is None:
                ok = False
                probleme.append(f"R{r['runde']} {k} fehlt")
                continue
            if kr["messbar"]:
                if not kr["belege"] or not all(b.get("quelle") and b.get("runde") for b in kr["belege"]):
                    ok = False
                    probleme.append(f"R{r['runde']} {k} ohne Beleg")
            elif kr["wert"] is not None or not kr.get("grund"):
                ok = False
                probleme.append(f"R{r['runde']} {k} nicht messbar ohne Grund")
            if kr["wert"] != z["kriterien"][k]["wert"]:
                ok = False
                probleme.append(f"R{r['runde']} {k}: {kr['wert']} ≠ zahlen.json {z['kriterien'][k]['wert']}")
    melde("AK-06", ok, "Jeder Wert hat Belege oder ist „nicht messbar“, alle Werte wie von zaehlen.py gerechnet" if ok else "; ".join(probleme))

    # Belege echt: jedes Zitat steht in seiner Quelle
    falsch = []
    for r in runden:
        belege = [b for liste in r["raster"].values() for t in liste for b in t["belege"]] + [g["beleg"] for g in r["geloest"]]
        for b in belege:
            f = ROOT / "input" / f"runde-{b['runde']:02d}" / DATEI.get(b["quelle"], b["quelle"] + ".md")
            if not f.exists() or b["zitat"] not in f.read_text(encoding="utf-8") or b["person"] not in kuerzel:
                falsch.append(f"R{r['runde']} {b['quelle']}: {b['zitat'][:40]}")
    melde("AK-06", not falsch, "Jedes Zitat steht wörtlich in seiner Quelle, mit gültigem Kürzel" if not falsch else f"Nicht gefunden: {falsch[:3]}")

    # AK-08: alle Quellen genannt
    ok, fehlt = True, []
    for r, s in zip(runden, sektionen):
        ids = {q["id"] for q in r["quellen"]}
        for q in ids:
            if f'data-quelle="{q}"' not in s:
                ok = False
                fehlt.append(f"R{r['runde']} {q}")
        genutzt = {b["quelle"] for liste in r["raster"].values() for t in liste for b in t["belege"]}
        for q in genutzt - ids:
            ok = False
            fehlt.append(f"R{r['runde']} {q} genutzt, aber nicht als Quelle geführt")
    melde("AK-08", ok, "Team-Seite nennt alle Quellen jeder Runde" if ok else f"Fehlt: {fehlt}")

    # AK-09: Ziel vom Team
    ok, probleme = True, []
    for r in runden:
        z = r.get("ziel")
        if z is None:
            continue
        beleg = ROOT / z.get("beleg", "")
        if z.get("quelle") != "/puls-entscheiden" or not beleg.is_file():
            ok = False
            probleme.append(f"R{r['runde']}: Quelle oder Beleg fehlt")
        elif z["text"] not in beleg.read_text(encoding="utf-8"):
            ok = False
            probleme.append(f"R{r['runde']}: Ziel steht nicht wörtlich im Feedback")
        if z.get("text") == r["zielvorschlag"]["text"] and z.get("aus_zielvorschlag") != "übernommen":
            ok = False
            probleme.append(f"R{r['runde']}: Zielvorschlag stillschweigend übernommen")
        for v in r["vorschlaege"]:
            if v["entscheidung"] not in ENTSCHEIDUNGEN or not v.get("begruendung_team"):
                ok = False
                probleme.append(f"R{r['runde']} {v['id']}: Entscheidung ohne Team-Begründung")
    melde("AK-09", ok, "Jedes Ziel steht wörtlich im Team-Feedback, jede Entscheidung hat eine Begründung" if ok else "; ".join(probleme))

    return ausgabe()


def ausgabe():
    breite = max(len(t) for _, _, t in ergebnisse)
    for ak, ok, t in ergebnisse:
        print(f"{'grün' if ok else 'ROT '}  {ak}  {t}")
    print("\nVom Gutachter zu prüfen: AK-03 (Rest), AK-07, AK-10, AK-11, AK-13")
    rot = [ak for ak, ok, _ in ergebnisse if not ok]
    print(f"\n{len(ergebnisse) - len(rot)} von {len(ergebnisse)} Prüfungen grün." + (f" Rot: {', '.join(sorted(set(rot)))}" if rot else ""))
    return 1 if rot else 0


if __name__ == "__main__":
    sys.exit(main())
