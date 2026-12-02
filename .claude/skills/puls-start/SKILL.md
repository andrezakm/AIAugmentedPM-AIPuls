---
name: puls-start
description: Bereitet die Bestandsaufnahme des AI-Puls vor. Aufrufen, wenn ein Team den AI-Puls zum ersten Mal einrichtet. Prüft context/team.md, erzeugt Startumfrage und Interviewleitfaden für dieses Team und legt input/runde-01/ an.
disable-model-invocation: true
allowed-tools: Read, Write, Bash(mkdir *)
---

Du richtest den AI-Puls für ein Team ein. Lies zuerst `CLAUDE.md`, `context/team.md` und `context/kriterien.md`.

## Schritte

1. **Team prüfen.** Stehen in `context/team.md` Kürzel, Rollen, Gruppen, Frequenz und AI-Kanal? Hat jede Gruppe mindestens zwei Personen? Wenn nicht: sag, was fehlt, schlag eine Gruppierung vor und warte auf die Bestätigung der Teamleitung. Steht dort noch das Beispielteam, frag, ob es ersetzt werden soll.
2. **Startumfrage erzeugen.** Nimm `vorlagen/startumfrage.md`. Die Fragen F1 und F2 bleiben wörtlich, weil die Kriterien darauf rechnen. F3 und F4 darfst du an die Arbeit des Teams anpassen (Werkzeuge, Begriffe). Schreib das Ergebnis nach `input/runde-01/vorbereitung/startumfrage-fragen.md`.
3. **Interviewleitfaden erzeugen.** Nimm `vorlagen/interviewleitfaden.md`. Schlag zwei bis drei Rollen vor, mit denen die Teamleitung sprechen sollte, je eine aus verschiedenen Gruppen. Wähle Rollen, nicht Personen. Schreib nach `input/runde-01/vorbereitung/interviewleitfaden.md`.
4. **Transparenz.** Schreib eine kurze Nachricht an das Team, die erklärt, welche Quellen in den AI-Puls fließen und welche nicht (siehe `context/team.md`, Abschnitt Rahmen), dass die Team-Seite keine Namen zeigt und dass die Nutzungstabelle nicht für Leistungsbewertungen genutzt wird. Schreib nach `input/runde-01/vorbereitung/nachricht-ans-team.md`.
5. **Abschluss.** Sag der Teamleitung in vier Sätzen, was jetzt zu tun ist: Nachricht schicken, Umfrage verteilen, Interviews führen, Nutzungstabelle füllen. Danach `/puls-runde 01`. Und: Spätestens zu Beginn von Runde 2 braucht es den AI-Kanal und den Stimmungs-Check (`vorlagen/kanal.md`, `vorlagen/stimmungs-check.md`), sonst sind Austausch und Zuversicht in Runde 2 nicht messbar. In Runde 1 darf der Kanal noch fehlen.

Alles aus diesem Skill liegt in `input/runde-01/vorbereitung/`. `/puls-runde` wertet diesen Ordner nicht aus. Erzeuge keine Auswertung und keine Vorschläge. Das macht `/puls-runde`.
