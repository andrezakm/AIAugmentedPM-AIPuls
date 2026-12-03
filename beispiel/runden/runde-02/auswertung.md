# Auswertung Runde 2 · Regelrunde

Zeitraum: 16. bis 27. November 2026. Nur für die Teamleitung: enthält Kürzel und wörtliche Zitate.

## Zusammenfassung

- Der AI-Kanal ist in Gang gekommen: Dort wird geteilt, was klappt und was nicht, und für Fragen gibt es jetzt einen gemeinsamen Ort. (Grundlage: F2-2, V1-2, austausch)
- Neu ist ein gemeinsames Arbeiten an einer echten Aufgabe, bei dem eine Person einer anderen ihr Vorgehen mit AI gezeigt hat; es wird als hilfreich beschrieben, und das Nachmachen gelang. (Grundlage: F2-3, F2-1, H2-2)
- Die Datenfrage ist weiter offen, weil die vereinbarte Absprache auf eine Antwort von außen wartet. (Grundlage: P2-2, V1-1, H2-1)
- Unzuverlässige Ergebnisse wie erfundene Funktionen bleiben ein Hindernis, während Textentwürfe mit eigenen Beispielen weniger Nacharbeit brauchen. (Grundlage: P2-1, F2-4)
- Wünsche und Sorgen wurden in dieser Runde keine geäußert; vermutlich liegt das auch daran, dass die Quellen dieser Runde nicht danach fragen. (Grundlage: H2-3; Vermutung)

## Blick von außen

Drei Ideen des Agenten `teamentwickler`, unverändert übernommen. Er kannte nur, was die Team-Seite zeigt, ohne die Entscheidungen dieser Runde.

1. **Bei jedem angenommenen Vorschlag den ersten eigenen Schritt festhalten**  
   Was: Ihr könntet bei jedem Vorschlag, den ihr annehmt, noch in der Retro einen ersten Schritt mit Datum festhalten, der von niemandem außerhalb des Teams abhängt. In der nächsten Retro schaut ihr zuerst auf diese Schritte.  
   Warum: Die Datenabsprache aus V1-1 wurde angenommen, dann aber vertagt, weil sie an eine Antwort von außen gekoppelt war, und so blieb auch der Teil liegen, den das Team selbst festlegen kann (H2-1). Ein verabredeter erster Schritt im eigenen Einflussbereich macht solche Kopplungen vermutlich früher sichtbar.  
   Grundlage: V1-1, H2-1
2. **Eine Stunde zu zweit an einer echten Aufgabe arbeiten**  
   Was: Ihr könntet verabreden, dass sich in den nächsten zwei Wochen zwei Personen, die das möchten, eine Stunde lang gemeinsam an eine echte Aufgabe setzen und abwechselnd mit AI arbeiten. Anders als beim Vorführen vor allen kann die zuschauende Person direkt nachfragen und selbst ans Werkzeug.  
   Warum: Ein solches gemeinsames Arbeiten wurde in Runde 2 als hilfreich beschrieben (F2-3), und das Nachmachen beim Refactoring gelang (F2-1). H2-2 vermutet, dass Zeigen an einer echten Aufgabe die Schwelle stärker senkt als ein geschriebenes Beispiel, und zu zweit lässt sich das ohne gemeinsamen Termin für alle ausprobieren.  
   Grundlage: F2-3, F2-1, H2-2
3. **Eine Faustregel verabreden, wann ihr ohne AI weitermacht**  
   Was: Ihr könntet für Aufgaben, bei denen AI noch unzuverlässig ist, eine einfache gemeinsame Faustregel verabreden, etwa: nach zwei misslungenen Anläufen ohne AI weiter. Nach zwei Wochen schaut ihr in der Retro, ob die Regel Zeit spart oder zu früh abbricht.  
   Warum: Unzuverlässige Ergebnisse waren in Runde 1 ein Problem (P1-2) und stehen in Runde 2 weiter unter den Problemen (P2-1), während die Nutzung im Alltag deutlich gestiegen ist (nutzung). Mit mehr Nutzung trifft man vermutlich öfter auf solche Aufgaben, und eine gemeinsame Regel nimmt der einzelnen Person die Abwägung ab, wie lange sie es noch versucht; das ist eine Annahme.  
   Grundlage: P1-2, P2-1, nutzung

## Quellen

- Stimmungs-Check: 10 Antworten
- Retro-Slot: 15 Minuten, Transkript (27.11., 6 von 6 anwesend)
- Nutzungstabelle: 6 Personen, 10 Arbeitstage
- AI-Kanal: 10 Beiträge. Die Spalte `typ` fehlte im Export; `/puls-runde` hat verschlagwortet, die Teamleitung hat die Liste ohne Änderung bestätigt. Drei Grenzfälle: „Cool, zeigst du den mal?“ und „Danke für die Warnung.“ als `antwort`, die Warnung zum erfundenen Skill-Ergebnis als `beispiel`. Die beiden Antworten entscheiden mit über die Austausch-Stufe (1,3 statt 1,0 pro Person, Stufe 3 statt 2).
- Kein Unterordner `vorbereitung/`. Keine Startumfrage, keine Interviews in dieser Runde.

## Kriterien

Werte aus `scripts/zaehlen.py`, unverändert.

| Kriterium | Wert | Vorher | Richtung | Rechnung | Belege |
|---|---|---|---|---|---|
| Nutzung | 3,7 | 2,3 | steigt | 1 + 2 × Anteil aktiv + 2 × Anteil Skills oder Claude Code | 5 von 6 an mindestens 5 Tagen aktiv; 3 von 6 nutzen eigene Skills oder Claude Code |
| Austausch | 3,0 | nicht messbar | erstmals gemessen | Stufe nach Beispielen und Antworten pro Person | 6 Beispiele und 2 Antworten, 1,3 pro Person |
| Zuversicht | 3,3 | 2,8 | steigt (Messwechsel) | Mittelwert Stimmungs-Check | Mittelwert 3,3 aus 10 Antworten |
| Klarheit | 3,5 | 2,8 | steigt (Messwechsel) | Mittelwert Handzeichen | Mittelwert 3,5 aus 6 Stimmen; 1 Erlaubnis-Frage im Kanal |

Zuversicht und Klarheit kamen in Runde 1 aus der Startumfrage, jetzt aus Stimmungs-Check und Handzeichen (`messung_geaendert: true`). Der Vergleich ist mit Vorsicht zu lesen.

Rücklauf Stimmungs-Check: 10 von 60 möglichen Antworten (17 Prozent), 7 mit Text. Erstmals gemessen.

Nutzung nach Gruppe (aus `zahlen.json`): Entwicklung: 4 Personen, im Mittel 6,3 aktive Tage; Weitere: 2 Personen, im Mittel 5,0 aktive Tage. Ja-Nein-Werte (Skills oder Claude Code) nur für das ganze Team: 3 von 6.

Kanal: 10 Beiträge · 6 Beispiele · 2 Antworten · 0 Fragen · 1 Erlaubnis-Frage · 1 Sonstiges.

**Stimmung in den Freitexten:** 4 positiv · 2 negativ · 1 neutral. Gezählt sind die sieben Texte im Stimmungs-Check; Texte mit positivem und einschränkendem Teil zählen wie in Runde 1 als neutral.

- DEV1, 18.11.: positiv („Läuft.“)
- PO, 18.11.: positiv („Stories werden besser.“)
- QA, 19.11.: negativ („Datenfrage nervt.“)
- DEV3, 20.11.: positiv („Pairing hat geholfen.“)
- DEV2, 24.11.: negativ („Skill wackelt noch.“)
- QA, 25.11.: neutral („Testfälle gut, Daten unklar.“)
- DEV3, 26.11.: positiv („Traue dem Ergebnis mehr.“)

Mittelwert und Texte zeigen in dieselbe Richtung, stützen sich aber auf wenige Antworten (H2-4).

## Raster

### Sorgen

Keine Aussage in dieser Runde.

### Probleme

**P2-1 · Ergebnisse sind noch unzuverlässig oder reichen für einen Teil der Aufgaben noch nicht**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- DEV2, kanal: „Erster Skill für die Log-Auswertung, noch wackelig.“ (Ereignis: skill-unzuverlaessig)
- DEV2, kanal: „Skill hat eine Funktion erfunden, die es nicht gibt. Vorsicht.“ (Ereignis: skill-unzuverlaessig)
- DEV2, retro-slot: „Der Skill hat zweimal eine Funktion erfunden.“ (Ereignis: skill-unzuverlaessig)
- DEV2, stimmung: „Skill wackelt noch.“ (Ereignis: skill-unzuverlaessig)
- PO, retro-slot: „Für Release-Kommunikation passt es noch nicht.“ (Ereignis: release-kommunikation)

**P2-2 · Weiterhin unklar, welche Daten in AI-Werkzeuge eingegeben werden dürfen**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- QA, kanal: „Darf ich anonymisierte Bestelldaten für Testfälle nehmen?“ (Ereignis: daten)
- QA, retro-slot: „Die Frage zu echten Bestelldaten ist immer noch offen.“ (Ereignis: daten)
- QA, retro-slot: „Ich weiß immer noch nicht, welche Daten ich nehmen darf.“ (Ereignis: daten)
- QA, stimmung: „Datenfrage nervt.“ (Ereignis: daten)
- QA, stimmung: „Daten unklar“ (Ereignis: daten)

Nicht gezählt: Die Aussagen von SM und PO im Retro-Slot zur ausstehenden Antwort vom Datenschutz sind Statusmeldungen zu V1-1, keine eigene Unsicherheit. Sie stehen im Rückblick.

### Was funktioniert

**F2-1 · Refactoring mit Claude Code gelingt**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- DEV1, kanal: „Refactoring der Bestellmaske mit Claude Code, Tests vorher geschrieben. Lief sauber.“ (Ereignis: refactoring)
- DEV3, retro-slot: „Hat geklappt, beim zweiten Mal schon schneller.“ (Ereignis: refactoring)
- DEV3, retro-slot: „Ich traue dem Ergebnis mehr, wenn ich die Tests vorher habe.“ (Ereignis: refactoring)
- DEV3, stimmung: „Traue dem Ergebnis mehr.“ (Ereignis: refactoring)

**F2-2 · Der AI-Kanal macht sichtbar, was im Team mit AI klappt**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- SM, retro-slot: „Der Kanal läuft. Fast alle haben etwas geteilt.“ (Ereignis: kanal)
- SM, retro-slot: „Und ich sehe im Kanal, wer was macht.“ (Ereignis: kanal)
- DEV1, retro-slot: „Das Aufschreiben, was klappt, ist eigentlich der Kanal geworden.“ (Ereignis: kanal)
- DEV1, retro-slot: „Der Tipp mit den drei Beispiel-Stories war gut.“ (Ereignis: kanal)

**F2-3 · Sich an einer echten Aufgabe zeigen lassen, wie jemand anderes im Team mit AI arbeitet**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- DEV3, kanal: „Pairing mit DEV1 heute, Refactoring selbst gemacht.“ (Ereignis: pairing)
- DEV3, stimmung: „Pairing hat geholfen.“ (Ereignis: pairing)

Nicht gezählt: DEV1 im Retro-Slot („Ich habe DEV3 eine Stunde lang gezeigt …“) beschreibt das Vorgehen, bewertet es aber nicht als hilfreich.

**F2-4 · Textentwürfe passen besser, wenn eigene Beispiele mitgegeben werden**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- PO, kanal: „Tipp: drei echte Stories aus unserem Backlog als Beispiel mitgeben, dann passt der Ton.“ (Ereignis: beispiele-mitgeben)
- PO, retro-slot: „User Stories lasse ich mir jetzt mit drei Beispielen aus unserem Backlog vorschlagen. Weniger Nacharbeit.“ (Ereignis: beispiele-mitgeben)
- PO, stimmung: „Stories werden besser.“ (Ereignis: beispiele-mitgeben)

Der Titel nennt weder Stories noch Backlog, weil das auf eine Rolle mit nur einer Person zeigen würde.

**F2-5 · Eine weitere Aufgabe, bei der AI hilft (betrifft eine Person, deshalb nicht genauer beschrieben)**  
1 Nennung, 1 Person · Gruppen: nicht ausgewiesen

- QA, kanal: „Testfälle aus den Akzeptanzkriterien für den Versand erzeugt, zwei Randfälle selbst ergänzt.“ (Ereignis: testfaelle)
- QA, retro-slot: „Testfälle aus Akzeptanzkriterien laufen gut.“ (Ereignis: testfaelle)
- QA, stimmung: „Testfälle gut“ (Ereignis: testfaelle)

Nicht gezählt: SM im Retro-Slot („Agenden und Protokolle.“) nennt, was ausprobiert wurde, ohne es zu bewerten.

### Wünsche

Keine Aussage in dieser Runde. „Cool, zeigst du den mal?“ (DEV1, Kanal) ist eine Frage, kein Wunsch.

## Hinweis zur Seite: Testen kommt nicht vor

Das Team hat nach Runde 1 angemerkt, dass Testen kaum vorkommt, obwohl es viel mit AI testet (`fragen.md`, `input/runde-01/feedback.md`). In dieser Runde wiederholt DEV3 das im Retro-Slot unter „Offen“: „Die Seite fand ich gut, aber es stand nichts über Tests drauf.“ Diese Aussage betrifft die Seite, nicht die Arbeit mit AI, und steht deshalb in keinem Raster.

Die Ursache liegt in den Regeln, nicht im Zufall: Die Rolle Testerin hat nur eine Person. Nach `CLAUDE.md`, Regel 7, wird eine solche Rolle auch nicht als Arbeitsgebiet genannt, und `scripts/pruefen.py` meldet jedes Wort, das mit „Test“ beginnt, auf der Team-Seite als Fehler. Deshalb erscheinen Tests auch dort nicht im Thementitel, wo sie aus der Entwicklung kommen (F2-1: Tests vor dem Refactoring geschrieben, mehr Vertrauen ins Ergebnis). Die Auswertung umschreibt das nicht mit anderen Wörtern, weil eine Umschreibung genauso erkennbar wäre und nur die Prüfung umginge.

Zielkonflikt: Der Wunsch des Teams, Testen sichtbar zu machen, und der Schutz der Einzelrolle lassen sich unter den heutigen Regeln nicht zugleich erfüllen. Entscheiden kann das nur die Teamleitung: etwa ob Testen im Team ein gemeinsames Arbeitsgebiet ist, weil auch in der Entwicklung getestet wird, und ob die Person in der Rolle Testerin damit einverstanden ist. Dann wären `CLAUDE.md`, `context/team.md` und die Prüfung in `pruefen.py` anzupassen. Bis dahin stehen Tests nur in den Belegen auf der Teamleitungs-Seite.

## Gelöst

- **P1-4 · Für Fragen zur AI gibt es keinen gemeinsamen Ort**: gelöst. Beleg: SM, retro-slot, „Der Kanal läuft. Fast alle haben etwas geteilt.“ Im Kanal wurden auch Fragen gestellt; ein Gegenbeleg in dieser Runde fehlt.

Nicht gelöst:

- P1-1 (Daten): Gegenbeleg in P2-2.
- P1-2 (Nacharbeit, reicht noch nicht): Gegenbeleg in P2-1. Bei Textentwürfen gibt es eine Verbesserung (F2-4), das ist kein „gelöst“.
- S1-1 (Misstrauen): Verbesserung („Ich traue dem Ergebnis mehr, wenn ich die Tests vorher habe.“), kein Beleg, dass das Misstrauen nicht mehr besteht. Steht unter F2-1.
- P1-3, P1-5, S1-2: kein Beleg in dieser Runde. Bei P1-5 (ob eigene Skills erlaubt sind) wurde ein Skill gebaut; das zeigt nicht, dass die Frage geklärt ist.

## Hypothesen

**H2-1**  
Beobachtung: Die Klarheit liegt bei 3,5 (Runde 1: 2,8, damals aus der Startumfrage gemessen, daher nur mit Vorsicht vergleichbar). Zugleich steht im Kanal eine Erlaubnis-Frage, und die Frage, welche Daten in AI-Werkzeuge dürfen, ist weiter offen (P2-2). Die Datenabsprache aus V1-1 wurde nicht getroffen, weil das Team auf eine Antwort von außen wartet.  
Hypothese: Die gestiegene Klarheit betrifft eher das Wozu als das Dürfen; offen bleibt das Dürfen bei Aufgaben mit echten Daten. Weil das Team die eigene Absprache an die Antwort von außen gekoppelt hat, ist auch der Teil liegen geblieben, den es selbst festlegen kann.  
Prüfung: Das Team trifft eine vorläufige Absprache (V2-1). In Runde 3 zeigen Handzeichen und Erlaubnis-Fragen im Kanal, ob die Klarheit weiter steigt; im Retro-Slot kann das Team kurz sammeln, ob offene Punkte nur noch Daten betreffen.

**H2-2**  
Beobachtung: Ein gemeinsames Arbeiten an einer echten Aufgabe, bei dem eine Person einer anderen ihr Vorgehen gezeigt hat, wird als hilfreich beschrieben (F2-3), und das Nachmachen gelang (F2-1). Im Team nutzen jetzt 3 von 6 Personen eigene Skills oder Claude Code (Runde 1: 2 von 6), 5 von 6 sind an mindestens fünf Tagen aktiv (Runde 1: 2 von 6).  
Hypothese: Sich an einer echten Aufgabe zeigen zu lassen senkt die Schwelle, eine Arbeitsweise selbst auszuprobieren, stärker als ein geschriebenes Beispiel im Kanal.  
Prüfung: Mit dem Vorführen (V2-2) beobachten, ob nach einer Vorführung jemand die gezeigte Arbeitsweise selbst ausprobiert und im Kanal oder im Retro-Slot davon berichtet.

**H2-3**  
Beobachtung: In dieser Runde gibt es kein Thema unter Wünschen und keines unter Sorgen. Die fünf Wunsch-Themen aus Runde 1 kamen aus Startumfrage und Interviews; Retro-Slot und Stimmungs-Check fragen nicht ausdrücklich nach Wünschen oder Befürchtungen.  
Hypothese: Die Stille bei Wünschen und Sorgen hängt eher an den Fragen, die die Quellen dieser Runde stellen, als daran, dass es keine gibt.  
Prüfung: Im nächsten Retro-Slot in der Runde einmal zusätzlich fragen, was sich jemand für die Arbeit mit AI im Team wünscht oder was ihn daran beschäftigt. Bleibt es dann still, ist das ein Befund.

**H2-4**  
Beobachtung: Der Stimmungs-Check hat 10 von 60 möglichen Antworten, 7 davon mit Text. Mittelwert und Texte zeigen in dieselbe Richtung.  
Hypothese: Der Check wird gelegentlich statt täglich genutzt; der Mittelwert stützt sich auf wenige Antworten und kann deshalb von Runde zu Runde deutlich schwanken, ohne dass sich viel verändert hat.  
Prüfung: In Runde 3 den Rücklauf vergleichen; sinkt er, ist das selbst ein Befund. Ob eine tägliche Frage zum Team passt, kann das Team im Retro-Slot unter „Offen“ ansprechen.

## Rückblick

| Vorschlag | Entscheidung Runde 1 | Umgesetzt | Kriterium | Bewegt |
|---|---|---|---|---|
| V1-1 Eine Teamabsprache zu Daten in AI-Werkzeugen festhalten | angenommen | nein | Klarheit 2,8 → 3,5 | ja |
| V1-2 Den AI-Kanal mit einem Beispiel pro Person starten, auch mit Fehlschlägen | angenommen | ja | Austausch nicht messbar → 3,0 | nicht bewertbar |
| V1-3 Zehn Minuten Vorführen einer echten Aufgabe mit AI | zurückgestellt | nein | Nutzung 2,3 → 3,7 | ja |

**V1-1.** Beleg: SM, retro-slot: „Die Datenabsprache wollten wir heute machen. Die Antwort vom Datenschutz ist noch nicht da.“ PO, retro-slot: „Ich habe am 19. nachgefragt. Es heißt, Anfang Dezember.“ Einordnung: Die Klarheit ist gestiegen, obwohl die Absprache nicht getroffen wurde; die Bewegung geht also nicht auf diesen Vorschlag zurück und ist wegen des Messwechsels nur mit Vorsicht zu lesen. Anmerkung: Der Vorschlag sah vor, nur das eigene Vorgehen festzuhalten und offene Fragen zu sammeln; die Notiz im Feedback zu Runde 1 hat ihn an die Antwort vom Datenschutz gekoppelt.

**V1-2.** Beleg: Kanal ab 17.11. mit Einladung, auch Fehlschläge zu teilen (SM: „Hier gerne alles zu AI, auch was nicht geklappt hat.“); 6 Beispiele, darunter ein Fehlschlag (DEV2). SM, retro-slot: „Fast alle haben etwas geteilt.“ Einordnung: Austausch ist erstmals messbar, weil es den Kanal erst seit diesem Vorschlag gibt; eine Veränderung lässt sich deshalb noch nicht ablesen.

**V1-3.** Beleg: kein regelmäßiges Vorführen. DEV1, retro-slot: „Ich habe DEV3 eine Stunde lang gezeigt, wie ich Refactorings mit Claude Code mache.“ Einordnung: Die Nutzung ist deutlich gestiegen, ohne dass der Vorschlag umgesetzt wurde; mögliche Ursachen sind unter anderem der Kanal und das einmalige gemeinsame Arbeiten, das dem Vorschlag ähnelt, ohne es zu sein.

Aufgegriffene Idee aus dem Blick von außen in Runde 1 („Aufschreiben, wie ihr bei dem vorgeht, was schon klappt“): Laut DEV1 ist das Aufschreiben im Kanal aufgegangen („Das Aufschreiben, was klappt, ist eigentlich der Kanal geworden.“).

Ziel aus Runde 1 („Bis Ende November wissen wir, welche Daten in AI-Werkzeuge dürfen, und jede Person hat im Kanal mindestens ein Beispiel geteilt.“): Der Datenteil ist nicht erreicht. Beim Kanalteil haben laut Retro-Slot fast alle etwas geteilt. Ob das Ziel erreicht, beibehalten oder ersetzt wird, entscheidet `/puls-entscheiden`.

## Vorschläge

**V2-1 · Eine vorläufige Datenabsprache treffen, ohne auf die Antwort von außen zu warten** (Kriterium: Klarheit)  
In der nächsten Retro hält das Team in 15 Minuten fest, wie es bis zur Antwort von außen mit Daten umgeht: etwa nur ausgedachte oder vollständig unkenntlich gemachte Beispieldaten, keine echten Kundendaten. Dazu kommt eine Liste der offenen Fragen. Kommt die Antwort, passt das Team die Absprache an.  
Annahme: Wenn das Team eine schriftliche Zwischenantwort hat, die vorsichtiger ist als alles, was später erlaubt sein könnte, weiß jede Person, wie sie jetzt vorgehen kann, und die Klarheit steigt, ohne dass die Antwort von außen schon da sein muss.  
Einflussbereich: Das Team legt nur fest, wie es selbst vorsichtig mit Daten umgeht, bis die Klärung da ist. Die verbindliche Antwort bleibt dort, wo sie angefragt ist, und ist nicht Teil des Vorschlags.

**V2-2 · Zehn Minuten Vorführen einer echten Aufgabe, mit Themen aus dem Kanal** (Kriterium: Nutzung)  
Einmal im Sprint, etwa im Anschluss an ein Daily, zeigt eine Person zehn Minuten lang an einer echten Aufgabe, wie sie AI einsetzt, mit allen Umwegen. Das Thema kommt aus dem Kanal: ein Beispiel, zu dem jemand nachgefragt hat oder das andere nachmachen wollen. Wer zeigt, wechselt und wird freiwillig vereinbart.  
Annahme: Wenn Personen an einer echten Aufgabe sehen, wie andere AI einsetzen, probieren sie die Arbeitsweise öfter selbst aus, und mehr Personen nutzen eigene Skills oder Claude Code.  
Einflussbereich: Das Team gestaltet seine eigenen Termine. Es braucht keine neuen Werkzeuge und keine Freigabe. Der Vorschlag greift den zurückgestellten Vorschlag aus Runde 1 auf, dessen Bedingung, ein laufender Kanal, jetzt erfüllt ist.

**V2-3 · Auf geteilte Fehlschläge mit dem eigenen Umgang antworten** (Kriterium: Austausch)  
Wenn im Kanal jemand teilt, was nicht geklappt hat, antwortet, wer etwas Ähnliches erlebt hat, mit einem Satz dazu, wie er oder sie damit umgeht, etwa wie man erfundene Funktionen früh bemerkt. Wer nichts Ähnliches erlebt hat, muss nicht antworten.  
Annahme: Wenn auf Fehlschläge Erfahrungen statt nur Dank folgen, wird der Kanal zum Ort, an dem man voneinander lernt, und die Zahl der Antworten pro Person steigt.  
Einflussbereich: Der Kanal gehört dem Team, die Verabredung trifft das Team selbst. Antworten bleiben freiwillig.

## Zielvorschlag

„Bis die Antwort von außen da ist, arbeiten wir nach einer eigenen vorläufigen Datenabsprache, und wir zeigen uns gegenseitig an echten Aufgaben, wie wir AI nutzen.“

Begründung: Vorschlag: das aktuelle Ziel ersetzen. Seine Frist Ende November ist vorbei; der Datenteil hängt an einer Antwort, die das Team nicht beeinflussen kann, und lässt sich mit einer vorläufigen Absprache in den eigenen Einflussbereich holen. Der Kanalteil ist weitgehend erreicht, noch nicht von allen, und kann zum gegenseitigen Zeigen weiterwachsen, das in dieser Runde als hilfreich beschrieben wurde.
