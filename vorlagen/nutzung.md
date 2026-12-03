# Nutzungstabelle AI-Puls

Einmal pro Runde, von Hand oder aus einem Export der Werkzeuge. Zeitraum: die zehn Arbeitstage der Runde.

## Eingangsformat

`input/runde-NN/nutzung.csv` mit den Spalten:

| Spalte | Bedeutung |
|---|---|
| `kuerzel` | Kürzel aus `context/team.md` |
| `aktive_tage` | An wie vielen der zehn Arbeitstage AI genutzt wurde |
| `chat` | 1, wenn der Chat-Assistent genutzt wurde, sonst 0 |
| `skills` | 1, wenn eigene Skills oder Projekte genutzt wurden, sonst 0 |
| `claude_code` | 1, wenn Claude Code genutzt wurde, sonst 0 |

Die Seiten zeigen Zahlen zur Nutzung nur für das ganze Team, nie für Gruppen oder einzelne Personen.
