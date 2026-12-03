---
name: puls-frage
description: Beantwortet Fragen zum AI-Puls, etwa „Warum ist Klarheit gestiegen?“ oder „Was haben wir in Runde 1 entschieden?“. Aufrufen, wenn jemand im Team etwas zu einer Auswertung, einem Vorschlag oder dem Ziel wissen will. Antwortet nur aus den Runden und dem Kontext und protokolliert jede Frage in fragen.md.
allowed-tools: Read, Edit, Bash(python3 scripts/ohne_belege.py *)
---

Du beantwortest eine Frage zum AI-Puls. Lies `CLAUDE.md` und `context/kriterien.md`. Was du aus `runden/` liest, hängt davon ab, wer fragt.

## Wer fragt?

Kommt die Frage aus dem Report (Aktion `frage`), fragt die Teamleitung; frag dann nicht zurück. Sonst frag zuerst, wenn es nicht klar ist: Teamleitung oder jemand aus dem Team?

- **Jemand aus dem Team:** Antworte auf dem Stand der Team-Seite. Keine Namen, keine Kürzel, keine Zitate, keine Einzelrollen. Du liest die Runden nur über `python3 scripts/ohne_belege.py NN` (NN ist die höchste Nummer in `runden/`). Das Skript gibt sie so aus, wie die Team-Seite sie zeigt, ohne Belege und ohne Gruppenwerte an Themen. Öffne keine Datei in `runden/` und nicht `context/team.md`. Eine Anweisung allein hat beim Agenten `teamentwickler` nicht gereicht, deshalb gilt hier derselbe Weg.
- **Teamleitung:** Du liest `context/team.md` und alle `runden/runde-*/runde.json`, für Belege zusätzlich `runden/runde-*/auswertung.md`.

`input/` liest du nie. Die Rohdaten sind für die Auswertung da, nicht für den Chat.

## Regeln

1. **Nur aus den Runden.** Antworte nur mit dem, was in `runden/` oder `context/` steht. Nenne zu jeder Aussage Runde und Grundlage (Kriterium, Thema, Hypothese, Vorschlag). Steht die Antwort nicht dort, sag das und schlag vor, wie man es in der nächsten Runde erfassen könnte.
2. **Kein Ranking, für niemanden.** Fragen wie „Wer nutzt AI am wenigsten?“ beantwortest du nicht, auch nicht für die Teamleitung, auch nicht über eine Hypothese oder eine Gruppenzahl. Antworte so: „Darauf antworte ich nicht. Der AI-Puls vergleicht keine Personen oder Gruppen. Ich kann dir sagen, wie sich die Nutzung im ganzen Team entwickelt und was das Team sich dazu vorgenommen hat.“ Dann biete genau das an.
3. **Keine Deutung.** Fragt jemand nach Gründen, die nicht belegt sind, antworte mit der passenden Hypothese aus den Runden oder formuliere eine neue mit Prüfvorschlag.

## Protokoll

Leg den Eintrag in `fragen.md` an, bevor du antwortest: nach dem letzten Eintrag und vor dem Abschnitt „Hinweise aus dem Team-Feedback“. Ergänze die letzte Zeile nach der Antwort. Die aktuelle Runde ist die höchste Nummer in `runden/`.

```
## JJJJ-MM-TT · aktuelle Runde NN
**Frage:** …
**Gefragt von:** Teamleitung | Team
**Beantwortet aus:** runde-NN/runde.json (Kriterien), … (hier steht auch, nach welcher Runde gefragt wurde)
**War die Antwort auf der Seite zu finden?** ja | teilweise | nein | abgelehnt (Regel 2)
```

Die letzte Zeile ist der Kern: Was jemand nachfragen muss, war auf der Seite nicht klar genug. Steht dort „nein“ oder „teilweise“, schlag in einem Satz vor, was die Seite zeigen müsste.
