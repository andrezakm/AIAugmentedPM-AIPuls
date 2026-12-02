# Auswertung Runde 2 · Regelrunde

Zeitraum: 2026-09-07 bis 2026-09-18. Erstellt mit `/puls-runde`, Entscheidungen mit `/puls-entscheiden`. Nur für die Teamleitung: enthält Kürzel und Zitate.

## Zusammenfassung

- Der neue Kanal wird genutzt: Austausch ist zum ersten Mal messbar, 3 von 5 Fragen bekamen eine Antwort. · Grundlage: V1-1, austausch, H2-3
- Aus der allgemeinen Unsicherheit über Daten sind drei konkrete Fragen geworden, die bei der zuständigen Stelle liegen. · Grundlage: P2-1, F2-7, V1-2
- Neu ist der Zeitaufwand beim Prüfen von erzeugtem Code. Die Sorge, Fehler darin zu übersehen, bestand schon in Runde 1. · Grundlage: P2-2, S2-1, H2-2
- Was funktioniert, ist vor allem, Code und Fehlermeldungen erklären zu lassen. Das beschreiben drei Personen. · Grundlage: F2-1
- Zwei Drittel der geteilten Beispiele betreffen Code. Vermutlich fehlen passende Beispiele für andere Arbeit. (Vermutung) · Grundlage: H2-1, P2-5

## Blick von außen

Vom Agenten `teamentwickler`, unverändert übernommen.

**Offene Datenfragen an einer Stelle sammeln** · Ihr könntet die Erlaubnis-Fragen aus dem Kanal, die noch keine Antwort haben, zu den offenen Fragen auf den Entwurf der Teamregel schreiben, soweit sie dort noch fehlen. Kommt eine Antwort, tragt ihr sie dort ein.
Warum: Im Kanal blieben zwei Erlaubnis-Fragen offen, und drei Datenfragen liegen noch bei der zuständigen Stelle. Der Entwurf der Teamregel klärt schon viele Datenfragen und kann deshalb der Ort sein, an dem alle sehen, was geklärt ist und was noch offen ist. · Grundlage: H2-3, P2-1, F2-7

**Eine Reihenfolge für die Vorschläge festlegen** · Ihr könntet bei der Entscheidung über die Vorschläge dieser Runde festhalten, welcher zuerst drankommt und was ihr dafür in den nächsten zwei Wochen weglasst oder verschiebt. So bleibt sichtbar, warum etwas wartet.
Warum: In Runde 1 habt ihr die Pairing-Stunde zurückgestellt, weil sie neben den anderen Vorhaben zu viel gewesen wäre. In dieser Runde kommt sie in veränderter Form wieder, zusammen mit zwei weiteren Vorschlägen. · Grundlage: V1-3, V2-1

**Gelungene Anfragen als Vorlage nutzen** · Ihr könntet euch eine Stunde lang gemeinsam anschauen, wie Anfragen für Ticketbeschreibungen und Zusammenfassungen aussehen, die gut funktionieren, und daraus eine Vorlage für erzeugte Dokumentation ableiten. Die Vorlage nutzt ihr dann zwei Wochen lang.
Warum: Generische Ergebnisse mit viel Nacharbeit standen schon in Runde 1 unter den Problemen und kommen in dieser Runde wieder, auch bei erzeugter Dokumentation. Ticketbeschreibungen und Zusammenfassungen stehen dagegen unter „Was funktioniert“, deshalb setzt dieser Vorschlag anders als der Blick auf ein misslungenes Ergebnis aus Runde 1 bei dem an, was schon klappt. · Grundlage: P1-3, P2-3, P2-4, F2-2

## Quellen

- Stimmungs-Check: 31 Antworten
- Retro-Slot: 15 Minuten, Transkript
- Nutzungstabelle: 8 Personen, 10 Arbeitstage
- AI-Kanal: 22 Beiträge
- Feedback des Teams: Notizen aus der Sprint-Planung

## Kriterien

| Kriterium | Wert | Veränderung | Belege |
|---|---|---|---|
| Zuversicht | 3,0 | 2,6 → 3,0 (steigt, Messung geändert) | Mittelwert 3,0 aus 31 Antworten |
| Klarheit | 3,3 | 2,1 → 3,3 (steigt, Messung geändert) | Handzeichen, Mittelwert 3,3 aus 8 Stimmen; 3 Erlaubnis-Fragen im Kanal |
| Nutzung im Alltag | 2,8 | 2,3 → 2,8 (steigt) | 4 von 8 an mindestens 5 Tagen aktiv; 3 von 8 nutzen eigene Skills oder Claude Code |
| Austausch | 3,0 | nicht messbar → 3,0 (erstmals gemessen) | 9 Beispiele und 7 Antworten, 2,0 pro Person |

Freitexte: 6 positiv, 6 negativ, 0 neutral. Mittelwert 3,0 und ausgeglichene Texte passen zusammen. Zuversicht und Klarheit werden ab dieser Runde aus anderen Quellen gemessen als in Runde 1 (Stimmungs-Check und Handzeichen statt Startumfrage). Der Anstieg gegenüber Runde 1 ist deshalb mit Vorsicht zu lesen.
Rücklauf Stimmungs-Check: 31 von 80 möglichen Antworten (39 %).

## Sorgen

**S2-1 · Fehler in erzeugtem Code könnten übersehen werden** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV3, retro-slot: „das hätte in Produktion gehen können“
- DEV3, kanal: „Ging, aber den Rollback hat es vergessen.“
- DEV3, stimmung: „Migration ohne Rollback erzeugt, zum Glück gesehen.“


## Probleme

**P2-1 · Offene Fragen, was mit Daten erlaubt ist** · 3 Nennungen von 3 Personen (Entwicklung 1, Produkt 1, Weitere 1)
- PM2, kanal: „Darf ich Support-Tickets mit Kundennamen in den Chat geben?“
- DEV2, kanal: „Dürfen wir Produktionslogs zum Debuggen verwenden, wenn wir die IDs entfernen?“
- DS, kanal: „Darf ich Screenshots aus Nutzertests verwenden, wenn keine Gesichter drauf sind?“
- DS, stimmung: „Unsicher, was ich mit Nutzertests darf.“
- DS, retro-slot: „Ich warte auf die Teamregel, vorher fasse ich Nutzertests nicht an.“

**P2-2 · Das Review von erzeugtem Code kostet viel Zeit** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV1, retro-slot: „Das Review von AI-Code dauert länger als bei Code von Menschen“
- DEV1, stimmung: „Review von AI-Code dauert ewig.“
- DEV1, stimmung: „Review kostet mehr Zeit, als die AI spart.“

**P2-3 · Ergebnisse sind generisch** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- PM2, retro-slot: „Die Ergebnisse klingen wie aus einem Ratgeber.“
- PM2, stimmung: „Wieder generische Ergebnisse.“
- PM2, kanal: „Hat jemand eine Idee, wie man Ergebnisse weniger generisch bekommt?“

**P2-4 · Erzeugte Dokumentation braucht viel Nacharbeit** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV2, kanal: „Musste viel nacharbeiten, aber das Gerüst war da.“
- DEV2, retro-slot: „Die Doku war mehr Arbeit als gedacht.“
- DEV2, stimmung: „Viel Nacharbeit bei der Doku.“

**P2-5 · Die geteilten Beispiele passen nicht zu jeder Arbeit** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DS, retro-slot: „Die Beispiele sind fast alle Code. Für mich ist da wenig dabei.“


## Was funktioniert

**F2-1 · Code und Fehlermeldungen erklären lassen** · 3 Nennungen von 3 Personen (Entwicklung 2, Weitere 1)
- DEV2, kanal: „Fehlermeldung aus dem Log erklären lassen. Hat mir die richtige Stelle im Code gezeigt.“
- DEV2, stimmung: „Erklärung vom Log hat mich direkt zur Stelle geführt.“
- DEV1, kanal: „Die zweite Hälfte macht den Unterschied.“
- WS, stimmung: „Code erklären mit dem Tipp aus dem Kanal klappt.“
- WS, retro-slot: „Code erklären lassen, mit dem Tipp aus dem Kanal. Das hat geholfen.“

**F2-2 · Ticketbeschreibungen und Zusammenfassungen** · 2 Nennungen von 2 Personen (Gruppe nicht ausgewiesen)
- PM1, kanal: „Ticketbeschreibung aus einer Slack-Diskussion zusammenfassen lassen. Spart mir jeden Morgen eine Viertelstunde.“
- PM1, retro-slot: „Das spart mir jeden Tag Zeit.“
- TL, kanal: „alte Notizen zusammenfassen lassen. Hat gut funktioniert.“
- TL, retro-slot: „Zusammenfassungen.“

**F2-3 · Tests mit AI schreiben** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV1, kanal: „Tests für den Export-Service mit Claude Code geschrieben. 40 Minuten statt geschätzt zwei Stunden.“
- DEV1, stimmung: „Tests in der Hälfte der Zeit.“
- DEV1, retro-slot: „Tests und Review-Vorarbeit. Das läuft.“

**F2-4 · Validierungslogik erzeugen lassen** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV3, kanal: „Hat beim ersten Mal gestimmt, Tests dazu auch.“
- DEV3, stimmung: „IBAN-Regex hat beim ersten Mal gestimmt.“

**F2-5 · Muster in Interviewnotizen finden** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- PM1, kanal: „Interviewnotizen ohne Namen in den Chat gegeben und nach Mustern gefragt.“
- PM1, stimmung: „Interviewmuster gefunden, eins war erfunden. Trotzdem hilfreich.“

**F2-6 · Der Kanal macht sichtbar, wer was ausprobiert** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- TL, stimmung: „Kanal ist gestartet, gute Idee.“
- TL, retro-slot: „Ich sehe jetzt, wer was macht.“

**F2-7 · Der Entwurf der Teamregel klärt viele Datenfragen, drei sind noch offen** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- DEV2, retro-slot: „Für alles andere ist es jetzt klar.“


## Wünsche

**W2-1 · Abläufe Schritt für Schritt sehen, nicht nur Ergebnisse** · 1 Nennungen von 1 Person (Gruppe nicht ausgewiesen)
- PM2, retro-slot: „Ich würde gern mal sehen, wie jemand das Schritt für Schritt macht“

## Gelöst

Keine gelösten Themen in dieser Runde.

## Hypothesen

**H2-1** · Beobachtung: 6 von 9 Beispielen im Kanal betreffen Code. Eine Person sagt, für ihre Arbeit sei wenig dabei.
Hypothese: Für Arbeit ohne Code fehlen passende Beispiele.
Prüfung: In den Pairing-Stunden auch Abläufe ohne Code zeigen und in Runde 3 zählen, wie viele geteilte Beispiele Code betreffen und wie viele nicht.

**H2-2** · Beobachtung: Zuversicht steht bei 3,0, gemessen erstmals mit dem Stimmungs-Check. Eine Person beschreibt, dass das Review von erzeugtem Code viel Zeit kostet. Eine andere beschreibt einen vergessenen Rollback, der noch rechtzeitig auffiel.
Hypothese: Ein Teil der gewonnenen Zeit geht im Review verloren, weil es keine gemeinsame Art gibt, erzeugten Code zu prüfen.
Prüfung: Eine kurze Review-Checkliste ausprobieren und in Runde 3 zählen, wie oft das Review als Problem genannt wird und von wie vielen Personen.

**H2-3** · Beobachtung: Von 5 Fragen im Kanal wurden 3 beantwortet. Offen blieben zwei Erlaubnis-Fragen.
Hypothese: Der Kanal wird zur Anlaufstelle für Fragen. Ob damit das Problem gelöst ist, keine feste Stelle für Fragen zu haben, lässt sich noch nicht sagen.
Prüfung: In Runde 3 zählen, wie viele Fragen beantwortet werden und von wie vielen verschiedenen Personen.

## Rückblick auf die Vorschläge der Vorrunde

- **V1-1 Einen offenen AI-Kanal eröffnen** (angenommen, umgesetzt): Austausch nicht messbar → 3,0, bewegt: nicht bewertbar. Austausch ist zum ersten Mal messbar. Ob er sich bewegt, zeigt erst Runde 3. Beleg: Kanal seit 7. September, 22 Beiträge (AI-Kanal).
- **V1-2 Eine Teamregel zu Daten auf einer Seite** (angenommen, umgesetzt): Klarheit 2,1 → 3,3, bewegt: ja. Klarheit ist deutlich gestiegen, drei Fragen sind noch offen. Ob die Teamregel den Anstieg bewirkt hat, lässt sich wegen des Messwechsels nicht trennen. Beleg: Entwurf auf einer Seite, drei Fragen an die Datenschutzbeauftragte (Retro-Slot).
- **V1-3 Eine Pairing-Stunde pro Woche** (zurückgestellt, nicht umgesetzt): Nutzung im Alltag 2,3 → 2,8, bewegt: ja. Nutzung ist auch ohne Pairing gestiegen. Der Wunsch, Abläufe Schritt für Schritt zu sehen, kommt wieder. Beleg: Zurückgestellt, keine Pairing-Stunde in dieser Runde (Retro-Slot).

## Vorschläge

**V2-1 · Pairing-Stunden über Gruppen hinweg** · Kriterium: Nutzung im Alltag
Wer einen Ablauf hat, der funktioniert, zeigt ihn einer Person aus einer anderen Gruppe eine Stunde lang Schritt für Schritt.
Annahme: Wer einen Ablauf einmal gesehen hat, nutzt AI an mehr Tagen und tiefer. Einflussbereich: Das Team verteilt seine Zeit selbst.
Entscheidung des Teams: angenommen. Je eine Stunde, Schritt für Schritt, über Gruppen hinweg.

**V2-2 · Eine Review-Checkliste für erzeugten Code** · Kriterium: Zuversicht
Die Entwicklung schreibt höchstens zehn Prüfpunkte für Code, den AI erzeugt hat, und nutzt sie zwei Wochen lang.
Annahme: Gemeinsame Prüfpunkte senken den Aufwand im Review und die Sorge, Fehler zu übersehen. Einflussbereich: Wie das Team reviewt, entscheidet es selbst.
Entscheidung des Teams: angenommen. Die Entwicklung schreibt sie in der nächsten Woche, höchstens zehn Punkte.

**V2-3 · Ein festes Format für Beispiele im Kanal** · Kriterium: Austausch
Jedes Beispiel nennt: Aufgabe, Ablauf, Zeit vorher und nachher, was schiefging.
Annahme: Mit einem Format fällt es leichter, ein Beispiel zu teilen und es zu übernehmen. Einflussbereich: Der Kanal gehört dem Team.
Entscheidung des Teams: abgelehnt. Der Kanal soll locker bleiben, sonst postet niemand mehr.

## Ziel

Zielvorschlag des Systems: Das Ziel beibehalten und ergänzen: Jede Gruppe hat mindestens einen Ablauf mit AI, der im Alltag funktioniert. (Der Entwurf der Teamregel klärt viele Datenfragen, drei liegen bei der zuständigen Stelle. Im Kanal sieht man, wer was ausprobiert. Offen ist, dass zwei Drittel der geteilten Beispiele Code betreffen.)

**Ziel des Teams** (entschieden am 2026-09-22, übernommen, Vorziel: ergänzt):

> Bis Anfang Oktober weiß jede und jeder im Team, was mit welchen Daten erlaubt ist. Und wir sehen voneinander, wer was ausprobiert. Neu: Jede Gruppe hat mindestens einen Ablauf mit AI, der im Alltag funktioniert.
