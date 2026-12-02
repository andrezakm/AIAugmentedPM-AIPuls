# Prüfbericht Iteration 1 · Ausgangsstand

Datum: 2. Dezember 2026 · geprüft: erster Entwurf (Commit 5f3d4fd) · Prüfer: `pruefer-auswertung`, `pruefer-nutzung`
Gekürzt auf Urteil und Befunde. Kürzel beziehen sich auf das erfundene Beispielteam.

## Urteil

| Kriterium | Urteil |
|---|---|
| AK-03 (Rest) Kein Ranking in Worten | nicht bestanden |
| AK-07 Keine Deutung ohne Quelle | Mängel |
| AK-10 Chat | Mängel |
| AK-11 Einflussbereich | bestanden |
| AK-13 README | Mängel |
| AK-14 Monitoring | nicht bestanden (erwartet, noch nicht gebaut) |
| Lesbarkeit | Mängel |

## Befunde der Schwere hoch und mittel

| Nr | AK | Schwere | Befund | Maßnahme |
|---|---|---|---|---|
| A1 | AK-03 | hoch | „Im Team gibt es nur eine Designerin“ steht auf der Team-Seite (V3-2). | Neu formuliert. Neue Regel: Systemtexte nennen keine Rolle, die nur eine Person hat. |
| A2 | AK-03 | mittel | „Design“ in Systemtexten meint eine einzige Person (P3-1, W3-1, V3-1, V2-1, H2-1, H3-3). | Neutral formuliert. Prüfung im Skript ergänzt. |
| A3 | AK-03 | mittel | „In der Gruppe Weitere nutzt niemand Skills“: Haben alle in einer Gruppe denselben Wert, ist jeder Einzelwert bekannt. | Neue Regel: Gruppenwerte 0 oder voll werden nicht ausgewiesen, weder im Text noch in der Tabelle. |
| A4 | AK-03 | mittel | H2-1 vergleicht Gruppen nach Werten. | Ohne Vergleich formuliert. |
| A5 | AK-03 | mittel | H3-3 schreibt alle Probleme einer Gruppe zu, die von zwei Personen stammen. | Ohne Gruppe formuliert. |
| A6 | AK-07 | mittel | S2-1 und H2-2: Drei Nennungen einer Person zu einem Ereignis als dreifache Sorge gezählt. Der Fehler wurde bemerkt. | Thema abgeschwächt. Neu: Zahl der Personen je Thema wird ausgewiesen. |
| A7 | AK-07 | mittel | Zielvorschlag Runde 3 sagt „erreicht“, die eigene Begründung widerspricht. | „Weitgehend erreicht, offen ist …“ |
| A8 | AK-07 | mittel | Runde 2: „Datenfragen fast geklärt“, obwohl sie das häufigste Problem der Runde sind. | Korrigiert. |
| A9 | AK-07 | mittel | „Keine feste Stelle für Fragen“ als gelöst geführt, Gegenbeleg in derselben Runde. | Nicht mehr gelöst, stattdessen Hypothese mit Zählung. |
| A10 | AK-07 | mittel | „Review kostet viel Zeit“ als gelöst geführt, Beleg zeigt nur Verbesserung. | Nicht mehr gelöst. |
| A11 | AK-07 | mittel | Zwei Belege zu Validierungslogik unter „Tests schreiben“. | Eigenes Thema. |
| A12 | AK-07 | mittel | „Weniger Angst“ unter „Fragen im Kanal stellen“. | Herausgenommen. |
| N1 | AK-14 | hoch | Kein Monitoring, keine Trendkurve. | Gebaut. |
| N2 | AK-14 | mittel | `pruefen.py` prüft AK-14 nicht. | Prüfung ergänzt. |
| N3 | Lesbarkeit | hoch | Wie A1. | Wie A1. |
| N4 | Lesbarkeit | mittel | Tabellen auf Handybreite: wichtigste Spalten außerhalb des Bildes. | Unter 640 px als gestapelte Karten. |
| N8 | AK-13 | mittel | Keine Vorlage für `feedback.md`. | `vorlagen/feedback.md`. `/puls-runde` legt das Feedback vorausgefüllt an. |
| N9 | AK-13 | mittel | Feedback nutzt IDs, die die Team-Seite nicht zeigt. | Feedback nennt Vorschläge mit Titel, `/puls-entscheiden` ordnet über den Titel zu. |
| N12 | AK-10 | mittel | `/puls-frage` darf in `input/` lesen. | Auf `runden/` und `context/` beschränkt. |
| N13 | AK-10 | mittel | Keine Antwortformel für Ranking-Fragen, Ranking über Hypothesen möglich. | Formel ergänzt, auch für die Teamleitung. |

## Befunde der Schwere niedrig

A13 bis A21 und N5 bis N7, N10, N11, N14: Zuordnungen einzelner Belege, Formulierungen in Zielbox und Legende, Messwechsel an der Karte, Hinweise in README und Skills. Alle umgesetzt außer A21 (Fallback bei V3-2), der als Satz in der Beschreibung ergänzt wurde.
