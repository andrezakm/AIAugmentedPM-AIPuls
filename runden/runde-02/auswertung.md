# Auswertung Runde 2 · Regelrunde

Zeitraum: 2026-09-07 bis 2026-09-18. Erstellt mit `/puls-runde`, Entscheidungen mit `/puls-entscheiden`. Nur für die Teamleitung: enthält Kürzel und Zitate.

## Quellen

- Stimmungs-Check: 31 Antworten
- Retro-Slot: 15 Minuten, Transkript
- Nutzungstabelle: 8 Personen, 10 Arbeitstage
- AI-Kanal: 22 Beiträge
- Feedback des Teams: Notizen aus der Sprint-Planung

## Kriterien

| Kriterium | Wert | Veränderung | Belege |
|---|---|---|---|
| Zuversicht | 3,0 | 2,6 → 3,0 (steigt) | Mittelwert 3,0 aus 31 Antworten |
| Klarheit | 3,3 | 2,1 → 3,3 (steigt) | Handzeichen, Mittelwert 3,3 aus 8 Stimmen; 3 Erlaubnis-Fragen im Kanal |
| Nutzung im Alltag | 2,8 | 2,3 → 2,8 (steigt) | 4 von 8 an mindestens 5 Tagen aktiv; 3 von 8 nutzen eigene Skills oder Claude Code |
| Austausch | 3,0 | nicht messbar → 3,0 (erstmals gemessen) | 9 Beispiele und 7 Antworten, 2,0 pro Person |

Freitexte: 6 positiv, 6 negativ, 0 neutral. Mittelwert 3,0 und ausgeglichene Texte passen zusammen. Zuversicht und Klarheit werden ab dieser Runde aus anderen Quellen gemessen als in Runde 1 (Stimmungs-Check und Handzeichen statt Startumfrage). Der Anstieg gegenüber Runde 1 ist deshalb mit Vorsicht zu lesen.
Rücklauf Stimmungs-Check: 31 von 80 möglichen Antworten (39 %).

## Sorgen

**S2-1 · Fehler in erzeugtem Code werden übersehen** · 3 Nennungen (Entwicklung 3)
- DEV3, retro-slot: „das hätte in Produktion gehen können“
- DEV3, kanal: „Ging, aber den Rollback hat es vergessen.“
- DEV3, stimmung: „Migration ohne Rollback erzeugt, zum Glück gesehen.“


## Probleme

**P2-1 · Offene Fragen, was mit Daten erlaubt ist** · 5 Nennungen (Entwicklung 1, Produkt 1, Weitere 3)
- PM2, kanal: „Darf ich Support-Tickets mit Kundennamen in den Chat geben?“
- DEV2, kanal: „Dürfen wir Produktionslogs zum Debuggen verwenden, wenn wir die IDs entfernen?“
- DS, kanal: „Darf ich Screenshots aus Nutzertests verwenden, wenn keine Gesichter drauf sind?“
- DS, stimmung: „Unsicher, was ich mit Nutzertests darf.“
- DS, retro-slot: „Ich warte auf die Teamregel, vorher fasse ich Nutzertests nicht an.“

**P2-2 · Das Review von erzeugtem Code kostet viel Zeit** · 3 Nennungen (Entwicklung 3)
- DEV1, retro-slot: „Das Review von AI-Code dauert länger als bei Code von Menschen“
- DEV1, stimmung: „Review von AI-Code dauert ewig.“
- DEV1, stimmung: „Review kostet mehr Zeit, als die AI spart.“

**P2-3 · Ergebnisse sind generisch** · 3 Nennungen (Produkt 3)
- PM2, retro-slot: „Die Ergebnisse klingen wie aus einem Ratgeber.“
- PM2, stimmung: „Wieder generische Ergebnisse.“
- PM2, kanal: „Hat jemand eine Idee, wie man Ergebnisse weniger generisch bekommt?“

**P2-4 · Erzeugte Dokumentation braucht viel Nacharbeit** · 3 Nennungen (Entwicklung 3)
- DEV2, kanal: „Musste viel nacharbeiten, aber das Gerüst war da.“
- DEV2, retro-slot: „Die Doku war mehr Arbeit als gedacht.“
- DEV2, stimmung: „Viel Nacharbeit bei der Doku.“


## Was funktioniert

**F2-1 · Code und Fehlermeldungen erklären lassen** · 5 Nennungen (Entwicklung 3, Weitere 2)
- DEV2, kanal: „Fehlermeldung aus dem Log erklären lassen. Hat mir die richtige Stelle im Code gezeigt.“
- DEV2, stimmung: „Erklärung vom Log hat mich direkt zur Stelle geführt.“
- DEV1, kanal: „Die zweite Hälfte macht den Unterschied.“
- WS, stimmung: „Code erklären mit dem Tipp aus dem Kanal klappt.“
- WS, retro-slot: „Code erklären lassen, mit dem Tipp aus dem Kanal. Das hat geholfen.“

**F2-2 · Tests mit AI schreiben** · 4 Nennungen (Entwicklung 4)
- DEV1, kanal: „Tests für den Export-Service mit Claude Code geschrieben. 40 Minuten statt geschätzt zwei Stunden.“
- DEV1, stimmung: „Tests in der Hälfte der Zeit.“
- DEV3, kanal: „Hat beim ersten Mal gestimmt, Tests dazu auch.“
- DEV3, stimmung: „IBAN-Regex hat beim ersten Mal gestimmt.“

**F2-3 · Ticketbeschreibungen und Zusammenfassungen** · 4 Nennungen (Produkt 2, Weitere 2)
- PM1, kanal: „Ticketbeschreibung aus einer Slack-Diskussion zusammenfassen lassen. Spart mir jeden Morgen eine Viertelstunde.“
- PM1, retro-slot: „Das spart mir jeden Tag Zeit.“
- TL, kanal: „alte Notizen zusammenfassen lassen. Hat gut funktioniert.“
- TL, retro-slot: „Zusammenfassungen.“

**F2-4 · Muster in Interviewnotizen finden** · 2 Nennungen (Produkt 2)
- PM1, kanal: „Interviewnotizen ohne Namen in den Chat gegeben und nach Mustern gefragt.“
- PM1, stimmung: „Interviewmuster gefunden, eins war erfunden. Trotzdem hilfreich.“

**F2-5 · Der Kanal macht sichtbar, wer was ausprobiert** · 2 Nennungen (Weitere 2)
- TL, stimmung: „Kanal ist gestartet, gute Idee.“
- TL, retro-slot: „Ich sehe jetzt, wer was macht.“

**F2-6 · Der Entwurf der Teamregel klärt die meisten Datenfragen** · 1 Nennungen (Entwicklung 1)
- DEV2, retro-slot: „Für alles andere ist es jetzt klar.“


## Wünsche

**W2-1 · Abläufe Schritt für Schritt sehen, nicht nur Ergebnisse** · 2 Nennungen (Entwicklung 1, Produkt 1)
- PM2, retro-slot: „Ich würde gern mal sehen, wie jemand das Schritt für Schritt macht“
- DEV3, kanal: „Das will ich auch. Machst du das mit einem festen Prompt?“

**W2-2 · Beispiele für Arbeit außerhalb von Code** · 1 Nennungen (Weitere 1)
- DS, retro-slot: „Die Beispiele sind fast alle Code. Für mich ist da wenig dabei.“

## Gelöst

- Es gibt keine feste Stelle, an der man Fragen stellen kann (aus P1-4). Beleg: WS, retro-slot: „Code erklären lassen, mit dem Tipp aus dem Kanal. Das hat geholfen.“

## Hypothesen

**H2-1** · Beobachtung: 6 von 9 Beispielen im Kanal kommen aus der Entwicklung, 1 aus der Gruppe Weitere. Im Retro-Slot fällt der Satz, die Beispiele seien fast alle Code.
Hypothese: Die geteilten Beispiele passen kaum zur Arbeit außerhalb der Entwicklung. Deshalb wird dort weniger geteilt und weniger genutzt.
Prüfung: In der Pairing-Stunde gezielt Abläufe für Produkt und Design zeigen und in Runde 3 zählen, aus welchen Gruppen Beispiele kommen.

**H2-2** · Beobachtung: Zuversicht steigt auf 3,0, zugleich wird das Review von erzeugtem Code dreimal als Problem und das Übersehen von Fehlern dreimal als Sorge genannt.
Hypothese: Ein Teil der gewonnenen Zeit geht im Review verloren, weil es keine gemeinsame Art gibt, erzeugten Code zu prüfen.
Prüfung: Eine kurze Review-Checkliste ausprobieren und in Runde 3 zählen, ob Review und übersehene Fehler seltener genannt werden.

## Rückblick auf die Vorschläge der Vorrunde

- **V1-1 Einen offenen AI-Kanal eröffnen** (angenommen, umgesetzt): Austausch nicht messbar → 3,0, bewegt: nicht bewertbar. Austausch ist zum ersten Mal messbar. Ob er sich bewegt, zeigt erst Runde 3. Beleg: Kanal seit 7. September, 22 Beiträge (AI-Kanal).
- **V1-2 Eine Teamregel zu Daten auf einer Seite** (angenommen, umgesetzt): Klarheit 2,1 → 3,3, bewegt: ja. Klarheit ist deutlich gestiegen. Die Messung hat gewechselt, und drei Fragen sind noch offen. Beleg: Entwurf auf einer Seite, drei Fragen an die Datenschutzbeauftragte (Retro-Slot).
- **V1-3 Eine Pairing-Stunde pro Woche** (zurückgestellt, nicht umgesetzt): Nutzung im Alltag 2,3 → 2,8, bewegt: ja. Nutzung ist auch ohne Pairing gestiegen. In der Gruppe Weitere nutzt weiterhin niemand Skills oder Claude Code, und der Wunsch, Abläufe zu sehen, kommt wieder. Beleg: Zurückgestellt, keine Pairing-Stunde in dieser Runde (Retro-Slot).

## Vorschläge

**V2-1 · Pairing-Stunden für Produkt und Design** · Kriterium: Nutzung im Alltag
Wer einen Ablauf hat, der funktioniert, zeigt ihn einer Person aus einer anderen Gruppe eine Stunde lang Schritt für Schritt.
Annahme: Wer einen Ablauf einmal gesehen hat, nutzt AI an mehr Tagen und tiefer. Einflussbereich: Das Team verteilt seine Zeit selbst.
Entscheidung des Teams: angenommen. Je eine Stunde für zwei Personen aus Produkt und Design, dazu ein Austausch innerhalb von Produkt und Entwicklung.

**V2-2 · Eine Review-Checkliste für erzeugten Code** · Kriterium: Zuversicht
Die Entwicklung schreibt höchstens zehn Prüfpunkte für Code, den AI erzeugt hat, und nutzt sie zwei Wochen lang.
Annahme: Gemeinsame Prüfpunkte senken den Aufwand im Review und die Sorge, Fehler zu übersehen. Einflussbereich: Wie das Team reviewt, entscheidet es selbst.
Entscheidung des Teams: angenommen. Die Entwicklung schreibt sie in der nächsten Woche, höchstens zehn Punkte.

**V2-3 · Ein festes Format für Beispiele im Kanal** · Kriterium: Austausch
Jedes Beispiel nennt: Aufgabe, Ablauf, Zeit vorher und nachher, was schiefging.
Annahme: Mit einem Format fällt es leichter, ein Beispiel zu teilen und es zu übernehmen. Einflussbereich: Der Kanal gehört dem Team.
Entscheidung des Teams: abgelehnt. Der Kanal soll locker bleiben, sonst postet niemand mehr.

## Ziel

Zielvorschlag des Systems: Das Ziel beibehalten und ergänzen: Jede Rolle hat mindestens einen Ablauf mit AI, der im Alltag funktioniert. (Die Datenfragen sind fast geklärt, und im Kanal sieht man, wer was ausprobiert. Offen ist, dass die Beispiele fast nur aus der Entwicklung kommen.)

**Ziel des Teams** (entschieden am 2026-09-21, übernommen, Vorziel: ergänzt):

> Bis Anfang Oktober weiß jede und jeder im Team, was mit welchen Daten erlaubt ist. Und wir sehen voneinander, wer was ausprobiert. Neu: Jede Rolle hat mindestens einen Ablauf mit AI, der im Alltag funktioniert.
