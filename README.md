# AI-Puls

Ein Claude-Code-Projekt, das alle paar Wochen sichtbar macht, wo das eigene Team beim Thema AI steht. Entstanden als Lösung zum Abschluss-Workshop von Kohorte 4 des Kurses „AI-Augmented Product Management“ (überproduct academy). Wie es entstanden ist, steht in [docs/making-of.html](docs/making-of.html).

Der AI-Puls ist als Nebensache gedacht: Jemand im Team sammelt nebenbei ein paar Daten, lässt sie vor der Retro auswerten und spricht mit dem Team eine Viertelstunde über Hürden bei der AI-Nutzung. Was fehlt, fehlt. Das System hält nie an, nur wenn der Datenschutz verletzt wäre.

Es ist ein Beispiel, keine fertige Anwendung. Report und Teamseite sind Claude-Artefakte, weil das der einfachste Weg ist, es zu zeigen. Wer es als eigene Anwendung bauen will, kann das tun.

## Ausprobieren

1. Repo herunterladen und den Ordner in Claude Code in der Claude-App (Desktop) öffnen.
2. Irgendetwas schreiben, etwa „Hallo“. Claude führt dich von da an: richtet den Puls ein, öffnet die beiden Seiten und erklärt sie.
3. Mit „nächste Woche“ (sagen oder Knopf im Report) holst du die nächste Runde. Claude wertet sie aus, das dauert ein paar Minuten. Es gibt vier Runden.

Die App fragt unterwegs ein paarmal um Erlaubnis, etwa um ein Skript auszuführen oder eine Nachricht aus dem Report an Claude zu senden.

## Was im Repo liegt

- **Eine Demo:** Das erfundene Team „Lager“, Runde 1 ausgewertet. Die Daten der Runden 2 bis 4 liegen in `testdaten/`, Claude holt sie mit „nächste Woche“.
- **Unser Ergebnis nach vier Runden:** `beispiel/teamseite-nach-4-runden.html` im Browser öffnen. Deine Auswertung der Runden 2 bis 4 wird ähnlich, aber nicht gleich aussehen.
- **Der Code:** Skills, Agenten und Skripte, die auswerten, prüfen und die Seiten bauen.
- **Wie es gebaut wurde und warum so:** `docs/`, vor allem das Making-of.

## Voraussetzungen

- Claude Code in der Claude-App (Desktop). Nur dort lassen sich Artefakte veröffentlichen, und nur dort erreichen die Knöpfe des Reports die Sitzung.
- Python 3.9 oder neuer, ohne Zusatzpakete.
- Keine API-Kosten, kein Server.

## Für dein eigenes Team

Die Ordner `input/runde-*`, `runden/runde-*`, `testdaten/` und `beispiel/` löschen, in `fragen.md` die datierten Einträge löschen und `context/team.md` mit deinem Team füllen (Kürzel, Rollen, Gruppen mit mindestens zwei Personen). Die Daten einer Runde legst du nach `input/runde-NN/` und sagst in der Sitzung „auswerten“. Die Formate stehen in `vorlagen/`, die Bedienung in [docs/anleitung-teamleitung.md](docs/anleitung-teamleitung.md).

Für ein echtes Team: `input/`, `runden/` und `output/` nicht in ein öffentliches Repo committen.

## Die Seiten

Report und Teamseite haben dieselben fünf Tabs: **Überblick**, **Hürden**, **Metriken**, **Vorschläge**, **Entscheidungen**. Die Teamseite enthält keine Namen, Kürzel, Zitate oder Rollen mit nur einer Person und wird mit dem Team geteilt. Der Report hat zusätzlich die Belege und drei Knöpfe:

| Knopf | Was passiert |
|---|---|
| Nächste Woche | Nur in der Demo: Claude holt die Daten der nächsten Runde aus `testdaten/`, wertet sie aus, holt einen Blick von außen ein, prüft und aktualisiert beide Seiten. |
| Festhalten | Claude übernimmt wörtlich, was das Team sich vornimmt. Leer ist in Ordnung. Ohne Eintrag nimmt die Demo das Vorhaben des Beispielteams. |
| Fragen | Claude beantwortet die Frage aus den Runden, mit Grundlage, und protokolliert sie in `fragen.md`. |

## Aufbau

| Ort | Inhalt |
|---|---|
| `CLAUDE.md` | Demo-Führung, Auswertungsregeln und was bei jedem Knopf passiert |
| `context/` | Team und Kriterien |
| `vorlagen/` | Formate der Eingänge |
| `testdaten/` | Rohdaten des Teams „Lager“, Runden 1 bis 4, mit dem, was es sich jeweils vorgenommen hat, und `LIESMICH.md` |
| `beispiel/` | Unsere Auswertung aller vier Runden zum Vergleich |
| `input/runde-NN/` | Rohdaten einer Runde |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung), `auswertung.md` (lesbar) |
| `.claude/skills/` | `puls-einrichten`, `puls-runde`, `puls-frage`, dazu `puls-start` und `puls-entscheiden` aus der ersten Fassung |
| `.claude/agents/` | `teamentwickler` (Blick von außen), `pruefer-auswertung`, `pruefer-nutzung` |
| `scripts/` | `zaehlen.py` (Zahlen), `seiten_einfach.py` (Report und Teamseite), `pruefen.py` (19 Prüfungen), `ohne_belege.py` (was der Blick von außen sehen darf), `seiten.py` (Seiten der ersten Fassung) |
| `output/` | `report.html` und `teamseite.html` (die beiden Artefakte), `team-einfach.html` (Teamseite zum Öffnen im Browser), `team.html` und `teamleitung.html` (erste Fassung) |
| `docs/` | Making-of, Anforderungen, Entscheidungen, Spezifikation, Prüfberichte, Anwendungslauf, Anleitung |

## Von Hand

```bash
python3 scripts/zaehlen.py 01      # Zahlen einer Runde rechnen (Nummer einer vorhandenen Runde)
python3 scripts/seiten_einfach.py  # Report und Teamseite bauen
python3 scripts/pruefen.py         # Prüfungen
```
