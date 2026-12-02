# Anwendungslauf: Team „Lager“

Ein erfundenes Team mit sechs Personen nutzt den AI-Puls über zwei Runden, so wie eine Scrum Masterin es tun würde. Die Daten sind synthetisch. Claude führt die Schritte aus. Markus spielt das Team: Er entscheidet in jeder Runde über Vorschläge, Ideen und Ziel.

Die Frage dahinter: Leistet das System im Gebrauch, was die Anforderungen aus dem Workshop versprechen? Vor allem A-01: Die Scrum Masterin sieht laufend, wo ihr Team beim Thema AI steht, und das Team steuert es selbst.

Jeder Schritt hält fest: was die Scrum Masterin tut, was das System liefert, was dabei auffällt.

## Einmalig: Einrichten

### Schritt 1 · Repo und Team

**Die Scrum Masterin tut:** Repo klonen, Beispieldaten löschen (`input/runde-*`, `runden/runde-*`, `output/*`, Einträge in `fragen.md`), `context/team.md` aus ihrem Steckbrief schreiben (`Testteam-Material/team-steckbrief.md`).

**Ergebnis:** Sechs Personen in zwei Gruppen. Entwicklung mit vier Personen (drei Entwickler und die Testerin), Weitere mit zwei (Scrum Masterin, Product Owner). Jede Gruppe hat mindestens zwei Personen, wie die README verlangt.

**Aufgefallen:**
- Die README nennt, was in `team.md` stehen muss, aber kein leeres Gerüst. Am einfachsten ist es, die Datei des Beispielteams zu überschreiben.
- Die Testerin arbeitet nicht in der Entwicklung, landet aber dort, weil eine eigene Gruppe mit einer Person nicht erlaubt ist. Die Gruppenwahl ist eine Abwägung, die die README nicht erklärt.

### Schritt 2 · `/puls-start`

**Die Scrum Masterin tut:** `/puls-start` aufrufen.

**Ergebnis:** Drei Dateien in `input/runde-01/vorbereitung/`:
- `nachricht-ans-team.md`: Was der AI-Puls ist, was die Team-Seite zeigt und was nicht, und dass die Scrum Masterin in den Rohdaten Kürzel sieht.
- `startumfrage-fragen.md`: F1 und F2 wörtlich aus der Vorlage, weil Zuversicht und Klarheit darauf rechnen. F3 und F4 nennen die Werkzeuge des Teams und Aufgaben aus dem Sprint.
- `interviewleitfaden.md`: zwei Interviews, eines mit einer Person aus der Entwicklung, eines mit dem Product Owner.

Dazu ein Abschluss in vier Sätzen: Nachricht schicken, Umfrage verteilen, zwei Interviews führen, Nutzungstabelle füllen, dann `/puls-runde 01`. Kanal und Stimmungs-Check spätestens ab Runde 2.

Dauer: knapp zwei Minuten.

**Aufgefallen:**
- Der Skill verlangt „zwei bis drei Rollen aus verschiedenen Gruppen“. Bei zwei Gruppen sind drei nicht möglich. Das System hat sich für zwei entschieden und das begründet.
- Die Scrum Masterin gehört selbst zum Team. Der Skill geht von einer Teamleitung außerhalb aus. Das System hat angenommen, dass sie die Interviews führt und deshalb nicht befragt wird.
- In der Gruppe „Weitere“ bleibt damit nur der Product Owner, eine Rolle mit einer Person. Der Leitfaden sagt das offen: Dieses Interview ist für die Scrum Masterin nicht anonym, die Person sollte es vorher wissen. Das ist richtig, aber eine Folge der Teamgröße, die der Skill nicht vorhersieht.
- Ob es in Runde 1 schon einen Retro-Slot gibt, sagt der Skill nicht. Wir lassen ihn weg: Klarheit kommt in Runde 1 aus der Umfrage.
- Die Nachricht ans Team geht weiter als der Skill verlangt (auch keine Kürzel, keine Zitate, keine Einzelrollen auf der Team-Seite). Das passt zu den Regeln in `CLAUDE.md`.

## Runde 1 · 2. bis 13. November 2026

### Schritt 3 · Eingänge ablegen

**Die Scrum Masterin tut:** Nachricht und Umfrage verschickt, Antworten als CSV exportiert. Zwei Interviews geführt (DEV2 freiwillig, dazu der Product Owner) und transkribiert. Nutzungstabelle aus dem Gedächtnis und den Commits gefüllt. Alles nach `input/runde-01/`:

| Datei | Inhalt |
|---|---|
| `startumfrage.csv` | 6 Antworten, je F1 bis F4 |
| `interview-01.md` | DEV2, 10.11. |
| `interview-02.md` | PO, 11.11. |
| `nutzung.csv` | aktive Tage von 10, Chat, Skills, Claude Code je Person |

**Aufgefallen:**
- Im Interview mit dem Product Owner fällt ein Kürzel: „Manchmal DEV1, der kennt sich gut aus.“ Das ist echt und passiert in jedem Team. Die Team-Seite darf daraus nichts machen, was auf DEV1 zeigt. Darauf achten wir in Schritt 4.
- Die Nutzungstabelle von Hand zu füllen, ist der mühsamste Teil. Die Vorlage sagt, woher die Zahlen kommen können, aber für „aktive Tage“ muss die Scrum Masterin nachfragen oder schätzen.

### Schritt 4 · `/puls-runde 01`

**Die Scrum Masterin tut:** `/puls-runde 01` aufrufen, warten.

**Ergebnis:**
- `zaehlen.py`: Zuversicht 2,8 · Klarheit 2,8 · Nutzung 2,3 · Austausch nicht messbar (es gibt noch keinen Kanal).
- 15 Themen in vier Rastern. Oben steht: Unklar, welche Daten in AI-Werkzeuge dürfen (4 von 6 Personen).
- 4 Hypothesen, 3 Vorschläge, ein Zielvorschlag, eine Zusammenfassung in vier Sätzen.
- Der Teamentwickler liefert drei Ideen, bevor das Team entscheidet.
- `feedback.md` ist vorausgefüllt mit den Titeln der Vorschläge, der Ideen und dem Zielvorschlag.
- `pruefen.py`: 19 von 19 grün. Auf `team.html` steht kein Kürzel, keine Rolle mit einer Person, kein Zitat.

Dauer: knapp 8 Minuten.

**Aufgefallen:**
- **Datenschutz kostet in kleinen Teams sichtbar Aussagekraft.** „Tests“ ist das Arbeitsgebiet der einen Testerin. Deshalb darf das Wort nicht auf die Team-Seite, auch nicht, wenn Entwickler Tests schreiben. Ein Thema mit drei Personen („Fehler eingrenzen, Tests und Refactoring“) wurde zu einem mit zwei Personen plus einem Thema „betrifft eine Person, deshalb nicht genauer beschrieben“. Das ist richtig nach Regel 7, aber die Seite wird dünner.
- **Zweiergruppen sind fast Einzelrollen.** „Erste Entwürfe für Texte“ kommt genau von den beiden Personen in „Weitere“. Keine Regel greift, aber das Team kann es zuordnen. Eine Lücke in den Regeln.
- **Das Kürzel im Interview** ist richtig behandelt: Die Aussage zählt nur als „kein gemeinsamer Ort für Fragen“. Selbst der Beleg für die Scrum Masterin zitiert nur den Teil ohne Kürzel. Kein Titel deutet auf „Wissen bei Einzelnen“.
- **Der Skill setzt voraus, dass Claude Unteragenten starten kann.** In einer normalen Claude-Code-Sitzung geht das. In unserem Lauf musste der Ablauf an Schritt 8.2 angehalten und der Teamentwickler von außen gestartet werden. Bei der Scrum Masterin passiert das nicht.
- **Fehler im Lauf, nicht im System:** Beim Start des Teamentwicklers haben wir ihm nur das Filterskript erlaubt. Seine Beschreibung erlaubt auch `CLAUDE.md` und die Kriterien. Die Ideen sind trotzdem regelkonform (Prüfung grün).
- Kleinere Unklarheiten, die der Skill offen lässt: welche Freitexte für die Stimmung zählen (gewählt: F1), ob Problem und Wunsch zum selben Anliegen doppelt zählen (ja), woher der Zeitraum der Runde kommt (steht nirgends in `input/`).

### Schritt 5 · Das Team entscheidet

**Das Team tut:** In der Sprint-Planung am 16.11. bespricht es die Seite 20 Minuten lang. Die Entscheidungen für Runde 1 hat Claude als Team gesetzt, so plausibel wie möglich. Ab Runde 2 entscheidet Markus.

**Ergebnis in `input/runde-01/feedback.md`:**
- Datenabsprache angenommen, Kanal angenommen, Zehn-Minuten-Vorführung zurückgestellt („Erst wenn der Kanal läuft, wissen wir, was sich zu zeigen lohnt.“).
- Aufgegriffen: „Aufschreiben, wie ihr bei dem vorgeht, was schon klappt“.
- Ziel, angepasst: „Bis Ende November wissen wir, welche Daten in AI-Werkzeuge dürfen, und jede Person hat im Kanal mindestens ein Beispiel geteilt.“
- Zur Auswertung: „Uns fehlt, dass Testen kaum vorkommt, obwohl wir viel mit AI testen.“ Das ist die Rückmeldung, die der Datenschutz in einem kleinen Team erzeugt.

### Schritt 6 · `/puls-entscheiden 01`

**Die Scrum Masterin tut:** `/puls-entscheiden 01` aufrufen.

**Ergebnis:** Entscheidungen, Begründungen und Ziel stehen wörtlich in `runde.json`, die Notizen nicht. Die aufgegriffene Idee ist vermerkt, der Hinweis zur Auswertung steht in `fragen.md`. Die Seiten sind neu gebaut, die Prüfung ist grün. Kein Halt, weil weder Ziel noch Begründungen eine Person oder Einzelrolle nennen.

Dauer: gut eine Minute.

**Aufgefallen:**
- „Jede Person hat geteilt“ ist erlaubt, weil es keine Rolle nennt. Wird das Ziel aber mit „5 von 6“ gemessen, zeigt es auf eine einzelne Person. Diesen Fall deckt der Skill nicht ab.
- Ob die Datenschutzregel auch für `fragen.md` gilt, sagt der Skill nicht. Der Hinweis zum Testen steht dort.
- Der Skill darf laut seinen Werkzeugrechten `runde.json` nur komplett neu schreiben. Praktisch braucht er ein Werkzeug zum Ändern einzelner Stellen.
- Ob ein Ziel „angepasst“ oder „eigenes“ ist, entscheidet Claude ohne Maßstab.

## Runde 2 · 16. bis 27. November 2026

### Schritt 7 · Eingänge ablegen

**Die Scrum Masterin tut:** Kanal `#ai-lager` am 17.11. angelegt, Stimmungs-Check gestartet, Retro-Slot am 27.11. transkribiert, Nutzungstabelle gefüllt. Den Kanal-Export legt sie so ab, wie er aus dem Werkzeug kommt: mit Datum, Kürzel und Text, ohne Spalte für die Art der Nachricht.

| Datei | Inhalt |
|---|---|
| `retro-slot.md` | Handzeichen Klarheit, drei Runden, dazu „Vorschläge aus Runde 1“ |
| `kanal.csv` | 10 Nachrichten |
| `stimmung.csv` | 10 Antworten in zwei Wochen |
| `nutzung.csv` | wie Runde 1 |

### Schritt 8 · `/puls-runde 02`

**Die Scrum Masterin tut:** `/puls-runde 02` aufrufen. Claude hält zuerst an und zeigt ihr die eingeordneten Kanal-Nachrichten: 6 Beispiele, 2 Antworten, 1 Erlaubnis-Frage, 1 Sonstiges. Drei Grenzfälle sind markiert. Sie gibt frei.

**Ergebnis:**

| Kriterium | Runde 1 | Runde 2 | |
|---|---|---|---|
| Zuversicht | 2,8 | 3,3 | anders gemessen (vorher Umfrage, jetzt Stimmungs-Check) |
| Klarheit | 2,8 | 3,5 | anders gemessen (vorher Umfrage, jetzt Handzeichen) |
| Nutzung | 2,3 | 3,7 | |
| Austausch | nicht messbar | 3,0 | erstmals gemessen |

- Gelöst: „Für Fragen zur AI gibt es keinen gemeinsamen Ort“. Der Kanal läuft.
- Rückblick: Die Datenabsprache ist angenommen, aber nicht umgesetzt, weil das Team sie an die Antwort des Datenschutzes gekoppelt hat. Der Kanal ist umgesetzt. Die zurückgestellte Vorführung gab es nicht, dafür eine Stunde gemeinsames Arbeiten, die ihr ähnelt. Ob sie die Nutzung bewegt hat, behauptet das System nicht.
- Drei neue Vorschläge, ein neuer Zielvorschlag, drei neue Ideen von außen. Prüfung 19 von 19 grün, auf `team.html` kein Kürzel.

Dauer: gut 15 Minuten, davon eine Pause für die Freigabe.

**Aufgefallen:**
- **Die Freigabe der Kanal-Einordnung entscheidet mit über die Zahl.** Ob „Cool, zeigst du den mal?“ und „Danke für die Warnung.“ als Antwort zählen, macht den Unterschied zwischen Austausch 3 und 2. Die Scrum Masterin sieht die Grenzfälle, aber nicht, dass sie die Stufe kippen. Die Vorlage definiert „Antwort“ ohne Mindestinhalt.
- **Der Hinweis des Teams zum Testen kommt an, aber nicht über einen festen Weg.** `/puls-runde` liest `fragen.md` nicht. Claude hat den Hinweis über die Retro-Aussage gefunden, den Zielkonflikt in `auswertung.md` beschrieben und eine Zeile in `feedback.md` vorbelegt. Auflösen kann ihn nur das Team: Ist Testen hier ein gemeinsames Arbeitsgebiet? Dann müssten Regel 7 und die Prüfung für dieses Team angepasst werden.
- **Zwei Kurven springen, weil anders gemessen wird.** Die Seite strichelt sie. Ein Team, das nur auf die Zahlen schaut, liest trotzdem einen Erfolg.
- **Der Stimmungs-Check hat 10 von 60 möglichen Antworten.** Das System weist es als Hypothese aus: Der Mittelwert steht auf wenigen Antworten.
- **Wünsche und Sorgen fehlen,** weil Retro-Slot und Stimmungs-Check nicht danach fragen. Auch das steht als Hypothese da und nicht als „keine Sorgen“.
- Kleinere Lücken: Gelöste Themen haben keine ID und können deshalb nicht als Grundlage der Zusammenfassung dienen. Für die Frage, ob eine Messung geändert ist, gibt es keine Regel, wenn die Vorrunde nicht messbar war.

### Schritt 9 · Das Team entscheidet (Markus)

**Das Team tut:** Sprint-Planung am 30.11., 20 Minuten. Ab hier entscheidet Markus als Team.

**Ergebnis in `input/runde-02/feedback.md`:**
- Vorläufige Datenabsprache angenommen („Wir wollen nicht länger warten, eine vorsichtige Regel ist besser als keine.“). Vorführen angenommen. Antworten auf Fehlschläge zurückgestellt.
- Aufgegriffen: „Bei jedem angenommenen Vorschlag den ersten eigenen Schritt festhalten“.
- Ziel, angepasst: „Bis Mitte Dezember arbeiten wir nach einer eigenen vorläufigen Datenabsprache, und zweimal hat jemand an einer echten Aufgabe gezeigt, wie er AI nutzt.“ Mit Termin, um es als Experiment zu begrenzen.
- Testen darf als gemeinsames Arbeitsgebiet auf die Seite. Die Person mit dieser Rolle hat zugestimmt.

**Was die Entscheidung zum Testen am System ändert:** Bisher gab es keinen Weg, eine Einzelrolle freizugeben. Jetzt gibt es in `context/team.md` den Abschnitt „Gemeinsame Arbeitsgebiete“. Ein Arbeitsgebiet, das dort steht, darf genannt werden („Tests“), die Rolle selbst nie („Testerin“). Regel 7 in `CLAUDE.md` und die Prüfung in `pruefen.py` sind entsprechend ergänzt. Diese Änderung stammt aus der Anwendung. Sie gehört zurück ins Haupt-Repo.

### Schritt 10 · `/puls-entscheiden 02`

**Ergebnis:** Entscheidungen, Begründungen, Ziel und aufgegriffene Idee stehen wörtlich in `runde.json`, die Antwort zum Testen in `fragen.md`. Prüfung grün. Kein Halt.

**Aufgefallen:**
- **Die Begründung des Ziels geht verloren.** „Mit Termin, um es als Experiment zu begrenzen“ hat keinen Ort: Das Schema kennt Begründungen nur für Vorschläge, nicht für das Ziel. Weder die Seite noch die nächste Runde erfahren, dass das Ziel ein befristetes Experiment ist.
- **Was mit dem alten Ziel ist, fragt das Formular nicht ab.** Claude hat „ersetzt“ abgeleitet, obwohl der Skill Werte ohne Grundlage verbietet.
- Eine Entscheidung des Teams über die Seite selbst (Testen) ist kein „Hinweis zur Auswertung“, landet aber dort. Einen eigenen Ort gibt es nicht.

## Runde 3 · 30. November bis 11. Dezember 2026

### Schritt 11 · Eingänge und `/puls-runde 03`

**Die Scrum Masterin tut:** Eingänge ablegen wie in Runde 2, `/puls-runde 03` aufrufen, die Einordnung von 13 Kanal-Nachrichten freigeben.

**Ergebnis:**

| Kriterium | R1 | R2 | R3 |
|---|---|---|---|
| Zuversicht | 2,8 | 3,3 | 3,7 |
| Klarheit | 2,8 | 3,5 | 4,0 |
| Nutzung | 2,3 | 3,7 | 4,0 |
| Austausch | – | 3,0 | 3,0 |

- Rückblick: Datenabsprache umgesetzt (Klarheit bewegt, die Antwort von außen kam im selben Zeitraum). Zwei Vorführungen gehalten. Die Nutzung steigt, weil jetzt alle an mindestens fünf Tagen aktiv sind. Der Anteil mit eigenen Skills oder Claude Code, auf den der Vorschlag zielte, bleibt bei drei von sechs. Das System sagt das offen.
- Testen steht jetzt auf der Team-Seite („Beim Umbau von Code schlägt AI zusätzliche Tests für Randfälle vor“), die Rolle nicht.
- Die Datenfrage gilt nicht als gelöst: In derselben Runde kam noch eine Erlaubnis-Frage. Streng nach Regel 8.
- Prüfung 19 von 19 grün, kein Kürzel auf `team.html`.

Dauer: gut 12 Minuten plus Freigabe.

**Aufgefallen:**
- **Die Freigabe kippt wieder fast die Zahl.** Austausch bleibt bei 3. Fielen zwei angreifbare Nachrichten weg (ein Dank fürs Zuschauen, eine Antwort auf einen Organisationsaufruf), wäre es Stufe 2 und damit ein Rückgang.
- **Ziel und aufgegriffene Idee haben keinen Rückblick.** Der Skill schaut nur auf Vorschläge zurück. Ob das befristete Ziel erreicht ist, steht nur in der Begründung des Zielvorschlags („erreicht“).
- **Mit der Freigabe des Testens wird eine Person erkennbar.** Der Rückblick nennt die Vorführung „zu Testfällen am 10.12.“. Das ist durch die Zustimmung gedeckt, zeigt aber: Eine Freigabe gilt praktisch für die Person, nicht nur für das Gebiet.
- **Die strenge Regel für „gelöst“ hält ein Thema offen, das das Team als erledigt erlebt.** Eine Person schreibt „Datenfrage endlich geklärt“. Das System wertet anders, begründet es aber.

### Schritt 12 · Das Team entscheidet (Markus) und `/puls-entscheiden 03`

**Ergebnis:**
- Gemeinsamer Ort für Skills angenommen („Das haben wir uns selbst gewünscht, und es kostet kaum Zeit.“). Skill für eine Aufgabe außerhalb des Codes angenommen. Feste Zeit zum Ausprobieren abgelehnt („Wir wollen keine feste Zeit, ausprobiert wird, wenn es passt.“).
- Aufgegriffen: „Beim Übernehmen eines geteilten Skills zurückmelden, was gepasst hat“.
- Ziel: „Bis Ende Januar gibt es einen gemeinsamen Ort für unsere Skills und mindestens einen Skill für eine Aufgabe außerhalb des Codes.“ Wieder als Experiment mit Termin.
- Prüfung grün, kein Halt.

**Aufgefallen:**
- **Was aus dem Vorziel wird, verschwindet.** Der Zielvorschlag wollte die Datenabsprache weiterführen, das Team hat sie aus dem Ziel gestrichen. Ob sie weiter gilt, fragt niemand. Im System steht nur „ersetzt“.
- **Eine Begründung kann eine Gruppe umschreiben.** „Dann profitieren auch die, die nicht im Code arbeiten“ nennt keine Rolle, deckt sich aber mit der Gruppe „Weitere“. Die Prüfung erkennt das nicht.
- **Die nächste Runde fiele auf Weihnachten.** Für Ausfälle und Verschiebungen gibt es keine Regel.
- Die vorausgefüllte `feedback.md` war uneinheitlich: Bei zwei Vorschlägen fehlte der Platzhalter für die Notiz.

## Bilanz nach drei Runden

Die Scrum Masterin hat das System über drei Runden für seinen Zweck benutzt: Sie sieht, wo ihr Team steht, und das Team steuert selbst.

- **Monitoring trägt.** Vier Kurven über drei Runden, jede Bewegung mit Belegen. Wo anders gemessen wurde, ist die Kurve gestrichelt. Wo ein Anstieg nicht dorthin führt, wohin der Vorschlag zielte (Nutzung steigt, aber nicht bei Skills), sagt das System es.
- **Das Team steuert.** Neun Vorschläge, davon sechs angenommen, zwei zurückgestellt, einer abgelehnt. Drei Ideen von außen aufgegriffen. Drei Ziele, zwei davon als befristetes Experiment. Der Rückblick zeigt in jeder Runde, was aus den Vorschlägen geworden ist.
- **Aufwand für die Scrum Masterin:** je Runde etwa 15 Minuten Wartezeit, eine Freigabe der Kanal-Einordnung, das Gespräch mit dem Team und eine Datei ausfüllen.
- **Wo es hakt,** steht oben bei jedem Schritt. Die wichtigsten Befunde sind als Fragen an die Kohorte ins Making-of gewandert.
