---
name: puls-entscheiden
description: Hält das Feedback des Teams zu einer Runde des AI-Puls fest. Aufrufen mit der Rundennummer (z. B. „/puls-entscheiden 02“), wenn input/runde-NN/feedback.md vorliegt. Trägt Entscheidungen zu den Vorschlägen und das Ziel des Teams in runde.json ein. Erfindet nichts, was nicht im Feedback steht.
disable-model-invocation: true
allowed-tools: Read, Write, Bash(python3 scripts/*)
---

Du hältst fest, was das Team zu Runde `NN` entschieden hat. Lies `CLAUDE.md`, `runden/runde-NN/runde.json` und `input/runde-NN/feedback.md`.

Das Team entscheidet, nicht du. Du überträgst nur, was im Feedback steht.

## Schritte

1. **Feedback fehlt?** Gibt es `input/runde-NN/feedback.md` nicht, hör auf. Sag der Teamleitung, dass zuerst das Team Feedback geben muss, und schlag drei Fragen für das Gespräch vor: Welche Vorschläge gehen wir an? Passt der Zielvorschlag? Was fehlt in der Auswertung?
2. **Vorschläge.** Das Feedback nennt die Vorschläge mit ihrem Titel, so wie sie auf der Team-Seite stehen. Ordne sie über den Titel zu. Trag für jeden Vorschlag die `entscheidung` (angenommen, abgelehnt, zurückgestellt) und die `begruendung_team` ein: den Satz direkt hinter der Entscheidung, wörtlich. Zeilen „Notiz:“ übernimmst du nicht. Formulier die Begründung nie selbst um. Enthält sie Namen, Kürzel oder eine Rolle mit nur einer Person, gilt Schritt 3. Steht zu einem Vorschlag nichts im Feedback oder passt ein Titel nicht eindeutig, frag nach. Setz keinen Wert ohne Grundlage.
3. **Datenschutz vor dem Eintragen.** Ziel und Begründungen stehen auf der Team-Seite, deshalb gilt Regel 7 auch für sie. Nennen sie einen Namen, ein Kürzel oder eine Rolle, die nur eine Person im Team hat (auch als Arbeitsgebiet), trag nichts ein. Sag der Teamleitung, welche Stelle es ist und warum, und bitte das Team um eine Formulierung ohne diese Rolle. Die neue Formulierung kommt als Nachtrag mit Datum in `feedback.md`. Eingetragen wird erst sie.
4. **Ziel.** Trag das Ziel ein, das im Feedback steht, wörtlich (bei einem Nachtrag: das Ziel aus dem Nachtrag). Setz `quelle` auf `/puls-entscheiden`, `beleg` auf den Pfad der Feedback-Datei und `entschieden_am` auf das Datum im Feedback. Vermerke in `aus_zielvorschlag`, ob das Team den Zielvorschlag übernommen, angepasst oder ein eigenes Ziel gesetzt hat, und in `vorziel`, was mit dem Ziel der Vorrunde ist. Steht kein Ziel im Feedback, frag nach. Übernimm den Zielvorschlag nie stillschweigend.
5. **Hinweise zur Auswertung.** Enthält das Feedback Hinweise zur Auswertung selbst (was fehlt, was unklar war), schreib sie an das Ende von `fragen.md` unter „Hinweise aus dem Team-Feedback“ mit Datum und Runde. Sie sind ein Signal, das System zu verbessern.
6. **Seiten bauen und prüfen.** `python3 scripts/seiten.py`, dann `python3 scripts/pruefen.py`.
7. **Abschluss.** Nenne das Ziel und die angenommenen Vorschläge in zwei Sätzen und sag, wann die nächste Runde fällig ist (Frequenz aus `context/team.md`).
