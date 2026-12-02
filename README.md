# AI-Puls

Ein Claude-Code-Projekt, das alle zwei Wochen sichtbar macht, wo das eigene Team beim Thema AI steht. Entstanden als Lösung zum Abschluss-Workshop von Kohorte 4 des Kurses „AI-Augmented Product Management“ (überproduct academy). Wie man es als Teamleitung benutzt, steht in [docs/anleitung-teamleitung.md](docs/anleitung-teamleitung.md), wie es funktioniert, in [docs/so-funktioniert-es.md](docs/so-funktioniert-es.md), wie es entstanden ist, in [docs/making-of.html](docs/making-of.html).

Das Repo enthält ein **erfundenes Beispielteam** mit drei Runden. Öffne `output/team.html` im Browser, um das Ergebnis zu sehen.

## Was der AI-Puls tut

```
Erfassen ──► Auswerten ──► Vorschlagen ──► Feedback ──► Ziel festhalten
   ▲                                                          │
   └────────────────────── nächste Runde ◄────────────────────┘
```

- **Monitoring zuerst:** Ganz oben je Kriterium eine Trendkurve über alle Runden, darunter eine kurze Zusammenfassung der gewählten Runde.
- **Blick von außen:** Vor den Details drei Vorschläge, was das Team tun könnte, von einem eigenen Agenten, der als Teamentwickler von außen auf die Runde schaut. Er sieht nur, was auf der Team-Seite steht, und schreibt, bevor das Team entscheidet. Die Seite zeigt, welche Idee das Team aufgegriffen hat.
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
4. `/puls-start` ausführen. Es erzeugt Startumfrage, Interviewleitfaden und eine Nachricht an das Team, welche Quellen einfließen. Alles landet in `input/runde-01/vorbereitung/` und wird nicht ausgewertet.
5. Spätestens zu Beginn von Runde 2: einen AI-Kanal anlegen (`vorlagen/kanal.md`) und den Stimmungs-Check starten (`vorlagen/stimmungs-check.md`). In Runde 1 darf der Kanal fehlen, Austausch ist dann „nicht messbar“.

### Jede Runde

| Schritt | Wer | Was |
|---|---|---|
| 1 | Teamleitung | Eingänge nach `input/runde-NN/` legen. Formate stehen in `vorlagen/`. Runde 1: Startumfrage, Interviews, Nutzung. Danach: Retro-Slot, AI-Kanal, Stimmungs-Check, Nutzung. |
| 2 | Claude | `/puls-runde NN` wertet aus, schreibt die Zusammenfassung, macht Vorschläge und einen Zielvorschlag, holt den Blick von außen beim Agenten `teamentwickler` ein und legt `input/runde-NN/feedback.md` vorausgefüllt an. Hat der Kanal-Export keine Spalte `typ`, zeigt Claude zuerst eine Verschlagwortung zur Freigabe. Danach die Prüf-Agenten laufen lassen (siehe unten), bevor das Team die Seite sieht. |
| 3 | Team | Bespricht `output/team.html` in 15 bis 20 Minuten. Die Teamleitung ergänzt `input/runde-NN/feedback.md` (Format: `vorlagen/feedback.md`): Welche Vorschläge gehen wir an, mit Titel wie auf der Seite? Greifen wir eine Idee aus dem Blick von außen auf? Welches Ziel gilt, wörtlich? |
| 4 | Claude | `/puls-entscheiden NN` trägt Entscheidungen, Ziel und aufgegriffene Ideen ein und baut die Seiten. |
| 5 | Teamleitung | `python3 scripts/pruefen.py`, dann `output/team.html` mit dem Team teilen. |

Fragen zwischendurch: `/puls-frage`, zum Beispiel „Warum ist Klarheit gestiegen?“. Jede Frage landet in `fragen.md`. Was jemand nachfragen muss, war auf der Seite nicht klar genug. Claude Code läuft im Repo der Teamleitung, und dort liegen auch die Rohdaten. Fragen aus dem Team stellt deshalb die Teamleitung im Team-Modus von `/puls-frage`. In diesem Modus liest Claude die Runden nur über `scripts/ohne_belege.py`, also ohne Kürzel und Zitate. Eine Kopie des Repos für das Team gibt es nicht: Auch `runden/*/runde.json` enthält Kürzel und Zitate.

### Von Hand

```bash
python3 scripts/zaehlen.py 03   # Zahlen einer Runde rechnen
python3 scripts/seiten.py       # Seiten bauen
python3 scripts/pruefen.py      # Abnahmekriterien prüfen
```

## Prüfen

Zwei Ebenen, beide nach jeder Runde und jeder Änderung:

1. **Skript:** `python3 scripts/pruefen.py` prüft alles, was sich zählen lässt: Datenschutz, Quellen, Belege, Ziel vom Team, Monitoring, Zusammenfassung.
2. **Prüf-Agenten** in `.claude/agents/` prüfen, was ein Skript nicht kann. In Claude Code: „Lass den pruefer-auswertung und den pruefer-nutzung laufen.“
   - `pruefer-auswertung`: Deutung ohne Quelle, Ranking in Worten, Einflussbereich, Zusammenfassung.
   - `pruefer-nutzung`: Lesbarkeit der Seite als Bild, README aus Sicht einer neuen Teamleitung, Chat mit Testfragen.

Beide liefern ein Urteil je Kriterium und Befunde mit Fundstelle. Die Berichte aus dem Bau stehen in `docs/pruefberichte/`.

## Aufbau

| Ort | Inhalt |
|---|---|
| `CLAUDE.md` | Kontext-Regel und Auswertungsregeln für alle Skills |
| `context/` | Team und Kriterien |
| `vorlagen/` | Formate und Leitfäden für die Eingänge |
| `input/runde-NN/` | Rohdaten einer Runde |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung), `auswertung.md` (lesbar) |
| `.claude/skills/` | `puls-start`, `puls-runde`, `puls-entscheiden`, `puls-frage` |
| `.claude/agents/` | `teamentwickler` (Blick von außen), `pruefer-auswertung`, `pruefer-nutzung` |
| `scripts/` | `zaehlen.py`, `seiten.py`, `pruefen.py`, `ohne_belege.py` (Sicht der Team-Seite für den Blick von außen und den Team-Modus von `/puls-frage`) |
| `output/` | Die beiden Seiten |
| `docs/` | Anforderungen, Entscheidungen, Spezifikation, Prüfberichte, Making-of |

## Datenschutz

Die Team-Seite enthält keine Namen, keine Kürzel und keine wörtlichen Zitate. Rollen mit nur einer Person erscheinen nur in Gruppen. Die Nutzung erscheint nur für Gruppen, nie für Personen. Haben alle in einer Gruppe denselben Wert, wird er nicht ausgewiesen, weil sonst jeder Einzelwert bekannt wäre. Bei Themen stehen keine Gruppen, und ob jemand Skills nutzt, steht nur für das ganze Team. Rollen mit nur einer Person nennt das System nie, auch nicht im Ziel des Teams. Andere Kanäle, Direktnachrichten und E-Mails fließen nie ein. Für ein echtes Team: `input/`, `runden/` und `output/` nicht in ein öffentliches Repo committen.
