# 01 · Anforderungen aus dem Abschluss-Workshop

Quelle: Transkript des Abschluss-Workshops von Kohorte 4 am 18. November 2026 (90 Minuten, eine Gruppe mit fünf Teilnehmenden). Das Transkript selbst liegt nicht in diesem Repo. Die Anforderungen sind umformuliert und ohne Namen. Der Workshop war so angelegt, dass die Gruppe Anforderungen formuliert und Markus sie baut, „wie eine LLM, die nachfragt“.

Der Workshop folgte dem goldenen Dreiklang des Kurses: erst beschreiben, wie ein gutes Ergebnis aussieht, dann den Kontext klären (statisch und dynamisch), dann Zwischenschritte festhalten.

Status je Anforderung: **klar** = in der Gruppe so benannt und nicht bestritten · **offen** = genannt, aber umstritten oder unbestimmt (siehe Unklarheiten).

---

## A · Zweck und Rahmen

| ID | Anforderung | Status |
|---|---|---|
| A-01 | Der AI-Puls macht laufend sichtbar, wo das eigene Team beim Thema AI steht. Er macht den eigenen Einflussbereich zu einem gemanagten System, statt „mal gucken, was passiert“. | klar |
| A-02 | Im Rahmen: das eigene, direkte Team. Gegenstand: Nutzung, Vorbehalte, Hindernisse, was schon funktioniert. | klar |
| A-03 | Nicht im Rahmen: Abteilung und Organisation, ein Zielbild von oben, eine große Change-Roadmap, Maßnahmen, die erst eine Erlaubnis von oben brauchen. | klar |
| A-04 | Das Thema ist AI im Team, nicht allgemeine Teamprobleme. „Adoption“ heißt nicht „alle an die Tastatur“: Es geht darum, was AI im Team besser machen könnte. Maßnahmen sind nicht vorgegeben, nur das Ziel. | klar |
| A-05 | Der Loop ist fest: Erfassen → Auswerten → Vorschlagen → Feedback → Ziel festhalten oder anpassen → nächste Runde. | klar |
| A-06 | Die Frequenz ist wählbar (wöchentlich oder zweiwöchentlich). Vorschlag aus der Gruppe: zweiwöchentlich. | klar |
| A-07 | Das Ziel setzt das Team. Das System schlägt Anpassungen vor, entscheiden tut das Team. Weil vielen unklar ist, was das Ziel sein soll, schlägt das System von sich aus Ziele vor. | klar |
| A-08 | Das System ist für das Thema AI gebaut, soll sich aber später für andere Ziele umbauen lassen. | klar (später) |

## B · Ergebnis: Was zeigt das Tool?

| ID | Anforderung | Status |
|---|---|---|
| B-01 | Zwei getrennte Ebenen. **Fortschritt:** laufende Experimente, was schon gelöst ist und läuft, was gelernt wurde. **Stimmung:** wie es dem Team damit geht. Beide können auseinanderfallen (viel Fortschritt, schlechte Stimmung und umgekehrt). | klar |
| B-02 | Inhaltliche Raster: Sorgen und Ängste · Probleme im Umgang · was gut funktioniert (Best Practices) · Wünsche. Themen werden danach priorisiert, wie oft sie genannt werden. Ziel ist, dass sich das Gewicht von Sorgen und Problemen zu funktionierenden Praktiken verschiebt. | klar |
| B-03 | Unterschiede nach Rollen erkennbar machen. | klar |
| B-04 | Eine Bewertung mit Kriterien (zum Beispiel Zuversicht), die jede Runde gleich gemessen wird. | offen (U-06) |
| B-05 | Jeder Vorschlag sagt, welches Kriterium er verbessern soll. In der nächsten Runde wird geprüft, ob diese Annahme gestimmt hat. | klar |
| B-06 | Verlauf: zu früheren Runden zurückspulen, sehen, was man sich damals vorgenommen hat, welche Vorschläge angegangen wurden und welche nicht. | klar |
| B-07 | Eine aggregierte Ansicht für alle im Team. Eine Detailansicht mit Einzelantworten nur eingeschränkt, damit ehrlich geantwortet wird. | klar, Umsetzung offen (U-05) |
| B-08 | Nachvollziehbarkeit: von einer Aussage im Bericht eine Ebene tiefer zur Quelle. In einer ersten Version verzichtbar, später gewünscht. | offen (U-07) |
| B-09 | Ein Chat im Tool, der den ganzen Kontext kennt. Fragen im Chat werden gesammelt: Was jemand nachfragen muss, war im Bericht nicht klar genug. Das ist ein Signal, das System zu verbessern. | klar, Umsetzung offen (U-02) |
| B-10 | Kein Ranking, kein Vergleich von Personen oder Teams. Gilt als Prüfkriterium. | klar |
| B-11 | Etwas Sichtbares, Spielerisches, das wächst (Ansporn, Fortschritt feiern). | offen (U-08) |
| B-12 | Eine eigene Fassung für die Führung (Unterstützung, Freigaben). | offen (U-04) |

## C · Datenquellen (Kontext)

| ID | Quelle | Status |
|---|---|---|
| C-01 | Strukturierte Umfrage ans Team: einmal zum Start als Bestandsaufnahme, danach nur bei Bedarf, nicht regelmäßig. Die Umfrage muss mitgebaut werden. | klar |
| C-02 | Fragen kombinieren immer einen Skalenwert mit einem Textfeld. So fällt auf, wenn Zahl und Worte nicht zusammenpassen. | klar |
| C-03 | Qualitative Interviews, ausgewertet über Transkripte. | klar |
| C-04 | Fester Slot von etwa 15 Minuten in einem bestehenden Termin (zum Beispiel der Retro), alle zwei Wochen, als Transkript. Kein eigenes Meeting. | klar |
| C-05 | Ein eigener, offener Kanal zum Thema AI (zum Beispiel in Slack), in dem Fragen, Erfahrungen und Experimente landen. Er ersetzt das „Tagebuch“, das in der Gruppe ebenfalls vorgeschlagen wurde. Kein Mitlesen anderer Kanäle, keine Direktnachrichten, keine E-Mails. | klar |
| C-06 | Nutzungsdaten aus den AI-Werkzeugen: wie oft, und wie tief (nur chatten, eigene Skills, Claude Code). | klar, Herkunft offen (U-03) |
| C-07 | Ein kurzes tägliches Pop-up mit einer Stimmungsfrage für Trends über die Zeit. | offen (U-01) |
| C-08 | Transparenz: Es muss für alle klar sein, welche Quellen ins System fließen. | klar |

## D · Auswertung (Regeln)

| ID | Regel | Status |
|---|---|---|
| D-01 | Ausgewertet wird nur, was dokumentiert ist: Aussagen, Verhalten, zählbare Sprachmuster. Kein „Lesen zwischen den Zeilen“. | klar |
| D-02 | Wo etwas unklar ist, macht das System eine Hypothese ausdrücklich und schlägt vor, wie man sie prüft, statt die Lücke mit einer Annahme zu füllen. | klar |
| D-03 | Stimmung wird über zählbare Muster bestimmt (positive und negative Äußerungen, Skalenwerte), nicht über Deutung. | klar |

## E · Vorgehen beim Bau

| ID | Anforderung | Status |
|---|---|---|
| E-01 | Erste Version, die Feedback der Gruppe ermöglicht. Keine Perfektion. Erster Test: Gibt es grundsätzliche Missverständnisse? | klar |
| E-02 | Den Bauweg dokumentieren, nachvollziehbar, aber nicht jeden Tastendruck. | klar |
| E-03 | Im Kurs-Verzeichnis bauen, damit Prinzipien und Vorgehen des Kurses gelten. | klar |
| E-04 | Ablauf: Transkript auswerten → Anforderungen und Unklarheiten → entscheiden → Spezifikation → Planung → erster Entwurf → Feedback. | klar |

---

## Unklarheiten

| ID | Frage | Warum offen | Vorschlag |
|---|---|---|---|
| U-01 | Tägliches Stimmungs-Pop-up: ja oder nein? | In der Gruppe umstritten. Dafür: Trends über die Zeit. Dagegen: Wer nichts sagt, sendet auch ein Signal, und das geht verloren, wenn man es erzwingt. Bei fünf Leuten fraglich. | Weglassen. Stimmung aus Retro-Slot, Kanal und Umfrage. |
| U-02 | Was ist das Tool technisch, und wie funktioniert der Chat? | Nie besprochen. Ein Chat in einer Webseite bräuchte eine bezahlte API. | Claude-Code-Projekt: Skills machen die Runde, das Ergebnis ist eine HTML-Seite. Der Chat ist Claude Code im selben Ordner, die Fragen landen in einer Datei. |
| U-03 | Woher kommen die Nutzungsdaten? | Jedes Werkzeug exportiert anders, oft nur für Admins. | Eine einfache Tabelle als Eingang, die man von Hand oder aus einem Export füllt. |
| U-04 | Gibt es eine Fassung für die Führung? | Widerspricht dem Rahmen (nur das eigene Team), wurde aber genannt. | Nicht in Version 1. |
| U-05 | Wie wird „Detailansicht nur eingeschränkt“ umgesetzt? | Ohne Server keine Logins. | Zwei Ausgaben: eine Team-Seite ohne Namen und Einzelzitate, eine private Seite für die Teamleitung. |
| U-06 | Welche Kriterien hat die Bewertung? | Es gibt keinen anerkannten Team-Maßstab. Die Skala aus der Entwicklung misst einzelne Personen. | Wenige eigene Kriterien, aus den Rastern abgeleitet (zum Beispiel Zuversicht, Nutzung im Alltag, Austausch). |
| U-07 | Drill-down zur Quelle in Version 1? | Als später benannt. | Ja, aber schlicht: Jede Aussage nennt Quelle und Runde. |
| U-08 | Spielerisches Element? | Einmal genannt, nicht vertieft. | Ein schlichtes Bild, das mit gelösten Themen wächst. Kein Punktesystem. |
| U-09 | Mit welchen Daten wird das Beispiel gebaut? | Es gibt kein echtes Team. | Ein erfundenes Team, wie im Workshop-Deck: Teamlead, zwei PMs, Designerin, drei Entwickler, Werkstudent. Drei Runden mit Beispieldaten. |

---

## F · Anforderungen aus der Prüfung des ersten Entwurfs

Quelle: Feedback von Markus zum ersten Entwurf, 2. Dezember 2026.

| ID | Anforderung | Status |
|---|---|---|
| F-01 | Ganz oben auf der Seite, vor allem anderen, steht ein Monitoring der Werte über die Zeit: je Kriterium eine Trendkurve über alle Runden. | klar |
| F-02 | Die Qualitätskriterien, die kein Skript prüfen kann, prüfen Prüf-Agenten. Sie stehen vor dem nächsten Bauschritt bereit, damit jede Iteration gleich geprüft wird. | klar |
| F-03 | Unter dem Monitoring steht für jede Runde eine kurze Zusammenfassung (TLDR) des Agenten zu den wichtigsten Entwicklungen, vor allem qualitativ. Jeder Satz verweist auf seine Grundlage, Vermutungen sind als solche gekennzeichnet (vereinbar mit D-01, D-02). | klar |
| F-04 | Vor den Details jeder Runde stehen drei Vorschläge, was das Team tun könnte. Sie kommen von einem eigenen Agenten, der als Teamentwickler von außen auf die Runde schaut. | klar |
