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
PFEIL = {"steigt": "↑", "sinkt": "↓", "gleich": "→", "erstmals gemessen": "", "nicht messbar": "–"}
ZIELVORSCHLAG = {"übernommen": "Das Team hat den Zielvorschlag des Systems übernommen",
                 "angepasst": "Das Team hat den Zielvorschlag des Systems angepasst",
                 "eigenes": "Das Team hat ein eigenes Ziel gesetzt"}
VORZIEL = {"erstes Ziel": "Erstes Ziel", "beibehalten": "Ziel der Vorrunde beibehalten", "ergänzt": "Ziel der Vorrunde ergänzt",
           "erreicht": "Das Team bewertet das Ziel der Vorrunde als erreicht", "ersetzt": "Ziel der Vorrunde ersetzt"}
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
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#0E0E10;--ink:#F2F2EE;--mute:#A0A0A8;--rule:#2A2A30;--blue:#6E8BFF;--red:#FF4A55;--tint:#161A2E;--soft:#17171A;--green:#4CC27E;color-scheme:dark}}
:root[data-theme="dark"]{--paper:#0E0E10;--ink:#F2F2EE;--mute:#A0A0A8;--rule:#2A2A30;--blue:#6E8BFF;--red:#FF4A55;--tint:#161A2E;--soft:#17171A;--green:#4CC27E;color-scheme:dark}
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
.karte .w small{white-space:nowrap;font-size:15px;font-family:var(--mono);font-weight:600;color:var(--mute);margin-left:6px}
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
.monitor{border-bottom:2px solid var(--ink);padding-bottom:18px;margin-bottom:22px}
.monitor>h2{font-family:var(--display);font-weight:900;font-size:28px;text-transform:uppercase;margin:0 0 2px}
.kurven{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:10px}
@media (max-width:900px){.kurven{grid-template-columns:1fr 1fr}}
@media (max-width:420px){.kurven{grid-template-columns:1fr}}
.kurve{border:1px solid var(--rule);padding:10px 12px 6px}
.kurve .n{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase}
.kurve .eb{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.kurve svg{width:100%;height:auto;display:block;margin-top:4px}
.kurve .gitter{stroke:var(--rule);stroke-width:1}
.kurve .linie{fill:none;stroke-width:2.5}
.kurve.fortschritt .linie{stroke:var(--blue)}.kurve.fortschritt .punkt{fill:var(--blue)}
.kurve.stimmung .linie{stroke:var(--red)}.kurve.stimmung .punkt{fill:var(--red)}
.kurve .linie.wechsel{stroke-dasharray:4 4}
.kurve .nm{font-style:italic}
.kurve text{font-family:var(--mono);font-size:11px;fill:var(--ink)}
.kurve text.achse{fill:var(--mute);font-size:10px}
.kurve .wahl{fill:var(--soft);opacity:0}.kurve .wahl.on{opacity:1}
.legende{font-family:var(--mono);font-size:10.5px;color:var(--mute);margin-top:8px}
.blick{margin:0 0 28px}
.blick .ideen{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:10px}
.blick .idee{border:1px solid var(--rule);padding:14px 16px;background:var(--paper)}
.blick .idee h3{margin:0 0 8px;font-family:var(--sans);font-size:17px;font-weight:600;letter-spacing:0;text-transform:none;line-height:1.3}
.blick .idee .warum{color:var(--ink)}
.blick .idee .status{display:inline-block;font-family:var(--sans);font-size:12px;color:var(--mute);border:1px solid var(--rule);padding:1px 7px;margin:0 0 8px}
.blick .idee .status.ja{color:var(--ink);border-color:var(--ink)}
.blick .idee p{margin:0 0 8px}
.blick .grund-t{font-size:12px;color:var(--mute);margin:0}
@media (max-width:860px){.blick .ideen{grid-template-columns:1fr}}
.tldr{border-left:4px solid var(--ink);padding:4px 0 4px 16px;margin:0 0 24px}
.tldr .eyebrow{margin-bottom:6px}
.tldr ul{margin:0;padding-left:18px;font-size:16px;line-height:1.5}
.tldr li{margin:3px 0}
.tldr .verm{font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--mute);color:var(--mute);padding:0 5px;margin-left:6px;white-space:nowrap}
.tldr .grund{font-family:var(--mono);font-size:10.5px;color:var(--mute);margin-left:6px}
.tldr .grund-t{display:block;font-size:12px;color:var(--mute);margin-top:2px}
.karte .wechsel{display:inline-block;margin-top:4px;font-family:var(--mono);font-size:10.5px;color:var(--mute);border:1px dashed var(--mute);padding:1px 6px}
@media (max-width:640px){
 table.karten-mobil thead{display:none}
 table.karten-mobil tr{display:block;border-bottom:1px solid var(--rule);padding:8px 0}
 table.karten-mobil td{display:block;border:0;padding:3px 0}
 table.karten-mobil td::before{content:attr(data-label);display:block;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
}
"""

JS = """
(()=>{const b=[...document.querySelectorAll('nav.runden button')],s=[...document.querySelectorAll('section.runde')];
function zeige(i){b.forEach((x,j)=>x.setAttribute('aria-pressed',j===i));s.forEach((x,j)=>x.classList.toggle('on',j===i));
document.querySelectorAll('.kurve .wahl').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));}
b.forEach((x,i)=>x.addEventListener('click',()=>zeige(i)));zeige(b.length-1);})();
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
        vt = f'<small>{(PFEIL.get(ver["richtung"], "") + " von " + zahl(ver["vorher"])) if ver["vorher"] is not None else ver["richtung"]}</small>'
    belege = "".join(f'<li>{e(b["text"])} · Runde {b["runde"]}</li>' for b in k["belege"])
    return (f'<div class="karte" data-kriterium="{key}"><div class="n">{e(name)}</div>'
            f'<div class="w">{zahl(k["wert"])}{vt}</div>'
            + ('<span class="wechsel">Messung geändert, Vergleich mit Vorsicht</span>' if ver and ver.get("messung_geaendert") else "")
            + f'<div class="bar"><i style="width:{(k["wert"] - 1) / 4 * 100:.0f}%"></i></div><ul>{belege}</ul></div>')


LEGENDE = ('<p class="legende">Nennungen · Personen. Mehrere Nennungen einer Person zum selben Ereignis zählen einmal. '
           'Gruppen stehen bei den Themen nicht: In einem Team dieser Größe ließe sich aus Gruppe und Thema zu oft auf Einzelne schließen.</p>')


def themen(liste, detail):
    if not liste:
        return '<p class="leer">Keine Nennungen in dieser Runde.</p>'
    out = ['<ul class="themen">']
    for t in liste:
        teile = [f'{t["nennungen"]}×', f'{t["personen"]} ' + ("Person" if t["personen"] == 1 else "Personen")]
        if detail and t["gruppen"]:
            teile.append(", ".join(f"{g} {n}" for g, n in t["gruppen"].items()))
        zeile = f'{e(t["thema"])} <span class="c">{e(" · ".join(teile))}</span>'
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
        f'<tr><td data-label="Gruppe">{e(g)} ({v["personen"]})</td><td data-label="Aktive Tage im Mittel">{zahl(v["aktive_tage_mittel"])} von 10</td>'
        f'<td data-label="Beispiele im Kanal">{kanal.get(g, "–") if kanal else "–"}</td></tr>'
        for g, v in ng.items())
    return ('<h3>Nach Gruppen</h3><div class="tbl"><table class="karten-mobil"><thead><tr><th>Gruppe</th><th>Aktive Tage im Mittel</th>'
            '<th>Beispiele im Kanal</th></tr></thead>'
            f'<tbody>{zeilen}</tbody></table></div>'
            '<p class="klein">Gruppen in fester Reihenfolge, nicht nach Werten geordnet. Einzelne Personen erscheinen nie. '
            'Ob jemand Skills oder Claude Code nutzt, steht nur für das ganze Team: Je Gruppe ließe es sich zusammen mit dem Teamwert auf Einzelne zurückrechnen.</p>')


def wirkung(v, naechste):
    if v["entscheidung"] in ("abgelehnt", "zurückgestellt"):
        return f'nicht angegangen ({v["entscheidung"]})'
    if naechste is None:
        return "wird in der nächsten Runde geprüft"
    for x in naechste["rueckblick"]:
        if x["vorschlag"] == v["id"]:
            um = "umgesetzt" if x["umgesetzt"] else "nicht umgesetzt"
            return f'{um}; {KRIT[x["kriterium"]][0]} {zahl(x["vorher"])} → {zahl(x["nachher"])}, bewegt: {x["bewegt"]}'
    return "kein Rückblick"


def titel_zu(r, praefix=""):
    """Lesbarer Name zu jeder ID der Grundlage, damit auch die Team-Seite zeigt, worauf ein Satz beruht.
    Mit praefix („Runde 1: “) für IDs aus einer früheren Runde, ohne Rückblick und Kriterien."""
    namen = {} if praefix else {k: v[0] for k, v in KRIT.items()}
    for key, liste in r["raster"].items():
        for t in liste:
            namen[t["id"]] = f'{praefix}{RASTER[key]}: {t["thema"]}'
    for h in r["hypothesen"]:
        namen[h["id"]] = f'{praefix}Offene Frage: {h["hypothese"]}'
    for v in r["vorschlaege"]:
        namen[v["id"]] = f'{praefix}Vorschlag: {v["titel"]}'
    if not praefix:
        for x in r["rueckblick"]:
            namen[x["vorschlag"]] = f'Vorschlag der Vorrunde: {x["titel"]}'
    return namen


def grundlage_lesbar(r, ids, namen):
    """Titel der Grundlage. Mehr als vier Themen aus einem Raster werden zu „Raster: n Themen“ zusammengefasst."""
    je_raster = {key: [t["id"] for t in liste if t["id"] in ids] for key, liste in r["raster"].items()}
    teile, erledigt = [], set()
    for g in ids:
        if g in erledigt:
            continue
        key = next((k for k, v in je_raster.items() if g in v), None)
        if key and len(je_raster[key]) > 4:
            alle_im_raster = len(je_raster[key]) == len(r["raster"][key])
            teile.append(f'{RASTER[key]}: {"alle " if alle_im_raster else ""}{len(je_raster[key])} Themen')
            erledigt.update(je_raster[key])
        else:
            teile.append(namen.get(g, g))
            erledigt.add(g)
    return teile


def tldr_html(r, detail):
    saetze = r.get("tldr") or []
    namen = titel_zu(r)
    if not saetze:
        return '<div class="tldr" data-tldr="0"><div class="eyebrow">Kurz gesagt</div><p class="leer">Noch keine Zusammenfassung.</p></div>'
    li = ""
    for t in saetze:
        li += f'<li>{e(t["satz"])}'
        if t.get("vermutung"):
            li += '<span class="verm">Vermutung</span>'
        if detail:
            li += f'<span class="grund">{e(", ".join(t["grundlage"]))}</span>'
        else:
            li += f'<span class="grund-t">Grundlage: {e(" · ".join(grundlage_lesbar(r, t["grundlage"], namen)))}</span>'
        li += "</li>"
    return (f'<div class="tldr" data-tldr="{len(saetze)}"><div class="eyebrow">Kurz gesagt · Runde {r["runde"]} · '
            f'Zusammenfassung des Agenten. Unter jedem Satz steht, worauf er beruht.</div><ul>{li}</ul></div>')


def blick_html(r, alle, detail):
    """Drei Vorschläge des Agenten teamentwickler, vor den Details der Runde."""
    bv = r.get("blick_von_aussen") or []
    if not bv:
        return '<div class="blick" data-blick="0"><div class="eyebrow">Blick von außen</div><p class="leer">Noch keine Vorschläge.</p></div>'
    namen = {}
    for x in alle[: alle.index(r)]:
        namen.update(titel_zu(x, f'Runde {x["runde"]}: '))
    namen.update(titel_zu(r))
    auf = r.get("blick_aufgegriffen")
    karten = ""
    for b in bv:
        grund = ", ".join(b["grundlage"]) if detail else " · ".join(grundlage_lesbar(r, b["grundlage"], namen))
        if auf is None:
            status = '<span class="status offen">Noch nicht besprochen</span>'
        elif b["titel"] in auf:
            status = '<span class="status ja" data-aufgegriffen="ja">Vom Team aufgegriffen</span>'
        else:
            status = '<span class="status" data-aufgegriffen="nein">Nicht aufgegriffen</span>'
        karten += (f'<div class="idee"><h3>{e(b["titel"])}</h3>{status}<p>{e(b["was"])}</p>'
                   f'<p class="warum"><b>Warum:</b> {e(b["warum"])}</p><p class="grund-t">Grundlage: {e(grund)}</p></div>')
    return (f'<div class="blick" data-blick="{len(bv)}"><div class="eyebrow">Blick von außen · drei Ideen, was ihr tun könntet</div>'
            '<p class="klein">Von einem Agenten, der als Teamentwickler von außen auf diese Runde schaut. Er sieht nur, was auf dieser Seite steht, '
            'und schreibt, bevor das Team entscheidet. Anders als die Vorschläge unten sind die Ideen kein Teil der Entscheidung. Das Team kann eine aufgreifen.</p>'
            f'<div class="ideen">{karten}</div></div>')


def runde_html(r, alle, detail):
    i = alle.index(r)
    naechste = alle[i + 1] if i + 1 < len(alle) else None
    geloest_bis = sum(len(x["geloest"]) for x in alle[: i + 1])
    k = r["kriterien"]
    z = r["ziel"]
    teile = [f'<section class="runde" id="runde-{r["runde"]:02d}" data-runde="{r["runde"]}">', tldr_html(r, detail)]

    if z:
        teile.append(f'<div class="ziel" data-ziel-quelle="{e(z["quelle"])}"><div class="eyebrow">Unser Ziel · vom Team entschieden am {datum(z["entschieden_am"])}</div>'
                     f'<div class="t">{e(z["text"])}</div>'
                     f'<div class="meta">{e(ZIELVORSCHLAG.get(z["aus_zielvorschlag"], z["aus_zielvorschlag"]))} · {e(VORZIEL.get(z["vorziel"], z["vorziel"]))}</div></div>')
    else:
        teile.append('<div class="ziel" data-ziel-quelle="offen"><div class="eyebrow">Ziel</div><div class="t">Noch nicht entschieden. Das Team gibt zuerst Feedback.</div></div>')

    teile.append(blick_html(r, alle, detail))

    # Fortschritt
    funkt = r["raster"]["funktioniert"]
    geloest = "".join(f'<li>{e(g["thema"])} <span class="c">gelöst in Runde {r["runde"]}</span></li>' for g in r["geloest"])
    teile.append('<div class="ebenen"><div class="ebene fortschritt" data-ebene="fortschritt"><h2>Fortschritt</h2>'
                 '<p class="sub">Was das Team mit AI tut, was läuft und was gelöst ist.</p>'
                 f'<div class="karten">{karte("nutzung", k["nutzung"])}{karte("austausch", k["austausch"])}</div>'
                 f'{gruppentabelle(r)}'
                 f'<h3>Was funktioniert</h3>{LEGENDE}{themen(funkt, detail)}'
                 f'<h3>Gelöst</h3><div class="pflanze">{pflanze(geloest_bis)}<div>'
                 f'<p class="klein">{geloest_bis} {"gelöstes Thema" if geloest_bis == 1 else "gelöste Themen"} seit Runde 1</p>'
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
                 f'<h3>Sorgen</h3>{LEGENDE}{themen(r["raster"]["sorgen"], detail)}'
                 f'<h3>Probleme</h3>{themen(r["raster"]["probleme"], detail)}'
                 f'<h3>Wünsche</h3>{themen(r["raster"]["wuensche"], detail)}</div></div>')

    # Rückblick
    if r["rueckblick"]:
        zeilen = "".join(
            f'<tr data-vorschlag="{e(x["vorschlag"])}"><td data-label="Vorschlag"><b>{e(x["titel"])}</b></td><td data-label="Entscheidung"><span class="tag {e(x["entscheidung_vorrunde"])}">{e(x["entscheidung_vorrunde"])}</span></td>'
            f'<td data-label="Umgesetzt">{"ja" if x["umgesetzt"] else "nein"}</td><td data-label="Kriterium">{e(KRIT[x["kriterium"]][0])}: {zahl(x["vorher"])} → {zahl(x["nachher"])}</td>'
            f'<td data-label="Bewegt">{e(x["bewegt"])}</td><td data-label="Einordnung">{e(x["einordnung"])}</td></tr>' for x in r["rueckblick"])
        teile.append('<div class="block"><h2>Was aus den Vorschlägen der letzten Runde wurde</h2><div class="tbl"><table class="karten-mobil">'
                     '<thead><tr><th>Vorschlag</th><th>Entscheidung</th><th>Umgesetzt</th><th>Kriterium</th><th>Bewegt</th><th>Einordnung</th></tr></thead>'
                     f'<tbody>{zeilen}</tbody></table></div></div>')

    # Vorschläge
    zeilen = "".join(
        f'<tr data-vorschlag="{e(v["id"])}" data-kriterium="{e(v["kriterium"])}"><td data-label="Vorschlag"><b>{e(v["titel"])}</b><br><span class="klein">{e(v["beschreibung"])}</span></td>'
        f'<td data-label="Soll verbessern">{e(KRIT[v["kriterium"]][0])}<br><span class="klein">{e(v["annahme"])}</span></td>'
        f'<td data-label="Team"><span class="tag {e(ENTSCHEIDUNG[v["entscheidung"]])}">{e(ENTSCHEIDUNG[v["entscheidung"]])}</span><br><span class="klein">{e(v["begruendung_team"] or "")}</span></td>'
        f'<td data-label="Wirkung" class="klein">{e(wirkung(v, naechste))}</td></tr>' for v in r["vorschlaege"])
    teile.append('<div class="block"><h2>Vorschläge dieser Runde</h2><div class="tbl"><table class="karten-mobil">'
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


def kurve(key, alle):
    name, ebene = KRIT[key]
    w, h, links, rechts, oben, unten = 260, 120, 22, 8, 18, 22
    innen = 22  # Abstand der ersten und letzten Runde zur Achse, damit Beschriftungen nicht kollidieren
    n = len(alle)
    xs = [links + innen + (w - links - rechts - 2 * innen) * (i / (n - 1) if n > 1 else 0.5) for i in range(n)]

    def y(v):
        return oben + (h - oben - unten) * (5 - v) / 4

    t = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(name)} über {n} Runden">']
    breite = (w - links - rechts - 2 * innen) / max(n - 1, 1)
    for i, x in enumerate(xs):
        t.append(f'<rect class="wahl" data-i="{i}" x="{x - breite / 2:.1f}" y="{oben - 14}" width="{breite:.1f}" height="{h - oben - unten + 18}"/>')
    for v in (1, 3, 5):
        t.append(f'<line class="gitter" x1="{links}" x2="{w - rechts}" y1="{y(v):.1f}" y2="{y(v):.1f}"/>'
                 f'<text class="achse" x="{links - 8}" y="{y(v) + 3:.1f}" text-anchor="end">{v}</text>')
    werte = [r["kriterien"][key]["wert"] if r["kriterien"][key]["messbar"] else None for r in alle]
    for i in range(1, n):
        if werte[i - 1] is not None and werte[i] is not None:
            ver = alle[i]["kriterien"][key].get("veraenderung") or {}
            kl = "linie wechsel" if ver.get("messung_geaendert") else "linie"
            t.append(f'<line class="{kl}" x1="{xs[i - 1]:.1f}" y1="{y(werte[i - 1]):.1f}" x2="{xs[i]:.1f}" y2="{y(werte[i]):.1f}"/>')
    for i, (x, v) in enumerate(zip(xs, werte)):
        if v is None:
            t.append(f'<text class="achse nm" data-punkt="leer" x="{x:.1f}" y="{h - unten - 6}" text-anchor="middle">n. m.</text>')
        else:
            t.append(f'<circle class="punkt" data-punkt="{zahl(v)}" cx="{x:.1f}" cy="{y(v):.1f}" r="4"/>'
                     f'<text x="{x:.1f}" y="{y(v) - 8:.1f}" text-anchor="middle">{zahl(v)}</text>')
        t.append(f'<text class="achse" x="{x:.1f}" y="{h - 5}" text-anchor="middle">R{alle[i]["runde"]}</text>')
    t.append("</svg>")
    return (f'<div class="kurve {ebene}" data-kurve="{key}" data-runden="{n}"><div class="n">{e(name)}</div>'
            f'<div class="eb">{"Fortschritt" if ebene == "fortschritt" else "Stimmung"}</div>{"".join(t)}</div>')


def monitoring(alle):
    kurven = "".join(kurve(k, alle) for k in KRIT)
    return ('<section class="monitor" id="monitoring"><h2>Monitoring</h2>'
            '<p class="klein">Die vier Kriterien über alle Runden, Skala 1 bis 5. Blau: Fortschritt, Rot: Stimmung. '
            'Die gewählte Runde ist grau hinterlegt.</p>'
            f'<div class="kurven">{kurven}</div>'
            '<p class="legende">n. m. = nicht messbar, dort gibt es keinen Punkt und die Kurve hat eine Lücke · gestrichelt = Messung geändert, Vergleich mit Vorsicht</p></section>')


def verlauf(alle):
    zeilen = "".join(f'<tr><td data-label="Runde">Runde {r["runde"]}</td><td data-label="Entschieden">{datum(r["ziel"]["entschieden_am"]) if r["ziel"] else "–"}</td>'
                     f'<td data-label="Ziel">{e(r["ziel"]["text"]) if r["ziel"] else "offen"}</td></tr>' for r in alle)
    return ('<div class="block verlauf"><h2>Ziele im Verlauf</h2><div class="tbl"><table class="karten-mobil"><thead><tr><th>Runde</th><th>Entschieden</th><th>Ziel</th></tr></thead>'
            f'<tbody>{zeilen}</tbody></table></div></div>')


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
{warn}{monitoring(alle)}{rumpf}{verlauf(alle)}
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
