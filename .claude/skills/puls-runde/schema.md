# Schema von runde.json

`runde.json` ist die einzige Quelle für die Seiten. `scripts/pruefen.py` prüft das Schema.

```json
{
  "runde": 2,
  "zeitraum": {"von": "2026-09-07", "bis": "2026-09-18"},
  "art": "Bestandsaufnahme | Regelrunde",

  "quellen":            "← unverändert aus zahlen.json",
  "kriterien": {
    "zuversicht": {
      "wert": 3.0, "messbar": true, "rechnung": "…",
      "belege": [{"quelle": "stimmung", "runde": 2, "text": "…"}],
      "veraenderung": {"vorher": 2.6, "nachher": 3.0, "richtung": "steigt | sinkt | gleich | erstmals gemessen | nicht messbar", "messung_geaendert": false}
    }
  },
  "ruecklauf":          "← aus zahlen.json, sonst null",
  "nutzung_nach_gruppe":"← aus zahlen.json",
  "kanal":              "← aus zahlen.json, sonst null",

  "stimmung": {
    "texte": {"positiv": 5, "negativ": 6, "neutral": 1},
    "hinweis": "Ein Satz: Passen Mittelwert und Texte zusammen?"
  },

  "raster": {
    "sorgen":       [{"id": "S2-1", "thema": "Neutrale Umschreibung", "nennungen": 3, "personen": 3,
                      "gruppen": {"Entwicklung": 2, "Weitere": 1},
                      "belege": [{"quelle": "retro-slot", "runde": 2, "person": "DEV1", "zitat": "…", "ereignis": "rollback"}]}],
    "probleme":     [],
    "funktioniert": [],
    "wuensche":     []
  },

  "geloest": [{"thema": "…", "aus": "P1-2", "beleg": {"quelle": "…", "runde": 3, "person": "PM1", "zitat": "…"}}],

  "hypothesen": [{"id": "H2-1", "beobachtung": "… (mit Zahl oder Beleg)", "hypothese": "…", "pruefung": "…"}],

  "rueckblick": [{"vorschlag": "V1-1", "titel": "…", "entscheidung_vorrunde": "angenommen",
                  "umgesetzt": true, "beleg": "…", "kriterium": "austausch",
                  "vorher": null, "nachher": 3.0, "bewegt": "ja | nein | nicht bewertbar",
                  "einordnung": "…"}],

  "vorschlaege": [{"id": "V2-1", "titel": "…", "beschreibung": "…", "kriterium": "nutzung",
                   "annahme": "…", "einflussbereich": "…",
                   "entscheidung": null, "begruendung_team": null}],

  "zielvorschlag": {"text": "…", "begruendung": "…"},

  "tldr": [{"satz": "…", "grundlage": ["F3-1", "zuversicht"], "vermutung": false}],

  "frage": "…",
  "vorhaben_rueckblick": {"vorhaben": "Text des Vorhabens der Vorrunde", "getan": "ja | teils | nein | unklar", "satz": "…", "beleg": "…"},

  "blick_von_aussen": [{"titel": "…", "was": "…", "warum": "…", "grundlage": ["F3-2", "V2-3"]}],
  "blick_aufgegriffen": null,

  "ziel": null
}
```

## Felder, die nur `/puls-entscheiden` setzt

```json
"vorschlaege[].entscheidung": "angenommen | abgelehnt | zurückgestellt",
"vorschlaege[].begruendung_team": "…",
"ziel": {
  "text": "…",
  "entschieden_am": "2026-09-21",
  "quelle": "/puls-entscheiden",
  "beleg": "input/runde-02/feedback.md",
  "aus_zielvorschlag": "übernommen | angepasst | eigenes",
  "vorziel": "erstes Ziel | beibehalten | ergänzt | erreicht | ersetzt"
}
```

## Regeln

- Kriterien: `nutzung`, `austausch`, `zuversicht`, `klarheit`. Ebene Fortschritt: `nutzung`, `austausch`. Ebene Stimmung: `zuversicht`, `klarheit`.
- `thema`, `titel`, `beschreibung`, `hypothese`, `einordnung`, `tldr` enthalten keine Namen, keine Kürzel und keine wörtlichen Zitate aus `input/`. Zitate stehen nur in `belege[].zitat`.
- `nennungen`: Zahl der verschiedenen Paare aus Person und `ereignis`. Belege ohne `ereignis` zählen je einzeln. Gleiches `ereignis` bei derselben Person heißt: dieselbe Sache, in mehreren Quellen gesagt.
- `personen`: Zahl der verschiedenen Kürzel.
- `gruppen`: Zahl der verschiedenen Personen je Gruppe nach `context/team.md`, nur für die Teamleitungs-Seite. Bleibt leer (`{}`), wenn weniger als drei Personen das Thema nennen oder eine Gruppe vollständig vertreten ist. `scripts/pruefen.py` rechnet das nach.
- Keine Einzelrollen, auch nicht als Arbeitsgebiet.
- `frage`: eine Frage fürs Gespräch, höchstens 20 Wörter, ohne Namen, Kürzel, Zitate, Einzelrollen.
- `vorhaben_rueckblick`: nur, wenn die Vorrunde ein `ziel` hat, sonst `null`. `satz` ohne Namen, Kürzel, Zitate. `beleg` nennt Quellen, keine Zitate.
- `tldr`: zwei bis drei Sätze (ältere Runden: bis fünf), jede ID in `grundlage` gibt es in dieser Runde (bei Rückblicken: die Vorschlags-ID der Vorrunde).
- `blick_von_aussen`: genau drei Einträge vom Agenten `teamentwickler`, unverändert übernommen. `was` und `warum` je höchstens zwei Sätze. `grundlage` darf IDs dieser und früherer Runden nennen. Keine Namen, Kürzel, Zitate, Einzelrollen.
- `blick_aufgegriffen`: `null`, bis `/puls-entscheiden` läuft. Dann die Liste der Titel aus `blick_von_aussen`, die das Team aufgreift (leer, wenn keine).
- IDs: `S`, `P`, `F`, `W` für die Raster, `H` für Hypothesen, `V` für Vorschläge, jeweils `Runde-laufende Nummer`.
