# AI-Puls

Ein Claude-Code-Projekt, das alle paar Wochen sichtbar macht, wo das eigene Team beim Thema AI steht. Entstanden als Lösung zum Abschluss-Workshop von Kohorte 4 des Kurses „AI-Augmented Product Management“ (überproduct academy). Wie es entstanden ist, steht in [docs/making-of.html](docs/making-of.html).

Der AI-Puls ist als Nebensache gedacht: Jemand im Team sammelt nebenbei ein paar Daten, drückt vor der Retro auf „Auswerten“ und spricht mit dem Team eine Viertelstunde über Hürden bei der AI-Nutzung. Was fehlt, fehlt. Das System hält nie an, nur wenn der Datenschutz verletzt wäre.

Es ist ein Beispiel, keine fertige Anwendung. Report und Teamseite sind Claude-Artefakte, weil das der einfachste Weg ist, es zu zeigen. Wer es als eigene Anwendung bauen will, kann das tun.

## Was im Repo liegt

- **Ein Ergebnis:** Das erfundene Team „Lager“ mit vier ausgewerteten Runden. Öffne `output/team-einfach.html` im Browser, um die Teamseite zu sehen.
- **Testdaten zum Nachspielen:** `testdaten/` enthält den Steckbrief des Teams und die Rohdaten der Runden 1 bis 4, so wie eine Teamleitung sie bekäme.
- **Der Code:** Skills, Agenten und Skripte, die auswerten, prüfen und die Seiten bauen.

## Voraussetzungen

- Claude Code in der Claude-App (Desktop). Nur dort lassen sich Artefakte veröffentlichen, und nur dort erreichen die Knöpfe des Reports die Sitzung.
- Python 3.9 oder neuer, ohne Zusatzpakete.
- Keine API-Kosten, kein Server.

## Selbst durchspielen

1. Repo herunterladen und den Ordner in Claude Code öffnen.
2. Neu anfangen: `input/runde-*`, `runden/runde-*` und die Einträge in `fragen.md` löschen. `context/team.md` beschreibt schon das Team „Lager“.
3. In der Sitzung `puls-einrichten` aufrufen. Claude veröffentlicht den Report (deine Seite mit Knöpfen) und die Teamseite als zwei Artefakte.
4. Report neben der Sitzung öffnen, die Dateien aus `testdaten/runde-01/` hinzufügen und **Auswerten** drücken. Nach etwa fünf Minuten ist der Report aktualisiert.
5. Optional: unter **Entscheidungen** eintragen, was das Team sich vornimmt, und **Festhalten** drücken. Oder im Überblick eine Frage stellen.
6. Runden 2 bis 4 genauso.

Wer nicht neu anfangen will, überspringt Schritt 2 und schaut sich nach Schritt 3 die vier vorhandenen Runden an.

## Für dein eigenes Team

Wie für das Durchspielen, aber mit deinem Team in `context/team.md` (Kürzel, Rollen, Gruppen mit mindestens zwei Personen) und deinen eigenen Daten. Die Formate stehen in `vorlagen/`. Wie die Teamleitung den Puls bedient, steht in [docs/anleitung-teamleitung.md](docs/anleitung-teamleitung.md).

Für ein echtes Team: `input/`, `runden/` und `output/` nicht in ein öffentliches Repo committen.

## Die Seiten

Report und Teamseite haben dieselben fünf Tabs: **Überblick**, **Hürden**, **Metriken**, **Vorschläge**, **Entscheidungen**. Die Teamseite enthält keine Namen, Kürzel, Zitate oder Rollen mit nur einer Person und wird mit dem Team geteilt. Der Report hat zusätzlich die Belege und drei Knöpfe:

| Knopf | Was passiert |
|---|---|
| Auswerten | Claude liest die hochgeladenen Dateien, wertet die neue Runde aus, holt einen Blick von außen ein, prüft und aktualisiert beide Seiten. |
| Festhalten | Claude übernimmt wörtlich, was das Team sich vornimmt. Leer ist in Ordnung. |
| Fragen | Claude beantwortet die Frage aus den Runden, mit Grundlage, und protokolliert sie in `fragen.md`. |

## Aufbau

| Ort | Inhalt |
|---|---|
| `CLAUDE.md` | Auswertungsregeln und was bei jedem Knopf passiert |
| `context/` | Team und Kriterien |
| `vorlagen/` | Formate der Eingänge |
| `testdaten/` | Rohdaten des Teams „Lager“, Runden 1 bis 4 |
| `input/runde-NN/` | Rohdaten einer Runde |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung), `auswertung.md` (lesbar) |
| `.claude/skills/` | `puls-einrichten`, `puls-runde`, `puls-frage`, dazu `puls-start` und `puls-entscheiden` aus der ersten Fassung |
| `.claude/agents/` | `teamentwickler` (Blick von außen), `pruefer-auswertung`, `pruefer-nutzung` |
| `scripts/` | `zaehlen.py` (Zahlen), `seiten_einfach.py` (Report und Teamseite), `pruefen.py` (19 Prüfungen), `ohne_belege.py` (was der Blick von außen sehen darf), `seiten.py` (Seiten der ersten Fassung) |
| `output/` | Die Seiten |
| `docs/` | Making-of, Anforderungen, Entscheidungen, Spezifikation, Prüfberichte, Anwendungslauf, Anleitung |

## Von Hand

```bash
python3 scripts/zaehlen.py 04      # Zahlen einer Runde rechnen
python3 scripts/seiten_einfach.py  # Report und Teamseite bauen
python3 scripts/pruefen.py         # Prüfungen
```
