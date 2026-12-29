"""DJI Neo 2 (nur Drohne): die zwei günstigsten Preise und der Preisverlauf (Aziz 30.12.2026, er will sie kaufen).

Die Preise kommen bei jedem Lauf aus dem Preisvergleich von heise/Geizhals. Gezeigt werden nur Neuware
und bekannte Händler aus HAENDLER, die bald liefern können, gerechnet mit Versand nach Deutschland.
Der günstigste Preis jedes Tages wandert in neo2_preise.json. Die Datei liegt im Zwischenspeicher von
GitHub und zur Sicherheit auch neben der Webseite.
"""
import datetime as dt
import html
import json
import re
import urllib.request

QUELLE = "https://preisvergleich.heise.de/dji-neo-2-a3652700.html"
SICHERUNG = "https://postmen1971.github.io/zeitung/neo2_preise.json"
UA = "Mozilla/5.0 (compatible; MorgenKnaller/1.1; private Zeitung)"
UVP = 239.00

# Bekannte Händler: Name im Preisvergleich (klein) -> (Anzeige, feste Produktseite oder "")
HAENDLER = {
    "amazon.de": ("Amazon", "https://www.amazon.de/dp/B0FJ1S18HF"),
    "coolblue": ("Coolblue", "https://www.coolblue.de/produkt/971928/dji-neo-2.html"),
    "galaxus": ("Galaxus", "https://www.galaxus.de/de/s1/product/dji-neo-2-drone-only-19-min-151-g-12-mpx-drohne-63883816"),
    "mediamarkt": ("MediaMarkt", ""), "mediamarkt.de": ("MediaMarkt", ""), "saturn": ("Saturn", ""), "saturn.de": ("Saturn", ""),
    "expert.de": ("expert", ""), "euronics.de": ("EURONICS", ""), "euronics": ("EURONICS", ""), "otto": ("OTTO", ""), "otto.de": ("OTTO", ""),
    "cyberport.de": ("Cyberport", ""), "computeruniverse.net": ("computeruniverse", ""), "alternate": ("Alternate", ""), "alternate.de": ("Alternate", ""),
    "notebooksbilliger.de": ("notebooksbilliger.de", ""), "mindfactory": ("Mindfactory", ""), "reichelt.de": ("reichelt", ""),
    "conrad.de": ("Conrad", ""), "conrad": ("Conrad", ""), "proshop.de": ("Proshop", ""), "jacob elektronik direkt": ("JACOB", ""),
    "foto koch": ("Foto Koch", ""), "foto köster": ("Foto Köster", ""), "foto erhardt": ("Foto Erhardt", ""),
    "calumet photo video": ("Calumet", ""), "kamera express": ("Kamera Express", ""), "globe flight": ("Globe Flight", ""), "dji": ("DJI Store", ""),
}
KEINE_NEUWARE = re.compile(r"gebraucht|refurbished|generalüberholt|b-ware|retoure|combo|bundle|akku für|propeller", re.I)
NICHT_DA = re.compile(r"nicht (vorrätig|verfügbar|lagernd)|ausverkauft|vorbestell", re.I)

# Belegte Preise aus der Zeit vor der eigenen Messung (Neuware, nur Drohne, ohne Gutschein-Code)
DROHNEN = "https://www.drohnen.de/71282/dji-neo-2-black-friday/"
BELEGT = [
    ("2025-11-13", 239.00, "DJI (Verkaufsstart)", DROHNEN),
    ("2025-11-14", 201.99, "Amazon", DROHNEN),
    ("2025-11-28", 201.99, "Amazon", DROHNEN),
    ("2026-02-17", 201.99, "Amazon", DROHNEN),
    ("2026-09-21", 201.99, "Amazon", "https://www.drohnen.de/91936/dji-prime-deal-days-2026/"),
    ("2026-10-02", 197.47, "MediaMarkt", DROHNEN),
    ("2026-10-05", 197.47, "MediaMarkt", "https://www.drohnen.de/91936/dji-prime-deal-days-2026/"),
    ("2026-10-27", 201.99, "Coolblue", DROHNEN),
    ("2026-11-12", 201.99, "Amazon", DROHNEN),
    ("2026-12-25", 201.80, "Amazon", "https://trackpin.co/de/p/B0FJ1S18HF"),
    ("2026-12-29", 201.90, "Amazon", QUELLE),
]

STAND = {}      # {"zeit": ISO, "angebote": [...], "verlauf": {tag: [preis, händler]}}


def euro(x) -> str:
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def _zahl(t) -> float:
    return float(re.sub(r",-+$", ",00", t.strip()).replace(".", "").replace(",", "."))


def _text(h) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def _teil(block, klasse) -> str:
    m = re.search(rf'<div\s+class="{klasse}[^"]*"[^>]*>(.*?)(?=<div\s+class="offer__|$)', block, re.S)
    return m.group(1) if m else ""


def versandkosten(t):
    """Günstigster Versand aus dem Zahlungstext; None, wenn nichts Lesbares dasteht."""
    if re.match(r".{0,90}?(GRATISVERSAND|kostenfrei)", t):
        return 0.0
    m = re.search(r"€\s*(\d+(?:,(?:\d+|-+))?)", t)
    return _zahl(m.group(1)) if m else None


def angebote_lesen(seite: str) -> list:
    """Angebote bekannter Händler, günstigste zuerst (mit Versand)."""
    beste = {}
    for block in re.split(r'<div\s+class="offer\s+offer--', seite)[1:]:
        status = re.match(r"\w+", block)
        preis = re.search(r'class="gh_price">\s*(?:ab\s*)?€\s*([\d.]+,(?:\d+|-+))', block)
        name = re.search(r'data-merchant-name="([^"]*)"', block)
        if not (status and preis and name):
            continue
        eintrag = HAENDLER.get(html.unescape(name.group(1)).strip().lower())
        land = re.search(r"/flags/(\w+)\.svg", block)
        lieferung, details = _text(_teil(block, "offer__delivery-time")), _text(_teil(block, "offer__details"))
        # „unavailable“ heißt im Preisvergleich: nicht da oder erst in vielen Tagen
        if not eintrag or not land or land.group(1) != "de" or status.group(0) == "unavailable" \
                or NICHT_DA.search(lieferung) or KEINE_NEUWARE.search(details):
            continue
        versand = versandkosten(_text(_teil(block, "offer__delivery-payment")))
        if versand is None:
            continue
        redir = re.search(r'href="(https://preisvergleich\.heise\.de/redir/[\w-]+)"', block)
        a = {"haendler": eintrag[0], "preis": _zahl(preis.group(1)), "versand": versand,
             "lieferung": re.sub(r"\s*Stand:.*", "", lieferung)[:60],
             "link": eintrag[1] or (redir.group(1) if redir else QUELLE)}
        a["gesamt"] = round(a["preis"] + versand, 2)
        if not 100 <= a["gesamt"] <= 400:      # Lesefehler oder falsches Produkt
            continue
        if a["haendler"] not in beste or a["gesamt"] < beste[a["haendler"]]["gesamt"]:
            beste[a["haendler"]] = a
    return sorted(beste.values(), key=lambda a: a["gesamt"])


def _holen(url) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "de"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def holen(datei) -> None:
    """Preise abrufen und den Tagespreis merken. Klappt der Abruf nicht, bleibt der letzte Stand stehen."""
    STAND.clear()
    for lesen in (lambda: datei.read_text("utf-8"), lambda: _holen(SICHERUNG)):
        try:
            STAND.update(json.loads(lesen()))
            break
        except Exception:
            continue
    STAND.setdefault("verlauf", {})
    try:
        liste = angebote_lesen(_holen(QUELLE))
        if not liste:
            raise ValueError("keine passenden Angebote gelesen")
        STAND["angebote"], STAND["zeit"] = liste[:2], dt.datetime.now().isoformat(timespec="minutes")
        tag, a = dt.date.today().isoformat(), liste[0]
        alt = STAND["verlauf"].get(tag)
        if not alt or a["gesamt"] < alt[0]:
            STAND["verlauf"][tag] = [a["gesamt"], a["haendler"]]
        print("  DJI Neo 2: " + ", ".join(f"{x['haendler']} {euro(x['gesamt'])}" for x in liste[:5]))
    except Exception as ex:
        print(f"  DJI Neo 2: Preise nicht abrufbar ({type(ex).__name__}: {ex}) – letzter Stand bleibt")
    datei.write_text(json.dumps(STAND, ensure_ascii=False), "utf-8")


def demo() -> None:
    STAND.clear()
    STAND.update({"zeit": dt.datetime.now().isoformat(timespec="minutes"), "verlauf": {}, "angebote": [
        {"haendler": h, "preis": p, "versand": 0, "gesamt": p, "lieferung": l, "link": QUELLE}
        for h, p, l in (("Beispiel-Händler A", 201.90, "Auf Lager"), ("Beispiel-Händler B", 201.95, "Lieferzeit: 1 Werktag"))]})


def punkte() -> list:
    """Alle Preispunkte (Datum, Preis, Händler), älteste zuerst; eigene Messungen gehen vor."""
    p = {t: (preis, h) for t, preis, h, _ in BELEGT}
    p.update({t: tuple(v) for t, v in STAND.get("verlauf", {}).items()})
    return [(dt.date.fromisoformat(t), *p[t]) for t in sorted(p)]


def kurve(p) -> str:
    """Treppenkurve als SVG: Ein Preis gilt, bis ein neuer belegt ist."""
    B, H, L, R, O, U = 720, 280, 68, 16, 18, 34
    t0, t1 = p[0][0], max(p[-1][0], p[0][0] + dt.timedelta(days=1))
    schritt = 10
    lo = int(min(x[1] for x in p) // schritt) * schritt - schritt
    hi = int(max(x[1] for x in p) // schritt) * schritt + schritt
    while (hi - lo) / schritt > 7:
        schritt *= 2
    X = lambda d: L + (B - L - R) * (d - t0).days / (t1 - t0).days
    Y = lambda v: O + (H - O - U) * (hi - v) / (hi - lo)
    s = []
    for v in range(lo, hi + 1, schritt):
        s.append(f'<line x1="{L}" x2="{B - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="n2g"/>'
                 f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v} €</text>')
    monate = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
    alle, d = [], (t0.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
    while d <= t1:
        alle.append(d)
        d = (d + dt.timedelta(days=32)).replace(day=1)
    for d in alle[::max(1, -(-len(alle) // 7))]:
        if L + 14 < X(d) < B - R - 14:
            s.append(f'<text x="{X(d):.1f}" y="{H - 10}" text-anchor="middle">{monate[d.month - 1]} {d:%y}</text>')
    weg = f"M{X(p[0][0]):.1f} {Y(p[0][1]):.1f}" + "".join(f"H{X(d):.1f}V{Y(v):.1f}" for d, v, _ in p[1:])
    s.append(f'<path d="{weg}" class="n2l"/>')
    tief = min(p, key=lambda x: x[1])
    for x in {tief, p[-1]}:
        s.append(f'<circle cx="{X(x[0]):.1f}" cy="{Y(x[1]):.1f}" r="5" class="n2p"/>')
    if tief[1] < p[-1][1]:
        anker = "end" if X(tief[0]) > B * .75 else "middle"
        s.append(f'<text x="{X(tief[0]):.1f}" y="{Y(tief[1]) + 21:.1f}" text-anchor="{anker}" class="n2t">Tiefstpreis {euro(tief[1])}</text>')
    s.append(f'<text x="{B - R}" y="{Y(p[-1][1]) - 12:.1f}" text-anchor="end" class="n2t">zuletzt {euro(p[-1][1])}</text>')
    daten = html.escape(json.dumps([[round(X(d), 1), round(Y(v), 1), f"{d:%d.%m.%Y}", euro(v), h] for d, v, h in p], ensure_ascii=False))
    return (f'<div class="n2k" data-p="{daten}"><svg viewBox="0 0 {B} {H}" role="img" aria-label="Preisverlauf der DJI Neo 2 von '
            f'{t0:%d.%m.%Y} bis {t1:%d.%m.%Y}, Tiefstpreis {euro(tief[1])}, zuletzt {euro(p[-1][1])}">{"".join(s)}'
            f'<g class="n2h" visibility="hidden"><line y1="{O}" y2="{H - U}"/><circle r="6" class="n2p"/></g></svg>'
            f'<div class="n2tip" hidden></div></div>')


CSS = """
.neo2{--k:#0b57d0;margin:6px 0 18px}@media(prefers-color-scheme:dark){.neo2{--k:#8ab4f8}}
.n2a{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px;margin:16px 0 14px}
.n2a a{display:block;background:var(--fl2);border-radius:16px;padding:16px 18px;color:var(--tx);text-decoration:none}
.n2a b{display:block;font-size:32px;line-height:1.2;letter-spacing:-.02em;margin:2px 0}
.n2a span{display:block;font-size:14.5px;color:var(--tx2)}.n2a .hin{color:var(--k);font-weight:700;margin-top:8px}
.neo2 .werkzeug a,.neo2 td a{color:var(--k);text-decoration:underline}
.neo2 h4{font-size:17px;margin:20px 0 6px}
.n2k{position:relative;touch-action:pan-y}.n2k svg{display:block;width:100%;height:auto}
.n2k text{font-size:13px;fill:var(--tx2)}.n2k .n2t{font-weight:700;fill:var(--tx)}
.n2g{stroke:var(--rand);stroke-width:1}.n2l{fill:none;stroke:var(--k);stroke-width:2;stroke-linejoin:round}
.n2p{fill:var(--k);stroke:var(--fl);stroke-width:2}.n2h line{stroke:var(--tx3);stroke-width:1}
.n2tip{position:absolute;top:0;background:var(--tx);color:var(--fl);border-radius:10px;padding:7px 11px;font-size:13.5px;line-height:1.35;pointer-events:none;white-space:nowrap}
.neo2 table{width:100%;border-collapse:collapse;font-size:14.5px;margin-top:8px}.neo2 td,.neo2 th{text-align:left;padding:7px 6px;border-bottom:1px solid var(--rand)}
.neo2 summary{cursor:pointer;padding:12px 0;font-weight:600}
@media(max-width:660px){.n2k text{font-size:20px}}
"""

JS = """
document.querySelectorAll('.n2k').forEach(k=>{const p=JSON.parse(k.dataset.p),s=k.querySelector('svg'),g=k.querySelector('.n2h'),t=k.querySelector('.n2tip');
 const zeig=e=>{const r=s.getBoundingClientRect(),x=(e.clientX-r.left)*720/r.width;
  const q=p.reduce((a,b)=>Math.abs(b[0]-x)<Math.abs(a[0]-x)?b:a);
  g.setAttribute('visibility','visible');const l=g.querySelector('line'),c=g.querySelector('circle');
  l.setAttribute('x1',q[0]);l.setAttribute('x2',q[0]);c.setAttribute('cx',q[0]);c.setAttribute('cy',q[1]);
  t.textContent=q[2]+': '+q[3]+' ('+q[4]+')';t.hidden=false;
  t.style.left=Math.max(0,Math.min(r.width-t.offsetWidth,q[0]*r.width/720-t.offsetWidth/2))+'px';};
 k.addEventListener('pointermove',zeig);k.addEventListener('pointerdown',zeig);
 k.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){g.setAttribute('visibility','hidden');t.hidden=true;}});});
"""


def karte() -> str:
    """Karte ganz oben im Reiter Angebote."""
    e, p, liste = html.escape, punkte(), STAND.get("angebote") or []
    if liste:
        zeit = dt.datetime.fromisoformat(STAND["zeit"])
        alt = (dt.datetime.now() - zeit).total_seconds() > 36 * 3600
        kacheln = "".join(
            f'<a href="{e(a["link"])}" target="_blank" rel="noopener"><span>{n}. {e(a["haendler"])}</span><b>{euro(a["gesamt"])}</b>'
            f'<span>{"Versand kostenlos" if not a["versand"] else "inkl. " + euro(a["versand"]) + " Versand"}'
            f'{" · " + e(a["lieferung"]) if a["lieferung"] else ""}</span><span class="hin">Zum Händler →</span></a>'
            for n, a in enumerate(liste, 1))
        stand = f'Stand {zeit:%d.%m.%Y, %H:%M} Uhr{". Der Preisvergleich war seitdem nicht erreichbar" if alt else ""}.'
        heute, tief = liste[0]["gesamt"], min(p, key=lambda x: x[1])
        if heute <= tief[1]:
            urteil = "So günstig wie noch nie seit Beginn der Aufzeichnung."
        else:
            urteil = f"{euro(heute - tief[1])} über dem bisherigen Tiefstpreis von {euro(tief[1])} ({e(tief[2])}, {tief[0]:%d.%m.%Y})."
        if heute < UVP:
            urteil += f" {euro(UVP - heute)} unter dem Listenpreis von {euro(UVP)}."
    else:
        kacheln, stand, urteil = "", "", "Heute konnten keine aktuellen Preise geladen werden."
    quellen = {t: q for t, _, _, q in BELEGT}
    zeilen = "".join(f'<tr><td>{d:%d.%m.%Y}</td><td>{euro(v)}</td><td>'
                     + (f'<a href="{e(quellen[d.isoformat()])}" target="_blank" rel="noopener">{e(h)}</a>' if d.isoformat() in quellen else e(h))
                     + "</td></tr>" for d, v, h in reversed(p))
    return f"""<style>{CSS}</style><article class="wcard haupt neo2"><span class="eyebrow" style="--c:#0b57d0">🚁 Dein Kaufwunsch</span>
<h3>DJI Neo 2: die zwei günstigsten Preise</h3><p>{urteil}</p>
<div class="n2a">{kacheln}</div>
<p class="werkzeug">Nur die Drohne, ohne Fernsteuerung. Nur Neuware von bekannten Händlern, die bald liefern. {stand}
<a href="{QUELLE}" target="_blank" rel="noopener">Alle Händler im Preisvergleich</a></p>
<h4>So hat sich der günstigste Preis entwickelt</h4>{kurve(p)}
<p class="werkzeug">Bis 29.12.2026 einzelne belegte Preise aus Berichten (ohne Gutschein-Codes), dazwischen läuft die Linie mit dem letzten bekannten Preis weiter. Seitdem misst die Zeitung täglich selbst. Antippen zeigt Tag und Händler.</p>
<details><summary>Alle Preise als Tabelle</summary><table><tr><th>Datum</th><th>Preis</th><th>Händler</th></tr>{zeilen}</table></details>
</article><script>{JS}</script>"""
