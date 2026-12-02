# AI-Puls

Ein System, das alle zwei Wochen sichtbar macht, wo das eigene Team beim Thema AI steht. Es erfasst, wertet aus, schlägt vor und hält nach dem Feedback des Teams das Ziel fest. Alle Ausgaben auf Deutsch mit korrekten Umlauten.

## Kontext-Regel

Bevor du einen Skill ausführst, lies:
- `context/team.md` — immer
- `context/kriterien.md` — immer
- die `runde.json` der Vorrunde — bei `/puls-runde`, `/puls-entscheiden` und `/puls-frage`

Ohne Kontext kein Output.

## Auswertungsregeln

Diese Regeln gelten für jeden Skill. Sie sind wichtiger als eine flüssige Auswertung.

1. **Nur Dokumentiertes.** Ausgewertet wird, was in `input/` steht: Aussagen, Verhalten, zählbare Muster. Kein Lesen zwischen den Zeilen.
2. **Hypothese statt Deutung.** Wo etwas unklar ist, formuliere eine Hypothese und einen Vorschlag, wie das Team sie prüfen kann. Fülle die Lücke nicht mit einer Annahme über Gefühle oder Motive.
3. **Zahlen rechnet das Skript.** Kriterienwerte kommen aus `scripts/zaehlen.py`, nie aus einer Schätzung. Fehlt eine Quelle, ist der Wert „nicht messbar“.
4. **Kein Ranking.** Personen und Gruppen werden nie nach Werten geordnet oder miteinander verglichen. Unterschiede nach Rollen werden beschrieben, nicht bewertet.
5. **Das Team entscheidet.** Das System schlägt Vorschläge und Ziele vor. Ziel und Status setzt nur `/puls-entscheiden` nach dem Feedback des Teams.
6. **Eigener Einflussbereich.** Vorschläge muss das Team selbst umsetzen können, ohne Erlaubnis von oben.
7. **Datenschutz.** Die Team-Seite enthält keine Namen, keine Kürzel und keine wörtlichen Zitate. Kanäle außer dem AI-Kanal, Direktnachrichten und E-Mails werden nie gelesen. Eine Gruppe schützt nur, wenn man aus ihr nicht auf Einzelne schließen kann. Deshalb gilt für alle Texte, die das System schreibt:
   - Rollen mit nur einer Person werden nie genannt, auch nicht als Arbeitsgebiet („Design“, wenn es nur eine Designerin gibt).
   - Das gilt auch für Ziel und Begründungen des Teams, denn sie stehen auf der Team-Seite. Nennt das Team eine solche Rolle, bittet `/puls-entscheiden` um eine andere Formulierung.
   - Haben alle Personen einer Gruppe denselben Wert (0 von 3, 3 von 3), wird er für diese Gruppe nicht ausgewiesen.
   - Bei Themen nennt die Team-Seite keine Gruppen. In einem kleinen Team führen Gruppe und Thema zusammen zu oft auf Einzelne (Code-Thema in einer Gruppe, in der nur eine Person Code schreibt). Die Teamleitungs-Seite zeigt die Personen je Gruppe.
   - Ja-Nein-Werte (etwa: nutzt Skills) stehen nur für das ganze Team, nicht je Gruppe. Zusammen mit dem Teamwert ließen sie sich auf Einzelne zurückrechnen, auch wenn einzelne Zellen unterdrückt sind.
   - Ist ein Thema nur von einer Person und ließe es sich mit genauerer Beschreibung zuordnen, sag das offen („betrifft eine Person, deshalb nicht genauer beschrieben“), statt es zu umschreiben.
   - Eine Hypothese oder Zusammenfassung stellt keine einzelne Gruppe heraus und vergleicht keine Gruppen. Zählt sie Beispiele, dann nach Art der Aufgabe, nicht nach Gruppe. Sie verknüpft keine Gruppe mit einer Quelle, aus der nur wenige Personen stammen (etwa die Interviews).
8. **Zählen ehrlich halten.** Mehrere Nennungen derselben Person zum selben Ereignis oder zum selben Anliegen in einer Runde sind eine Nennung (Feld `ereignis` im Beleg). Ein Zitat gehört nur dann in ein Raster, wenn es dort hineinpasst: Eine Frage ist kein Wunsch, eine Annahme („hätte geholfen“) ist keine Nutzung. Jedes Thema nennt, von wie vielen Personen es kommt. „Gelöst“ nur mit einem Beleg, dass das Thema nicht mehr besteht, und ohne Gegenbeleg in derselben Runde. Eine Verbesserung ist kein „gelöst“.

## Ablauf einer Runde

`/puls-runde NN` → Team-Feedback in `input/runde-NN/feedback.md` (legt `/puls-runde` vorausgefüllt an) → `/puls-entscheiden NN` → `python3 scripts/seiten.py` → `python3 scripts/pruefen.py`

Einmalig vorher: `/puls-start`. Fragen zwischendurch: `/puls-frage`.

## Dateien

| Ort | Inhalt |
|---|---|
| `context/` | Team, Kriterien. Ändert nur die Teamleitung. |
| `vorlagen/` | Startumfrage, Interviewleitfaden, Retro-Slot, Stimmungs-Check, Kanal, Nutzung, Feedback. |
| `input/runde-NN/` | Rohdaten einer Runde. Wird nie verändert, außer beim Verschlagworten des Kanal-Exports und in `feedback.md`, das die Teamleitung ergänzt (Korrekturen als datierter Nachtrag, das Original bleibt). Der Unterordner `vorbereitung/` (Fragebögen, Nachricht ans Team) wird nicht ausgewertet. |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung, einzige Quelle für die Seiten), `auswertung.md` (lesbar). |
| `output/` | `team.html` für alle, `teamleitung.html` nur für die Teamleitung. |
| `fragen.md` | Protokoll aller Fragen an `/puls-frage`. |
