# Auswertung Runde 3 · Regelrunde

Zeitraum: 30. November bis 11. Dezember 2026. Nur für die Teamleitung: enthält Kürzel und wörtliche Zitate.

## Zusammenfassung

- Die vorläufige Datenabsprache steht, wird genutzt und passt zur Antwort von außen; Fragen zu Daten werden jetzt im Team beantwortet, statt offen zu bleiben. (Grundlage: V2-1, F3-4, H3-3, klarheit)
- Beide verabredeten Vorführungen haben stattgefunden, und ein gezeigter Skill wurde von jemand anderem übernommen; geteilt wird bisher vor allem, was bei Aufgaben im Code hilft. (Grundlage: V2-2, F3-2, F3-3, H3-1)
- Neu ist die Erfahrung, dass eigener Kontext wie Konventionen oder Vorlagen die Ergebnisse passender macht, und dazu der Wunsch, solche Dateien an einer Stelle zu sammeln. (Grundlage: F3-1, W3-1)
- Auch bei Tests hilft AI inzwischen sichtbar: Beim Umbau von Code schlägt sie zusätzliche Tests für Randfälle vor. (Grundlage: F3-5)
- Es hakt bei einer Art von Texten und an der Zeit am Sprintende; ob dann auch der Kanal ruhiger wird, geben die Beiträge dieser Runde nicht her. (Grundlage: P3-1, P3-2, P3-3, H3-2)

## Blick von außen

Drei Ideen des Agenten `teamentwickler`, unverändert übernommen. Er kannte nur, was die Team-Seite zeigt, ohne die Entscheidungen dieser Runde.

1. **Bei zurückgestellten Vorschlägen festhalten, woran ihr merkt, dass sie wieder dran sind**  
   Was: Ihr könntet bei jedem Vorschlag, den ihr zurückstellt, in einem Satz festhalten, woran ihr merkt, dass er wieder dran ist, und diese Sätze in jeder Retro kurz ansehen. In Runde 2 kam schon die Idee, bei angenommenen Vorschlägen einen ersten Schritt festzuhalten; das hier ergänzt sie um die zurückgestellten.  
   Warum: V1-3 wurde mit einer klaren Bedingung zurückgestellt und als V2-2 umgesetzt, sobald der Kanal lief. Bei V2-3 lautete die Bedingung nur, erst zu schauen, ob der Kanal so weiterläuft, und laut Rückblick gab es dazu in dieser Runde keine Verabredung; eine genauere Bedingung macht vermutlich leichter sichtbar, wann ihr neu entscheiden könnt.  
   Grundlage: V1-3, V2-2, V2-3
2. **Die nächste Teamabsprache wieder als Entwurf mit Einwänden im Kanal entstehen lassen**  
   Was: Ihr könntet die nächste Absprache, die ihr trefft, so entstehen lassen wie die Datenabsprache: ein Entwurf im Kanal, Einwände bis zu einem festen Tag, danach gilt sie bis auf Weiteres. In der Retro danach schaut ihr, ob dieser Weg auch bei einem anderen Thema trägt.  
   Warum: Die Datenabsprache entstand aus einem Entwurf im Kanal mit der Bitte um Einwände und stand nach wenigen Tagen (V2-1), und der Umgang mit Daten wird seither in einer Nennung als entspannter beschrieben (F3-4). Eine Erlaubnis-Frage wurde noch am selben Tag mit dem Entwurf beantwortet (H3-3); dass eine schriftliche, vorläufige Fassung Fragen auch bei anderen Themen schneller beantwortbar macht, ist eine Annahme.  
   Grundlage: V2-1, F3-4, H3-3
3. **Beim Übernehmen eines geteilten Skills zurückmelden, was gepasst hat**  
   Was: Ihr könntet verabreden, dass, wer einen geteilten Skill oder eine Kontextdatei übernimmt, im Kanal kurz antwortet, was gepasst hat und was angepasst werden musste. Wer geteilt hat, entscheidet dann, ob die Datei ergänzt wird.  
   Warum: Ein geteilter Skill wurde bereits von jemand anderem übernommen und spart Zeit (F3-3), und eigener Kontext macht in drei Nennungen von drei Personen die Ergebnisse passender (F3-1). Der Austausch bleibt auf derselben Stufe (austausch); solche Rückmeldungen wären Antworten, die zugleich die gemeinsamen Dateien verbessern könnten, das ist eine Annahme.  
   Grundlage: F3-3, F3-1, austausch

## Quellen

- Stimmungs-Check: 14 Antworten
- Retro-Slot: 15 Minuten, Transkript (11.12., 6 von 6 anwesend)
- Nutzungstabelle: 6 Personen, 10 Arbeitstage
- AI-Kanal: 13 Beiträge. Die Spalte `typ` fehlte im Export; `/puls-runde` hat verschlagwortet, die Teamleitung hat die Liste ohne Änderung bestätigt. Grenzfälle: Die Zustimmung zum Entwurf der Datenabsprache (QA) und die Auskunft zur Erlaubnis-Frage (SM) zählen als `antwort`, der Hinweis auf den abgelegten Log-Skill (DEV2) und der Bericht zu den Release-Notizen (PO) als `beispiel`. Fallen zwei dieser vier weg, sinkt Austausch auf Stufe 2 (1,0 statt 1,3 pro Person). Nach oben kann die Stufe auch bei anderer Zuordnung nicht kippen (höchstens 11 Treffer, 1,8 pro Person).
- Kein Unterordner `vorbereitung/`. Keine Startumfrage, keine Interviews in dieser Runde.

## Kriterien

Werte aus `scripts/zaehlen.py`, unverändert. Die Rechnung ist bei allen vier Kriterien gleich wie in Runde 2 (`messung_geaendert: false`).

| Kriterium | Wert | Vorher | Richtung | Rechnung | Belege |
|---|---|---|---|---|---|
| Nutzung | 4,0 | 3,7 | steigt | 1 + 2 × Anteil aktiv + 2 × Anteil Skills oder Claude Code | 6 von 6 an mindestens 5 Tagen aktiv; 3 von 6 nutzen eigene Skills oder Claude Code |
| Austausch | 3,0 | 3,0 | gleich | Stufe nach Beispielen und Antworten pro Person | 4 Beispiele und 4 Antworten, 1,3 pro Person |
| Zuversicht | 3,7 | 3,3 | steigt | Mittelwert Stimmungs-Check | Mittelwert 3,7 aus 14 Antworten |
| Klarheit | 4,0 | 3,5 | steigt | Mittelwert Handzeichen | Mittelwert 4,0 aus 6 Stimmen; 1 Erlaubnis-Frage im Kanal |

Rücklauf Stimmungs-Check: 14 von 60 möglichen Antworten (23 Prozent, Runde 2: 17 Prozent), 9 mit Text.

Nutzung nach Gruppe (aus `zahlen.json`): Entwicklung: 4 Personen, im Mittel 7,8 aktive Tage; Weitere: 2 Personen, im Mittel 5,5 aktive Tage. Ja-Nein-Werte (Skills oder Claude Code) nur für das ganze Team: 3 von 6.

Kanal: 13 Beiträge · 4 Beispiele · 4 Antworten · 1 Frage · 1 Erlaubnis-Frage · 3 Sonstiges.

**Stimmung in den Freitexten:** 6 positiv · 3 negativ · 0 neutral. Gezählt sind die neun Texte im Stimmungs-Check. Texte ohne ausdrücklichen AI-Bezug zählen wie in Runde 2 als Antwort auf die Frage des Checks („Was war heute los?“).

- DEV1, 01.12.: positiv („Gut.“)
- QA, 02.12.: positiv („Datenfrage endlich geklärt.“)
- DEV2, 03.12.: positiv („Vorführung hat Spaß gemacht.“)
- DEV3, 03.12.: positiv („Log-Skill ist super.“)
- PO, 08.12.: negativ („Release-Notizen nerven.“)
- DEV3, 08.12.: negativ („Viel zu tun, kaum Zeit zum Ausprobieren.“)
- DEV2, 09.12.: negativ („Sprintende, wenig Luft.“)
- SM, 10.12.: positiv („Gute Stimmung im Kanal.“)
- QA, 10.12.: positiv („Testfälle-Runde lief gut.“)

Mittelwert und Texte zeigen in dieselbe Richtung.

## Raster

### Sorgen

Keine Aussage in dieser Runde.

### Probleme

**P3-1 · Für eine Art von Texten reichen die Ergebnisse weiterhin nicht (betrifft eine Person, deshalb nicht genauer beschrieben)**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- PO, kanal: „Release-Notizen klappen mit AI immer noch nicht. Zu glatt, zu lang.“ (Ereignis: release-notizen)
- PO, retro-slot: „Release-Notizen immer noch nicht.“ (Ereignis: release-notizen)
- PO, retro-slot: „Release-Notizen. Zu glatt.“ (Ereignis: release-notizen)
- PO, stimmung: „Release-Notizen nerven.“ (Ereignis: release-notizen)

**P3-2 · Am Sprintende fehlt Zeit, mit AI etwas auszuprobieren**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV3, retro-slot: „Ich hätte gern mehr ausprobiert, aber am Sprintende war keine Zeit.“ (Ereignis: zeit-ausprobieren)
- DEV3, stimmung: „Viel zu tun, kaum Zeit zum Ausprobieren.“ (Ereignis: zeit-ausprobieren)

Nicht gezählt: DEV2, stimmung: „Sprintende, wenig Luft.“ Der Wortlaut nennt weder AI noch Ausprobieren; der Text zählt nur in der Stimmung.

**P3-3 · Zum Sprintende wird im AI-Kanal weniger geteilt**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV2, retro-slot: „Zum Sprintende hin wird der Kanal ruhig.“ (Ereignis: kanal-sprintende)

Die Beiträge im Kanal stützen das in dieser Runde nicht (H3-2).

### Was funktioniert

**F3-1 · Eigener Kontext wie Konventionen oder frühere Texte als Vorlage macht die Ergebnisse passender**  
3 Nennungen, 3 Personen · Gruppen: Entwicklung 3

- DEV2, retro-slot: „Den Skill weiter ausgebaut, er erfindet kaum noch etwas, seit die Konventionen drinstehen.“ (Ereignis: konventionen)
- DEV2, kanal: „Eine CLAUDE.md im Repo mit den Konventionen. Ich teil meine.“ (Ereignis: konventionen)
- DEV3, retro-slot: „Und eine CLAUDE.md mit unseren Konventionen, das klappt jetzt viel besser.“ (Ereignis: claude-md)
- DEV1, kanal: „Gib ihm die letzten zwei Release-Notizen als Vorlage mit, hat bei mir für Changelogs geholfen.“ (Ereignis: vorlage)

**F3-2 · Das Vorführen einer echten Aufgabe läuft gut**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- DEV2, stimmung: „Vorführung hat Spaß gemacht.“ (Ereignis: vorfuehrung)
- QA, stimmung: „Testfälle-Runde lief gut.“ (Ereignis: vorfuehrung)
- QA, kanal: „Zwei haben gleich nachgefragt, wie ich die Randfälle prompte.“ (Ereignis: vorfuehrung)

Nicht gezählt: DEV2, kanal: „Danke fürs Zuschauen heute.“ und DEV2, retro-slot, zur Zahl der Vorführungen. Beides sind Statusmeldungen, sie stehen im Rückblick.

**F3-3 · Ein im Team geteilter Skill wird von jemand anderem übernommen und spart Zeit**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV3, kanal: „Hab den Log-Skill ausprobiert, hat mir eine halbe Stunde Suche gespart.“ (Ereignis: log-skill)
- DEV3, stimmung: „Log-Skill ist super.“ (Ereignis: log-skill)
- DEV3, retro-slot: „Den Log-Skill von DEV2.“ (Ereignis: log-skill)

**F3-4 · Mit der vorläufigen Datenabsprache ist der Umgang mit Daten entspannter**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- QA, kanal: „Passt für mich. Dann nehme ich für Testfälle nur noch ausgedachte Bestellungen.“ (Ereignis: datenabsprache)
- QA, retro-slot: „Seit der Absprache nehme ich nur ausgedachte Daten, das ist entspannter.“ (Ereignis: datenabsprache)
- QA, stimmung: „Datenfrage endlich geklärt.“ (Ereignis: datenabsprache)

Nicht gezählt: SM, retro-slot: „Wir behalten sie.“ und PO, kanal: „Einverstanden.“ Das sind Entscheidung und Zustimmung, keine Beschreibung als hilfreich. Sie stehen im Rückblick zu V2-1.

**F3-5 · Beim Umbau von Code schlägt AI zusätzliche Tests für Randfälle vor**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV1, kanal: „Claude Code hat beim Umbau der Lagerplatz-Logik zwei Tests vorgeschlagen, an die ich nicht gedacht hätte.“ (Ereignis: tests-umbau)
- DEV1, retro-slot: „Beim Umbau Tests vorschlagen lassen. Hat zwei Randfälle gefunden.“ (Ereignis: tests-umbau)

**F3-6 · Textentwürfe für eine Art von Aufgaben gelingen gut (betrifft eine Person, deshalb nicht genauer beschrieben)**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- PO, retro-slot: „Für Stories klappt es gut.“ (Ereignis: stories)

**F3-7 · Der AI-Kanal wird positiv beschrieben**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- SM, stimmung: „Gute Stimmung im Kanal.“ (Ereignis: kanal)

### Wünsche

**W3-1 · Eigene Skills und Kontextdateien an einer gemeinsamen Stelle sammeln**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV1, retro-slot: „Ich wünsche mir, dass wir die Skills und CLAUDE.md-Dateien an einer Stelle sammeln.“ (Ereignis: sammelstelle)

Nicht gezählt: DEV3, retro-slot: „Ich hätte gern mehr ausprobiert …“ steht unter P3-2. Es beschreibt, was gefehlt hat, und schlägt nichts vor.

### Ohne Raster

- PO, kanal: „Darf ich Ticket-Texte reinkopieren, wenn ich die Namen vorher rausnehme?“ Das ist eine Erlaubnis-Frage, kein Wunsch. Sie zählt bei der Klarheit und ist Gegenbeleg unter „Gelöst“.
- DEV3, kanal: „Wie bekommt ihr Claude Code dazu, sich an unsere Namenskonventionen zu halten?“ Eine Frage, am selben Tag beantwortet (F3-1).
- SM, kanal und retro-slot, zu Entwurf, Antwort vom Datenschutz und ersten Schritten. Das sind Statusmeldungen, sie stehen im Rückblick.

## Gelöst

In dieser Runde ist kein Thema gelöst.

- P2-2 und P1-1 (Daten): Ein Beleg spricht für „gelöst“ (QA, stimmung: „Datenfrage endlich geklärt.“; SM, kanal: „Antwort vom Datenschutz ist da … Unsere Absprache passt dazu.“). Dagegen steht in derselben Runde PO, kanal, 02.12.: „Darf ich Ticket-Texte reinkopieren, wenn ich die Namen vorher rausnehme?“ Die Frage wurde zwar am selben Tag nach dem Entwurf beantwortet, kam aber auf die Liste der offenen Fragen. Ob diese Liste mit der Antwort von außen leer ist, steht in keinem Eingang. Im Zweifel nicht gelöst. Die Verbesserung steht unter F3-4, die Prüfung unter H3-3.
- P2-1 und P1-2 (unzuverlässige Ergebnisse): Verbesserung („er erfindet kaum noch etwas“, F3-1), aber kein „gelöst“, und P3-1 ist ein Gegenbeleg.
- P1-5 (ob eigene Skills erlaubt sind): Ein Skill liegt jetzt im Repo, das zeigt aber nicht, dass die Frage geklärt ist.
- S1-1, S1-2, P1-3: kein Beleg in dieser Runde.

## Hypothesen

**H3-1**  
Beobachtung: Beide Vorführungen haben stattgefunden (F3-2), und ein gezeigter Skill wurde von jemand anderem übernommen (F3-3). Alle geteilten Skills und Kontextdateien dieser Runde betreffen Arbeit im Code-Repository (F3-1, F3-3, W3-1). Die Zahl der Personen, die eigene Skills oder Claude Code nutzen, bleibt bei 3 von 6, während jetzt 6 von 6 an mindestens fünf Tagen aktiv sind.  
Hypothese: Vorführungen und geteilte Skills verbreiten Arbeitsweisen bisher vor allem bei Aufgaben im Code. Für Aufgaben außerhalb des Codes gibt es noch kein geteiltes Beispiel eines eigenen Skills, deshalb ändert sich die Zahl der Personen mit eigenen Skills oder Claude Code nicht.  
Prüfung: In einer der nächsten Vorführungen einen Skill für eine wiederkehrende Aufgabe außerhalb des Codes gemeinsam anlegen (V3-2) und in Runde 4 sehen, ob jemand ihn nutzt und ob sich die Zahl in der Nutzungstabelle bewegt.

**H3-2**  
Beobachtung: Im Retro-Slot wird beschrieben, dass der Kanal zum Sprintende ruhiger wird (P3-3), und am Sprintende fehlte Zeit zum Ausprobieren (P3-2). Im Kanal stehen aber 7 der 13 Beiträge in der zweiten Woche der Runde, darunter 4 der 8 Beispiele und Antworten, 3 Beiträge allein am letzten Tag vor dem Retro-Slot.  
Hypothese: Knapp wird am Sprintende eher die Zeit zum Ausprobieren als der Austausch im Kanal. Die Beobachtung, dass der Kanal ruhig wird, bezieht sich vielleicht auf andere Tage oder auf frühere Sprints als die Zahlen dieser Runde.  
Prüfung: Im nächsten Retro-Slot kurz die Beiträge der letzten Sprintwoche ansehen und fragen, was mit ruhig gemeint war. Bestätigt sich nur der Zeitmangel, betrifft er das Ausprobieren und nicht den Kanal.

**H3-3**  
Beobachtung: Die Klarheit liegt bei 4,0 (Runde 2: 3,5). Die vorläufige Datenabsprache steht seit Anfang der Runde, die Antwort von außen bestätigt sie (V2-1). Im Kanal gab es in dieser Runde eine Erlaubnis-Frage zu Daten; sie wurde noch am selben Tag mit dem Entwurf der Absprache beantwortet und in die Liste der offenen Fragen aufgenommen.  
Hypothese: Mit einer schriftlichen Absprache werden Fragen zu Daten im Team beantwortet, statt offen zu bleiben. Ob die Datenfrage damit erledigt ist, lässt sich erst sagen, wenn auch die Liste der offenen Fragen leer ist und keine neuen Erlaubnis-Fragen kommen.  
Prüfung: Im nächsten Retro-Slot die Liste der offenen Fragen durchgehen: Was ist mit der Antwort von außen beantwortet, was bleibt? In Runde 4 auf Erlaubnis-Fragen zu Daten im Kanal achten.

## Rückblick

| Vorschlag | Entscheidung Runde 2 | Umgesetzt | Kriterium | Bewegt |
|---|---|---|---|---|
| V2-1 Eine vorläufige Datenabsprache treffen, ohne auf die Antwort von außen zu warten | angenommen | ja | Klarheit 3,5 → 4,0 | ja |
| V2-2 Zehn Minuten Vorführen einer echten Aufgabe, mit Themen aus dem Kanal | angenommen | ja | Nutzung 3,7 → 4,0 | ja |
| V2-3 Auf geteilte Fehlschläge mit dem eigenen Umgang antworten | zurückgestellt | nein | Austausch 3,0 → 3,0 | nein |

**V2-1.** Beleg: SM, kanal, 01.12.: Entwurf mit „Einwände bis Donnerstag?“. SM, retro-slot: „Die vorläufige Absprache steht seit dem 4. Am 9. kam die Antwort vom Datenschutz, sie passt dazu. Wir behalten sie.“ Einordnung: Die Klarheit ist gestiegen, seit die Absprache steht; im selben Zeitraum kam aber auch die Antwort von außen, beides kann zur Bewegung beigetragen haben.

**V2-2.** Beleg: DEV2, retro-slot: „Vorführungen gab es zwei, meine am 3. und die zu Testfällen am 10.“ DEV3, kanal, 04.12.: „Hab den Log-Skill ausprobiert, hat mir eine halbe Stunde Suche gespart.“ QA, kanal, 10.12.: „Zwei haben gleich nachgefragt, wie ich die Randfälle prompte.“ Einordnung: Der Wert ist gestiegen, weil jetzt alle an mindestens fünf Tagen aktiv sind; die Zahl der Personen mit eigenen Skills oder Claude Code, auf die die Annahme des Vorschlags zielte, ist gleich geblieben (H3-1). Nach H2-2 sollte sich zeigen, ob nach einer Vorführung jemand die gezeigte Arbeitsweise selbst ausprobiert: Das ist einmal belegt (F3-3).

**V2-3.** Beleg: keine Verabredung. PO, kanal, 08.12., teilt einen Fehlschlag; DEV1 antwortet am selben Tag mit dem eigenen Vorgehen („Gib ihm die letzten zwei Release-Notizen als Vorlage mit …“). Einordnung: Austausch bleibt auf derselben Stufe; die eine Antwort auf einen Fehlschlag kam ohne Verabredung zustande und sagt nichts darüber, was der Vorschlag bewirkt hätte.

Aufgegriffene Idee aus dem Blick von außen in Runde 2 („Bei jedem angenommenen Vorschlag den ersten eigenen Schritt festhalten“): SM, retro-slot: „Erste Schritte mit Datum haben wir beim letzten Mal aufgeschrieben. Beide waren erledigt, bevor die Retro kam.“

Ziel aus Runde 2 („Bis Mitte Dezember arbeiten wir nach einer eigenen vorläufigen Datenabsprache, und zweimal hat jemand an einer echten Aufgabe gezeigt, wie er AI nutzt.“): Beide Teile sind nach den Eingängen erfüllt. Die Absprache gilt seit dem 4.12., Vorführungen gab es am 3.12. und am 10.12. Ob das Ziel als erreicht gilt, entscheidet `/puls-entscheiden`.

## Vorschläge

**V3-1 · Skills und Kontextdateien an einer Stelle im Repo sammeln und im Kanal ankündigen** (Kriterium: Austausch)  
Das Team legt im eigenen Repo einen Ort fest, an dem eigene Skills und Dateien mit Konventionen liegen, mit je einer Zeile, wofür sie gut sind. Wer etwas dort ablegt oder verbessert, schreibt im AI-Kanal einen Satz dazu, wofür er oder sie es nutzt.  
Annahme: Wenn jede neue oder verbesserte Datei mit einem kurzen Beispiel im Kanal angekündigt wird, kommen mehr geteilte Beispiele und Antworten zusammen, und der Austausch steigt.  
Einflussbereich: Das Repo und der Kanal gehören dem Team. Ein Ordner und eine Verabredung brauchen keine Freigabe. Der Vorschlag greift einen Wunsch aus dieser Runde auf.

**V3-2 · In einer Vorführung einen Skill für eine Aufgabe außerhalb des Codes gemeinsam anlegen** (Kriterium: Nutzung)  
Eine der nächsten Vorführungen nimmt eine wiederkehrende Aufgabe außerhalb des Codes, etwa eine Textart, bei der die Ergebnisse noch nicht reichen. Das Team legt dabei gemeinsam einen kleinen Skill oder eine Vorlage mit eigenen Beispielen an, so wie es bei den Konventionen im Code geholfen hat.  
Annahme: Wenn es ein gezeigtes Beispiel eines eigenen Skills auch außerhalb des Codes gibt, nutzen mehr Personen eigene Skills, und die Nutzung steigt.  
Einflussbereich: Vorführungen sind bereits verabredet, und eigene Skills im Repo baut das Team schon. Es braucht keine neuen Werkzeuge und keine Freigabe. Der Vorschlag prüft H3-1.

**V3-3 · Zeit zum Ausprobieren in die erste Sprintwoche legen** (Kriterium: Zuversicht)  
In der Sprintplanung vereinbart das Team ein kleines Zeitfenster, in dem jede Person, die möchte, etwas mit AI ausprobiert, und legt es in die erste Woche statt ans Sprintende. Was dabei herauskommt, kann im Kanal oder in der nächsten Vorführung landen.  
Annahme: Wenn das Ausprobieren nicht in die knappe Zeit am Sprintende fällt, kommen weniger Tage, an denen es aus Zeitmangel ausfällt, und die Zuversicht im Stimmungs-Check steigt.  
Einflussbereich: Das Team plant seinen Sprint selbst. Ein kleines Zeitfenster für die eigene Arbeitsweise braucht keine Freigabe von außen.

## Zielvorschlag

„Wir arbeiten weiter nach unserer Datenabsprache, sammeln unsere Skills und Kontextdateien an einer Stelle, und bis Ende Januar gibt es mindestens einen eigenen Skill für eine Aufgabe außerhalb des Codes.“

Begründung: Vorschlag: das aktuelle Ziel ersetzen, weil es erreicht ist. Die vorläufige Datenabsprache steht und wird nach der Antwort von außen beibehalten, und zweimal hat jemand an einer echten Aufgabe gezeigt, wie er AI nutzt. Die Absprache bleibt als Grundlage stehen; neu kommen der Wunsch nach einer gemeinsamen Stelle für Skills und der Schritt über Aufgaben im Code hinaus dazu (W3-1, H3-1).
