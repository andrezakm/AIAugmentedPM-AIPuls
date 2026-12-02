---
name: puls-runde
description: Wertet eine Runde des AI-Puls aus. Aufrufen mit der Rundennummer (z. B. „/puls-runde 02“), wenn die Eingänge der Runde in input/runde-NN/ liegen. Rechnet die Zahlen per Skript, ordnet Aussagen in die vier Raster, prüft die Vorschläge der Vorrunde und macht neue Vorschläge und einen Zielvorschlag. Setzt nie das Ziel.
disable-model-invocation: true
allowed-tools: Read, Write, Bash(python3 scripts/*), Bash(mkdir *)
---

Du wertest Runde `NN` des AI-Puls aus. Die Rundennummer steht im Aufruf. Fehlt sie, nimm die höchste Nummer in `input/`, für die es noch keine `runden/runde-NN/runde.json` gibt, und nenne sie.

**Grundsatz: Du hältst nie an.** Was fehlt, fehlt: Ein Kriterium ohne Daten ist „nicht messbar“. Was unklar ist, entscheidest du vorsichtig selbst und nennst die Annahme am Ende in einem Satz. Rückfragen gibt es nicht, außer eine Datei ist unlesbar.

Lies zuerst `CLAUDE.md`, `context/team.md`, `context/kriterien.md`, [schema.md](schema.md) und, ab Runde 2, `runden/runde-(NN-1)/runde.json`. Die Auswertungsregeln in `CLAUDE.md` gehen allem anderen vor.

## Schritt 1 · Eingänge prüfen

- Liste die Dateien in `input/runde-NN/` auf. Der Unterordner `vorbereitung/` wird nicht ausgewertet.
- Hat `kanal.csv` keine Spalte `typ`, verschlagworte jede Nachricht nach `vorlagen/kanal.md` und schreib die Datei mit der Spalte zurück. Nicht warten. Im Abschluss sagst du in einem Satz, dass du eingeordnet hast.
- Taucht in einem Eingang ein Kürzel auf, das nicht in `context/team.md` steht, lass die Zeile weg und nenne es im Abschluss.

## Schritt 2 · Zahlen rechnen

Führe `python3 scripts/zaehlen.py NN` aus. Übernimm `quellen`, `kriterien`, `ruecklauf`, `nutzung_nach_gruppe` und `kanal` unverändert aus `runden/runde-NN/zahlen.json`. Du rechnest keine Kriterienwerte selbst und änderst keine.

Ab Runde 2: Trag für jedes Kriterium `veraenderung` ein (Vergleich mit der Vorrunde, siehe Schema). Hat sich die `rechnung` gegenüber der Vorrunde geändert, setz `messung_geaendert` auf `true`.

## Schritt 3 · Aussagen ordnen

Geh jeden Text in den Eingängen durch: Umfrage-Freitexte, Interviews, Retro-Slot, Kanal, Stimmungs-Check-Texte.

1. Ordne jede Aussage einem der vier Raster zu (Sorgen, Probleme, Was funktioniert, Wünsche) oder keinem. Eine Aussage gehört in ein Raster, wenn ihr Wortlaut es trägt, nicht weil du einen Grund vermutest.
2. Fasse gleiche Aussagen zu einem Thema zusammen. Der Thementitel ist eine neutrale Umschreibung, nie ein Zitat und nie ein Name.
3. Zähle Nennungen, Personen und Gruppen nach `schema.md`. Sagt eine Person in mehreren Quellen dasselbe zum selben Ereignis oder Anliegen, gib diesen Belegen dasselbe `ereignis`: Sie zählen als eine Nennung. Schreib dann im Thema nichts, was nach mehreren Fällen klingt. Gruppen zählen Personen, stehen nur ab drei Personen, wenn keine Gruppe vollständig ist, und erscheinen nur auf der Teamleitungs-Seite. Ordne die Themen jedes Rasters nach Nennungen, bei Gleichstand nach Personen.
4. Jede Nennung bekommt einen Beleg: Quelle, Runde, Kürzel, wörtliches Zitat. Die Belege sieht nur die Teamleitung.
5. Zähle in den Freitexten positive, negative und neutrale Äußerungen zur Arbeit mit AI und vermerke, welche Texte du wie gezählt hast (`stimmung.texte`).
6. **Gelöst:** Stand ein Thema einer früheren Runde unter Sorgen oder Problemen, gibt es jetzt einen Beleg, dass es nicht mehr besteht, und keinen Gegenbeleg in dieser Runde, trag es unter `geloest` ein. Eine Verbesserung ist kein „gelöst“. Im Zweifel nicht gelöst.

## Schritt 4 · Hypothesen

Wo Zahl und Worte nicht zusammenpassen, wo etwas auffällig still ist oder wo du einen Zusammenhang vermutest, schreib eine Hypothese: was du beobachtest (mit Zahl oder Beleg), was die Hypothese ist, wie das Team sie prüfen kann. Keine Aussage über Gefühle oder Motive, die nicht in einer Quelle steht. Kein Vergleich von Gruppen nach Werten („mehr als“, „weniger als“). Beachte die Datenschutzregeln in `CLAUDE.md`, Regel 7: keine Einzelrollen, keine Gruppenwerte, die für alle gleich sind.

## Schritt 5 · Rückblick (ab Runde 2)

Hatte sich das Team in der Vorrunde etwas vorgenommen (`ziel` der Vorrunde), schreib `vorhaben_rueckblick` (siehe Schema): Hat sich dazu etwas getan, mit einem Satz und Beleg. Fehlt das Vorhaben, entfällt das.

Für jeden Vorschlag der Vorrunde, auch ohne Entscheidung:
- Wurde er umgesetzt? Beleg aus den Eingängen dieser Runde.
- Hat sich sein Kriterium bewegt? Vorher, nachher, `bewegt`.
- Einordnung in einem Satz. Eine Bewegung beweist nicht, dass der Vorschlag sie verursacht hat. Sag das, wenn es mehrere mögliche Ursachen gibt.

## Schritt 6 · Vorschläge und Zielvorschlag

- Zwei oder drei Vorschläge. Titel höchstens zwölf Wörter, Beschreibung höchstens zwei Sätze. Jeder nennt genau ein Kriterium und die Annahme, wie er es bewegt. Jeder liegt im Einflussbereich des Teams: Das Team kann ihn ohne Freigabe von oben umsetzen. Schreib in `einflussbereich`, warum.
- Ein Vorschlag darf eine Hypothese prüfen.
- Ein Zielvorschlag: Wie könnte das Ziel des Teams für die nächsten Runden lauten? Ab Runde 2 bezogen auf das aktuelle Ziel: beibehalten, ergänzen oder ersetzen.
- `entscheidung` bleibt `null`, `ziel` bleibt `null`. Was das Team sich vornimmt, kommt später aus dem Report.
- `frage`: eine Frage fürs Gespräch im Team, höchstens 20 Wörter, aus dem auffälligsten Befund. Sie steht auf der Team-Seite, also gilt Regel 7.

## Schritt 7 · Zusammenfassung

Schreib `tldr`: zwei oder drei kurze Sätze, je höchstens 25 Wörter, zu den wichtigsten Entwicklungen dieser Runde, vor allem qualitativ. Was hat sich verschoben, was ist neu, was ist verschwunden, wo hakt es? Keine Wiederholung der Zahlen, die schon im Monitoring stehen.

- Jeder Satz nennt in `grundlage` die IDs, auf die er sich stützt: Themen (`S`, `P`, `F`, `W`), Hypothesen (`H`), Vorschläge (`V`), Rückblick (`V` der Vorrunde) oder Kriterien (`nutzung`, `austausch`, `zuversicht`, `klarheit`). Nur IDs, die es in dieser Runde gibt.
- Ein Satz behauptet nicht mehr, als seine Grundlage trägt.
- Geht ein Satz über die Daten hinaus, setz `vermutung` auf `true` und formuliere ihn als Vermutung.
- Keine Namen, Kürzel, Zitate, keine Einzelrollen. Die Zusammenfassung steht auf der Team-Seite.

## Schritt 8 · Schreiben

1. `runden/runde-NN/runde.json` nach [schema.md](schema.md), mit `blick_von_aussen` als leerer Liste.
2. **Blick von außen.** Starte den Agenten `teamentwickler` (`.claude/agents/teamentwickler.md`) mit der Rundennummer. Er bekommt die Runden nur über `python3 scripts/ohne_belege.py --vor-entscheidung NN`, also ohne Belege, ohne Gruppenwerte an Themen und ohne die Entscheidungen dieser Runde, die es noch nicht gibt. Er antwortet mit drei Vorschlägen als JSON. Übernimm sie unverändert als `blick_von_aussen` in `runde.json`. Formuliere sie nicht um: Es ist ein zweiter Blick, nicht deiner. Meldet `pruefen.py` zu AK-16 einen Fehler oder verstößt ein Vorschlag gegen Regel 7, starte den Agenten noch einmal und nenne ihm die Stelle.
3. `runden/runde-NN/auswertung.md`: dieselbe Auswertung lesbar, mit allen Belegen und dem Blick von außen. Gliederung: Zusammenfassung · Blick von außen · Quellen · Kriterien · Raster · Gelöst · Hypothesen · Rückblick · Vorschläge · Zielvorschlag.
4. Führe `python3 scripts/seiten.py`, `python3 scripts/seiten_einfach.py` und `python3 scripts/pruefen.py` aus. Rot bei AK-02 oder AK-07 (Datenschutz): in `runde.json` umformulieren und erneut prüfen. Anderes Rot: einmal beheben, wenn es schnell geht, sonst im Abschluss nennen und weitermachen.

## Schritt 9 · Abschluss

Sag der Teamleitung in höchstens drei Sätzen, was die Runde zeigt und welche Annahmen du getroffen hast. Keine Anleitung, was sie als Nächstes tun soll: Das zeigt der Report.
