#!/usr/bin/env python3
"""Baut aus allen runden/runde-NN/runde.json die beiden Seiten des AI-Puls.

Aufruf: python3 scripts/seiten.py
Schreibt output/team.html (für alle, ohne Namen, Kürzel und Zitate) und
output/teamleitung.html (mit Belegen, nicht teilen). Kein LLM, kein Internet.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

KRIT = {
    "nutzung": ("Nutzung im Alltag", "fortschritt"),
    "austausch": ("Austausch", "fortschritt"),
    "zuversicht": ("Zuversicht", "stimmung"),
    "klarheit": ("Klarheit", "stimmung"),
}
RASTER = {"sorgen": "Sorgen", "probleme": "Probleme", "funktioniert": "Was funktioniert", "wuensche": "Wünsche"}
PFEIL = {"steigt": "↑", "sinkt": "↓", "gleich": "→", "erstmals gemessen": "neu", "nicht messbar": "–"}
ENTSCHEIDUNG = {"angenommen": "angenommen", "abgelehnt": "abgelehnt", "zurückgestellt": "zurückgestellt", None: "offen"}


def e(x):
    return html.escape(str(x), quote=True)


def zahl(x):
    return "–" if x is None else f"{x:.1f}".replace(".", ",")


def datum(iso):
    j, m, t = iso.split("-")
    return f"{int(t)}.{int(m)}.{j}"


def kurzdatum(iso):
    j, m, t = iso.split("-")
    return f"{int(t)}.{int(m)}."


def lade_runden():
    runden = []
    for p in sorted((ROOT / "runden").glob("runde-*/runde.json")):
        runden.append(json.loads(p.read_text(encoding="utf-8")))
    return runden


def teamname():
    text = (ROOT / "context" / "team.md").read_text(encoding="utf-8")
    m = re.search(r"\*\*Team:\*\*\s*([^,\n]+)", text)
    return m.group(1).strip() if m else "Team"


CSS = """
:root{--paper:#FAFAF8;--ink:#0B0B0B;--mute:#5E5E66;--rule:#DCDCE0;--blue:#1A4FFF;--red:#E30613;--tint:#EEF1FF;--soft:#F1F1EE;--green:#1E7A46;
--display:"Big Shoulders Display","Arial Narrow",Impact,sans-serif;--sans:"Space Grotesk",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;--mono:"JetBrains Mono",ui-monospace,"SF Mono",Menlo,monospace}
@media (prefers-color-scheme:dark){:root{--paper:#0E0E10;--ink:#F2F2EE;--mute:#A0A0A8;--rule:#2A2A30;--blue:#6E8BFF;--red:#FF4A55;--tint:#161A2E;--soft:#17171A;--green:#4CC27E;color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:15px;line-height:1.55}
.wrap{max-width:1120px;margin:0 auto;padding:32px 16px 72px}
header.top{border-bottom:6px solid var(--ink);padding-bottom:20px;margin-bottom:22px;display:flex;flex-wrap:wrap;gap:16px;align-items:end;justify-content:space-between}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
h1{font-family:var(--display);font-weight:900;font-size:clamp(40px,7vw,72px);line-height:.9;text-transform:uppercase;margin:6px 0 0}
h1 span{color:var(--blue)}
.warn{border:2px solid var(--red);color:var(--red);font-family:var(--mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:8px 12px;margin-bottom:18px}
nav.runden{display:flex;flex-wrap:wrap;gap:6px}
nav.runden button{font:600 12px var(--mono);letter-spacing:.08em;text-transform:uppercase;background:var(--paper);color:var(--ink);border:2px solid var(--ink);padding:8px 12px;cursor:pointer}
nav.runden button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
section.runde{display:none}section.runde.on{display:block}
.ziel{border:2px solid var(--ink);padding:18px 20px;margin-bottom:24px;display:grid;gap:6px}
.ziel .t{font-family:var(--display);font-weight:700;font-size:26px;line-height:1.1;text-transform:none}
.ziel .meta,.klein{font-family:var(--mono);font-size:11px;letter-spacing:.06em;color:var(--mute)}
.ebenen{display:grid;grid-template-columns:1fr 1fr;gap:28px}
@media (max-width:820px){.ebenen{grid-template-columns:1fr}}
.ebene>h2{font-family:var(--display);font-weight:900;font-size:34px;text-transform:uppercase;margin:0 0 4px;border-top:4px solid var(--blue);padding-top:8px}
.ebene.stimmung>h2{border-top-color:var(--red)}
.ebene>p.sub{margin:0 0 14px;color:var(--mute);font-size:13px}
h3{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin:22px 0 8px;color:var(--ink)}
.karten{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:480px){.karten{grid-template-columns:1fr}}
.karte{border:1px solid var(--rule);padding:12px 14px;background:var(--paper)}
.karte .n{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.karte .w{font-family:var(--display);font-weight:900;font-size:44px;line-height:1}
.karte .w small{font-size:15px;font-family:var(--mono);font-weight:600;color:var(--mute);margin-left:6px}
.karte.nm .w{font-size:22px;color:var(--mute)}
.bar{height:6px;background:var(--soft);margin:8px 0}.bar i{display:block;height:100%;background:var(--blue)}
.stimmung .bar i{background:var(--red)}
.karte ul{margin:6px 0 0;padding-left:16px;font-size:12.5px;color:var(--mute)}
.themen{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.themen li{border-left:3px solid var(--rule);padding:4px 0 4px 10px}
.themen li .c{font-family:var(--mono);font-size:11px;color:var(--mute)}
.themen li details{margin-top:4px}.themen li summary{cursor:pointer;font-family:var(--mono);font-size:11px;color:var(--blue)}
.themen li blockquote{margin:4px 0;font-size:13px;color:var(--mute)}
.leer{color:var(--mute);font-size:13px}
table{border-collapse:collapse;width:100%;font-size:13.5px}
th,td{text-align:left;padding:7px 10px 7px 0;border-bottom:1px solid var(--rule);vertical-align:top}
th{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);font-weight:600}
.tbl{overflow-x:auto}
.tag{display:inline-block;font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;border:1px solid currentColor;padding:1px 6px}
.tag.angenommen{color:var(--green)}.tag.abgelehnt{color:var(--red)}.tag.zurückgestellt,.tag.offen{color:var(--mute)}
.block{margin-top:30px;border-top:2px solid var(--ink);padding-top:6px}
.block>h2{font-family:var(--display);font-weight:900;font-size:28px;text-transform:uppercase;margin:4px 0 10px}
.hyp{border-left:3px solid var(--blue);background:var(--tint);padding:10px 14px;margin:8px 0}
.hyp b{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.pflanze{display:flex;gap:14px;align-items:end;margin-top:6px}
footer{margin-top:40px;border-top:2px solid var(--ink);padding-top:12px;font-family:var(--mono);font-size:11px;color:var(--mute)}
.verlauf td.v{font-family:var(--mono)}
"""

JS = """
const b=[...document.querySelectorAll('nav.runden button')],s=[...document.querySelectorAll('section.runde')];
function zeige(i){b.forEach((x,j)=>x.setAttribute('aria-pressed',j===i));s.forEach((x,j)=>x.classList.toggle('on',j===i));}
b.forEach((x,i)=>x.addEventListener('click',()=>zeige(i)));zeige(b.length-1);
"""


def pflanze(blaetter):
    """Ein schlichtes Bild, das mit gelösten Themen wächst. Kein Punktesystem."""
    h = 40 + 22 * blaetter
    teile = [f'<svg width="90" height="{h + 20}" viewBox="0 0 90 {h + 20}" role="img" aria-label="Pflanze mit {blaetter} Blättern">',
             f'<rect x="20" y="{h}" width="50" height="20" fill="var(--ink)"/>',
             f'<line x1="45" y1="{h}" x2="45" y2="{h - 30 - 22 * blaetter}" stroke="var(--green)" stroke-width="3"/>']
    for i in range(blaetter):
        y = h - 26 - 22 * i
        if i % 2 == 0:
            teile.append(f'<ellipse cx="58" cy="{y}" rx="13" ry="6" fill="var(--green)" transform="rotate(-25 58 {y})"/>')
        else:
            teile.append(f'<ellipse cx="32" cy="{y}" rx="13" ry="6" fill="var(--green)" transform="rotate(25 32 {y})"/>')
    teile.append("</svg>")
    return "".join(teile)


def karte(key, k):
    name, _ = KRIT[key]
    ver = k.get("veraenderung")
    if not k["messbar"]:
        return (f'<div class="karte nm" data-kriterium="{key}"><div class="n">{e(name)}</div>'
                f'<div class="w">nicht messbar</div><ul><li>{e(k.get("grund", ""))}</li></ul></div>')
    vt = ""
    if ver:
        vt = f'<small>{PFEIL.get(ver["richtung"], "")} {"von " + zahl(ver["vorher"]) if ver["vorher"] is not None else ver["richtung"]}</small>'
    belege = "".join(f'<li>{e(b["text"])} · Runde {b["runde"]}</li>' for b in k["belege"])
    return (f'<div class="karte" data-kriterium="{key}"><div class="n">{e(name)}</div>'
            f'<div class="w">{zahl(k["wert"])}{vt}</div>'
            f'<div class="bar"><i style="width:{(k["wert"] - 1) / 4 * 100:.0f}%"></i></div><ul>{belege}</ul></div>')


def themen(liste, detail):
    if not liste:
        return '<p class="leer">Keine Nennungen in dieser Runde.</p>'
    out = ['<ul class="themen">']
    for t in liste:
        gr = " · ".join(f"{g} {n}" for g, n in t["gruppen"].items())
        zeile = f'{e(t["thema"])} <span class="c">{t["nennungen"]}× · {e(gr)}</span>'
        if detail:
            zitate = "".join(f'<blockquote>„{e(b["zitat"])}“ · {e(b["person"])}, {e(b["quelle"])}</blockquote>' for b in t["belege"])
            zeile += f'<details><summary>Belege ({len(t["belege"])})</summary>{zitate}</details>'
        out.append(f"<li>{zeile}</li>")
    out.append("</ul>")
    return "".join(out)


def gruppentabelle(r):
    ng = r.get("nutzung_nach_gruppe") or {}
    kanal = (r.get("kanal") or {}).get("beispiele_nach_gruppe", {})
    if not ng:
        return ""
    zeilen = "".join(
        f'<tr><td>{e(g)} ({v["personen"]})</td><td>{zahl(v["aktive_tage_mittel"])} von 10</td>'
        f'<td>{v["skills_oder_claude_code"]} von {v["personen"]}</td><td>{kanal.get(g, "–") if kanal else "–"}</td></tr>'
        for g, v in ng.items())
    return ('<h3>Nach Gruppen</h3><div class="tbl"><table><thead><tr><th>Gruppe</th><th>Aktive Tage im Mittel</th>'
            '<th>Skills oder Claude Code</th><th>Beispiele im Kanal</th></tr></thead>'
            f'<tbody>{zeilen}</tbody></table></div>'
            '<p class="klein">Gruppen in fester Reihenfolge, nicht nach Werten geordnet. Einzelne Personen erscheinen nie.</p>')


def wirkung(v, naechste):
    if naechste is None:
        return "wird in der nächsten Runde geprüft"
    for x in naechste["rueckblick"]:
        if x["vorschlag"] == v["id"]:
            um = "umgesetzt" if x["umgesetzt"] else "nicht umgesetzt"
            return f'{um}; {KRIT[x["kriterium"]][0]} {zahl(x["vorher"])} → {zahl(x["nachher"])}, bewegt: {x["bewegt"]}'
    return "kein Rückblick"


def runde_html(r, alle, detail):
    i = alle.index(r)
    naechste = alle[i + 1] if i + 1 < len(alle) else None
    geloest_bis = sum(len(x["geloest"]) for x in alle[: i + 1])
    k = r["kriterien"]
    z = r["ziel"]
    teile = [f'<section class="runde" id="runde-{r["runde"]:02d}" data-runde="{r["runde"]}">']

    if z:
        teile.append(f'<div class="ziel" data-ziel-quelle="{e(z["quelle"])}"><div class="eyebrow">Unser Ziel · vom Team entschieden am {datum(z["entschieden_am"])}</div>'
                     f'<div class="t">{e(z["text"])}</div>'
                     f'<div class="meta">Zielvorschlag des Systems: {e(z["aus_zielvorschlag"])} · Ziel der Vorrunde: {e(z["vorziel"])}</div></div>')
    else:
        teile.append('<div class="ziel" data-ziel-quelle="offen"><div class="eyebrow">Ziel</div><div class="t">Noch nicht entschieden. Das Team gibt zuerst Feedback.</div></div>')

    # Fortschritt
    funkt = r["raster"]["funktioniert"]
    geloest = "".join(f'<li>{e(g["thema"])} <span class="c">gelöst in Runde {r["runde"]}</span></li>' for g in r["geloest"])
    teile.append('<div class="ebenen"><div class="ebene fortschritt" data-ebene="fortschritt"><h2>Fortschritt</h2>'
                 '<p class="sub">Was das Team mit AI tut, was läuft und was gelöst ist.</p>'
                 f'<div class="karten">{karte("nutzung", k["nutzung"])}{karte("austausch", k["austausch"])}</div>'
                 f'{gruppentabelle(r)}'
                 f'<h3>Was funktioniert</h3>{themen(funkt, detail)}'
                 f'<h3>Gelöst</h3><div class="pflanze">{pflanze(geloest_bis)}<div>'
                 f'<p class="klein">{geloest_bis} gelöste Themen seit Runde 1</p>'
                 f'<ul class="themen">{geloest or "<li class=leer>In dieser Runde nichts gelöst.</li>"}</ul></div></div></div>')

    # Stimmung
    st = r["stimmung"]["texte"]
    rl = r.get("ruecklauf")
    rltext = (f'<p class="klein">Stimmungs-Check: {rl["antworten"]} von {rl["moeglich"]} möglichen Antworten ({round(rl["anteil"] * 100)} %). '
              'Niemand wird erinnert. Ein sinkender Rücklauf ist selbst ein Befund.</p>') if rl else ""
    teile.append('<div class="ebene stimmung" data-ebene="stimmung"><h2>Stimmung</h2>'
                 '<p class="sub">Wie es dem Team damit geht. Kann vom Fortschritt abweichen.</p>'
                 f'<div class="karten">{karte("zuversicht", k["zuversicht"])}{karte("klarheit", k["klarheit"])}</div>'
                 f'{rltext}<p class="klein">Freitexte: {st["positiv"]} positiv · {st["negativ"]} negativ · {st["neutral"]} neutral. {e(r["stimmung"]["hinweis"])}</p>'
                 f'<h3>Sorgen</h3>{themen(r["raster"]["sorgen"], detail)}'
                 f'<h3>Probleme</h3>{themen(r["raster"]["probleme"], detail)}'
                 f'<h3>Wünsche</h3>{themen(r["raster"]["wuensche"], detail)}</div></div>')

    # Rückblick
    if r["rueckblick"]:
        zeilen = "".join(
            f'<tr data-vorschlag="{e(x["vorschlag"])}"><td>{e(x["titel"])}</td><td><span class="tag {e(x["entscheidung_vorrunde"])}">{e(x["entscheidung_vorrunde"])}</span></td>'
            f'<td>{"ja" if x["umgesetzt"] else "nein"}</td><td>{e(KRIT[x["kriterium"]][0])}: {zahl(x["vorher"])} → {zahl(x["nachher"])}</td>'
            f'<td>{e(x["bewegt"])}</td><td>{e(x["einordnung"])}</td></tr>' for x in r["rueckblick"])
        teile.append('<div class="block"><h2>Was aus den Vorschlägen der letzten Runde wurde</h2><div class="tbl"><table>'
                     '<thead><tr><th>Vorschlag</th><th>Entscheidung</th><th>Umgesetzt</th><th>Kriterium</th><th>Bewegt</th><th>Einordnung</th></tr></thead>'
                     f'<tbody>{zeilen}</tbody></table></div></div>')

    # Vorschläge
    zeilen = "".join(
        f'<tr data-vorschlag="{e(v["id"])}" data-kriterium="{e(v["kriterium"])}"><td><b>{e(v["titel"])}</b><br><span class="klein">{e(v["beschreibung"])}</span></td>'
        f'<td>{e(KRIT[v["kriterium"]][0])}<br><span class="klein">{e(v["annahme"])}</span></td>'
        f'<td><span class="tag {e(ENTSCHEIDUNG[v["entscheidung"]])}">{e(ENTSCHEIDUNG[v["entscheidung"]])}</span><br><span class="klein">{e(v["begruendung_team"] or "")}</span></td>'
        f'<td class="klein">{e(wirkung(v, naechste))}</td></tr>' for v in r["vorschlaege"])
    teile.append('<div class="block"><h2>Vorschläge dieser Runde</h2><div class="tbl"><table>'
                 '<thead><tr><th>Vorschlag</th><th>Soll verbessern</th><th>Team</th><th>Wirkung</th></tr></thead>'
                 f'<tbody>{zeilen}</tbody></table></div>'
                 f'<p class="klein">Zielvorschlag des Systems: {e(r["zielvorschlag"]["text"])}</p></div>')

    # Hypothesen
    hyp = "".join(f'<div class="hyp"><b>Beobachtung</b> {e(h["beobachtung"])}<br><b>Hypothese</b> {e(h["hypothese"])}<br><b>So prüfen wir es</b> {e(h["pruefung"])}</div>'
                  for h in r["hypothesen"])
    teile.append(f'<div class="block"><h2>Offene Fragen an uns</h2>{hyp or "<p class=leer>Keine.</p>"}</div>')

    # Quellen
    q = "".join(f'<li data-quelle="{e(x["id"])}">{e(x["name"])}: {e(x["umfang"])}</li>' for x in r["quellen"])
    teile.append(f'<div class="block"><h2>Quellen dieser Runde</h2><ul>{q}</ul>'
                 '<p class="klein">Nur diese Quellen fließen ein. Andere Kanäle, Direktnachrichten und E-Mails werden nie gelesen. '
                 'Die Nutzungstabelle wird nicht für Leistungsbewertungen genutzt und zeigt keine Einzelpersonen.</p></div>')
    teile.append("</section>")
    return "".join(teile)


def verlauf(alle):
    kopf = "".join(f"<th>Runde {r['runde']}</th>" for r in alle)
    zeilen = ""
    for key, (name, _) in KRIT.items():
        zellen = "".join(f'<td class="v">{zahl(r["kriterien"][key]["wert"]) if r["kriterien"][key]["messbar"] else "nicht messbar"}</td>' for r in alle)
        zeilen += f"<tr><td>{e(name)}</td>{zellen}</tr>"
    ziele = "".join(f'<td class="klein">{e(r["ziel"]["text"]) if r["ziel"] else "offen"}</td>' for r in alle)
    return (f'<div class="block verlauf"><h2>Verlauf</h2><div class="tbl"><table><thead><tr><th>Kriterium</th>{kopf}</tr></thead>'
            f'<tbody>{zeilen}<tr><td>Ziel</td>{ziele}</tr></tbody></table></div></div>')


def seite(alle, detail):
    titel = "AI-Puls · Teamleitung" if detail else "AI-Puls · Team"
    knoepfe = "".join(f'<button type="button" aria-pressed="false">Runde {r["runde"]} · {kurzdatum(r["zeitraum"]["von"])}–{kurzdatum(r["zeitraum"]["bis"])}</button>' for r in alle)
    warn = ('<div class="warn">Nur für die Teamleitung. Enthält Kürzel und wörtliche Zitate. Nicht teilen. Für das Team: team.html</div>' if detail else "")
    rumpf = "".join(runde_html(r, alle, detail) for r in alle)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titel}</title><style>{CSS}</style></head>
<body><div class="wrap">
<header class="top"><div><div class="eyebrow">{e(teamname())} · {"Detailansicht" if detail else "für alle im Team"}</div><h1>AI-<span>Puls</span></h1></div>
<nav class="runden" aria-label="Runde wählen">{knoepfe}</nav></header>
{warn}{rumpf}{verlauf(alle)}
<footer>Gebaut mit scripts/seiten.py aus runden/runde-NN/runde.json. Ziel und Entscheidungen setzt das Team, Vorschläge macht das System.</footer>
</div><script>{JS}</script></body></html>
"""


def main():
    alle = lade_runden()
    if not alle:
        raise SystemExit("Keine Runden in runden/. Zuerst /puls-runde ausführen.")
    aus = ROOT / "output"
    aus.mkdir(exist_ok=True)
    (aus / "team.html").write_text(seite(alle, False), encoding="utf-8")
    (aus / "teamleitung.html").write_text(seite(alle, True), encoding="utf-8")
    print(f"output/team.html und output/teamleitung.html aus {len(alle)} Runden gebaut.")


if __name__ == "__main__":
    main()
