# Genera evento.html: landing del evento gratuito "Del miedo a la valentía"
import re
BASE = open('/tmp/base.css').read()
TESTI_CSS = open('/tmp/testi.css').read()
IMG = open('/tmp/manu.txt').read()
home = open('/home/claude/web-manu/home.html').read()

TALLY = 'https://tally.so/r/laq67B'
HOME = 'https://claude.ai/artifact/LyrfuJ1Jcdn8QuPQDXBpon'
HOST = open('/home/claude/web-manu/tools/ev_host.b64').read()

# testimonios elegidos del home (mismo texto)
figs = re.findall(r'        <figure class="tslide".*?</figure>\n', home, re.S)
pick = []
for key in ['Juanmi', 'Nico dejó', 'Mar', 'Lau pasó']:
    pick += [f for f in figs if 'class="tres">' + key in f][:1]
n = len(pick)
pick = [re.sub(r'aria-label="[^"]*"', 'aria-label="%d de %d"' % (i + 1, n), f, count=1) for i, f in enumerate(pick)]

DAYS = [
    ("Día 1", "Martes 1 de diciembre", "Cuestionar", "¿Por qué el esfuerzo y la estrategia no alcanzan?",
     "Vas a ser consciente de los pensamientos y miedos que te están frenando, para poder soltarlos.",
     "Una herramienta para calmar la mente cuando el ruido no te deja avanzar."),
    ("Día 2", "Miércoles 2 de diciembre", "Conectar", "¿Cómo superar el miedo para dejar de pelear con la vida?",
     "Vas a tener herramientas prácticas para superar los momentos difíciles y conectar con tu verdad.",
     "Una meditación para encontrar el miedo en el cuerpo y liberarlo."),
    ("Día 3", "Jueves 3 de diciembre", "Crear", "¿Cómo alcanzar tus metas sin quemarte las pestañas?",
     "Vas a transformar el dolor de tu historia en un para qué que te impulse a tomar acción.",
     "Un ejercicio para pasar del dolor al propósito."),
]
days = ''.join('''        <li class="day" data-day>
          <span class="node" aria-hidden="true"></span>
          <p class="dmeta"><b>%s · %s</b>%s · 7:00 pm</p>
          <h3>%s</h3>
          <p class="dres">%s</p>
          <p class="dtool"><span>Te llevas</span>%s</p>
        </li>
''' % (d, name, date, q, res, tool) for d, date, name, q, res, tool in DAYS)

PROF = [
    ("El Exigente", "a no ser suficiente", "Se mide por el resultado y la vara siempre sube.", "Permiso para equivocarse y valorarse por lo que es."),
    ("El Controlador", "a fracasar", "Carga con todo, no delega y no confía.", "Soltar el resultado, confiar y delegar."),
    ("El Afanado", "a quedarse quieto", "Vive en la prisa, nunca llega y no logra parar.", "Parar sin culpa y estar presente."),
    ("El Paralizado", "a fallar", "Espera estar listo, planea de más y pospone.", "Dar el paso con el miedo al lado."),
    ("El Camaleón", "al rechazo", "Cuida su imagen y hace lo que se espera de él.", "Permiso para decepcionar y poner su verdad primero."),
]
profs = ''.join('''          <article class="svrow">
            <button class="svhead" type="button" aria-expanded="false" aria-controls="pf%02d">
              <span class="svnum">%02d</span>
              <span class="svname">%s<small>Miedo %s</small></span>
              <span class="svprom">%s</span>
              <span class="svpm" aria-hidden="true"></span>
            </button>
            <div class="svbody" id="pf%02d"><div><div class="svgrid">
              <div><p class="svlbl">Lo que necesitas para soltarlo</p><p>%s</p></div>

            </div></div></div>
          </article>
''' % (i+1,i+1,p[0],p[1],p[2],i+1,p[3]) for i,p in enumerate(PROF))

PAIN = ["“Por mucho que hago, nunca es suficiente; siempre siento que pude hacerlo mejor.”",
        "“Vivo corriendo y haciendo mil cosas, pero aún no logro lo que quiero.”",
        "“Sé el potencial que tengo, pero llevo meses aplazando dar el primer paso.”",
        "“Siempre lo doy todo, pero los demás no lo valoran o pasan por encima de mí.”",
        "“Si no lo hago yo, siento que sale mal; no logro soltar y vivo estresado.”"]
pain = ''.join('<li class="pl">%s</li>' % t for t in PAIN)

CSS = BASE + '''
/* ===== Landing: Del miedo a la valentía ===== */
.mm .btn{white-space:nowrap;display:inline-flex;align-items:center;gap:10px;padding:15px 30px;border-radius:999px;background:var(--yellow);color:var(--ink);font-size:16px;font-weight:600;text-decoration:none;transition:background .4s ease}
.mm .btn span{transition:transform .5s cubic-bezier(.16,1,.3,1)}
@media (hover:hover){.mm .btn:hover{background:#F2BD72}.mm .btn:hover span{transform:translateX(5px)}}
.mm .btn:focus-visible{outline:2px solid var(--cream);outline-offset:4px}
.mm .nav .reg{font-size:14px;text-decoration:none;border:1px solid var(--yellow);border-radius:999px;padding:7px 16px;opacity:1}
.mm .wrap{max-width:1080px;margin:0 auto;padding:0 var(--gut)}
.mm .h2{font-size:clamp(1.75rem,3vw,2.5rem);line-height:1.2;text-align:center;margin:0 auto 18px}
.mm .lead{text-align:center;color:var(--soft);margin:0 auto 64px;max-width:520px}
.mm section{border-top:0;padding:0}

/* hero */
.mm .ehero{position:relative;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px var(--gut) 90px;overflow:hidden}
.mm .bubbles{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.mm .ehero > *:not(.bubbles){position:relative}
.mm .ehero .eye.heye{width:76px;margin:0 auto 34px;color:var(--cream)}
.mm .ekick{font-size:14px;color:var(--soft);margin:0 0 18px}
.mm .ekick b{color:var(--yellow);font-weight:600}
.mm .ehero h1{font-size:clamp(2.6rem,6.4vw,5.4rem);line-height:1.05;letter-spacing:-.02em;margin:0 0 26px}
.mm .ehero h1 em,.mm .y{color:var(--yellow);font-style:italic}
.mm .esub{font-size:clamp(16px,1.4vw,19px);line-height:1.6;max-width:560px;margin:0 auto 36px}
.mm .efine{font-size:13px;color:var(--soft);margin:16px 0 0}
.mm .seq{opacity:0;transform:translateY(16px);transition:opacity 1.1s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1)}
.mm .seq.in{opacity:1;transform:none}
.mm .scrollcue{position:absolute!important;bottom:28px;left:0;right:0;text-align:center;font-size:13px;color:var(--soft);margin:0}

/* dolor */
.mm .pain{padding:18vh var(--gut) 8vh;text-align:center}
.mm .pain .q{font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,2vw,1.6rem);margin:0 0 40px}
.mm .plist{list-style:none;padding:0;margin:0 auto;max-width:640px}
.mm .pl{text-wrap:balance;font-size:clamp(17px,1.6vw,20px);line-height:1.5;margin:0 0 22px;opacity:0;transform:translateY(14px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .pl.in{opacity:1;transform:none}
.mm .big{position:relative;height:150vh}
.mm .bigst{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 var(--gut)}
.mm .bigst h2{font-size:clamp(2rem,4.6vw,4rem);line-height:1.15;letter-spacing:-.015em;max-width:980px;margin:0}
.mm .bigst .w{opacity:.14;transition:opacity .6s ease}
.mm .bigst .w.on{opacity:1}

/* los 3 días */
.mm .days{padding:12vh 0 14vh}
.mm .dlist{position:relative;list-style:none;margin:0 auto;padding:0 0 0 56px;max-width:720px}
.mm .dlist::before{content:"";position:absolute;left:11px;top:8px;bottom:8px;width:1px;background:var(--line)}
.mm .dfill{position:absolute;left:11px;top:8px;width:1px;height:var(--fill,0%);max-height:calc(100% - 16px);background:var(--yellow);transition:height .2s linear}
.mm .day{position:relative;margin:0 0 15vh;opacity:.25;transition:opacity .9s cubic-bezier(.16,1,.3,1)}
.mm .day:last-child{margin-bottom:0}
.mm .day.on{opacity:1}
.mm .node{position:absolute;left:-51px;top:6px;width:13px;height:13px;border-radius:50%;border:1px solid var(--soft);background:var(--bg);transition:background .6s ease,border-color .6s ease,box-shadow .6s ease}
.mm .day.on .node{background:var(--yellow);border-color:var(--yellow);box-shadow:0 0 0 6px rgba(237,170,86,.15)}
.mm .dmeta{font-size:14px;color:var(--soft);margin:0 0 12px}
.mm .dmeta b{display:block;font-weight:600;color:var(--yellow);font-size:14px;margin-bottom:2px}
.mm .day h3{font-family:var(--serif);font-size:clamp(1.5rem,2.6vw,2.15rem);line-height:1.25;margin:0 0 16px}
.mm .dres{font-size:16px;line-height:1.7;margin:0 0 16px;max-width:560px}
.mm .dtool{font-size:14px;color:var(--soft);margin:0;padding:12px 16px;border:1px solid var(--line);border-radius:12px;max-width:560px}
.mm .dtool span{display:block;font-size:12px;color:var(--yellow);margin-bottom:2px}

/* perfiles */
.mm .profs{padding:10vh 0 14vh}
.mm .pgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;max-width:1080px;margin:0 auto}
.mm .prof{position:relative;min-height:250px;border:1px solid var(--line);border-radius:16px;overflow:hidden;outline:none;transition:border-color .5s ease,opacity .5s ease}
.mm .pfront,.mm .pback{position:absolute;inset:0;padding:22px 20px;display:flex;flex-direction:column;transition:opacity .6s cubic-bezier(.16,1,.3,1),transform .6s cubic-bezier(.16,1,.3,1)}
.mm .pfront{justify-content:flex-end}
.mm .pfront h3{font-size:19px;margin:0 0 6px}
.mm .pfront p{font-size:14px;color:var(--soft);margin:0}
.mm .pback{background:rgba(237,170,86,.1);opacity:0;transform:translateY(12px);font-size:14px;line-height:1.55}
.mm .pback p{margin:0 0 12px}
.mm .plbl{font-size:12px;color:var(--yellow);margin:0 0 2px!important}
.mm .prof.act .pfront{opacity:0;transform:translateY(-10px)}
.mm .prof.act .pback{opacity:1;transform:none}
.mm .prof.act{border-color:rgba(237,170,86,.5)}
@media (hover:hover){.mm .pgrid:hover .prof:not(:hover){opacity:.45}.mm .prof:hover .pfront{opacity:0;transform:translateY(-10px)}.mm .prof:hover .pback{opacity:1;transform:none}.mm .prof:hover{border-color:rgba(237,170,86,.5)}}
.mm .ptest{text-align:center;font-size:14px;color:var(--soft);margin:36px 0 0}

/* guía */
.mm .guide{padding:10vh 0 14vh}
.mm .ggrid{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:clamp(40px,6vw,96px);align-items:center;max-width:1200px;margin:0 auto}
.mm .gphoto{aspect-ratio:4/5;max-height:72vh;border-radius:16px;background-image:url(__IMG__);background-size:cover;background-position:50% 30%;position:relative;overflow:hidden;clip-path:inset(12% 0 0 0 round 16px);transition:clip-path 1.4s cubic-bezier(.77,0,.175,1)}
.mm .gphoto.in{clip-path:inset(0 0 0 0 round 16px)}
.mm .gphoto span{position:absolute;left:14px;bottom:12px;font-size:12px;color:rgba(242,231,216,.85);background:rgba(13,27,31,.55);padding:4px 10px;border-radius:999px}
.mm .gtext .gk{font-size:14px;color:var(--soft);margin:0 0 10px}
.mm .gtext h2{font-size:clamp(1.6rem,2.4vw,2.2rem);line-height:1.2;margin:0 0 22px}
.mm .gtext p{font-size:16px;line-height:1.75;margin:0 0 16px;color:var(--soft);max-width:640px}
.mm .gtext .gq{font-family:var(--serif);font-size:clamp(1.2rem,1.7vw,1.4rem);line-height:1.45;color:var(--fg);margin:26px 0 0;max-width:680px}

.mm .gend{position:relative;height:170vh}
.mm .gst{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 var(--gut)}
.mm .gst p{text-wrap:balance;font-family:var(--serif);font-size:clamp(1.8rem,3.6vw,3.2rem);line-height:1.2;letter-spacing:-.01em;max-width:1000px;margin:0}
.mm .gst em{color:var(--yellow)}
.mm .gst .w{opacity:.14;transition:opacity .6s ease}
.mm .gst .w.on{opacity:1}

/* final */
.mm .final{position:relative;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:14vh var(--gut);overflow:hidden}
.mm .fglow{position:absolute;left:50%;top:55%;width:130vmax;height:130vmax;border-radius:50%;pointer-events:none;background:radial-gradient(circle,rgba(237,170,86,.34) 0%,rgba(212,126,69,.14) 22%,rgba(212,126,69,.04) 40%,transparent 60%);opacity:var(--go,0);transform:translate(-50%,calc(-50% + var(--gy,30vh))) scale(var(--gs,.55))}
.mm .final > *:not(.fglow){position:relative}
.mm .final h2{font-size:clamp(2rem,4.4vw,3.8rem);line-height:1.12;letter-spacing:-.015em;max-width:900px;margin:0 auto 30px}
.mm .fdet{list-style:none;padding:0;margin:0 auto 38px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.mm .fdet li{font-size:14px;margin:0;padding:8px 16px;border:1px solid var(--line);border-radius:999px;background:rgba(13,27,31,.35)}

/* botón flotante */
.mm .sticky{position:fixed;left:50%;bottom:22px;z-index:20;transform:translate(-50%,140%);transition:transform .8s cubic-bezier(.16,1,.3,1);box-shadow:0 10px 30px rgba(0,0,0,.35)}
.mm .sticky.show{transform:translate(-50%,0)}

/* apertura: la frase central se enciende sola */
.mm .ophr{font-size:clamp(2.2rem,5.4vw,4.6rem);line-height:1.1;letter-spacing:-.02em;max-width:1000px;margin:0 auto}
.mm .ophr em{color:var(--yellow)}
.mm .ophr .w{opacity:.12;transition:opacity .7s ease}
.mm .ophr .w.on{opacity:1}
/* bloque del evento */
.mm .event{min-height:92vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:12vh var(--gut)}
.mm .etitle{font-size:clamp(2.6rem,6.4vw,5.4rem);line-height:1.05;letter-spacing:-.02em;margin:0 0 26px}
.mm .etitle em{color:var(--yellow)}
.mm .rv{opacity:0;transform:translateY(16px);transition:opacity 1.1s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1)}
.mm .rv.in{opacity:1;transform:none}
/* es para ti / no es / te ayudará: tres columnas que aparecen una a una */
.mm .fit{padding:10vh 0 14vh}
.mm .fit .h2{margin-bottom:56px}
.mm .panels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:1080px;margin:0 auto}
.mm .panel{border:1px solid var(--line);border-radius:18px;padding:30px 28px 18px;opacity:0;transform:translateY(18px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1),border-color .5s ease,background .5s ease}
.mm .panel.in{opacity:1;transform:none}
@media (hover:hover){.mm .panels:hover .panel.in:not(:hover){opacity:.4}.mm .panel.in:hover{transform:translateY(-6px) scale(1.02);border-color:rgba(237,170,86,.55);background:rgba(237,170,86,.06);}}
.mm .panel h3{font-family:var(--serif);font-size:20px;line-height:1.3;margin:0 0 22px}
.mm .panel ul{list-style:none;padding:0;margin:0}
.mm .panel li{position:relative;padding-left:22px;margin:0 0 14px;font-size:15px;line-height:1.6}
.mm .panel li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--yellow)}
@media (max-width:900px){.mm .panels{grid-template-columns:1fr;max-width:560px}}

/* perfiles en filas que se abren (mismo formato de servicios del home) */
.mm .svlist{max-width:960px;margin:0 auto;border-top:1px solid var(--line)}
.mm .svrow{border-bottom:1px solid var(--line);opacity:0;transform:translateY(24px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .svrow.in{opacity:1;transform:none}
.mm .svhead{width:100%;display:grid;grid-template-columns:44px minmax(0,1fr) minmax(0,1.1fr) 20px;align-items:center;gap:20px;padding:30px 0;background:none;border:0;color:var(--fg);text-align:left;font:inherit}
.mm .svnum{font-family:var(--serif);font-size:14px;color:var(--soft)}
.mm .svname{font-family:var(--serif);font-size:clamp(1.3rem,2vw,1.6rem);line-height:1.2}
.mm .svname small{display:block;font-family:var(--sans);font-size:13px;color:var(--soft);margin-top:6px}
.mm .svprom{font-size:15px;color:var(--soft);transition:color .4s ease}
.mm .svpm{position:relative;width:16px;height:16px}
.mm .svpm::before,.mm .svpm::after{content:"";position:absolute;left:0;top:7px;width:16px;height:1.5px;background:var(--accent);transition:transform .5s cubic-bezier(.16,1,.3,1)}
.mm .svpm::after{transform:rotate(90deg)}
.mm .svrow.open .svpm::after{transform:rotate(0)}
@media (hover:hover){.mm .svhead:hover .svprom{color:var(--fg)}}
.mm .svrow.open .svprom{color:var(--fg)}
.mm .svhead:focus-visible{outline:2px solid var(--accent);outline-offset:4px;border-radius:6px}
.mm .svbody{display:grid;grid-template-rows:0fr;transition:grid-template-rows .7s cubic-bezier(.77,0,.175,1)}
.mm .svrow.open .svbody{grid-template-rows:1fr}
.mm .svbody>div{overflow:hidden}
.mm .svgrid{display:grid;grid-template-columns:1fr auto;align-items:end;gap:40px;padding:4px 36px 36px 64px}
.mm .svbtn{display:inline-flex;align-items:center;gap:10px;padding:11px 20px;border:1px solid var(--accent);border-radius:999px;font-size:14px;text-decoration:none;white-space:nowrap;transition:background .4s ease,color .4s ease}
.mm .svbtn span{transition:transform .5s cubic-bezier(.16,1,.3,1)}
@media (hover:hover){.mm .svbtn:hover{background:var(--accent);color:var(--ink)}.mm .svbtn:hover span{transform:translateX(4px)}}
.mm .svbtn{display:inline-flex;align-items:center;gap:10px;padding:12px 22px;border:1px solid var(--accent);border-radius:999px;color:var(--fg);font-size:15px;text-decoration:none;white-space:nowrap;transition:background .4s ease,color .4s ease}
.mm .svbtn span{transition:transform .5s cubic-bezier(.16,1,.3,1)}
@media (hover:hover){.mm .svbtn:hover{background:var(--accent);color:var(--ink)}.mm .svbtn:hover span{transform:translateX(4px)}}
.mm .svbtn:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.mm .svlbl{font-size:13px;color:var(--soft);margin:0 0 10px}
.mm .svgrid ul{margin:0;padding-left:18px}
.mm .svgrid li{margin:0 0 8px}
.mm .svgrid p{margin:0 0 12px}
.mm .svmeta{font-size:13px;color:var(--soft)}
@media (max-width:760px){
  .mm .svhead{grid-template-columns:32px minmax(0,1fr) 16px;gap:14px}
  .mm .svprom{grid-column:2;grid-row:2}
  .mm .svpm{grid-column:3;grid-row:1}
  .mm .svgrid{grid-template-columns:1fr;gap:24px;padding:0 0 32px 46px}
  .mm .svact{justify-self:start}
}
@media (prefers-reduced-motion:reduce){.mm .svrow{opacity:1;transform:none}.mm .svbody{transition:none}}

.mm .svname small{margin-top:4px}
/* bloque del evento con foto */
.mm .egrid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(40px,6vw,96px);align-items:center;max-width:1180px;margin:0 auto;width:100%}
.mm .event .etext{text-align:left}
.mm .event .etext .etitle{font-size:clamp(2.6rem,5.4vw,4.8rem)}
.mm .event .etext .esub{margin-left:0;margin-right:0}
.mm .ephoto{aspect-ratio:4/5;border-radius:18px;background:url(__HOST__) 50% 30%/cover;clip-path:inset(14% 0 0 0 round 18px);opacity:0;transform:scale(1.04);transition:clip-path 1.4s cubic-bezier(.77,0,.175,1),opacity .8s ease,transform 1.8s cubic-bezier(.16,1,.3,1)}
.mm .ephoto.in{clip-path:inset(0 0 0 0 round 18px);opacity:1;transform:none}
@media (max-width:860px){.mm .egrid{grid-template-columns:1fr;gap:36px}.mm .ephoto{order:-1;max-width:260px;width:62%;margin:0 auto}.mm .event .etext{text-align:center}.mm .event .etext .esub{margin-left:auto;margin-right:auto}}
/* títulos siempre en crema aunque el sitio tenga otro color para h1/h2/h3 */
.mm h1,.mm h2,.mm h3{color:var(--fg)}

/* medidor: del miedo a la valentía (sube) */
.mm .depth .dot{top:auto;bottom:0}

@media (max-width:900px){.mm .pgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.mm .prof:last-child{grid-column:1/-1}}
@media (max-width:760px){
  .mm .ggrid{grid-template-columns:1fr}
  .mm .gphoto{max-width:420px}
  .mm .dlist{padding-left:44px}
  .mm .node{left:-39px}
  .mm .prof{min-height:210px}
  .mm .nav .reg{padding:6px 12px;font-size:13px}
  .mm .testi h2{margin-bottom:40px}
  .mm .sticky{padding:12px 22px;font-size:15px;bottom:16px}
  .mm .scrollcue{display:none}
}
@media (prefers-reduced-motion:reduce){.mm .ephoto{opacity:1;clip-path:none;transform:none}.mm .panel{opacity:1;transform:none}.mm .gst .w{opacity:1}.mm .gend{height:auto}.mm .gst{position:relative;min-height:80vh}.mm .ophr .w{opacity:1}.mm .rv,.mm .seq,.mm .pl,.mm .day{opacity:1;transform:none;transition:none}.mm .bigst .w{opacity:1}.mm .gphoto{clip-path:none}.mm .fglow{--go:1;--gy:0px;--gs:1}}
''' + TESTI_CSS + '''
.mm .eye .lid{fill:none;stroke:currentColor;stroke-width:3.4;stroke-linejoin:round}
'''
CSS = CSS.replace('__IMG__', IMG).replace('__HOST__', HOST)

HTML = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Del miedo a la valentía · Evento gratuito con Manuel Marín</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital@0;1&family=Open+Sans:wght@400;600&display=swap">
<style>
html,body{margin:0;background:#000}
''' + CSS + '''
</style>
</head>
<body>
<div class="mm">
  <header class="nav">
    <a class="logo" href="''' + HOME + '''" target="_top"><div class="eye" data-eye></div><span>Manuel Marín</span></a>
    <nav><a class="reg" href="''' + TALLY + '''" target="_blank" rel="noopener">Quiero mi cupo</a></nav>
  </header>
  <div class="depth" aria-hidden="true"><b data-depth>Miedo</b><div class="gauge"><div class="dot"></div></div><span>frecuencia</span></div>

  <main>
    <section class="ehero" data-open aria-label="Mensaje central">
      <canvas class="bubbles" aria-hidden="true"></canvas>
      <div class="eye heye seq" data-eye></div>
      <h1 class="ophr">No hay que quemarse las pestañas para alcanzar <em>los sueños.</em></h1>
      <p class="scrollcue seq" aria-hidden="true">Sigue bajando ↓</p>
    </section>

    <section class="pain" aria-labelledby="pq">
      <p class="q" id="pq">¿Te pasa esto?</p>
      <ul class="plist">''' + pain + '''</ul>
    </section>

    <section class="event" data-event aria-labelledby="eh">
      <div class="egrid">
        <div class="etext">
          <p class="ekick rv"><b>Evento gratuito en vivo</b> · 1, 2 y 3 de diciembre · 7:00 pm (hora Colombia)</p>
          <h2 id="eh" class="etitle rv">Del miedo<br>a la <em>valentía.</em></h2>
          <p class="esub rv">Tres clases en vivo para que dejes de quemarte las pestañas por tus metas y empieces a avanzar desde la confianza.</p>
          <div class="rv"><a class="btn" href="''' + TALLY + '''" target="_blank" rel="noopener">Quiero mi cupo gratis <span aria-hidden="true">→</span></a>
          <p class="efine">Es gratis. Te enviamos el link de la transmisión al registrarte.</p></div>
        </div>
        <div class="ephoto" data-reveal role="img" aria-label="Manuel Marín sentado y sonriendo"></div>
      </div>
    </section>

    <section class="days" aria-labelledby="dt">
      <div class="wrap">
        <h2 class="h2" id="dt">Lo que vas a vivir</h2>
        <p class="lead">Tres noches, un mismo camino: cuestionar, conectar y crear.</p>
        <ol class="dlist" data-days><span class="dfill" aria-hidden="true"></span>
''' + days + '''        </ol>
      </div>
    </section>

    <section class="profs" aria-labelledby="pt">
      <div class="wrap">
        <h2 class="h2" id="pt">¿Qué miedo te frena?</h2>
        <p class="lead">Son cinco formas de quemarse. En el evento vas a reconocer la tuya y a empezar a soltarla.</p>
        <div class="svlist">
''' + profs + '''        </div>
        <p class="ptest">¿No sabes cuál es el tuyo? <a href="https://manuelmarin.co/test-miedo" target="_blank" rel="noopener">Haz el test</a></p>
      </div>
    </section>

    <section class="fit" aria-labelledby="fitt">
      <div class="wrap">
        <h2 class="h2" id="fitt">¿Este evento es para ti?</h2>
                <div class="panels" data-panels>
          <article class="panel"><h3>Es para ti si…</h3><ul>
            <li>Tienes grandes metas y sientes que tienes que poder con todo.</li>
            <li>Te esfuerzas mucho, pero vives cansado y sin disfrutar el camino.</li>
            <li>Sabes lo que tienes que hacer, pero el miedo te frena o te hace postergar.</li>
            <li>Quieres avanzar desde la confianza en ti y en Dios, no desde la presión.</li></ul></article>
          <article class="panel"><h3>No es para ti si…</h3><ul>
            <li>Buscas una fórmula mágica sin mirar hacia adentro.</li>
            <li>No estás dispuesto a incomodarte ni a ser vulnerable para crecer.</li>
            <li>Crees que lo único que te falta es más información o más esfuerzo.</li></ul></article>
          <article class="panel"><h3>Te ayudará a…</h3><ul>
            <li>Ser consciente de los pensamientos y miedos que te frenan, para poder soltarlos.</li>
            <li>Tener herramientas prácticas para superar los momentos difíciles y conectar con tu verdad.</li>
            <li>Transformar el dolor de tu historia en un para qué que te impulse a tomar acción.</li></ul></article>
        </div>
      </div>
    </section>

    <section class="guide" aria-labelledby="gt">
      <div class="wrap ggrid">
        <div class="gphoto" data-reveal role="img" aria-label="Manuel Marín sonriendo con los ojos cerrados, bajo la luz del sol"></div>
        <div class="gtext">
          <p class="gk">Quién te acompaña</p>
          <h2 id="gt">Soy Manuel Marín, mentor de transformación.</h2>
          <p>Pasé años viviendo desde el miedo de tener que poder con todo, quemándome las pestañas para lograr mis metas, hasta que no aguanté más: me enfermé y perdí lo que llevaba años construyendo.</p>
          <p class="gq">Ahí entendí que el éxito no depende de lo que sabes ni de cuánto te esfuerces, sino de <span class="y">los miedos que no has tenido la valentía de soltar</span>.</p>
        </div>
      </div>

    </section>

    <section class="gend" data-gend aria-label="Lo que hago hoy">
      <div class="gst"><p>Hoy entreno a líderes y marcas personales para que logren metas más grandes sin burnout, <em>desde la confianza en sí mismos y en Dios.</em></p></div>
    </section>

    <section class="testi" aria-labelledby="tt" aria-roledescription="carrusel">
      <h2 id="tt">Lo que pasa cuando <em>dejas de quemarte.</em></h2>
      <div class="tview" data-tcar tabindex="0" aria-label="Testimonios. Usa las flechas para avanzar.">
        <div class="ttrack">
''' + ''.join(pick) + '''        </div>
      </div>
      <div class="tnav"><button type="button" data-tprev aria-label="Testimonio anterior">←</button><span data-tcount aria-live="polite">01 / %02d</span><button type="button" data-tnext aria-label="Testimonio siguiente">→</button></div>
    </section>

    <section class="final" data-final aria-labelledby="ft">
      <div class="fglow" aria-hidden="true"></div>
      <h2 id="ft">Tu versión más <em class="y">valiente</em> empieza con este evento.</h2>
      <ul class="fdet"><li>3 clases en vivo</li><li>1, 2 y 3 de diciembre</li><li>7:00 pm, hora Colombia</li><li>Gratis</li></ul>
      <a class="btn" href="''' + TALLY + '''" target="_blank" rel="noopener">Quiero mi cupo gratis <span aria-hidden="true">→</span></a>
    </section>
  </main>

  <a class="btn sticky" href="''' + TALLY + '''" target="_blank" rel="noopener" aria-hidden="true" tabindex="-1">Quiero mi cupo gratis <span aria-hidden="true">→</span></a>
</div>
<script>
(function(){
  var root=document.querySelector('.mm'); if(!root) return;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
  function clamp01(v){return v<0?0:v>1?1:v}
  function ease(v){return 1-Math.pow(1-v,3)}

  /* ---- Ojo (mismo logo del home: sigue el cursor y parpadea) ---- */
  function q(p0,c,p2,t){var u=1-t;return[u*u*p0[0]+2*u*t*c[0]+t*t*p2[0],u*u*p0[1]+2*u*t*c[1]+t*t*p2[1]]}
  function dq(p0,c,p2,t){return[2*(1-t)*(c[0]-p0[0])+2*t*(p2[0]-c[0]),2*(1-t)*(c[1]-p0[1])+2*t*(p2[1]-c[1])]}
  var L=[10,40],R=[110,40],TS=[.16,.27,.38,.5,.62,.73,.84];
  function geo(k){
    var up=[60,40-42*k],dn=[60,40+40*k],lid='M'+L+' Q'+up+' '+R+' Q'+dn+' '+L+'Z';
    var lashes=TS.map(function(t){var p=q(L,up,R,t),d=dq(L,up,R,t),len=Math.hypot(d[0],d[1])||1,tx=d[0]/len,ty=d[1]/len,nx=ty,ny=-tx;if(ny>0){nx=-nx;ny=-ny}
      var s=(t-.5)*2,lng=(13-Math.abs(s)*3)*(.55+.45*k),mid=[p[0]+nx*lng*.55+tx*s*2,p[1]+ny*lng*.55],end=[p[0]+nx*lng+tx*s*7,p[1]+ny*lng*.92+(1-k)*6];
      return 'M'+p[0].toFixed(1)+' '+p[1].toFixed(1)+' Q'+mid[0].toFixed(1)+' '+mid[1].toFixed(1)+' '+end[0].toFixed(1)+' '+end[1].toFixed(1)});
    return{lid:lid,lashes:lashes};
  }
  var BURST=(function(){var n=16,p=[];for(var i=0;i<n*2;i++){var r=i%2?10.4:17.6,a=Math.PI*i/n-Math.PI/2;p.push((60+r*Math.cos(a)).toFixed(2)+' '+(40+r*Math.sin(a)).toFixed(2))}return 'M'+p.join(' L')+'Z'})();
  var eyes=[],uid=0;
  root.querySelectorAll('[data-eye]').forEach(function(host){
    var id='evEye'+(uid++),g=geo(1);
    host.innerHTML='<svg viewBox="0 -8 120 96" aria-hidden="true"><defs><clipPath id="'+id+'"><path class="clip" d="'+g.lid+'"/></clipPath></defs><g clip-path="url(#'+id+')"><g class="ball"><path class="burst" d="'+BURST+'"/><circle class="pupil" cx="60" cy="40" r="7.8"/><circle class="glint" cx="64.4" cy="35.6" r="2.4"/></g></g><path class="lid" d="'+g.lid+'"/>'+g.lashes.map(function(d){return'<path class="lash" d="'+d+'"/>'}).join('')+'</svg>';
    eyes.push({host:host,ball:host.querySelector('.ball'),clip:host.querySelector('.clip'),lid:host.querySelector('.lid'),lashes:host.querySelectorAll('.lash'),x:0,y:0});
  });
  function setOpen(e,k){var g=geo(k);e.clip.setAttribute('d',g.lid);e.lid.setAttribute('d',g.lid);e.lashes.forEach(function(p,i){p.setAttribute('d',g.lashes[i])})}
  function blink(e){var t0=performance.now();(function f(now){var p=Math.min(1,(now-t0)/170),k=p<.5?1-p*2:(p-.5)*2;setOpen(e,Math.max(.04,k*k*(3-2*k)));if(p<1)requestAnimationFrame(f)})(t0)}
  if(!reduce){(function sched(){setTimeout(function(){eyes.forEach(function(e,i){setTimeout(function(){blink(e)},i*40)});sched()},2600+Math.random()*3800)})()}

  /* ---- Hero: entra paso a paso ---- */
  [].slice.call(root.querySelectorAll('.ehero .seq')).forEach(function(el,i){setTimeout(function(){el.classList.add('in')},reduce?0:250+i*260)});

  /* ---- Burbujas que suben (del fondo hacia la luz) ---- */
  var cv=root.querySelector('.bubbles'),cx=cv.getContext('2d'),B=[],dpr=Math.min(2,devicePixelRatio||1);
  function csize(){cv.width=cv.clientWidth*dpr;cv.height=cv.clientHeight*dpr}
  csize();addEventListener('resize',csize);
  for(var i=0;i<34;i++)B.push({x:Math.random(),y:Math.random(),r:.6+Math.random()*1.8,v:.012+Math.random()*.03,ph:Math.random()*6.28,a:.15+Math.random()*.35});
  function bubbles(t){var w=cv.width,h=cv.height;cx.clearRect(0,0,w,h);
    B.forEach(function(b){b.y-=b.v*.016;if(b.y<-.05){b.y=1.05;b.x=Math.random()}
      var x=(b.x+Math.sin(t*.6+b.ph)*.01)*w,y=b.y*h,fade=Math.min(1,b.y*3)*Math.min(1,(1-b.y)*4);
      cx.beginPath();cx.arc(x,y,b.r*dpr,0,6.283);cx.fillStyle='rgba(242,231,216,'+(b.a*fade).toFixed(3)+')';cx.fill()})}

  /* ---- Dolor: frases una a una ---- */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -22% 0px'});
  root.querySelectorAll('[data-reveal]').forEach(function(el){io.observe(el)});
  var pls=[].slice.call(root.querySelectorAll('.pl'));
  var plio=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){pls.forEach(function(el,i){setTimeout(function(){el.classList.add('in')},reduce?0:300+i*650)});plio.disconnect()}},{threshold:.35});
  plio.observe(root.querySelector('.plist'));

  /* ---- Apertura: la frase se enciende palabra por palabra al cargar ---- */
  (function(){var h=root.querySelector('.ophr'),wk=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),ns=[];while(wk.nextNode())ns.push(wk.currentNode);
    ns.forEach(function(n){var f=document.createDocumentFragment();n.textContent.split(/(\\s+)/).forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(document.createTextNode(' '));return}var w=document.createElement('span');w.className='w';w.textContent=p;f.appendChild(w)});n.parentNode.replaceChild(f,n)});
    [].slice.call(h.querySelectorAll('.w')).forEach(function(w,i){setTimeout(function(){w.classList.add('on')},reduce?0:700+i*170)})})();
  root.querySelectorAll('.rv').forEach(function(el,i){el.style.transitionDelay=(i%4*.15)+'s';io.observe(el)});

  /* ---- "Hoy entreno…": palabra a palabra con el scroll ---- */
  var ge=root.querySelector('[data-gend]'),gw=[];
  (function(){var h=ge.querySelector('p'),wk=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),ns=[];while(wk.nextNode())ns.push(wk.currentNode);
    ns.forEach(function(n){var f=document.createDocumentFragment();n.textContent.split(/(\\s+)/).forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(document.createTextNode(' '));return}var w=document.createElement('span');w.className='w';w.textContent=p;f.appendChild(w)});n.parentNode.replaceChild(f,n)});
    gw=[].slice.call(h.querySelectorAll('.w'))})();

  /* ---- Paneles: aparecen uno a uno ---- */
  var pn=[].slice.call(root.querySelectorAll('.panel'));
  var pio=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){pn.forEach(function(p,i){setTimeout(function(){p.classList.add('in')},reduce?0:i*180)});pio.disconnect()}},{rootMargin:'0px 0px -22% 0px'});
  pn.forEach(function(p){pio.observe(p)});

  /* ---- Días: línea que se llena y el día del centro se enciende ---- */
  var dl=root.querySelector('[data-days]'),dd=[].slice.call(dl.querySelectorAll('[data-day]'));

  /* ---- Perfiles: filas que aparecen una a una y se abren con clic ---- */
  var pf=[].slice.call(root.querySelectorAll('.svrow'));
  var svio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');svio.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});
  pf.forEach(function(r){svio.observe(r);var b=r.querySelector('.svhead');b.addEventListener('click',function(){var o=r.classList.toggle('open');b.setAttribute('aria-expanded',o)})});

  /* ---- Testimonios: carrusel ---- */
  var tv=root.querySelector('[data-tcar]');
  if(tv){
    var tt=tv.querySelector('.ttrack'),ts=[].slice.call(tv.querySelectorAll('.tslide')),ti=0,tcnt=root.querySelector('[data-tcount]'),tp=root.querySelector('[data-tprev]'),tn=root.querySelector('[data-tnext]');
    function pad(n){return(n<10?'0':'')+n}
    function tgo(i){ti=Math.max(0,Math.min(ts.length-1,i));tt.style.setProperty('--i',ti);tt.style.removeProperty('translate');
      ts.forEach(function(el,k){el.classList.toggle('on',k===ti);el.setAttribute('aria-hidden',k!==ti)});
      tcnt.textContent=pad(ti+1)+' / '+pad(ts.length);tp.disabled=ti===0;tn.disabled=ti===ts.length-1}
    tp.addEventListener('click',function(){tgo(ti-1)});tn.addEventListener('click',function(){tgo(ti+1)});
    tv.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();tgo(ti+1)}if(e.key==='ArrowLeft'){e.preventDefault();tgo(ti-1)}});
    var sx=0,dx=0,down=false,moved=false;
    ts.forEach(function(el,k){el.addEventListener('click',function(){if(!moved&&k!==ti)tgo(k)})});
    tv.addEventListener('pointerdown',function(e){down=true;moved=false;sx=e.clientX;dx=0});
    addEventListener('pointermove',function(e){if(!down)return;dx=e.clientX-sx;if(Math.abs(dx)>6){moved=true;tv.classList.add('drag');tt.style.translate=(dx*.6)+'px 0'}});
    addEventListener('pointerup',function(){if(!down)return;down=false;tv.classList.remove('drag');if(moved&&Math.abs(dx)>50)tgo(ti+(dx<0?1:-1));else tgo(ti);setTimeout(function(){moved=false},0)});
    var wAcc=0,wLock=0,wLast=0;
    tv.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)<=Math.abs(e.deltaY))return;e.preventDefault();var now=performance.now(),gap=now-wLast;wLast=now;
      if(now<wLock){if(gap<180)wLock=Math.max(wLock,now+180);return}wAcc+=e.deltaX;if(Math.abs(wAcc)>35){tgo(ti+(wAcc>0?1:-1));wAcc=0;wLock=now+750}},{passive:false});
    function tsize(){tt.style.setProperty('--cw',tv.clientWidth+'px')}tsize();addEventListener('resize',tsize);
    tgo(0);
  }

  /* ---- Fondo: de lo profundo (negro) hacia la superficie (azul); medidor de frecuencia que sube ---- */
  var STOPS=[[0,[0,0,0]],[.18,[4,9,10]],[.45,[10,22,25]],[.75,[18,38,43]],[1,[34,64,70]]];
  function bgAt(t){for(var i=1;i<STOPS.length;i++){if(t<=STOPS[i][0]){var a=STOPS[i-1],b=STOPS[i],u=(t-a[0])/(b[0]-a[0]);return a[1].map(function(v,j){return v+(b[1][j]-v)*u})}}return STOPS[STOPS.length-1][1]}
  var LEVELS=['Culpa','Miedo','Deseo','Control','Orgullo','Valentía'];
  var depthEl=root.querySelector('[data-depth]'),dot=root.querySelector('.depth .dot'),last=-1;
  var fin=root.querySelector('[data-final]'),glow=fin.querySelector('.fglow'),sticky=root.querySelector('.sticky'),hero=root.querySelector('.ehero'),evb=root.querySelector('[data-event]');
  var mx=innerWidth/2,my=innerHeight/2,hasPointer=false,t0=performance.now();
  addEventListener('pointermove',function(ev){mx=ev.clientX;my=ev.clientY;hasPointer=true},{passive:true});
  function frame(now){
    var t=(now-t0)/1000,max=document.documentElement.scrollHeight-innerHeight,dp=max>0?scrollY/max:0;
    if(Math.abs(dp-last)>.001){last=dp;var c=bgAt(dp).map(Math.round),col='rgb('+c.join(',')+')';root.style.setProperty('--bg',col);document.body.style.background=col;
      depthEl.textContent=LEVELS[Math.min(LEVELS.length-1,Math.floor(dp*LEVELS.length*.999))];dot.style.transform='translateY('+(-dp*133).toFixed(1)+'px)'}
    if(!reduce){
      if(hero.getBoundingClientRect().bottom>0)bubbles(t);
      var gr=ge.getBoundingClientRect(),gp2=clamp01(-gr.top/(gr.height-innerHeight)),gl=Math.floor(clamp01(gp2/.65)*gw.length+(gr.top<innerHeight*.2?1:0));gw.forEach(function(w,i){w.classList.toggle('on',i<gl)});
      var r0=dl.getBoundingClientRect(),fp=clamp01((innerHeight*.55-r0.top)/r0.height);dl.style.setProperty('--fill',(fp*100).toFixed(1)+'%');
      var mid=innerHeight*.55;dd.forEach(function(d){var r=d.getBoundingClientRect();d.classList.toggle('on',r.top<mid)});
      var fr=fin.getBoundingClientRect(),gp=ease(clamp01((innerHeight-fr.top)/(innerHeight*1.1)));glow.style.setProperty('--go',gp.toFixed(3));glow.style.setProperty('--gy',((1-gp)*30).toFixed(1)+'vh');glow.style.setProperty('--gs',(.55+gp*.45).toFixed(3));
    }
    sticky.classList.toggle('show',evb.getBoundingClientRect().bottom<0&&fin.getBoundingClientRect().top>innerHeight*.6);
    eyes.forEach(function(e){var r=e.host.getBoundingClientRect(),ex=r.left+r.width/2,ey=r.top+r.height/2,tx=0,ty=0;
      if(hasPointer&&fine){var dx2=mx-ex,dy2=my-ey,d=Math.hypot(dx2,dy2)||1,f=Math.min(1,d/300);tx=dx2/d*14*f;ty=dy2/d*8*f}
      else if(!reduce){tx=Math.sin(t*.6)*10;ty=Math.sin(t*.9)*4}
      e.x+=(tx-e.x)*.14;e.y+=(ty-e.y)*.14;e.ball.setAttribute('transform','translate('+e.x.toFixed(2)+' '+e.y.toFixed(2)+')')});
    requestAnimationFrame(frame);
  }
  if(reduce){dd.forEach(function(d){d.classList.add('on')});dl.style.setProperty('--fill','100%')}
  requestAnimationFrame(frame);
})();
</script>
</body>
</html>
'''
HTML = HTML.replace('01 / %02d', '01 / %02d' % n)
open('/home/claude/web-manu/evento.html', 'w').write(HTML)
print('ok', len(HTML))
