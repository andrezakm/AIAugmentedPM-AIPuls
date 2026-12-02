---
name: puls-runde
description: Wertet eine Runde des AI-Puls aus. Aufrufen mit der Rundennummer (z. B. „/puls-runde 02“), wenn die Eingänge der Runde in input/runde-NN/ liegen. Rechnet die Zahlen per Skript, ordnet Aussagen in die vier Raster, prüft die Vorschläge der Vorrunde und macht neue Vorschläge und einen Zielvorschlag. Setzt nie das Ziel.
disable-model-invocation: true
allowed-tools: Read, Write, Bash(python3 scripts/*), Bash(mkdir *)
---

Du wertest Runde `NN` des AI-Puls aus. Die Rundennummer steht im Aufruf. Fehlt sie, nimm die höchste Nummer in `input/`, für die es noch keine `runden/runde-NN/runde.json` gibt, und nenne sie.

Lies zuerst `CLAUDE.md`, `context/team.md`, `context/kriterien.md`, [schema.md](schema.md) und, ab Runde 2, `runden/runde-(NN-1)/runde.json`. Die Auswertungsregeln in `CLAUDE.md` gehen allem anderen vor.

## Schritt 1 · Eingänge prüfen

- Liste die Dateien in `input/runde-NN/` auf.
- Hat `kanal.csv` keine Spalte `typ`, verschlagworte jede Nachricht nach `vorlagen/kanal.md`, schreib die Datei mit der Spalte zurück und zeig der Teamleitung die Liste. Warte auf ihr Okay.
- Taucht in einem Eingang ein Kürzel auf, das nicht in `context/team.md` steht, frag nach.

## Schritt 2 · Zahlen rechnen

Führe `python3 scripts/zaehlen.py NN` aus. Übernimm `quellen`, `kriterien`, `ruecklauf`, `nutzung_nach_gruppe` und `kanal` unverändert aus `runden/runde-NN/zahlen.json`. Du rechnest keine Kriterienwerte selbst und änderst keine.

Ab Runde 2: Trag für jedes Kriterium `veraenderung` ein (Vergleich mit der Vorrunde, siehe Schema).

## Schritt 3 · Aussagen ordnen

Geh jeden Text in den Eingängen durch: Umfrage-Freitexte, Interviews, Retro-Slot, Kanal, Stimmungs-Check-Texte.

1. Ordne jede Aussage einem der vier Raster zu (Sorgen, Probleme, Was funktioniert, Wünsche) oder keinem. Eine Aussage gehört in ein Raster, wenn ihr Wortlaut es trägt, nicht weil du einen Grund vermutest.
2. Fasse gleiche Aussagen zu einem Thema zusammen. Der Thementitel ist eine neutrale Umschreibung, nie ein Zitat und nie ein Name.
3. Zähle Nennungen und Gruppen. Ordne die Themen jedes Rasters nach Nennungen.
4. Jede Nennung bekommt einen Beleg: Quelle, Runde, Kürzel, wörtliches Zitat. Die Belege sieht nur die Teamleitung.
5. Zähle in den Freitexten positive, negative und neutrale Äußerungen zur Arbeit mit AI und vermerke, welche Texte du wie gezählt hast (`stimmung.texte`).
6. **Gelöst:** Stand ein Thema der Vorrunde unter Sorgen oder Problemen und gibt es jetzt einen Beleg, dass es nicht mehr besteht, trag es unter `geloest` ein.

## Schritt 4 · Hypothesen

Wo Zahl und Worte nicht zusammenpassen, wo eine Gruppe auffällig still ist oder wo du einen Zusammenhang vermutest, schreib eine Hypothese: was du beobachtest (mit Zahl oder Beleg), was die Hypothese ist, wie das Team sie prüfen kann. Keine Aussage über Gefühle oder Motive, die nicht in einer Quelle steht.

## Schritt 5 · Rückblick (ab Runde 2)

Für **jeden** Vorschlag der Vorrunde, auch die abgelehnten und zurückgestellten:
- Wurde er umgesetzt? Beleg aus den Eingängen dieser Runde.
- Hat sich sein Kriterium bewegt? Vorher, nachher, `bewegt`.
- Einordnung in einem Satz. Eine Bewegung beweist nicht, dass der Vorschlag sie verursacht hat. Sag das, wenn es mehrere mögliche Ursachen gibt.

## Schritt 6 · Vorschläge und Zielvorschlag

- Zwei bis vier Vorschläge. Jeder nennt genau ein Kriterium und die Annahme, wie er es bewegt. Jeder liegt im Einflussbereich des Teams: Das Team kann ihn ohne Freigabe von oben umsetzen. Schreib in `einflussbereich`, warum.
- Ein Vorschlag darf eine Hypothese prüfen.
- Ein Zielvorschlag: Wie könnte das Ziel des Teams für die nächsten Runden lauten? Ab Runde 2 bezogen auf das aktuelle Ziel: beibehalten, ergänzen oder ersetzen.
- `entscheidung` bleibt `null`, `ziel` bleibt `null`. Beides setzt nur `/puls-entscheiden`.

## Schritt 7 · Schreiben

1. `runden/runde-NN/runde.json` nach [schema.md](schema.md).
2. `runden/runde-NN/auswertung.md`: dieselbe Auswertung lesbar, mit allen Belegen. Gliederung: Quellen · Kriterien · Raster · Gelöst · Hypothesen · Rückblick · Vorschläge · Zielvorschlag.
3. Führe `python3 scripts/seiten.py` und `python3 scripts/pruefen.py` aus. Meldet die Prüfung Fehler, behebe sie in `runde.json` und prüfe erneut.

## Schritt 8 · Abschluss

Sag der Teamleitung in höchstens fünf Sätzen: die zwei wichtigsten Befunde, die Vorschläge, und dass das Team jetzt Feedback geben soll (in `input/runde-NN/feedback.md`), bevor `/puls-entscheiden NN` läuft.
