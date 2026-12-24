"""Aussehen der Webseite (Aziz 24.12.2026: mit Bildern, so wie bei Google, alles ansehnlicher).

Enthält das Google-artige Kartendesign (CSS, wird nach dem übrigen CSS geladen) und die Titelbilder
für die eigenen Beiträge (Tipps, Workshops, Ideen).

Karte mit Bild: <article class="wcard mitbild"><div class="kb"><img …><span class="bq">Nachweis</span></div>
                <div class="kt">Inhalt</div></article>
"""

# Titelbilder der eigenen Beiträge: Motiv (Emojis) und Farbverlauf
TITELBILDER = {
    "galvanik": ("🏭", "⚗️", "🔩", "#0e7490", "#22d3ee"), "station": ("✅", "📋", "🔩", "#334155", "#0891b2"),
    "neuheit": ("🚀", "🔭", "⚙️", "#2563eb", "#7dd3fc"), "fehler": ("🔍", "🔬", "🩹", "#7c3aed", "#c4b5fd"),
    "material": ("🧲", "🔩", "🧱", "#b45309", "#fcd34d"), "wartung": ("🔧", "🛠️", "⚙️", "#475569", "#cbd5e1"),
    "labor": ("🧪", "⚗️", "🔬", "#0891b2", "#a5f3fc"), "kosten": ("💶", "🪙", "📈", "#15803d", "#86efac"),
    "team": ("🤝", "👷", "💬", "#c2410c", "#fdba74"), "sicherheit": ("⚠️", "🥽", "🧤", "#dc2626", "#fca5a5"),
    "tipp": ("💡", "📌", "✨", "#0e7490", "#fde68a"),
    "prompts": ("✍️", "💬", "🤖", "#7c3aed", "#f0abfc"), "appbau": ("📱", "🧩", "✨", "#db2777", "#fdba74"),
    "tvlook": ("📺", "🍿", "🎬", "#7e22ce", "#f9a8d4"), "claudesmart": ("🏠", "💡", "🔌", "#c2410c", "#fcd34d"),
    "werkstatt": ("🛠️", "💻", "🤖", "#6d28d9", "#f9a8d4"), "automatisierung": ("⚡", "🔁", "🤖", "#0369a1", "#7dd3fc"),
    "tueftler": ("🔧", "🔋", "💡", "#0e7490", "#c4b5fd"), "solar": ("☀️", "🔋", "🌱", "#d97706", "#fde68a"),
    "haare": ("💇", "🧬", "🔬", "#b45309", "#fcd34d"), "sexualitaet": ("❤️", "🧬", "🩺", "#be123c", "#fda4af"),
    "magen": ("🍽️", "🧬", "🌿", "#0f766e", "#99f6e4"),
}


def titelbild(thema: str, variante: int = 0) -> str:
    """Farbiges Titelbild für einen eigenen Beitrag. Die Variante tauscht das große Motiv, damit
    zwei Karten zum selben Thema nicht gleich aussehen."""
    *motive, c1, c2 = TITELBILDER.get(thema, TITELBILDER["tipp"])
    n = variante % len(motive)
    gross, k1, k2 = motive[n:] + motive[:n]
    return (f'<div class="kb gemalt" style="--c1:{c1};--c2:{c2}" aria-hidden="true">'
            f'<i class="g1">{gross}</i><i class="g2">{k1}</i><i class="g3">{k2}</i></div>')


CSS = """
:root{--bg:#f0f4f9;--fl:#fff;--fl2:#eef2f8;--tx:#1f1f1f;--tx2:#4b5563;--tx3:#6b7280;--rand:#e1e6ee;--blau:#0b57d0;
 --schatten:0 1px 2px rgba(31,41,55,.05);--r:20px}
@media(prefers-color-scheme:dark){:root{--bg:#131314;--fl:#1f2023;--fl2:#2a2c30;--tx:#e8eaed;--tx2:#bdc1c6;--tx3:#9aa0a6;--rand:#33363b;
 --blau:#a8c7fa;--schatten:none}}
body,body:not(#x){background:var(--bg)}
h1,h2,h3,.brand,.mlogo,.rkopf2 h2,.czw{font-family:Inter,system-ui,-apple-system,Roboto,sans-serif!important;letter-spacing:-.02em}
/* Kopf */
.mkopf{background:color-mix(in srgb,var(--bg) 94%,transparent);border-bottom:0;box-shadow:0 1px 0 var(--rand)}
.mkin{height:66px;padding:0 20px}.mlogo{font-size:21px;font-weight:800}
.suche{height:46px;border:0;background:var(--fl);box-shadow:0 1px 3px rgba(60,64,67,.16);max-width:none;min-width:0}
.suche input{min-width:0;width:100%}
.mtabs{height:50px;gap:6px;padding:0 20px 8px;scroll-behavior:smooth;-webkit-mask-image:linear-gradient(90deg,#000 92%,transparent);mask-image:linear-gradient(90deg,#000 92%,transparent)}
.mtabs::after{content:"";flex:0 0 40px;height:1px}
.mtabs a{border-radius:999px;padding:8px 16px;color:var(--tx2)}
.mtabs a:hover{background:var(--fl)}
.mtabs a.an{background:color-mix(in srgb,var(--blau) 15%,var(--fl));color:var(--blau)}
.mpanel{background:none;border:0;backdrop-filter:none;-webkit-backdrop-filter:none;margin:4px auto 30px;padding:14px 20px}
.mstand{font-size:13px;color:var(--tx3);margin:0 2px 14px}
/* Meldungen */
.mgrid{grid-auto-rows:auto;gap:18px;grid-template-columns:repeat(auto-fill,minmax(290px,1fr))}
.mc{border:0;border-radius:var(--r);box-shadow:var(--schatten)}
.mc:hover{transform:none;box-shadow:0 4px 18px rgba(31,41,55,.13)}
.mc:active{transform:scale(.99)}
.mi{position:relative;overflow:hidden}
.mi[data-i]{background:linear-gradient(135deg,color-mix(in srgb,var(--c) 24%,var(--fl)),color-mix(in srgb,var(--c) 55%,var(--fl)))}
.mi[data-i]::before{content:attr(data-i);position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:64px}
.mi img,.lb img,.kb img,.kb video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.mc .mi{flex:0 0 auto;aspect-ratio:16/9}
.mc .mb{padding:14px 18px 16px;gap:8px}
.mc h3{font-weight:650;font-size:18px;line-height:1.32;-webkit-line-clamp:4}
.mc .mt{font-size:14.5px;line-height:1.5;color:var(--tx2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mc .ms{margin-top:auto;padding-top:4px;font-size:13px}
.mc .kf{margin-top:0}
.av{position:relative;flex:0 0 22px;height:22px;border-radius:50%;overflow:hidden;font-size:11.5px}
.av img{position:absolute;inset:0;width:100%;height:100%;background:#fff;object-fit:contain}
.mc .neu,.hero .neu{position:absolute;top:12px;left:12px;z-index:3;background:rgba(255,255,255,.94);color:#0b57d0;font-size:11.5px;padding:3px 10px;box-shadow:0 1px 4px rgba(0,0,0,.2)}
/* große Meldung am Anfang jeder Rubrik: Bild links, Text rechts */
.mc.ov{grid-column:1/-1;min-height:0;flex-direction:row}
.mc.ov::after{display:none}
.mc.ov .mi{position:relative;inset:auto;flex:0 0 58%;aspect-ratio:16/10}
.mc.ov .mb{position:static;padding:24px 26px 22px;justify-content:center}
.mc.ov h3{color:var(--tx);font-size:25px;line-height:1.24;letter-spacing:-.02em;-webkit-line-clamp:6}
.mc.ov .mt{font-size:15.5px;-webkit-line-clamp:4}
.mc.ov .ms{color:var(--tx3);margin-top:4px}.mc.ov .ms b{color:var(--tx2)}.mc.ov .kf{color:var(--c)}
/* Aufmacher */
.hero{grid-column:1/-1;border-radius:26px;aspect-ratio:16/9;max-height:520px;width:100%;margin-bottom:18px;isolation:isolate}
.hero .slide::after{background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.86));z-index:1}
.hero .slide{pointer-events:none}.hero .slide.an{pointer-events:auto}
.hero .slide .mi[data-i]::before{font-size:120px}
.hero .mb{bottom:34px;padding:0 30px}.hero h2{font-size:32px;line-height:1.18;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.hero .ms{font-size:14px}
.hpfeil{width:44px;height:44px;border-radius:50%;background:rgba(0,0,0,.38);font-size:24px;line-height:1;display:none}
@media(hover:hover){.hpfeil{display:block}}
.punkte{bottom:14px}
/* Kacheln */
.wg{border:0;border-radius:var(--r);box-shadow:var(--schatten);padding:18px 20px}
.wg h4{font-size:15.5px;font-weight:700;margin-bottom:10px}
.wg h4,.wcard h3{letter-spacing:-.01em}
.heimat{gap:18px;margin-bottom:18px}
.wbtn{min-height:40px;padding:9px 18px;font-size:14px}
.topst{grid-row:auto;grid-column:1/-1}
.topst .tl{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:4px 26px}
.topst a,.topst a:last-child{display:flex;gap:14px;align-items:center;justify-content:space-between;border:0;padding:9px 0}
.topst a>span{flex:1;min-width:0}.topst a b{font-size:15px}.topst .ms{margin-bottom:4px}.topst .ms b{font-size:12.5px}
.topst .mi{flex:0 0 92px;height:68px;border-radius:12px}.topst .mi[data-i]::before{font-size:28px}
.lokalw .lb{position:relative;overflow:hidden;flex-basis:88px;height:62px;border-radius:12px}
.lokalw .ln{display:none}.lokalw .lt b{font-size:15px}
.werkw:has(>.gemalt){padding-top:0}.werkw>.kb.gemalt{height:auto;flex:1;min-height:150px;margin:0 -20px 14px}
/* Rubrik-Überschrift */
.rkopf2{margin:34px 2px 14px}.rkopf2 h2{font-size:23px;font-weight:700}.rkopf2 .linie{display:none}
.rkopf2 .sicon{width:40px;height:40px;border-radius:50%;font-size:21px}
.czw{font-size:21px;font-weight:700;margin-top:14px}
.mehr{height:48px;padding:0 30px;font-size:15px;color:var(--blau);border:0;box-shadow:var(--schatten)}
/* eigene Beiträge */
.wcard{border-radius:var(--r);border-color:transparent;padding:22px 24px}
.wcard.haupt{border:0;background:var(--fl)!important}
.wcard h3{font-size:22px;font-weight:700;line-height:1.25}
.wcard p{font-size:15.5px}.wcard p.werkzeug{font-size:13px}.wcard:not(.mitbild)>.kt{padding:0}
.wgrid>*,.rechner label{min-width:0}.rechner select,.rechner input{width:100%;min-width:0}.werkw p{margin-bottom:12px}
.wside{gap:18px}.wgrid{gap:18px}
.eyebrow{letter-spacing:.04em;text-transform:none;font-size:13.5px}
.wcard.mitbild{padding:0;overflow:hidden;display:flex;flex-direction:column}
.kb{position:relative;aspect-ratio:16/9;overflow:hidden;background:var(--fl2)}
.kt{padding:18px 22px 22px;flex:1}
.kb.weg{display:none}
.bq{position:absolute;right:8px;bottom:8px;max-width:calc(100% - 16px);font-size:11px;line-height:1.3;color:#fff;background:rgba(0,0,0,.55);padding:2px 8px;border-radius:999px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kb.gemalt{aspect-ratio:auto;height:190px;background:radial-gradient(circle at 82% 12%,var(--c2) 0,transparent 52%),radial-gradient(circle at 8% 100%,color-mix(in srgb,var(--c2) 55%,var(--c1)) 0,transparent 48%),var(--c1)}
.kb.gemalt::before{content:"";position:absolute;left:50%;top:50%;width:230px;height:230px;margin:-115px;border-radius:50%;background:rgba(255,255,255,.2);box-shadow:0 0 0 38px rgba(255,255,255,.09)}
.kb.gemalt i{position:absolute;font-style:normal;line-height:1;filter:drop-shadow(0 8px 10px rgba(0,0,0,.24))}
.kb .g1{font-size:92px;left:50%;top:50%;transform:translate(-50%,-50%)}
.kb .g2{font-size:44px;left:16%;top:20%;transform:rotate(-12deg)}.kb .g3{font-size:44px;right:16%;bottom:16%;transform:rotate(10deg)}
.tkarte{background:var(--fl);border-radius:16px;padding:16px 18px;box-shadow:var(--schatten)}
.tkarte.mitbild{padding:0;overflow:hidden;border-left:0!important}
.tkarte.mitbild .kb.gemalt{height:104px}.tkarte.mitbild .kb::before{transform:scale(.55)}
.tkarte.mitbild .g1{font-size:50px}.tkarte.mitbild .g2,.tkarte.mitbild .g3{font-size:26px}
.tkarte.mitbild .kt{padding:14px 18px 18px}
.tkarte b{font-size:16.5px;line-height:1.3}.tkarte p{font-size:15px;line-height:1.5}
.tgrid{gap:16px;grid-template-columns:repeat(auto-fill,minmax(270px,1fr))}
.wcard .tkarte{background:var(--fl2);box-shadow:none}
.kopieren{min-height:36px;padding:7px 14px;font-size:13.5px;border-radius:999px;background:#0b57d0}
.prompt{border-radius:16px;margin-top:14px}.prompt pre{font-size:14px}
@media(prefers-color-scheme:dark){.terminw .tz b{color:#5eead4}.muellw .raus{color:#f87171}.kf,.wcard .eyebrow{filter:brightness(1.45)}}
/* Lese-Ansicht */
.lkarte{border-radius:26px}.lbild{position:relative}.ltext h2{font-size:28px}
/* zwei Spalten (Tablet hochkant): einzelne letzte Karte füllt die ganze Zeile */
@media(min-width:661px) and (max-width:963px){
 .rgrid>.rezept:last-child:nth-child(odd){grid-column:1/-1;flex-direction:row}.rgrid>.rezept:last-child:nth-child(odd) .rbild{flex:0 0 40%}
 .mgrid.rub>.mc:last-child:nth-child(even){grid-column:1/-1;flex-direction:row}
 .mgrid.rub>.mc:last-child:nth-child(even) .mi{flex:0 0 42%}
 .mgrid.rub>.mc:last-child:nth-child(even) .mb{justify-content:center}.mgrid.rub>.mc:last-child:nth-child(even) .ms{margin-top:0}
}
@media(min-width:964px){.mc.ov .mi{flex-basis:62%}}
@media(min-width:661px) and (max-width:1000px){.wgrid .wside{display:grid;grid-template-columns:1fr 1fr}.wgrid .wside>:last-child:nth-child(odd){grid-column:1/-1}}
@media(max-width:660px){.mpanel{padding:8px 12px;margin-top:0}.mgrid{grid-template-columns:1fr;gap:14px}.mc{min-height:0}
 .mc.ov{flex-direction:column}.mc.ov .mi{flex:0 0 auto;aspect-ratio:16/9}.mc.ov .mb{padding:14px 18px 16px}.mc.ov h3{font-size:21px}
 .hero{min-height:0;aspect-ratio:4/3.4;border-radius:22px}.hero h2{font-size:23px}.hero .mb{padding:0 18px}
 .suche{display:flex;height:42px}.mkin{gap:10px;padding:0 12px}.mlogo{font-size:16px}.mtabs{padding:0 12px 8px}
 .kb.gemalt{height:160px}}
"""

JS = """
(function(){
 // Fotos, die nicht laden oder winzig sind, weichen dem Symbolbild dahinter
 const schau=i=>{if(i.complete&&i.naturalWidth<(i.closest('.av')?1:120))i.remove();};
 document.querySelectorAll('.mi img,.av img,.lb img').forEach(i=>{if(i.complete&&i.currentSrc)schau(i);
  i.addEventListener('load',()=>schau(i));i.addEventListener('error',()=>i.remove());});
 // Aufmacher mit dem Finger weiterwischen
 const h=document.querySelector('.hero');
 if(h){let x=null,y=0;h.addEventListener('touchstart',e=>{x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
  h.addEventListener('touchend',e=>{if(x===null)return;const t=e.changedTouches[0],d=t.clientX-x;x=null;
   if(Math.abs(d)>45&&Math.abs(d)>Math.abs(t.clientY-y))h.querySelector(d<0?'.hpfeil.r':'.hpfeil.l').click();},{passive:true});}
})();
"""
