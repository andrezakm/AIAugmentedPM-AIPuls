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
   - Haben alle Personen einer Gruppe denselben Wert (0 von 3, 3 von 3), wird er für diese Gruppe nicht ausgewiesen.
   - Stammen alle Nennungen eines Themas von einer Person, wird keine Gruppe dazu genannt.
8. **Zählen ehrlich halten.** Mehrere Nennungen derselben Person zu einem Ereignis sind ein Ereignis. Jedes Thema nennt, von wie vielen Personen es kommt. „Gelöst“ nur mit einem Beleg, dass das Thema nicht mehr besteht, und ohne Gegenbeleg in derselben Runde. Eine Verbesserung ist kein „gelöst“.

## Ablauf einer Runde

`/puls-runde NN` → Team-Feedback in `input/runde-NN/feedback.md` (legt `/puls-runde` vorausgefüllt an) → `/puls-entscheiden NN` → `python3 scripts/seiten.py` → `python3 scripts/pruefen.py`

Einmalig vorher: `/puls-start`. Fragen zwischendurch: `/puls-frage`.

## Dateien

| Ort | Inhalt |
|---|---|
| `context/` | Team, Kriterien. Ändert nur die Teamleitung. |
| `vorlagen/` | Startumfrage, Interviewleitfaden, Retro-Slot, Stimmungs-Check, Kanal, Nutzung, Feedback. |
| `input/runde-NN/` | Rohdaten einer Runde. Wird nie verändert, außer beim Verschlagworten des Kanal-Exports. Der Unterordner `vorbereitung/` (Fragebögen, Nachricht ans Team) wird nicht ausgewertet. |
| `runden/runde-NN/` | `zahlen.json` (Skript), `runde.json` (Auswertung, einzige Quelle für die Seiten), `auswertung.md` (lesbar). |
| `output/` | `team.html` für alle, `teamleitung.html` nur für die Teamleitung. |
| `fragen.md` | Protokoll aller Fragen an `/puls-frage`. |
