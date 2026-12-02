# Anleitung für die Teamleitung

Diese Anleitung ist für die Person, die den AI-Puls im Team betreibt: Teamleitung, Scrum Master oder wer sonst die Runden organisiert. Sie sagt, was du wann tust, was Claude tut, was in welcher Datei steht und was du davon liest.

Warum das System so gebaut ist, steht in [so-funktioniert-es.md](so-funktioniert-es.md). Wie ein Durchlauf mit einem erfundenen Team aussieht, steht im Laufprotokoll.

## Worum es geht

Alle zwei Wochen sammelst du, was dein Team zum Thema AI gesagt und getan hat. Claude wertet es aus und baut eine Seite für das Team. Das Team bespricht die Seite und entscheidet, was es angeht. Du schreibst die Entscheidung auf, Claude trägt sie ein. In der nächsten Runde zeigt die Seite, was daraus geworden ist.

Du bekommst damit zweierlei:

- **Monitoring:** vier Kurven über alle Runden, zwei für den Fortschritt (Nutzung im Alltag, Austausch), zwei für die Stimmung (Zuversicht, Klarheit).
- **Steuerung durch das Team:** Vorschläge, Ideen von außen und ein Ziel, über die das Team selbst entscheidet.

## Was du brauchst

- Claude Code und Python 3.9 oder neuer auf deinem Rechner.
- Das Repo als Kopie nur für dein Team. Es bleibt bei dir: Darin liegen Rohdaten mit Kürzeln und Zitaten.
- 15 Minuten in jeder zweiten Retro.
- Einen offenen Kanal nur für AI, zum Beispiel `#ai-team` in Slack oder Teams.
- Einen Weg für eine tägliche Ein-Frage-Umfrage (Formular, Slack-Workflow, Zettel).

## Wer tut was

| | Du | Claude | Skripte | Team |
|---|---|---|---|---|
| Einrichten | `context/team.md` schreiben, `/puls-start` aufrufen | schreibt Umfrage, Interviewleitfaden, Nachricht ans Team | | |
| Sammeln | Rohdaten in `input/runde-NN/` legen | | | antwortet, schreibt im Kanal |
| Auswerten | `/puls-runde NN` aufrufen | ordnet, fasst zusammen, schlägt vor | rechnen die Zahlen | |
| Blick von außen | nichts | der Agent `teamentwickler` schreibt drei Ideen | filtert, was er sehen darf | |
| Prüfen | Prüf-Agenten starten | prüfen Deutung und Lesbarkeit | `pruefen.py` prüft alles Zählbare | |
| Besprechen | Gespräch leiten, `feedback.md` ausfüllen | | | entscheidet Vorschläge, Ideen, Ziel |
| Festhalten | `/puls-entscheiden NN` aufrufen | überträgt das Feedback wörtlich | bauen die Seiten | |
| Teilen | `team.html` schicken | | | liest |

Die Faustregel: Du sammelst und schreibst auf, was das Team sagt. Claude formuliert und schlägt vor. Zahlen rechnet immer ein Skript. Entscheiden tut nur das Team.

## Einmalig: Einrichten (etwa eine Stunde)

**1. Repo kopieren.** Repo klonen, in Claude Code öffnen. Die Beispieldaten löschen: die Ordner `input/runde-*` und `runden/runde-*`, die Dateien in `output/` und die Einträge in `fragen.md` (Überschriften stehen lassen).

**2. Team beschreiben.** `context/team.md` überschreiben, am einfachsten im Format der Beispieldatei. Pro Person ein Kürzel (`DEV1`, `PO` …), die Rolle und eine Gruppe. Dazu Frequenz (alle zwei Wochen) und Name des AI-Kanals.

Bei den Gruppen musst du abwägen. Jede Gruppe braucht mindestens zwei Personen, sonst wäre ein Gruppenwert der Wert einer Person. In kleinen Teams landen dadurch Rollen zusammen, die wenig gemeinsam haben, etwa die Testerin bei der Entwicklung. Das ist in Ordnung: Die Gruppen dienen dem Schutz, nicht der Organisation.

Den Abschnitt „Rahmen“ am Ende der Datei lässt du stehen oder passt ihn an: Was darf das Team selbst entscheiden, was nicht?

**3. `/puls-start` aufrufen.** Claude prüft `team.md` und legt drei Dateien in `input/runde-01/vorbereitung/` an:

- `nachricht-ans-team.md`: Was der AI-Puls ist, welche Quellen einfließen, was die Team-Seite zeigt und was nicht, und dass du in den Rohdaten Kürzel siehst. Die schickst du zuerst.
- `startumfrage-fragen.md`: vier Fragen mit Skala und Freitext. Die ersten beiden nicht ändern, Zuversicht und Klarheit rechnen darauf.
- `interviewleitfaden.md`: mit wem du sprichst (je eine Person aus jeder Gruppe) und welche sechs Fragen.

**4. Kanal und Stimmungs-Check vorbereiten.** Beides muss spätestens zu Beginn von Runde 2 laufen. Formate in `vorlagen/kanal.md` und `vorlagen/stimmungs-check.md`. Fehlt der Kanal, ist Austausch „nicht messbar“; fehlt der Stimmungs-Check, ist es Zuversicht ab Runde 2.

## Jede Runde

Eine Runde dauert zwei Wochen. Für dich sind es etwa 60 bis 90 Minuten: Sammeln, Auswerten lassen, Lesen, Gespräch, Festhalten.

### 1. Sammeln (während der zwei Wochen)

Alles kommt nach `input/runde-NN/` (`NN` zweistellig: `01`, `02` …). Die Formate stehen in `vorlagen/`.

| Runde 1 | ab Runde 2 | Datei | Woher |
|---|---|---|---|
| ✓ | | `startumfrage.csv` | Export der Umfrage, eine Zeile pro Person |
| ✓ | bei Bedarf | `interview-01.md`, `interview-02.md` … | Transkript, `I:` für dich, Kürzel für die befragte Person |
| | ✓ | `retro-slot.md` | Transkript der 15 Minuten in der Retro, erste Zeile die Handzeichen |
| | ✓ | `kanal.csv` | Export des AI-Kanals |
| | ✓ | `stimmung.csv` | Export der täglichen Frage |
| ✓ | ✓ | `nutzung.csv` | An wie vielen der zehn Arbeitstage hat jede Person AI genutzt, und womit |

Zwei Dinge vor dem Ablegen:

- **Namen durch Kürzel ersetzen,** auch im Text. Ein Export aus Slack oder Teams enthält Namen. Suchen und Ersetzen reicht.
- **Nur diese Quellen.** Andere Kanäle, Direktnachrichten und E-Mails gehören nicht hinein, auch wenn sie interessant wären. Das hast du dem Team zugesagt.

Die Nutzungstabelle ist der mühsamste Teil. Exporte der Werkzeuge helfen, sonst fragst du im Daily oder schätzt mit dem Team. Wichtig ist, dass du es jede Runde gleich machst.

### 2. Auswerten lassen (am Ende der Runde, etwa 10 Minuten Wartezeit)

In Claude Code: `/puls-runde NN`.

Was passiert:

1. Claude prüft die Eingänge. Hat `kanal.csv` keine Spalte `typ`, ordnet Claude jede Nachricht ein (Beispiel, Frage, Antwort …) und zeigt dir die Liste. **Du prüfst sie und gibst sie frei.** Danach geht es weiter. Taucht ein unbekanntes Kürzel auf, fragt Claude nach.
2. `scripts/zaehlen.py` rechnet die vier Kriterien.
3. Claude ordnet jede Aussage einem Raster zu (Sorgen, Probleme, Was funktioniert, Wünsche), schreibt Hypothesen, bis zu drei Vorschläge, einen Zielvorschlag und eine Zusammenfassung. Ab Runde 2 dazu den Rückblick: Was wurde aus den Vorschlägen der letzten Runde?
4. Der Agent `teamentwickler` schaut von außen auf die Runde und schreibt drei Ideen zur Zusammenarbeit. Er sieht nur, was auch das Team sieht.
5. Claude legt `input/runde-NN/feedback.md` vorausgefüllt an, baut die Seiten und lässt `pruefen.py` laufen.

Am Ende sagt Claude dir in fünf Sätzen, was die Runde zeigt.

### 3. Prüfen und lesen (20 bis 30 Minuten)

Sag in Claude Code: „Lass den pruefer-auswertung und den pruefer-nutzung laufen.“ Sie melden, wo die Auswertung etwas deutet, das nicht belegt ist, oder wo die Seite schwer lesbar ist. Ein Befund heißt nicht, dass etwas kaputt ist. Er heißt, dass du dir die Stelle ansehen solltest, bevor das Team sie sieht.

Dann liest du, in dieser Reihenfolge:

1. **`output/teamleitung.html`** – deine Seite. Wie die Team-Seite, aber mit Belegen: Bei jedem Thema siehst du, wer was in welcher Quelle gesagt hat. Hier prüfst du, ob die Themen stimmen.
2. **`output/team.html`** – was das Team sieht. Stell dir die Frage: Kann jemand aus dem Team aus dieser Seite ableiten, wer was gesagt hat? Wenn ja, sag es Claude und lass die Stelle ändern.
3. **`runden/runde-NN/auswertung.md`** – nur wenn du etwas genauer wissen willst: alles als Text, dazu welche Aussagen keinem Raster zugeordnet wurden und welche Freitexte wie gezählt sind.

Wenn dir etwas nicht stimmt, sag es Claude in normalen Worten („Thema P1-2 fasst zu viel zusammen, trenn das“). Danach `python3 scripts/pruefen.py` laufen lassen. Am Ende muss stehen: „19 von 19 Prüfungen grün“.

### 4. Mit dem Team besprechen (15 bis 20 Minuten)

Zum Beispiel am Anfang der Sprint-Planung oder im Anschluss an ein Daily. Du teilst `team.html` auf dem Bildschirm und gehst von oben nach unten:

1. **Kurven und „Kurz gesagt“** (3 Minuten): Wo stehen wir?
2. **Blick von außen** (5 Minuten): Greifen wir eine der drei Ideen auf?
3. **Vorschläge** (5 Minuten): Was gehen wir an, was nicht, was später?
4. **Ziel** (5 Minuten): Passt der Zielvorschlag, oder formulieren wir ein eigenes?

Während des Gesprächs füllst du `input/runde-NN/feedback.md` aus. Die Datei ist vorausgefüllt, du ersetzt nur die Platzhalter:

```markdown
Datum: 2026-11-16 · Sprint-Planung, 20 Minuten · anwesend: 6 von 6 · Notizen: SM

## Zu den Vorschlägen

- **Eine Teamabsprache zu Daten in AI-Werkzeugen festhalten:** angenommen. Wir wollen nicht länger raten.
  Notiz: PO fragt bis Freitag beim Datenschutz nach.
```

- Den **Titel** nicht ändern: Über ihn findet Claude den Vorschlag.
- Der Satz direkt hinter der Entscheidung ist die **Begründung**. Sie steht wörtlich auf der Team-Seite.
- Die Zeile **Notiz** ist nur für dich: Wer macht was. Sie erscheint nirgends.
- Das **Ziel** schreibst du wörtlich so auf, wie das Team es sagt.

In Begründung und Ziel dürfen keine Namen, keine Kürzel und keine Rollen stehen, die nur eine Person hat. „Bis Ende November hat jede Rolle …“ geht deshalb nicht, wenn es nur einen Product Owner gibt. `/puls-entscheiden` hält an solchen Stellen an und bittet um eine neue Formulierung.

### 5. Festhalten (2 Minuten)

In Claude Code: `/puls-entscheiden NN`. Claude überträgt Entscheidungen, Begründungen, Ziel und aufgegriffene Ideen wörtlich, baut beide Seiten neu und prüft sie. Hinweise des Teams zur Auswertung selbst landen in `fragen.md`.

Fehlt etwas im Feedback, fragt Claude nach, statt zu raten.

### 6. Teilen

`output/team.html` ist eine einzelne Datei. Schick sie ins Team, leg sie ins Wiki oder zeig sie in der nächsten Retro. **`teamleitung.html` gibst du nicht weiter.**

Dann beginnt die nächste Runde. Im Retro-Slot fragst du in Schritt 3, was aus den Vorschlägen geworden ist. Das fließt in den Rückblick der nächsten Runde ein.

## Fragen zwischendurch

`/puls-frage` beantwortet Fragen zu den Runden, etwa „Warum ist Klarheit gestiegen?“ oder „Was haben wir in Runde 2 entschieden?“. Claude fragt zuerst, wer fragt:

- **Jemand aus dem Team:** Claude antwortet nur mit dem, was auch auf der Team-Seite steht. Du kannst die Frage stellen und die Antwort weitergeben.
- **Teamleitung:** Claude darf auch die Belege lesen.

Fragen wie „Wer nutzt AI am wenigsten?“ beantwortet Claude nicht, auch dir nicht. Jede Frage landet in `fragen.md`. Wenn dort oft „nicht auf der Seite zu finden“ steht, fehlt der Seite etwas.

## Welche Datei ist was

| Datei | Wer schreibt | Wer liest | Inhalt |
|---|---|---|---|
| `context/team.md` | du, einmalig | Claude | Personen, Rollen, Gruppen, Rahmen |
| `context/kriterien.md` | niemand (fest) | Claude | Wie die vier Kriterien gerechnet werden |
| `input/runde-NN/vorbereitung/` | Claude (`/puls-start`) | du | Umfrage, Leitfaden, Nachricht. Wird nicht ausgewertet. |
| `input/runde-NN/*.csv`, `*.md` | du | Claude, Skripte | Rohdaten mit Kürzeln |
| `input/runde-NN/feedback.md` | Claude legt an, du füllst aus | Claude | Was das Team entschieden hat |
| `runden/runde-NN/zahlen.json` | Skript | Claude | Die gerechneten Werte |
| `runden/runde-NN/runde.json` | Claude | Skripte | Die ganze Auswertung als Daten, mit Belegen |
| `runden/runde-NN/auswertung.md` | Claude | du | Dasselbe lesbar |
| `output/teamleitung.html` | Skript | nur du | Seite mit Belegen |
| `output/team.html` | Skript | alle | Seite ohne Namen, Kürzel, Zitate |
| `fragen.md` | Claude | du | Fragen aus dem Chat und Hinweise aus dem Feedback |

Von Hand musst du nur `context/team.md`, die Rohdaten und `feedback.md` anfassen. Alles andere schreiben Claude und die Skripte.

## Was du nicht tun solltest

- `input/`, `runden/` oder `teamleitung.html` weitergeben oder in ein öffentliches Repo stellen. Dort stehen Kürzel und Zitate.
- Zahlen von Hand ändern. Wenn ein Wert falsch aussieht, ist meist ein Eingang falsch. Korrigiere den Eingang und lass `/puls-runde` neu laufen.
- Ein Ziel oder eine Entscheidung für das Team eintragen. Wenn das Gespräch ausfällt, bleibt die Runde ohne Ziel.
- Den Zielvorschlag einfach übernehmen, weil keine Zeit war. Das System zeigt dann ein Ziel, das niemand gesetzt hat.

## Wenn etwas hakt

| Was du siehst | Was es heißt | Was du tust |
|---|---|---|
| „nicht messbar“ bei einem Kriterium | Eine Quelle fehlt in dieser Runde | Nichts, wenn das bekannt ist. Sonst die Quelle nächstes Mal liefern. |
| Kurve gestrichelt | In dieser Runde wurde anders gemessen, etwa Klarheit aus der Retro statt aus der Umfrage | Dem Team sagen, dass der Sprung teils daher kommt |
| Ein Thema heißt „betrifft eine Person, deshalb nicht genauer beschrieben“ | Die Aussage wäre über die Rolle zuzuordnen | Auf deiner Seite steht, worum es geht. Bei Bedarf mit der Person direkt reden. |
| In einem Interview nennt jemand eine andere Person | Kommt vor | Claude soll daraus nichts machen, was auf diese Person zeigt; eine eigene Prüfung dafür gibt es nicht. Sieh auf `team.html` nach. |
| `pruefen.py` meldet „rot“ | Eine Regel ist verletzt, meist Datenschutz oder ein Zitat, das nicht wörtlich in der Quelle steht | Claude die Meldung zeigen und beheben lassen. Nicht mit roter Prüfung teilen. |
| `/puls-entscheiden` hält an | Begründung oder Ziel nennt eine Person oder Einzelrolle | Mit dem Team umformulieren, als Nachtrag mit Datum in `feedback.md` |
| Das Team findet sich in der Auswertung nicht wieder | Die Auswertung hat etwas falsch zusammengefasst, oder eine Quelle fehlte | Unter „Zur Auswertung“ in `feedback.md` notieren. Es landet in `fragen.md`. |
