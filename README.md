# AI-Puls

Ein Claude-Code-Projekt, das alle zwei Wochen sichtbar macht, wo das eigene Team beim Thema AI steht. Entstanden als Lösung zum Abschluss-Workshop von Kohorte 4 des Kurses „AI-Augmented Product Management“ (überproduct academy). Wie es entstanden ist, steht in [docs/making-of.html](docs/making-of.html).

Das Repo enthält ein **erfundenes Beispielteam** mit drei Runden. Öffne `output/team.html` im Browser, um das Ergebnis zu sehen.

## Was der AI-Puls tut

```
Erfassen ──► Auswerten ──► Vorschlagen ──► Feedback ──► Ziel festhalten
   ▲                                                          │
   └────────────────────── nächste Runde ◄────────────────────┘
```

- **Zwei Ebenen:** Fortschritt (Nutzung, Austausch, was funktioniert, was gelöst ist) und Stimmung (Zuversicht, Klarheit, Sorgen, Probleme, Wünsche).
- **Zwei Seiten:** `output/team.html` für alle, ohne Namen und Zitate. `output/teamleitung.html` mit Belegen, nur für die Teamleitung.
- **Das Team entscheidet.** Das System schlägt vor, das Team setzt Ziel und Status.
- **Keine API-Kosten, kein Server.** Alles läuft in Claude Code und mit Python 3 ohne Zusatzpakete.

## Voraussetzungen

- [Claude Code](https://claude.com/claude-code)
- Python 3.9 oder neuer

## Für dein eigenes Team

### Einmalig

1. Repo klonen und in Claude Code öffnen.
2. `context/team.md` durch dein Team ersetzen: Kürzel, Rollen, Gruppen mit mindestens zwei Personen, Frequenz, AI-Kanal.
3. Die Beispieldaten entfernen: `input/runde-*`, `runden/runde-*`, `output/*`, Einträge in `fragen.md`.
4. `/puls-start` ausführen. Es erzeugt Startumfrage, Interviewleitfaden und eine Nachricht an das Team, welche Quellen einfließen.

### Jede Runde

| Schritt | Wer | Was |
|---|---|---|
| 1 | Teamleitung | Eingänge nach `input/runde-NN/` legen. Formate stehen in `vorlagen/`. Runde 1: Startumfrage, Interviews, Nutzung. Danach: Retro-Slot, AI-Kanal, Stimmungs-Check, Nutzung. |
| 2 | Claude | `/puls-runde NN` wertet aus und macht Vorschläge und einen Zielvorschlag. |
| 3 | Team | Bespricht die Seite in 15 bis 20 Minuten. Notizen nach `input/runde-NN/feedback.md`: Welche Vorschläge gehen wir an, welches Ziel gilt? |
| 4 | Claude | `/puls-entscheiden NN` trägt Entscheidungen und Ziel ein und baut die Seiten. |
| 5 | Teamleitung | `output/team.html` mit dem Team teilen. |

Fragen zwischendurch: `/puls-frage`, zum Beispiel „Warum ist Klarheit gestiegen?“. Jede Frage landet in `fragen.md`. Was jemand nachfragen muss, war auf der Seite nicht klar genug.

### Von Hand

```bash
python3 scripts/zaehlen.py 03   # Zahlen einer Runde rechnen
python3 scripts/seiten.py       # Seiten bauen
python3 scripts/pruefen.py      # Abnahmekriterien prüfen
```

## Aufbau

| Ort | Inhalt |
|---|---|
| `CLAUDE.md` | Kontext-Regel und Auswertungsregeln für alle Skills |
| `context/` | Team und Kriterien |
| `vorlagen/` | Formate und Leitfäden für die Eingänge |
| `input/runde-NN/` | Rohdaten einer Runde |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung), `auswertung.md` (lesbar) |
| `.claude/skills/` | `puls-start`, `puls-runde`, `puls-entscheiden`, `puls-frage` |
| `scripts/` | `zaehlen.py`, `seiten.py`, `pruefen.py` |
| `output/` | Die beiden Seiten |
| `docs/` | Anforderungen, Entscheidungen, Spezifikation, Making-of |

## Datenschutz

Die Team-Seite enthält keine Namen, keine Kürzel und keine wörtlichen Zitate. Rollen mit nur einer Person erscheinen nur in Gruppen. Die Nutzung erscheint nur für Gruppen, nie für Personen. Andere Kanäle, Direktnachrichten und E-Mails fließen nie ein. Für ein echtes Team: `input/`, `runden/` und `output/` nicht in ein öffentliches Repo committen.
