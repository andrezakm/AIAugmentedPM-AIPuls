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


def einzelrollen():
    """Rollen, die nur eine Person hat, als Wortstamm (Designerin -> Design)."""
    text = (ROOT / "context" / "team.md").read_text(encoding="utf-8")
    abschnitt = text.split("## Personen", 1)[1].split("##", 1)[0]
    rollen = []
    for zeile in abschnitt.splitlines():
        teile = [t.strip() for t in zeile.strip().strip("|").split("|")]
        if len(teile) >= 3 and teile[0] not in ("Kürzel", "") and not set(teile[0]) <= set("-"):
            rollen.append(teile[1])
    stamm = lambda r: re.sub(r"(erin|er|in)$", "", r)
    zaehler = {}
    for r in rollen:
        zaehler[stamm(r)] = zaehler.get(stamm(r), 0) + 1
    einzeln = [st for st, n in zaehler.items() if n == 1]
    frei = freigegebene_arbeitsgebiete(text)
    # Freigegebenes Arbeitsgebiet: das Gebiet darf genannt werden, die Rolle selbst nie.
    return [r for r in rollen if stamm(r) in frei and stamm(r) in einzeln] + [st for st in einzeln if st not in frei]


def freigegebene_arbeitsgebiete(text):
    """Arbeitsgebiete, die das Team als gemeinsam freigegeben hat (Abschnitt in team.md)."""
    if "## Gemeinsame Arbeitsgebiete" not in text:
        return set()
    abschnitt = text.split("## Gemeinsame Arbeitsgebiete", 1)[1].split("\n## ", 1)[0]
    frei = set()
    for zeile in abschnitt.splitlines():
        teile = [t.strip() for t in zeile.strip().strip("|").split("|")]
        if len(teile) >= 3 and teile[0] not in ("Arbeitsgebiet", "") and not set(teile[0]) <= set("-"):
            frei.add(teile[0])
    return frei


def gruppengroessen():
    """Kürzel -> Gruppe und Gruppe -> Zahl der Personen, aus context/team.md."""
    text = (ROOT / "context" / "team.md").read_text(encoding="utf-8")
    abschnitt = text.split("## Personen", 1)[1].split("##", 1)[0]
    kuerzel, gruppen = {}, {}
    for zeile in abschnitt.splitlines():
        teile = [t.strip() for t in zeile.strip().strip("|").split("|")]
        if len(teile) >= 3 and teile[0] not in ("Kürzel", "") and not set(teile[0]) <= set("-"):
            kuerzel[teile[0]] = teile[2]
            gruppen[teile[2]] = gruppen.get(teile[2], 0) + 1
    return {"kuerzel": kuerzel, "gruppen": gruppen}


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
    # Die einfache Teamseite zeigt zusätzlich frage und vorhaben_rueckblick: Datenschutz gilt für alle Teamseiten,
    # auch für teamseite.html, die als Artefakt veröffentlicht wird
    for name in ("team-einfach.html", "teamseite.html"):
        einfach = ROOT / "output" / name
        if einfach.exists():
            text += " " + sichtbarer_text(einfach.read_text(encoding="utf-8"))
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
    # Ein Zitat erkennt man erst ab vier Wörtern wieder. Kürzere Fragmente („Teamregel ist fertig.“) sind normale Sprache.
    gefunden = [z for z in zitate if len(z.split()) >= 4 and z in text] + [s for s in saetze if s in text]
    melde("AK-02", not gefunden, f"Kein wörtliches Zitat aus input/ auf der Team-Seite ({len(zitate)} Zitate, {len(saetze)} Sätze geprüft)"
          if not gefunden else f"Zitate gefunden: {gefunden[:3]}")

    # AK-02: keine Einzelrollen, auch nicht in Ziel und Team-Begründungen (Regel 7 gilt für alles auf der Team-Seite)
    rollen = [st for st in einzelrollen() if re.search(rf"(?<![\w-]){re.escape(st)}\w*(?!-)", text)]
    melde("AK-02", not rollen, "Keine Rolle mit nur einer Person auf der Team-Seite" if not rollen else f"Einzelrolle genannt: {rollen}")

    # AK-02: Was Agent und Team-Chat über ohne_belege.py bekommen, geht nicht über die Team-Seite hinaus
    probleme = []
    letzte = runden[-1]["runde"]
    for args in ([f"{letzte:02d}"], ["--vor-entscheidung", f"{letzte:02d}"]):
        aus = subprocess.run([sys.executable, str(ROOT / "scripts" / "ohne_belege.py"), *args], capture_output=True, text=True)
        if aus.returncode != 0:
            probleme.append(f"ohne_belege.py {' '.join(args)} bricht ab")
            continue
        daten = json.loads(aus.stdout)
        roh = aus.stdout
        probleme += [f"{' '.join(args)}: Kürzel {k}" for k in kuerzel if re.search(rf'(?<![\w-]){re.escape(k)}(?![\w-])', roh)]
        probleme += [f"{' '.join(args)}: Feld {f}" for f in ('"zitat"', '"person"', '"gruppen"', '"skills_oder_claude_code"') if f in roh]
        if args[0] == "--vor-entscheidung":
            r = daten[-1]
            if "ziel" in r or "blick_von_aussen" in r or any("entscheidung" in v for v in r["vorschlaege"]):
                probleme.append("--vor-entscheidung zeigt Entscheidungen der Runde")
    melde("AK-02", not probleme, "ohne_belege.py gibt nur aus, was die Team-Seite zeigt, vor der Entscheidung ohne Entscheidungen" if not probleme else "; ".join(probleme))

    # AK-02 und AK-07: Gruppen zählen Personen, Nennungen zählen Ereignisse
    groesse = gruppengroessen()
    probleme = []
    for r in runden:
        for liste in r["raster"].values():
            for t in liste:
                personen = {b["person"] for b in t["belege"]}
                ereignisse = {(b["person"], b.get("ereignis") or i) for i, b in enumerate(t["belege"])}
                je = {}
                for k in personen:
                    je[groesse["kuerzel"][k]] = je.get(groesse["kuerzel"][k], 0) + 1
                zeigen = len(personen) >= 3 and all(n < groesse["gruppen"][g] for g, n in je.items())
                soll = dict(sorted(je.items())) if zeigen else {}
                if t["personen"] != len(personen) or t["nennungen"] != len(ereignisse) or t["gruppen"] != soll:
                    probleme.append(f'{t["id"]}: {t["nennungen"]}/{t["personen"]}/{t["gruppen"]} statt {len(ereignisse)}/{len(personen)}/{soll}')
    melde("AK-07", not probleme, "Nennungen zählen Ereignisse, Personen sind verschieden, Gruppen nur ab drei Personen und nie vollständig"
          if not probleme else "; ".join(probleme[:4]))
    gruppennamen = list(gruppengroessen()["gruppen"])
    meta = re.findall(r'<span class="c">([^<]*)</span>', team_html)
    verraeterisch = [m for m in meta if any(g in m for g in gruppennamen)]
    verraeterisch += ["Skills oder Claude Code je Gruppe"] if 'data-label="Skills oder Claude Code"' in team_html else []
    melde("AK-02", not verraeterisch, "Keine Gruppen an Themen, keine Ja-Nein-Werte je Gruppe, die sich zurückrechnen lassen"
          if not verraeterisch else f"Gruppenangaben auf der Team-Seite: {verraeterisch[:3]}")

    # AK-14: Monitoring zuerst
    nach_kopf = team_html.split("</header>", 1)[1].lstrip()
    ok = nach_kopf.startswith('<section class="monitor"')
    probleme = [] if ok else ["Erstes Element nach dem Kopf ist nicht das Monitoring"]
    mon = re.search(r'<section class="monitor".*?</section>', team_html, flags=re.S)
    mon = mon.group(0) if mon else ""
    for k in KRITERIEN:
        m = re.search(rf'<div class="kurve [a-z]+" data-kurve="{k}" data-runden="(\d+)">(.*?)</svg>', mon, flags=re.S)
        if not m or int(m.group(1)) != len(runden):
            probleme.append(f"Kurve {k} fehlt oder hat nicht alle Runden")
            continue
        punkte = re.findall(r'data-punkt="([^"]+)"', m.group(2))
        erwartet = [("leer" if not r["kriterien"][k]["messbar"] else f'{r["kriterien"][k]["wert"]:.1f}'.replace(".", ",")) for r in runden]
        if punkte != erwartet:
            probleme.append(f"Kurve {k}: {punkte} statt {erwartet}")
    melde("AK-14", not probleme, "Monitoring steht zuerst, je Kriterium eine Kurve mit allen Runden, Lücken bei „nicht messbar“" if not probleme else "; ".join(probleme))

    # AK-15: Zusammenfassung je Runde
    probleme = []
    for r, sek in zip(runden, sektionen):
        ids = {t["id"] for liste in r["raster"].values() for t in liste} | {h["id"] for h in r["hypothesen"]} \
            | {v["id"] for v in r["vorschlaege"]} | {x["vorschlag"] for x in r["rueckblick"]} | set(KRITERIEN)
        tl = r.get("tldr") or []
        if not 2 <= len(tl) <= 5:
            probleme.append(f"R{r['runde']}: {len(tl)} Sätze")
        for t in tl:
            if not t.get("grundlage") or any(g not in ids for g in t["grundlage"]) or not isinstance(t.get("vermutung"), bool):
                probleme.append(f"R{r['runde']}: Grundlage ungültig bei „{t['satz'][:30]}…“")
        if f'data-tldr="{len(tl)}"' not in sek or sek.find('class="tldr"') > sek.find('class="ziel"'):
            probleme.append(f"R{r['runde']}: Zusammenfassung nicht oben in der Runde")
    melde("AK-15", not probleme, "Jede Runde hat 2 bis 5 Sätze, jeder mit gültiger Grundlage, oben in der Runde" if not probleme else "; ".join(probleme))

    # AK-16: Blick von außen
    probleme, frueher, fruehere_ideen = [], set(), set()
    saetze = lambda t: len([x for x in re.split(r"(?<=[.!?])\s+(?=[A-ZÄÖÜ„])", t.strip()) if x])
    for r, sek in zip(runden, sektionen):
        ids = {t["id"] for liste in r["raster"].values() for t in liste} | {h["id"] for h in r["hypothesen"]} \
            | {v["id"] for v in r["vorschlaege"]} | {x["vorschlag"] for x in r["rueckblick"]} | set(KRITERIEN)
        frueher |= ids
        bv = r.get("blick_von_aussen") or []
        if len(bv) != 3:
            probleme.append(f"R{r['runde']}: {len(bv)} statt 3 Vorschläge")
        titel = {v["titel"].lower() for v in r["vorschlaege"]}
        for b in bv:
            if not all(b.get(k) for k in ("titel", "was", "warum", "grundlage")) or any(g not in frueher for g in b["grundlage"]):
                probleme.append(f"R{r['runde']}: Felder oder Grundlage ungültig bei „{b.get('titel', '')[:30]}“")
            if b.get("titel", "").lower() in titel:
                probleme.append(f"R{r['runde']}: wiederholt Vorschlag „{b['titel']}“")
            if b.get("titel", "").lower() in fruehere_ideen:
                probleme.append(f"R{r['runde']}: wiederholt eigene frühere Idee „{b['titel']}“")
            for feld in ("was", "warum"):
                if saetze(b.get(feld, "")) > 2:
                    probleme.append(f"R{r['runde']}: „{b.get('titel', '')[:30]}“, {feld} hat {saetze(b[feld])} statt höchstens 2 Sätze")
            for g in b.get("grundlage", []):
                m = re.match(r"[SPFWHV](\d+)-\d+$", g)
                if m and int(m.group(1)) != r["runde"] and not (g.startswith("V") and int(m.group(1)) == r["runde"] - 1) \
                        and f"Runde {m.group(1)}: " not in sek.split('class="blick"', 1)[1].split('class="ebenen"', 1)[0]:
                    probleme.append(f"R{r['runde']}: Grundlage {g} ohne Rundenangabe auf der Seite")
        fruehere_ideen |= {b.get("titel", "").lower() for b in bv}
        auf = r.get("blick_aufgegriffen")
        if r.get("ziel") and not (isinstance(auf, list) and all(t in {b["titel"] for b in bv} for t in auf)):
            probleme.append(f"R{r['runde']}: blick_aufgegriffen fehlt oder nennt einen unbekannten Titel")
        z, bl, eb = sek.find('class="ziel"'), sek.find(f'class="blick" data-blick="{len(bv)}"'), sek.find('class="ebenen"')
        if not (0 <= z < bl < eb):
            probleme.append(f"R{r['runde']}: Blick von außen nicht zwischen Ziel und Details")
    melde("AK-16", not probleme, "Jede Runde hat drei Vorschläge von außen mit gültiger Grundlage, vor den Details" if not probleme else "; ".join(probleme))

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
        if z.get("quelle") not in ("/puls-entscheiden", "Report") or not beleg.is_file():
            ok = False
            probleme.append(f"R{r['runde']}: Quelle oder Beleg fehlt")
        elif z["text"] not in beleg.read_text(encoding="utf-8"):
            ok = False
            probleme.append(f"R{r['runde']}: Ziel steht nicht wörtlich im Feedback")
        if z.get("text") == r["zielvorschlag"]["text"] and z.get("aus_zielvorschlag") != "übernommen":
            ok = False
            probleme.append(f"R{r['runde']}: Zielvorschlag stillschweigend übernommen")
        for v in r["vorschlaege"]:
            if z.get("quelle") == "Report" and v.get("entscheidung") is None:
                continue  # vereinfachter Ablauf: Entscheidung je Vorschlag freiwillig
            if v["entscheidung"] not in ENTSCHEIDUNGEN or not v.get("begruendung_team"):
                ok = False
                probleme.append(f"R{r['runde']} {v['id']}: Entscheidung ohne Team-Begründung")
            elif beleg.is_file() and v["begruendung_team"] not in beleg.read_text(encoding="utf-8"):
                ok = False
                probleme.append(f"R{r['runde']} {v['id']}: Begründung steht nicht wörtlich im Feedback")
    melde("AK-09", ok, "Ziel und Begründungen stehen wörtlich im Team-Feedback" if ok else "; ".join(probleme))

    return ausgabe()


def ausgabe():
    breite = max(len(t) for _, _, t in ergebnisse)
    for ak, ok, t in ergebnisse:
        print(f"{'grün' if ok else 'ROT '}  {ak}  {t}")
    print("\nVom Prüf-Agenten zu prüfen: AK-03 (Rest), AK-07 (Inhalt), AK-11, AK-15 und AK-16 (Inhalt) → pruefer-auswertung · AK-10, AK-13, AK-14 (Lesbarkeit) → pruefer-nutzung")
    rot = [ak for ak, ok, _ in ergebnisse if not ok]
    print(f"\n{len(ergebnisse) - len(rot)} von {len(ergebnisse)} Prüfungen grün." + (f" Rot: {', '.join(sorted(set(rot)))}" if rot else ""))
    return 1 if rot else 0


if __name__ == "__main__":
    sys.exit(main())
