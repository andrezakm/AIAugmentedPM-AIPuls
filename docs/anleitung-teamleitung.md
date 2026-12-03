# AI-Puls: So geht's für die Teamleitung

Der AI-Puls ist eine Nebensache: Du sammelst nebenbei ein paar Daten, lässt sie vor der Retro auswerten und sprichst mit dem Team eine Viertelstunde über Hürden bei der AI-Nutzung. Die Vorbereitung dauert etwa eine halbe Stunde.

## Wie das System aussieht

| Teil | Was es ist | Wer es sieht |
|---|---|---|
| Report | Deine Seite in der Claude-App, mit Knöpfen und Belegen | nur du |
| Teamseite | Ein geteiltes Artefakt mit derselben Auswertung, ohne Kürzel, Zitate und Einzelrollen | das Team |
| Claude-Sitzung | Läuft neben dem Report, rechnet und schreibt, wenn du einen Knopf drückst | nur du |

Beide Seiten haben dieselben fünf Tabs: **Überblick** (was sich seit dem letzten Mal getan hat, eine Frage fürs Gespräch), **Hürden** (Sorgen, Probleme, was funktioniert), **Metriken** (Zuversicht, Klarheit, Nutzung, Austausch als Kurven), **Vorschläge** (zwei, drei Ideen, dazu ein Blick von außen) und **Entscheidungen** (was ihr euch vorgenommen habt und was daraus wurde).

Eine Runde hat vier Schritte: Daten sammeln, auswerten, Retro, festhalten. Auswerten und Festhalten laufen über die Claude-Sitzung, Sammeln und Retro nicht.

## Was du brauchst

- Die Claude-App (Desktop) mit einer Sitzung im Ordner des AI-Puls. Diese Sitzung muss offen sein, wenn du einen Knopf drückst.
- Den Link zu deinem Report. Du öffnest ihn in der App neben der Sitzung.
- Etwa 30 Minuten vor jeder Retro und 2 Minuten danach.

Eingerichtet wird das einmal: In der Sitzung `/puls-einrichten` aufrufen. Claude veröffentlicht dann Report und Teamseite als zwei Artefakte und merkt sich beide Links.

## Unter der Woche: Daten sammeln

Daten kommen rein oder eben nicht. Was fehlt, fehlt. Jede Quelle ist eine einfache Tabelle (CSV), mit Kürzeln statt Namen, zum Beispiel DEV1 oder QA.

| Datei | Woher | Spalten |
|---|---|---|
| `stimmung.csv` | Kurzer Stimmungs-Check, wann immer jemand mag | datum, kuerzel, wert (1–5), text |
| `kanal.csv` | Export aus dem AI-Kanal des Teams | datum, kuerzel, text |
| `nutzung.csv` | Nutzungstabelle für den Zeitraum | kuerzel, aktive_tage, chat, skills, claude_code |
| `retro-slot.md` | Notizen oder Transkript der letzten Mini-Retro, wenn es eine gab | frei, mit Handzeichen zur Klarheit |

In der ersten Runde gibt es noch keinen Kanal und keine Mini-Retro. Stattdessen beantwortet das Team eine kurze Startumfrage (`startumfrage.csv`), und du führst, wenn es geht, zwei kurze Interviews (`interview-01.md`, `interview-02.md`). Vorlagen für alle Dateien liegen in `vorlagen/`.

Du musst nichts einordnen oder nachbearbeiten.

## Vor der Retro: auswerten

Beispiel: Die Retro ist freitags um 10 Uhr, du bereitest donnerstags von 16:30 bis 17 Uhr vor.

1. Die Tabellen dieser Runde in den Ordner `input/runde-NN/` legen (NN ist die nächste Nummer).
2. In der Claude-Sitzung „auswerten“ sagen.
3. Etwa fünf Minuten warten. Claude zählt, ordnet ein, holt einen Blick von außen ein, prüft den Datenschutz und aktualisiert beide Seiten. In der Sitzung steht dann eine Antwort in drei Sätzen, mit den Annahmen, die Claude treffen musste.
4. Den Report lesen, am besten in der Reihenfolge der Tabs. Im Überblick steht die Frage fürs Gespräch; überleg dir, worüber ihr reden wollt.

## In der Retro und danach

**In der Retro:** Zeig die Teamseite und sprecht 15 Minuten über die Frage im Überblick, die größten Hürden und die Vorschläge. Die Vorschläge sind zum Besprechen da, nicht zum Abstimmen.

**Danach, in zwei Minuten:** Im Report unter **Entscheidungen** ins Feld „Nach dem Meeting“ schreiben, was das Team sich vornimmt, und **Festhalten** drücken. Claude übernimmt den Text wörtlich. Habt ihr nichts beschlossen, schreib nichts. Die nächste Auswertung schaut dann nach, ob sich zu eurem Vorhaben etwas getan hat.

## Jederzeit: eine Frage stellen

Im Überblick deines Reports steht ein Fragefeld, zum Beispiel für „Warum ist Austausch gleich geblieben?“. Frage eintippen, **Fragen** drücken, senden. Die Antwort kommt in der Claude-Sitzung, mit Runde und Grundlage zu jeder Aussage. Fragen, die Personen vergleichen, beantwortet Claude nicht.

## Wenn etwas fehlt

Das System hält nie an, weil etwas fehlt.

| Lage | Was passiert |
|---|---|
| Keine neuen Daten | Claude sagt in der Sitzung „keine neuen Daten“, der Report zeigt weiter den letzten Stand. |
| Nur ein Teil der Daten | Ausgewertet wird, was da ist. Ein Wert ohne Daten heißt „nicht gemessen“. |
| Retro ausgefallen | Klarheit wird diesmal nicht gemessen, der Rest läuft normal. |
| Nichts festgehalten | Die nächste Runde zeigt keinen Rückblick auf ein Vorhaben. |
| Unklare Daten | Claude entscheidet vorsichtig und nennt die Annahme in der Antwort. |

## Was du teilen darfst

- **Teamseite:** ja. Sie lässt auf niemanden schließen. Teile sie einmal über „Teilen“ mit dem Team; jede Auswertung aktualisiert sie, der Link bleibt gleich.
- **Report:** nein. Er enthält Kürzel und wörtliche Zitate und ist nur für dich.
- **Rohdaten:** bleiben im Ordner des AI-Puls, du gibst sie nicht weiter.
