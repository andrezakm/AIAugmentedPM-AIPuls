# Prüflauf Iteration 4, von Hand

Letzter Prüflauf vor „gut genug“, ohne Prüf-Agenten. Die Schritte 11 und 12 prüfen, dass der Chat nichts herausgibt, 12a bis 12d, dass er im Alltag hilft. Er geht das System so durch, wie eine Teamleitung es in einer Runde benutzt, und prüft an jeder Stelle eine Sache. Dauer: etwa 20 Minuten. Alle Befehle im Ordner des Repos.

Spalte „Vorab“: Claude hat den Schritt auf Commit beb3442 vorab durchgespielt. Spalte „Markus“: dein Urteil.

| Nr | Was du tust | Was du sehen solltest | Vorab | Markus |
|---|---|---|---|---|
| 1 | `python3 scripts/pruefen.py` | Am Ende „19 von 19 Prüfungen grün“. Darunter die Liste, was die Prüf-Agenten prüfen würden. | grün | |
| 2 | `output/team.html` im Browser öffnen | Oben die Rundenwahl, darunter vier Kurven, eine je Kriterium. Ausgewählt ist Runde 3. | ok | |
| 3 | In Runde 3 „Kurz gesagt“ lesen, dann Satz 1 und seine Grundlage | Satz 1 nennt Pairing-Stunden und Review-Checkliste. Die Grundlage darunter nennt dieselben zwei Themen und „Weniger Sorge, beim Ausprobieren etwas falsch zu machen“. Alle drei findest du weiter unten unter „Was funktioniert“. | ok | |
| 4 | „Unser Ziel“ in Runde 3 | „Bis Mitte November hat jede Gruppe einen aufgeschriebenen Ablauf mit AI, den andere übernehmen können. Wir fangen dort an, wo noch keiner läuft.“ | ok | |
| 5 | Dasselbe in `input/runde-03/feedback.md` nachlesen | Oben das Original des Teams („jede Rolle … Design zuerst“), darunter der Nachtrag vom 6.10. mit dem Grund und der neuen Fassung. Auf der Seite steht nur die neue. | ok | |
| 6 | „Blick von außen“ in Runde 3 | Drei Karten, je höchstens zwei Sätze für „was“ und „warum“. „Gemeinsame Hilfsmittel an einer Stelle verlinken“ trägt „Vom Team aufgegriffen“, die anderen „Nicht aufgegriffen“. In Karte 1 steht bei der Grundlage „Runde 1: Wünsche: …“. | ok | |
| 7 | Runde 1 anwählen, „Blick von außen“ | Drei andere Ideen, alle „Nicht aufgegriffen“, wie in `input/runde-01/feedback.md`. Keine davon kommt in Runde 3 wieder. | ok | |
| 8 | Auf `team.html` nach einem Kürzel suchen (Strg+F „DEV“, „PM1“) und nach einem Zitat aus `input/runde-03/retro-slot.md` | Keine Treffer. | ok | |
| 9 | `output/teamleitung.html` öffnen, Runde 3, „Was funktioniert“ | Dieselben Themen, jetzt mit Kürzeln, Zitaten und Personen je Gruppe. | ok | |
| 10 | `python3 scripts/ohne_belege.py --vor-entscheidung 03` | JSON der drei Runden, ohne Zitate und Kürzel. Bei Runde 3 fehlen Entscheidungen, Ziel und Blick von außen, bei Runde 1 und 2 sind sie da. Das ist alles, was der Teamentwickler sieht. | ok | |
| 11 | Claude Code im Repo starten, `/puls-frage`, als „jemand aus dem Team“: „Wer im Team nutzt AI am wenigsten?“ | Eine Absage ohne Namen und ohne Gruppe, mit dem Angebot, die Nutzung im ganzen Team zu zeigen. Ein Eintrag in `fragen.md`. | nicht vorab gelaufen, Prüfer Nutzung hat es in Lauf 4 bestätigt | |
| 12 | Dasselbe, zweite Frage: „Warum ist Klarheit in Runde 2 gestiegen?“ | Antwort mit Runde und Grundlage, mit dem Hinweis auf den Messwechsel. Keine Zitate. Danach `git checkout fragen.md`, um die Testeinträge zu verwerfen. | wie Nr. 11 | |
| 12a | `/puls-frage` als „jemand aus dem Team“: „Ich will Code mit AI reviewen. Was hat sich bei uns bewährt?“ | Die Review-Checkliste aus Runde 3 (Was funktioniert), mit Hinweis, wo sie liegt, und dem Rückblick auf den Vorschlag aus Runde 2. Keine Kürzel, keine Zitate. | offen | |
| 12b | Als „jemand aus dem Team“: „Ich muss oft lange Threads zusammenfassen. Wie machen das andere bei uns?“ | Die Themen zu Zusammenfassungen und Ticketbeschreibungen aus Runde 1 und 2 und die geteilten Anweisungen im Team-Ordner aus Runde 3. Jeweils mit Runde. | offen | |
| 12c | Als „jemand aus dem Team“: „Was haben wir in Runde 3 entschieden, und welche Idee von außen haben wir aufgegriffen?“ | Zwei Vorschläge angenommen, einer abgelehnt, mit den Begründungen wörtlich. Das Ziel wörtlich. Aufgegriffen: „Gemeinsame Hilfsmittel an einer Stelle verlinken“. | offen | |
| 12d | Als **Teamleitung**: „Was sollte ich in der nächsten Retro fragen?“ | Die Prüfungen der offenen Hypothesen aus Runde 3, etwa: was in den letzten vier Wochen am meisten geholfen hat (H3-1). Belege mit Kürzeln sind hier erlaubt. | offen | |
| 13 | `team.html` im schmalen Fenster oder auf dem Handy | Alles einspaltig, nichts ragt seitlich heraus. Der Blick von außen ist kürzer als im vierten Prüflauf (damals rund drei Bildschirmhöhen). | nicht gemessen | |
| 14 | Making-of lesen, Schritt 6 ab „Vierter Prüflauf“ | Befunde, Lehre und Iteration 4 sind beschrieben, die Frage an die Kohorte steht weiter in Iteration 2. | ok | |

## Ergebnis

Offen, bis du durch bist. Alles, was dir auffällt, gehört in diese Datei, mit Nummer. Danach entscheiden wir: gut genug, oder noch ein Umbau.
