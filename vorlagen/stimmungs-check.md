# Stimmungs-Check AI-Puls

Eine Frage, freiwillig, täglich verfügbar. Es gibt keine Erinnerung und keine Pflicht. Wer nicht antwortet, sendet auch ein Signal: Der Rücklauf wird mit ausgewertet.

> Wie zuversichtlich gehst du heute mit AI in deiner Arbeit um? (1 = gar nicht · 5 = sehr)
> Optional: Was war heute los?

Wie die Frage ausgespielt wird (Formular, Slack-Workflow, Zettel), entscheidet das Team. Der AI-Puls baut dafür keine Mechanik.

## Eingangsformat

`input/runde-NN/stimmung.csv` mit den Spalten `datum,kuerzel,wert,text`. Das Kürzel darf leer sein.
