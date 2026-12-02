# 03 · Spezifikation und Abnahmekriterien

Grundlage: `01-anforderungen.md` und `02-entscheidungen.md`. Gebaut wird im Stil der Kurs-Repos (Woche 5): `CLAUDE.md` mit Kontext-Regel, Skills unter `.claude/skills/`, `context/`, `input/`, Ergebnisse als HTML.

## 1 · Was das System ist

Ein Ordner, in dem die Teamleitung Claude Code startet. Alle zwei Wochen läuft eine Runde. Eine Runde liest, was neu in `input/` liegt, wertet es aus, schlägt vor und hält nach dem Feedback des Teams das Ziel fest. Daraus entstehen zwei Seiten: eine für das Team, eine für die Teamleitung.

```
Erfassen ──► Auswerten ──► Vorschlagen ──► Feedback ──► Ziel festhalten
   ▲                                                          │
   └────────────────────── nächste Runde ◄────────────────────┘
```

## 2 · Bausteine

| Baustein | Aufgabe |
|---|---|
| `CLAUDE.md` | Kontext-Regel und die Auswertungsregeln (nur Dokumentiertes, Hypothesen statt Deutung, kein Ranking, Datenschutz). Gilt für jeden Skill. |
| `context/team.md` | Wer im Team ist (Rollen, Kürzel), Frequenz, Rahmen. |
| `context/kriterien.md` | Die vier Kriterien und die vier Raster, mit Messvorschrift. |
| `input/runde-NN/` | Rohdaten einer Runde: Umfrage, Interviews, Retro-Slot, Kanal, Stimmungs-Check, Nutzung. |
| `runden/runde-NN/runde.json` | Ergebnis der Auswertung: Themen, Kriterienwerte mit Belegen, Vorschläge, Ziel. Einzige Quelle für die Seiten. |
| `runden/runde-NN/auswertung.md` | Dieselbe Auswertung lesbar, mit Belegen. |
| `/puls-start` | Bestandsaufnahme vorbereiten: Startumfrage und Interviewleitfaden aus den Vorlagen erzeugen. |
| `/puls-runde` | Eine Runde auswerten und Vorschläge machen. |
| `/puls-entscheiden` | Feedback des Teams aufnehmen, Ziel festhalten oder anpassen, Vorschläge als angegangen oder nicht markieren. |
| `/puls-frage` | Fragen zum Puls beantworten (der Chat). Jede Frage wird in `fragen.md` protokolliert. |
| `scripts/seiten.py` | Baut aus allen `runde.json` die beiden HTML-Seiten. Deterministisch, ohne LLM. |
| `output/team.html` | Aggregierte Seite für alle: ohne Namen, ohne Einzelzitate. |
| `output/teamleitung.html` | Detailseite mit Einzelaussagen und Quellen. Nicht teilen. |

Warum `runde.json` dazwischen: Die Auswertung macht das Modell, das Rendern ein Skript. So sieht die Seite jede Runde gleich aus, und man kann prüfen, ob die Seite nur zeigt, was in der Auswertung steht.

## 3 · Kriterien und Raster

**Vier Raster** für Aussagen: Sorgen · Probleme · Was funktioniert · Wünsche.

**Vier Kriterien**, je 1 bis 5, jede Runde gleich gemessen und nur aus Zählbarem:

| Kriterium | Gemessen aus |
|---|---|
| Zuversicht | Stimmungs-Check (Likert) und Verhältnis positiver zu negativen Äußerungen |
| Nutzung im Alltag | Nutzungstabelle: aktive Tage und Tiefe (Chat, eigene Skills, Claude Code) |
| Austausch | Anzahl geteilter Beispiele und Antworten auf Fragen in Kanal und Retro-Slot |
| Klarheit | Likert-Frage „Ich weiß, was ich darf und wozu“ und Anzahl offener Erlaubnis-Fragen |

Jeder Wert nennt seine Belege. Fehlt eine Quelle, wird der Wert als „nicht messbar“ ausgewiesen, nicht geschätzt.

## 4 · Das Beispiel

Ein erfundenes Team mit acht Personen: Teamlead, zwei PMs, eine Designerin, drei Entwickler, ein Werkstudent. Drei Runden im Abstand von zwei Wochen:

- **Runde 1 (Bestandsaufnahme):** Startumfrage, zwei Interviews, Nutzung.
- **Runde 2 und 3:** Retro-Slot, Kanal, Stimmungs-Check, Nutzung.

Rollen mit nur einer Person erscheinen auf der Team-Seite nicht einzeln. Sie werden zu Gruppen zusammengefasst: Entwicklung (3), Produkt (2), Weitere (3).

## 5 · Abnahmekriterien

**S** = prüft ein Skript (`scripts/pruefen.py`) · **G** = prüft ein Gutachter: Mensch oder Prüf-Agent (`.claude/agents/`).

| ID | Kriterium | Prüfung |
|---|---|---|
| AK-01 | Die Team-Seite zeigt Fortschritt und Stimmung als zwei getrennte Bereiche. | S |
| AK-02 | Die Team-Seite enthält keinen Namen und kein Kürzel aus `context/team.md` und kein wörtliches Zitat aus `input/`. Ausgenommen ist `feedback.md`: Ziel und Begründungen sind Entscheidungen des Teams und stehen wörtlich auf der Seite (AK-09). Die Ausnahme gilt nur für Zitate. Rollen mit nur einer Person (Regel 7) dürfen auch dort nicht stehen. | S |
| AK-03 | Keine Ansicht ordnet Personen oder Gruppen nach Werten oder vergleicht sie in einer Rangfolge. | S + G |
| AK-04 | Jede Runde lässt sich auf der Team-Seite anwählen. Man sieht ihr Ziel, ihre Vorschläge und deren Status. | S |
| AK-05 | Jeder Vorschlag nennt das Kriterium, das er verbessern soll. Ab Runde 2 steht dabei, ob es sich bewegt hat. | S |
| AK-06 | Jeder Kriterienwert hat mindestens einen Beleg mit Quelle und Runde, oder er ist als „nicht messbar“ markiert. | S |
| AK-07 | Die Auswertung enthält keine Aussage über Gefühle oder Motive, die nicht in einer Quelle steht. Unklares erscheint als Hypothese mit Prüfvorschlag. | G |
| AK-08 | Die Team-Seite nennt alle Quellen, die in die Runde eingeflossen sind. | S |
| AK-09 | Das Ziel jeder Runde stammt aus `/puls-entscheiden`, also vom Team. Ein Vorschlag des Systems wird nie stillschweigend zum Ziel. | S |
| AK-10 | `/puls-frage` beantwortet Fragen nur aus Runden und Kontext und schreibt jede Frage mit Datum in `fragen.md`. | G |
| AK-11 | Die Vorschläge liegen im eigenen Einflussbereich des Teams und brauchen keine Erlaubnis von oben. | G |
| AK-12 | `scripts/seiten.py` baut beide Seiten aus den drei Beispielrunden ohne Fehler, die Seiten funktionieren ohne Internet. | S |
| AK-13 | Eine Teamleitung, die das Repo zum ersten Mal öffnet, kommt mit der README in einer Runde bis zur fertigen Seite. | G |
| AK-14 | Beide Seiten beginnen direkt unter dem Kopf mit dem Monitoring: je Kriterium eine Trendkurve über alle Runden, mit Wert je Runde. Eine Runde ohne Messung erscheint als Lücke, nicht als Null. Die Kurven hängen nicht von der gewählten Runde ab. | S + G |
| AK-15 | Unter dem Monitoring steht für die gewählte Runde eine Zusammenfassung mit zwei bis fünf Sätzen. Jeder Satz verweist auf Themen, Hypothesen, Vorschläge oder Kriterien derselben Runde, die es gibt. Kein Satz behauptet mehr, als seine Verweise tragen. Vermutungen sind gekennzeichnet. | S + G |
| AK-16 | Nach Zusammenfassung und Ziel, vor Fortschritt und Stimmung, steht für jede Runde der Blick von außen: genau drei Vorschläge mit Titel, was, warum und gültiger Grundlage. Sie stammen vom Agenten `teamentwickler`, der nur liest, was auf der Team-Seite steht, und zwar vor der Entscheidung des Teams. `was` und `warum` haben je höchstens zwei Sätze. Kein Vorschlag wiederholt einen Vorschlag des Systems derselben Runde oder eine eigene frühere Idee. Grundlagen aus früheren Runden tragen auf der Seite die Rundenangabe. Jede Idee zeigt, ob das Team sie aufgegriffen hat. Jeder liegt im Einflussbereich des Teams und deutet nicht über seine Grundlage hinaus. | S + G |

## 6 · Änderungen beim Bau

Stand: Iteration 4, 2. Dezember 2026.

| Änderung | Warum |
|---|---|
| Neues Skript `scripts/zaehlen.py` rechnet alle Kriterienwerte und schreibt `zahlen.json`. `/puls-runde` übernimmt die Werte unverändert. | „Nur Zählbares“ hält nur, wenn das Modell die Zahlen nicht anfasst. `pruefen.py` vergleicht beide Dateien. |
| Austausch wird nur im AI-Kanal gezählt, nicht im Retro-Slot. | Was im Gespräch ein geteiltes Beispiel ist, lässt sich nicht verlässlich zählen. |
| Klarheit ab Runde 2 per Handzeichen im Retro-Slot. | Der Stimmungs-Check hat nur eine Frage. Klarheit braucht trotzdem eine Skala, sonst wäre sie ab Runde 2 nicht messbar. |
| Nutzung erscheint auch auf der Teamleitungs-Seite nur nach Gruppen. | Einzelwerte pro Person wären der Anfang von Überwachung. Die Gruppe hat das ausdrücklich ausgeschlossen. |
| AK-02 nimmt `feedback.md` aus. | Ziel und Begründungen sind Entscheidungen des Teams und sollen wörtlich erscheinen (AK-09). Beide Kriterien hatten sich sonst widersprochen. |
| Zusätzliche Prüfung: Jedes Zitat steht wörtlich in seiner Quelle. | Belege, die es nicht gibt, wären die schlimmste Form von Deutung. |
| Iteration 1: Zitat-Prüfung ab vier Wörtern. | Kürzere Fragmente wie „Teamregel ist fertig.“ sind normale Sprache und lassen keine Person erkennen. |
| Iteration 1: Systemtexte nennen keine Rolle mit nur einer Person, Gruppenwerte, die für alle gleich sind, werden nicht ausgewiesen, Themen nennen die Zahl der Personen. | Befunde der Prüf-Agenten: Die Gruppe allein schützt nicht (`docs/pruefberichte/iteration-1-ausgangsstand.md`). |
| Iteration 1: Feedback nennt Vorschläge mit Titel, `/puls-runde` legt es vorausgefüllt an. | Die Team-Seite zeigt keine IDs. |
| Iteration 2: Gruppen zählen Personen, nicht Nennungen, und stehen nur ab drei Personen und wenn keine Gruppe vollständig ist. `pruefen.py` rechnet nach. | Befund des Prüfers Auswertung: Nennungen je Gruppe ergaben ein falsches „3 von 3“, und aus Gruppen- und Personenzahl ließ sich auf Einzelne schließen (`docs/pruefberichte/iteration-1-pruefung.md`). |
| Iteration 2: Belege tragen ein Feld `ereignis`. Dieselbe Sache derselben Person in mehreren Quellen ist eine Nennung. | Regel 8 stand schon da, wurde aber nicht gezählt. Die Reihenfolge der Themen hing an Mehrfachzählungen. |
| Iteration 2: Regel 7 gilt auch für Ziel und Team-Begründungen. `/puls-entscheiden` bittet sonst um eine neue Formulierung. | Das Ziel „Design zuerst“ machte zusammen mit den Themen eine Person erkennbar. |
| Iteration 2: Die Gruppentabelle zur Nutzung bleibt auf der Team-Seite. | B-03 verlangt, Unterschiede nach Rollen erkennbar zu machen. Die Werte stehen in fester Reihenfolge, ohne Rangfolge und ohne Wertung (Regel 4). Beide Prüfer halten das für nicht tragfähig. Offen als Frage an die Kohorte (Making-of). |
| Iteration 2: Die Zusammenfassung zeigt auf der Team-Seite unter jedem Satz die Titel ihrer Grundlage, auf der Teamleitungs-Seite die IDs. | Ein Teammitglied konnte einen Satz sonst keinem Thema zuordnen. |
| Iteration 3: Die Spalte „Skills oder Claude Code“ je Gruppe entfällt. Bei Themen stehen auf der Team-Seite keine Gruppen mehr. | Beide Prüfer: Aus „nicht ausgewiesen“ und dem Teamwert ließ sich der Wert jeder Person zurückrechnen, und „Code-Thema, Gruppe Weitere 1“ war eine Person. In einem Team mit acht Personen schützt eine Gruppenzahl zu wenig (`docs/pruefberichte/iteration-2-pruefung.md`). |
| Iteration 3: Begründungen stehen wörtlich im Feedback, Details zu Personen in einer Zeile „Notiz:“. `pruefen.py` prüft das. | Die Begründungen waren beim Eintragen still umformuliert worden. |
| Iteration 3: Ziele und Zielvorschläge beziehen sich auf Gruppen, nicht auf Rollen. | Drei Rollen haben nur eine Person. Ein Ziel je Rolle lässt sich nur über Aussagen zu Einzelnen bewerten. |
| Iteration 3: Ein Thema, das sich nur genauer beschreiben ließe, wenn man eine Person erkennt, sagt das offen. | Immer neue Umschreibungen haben die Spur nicht verwischt, nur das Thema unverständlich gemacht. |
| F-04: Agent `teamentwickler` mit eigener Sicht über `scripts/ohne_belege.py`. | Im ersten Lauf hat der Agent trotz Verbot Inhalte aus Zitaten übernommen. Was er nicht sehen darf, bekommt er jetzt nicht. |
| Iteration 4: Der Agent `teamentwickler` läuft vor der Entscheidung und sieht sie nicht (`ohne_belege.py --vor-entscheidung`). `ohne_belege.py` entfernt auch Gruppenwerte an Themen und je Gruppe. `pruefen.py` prüft die Ausgabe. | Prüfer Auswertung: Die Blicke kannten Entscheidungen, die es zum vorgesehenen Zeitpunkt nicht gab, und das Skript gab mehr aus als die Team-Seite (`docs/pruefberichte/iteration-3-pruefung.md`). |
| Iteration 4: `/puls-entscheiden` hält fest, welche Idee aus dem Blick von außen das Team aufgreift. Die Seite zeigt es, der Agent sieht seine früheren Ideen und wiederholt sie nicht stillschweigend. | Prüfer Nutzung: Der Abschnitt in der Vorlage blieb folgenlos, und eine Idee aus Runde 1 kam in Runde 3 fast gleich wieder. |
| Iteration 4: Im Team-Modus liest `/puls-frage` die Runden nur über `ohne_belege.py`. | Derselbe Grund wie beim Agenten: Eine Anweisung allein reicht nicht. |
| Iteration 4: `was` und `warum` im Blick von außen haben je höchstens zwei Sätze, `pruefen.py` zählt. Grundlagen aus früheren Runden tragen „Runde N:“. | Auf dem Handy war der Block drei Bildschirmhöhen lang, und Grundlagen aus Runde 1 standen in Runde 3 ohne Rundenangabe. |
| Iteration 4: Die Beispieldaten in `input/` sind Testdaten und wurden beim Bau mehrfach angepasst, auch im Format der Feedback-Dateien. Die Git-Historie zeigt jede Änderung. Wo sich die Bedeutung einer Team-Entscheidung geändert hätte („jede Rolle“ → „jede Gruppe“), steht jetzt das Original mit datiertem Nachtrag. | Prüfer Auswertung: Die Ziele des Teams waren ohne Nachtrag umgeschrieben worden. Für ein echtes Team gilt: Das Original bleibt, Korrekturen kommen als Nachtrag. |
