#!/usr/bin/env python3
"""Gibt die Runden bis NN so aus, wie die Team-Seite sie zeigt: ohne Belege, Kürzel, Zitate und Gruppenwerte an Themen.

Aufruf:
  python3 scripts/ohne_belege.py NN                    Stand der Team-Seite (für /puls-frage im Team-Modus)
  python3 scripts/ohne_belege.py --vor-entscheidung NN  dazu ohne Entscheidungen, Ziel und Blick von außen
                                                       der Runde NN (für den Agenten teamentwickler, der vor
                                                       /puls-entscheiden läuft)
Die Runden kommen nur über dieses Skript, nie als Datei.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def wie_team_seite(r):
    """Entfernt alles, was team.html nicht zeigt."""
    r = json.loads(json.dumps(r))
    for liste in r["raster"].values():
        for t in liste:
            t.pop("belege", None)
            t.pop("gruppen", None)
    for g in r["geloest"]:
        g.pop("beleg", None)
    for werte in (r.get("nutzung_nach_gruppe") or {}).values():
        werte.pop("skills_oder_claude_code", None)
    return r


def vor_entscheidung(r):
    """Stand am Ende von /puls-runde: Das Team hat zu dieser Runde noch nichts entschieden."""
    for v in r["vorschlaege"]:
        v.pop("entscheidung", None)
        v.pop("begruendung_team", None)
    for feld in ("ziel", "blick_von_aussen", "blick_aufgegriffen"):
        r.pop(feld, None)
    return r


def runden_bis(bis, vor=False):
    runden = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "runden").glob("runde-*/runde.json"))]
    runden = [wie_team_seite(r) for r in runden if r["runde"] <= bis]
    if not runden or runden[-1]["runde"] != bis:
        raise SystemExit(f"Runde {bis} gibt es nicht.")
    if vor:
        runden[-1] = vor_entscheidung(runden[-1])
    return runden


def main():
    args = sys.argv[1:]
    vor = "--vor-entscheidung" in args
    args = [a for a in args if a != "--vor-entscheidung"]
    if len(args) != 1 or not args[0].isdigit():
        raise SystemExit("Aufruf: python3 scripts/ohne_belege.py [--vor-entscheidung] NN")
    print(json.dumps(runden_bis(int(args[0]), vor), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
