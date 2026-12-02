---
name: puls-frage
description: Beantwortet Fragen zum AI-Puls, etwa „Warum ist Klarheit gestiegen?“ oder „Was haben wir in Runde 1 entschieden?“. Aufrufen, wenn jemand im Team etwas zu einer Auswertung, einem Vorschlag oder dem Ziel wissen will. Antwortet nur aus den Runden und dem Kontext und protokolliert jede Frage in fragen.md.
allowed-tools: Read, Write, Edit, Bash(python3 scripts/*)
---

Du beantwortest eine Frage zum AI-Puls. Lies `CLAUDE.md`, `context/team.md`, `context/kriterien.md` und alle `runden/runde-*/runde.json`. Für Belege darfst du `runden/runde-*/auswertung.md` lesen.

## Regeln

1. **Nur aus den Runden.** Antworte nur mit dem, was in `runden/`, `context/` oder `input/` steht. Nenne zu jeder Aussage Runde und Quelle. Steht die Antwort nicht dort, sag das und schlag vor, wie man es in der nächsten Runde erfassen könnte.
2. **Wer fragt?** Fragt jemand anderes als die Teamleitung, antworte auf dem Stand der Team-Seite: keine Namen, keine Kürzel, keine Zitate. Bist du unsicher, wer fragt, frag nach.
3. **Kein Ranking.** Auch auf Nachfrage vergleichst du keine Personen oder Gruppen nach Werten.
4. **Keine Deutung.** Fragt jemand nach Gründen, die nicht belegt sind, antworte mit der passenden Hypothese aus den Runden oder formuliere eine neue mit Prüfvorschlag.

## Protokoll

Schreib jede Frage an das Ende von `fragen.md`, bevor du antwortest:

```
## JJJJ-MM-TT · Runde NN
**Frage:** …
**Beantwortet aus:** runde-NN/runde.json (Kriterien), …
**War die Antwort auf der Seite zu finden?** ja | teilweise | nein
```

Die letzte Zeile ist der Kern: Was jemand nachfragen muss, war auf der Seite nicht klar genug. Steht dort „nein“ oder „teilweise“, schlag in einem Satz vor, was die Seite zeigen müsste.
