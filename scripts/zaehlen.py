#!/usr/bin/env python3
"""Rechnet die zählbaren Werte einer Runde aus den Eingängen.

Aufruf: python3 scripts/zaehlen.py NN
Schreibt runden/runde-NN/zahlen.json. Kein LLM, keine Schätzung: Was fehlt, ist „nicht messbar“.
Regeln: context/kriterien.md.
"""
import csv
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARBEITSTAGE = 10


def runden(x, stellen=1):
    q = Decimal(1).scaleb(-stellen)
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def team():
    """Liest Kürzel und Gruppe aus context/team.md (Tabelle „Personen“)."""
    text = (ROOT / "context" / "team.md").read_text(encoding="utf-8")
    abschnitt = text.split("## Personen", 1)[1].split("##", 1)[0]
    personen = {}
    for zeile in abschnitt.splitlines():
        teile = [t.strip() for t in zeile.strip().strip("|").split("|")]
        if len(teile) == 3 and teile[0] not in ("Kürzel", "") and not set(teile[0]) <= set("-"):
            personen[teile[0]] = {"rolle": teile[1], "gruppe": teile[2]}
    return personen


def lies_csv(pfad):
    with open(pfad, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def mittel(werte):
    return runden(sum(werte) / len(werte)) if werte else None


def nicht_messbar(grund):
    return {"wert": None, "messbar": False, "grund": grund, "belege": []}


def main(nn):
    nr = int(nn)
    nn = f"{nr:02d}"
    ein = ROOT / "input" / f"runde-{nn}"
    if not ein.is_dir():
        sys.exit(f"Kein Eingang: {ein}")
    personen = team()
    n_team = len(personen)
    gruppen = sorted({p["gruppe"] for p in personen.values()})
    quellen = []
    kriterien = {}
    extra = {}

    umfrage = ein / "startumfrage.csv"
    stimmung = ein / "stimmung.csv"
    retro = ein / "retro-slot.md"
    kanal = ein / "kanal.csv"
    nutzung = ein / "nutzung.csv"
    interviews = sorted(ein.glob("interview-*.md"))

    zeilen_umfrage = lies_csv(umfrage) if umfrage.exists() else []
    if zeilen_umfrage:
        quellen.append({"id": "startumfrage", "name": "Startumfrage", "umfang": f"{len(zeilen_umfrage)} von {n_team} Antworten"})
    for iv in interviews:
        quellen.append({"id": iv.stem, "name": f"Interview {iv.stem.split('-')[-1].lstrip('0')}", "umfang": "1 Gespräch"})

    # Zuversicht
    if stimmung.exists():
        z = lies_csv(stimmung)
        werte = [int(r["wert"]) for r in z]
        moeglich = n_team * ARBEITSTAGE
        quellen.append({"id": "stimmung", "name": "Stimmungs-Check", "umfang": f"{len(werte)} Antworten"})
        kriterien["zuversicht"] = {
            "wert": mittel(werte), "messbar": True,
            "rechnung": "Mittelwert Stimmungs-Check",
            "belege": [{"quelle": "stimmung", "text": f"Mittelwert {str(mittel(werte)).replace('.', ',')} aus {len(werte)} Antworten"}],
        }
        extra["ruecklauf"] = {"antworten": len(werte), "moeglich": moeglich, "anteil": runden(len(werte) / moeglich, 2),
                              "mit_text": sum(1 for r in z if r["text"].strip())}
    elif zeilen_umfrage:
        werte = [int(r["f1"]) for r in zeilen_umfrage]
        kriterien["zuversicht"] = {
            "wert": mittel(werte), "messbar": True,
            "rechnung": "Mittelwert Startumfrage F1",
            "belege": [{"quelle": "startumfrage", "text": f"Frage 1, Mittelwert {str(mittel(werte)).replace('.', ',')} aus {len(werte)} Antworten"}],
        }
    else:
        kriterien["zuversicht"] = nicht_messbar("Weder Stimmungs-Check noch Startumfrage in dieser Runde")

    # Klarheit
    erlaubnis = None
    if kanal.exists():
        k = lies_csv(kanal)
        erlaubnis = sum(1 for r in k if r["typ"] == "frage-erlaubnis")
    if retro.exists():
        text = retro.read_text(encoding="utf-8")
        m = re.search(r"Klarheit \(Handzeichen\):\s*([0-9,\s]+)", text)
        quellen.append({"id": "retro-slot", "name": "Retro-Slot", "umfang": "15 Minuten, Transkript"})
        if m:
            werte = [int(w) for w in re.findall(r"\d", m.group(1))]
            belege = [{"quelle": "retro-slot", "text": f"Handzeichen, Mittelwert {str(mittel(werte)).replace('.', ',')} aus {len(werte)} Stimmen"}]
            if erlaubnis is not None:
                belege.append({"quelle": "kanal", "text": f"{erlaubnis} Erlaubnis-Fragen im Kanal"})
            kriterien["klarheit"] = {"wert": mittel(werte), "messbar": True, "rechnung": "Mittelwert Handzeichen", "belege": belege}
        else:
            kriterien["klarheit"] = nicht_messbar("Retro-Slot ohne Handzeichen-Zeile")
    elif zeilen_umfrage:
        werte = [int(r["f2"]) for r in zeilen_umfrage]
        kriterien["klarheit"] = {"wert": mittel(werte), "messbar": True, "rechnung": "Mittelwert Startumfrage F2",
                                 "belege": [{"quelle": "startumfrage", "text": f"Frage 2, Mittelwert {str(mittel(werte)).replace('.', ',')} aus {len(werte)} Antworten"}]}
    else:
        kriterien["klarheit"] = nicht_messbar("Weder Retro-Slot noch Startumfrage in dieser Runde")

    # Nutzung im Alltag
    if nutzung.exists():
        n = lies_csv(nutzung)
        aktiv = sum(1 for r in n if int(r["aktive_tage"]) >= 5)
        tief = sum(1 for r in n if int(r["skills"]) or int(r["claude_code"]))
        wert = runden(1 + 2 * aktiv / n_team + 2 * tief / n_team)
        quellen.append({"id": "nutzung", "name": "Nutzungstabelle", "umfang": f"{len(n)} Personen, {ARBEITSTAGE} Arbeitstage"})
        kriterien["nutzung"] = {
            "wert": wert, "messbar": True, "rechnung": "1 + 2 × Anteil aktiv + 2 × Anteil Skills oder Claude Code",
            "belege": [{"quelle": "nutzung", "text": f"{aktiv} von {n_team} an mindestens 5 Tagen aktiv"},
                       {"quelle": "nutzung", "text": f"{tief} von {n_team} nutzen eigene Skills oder Claude Code"}],
        }
        nach = {}
        for g in gruppen:
            rs = [r for r in n if personen.get(r["kuerzel"], {}).get("gruppe") == g]
            nach[g] = {"personen": len(rs),
                       "aktive_tage_mittel": runden(sum(int(r["aktive_tage"]) for r in rs) / len(rs)) if rs else None,
                       "skills_oder_claude_code": sum(1 for r in rs if int(r["skills"]) or int(r["claude_code"]))}
        extra["nutzung_nach_gruppe"] = nach
    else:
        kriterien["nutzung"] = nicht_messbar("Keine Nutzungstabelle in dieser Runde")

    # Austausch
    if kanal.exists():
        k = lies_csv(kanal)
        bsp = sum(1 for r in k if r["typ"] == "beispiel")
        ant = sum(1 for r in k if r["typ"] == "antwort")
        pro_kopf = (bsp + ant) / n_team
        stufe = 1 if pro_kopf < 0.5 else 2 if pro_kopf <= 1 else 3 if pro_kopf <= 2 else 4 if pro_kopf <= 3 else 5
        quellen.append({"id": "kanal", "name": "AI-Kanal", "umfang": f"{len(k)} Beiträge"})
        kriterien["austausch"] = {
            "wert": float(stufe), "messbar": True, "rechnung": "Stufe nach Beispielen und Antworten pro Person",
            "belege": [{"quelle": "kanal", "text": f"{bsp} Beispiele und {ant} Antworten, {str(runden(pro_kopf)).replace('.', ',')} pro Person"}],
        }
        typen = ["beispiel", "antwort", "frage", "frage-erlaubnis", "sonstiges"]
        extra["kanal"] = {
            "beitraege": len(k), **{t: sum(1 for r in k if r["typ"] == t) for t in typen},
            "beispiele_nach_gruppe": {g: sum(1 for r in k if r["typ"] == "beispiel" and personen.get(r["kuerzel"], {}).get("gruppe") == g) for g in gruppen},
        }
    else:
        kriterien["austausch"] = nicht_messbar("Kein AI-Kanal in dieser Runde")

    if (ein / "feedback.md").exists():
        quellen.append({"id": "feedback", "name": "Feedback des Teams", "umfang": "Notizen aus der Sprint-Planung"})

    for name in kriterien:
        for b in kriterien[name]["belege"]:
            b["runde"] = nr

    aus = ROOT / "runden" / f"runde-{nn}"
    aus.mkdir(parents=True, exist_ok=True)
    daten = {"runde": nr, "team_groesse": n_team, "gruppen": {g: sum(1 for p in personen.values() if p["gruppe"] == g) for g in gruppen},
             "quellen": quellen, "kriterien": kriterien, **extra}
    (aus / "zahlen.json").write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"runden/runde-{nn}/zahlen.json: " + ", ".join(f"{k} {v['wert'] if v['messbar'] else 'nicht messbar'}" for k, v in kriterien.items()))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Aufruf: python3 scripts/zaehlen.py NN")
    main(sys.argv[1])
