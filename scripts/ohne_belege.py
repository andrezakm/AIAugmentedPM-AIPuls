#!/usr/bin/env python3
"""Gibt die Runden bis NN so aus, wie die Team-Seite sie zeigt: ohne Belege, Kürzel und Zitate.

Aufruf: python3 scripts/ohne_belege.py NN
Für den Agenten teamentwickler. Er bekommt die Runden nur über dieses Skript, nie als Datei.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def ohne_belege(r):
    r = json.loads(json.dumps(r))
    for liste in r["raster"].values():
        for t in liste:
            t.pop("belege", None)
    for g in r["geloest"]:
        g.pop("beleg", None)
    r.pop("blick_von_aussen", None)
    return r


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        raise SystemExit("Aufruf: python3 scripts/ohne_belege.py NN")
    bis = int(sys.argv[1])
    runden = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "runden").glob("runde-*/runde.json"))]
    runden = [ohne_belege(r) for r in runden if r["runde"] <= bis]
    if not runden or runden[-1]["runde"] != bis:
        raise SystemExit(f"Runde {bis} gibt es nicht.")
    print(json.dumps(runden, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
