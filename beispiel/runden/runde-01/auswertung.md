# Auswertung Runde 1 · Bestandsaufnahme

Zeitraum: 2. bis 13. November 2026. Nur für die Teamleitung: enthält Kürzel und wörtliche Zitate.

## Zusammenfassung

- Am häufigsten genannt ist die Unsicherheit, welche Daten in AI-Werkzeuge dürfen; in einzelnen Fällen wurde AI deswegen nicht genutzt oder Zusammenhang weggelassen. (Grundlage: P1-1, H1-1)
- Gut funktioniert AI dort, wo sie bei Fehlersuche und Refactoring zuarbeitet oder einen ersten Entwurf liefert, zugleich brauchen Ergebnisse oft viel Nacharbeit. (Grundlage: F1-1, F1-2, F1-3, P1-2)
- Viele Wünsche richten sich an das Team selbst: gemeinsame Absprachen, Beispiele von anderen und offen darüber reden, was nicht klappt. (Grundlage: W1-2, W1-3, W1-4)
- Für Fragen gibt es bisher keinen gemeinsamen Ort; ob ein solcher Ort genutzt würde, ist eine Vermutung, die der Kanal in Runde 2 zeigen kann. (Grundlage: P1-4, H1-3; Vermutung)

## Blick von außen

Drei Ideen des Agenten `teamentwickler`, unverändert übernommen. Er kannte nur, was die Team-Seite zeigt.

1. **Gemeinsam festhalten, wofür ihr AI nehmt und wofür nicht**  
   Was: Ihr könntet in einem Teammeeting zwei Spalten anlegen: Aufgaben, bei denen ihr AI nutzen wollt, und Aufgaben, die ihr bewusst ohne AI erledigt oder bei denen sie noch nicht reicht. Die Liste bleibt offen und darf sich in jeder Retro ändern.  
   Warum: In zwei Freitexten ist unklar, wie das Team zur Nutzung von AI steht (P1-3), und für einen Teil der Aufgaben reichen die Ergebnisse noch nicht (P1-2). Eine Liste an konkreten Aufgaben macht die Haltung des Teams vermutlich greifbarer als eine allgemeine Grundsatzfrage.  
   Grundlage: P1-3, P1-2
2. **Aufschreiben, wie ihr bei dem vorgeht, was schon klappt**  
   Was: Ihr könntet für Fehlersuche mit Refactoring und für erste Textentwürfe je eine kurze Notiz anlegen, wie ihr AI dabei Zusammenhang und Auftrag gebt. Diese Notizen könntet ihr eine Woche lang verwenden und danach ergänzen.  
   Warum: Fehlersuche und Refactoring sowie erste Textentwürfe sind die Aufgaben, bei denen AI laut Runde 1 schon hilft (F1-1, F1-2). Wer dort anknüpft, baut auf vorhandener Erfahrung im Team auf, statt bei den Problemen anzufangen.  
   Grundlage: F1-1, F1-2
3. **Zwei, drei Prüfschritte für Code verabreden, an dem AI mitgearbeitet hat**  
   Was: Ihr könntet für Code, an dem AI mitgearbeitet hat, wenige gemeinsame Prüfschritte vor dem Review verabreden, etwa ob die verwendeten Bausteine im Code wirklich existieren. Nach zwei Wochen schaut ihr, ob die Schritte helfen oder stören.  
   Warum: Misstrauen gegenüber den Ergebnissen hält in einer Nennung von der Nutzung ab (S1-1), und Ergebnisse brauchen viel Nacharbeit (P1-2), bei der Arbeit am Code etwa wegen erfundener Bausteine (H1-2). Eine gemeinsame Prüfroutine könnte das Vertrauen von der einzelnen Person auf ein verabredetes Vorgehen verlagern; das ist eine Annahme.  
   Grundlage: S1-1, P1-2, H1-2

## Quellen

- Startumfrage: 6 von 6 Antworten
- Interview 1: 1 Gespräch
- Interview 2: 1 Gespräch
- Nutzungstabelle: 6 Personen, 10 Arbeitstage
- Der Unterordner `vorbereitung/` wurde nicht ausgewertet. Kein AI-Kanal, kein Retro-Slot, kein Stimmungs-Check in dieser Runde.

## Kriterien

Werte aus `scripts/zaehlen.py`, unverändert.

| Kriterium | Wert | Rechnung | Belege |
|---|---|---|---|
| Nutzung | 2,3 | 1 + 2 × Anteil aktiv + 2 × Anteil Skills oder Claude Code | 2 von 6 an mindestens 5 Tagen aktiv; 2 von 6 nutzen eigene Skills oder Claude Code |
| Austausch | nicht messbar | Kein AI-Kanal in dieser Runde | – |
| Zuversicht | 2,8 | Mittelwert Startumfrage F1 | Frage 1, Mittelwert 2,8 aus 6 Antworten |
| Klarheit | 2,8 | Mittelwert Startumfrage F2 | Frage 2, Mittelwert 2,8 aus 6 Antworten |

Erstmals gemessen; Austausch wird ab Runde 2 über den AI-Kanal messbar. Ab Runde 2 kommen Zuversicht und Klarheit aus Stimmungs-Check und Handzeichen (Messwechsel).

Nutzung nach Gruppe (aus `zahlen.json`): Entwicklung: 4 Personen, im Mittel 4,5 aktive Tage; Weitere: 2 Personen, im Mittel 3,5 aktive Tage. Ja-Nein-Werte (Skills oder Claude Code) nur für das ganze Team: 2 von 6.

**Stimmung in den Freitexten:** 1 positiv · 3 negativ · 2 neutral. Gezählt sind die sechs Freitexte zu Frage 1 der Startumfrage; sie fallen eher negativ aus, der Mittelwert knapp unter der Mitte, beides zeigt in dieselbe Richtung.

Gezählt wurden die Freitexte zu Frage 1 der Startumfrage, je Person ein Text; Texte mit positivem und einschränkendem Teil zählen als neutral:

- SM: neutral („Für Protokolle gut, aber ich weiß nicht, wie das Team damit umgeht.“)
- PO: negativ („Die Texte klingen alle gleich, ich schreibe vieles neu.“)
- DEV1: positiv („Claude Code spart mir beim Refactoring viel Zeit.“)
- DEV2: negativ („Manchmal erfindet es Funktionen, die es in unserer Bibliothek nicht gibt.“)
- DEV3: negativ („Ich nutze es kaum, weil ich dem Ergebnis nicht traue.“)
- QA: neutral („Für Testfälle hilfreich, für Randfälle noch nicht.“)

## Raster

### Sorgen

**S1-1 · Misstrauen gegenüber den Ergebnissen hält von der Nutzung ab**  
1 Nennungen, 1 Personen · Gruppen: nicht ausgewiesen

- DEV3, startumfrage: „Ich nutze es kaum, weil ich dem Ergebnis nicht traue.“

**S1-2 · Eine bestimmte Entscheidung soll bewusst nicht an AI gehen (betrifft eine Person, deshalb nicht genauer beschrieben)**  
1 Nennungen, 1 Personen · Gruppen: nicht ausgewiesen

- PO, interview-02: „Das ist meine Entscheidung, das soll keine Maschine machen.“

### Probleme

**P1-1 · Unklar, welche Daten in AI-Werkzeuge eingegeben werden dürfen**  
4 Nennungen, 4 Personen · Gruppen: nicht ausgewiesen

- SM, startumfrage: „Ob ich Retro-Notizen mit Namen hochladen darf.“
- PO, startumfrage: „Ich weiß nicht, welche Kundendaten in den Chat dürfen.“ · Ereignis `daten-chat`
- PO, interview-02: „Und ich weiß nicht, ob ich Kundennamen aus den Tickets reinkopieren darf, deshalb lasse ich sie raus, und dann fehlt der Zusammenhang.“ · Ereignis `daten-chat`
- DEV2, interview-01: „Da hängen echte Kundendaten dran, und ich wusste nicht, ob ich die Struktur überhaupt zeigen darf.“
- QA, startumfrage: „Darf ich echte Bestelldaten für Testfälle nehmen?“

**P1-2 · Ergebnisse brauchen viel Nacharbeit oder reichen für einen Teil der Aufgaben noch nicht**  
3 Nennungen, 3 Personen · Gruppen: Entwicklung 2, Weitere 1

- DEV2, startumfrage: „Manchmal erfindet es Funktionen, die es in unserer Bibliothek nicht gibt.“ · Ereignis `erfundene-methoden`
- DEV2, interview-01: „Schlecht ist, wenn es Methoden aus unserer Lagerbibliothek erfindet, die es gar nicht gibt. Das merke ich erst beim Kompilieren, und dann bin ich genervt.“ · Ereignis `erfundene-methoden`
- PO, startumfrage: „Die Texte klingen alle gleich, ich schreibe vieles neu.“ · Ereignis `nacharbeit-texte`
- PO, interview-02: „Aber der Ton passte nicht zu uns, ich habe fast alles umgeschrieben.“ · Ereignis `nacharbeit-texte`
- PO, interview-02: „Nicht gut ist, dass die Texte alle gleich klingen.“ · Ereignis `nacharbeit-texte`
- QA, startumfrage: „für Randfälle noch nicht“

**P1-3 · Unklar, wie das Team zur Nutzung von AI steht**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- SM, startumfrage: „aber ich weiß nicht, wie das Team damit umgeht.“
- DEV3, startumfrage: „Eigentlich klar, aber ich weiß nicht, ob das Team es will.“

**P1-4 · Für Fragen zur AI gibt es keinen gemeinsamen Ort**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- DEV2, interview-01: „Meistens niemanden. Ich probiere so lange, bis es geht. Es gibt ja noch keinen Ort, wo man so etwas fragt.“
- PO, interview-02: „Aber ich will ihn nicht ständig stören.“

**P1-5 · Unklar, ob das Team eigene Skills bauen darf**  
1 Nennungen, 1 Personen · Gruppen: nicht ausgewiesen

- DEV2, startumfrage: „Unklar, ob wir eigene Skills bauen dürfen.“

### Was funktioniert

**F1-1 · Fehler eingrenzen und Refactoring im Code**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- DEV1, startumfrage: „Claude Code spart mir beim Refactoring viel Zeit.“ · Ereignis `code`
- DEV1, startumfrage: „Refactoring, Tests, Code lesen.“ · Ereignis `code`
- DEV2, startumfrage: „Fehler suchen und Tests.“ · Ereignis `code`
- DEV2, interview-01: „Es hat die Stelle in zehn Minuten eingegrenzt. Allein hätte ich eher einen halben Tag gebraucht.“ · Ereignis `code`
- DEV2, interview-01: „Fehler eingrenzen und Tests schreiben klappt gut.“ · Ereignis `code`

**F1-2 · Erste Entwürfe für Texte als Ausgangspunkt**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- PO, startumfrage: „Erste Entwürfe für User Stories.“ · Ereignis `entwuerfe`
- PO, interview-02: „Die Struktur war gut, Akzeptanzkriterien auch.“ · Ereignis `entwuerfe`
- PO, interview-02: „Gut ist, dass ich nicht vor einem leeren Blatt sitze.“ · Ereignis `entwuerfe`
- SM, startumfrage: „Für Protokolle gut“ · Ereignis `protokolle`
- SM, startumfrage: „Protokolle und Agenden.“ · Ereignis `protokolle`

**F1-3 · Eine weitere Aufgabe, bei der AI hilft (betrifft eine Person, deshalb nicht genauer beschrieben)**  
1 Nennungen, 1 Personen · Gruppen: nicht ausgewiesen

- QA, startumfrage: „Für Testfälle hilfreich“ · Ereignis `testfaelle`
- QA, startumfrage: „Testfälle aus Akzeptanzkriterien ableiten.“ · Ereignis `testfaelle`

### Wünsche

**W1-1 · Eine verbindliche Regel zum Umgang mit Daten in AI-Werkzeugen**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- PO, interview-02: „Eine klare Regel, welche Daten in den Chat dürfen.“
- QA, startumfrage: „Eine klare Regel zu Testdaten.“

**W1-2 · Sehen, wie andere AI im Arbeitsalltag nutzen**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- PO, startumfrage: „Beispiele, wie andere POs das machen.“ · Ereignis `beispiele`
- PO, interview-02: „Und Beispiele, wie andere das machen, gerne auch aus anderen Teams.“ · Ereignis `beispiele`
- DEV3, startumfrage: „Jemand zeigt mir, wie er es im Alltag nutzt.“

**W1-3 · Offen teilen, was mit AI klappt und was nicht**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- SM, startumfrage: „Dass wir offen darüber reden, was klappt.“
- DEV2, interview-01: „Dass wir ruhig zeigen dürfen, was nicht geklappt hat. Das hilft mehr als die Erfolgsgeschichten.“

**W1-4 · Wenige gemeinsame Absprachen zum Umgang mit AI**  
2 Nennungen, 2 Personen · Gruppen: nicht ausgewiesen

- PO, interview-02: „Ich fände gut, wenn wir uns auf zwei, drei Dinge einigen, statt dass jeder für sich herumprobiert.“
- DEV1, startumfrage: „Eine gemeinsame Regel, wie wir AI-Code reviewen.“

**W1-5 · Zeit und eine klare Ansage, um eigene Skills auszuprobieren**  
2 Nennungen, 1 Personen · Gruppen: nicht ausgewiesen

- DEV2, startumfrage: „Zeit, um Skills auszuprobieren.“ · Ereignis `zeit-skills`
- DEV2, interview-01: „Ich hätte gern einen Nachmittag pro Sprint, um Skills auszuprobieren.“ · Ereignis `zeit-skills`
- DEV2, interview-01: „Und eine Ansage, ob wir eigene Skills für unsere Bibliothek bauen dürfen.“ · Ereignis `ansage-skills`

Hinweis zu P1-4: Im Interview mit dem Product Owner wird ein weiteres Kürzel als Ansprechperson genannt. Der Beleg zitiert nur den Teil ohne dieses Kürzel, weil die Aussage eine dritte Person betrifft, die sie nicht selbst gemacht hat.

Nicht zugeordnet: „Bei Produktionsdaten bin ich vorsichtig.“ (DEV1, Startumfrage F2) – der Wortlaut trägt weder eine Sorge noch eine Unklarheit eindeutig. „Fast gar nicht.“ (DEV3, F3) – Angabe zur Nutzung, keine Aussage für ein Raster.

## Gelöst

Keine Einträge (erste Runde).

## Hypothesen

**H1-1**  
Beobachtung: Das meistgenannte Problem ist die Unsicherheit, welche Daten in AI-Werkzeuge dürfen (P1-1, vier Personen); zwei Personen wünschen sich dazu eine klare Regel (W1-1). Klarheit liegt bei 2,8. In zwei Belegen wurde AI deswegen bei einer Aufgabe nicht genutzt oder Zusammenhang weggelassen.  
Hypothese: Die Unsicherheit über erlaubte Daten bremst die Nutzung bei Aufgaben, in denen echte Daten vorkommen, und drückt die Klarheit.  
Prüfung: Das Team hält in einer kurzen Absprache fest, was nach heutigem Stand geht und welche Fragen offen sind (V1-1). In Runde 2 zeigen Handzeichen und Kanal, ob die Klarheit steigt und ob weniger Erlaubnis-Fragen zu Daten kommen.

**H1-2**  
Beobachtung: In der Nutzungstabelle ist für niemanden im Team die Nutzung eigener Skills eingetragen. Ob das Team eigene Skills bauen darf, ist unklar (P1-5), Zeit zum Ausprobieren wird gewünscht (W1-5). Zugleich erfindet AI bei der Arbeit am Code Bausteine, die es nicht gibt (P1-2).  
Hypothese: Eigene Skills werden nicht genutzt, weil weder geklärt ist, ob sie erlaubt sind, noch Zeit dafür eingeplant ist; ein Skill mit Wissen über den eigenen Code könnte erfundene Bausteine seltener machen.  
Prüfung: Im Team klären, ob es für einen Skill im eigenen Repo eine Freigabe braucht. Wenn nicht, einen kleinen Skill ausprobieren und in der Retro berichten, ob weniger erfundene Bausteine auftreten.

**H1-3**  
Beobachtung: Für Fragen gibt es keinen gemeinsamen Ort (P1-4). Drei Wunsch-Themen zielen auf Austausch im Team: Beispiele sehen, offen über Fehlschläge reden, gemeinsame Absprachen (W1-2, W1-3, W1-4). Austausch ist in dieser Runde nicht messbar, weil es noch keinen Kanal gibt.  
Hypothese: Fragen zur AI werden derzeit allein gelöst oder nicht gestellt; ein gemeinsamer Ort würde genutzt, wenn dort auch Fehlschläge Platz haben.  
Prüfung: Mit dem Kanal ab Runde 2 zählen, wie viele Fragen, Antworten und Beispiele kommen und ob darunter auch Beispiele sind, die nicht geklappt haben.

**H1-4**  
Beobachtung: In zwei Freitexten zu Zuversicht und Klarheit geht es nicht darum, was erlaubt ist, sondern darum, wie das Team zur Nutzung von AI steht (P1-3).  
Hypothese: Ein Teil der niedrigen Klarheit betrifft nicht Regeln, sondern die offene Frage, ob das Team die Nutzung von AI überhaupt will.  
Prüfung: Im Retro-Slot kurz ansprechen, ob das Team die Nutzung von AI im Sprint will und wofür, und danach die Handzeichen zur Klarheit ansehen.

## Rückblick

Entfällt in Runde 1, es gibt keine Vorschläge einer Vorrunde.

## Vorschläge

**V1-1 · Eine Teamabsprache zu Daten in AI-Werkzeugen festhalten** (Kriterium: klarheit)  
In der nächsten Retro 15 Minuten: Das Team schreibt auf, welche Daten es nach heutigem Stand nicht in AI-Werkzeuge gibt, womit es stattdessen arbeitet (etwa ausgedachte oder unkenntlich gemachte Beispieldaten) und welche Fragen offen sind. Die Absprache liegt an einem Ort, den alle finden.  
Annahme: Wenn das Team eine gemeinsame, schriftliche Antwort auf die häufigste Unsicherheit hat, wissen mehr Personen, was sie dürfen, und die Klarheit steigt.  
Einflussbereich: Das Team legt nur fest, wie es selbst mit Daten umgeht, und bleibt dabei innerhalb dessen, was ohnehin gilt. Offene Fragen sammelt es nur; ihre Klärung ist nicht Teil des Vorschlags.  
Entscheidung: offen, setzt `/puls-entscheiden`.

**V1-2 · Den AI-Kanal mit einem Beispiel pro Person starten, auch mit Fehlschlägen** (Kriterium: austausch)  
Mit dem Start des AI-Kanals verabredet das Team, dass in den ersten zwei Wochen jede Person, die mag, ein Beispiel teilt: was sie mit AI versucht hat, was geklappt hat und was nicht. Fragen gehören ausdrücklich dazu.  
Annahme: Wenn ausdrücklich auch Fehlschläge und Fragen willkommen sind, teilen mehr Personen Beispiele und antworten einander, und der Austausch steigt.  
Einflussbereich: Der Kanal gehört dem Team, die Verabredung trifft das Team selbst. Teilnahme bleibt freiwillig.  
Entscheidung: offen, setzt `/puls-entscheiden`.

**V1-3 · Zehn Minuten Vorführen einer echten Aufgabe mit AI** (Kriterium: nutzung)  
Einmal im Sprint, etwa im Anschluss an ein Daily, zeigt eine Person zehn Minuten lang an einer echten Aufgabe aus dem Sprint, wie sie AI dabei einsetzt, mit allen Umwegen. Wer zeigt, wechselt und wird freiwillig vereinbart.  
Annahme: Wenn Personen sehen, wie andere AI an konkreten Aufgaben einsetzen, probieren sie es öfter selbst, und mehr Personen kommen auf mindestens fünf aktive Tage.  
Einflussbereich: Das Team gestaltet seine eigenen Termine. Es braucht keine neuen Werkzeuge und keine Freigabe.  
Entscheidung: offen, setzt `/puls-entscheiden`.

## Zielvorschlag

„Wir wissen, was wir mit AI dürfen, und teilen offen, was klappt und was nicht.“

Begründung: Die Unsicherheit über erlaubte Daten ist das meistgenannte Problem, die Klarheit liegt unter der Mitte. Viele Wünsche zielen auf Austausch im Team, und ab Runde 2 lässt sich der Austausch über den Kanal messen.

Das Ziel setzt das Team, festgehalten über `/puls-entscheiden 01`.
