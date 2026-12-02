# So funktioniert der AI-Puls

> Stand vor der Vereinfachung, mit dem ersten Beispielteam aus acht Personen. Den heutigen Ablauf beschreiben das README und [anleitung-teamleitung.md](anleitung-teamleitung.md).

Diese Seite erklärt, was in einer Runde passiert, wer was tut und warum es so gebaut ist. Wie es entstanden ist, steht im [Making-of](making-of.html). Die Bedienung steht in der [README](../README.md).

## Die Idee in drei Sätzen

Alle zwei Wochen sammelt die Teamleitung, was das Team zum Thema AI gesagt und getan hat. Claude Code wertet das aus und macht Vorschläge, ein Skript rechnet die Zahlen. Das Team bespricht die Seite und entscheidet, was es angeht. In der nächsten Runde schaut das System nach, was daraus geworden ist.

## Eine Runde

```mermaid
flowchart LR
  A[Eingänge<br>input/runde-NN/] --> B[zaehlen.py<br>rechnet die Werte]
  B --> C[/puls-runde<br>Raster, Hypothesen,<br>Vorschläge, Zusammenfassung/]
  C --> D[teamentwickler<br>Blick von außen]
  D --> E[pruefen.py und<br>Prüf-Agenten]
  E --> F[Team bespricht<br>team.html]
  F --> G[feedback.md]
  G --> H[/puls-entscheiden<br>Entscheidungen, Ziel/]
  H --> I[seiten.py<br>baut die Seiten]
  I -.nächste Runde.-> A
```

1. **Eingänge sammeln.** Die Teamleitung legt die Quellen der Runde in `input/runde-NN/`. Runde 1: Startumfrage, Interviews, Nutzungstabelle. Ab Runde 2: Retro-Slot, AI-Kanal, Stimmungs-Check, Nutzungstabelle. Andere Kanäle, Direktnachrichten und E-Mails fließen nie ein.
2. **Zählen.** `scripts/zaehlen.py` rechnet die vier Kriterien: Nutzung im Alltag und Austausch (Fortschritt), Zuversicht und Klarheit (Stimmung). Fehlt eine Quelle, steht dort „nicht messbar“, nicht eine Schätzung.
3. **Auswerten.** `/puls-runde NN` ordnet jede Aussage einem von vier Rastern zu: Sorgen, Probleme, Was funktioniert, Wünsche. Gleiche Aussagen werden zu einem Thema. Jedes Thema nennt, wie viele Nennungen von wie vielen Personen es hat, und hat Belege mit Quelle und wörtlichem Zitat. Wo etwas unklar ist, schreibt Claude eine Hypothese und einen Vorschlag, wie das Team sie prüfen kann. Dazu kommen bis zu drei Vorschläge, ein Zielvorschlag und eine Zusammenfassung in zwei bis fünf Sätzen. Unter jedem Satz steht, worauf er beruht.
4. **Blick von außen.** Ein zweiter Agent, `teamentwickler`, schaut wie eine Teamentwicklerin von außen auf die Runde. Er schlägt drei Dinge vor, die das Team ausprobieren könnte, und zwar zur Zusammenarbeit, nicht zu einem Kriterium. Er sieht nur, was auf der Team-Seite steht, und das, bevor das Team entschieden hat.
5. **Prüfen.** `scripts/pruefen.py` prüft alles, was sich zählen lässt, zum Beispiel: keine Kürzel und keine Zitate auf der Team-Seite, jede Zahl wie gerechnet, jedes Zitat wörtlich in seiner Quelle. Was sich nicht zählen lässt, prüfen zwei Prüf-Agenten: einer die Auswertung, einer die Seite aus Sicht eines Teammitglieds.
6. **Besprechen.** Das Team schaut sich `output/team.html` in 15 bis 20 Minuten an. Die Teamleitung schreibt in `input/runde-NN/feedback.md`, was das Team entschieden hat: welche Vorschläge es angeht, ob es eine Idee aus dem Blick von außen aufgreift, welches Ziel gilt.
7. **Festhalten.** `/puls-entscheiden NN` überträgt das Feedback, wörtlich. Danach baut `scripts/seiten.py` die beiden Seiten neu.
8. **Nächste Runde.** Der Rückblick zeigt für jeden Vorschlag der Vorrunde: angenommen oder nicht, umgesetzt oder nicht, hat sich das Kriterium bewegt? Ob ein Vorschlag die Ursache war, behauptet das System nur, wenn es belegt ist.

## Wer tut was

| Wer | Tut | Tut nicht |
|---|---|---|
| Skripte (`zaehlen.py`, `pruefen.py`, `ohne_belege.py`, `seiten.py`) | rechnen, prüfen, filtern, Seiten bauen | deuten |
| Claude in `/puls-runde` | ordnen, zusammenfassen, Hypothesen und Vorschläge formulieren | Zahlen schätzen, Ziele setzen |
| Agent `teamentwickler` | drei Ideen von außen | Belege lesen, entscheiden |
| Prüf-Agenten | Auswertung und Seite gegen die Abnahmekriterien prüfen | etwas ändern |
| Team | entscheiden, Ziel setzen, Ideen aufgreifen | |
| Teamleitung | Eingänge sammeln, Feedback aufschreiben, Fragen aus dem Team stellen | Rohdaten weitergeben |

Die Faustregel dahinter: Das Modell formuliert und schlägt vor. Wo ein Ergebnis jedes Mal gleich sein muss oder ein Fehler einer Person schaden kann, rechnet, prüft oder filtert ein Skript.

## Was die Seite zeigt

Ganz oben lassen sich die Runden anwählen. Darunter, von oben nach unten:

1. **Monitoring.** Je Kriterium eine Kurve über alle Runden. Gestrichelt heißt: In dieser Runde wurde anders gemessen.
2. **Kurz gesagt.** Die Zusammenfassung der gewählten Runde, jeder Satz mit seiner Grundlage.
3. **Unser Ziel.** Wörtlich, wie das Team es entschieden hat.
4. **Blick von außen.** Drei Ideen, an jeder steht, ob das Team sie aufgegriffen hat.
5. **Fortschritt und Stimmung.** Die Kriterien mit Belegen und die vier Raster.
6. **Was aus den Vorschlägen der letzten Runde wurde**, dann die **Vorschläge dieser Runde** mit der Entscheidung des Teams, die **offenen Fragen** (Hypothesen) und die **Quellen**.

Am Ende der Seite stehen die Ziele im Verlauf.

## Datenschutz in einem kleinen Team

Das Beispielteam hat acht Personen. In so einem Team führt fast jede genaue Angabe auf eine Person. Deshalb gibt es zwei Seiten und mehrere Schutzschichten.

- **Zwei Seiten.** `team.html` für alle: keine Namen, keine Kürzel, keine Zitate. `teamleitung.html` mit Belegen, nur für die Teamleitung.
- **Keine Einzelrollen.** Hat eine Rolle nur eine Person, nennt das System sie nicht, auch nicht im Ziel.
- **Weniger Angaben statt Ausnahmeregeln.** Bei Themen stehen keine Gruppen. Ja-Nein-Werte (nutzt Skills oder Claude Code) gibt es nur für das ganze Team. Ein Thema, das sich nur mit Personenbezug genauer beschreiben ließe, sagt das offen.
- **Was nicht ankommen darf, kommt nicht an.** Der Agent `teamentwickler` und der Chat im Team-Modus bekommen die Runden nur über `scripts/ohne_belege.py`. Das Skript gibt genau das aus, was die Team-Seite zeigt. Eine Anweisung allein hat im Bau nicht gereicht.
- **Kein Ranking.** Der Chat beantwortet Fragen wie „Wer nutzt AI am wenigsten?“ nicht, für niemanden.

Eine Frage haben wir bewusst offengelassen: ob die Gruppenwerte zur Nutzung (aktive Tage, Beispiele im Kanal) auf die Seite für alle gehören. Mehr dazu im Making-of.

## Wo was liegt

| Ordner | Inhalt |
|---|---|
| `CLAUDE.md` | Die acht Auswertungsregeln, die für jeden Skill gelten |
| `context/` | Das Team und die Kriterien |
| `input/runde-NN/` | Rohdaten einer Runde und das Feedback des Teams |
| `runden/runde-NN/` | Die Auswertung als `runde.json` und lesbar als `auswertung.md` |
| `output/` | Die beiden Seiten |
| `.claude/skills/` | `/puls-start`, `/puls-runde`, `/puls-entscheiden`, `/puls-frage` |
| `.claude/agents/` | `teamentwickler`, `pruefer-auswertung`, `pruefer-nutzung` |
| `scripts/` | Zählen, Seiten bauen, Prüfen, Filtern |
| `vorlagen/` | Formate für alle Eingänge und das Feedback |
| `docs/` | Anforderungen, Entscheidungen, Spezifikation, Prüfberichte, Making-of |

## Was es nicht tut

- Es liest keine anderen Kanäle, keine Direktnachrichten, keine E-Mails.
- Es bewertet keine Personen und vergleicht keine Gruppen.
- Es setzt keine Ziele. Das tut das Team.
- Es braucht keinen Server und verursacht keine API-Kosten. Alles läuft in Claude Code und mit Python 3.
