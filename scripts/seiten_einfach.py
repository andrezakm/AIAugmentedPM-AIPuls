#!/usr/bin/env python3
"""Einfache Seiten des AI-Puls (Entwurf nach docs/vereinfachung.md).

Aufruf: python3 scripts/seiten_einfach.py
Schreibt output/team-einfach.html (für das Team) und output/report.html
(Teamleitung: dasselbe plus Belege und Bedienung, als Claude-Artefakt).
Liest nur die letzte Runde und die davor. Kein LLM, kein Internet.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seiten  # noqa: E402

ROOT = seiten.ROOT
e, zahl, datum, kurzdatum = seiten.e, seiten.zahl, seiten.datum, seiten.kurzdatum
KRIT = seiten.KRIT

CSS = """
:root{--paper:#FAFAF8;--ink:#0B0B0B;--mute:#5E5E66;--rule:#DCDCE0;--blue:#1A4FFF;--red:#E30613;--soft:#F1F1EE;--green:#1E7A46;
--display:"Big Shoulders Display","Arial Narrow",Impact,sans-serif;--sans:"Space Grotesk",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;--mono:"JetBrains Mono",ui-monospace,"SF Mono",Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#0E0E10;--ink:#F2F2EE;--mute:#A0A0A8;--rule:#2A2A30;--blue:#6E8BFF;--red:#FF4A55;--soft:#17171A;--green:#4CC27E;color-scheme:dark}}
:root[data-theme="dark"]{--paper:#0E0E10;--ink:#F2F2EE;--mute:#A0A0A8;--rule:#2A2A30;--blue:#6E8BFF;--red:#FF4A55;--soft:#17171A;--green:#4CC27E;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.55}
.wrap{max-width:760px;margin:0 auto;padding-block:28px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:30px}
header{border-bottom:6px solid var(--ink);padding-bottom:14px}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
h1{font-family:var(--display);font-weight:900;font-size:clamp(40px,8vw,64px);line-height:.9;text-transform:uppercase;margin:6px 0 0}
h1 span{color:var(--blue)}
h2{font-family:var(--display);font-weight:900;font-size:26px;line-height:1;text-transform:uppercase;margin:0 0 10px}
section{min-width:0}
ul.saetze{margin:0;padding-left:20px;display:grid;gap:6px}
.vorhaben{border:2px solid var(--ink);padding:14px 16px;display:grid;gap:8px}
.vorhaben .t{font-weight:600;font-size:17px}
.vorhaben ul{margin:0;padding-left:18px;display:grid;gap:4px;font-size:14.5px}
.huerden{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.huerden li{border-left:4px solid var(--red);padding:2px 0 2px 12px}
.huerden .wer{display:block;font-family:var(--mono);font-size:11.5px;color:var(--mute);margin-top:2px}
.vorschlaege{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.vorschlaege li{border-left:4px solid var(--blue);padding:2px 0 2px 12px}
.vorschlaege .art{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);display:block}
.vorschlaege b{font-weight:600}
.frage{font-family:var(--display);font-weight:700;font-size:26px;line-height:1.15;margin:0;border-top:2px solid var(--ink);padding-top:12px}
details{border-top:1px solid var(--rule);padding-top:8px}
details+details{margin-top:-18px}
summary{cursor:pointer;font-family:var(--mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:6px 0}
summary:focus-visible,button:focus-visible,textarea:focus-visible,input:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.mehr{padding:8px 0 4px;display:grid;gap:10px;font-size:14.5px}
.mehr p{margin:0}
.klein{font-size:12.5px;color:var(--mute)}
.belege{margin:4px 0 0;padding-left:0;list-style:none;display:grid;gap:4px;font-size:13px;color:var(--mute)}
.kurven{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
@media (max-width:520px){.kurven{grid-template-columns:1fr}}
.kurve{border:1px solid var(--rule);padding:8px 10px 4px}
.kurve .n{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase}
.kurve .eb{display:none}
.kurve svg{width:100%;height:auto;display:block}
.kurve .gitter{stroke:var(--rule);stroke-width:1}.kurve .linie{fill:none;stroke-width:2.5}
.kurve.fortschritt .linie{stroke:var(--blue)}.kurve.fortschritt .punkt{fill:var(--blue)}
.kurve.stimmung .linie{stroke:var(--red)}.kurve.stimmung .punkt{fill:var(--red)}
.kurve .linie.wechsel{stroke-dasharray:4 4}.kurve .wahl{display:none}
.kurve text{font-family:var(--mono);font-size:11px;fill:var(--ink)}.kurve text.achse{fill:var(--mute);font-size:10px}
.themen{margin:0;padding-left:18px;display:grid;gap:3px}
.bedien{border:3px solid var(--ink);padding:14px 16px;display:grid;gap:10px}
.bedien .zeile{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.knopf{font:700 13px var(--mono);letter-spacing:.08em;text-transform:uppercase;background:var(--blue);color:#fff;border:0;padding:11px 18px;cursor:pointer}
.knopf.leise{background:var(--paper);color:var(--ink);border:2px solid var(--ink);padding:9px 14px}
textarea{font:inherit;font-size:15px;color:var(--ink);background:var(--paper);border:1px solid var(--mute);padding:8px 10px;width:100%;min-height:64px;resize:vertical}
label.lab{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.meldung{margin:0;font-size:13px}.meldung.fehler{color:var(--red)}.meldung.ok{color:var(--green)}
.nur{font-family:var(--mono);font-size:11px;letter-spacing:.06em;color:var(--red);border:1px solid var(--red);padding:6px 10px}
.tabs{display:flex;flex-wrap:wrap;gap:0;border-bottom:2px solid var(--ink);margin-bottom:-12px}
.tabs a{font:600 12px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--ink);text-decoration:none;padding:10px 14px;border:2px solid transparent;border-bottom:0}
.tabs a[aria-selected=true]{background:var(--ink);color:var(--paper)}
.tabs a:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.panel{display:grid;gap:12px}.panel[hidden]{display:none}.panel h2{margin:12px 0 0}
.panel p{margin:0}
.huerden.gut li{border-left-color:var(--green)}.huerden.wunsch li{border-left-color:var(--mute)}
.vorschlaege p{margin:4px 0 0;font-size:14.5px}.vorschlaege.aussen li{border-left-color:var(--mute)}
.werte{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
@media (max-width:520px){.werte{grid-template-columns:1fr}}
.wert{border:1px solid var(--rule);padding:10px 12px}
.wert .n{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.wert .w{font-family:var(--display);font-weight:900;font-size:40px;line-height:1}
.wert .w small{font-family:var(--mono);font-size:13px;font-weight:600;color:var(--mute);margin-left:8px}
.wert .w.nm{font-size:20px;color:var(--mute)}
.verlauf .klein{margin-right:6px}
.bedien.oben .zeile{gap:12px}
footer{border-top:2px solid var(--ink);padding-top:10px;font-family:var(--mono);font-size:11px;color:var(--mute)}
"""

JS = r"""
(() => {
  const $ = (id) => document.getElementById(id);
  let room = null, assets = null;
  const KEY = 'puls-dateien';
  const liste = () => { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch { return []; } };
  const merke = (l) => { try { localStorage.setItem(KEY, JSON.stringify(l)); } catch {} };
  const melde = (id, t, art) => { const m = $(id); m.textContent = t; m.className = 'meldung ' + (art || ''); };
  const zeige = () => { const l = liste(); $('dateien').textContent = l.length ? 'Bereit zum Auswerten: ' + l.map((d) => d.name).join(', ') : 'Noch keine neuen Dateien.'; };
  function sende(daten, mid, danach) {
    if (!room) { melde(mid, 'Öffne den Report in der Claude-App neben der Puls-Sitzung.', 'fehler'); return; }
    room.sendToClaudeSession(daten, { deliver: 'send', attachPresence: false })
      .then(() => { melde(mid, 'Gesendet. Claude arbeitet daneben.', 'ok'); if (danach) danach(); })
      .catch(() => melde(mid, 'Nicht gesendet. Ist die Puls-Sitzung daneben offen?', 'fehler'));
  }
  $('wahl').addEventListener('change', async () => {
    if (!assets) { melde('m-ausw', 'Hochladen geht nur in der Claude-App.', 'fehler'); return; }
    const l = liste();
    for (const f of $('wahl').files) {
      if (!/\.(csv|md)$/i.test(f.name)) continue;
      try {
        const r = await assets.upload(new Blob([await f.arrayBuffer()], { type: /\.csv$/i.test(f.name) ? 'text/csv' : 'text/markdown' }));
        const i = l.findIndex((d) => d.name === f.name); const x = { name: f.name, id: r.id };
        if (i >= 0) l[i] = x; else l.push(x);
      } catch { melde('m-ausw', f.name + ' ließ sich nicht hochladen.', 'fehler'); }
    }
    merke(l); $('wahl').value = ''; zeige();
  });
  $('k-ausw').addEventListener('click', () => sende({ label: 'Auswerten', aktion: 'auswerten', dateien: liste().slice(0, 20) }, 'm-ausw', () => merke([])));
  $('k-frage')?.addEventListener('click', () => { const t = $('frage').value.trim(); if (!t) { melde('m-frage', 'Schreib zuerst eine Frage.', 'fehler'); return; } sende({ label: 'Frage', aktion: 'frage', text: t }, 'm-frage'); });
  $('k-vor')?.addEventListener('click', () => { const t = $('vor').value.trim(); sende({ label: 'Was wir uns vornehmen', aktion: 'vornehmen', text: t }, 'm-vor'); });
  zeige();
  (async () => { room = await window.claude?.use?.('room'); assets = await window.claude?.use?.('assets'); })();
})();
"""


def huerden(r, n=3):
    alle = r["raster"]["probleme"] + r["raster"]["sorgen"]
    return sorted(alle, key=lambda t: (-t["personen"], -t["nennungen"]))[:n]


def wer(t):
    p = t["personen"]
    return f'{p} {"Person" if p == 1 else "Personen"} · {t["nennungen"]} {"Nennung" if t["nennungen"] == 1 else "Nennungen"}'


def erster_satz(text):
    m = re.match(r"(.+?[.!?])(\s|$)", text.strip())
    return m.group(1) if m else text


TABS = [("ueberblick", "Überblick"), ("huerden", "Hürden"), ("metriken", "Metriken"),
        ("vorschlaege", "Vorschläge"), ("entscheidungen", "Entscheidungen")]


def themenliste(liste, tl):
    out = ""
    for h in liste:
        bel = ""
        if tl and h.get("belege"):
            bel = '<details><summary>Belege</summary><ul class="belege">' + "".join(
                f'<li>„{e(b["zitat"])}“ · {e(b["person"])}, {e(b["quelle"])}</li>' for b in h["belege"]) + "</ul></details>"
        out += f'<li>{e(h["thema"])}<span class="wer">{e(wer(h))}</span>{bel}</li>'
    return out


def wertkarte(key, k):
    name = KRIT[key][0]
    if not k["messbar"]:
        return f'<div class="wert"><div class="n">{e(name)}</div><div class="w nm">diesmal nicht gemessen</div></div>'
    ver = k.get("veraenderung") or {}
    pf = seiten.PFEIL.get(ver.get("richtung"), "")
    vorher = f'{pf} von {zahl(ver["vorher"])}' if ver.get("vorher") is not None else "erstmals"
    bel = "".join(f'<li>{e(b["text"])}</li>' for b in k["belege"])
    return (f'<div class="wert"><div class="n">{e(name)}</div><div class="w">{zahl(k["wert"])}<small>{e(vorher)}</small></div>'
            f'<ul class="belege">{bel}</ul></div>')


def startseite(tl):
    bedien = ""
    if tl:
        bedien = ('<div class="bedien oben"><div class="zeile"><span class="eyebrow">Noch keine Runde ausgewertet</span>'
                  '<label class="knopf leise" for="wahl" style="cursor:pointer">Dateien hinzufügen</label>'
                  '<input type="file" id="wahl" multiple accept=".csv,.md" style="position:absolute;opacity:0;width:1px;height:1px">'
                  '<button type="button" class="knopf" id="k-ausw">Auswerten</button></div>'
                  '<p class="klein" id="dateien" style="margin:0"></p><p class="meldung" id="m-ausw" role="status"></p></div>')
        text = 'Füge die Dateien der ersten Runde hinzu und drücke „Auswerten“. Nach etwa fünf Minuten steht hier die Auswertung.'
    else:
        text = 'Hier erscheint die Auswertung, sobald die erste Runde ausgewertet ist.'
    return (f'<header><div class="eyebrow">{e(seiten.teamname())}</div><h1>AI-<span>Puls</span></h1></header>{bedien}'
            f'<p>{e(text)}</p><footer>Vorschläge macht das System, was ihr euch vornehmt, entscheidet ihr.</footer>')


def seite(alle, tl):
    if not alle:
        return startseite(tl)
    r = alle[-1]
    vor = alle[-2] if len(alle) > 1 else None
    zeitraum = f'{kurzdatum(r["zeitraum"]["von"])}–{datum(r["zeitraum"]["bis"])}'
    p = {}

    # Überblick
    saetze = "".join(f'<li>{e(x["satz"])}</li>' for x in (r.get("tldr") or [])[:3])
    ft = r.get("frage") or (erster_satz(r["hypothesen"][0]["hypothese"]) + " Stimmt das für euch?" if r["hypothesen"] else "")
    frage = f'<p class="frage">{e(ft)}</p>' if ft else ""
    vr = r.get("vorhaben_rueckblick")
    if r.get("ziel"):
        jetzt = f'<p class="klein" style="margin:0">Euer Vorhaben gerade: {e(r["ziel"]["text"])}</p>'
    elif vr:
        jetzt = f'<p class="klein" style="margin:0">Euer letztes Vorhaben: {e(vr["vorhaben"])} · getan: {e(vr["getan"])}</p>'
    else:
        jetzt = ""
    p["ueberblick"] = (f'<h2>Seit dem letzten Mal</h2><ul class="saetze">{saetze or "<li>Keine neuen Daten.</li>"}</ul>{frage}{jetzt}')

    # Hürden
    h = sorted(r["raster"]["probleme"] + r["raster"]["sorgen"], key=lambda t: (-t["personen"], -t["nennungen"]))
    p["huerden"] = (f'<h2>Hürden</h2><ul class="huerden">{themenliste(h, tl) or "<li>Diesmal keine genannt.</li>"}</ul>'
                    f'<h2>Was gut läuft</h2><ul class="huerden gut">{themenliste(r["raster"]["funktioniert"], tl)}</ul>'
                    + (f'<h2>Wünsche</h2><ul class="huerden wunsch">{themenliste(r["raster"]["wuensche"], tl)}</ul>' if r["raster"]["wuensche"] else "")
                    + '<p class="klein">Hürden umfassen Probleme und Sorgen. Gruppen stehen hier nicht, damit niemand zuzuordnen ist.</p>')

    # Metriken
    k = r["kriterien"]
    karten = "".join(wertkarte(x, k[x]) for x in KRIT)
    kurven = "".join(seiten.kurve(x, alle) for x in KRIT)
    rl = r.get("ruecklauf")
    rlt = f'Stimmungs-Check: {rl["antworten"]} von {rl["moeglich"]} möglichen Antworten. ' if rl else ""
    q = " · ".join(f'{x["name"]}: {x["umfang"]}' for x in r["quellen"])
    p["metriken"] = (f'<h2>Diese Runde</h2><div class="werte">{karten}</div><h2>Verlauf</h2><div class="kurven">{kurven}</div>'
                     f'<p class="klein">Skala 1 bis 5. Blau: Fortschritt, Rot: Stimmung. {e(rlt)}</p>'
                     f'<h2>Quellen</h2><p class="klein">{e(q)}. Nur diese Quellen fließen ein. Die Nutzungstabelle zeigt keine Einzelpersonen '
                     'und dient nicht zur Leistungsbewertung.</p>')

    # Vorschläge
    vl = "".join(f'<li><b>{e(v["titel"])}</b><p>{e(v["beschreibung"])}</p><p class="klein">Soll verbessern: {e(KRIT[v["kriterium"]][0])}</p></li>'
                 for v in r["vorschlaege"])
    bl = "".join(f'<li><b>{e(b["titel"])}</b><p>{e(b["was"])}</p></li>' for b in r.get("blick_von_aussen") or [])
    p["vorschlaege"] = (f'<h2>Aus der Auswertung</h2><ul class="vorschlaege">{vl}</ul>'
                        f'<h2>Blick von außen</h2><ul class="vorschlaege aussen">{bl or "<li>Keine.</li>"}</ul>'
                        '<p class="klein">Zum Besprechen, nicht zum Abstimmen.</p>')

    # Entscheidungen
    e_teile = []
    if vr:
        e_teile.append('<h2>Was ihr euch vorgenommen hattet</h2><div class="vorhaben">'
                       f'<div class="t">{e(vr["vorhaben"])}</div><p>Getan: <b>{e(vr["getan"])}</b>. {e(vr["satz"])}</p></div>')
    elif vor and vor.get("ziel"):
        rb = "".join(f'<li>{e(x["titel"])}: {"umgesetzt" if x["umgesetzt"] else "nicht umgesetzt"}'
                     f' · {e(KRIT[x["kriterium"]][0])} {zahl(x["vorher"])} → {zahl(x["nachher"])}</li>'
                     for x in r.get("rueckblick") or [] if x.get("entscheidung_vorrunde") == "angenommen")
        e_teile.append('<h2>Was ihr euch vorgenommen hattet</h2><div class="vorhaben">'
                       f'<div class="t">{e(vor["ziel"]["text"])}</div>{"<ul>" + rb + "</ul>" if rb else ""}</div>')
    if tl:
        e_teile.append('<h2>Nach dem Meeting</h2><div class="bedien"><label class="lab" for="vor">Was wir uns vornehmen (darf leer bleiben)</label>'
                       '<textarea id="vor" maxlength="400"></textarea><div class="zeile"><button type="button" class="knopf leise" id="k-vor">Festhalten</button>'
                       '<p class="meldung" id="m-vor" role="status"></p></div></div>')
    verl = "".join(f'<li><span class="klein">Runde {x["runde"]}</span> {e(x["ziel"]["text"])}</li>' for x in reversed(alle) if x.get("ziel"))
    e_teile.append(f'<h2>Alle Vorhaben</h2><ul class="saetze verlauf">{verl or "<li>Noch keine.</li>"}</ul>')
    p["entscheidungen"] = "".join(e_teile)

    if tl:
        p["ueberblick"] += ('<h2>Frage an die Auswertung</h2><div class="bedien"><textarea id="frage" maxlength="400" aria-label="Frage an die Auswertung" '
                            'placeholder="Warum ist Austausch gleich geblieben?"></textarea><div class="zeile">'
                            '<button type="button" class="knopf leise" id="k-frage">Fragen</button><p class="meldung" id="m-frage" role="status"></p></div></div>')

    knoepfe = "".join(f'<a role="tab" href="#{i}" id="tab-{i}" aria-controls="{i}">{e(n)}</a>' for i, n in TABS)
    panels = "".join(f'<section class="panel" id="{i}" role="tabpanel" aria-labelledby="tab-{i}">{p[i]}</section>' for i, _ in TABS)
    bedien = ""
    if tl:
        bedien = ('<div class="bedien oben"><div class="zeile"><span class="eyebrow">Zuletzt ausgewertet: ' + e(zeitraum) + '</span>'
                  '<label class="knopf leise" for="wahl" style="cursor:pointer">Dateien hinzufügen</label>'
                  '<input type="file" id="wahl" multiple accept=".csv,.md" style="position:absolute;opacity:0;width:1px;height:1px">'
                  '<button type="button" class="knopf" id="k-ausw">Auswerten</button></div>'
                  '<p class="klein" id="dateien" style="margin:0"></p><p class="meldung" id="m-ausw" role="status"></p></div>')
    kopf = (f'<header><div class="eyebrow">{e(seiten.teamname())} · {e(zeitraum)}{" · Teamleitung, mit Belegen, nicht teilen" if tl else ""}</div>'
            '<h1>AI-<span>Puls</span></h1></header>')
    return kopf + bedien + f'<nav class="tabs" role="tablist" aria-label="Bereiche">{knoepfe}</nav>' + panels + \
        '<footer>Vorschläge macht das System, was ihr euch vornehmt, entscheidet ihr.</footer>'


TABJS = """
(() => {
  const ids = [...document.querySelectorAll('.tabs a')].map((a) => a.hash.slice(1));
  const zeige = () => {
    const h = location.hash.slice(1), akt = ids.includes(h) ? h : ids[0];
    ids.forEach((i) => { document.getElementById(i).hidden = i !== akt; document.getElementById('tab-' + i).setAttribute('aria-selected', i === akt); });
  };
  document.querySelectorAll('.tabs a').forEach((a) => a.addEventListener('click', (ev) => {
    ev.preventDefault(); try { history.replaceState(null, '', a.hash); } catch {} zeige();
  }));
  window.addEventListener('hashchange', zeige); zeige(); window.scrollTo(0, 0);
})();
"""


def main():
    alle = seiten.lade_runden()
    aus = ROOT / "output"
    team = seite(alle, False)
    (aus / "team-einfach.html").write_text(
        f'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>AI-Puls · Team</title><style>{CSS}</style></head><body><div class="wrap">{team}</div><script>{TABJS}</script></body></html>', encoding="utf-8")
    (aus / "report.html").write_text(
        f'<title>AI-Puls Teamleitung</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<style>{CSS}</style>\n'
        f'<div class="wrap">{seite(alle, True)}</div><script>{TABJS}</script><script>{JS}</script>', encoding="utf-8")
    (aus / "teamseite.html").write_text(
        f'<title>AI-Puls Team</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<style>{CSS}</style>\n'
        f'<div class="wrap">{team}</div><script>{TABJS}</script>', encoding="utf-8")
    print("output/team-einfach.html, output/teamseite.html und output/report.html gebaut.")


if __name__ == "__main__":
    main()
