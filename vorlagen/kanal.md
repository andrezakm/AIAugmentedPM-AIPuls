# AI-Kanal AI-Puls

Ein offener Kanal nur für AI im Team: Fragen, Beispiele, Experimente. Er ersetzt ein Tagebuch. Andere Kanäle, Direktnachrichten und E-Mails fließen nie ein.

## Eingangsformat

`input/runde-NN/kanal.csv` mit den Spalten `datum,kuerzel,typ,text`.

| Typ | Bedeutung |
|---|---|
| `beispiel` | Jemand teilt, wofür er oder sie AI genutzt hat |
| `antwort` | Jemand antwortet auf eine Frage oder ein Beispiel |
| `frage` | Eine inhaltliche Frage |
| `frage-erlaubnis` | Eine Frage, ob etwas erlaubt ist („Darf ich …?“) |
| `sonstiges` | Alles andere |

Ein Export aus Slack oder Teams enthält Namen. Ersetze sie vor dem Ablegen durch die Kürzel aus `context/team.md` (Suchen und Ersetzen reicht), auch Namen im Text. Fehlt die Spalte `typ` im Export, verschlagwortet Claude die Nachrichten beim Auswerten selbst und nennt die Annahmen in der Antwort.
