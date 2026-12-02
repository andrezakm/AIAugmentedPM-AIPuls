---
name: puls-einrichten
description: Richtet den AI-Puls für eine Teamleitung ein. Veröffentlicht den Report (mit Knöpfen) und die Teamseite als zwei Claude-Artefakte und trägt die Links in CLAUDE.md ein. Aufrufen beim ersten Start oder wenn in CLAUDE.md ein Link fehlt.
---

Du richtest den AI-Puls ein. Das geht nur in Claude Code in der Claude-App, weil nur dort Artefakte veröffentlicht werden und die Knöpfe des Reports diese Sitzung erreichen.

1. **Seiten bauen.** `python3 scripts/seiten_einfach.py`. Gibt es noch keine Runde, zeigen die Seiten einen leeren Stand; das ist in Ordnung.
2. **Report veröffentlichen.** `output/report.html` mit dem Artifact-Werkzeug als neues Artefakt veröffentlichen, mit `capabilities` `{"room": {}, "assets": {}}` und `icon` „chart“. `room` lässt die Knöpfe Nachrichten an diese Sitzung schicken, `assets` nimmt die hochgeladenen Dateien an. Der Report bleibt privat: Er enthält Kürzel und Zitate.
3. **Teamseite veröffentlichen.** `output/teamseite.html` als zweites, neues Artefakt veröffentlichen, ohne `capabilities`, `icon` „chart“.
4. **Links eintragen.** In `CLAUDE.md` unter „Aufträge aus dem Report“ die Zeilen `Report-Link:` und `Teamseite-Link:` mit den beiden URLs füllen. Ab jetzt veröffentlicht jede Aktion an diese Links, die URLs bleiben gleich.
5. **Der Teamleitung sagen,** in höchstens drei Sätzen: Report öffnen und neben dieser Sitzung offen lassen; die Teamseite einmal über „Teilen“ für das Team freigeben; danach Dateien in den Report ziehen und „Auswerten“ drücken.

Frage nichts zurück. Ist schon ein Link eingetragen, veröffentliche nur das fehlende Artefakt.
