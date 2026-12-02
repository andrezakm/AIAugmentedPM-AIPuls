# Startumfrage AI-Puls · Team „Lager“

Einmalig zum Start der Bestandsaufnahme. Anonym gegenüber dem Team, die Scrum Masterin sieht Kürzel. Jede Frage hat eine Skala und ein Textfeld, damit auffällt, wenn Zahl und Worte nicht zusammenpassen.

Skala: 1 = trifft gar nicht zu · 5 = trifft voll zu

| Nr. | Frage | Skala | Text |
|---|---|---|---|
| F1 | Ich gehe zuversichtlich mit AI in meiner Arbeit um. | 1–5 | Was macht dich zuversichtlich, was nicht? |
| F2 | Ich weiß, was ich mit AI darf und wozu ich sie nutzen soll. | 1–5 | Wo bist du unsicher? |
| F3 | AI (der Chat-Assistent oder Claude Code) hilft mir heute schon bei meiner Arbeit im Sprint. | 1–5 | Wobei? Nenn ein, zwei Aufgaben, zum Beispiel Stories oder Akzeptanzkriterien schreiben, Code schreiben oder prüfen, Tests entwerfen, Fehler eingrenzen, Termine vor- oder nachbereiten. |
| F4 | — | — | Was wünschst du dir, damit der Chat-Assistent oder Claude Code dir in deiner Arbeit mehr hilft? |

F1 und F2 sind wörtlich aus der Vorlage übernommen, weil die Kriterien Zuversicht und Klarheit darauf rechnen. F3 und F4 nennen die Werkzeuge des Teams und typische Aufgaben im Sprint.

## Eingangsformat

Die Antworten legt die Scrum Masterin ab als `input/runde-01/startumfrage.csv` mit den Spalten:

`kuerzel,f1,f1_text,f2,f2_text,f3,f3_text,f4_text`

Kürzel wie in `context/team.md`: SM, PO, DEV1, DEV2, DEV3, QA.
