# Genera conferencias.html a partir del home + estilos de (A)mar Adentro
import re
W = '/home/claude/web-manu/'
home = open(W + 'home.html').read()
src = open(W + 'tools/make_amar.py').read()
ns = {}
exec(src[:src.index('\ns = home\n')], ns)
CSS_A, JS_A, SUN = ns['CSS'], ns['JS'], ns['SUN']
CSS_A = CSS_A.replace(ns['HERO'], '__CHERO__').replace(ns['MEME'], 'none')
rowlist = ns['rowlist']

WA = 'https://wa.link/5msavz'
CONF = open(W + 'tools/sv_conf.b64').read().strip()
if not CONF.startswith('data:'):
    CONF = 'data:image/jpeg;base64,' + CONF

def cta(txt='Conversemos', cls='cbtn'):
    return '<a class="%s" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">→</span></a>' % (cls, WA, txt)

PAIN = ["“La gente cumple, pero <b>ya no tiene chispa</b>.”",
        "“Cada tanto <b>se nos va alguien bueno</b>.”",
        "“Vivimos apagando incendios y <b>el estrés se volvió normal</b>.”",
        "“Hay talento, pero <b>nadie se atreve a decir lo que piensa</b>.”"]

STEPS = [("Cuestionamos", "Empiezo con preguntas incómodas. El equipo pone sobre la mesa lo que lo está quemando: la creencia de que aquí se rinde a punta de esfuerzo, el miedo a fallar y el “sí” que se dice por no saber decir “no”."),
         ("Respiramos", "Hacemos una respiración guiada en vivo y explico la neurociencia de por qué funciona. En minutos la sala pasa de modo alerta a modo calma, y la gente lo siente en el cuerpo, no en una diapositiva."),
         ("Creamos", "Cada persona se va con una herramienta para usar el lunes en la reunión difícil y con un para qué que conecta su trabajo con algo que le importa.")]

FORMATS = [("Conferencia", "60 a 90 minutos", "Para abrir la conversación en un evento, una convención o un día de bienestar."),
           ("Taller", "Medio día", "Para trabajar en profundidad la conexión, la confianza y el propósito del equipo."),
           ("Programa", "6 a 8 sesiones", "Para sostener el cambio en el tiempo, con acompañamiento recurrente.")]

TOPICS = [("Kit de emergencia emocional y mental", "Respiración, atención plena y manejo emocional para los momentos de más exigencia."),
          ("Las fortalezas de tu equipo", "Que cada persona juegue desde lo que hace mejor, use el miedo como motor y cree desde el propósito."),
          ("Un equipo quemado renuncia", "Cómo bajar el estrés antes de que te cueste a tu mejor gente.")]

import base64
def _logo(f): return 'data:image/png;base64,' + base64.b64encode(open(W + 'logos/' + f + '.png', 'rb').read()).decode()
CLIENTS = [("Grupo EPM", "epm", 46), ("ITM Institución Universitaria", "itm", 58), ("Canto Alegre", "cantoalegre", 68), ("Fento", "fento", 30), ("Madre Selva", "madreselva", 64)]

FAQ = [("¿Cuánto cuesta?", "Depende del formato, del tamaño del equipo y de lo que quieran lograr. Lo definimos juntos en una conversación."),
       ("¿Es presencial o virtual?", "Las dos. Lo definimos según tu equipo y el objetivo del espacio."),
       ("¿Podemos adaptarlo a lo que vive nuestro equipo?", "Sí. Antes de cada intervención hablamos de lo que está pasando en tu equipo y ajustamos el contenido a eso."),
       ("¿Esto ayuda con el riesgo psicosocial?", "En Colombia, la Resolución 2646 de 2008 pide identificar, evaluar e intervenir los factores de riesgo psicosocial. Estos espacios pueden ser parte de las acciones de intervención de tu plan."),
       ("¿El equipo necesita creer en algo para participar?", "No. Trabajamos con neurociencia, respiración y herramientas prácticas. Cada persona lo vive desde donde está.")]

CONTENT = '''  <main class="amar conf">
    <!-- 1 · Hero -->
    <section class="ahero2" aria-labelledby="ah">
      <div class="eye heye" data-eye></div>
      <p class="tkick2 rv">Conferencias y talleres para empresas</p>
      <h1 id="ah" class="ophr">Las empresas entrenan la mitad del rendimiento. <em>Yo entreno la otra mitad</em>.</h1>
      <p class="hsub rv">Energía, presencia y propósito, para que tu equipo cumpla grandes metas sin quemarse.</p>
      <div class="rv hact">''' + cta() + '''</div>
    </section>

    <!-- 2 · Datos -->
    <section class="stats" aria-labelledby="stt">
      <h2 class="h2c" id="stt">Un equipo comprometido <em>no se logra con más presión</em>.</h2>
      <p class="lead">Así rinden los equipos con más compromiso frente a los de menos:</p>
      <div class="stgrid">
        <div class="st rv"><p class="stn"><span data-count="23">0</span>%</p><p class="stl">más rentabilidad</p></div>
        <div class="st rv"><p class="stn"><span data-count="78">0</span>%</p><p class="stl">menos ausentismo</p></div>
        <div class="st rv"><p class="stn"><span data-count="14">0</span>%</p><p class="stl">más productividad</p></div>
      </div>
      <p class="stsrc">Fuente: metaanálisis de Gallup sobre compromiso y desempeño de los equipos.</p>
    </section>

    <!-- 3 · Dolor -->
    <section class="pain" aria-labelledby="pq">
      <div class="pgrid">
        <div class="aphoto cphoto" data-reveal role="img" aria-label="Manuel Marín dando una conferencia en el auditorio del ITM"></div>
        <div class="ptext">
          <p class="q" id="pq">Tal vez en tu equipo…</p>
          <ul class="plist">''' + ''.join('<li class="pl">%s</li>' % p for p in PAIN) + '''</ul>
        </div>
      </div>
    </section>

    <!-- 4 · Qué pasa en la sala -->
    <section class="gains" aria-labelledby="gt">
      <h2 class="h2c" id="gt">No es una charla motivacional.</h2>
      <p class="lead">Nadie sale solo inspirado por un día. Esto es lo que pasa adentro:</p>
      <ol class="glist">''' + ''.join('''
        <li class="gi"><span class="gn">%d</span><div><h3>%s</h3><p>%s</p></div></li>''' % (i + 1, t, d) for i, (t, d) in enumerate(STEPS)) + '''
      </ol>
    </section>

    <!-- 5 · Formatos -->
    <section class="fmts" aria-labelledby="fmt">
      <h2 class="h2c" id="fmt">Elige la <em>profundidad</em></h2>
      <p class="lead">Desde una conferencia para abrir la conversación hasta un proceso que se sostiene en el tiempo.</p>
      <div class="fgrid">''' + ''.join('''
        <article class="fc"><span class="fn">%02d</span><h3>%s</h3><p class="fd">%s</p><p class="ft">%s</p></article>''' % (i + 1, n, d, t) for i, (n, d, t) in enumerate(FORMATS)) + '''
      </div>
    </section>

    <!-- 6 · Temas -->
    <section class="topics2" aria-labelledby="tpt">
      <h2 class="h2c" id="tpt">Los temas que más <em>me piden</em></h2>
      <div class="tpgrid">''' + ''.join('''
        <article class="tp rv"><h3>%s</h3><p>%s</p></article>''' % t for t in TOPICS) + '''
      </div>
    </section>

    <!-- 7 · Clientes -->
    <section class="clients" aria-label="Empresas e instituciones">
      <p class="clk">Han confiado en este trabajo</p>
      <ul class="cll">''' + ''.join('<li class="rv"><img src="%s" alt="%s" style="height:%dpx" loading="lazy"></li>' % (_logo(f), n, h) for n, f, h in CLIENTS) + '''</ul>
    </section>

    <!-- 8 · Preguntas frecuentes -->
    <section class="svc faqs" aria-labelledby="ft">
      <h2 id="ft">Preguntas frecuentes</h2>
      <div class="svlist">
''' + rowlist(FAQ, 'fq', 'faq') + '''      </div>
    </section>

    <!-- 9 · Cierre -->
    <section class="close" data-close aria-labelledby="ct">
      <div class="cstick">
        <div class="cglow" aria-hidden="true"></div>
        <h2 class="cphr" id="ct">Tu equipo ya tiene el talento. <em>Entrenemos la energía para usarlo</em>.</h2>
        <div class="cact">
          <p><strong>Cuéntame qué está viviendo tu equipo.</strong> Te respondo personalmente por WhatsApp.</p>
          ''' + cta() + '''
        </div>
      </div>
    </section>
  </main>
'''

CSS_C = '''
/* ===================== Conferencias ===================== */
.mm .tkick2{font-size:14px;color:var(--yellow);margin:0 0 18px}
.mm .conf .ahero2 .heye{margin-bottom:26px}
.mm .conf .ophr{max-width:1060px}
.mm .hsub{font-size:clamp(16px,1.5vw,19px);line-height:1.6;color:var(--soft);max-width:600px;margin:30px auto 30px}
.mm .hact{display:flex;justify-content:center}
.mm .conf .ahero2 .rv{transition-delay:2.4s}
.mm .conf .ahero2 .tkick2.rv{transition-delay:.2s}
.mm .conf .h2c{margin-bottom:14px}
.mm .conf .lead{max-width:760px;font-size:clamp(17px,1.45vw,20px);line-height:1.55;margin:0 auto clamp(44px,6vh,64px);text-wrap:balance}
/* datos */
.mm .stats{padding:14vh var(--gut) 10vh;text-align:center}
.mm .stgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:960px;margin:0 auto}
.mm .st{border-top:1px solid var(--line);padding-top:26px}
.mm .stn{font-family:var(--serif);font-size:clamp(3.6rem,8vw,6.4rem);line-height:1;color:var(--yellow);margin:0 0 10px;font-variant-numeric:tabular-nums}
.mm .stl{font-size:17px;margin:0}
.mm .stsrc{font-size:13px;color:var(--soft);margin:40px auto 0;max-width:560px}
@media (max-width:700px){.mm .stgrid{grid-template-columns:1fr;gap:34px;max-width:320px}}
/* foto dolor */
.mm .cphoto{max-width:420px;width:100%;justify-self:center;background-image:url(__CONF__)!important;background-position:50% 30%}
@media (max-width:860px){.mm .cphoto{max-width:280px;width:70%;margin:0 auto}}
/* formatos */
.mm .fmts{padding:12vh var(--gut)}
.mm .fgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:1000px;margin:0 auto}
.mm .fc{position:relative;border:1px solid var(--line);border-radius:18px;padding:30px 26px 28px;opacity:0;transform:translateY(18px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1),border-color .5s ease,background .5s ease}
.mm .fc.in{opacity:1;transform:none}
@media (hover:hover){.mm .fgrid:hover .fc.in:not(:hover){opacity:.45}.mm .fc.in:hover{transform:translateY(-6px);border-color:rgba(237,170,86,.55);background:rgba(237,170,86,.06)}}
.mm .fn{font-family:var(--serif);font-size:15px;color:var(--yellow)}
.mm .fc h3{font-family:var(--serif);font-size:clamp(1.25rem,1.7vw,1.5rem);line-height:1.25;margin:22px 0 6px}
.mm .fd{font-size:14px;color:var(--yellow);margin:0 0 16px}
.mm .ft{font-size:15px;line-height:1.6;color:var(--soft);margin:0}
@media (max-width:760px){.mm .fgrid{grid-template-columns:1fr;max-width:420px}}
/* temas */
.mm .topics2{padding:10vh var(--gut)}
.mm .topics2 .h2c{margin-bottom:56px}
.mm .tpgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;max-width:1080px;margin:0 auto;border-top:1px solid var(--line)}
.mm .tp{padding:34px 30px 30px;border-bottom:1px solid var(--line)}
.mm .tp+.tp{border-left:1px solid var(--line)}
.mm .tp h3{font-family:var(--serif);font-size:clamp(1.2rem,1.7vw,1.45rem);line-height:1.3;margin:0 0 12px}
.mm .tp p{font-size:16px;line-height:1.65;color:var(--soft);margin:0}
@media (max-width:860px){.mm .tpgrid{grid-template-columns:1fr;max-width:560px}.mm .tp{padding:28px 0}.mm .tp+.tp{border-left:0}}
/* clientes */
.mm .clients{padding:8vh var(--gut) 10vh;text-align:center}
.mm .clk{font-size:14px;color:var(--soft);margin:0 0 26px}
.mm .cll{list-style:none;padding:0;margin:0 auto;max-width:1080px;display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:34px 64px}
.mm .cll li{margin:0;display:flex;align-items:center}
.mm .cll img{display:block;width:auto;max-width:42vw;opacity:.8;transition:opacity .4s ease}
@media (hover:hover){.mm .cll img:hover{opacity:1}}
@media (max-width:600px){.mm .cll{gap:28px 40px}.mm .cll img{transform:scale(.8)}}
@media (prefers-reduced-motion:reduce){.mm .fc{opacity:1;transform:none;transition:none}}
'''

JS_C = '''
  (function(){
    var fcs=[].slice.call(root.querySelectorAll('.fc')); if(fcs.length){
      var o=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){fcs.forEach(function(el,i){setTimeout(function(){el.classList.add('in')},reduce?0:i*150)});o.disconnect()}},{threshold:.2});
      o.observe(root.querySelector('.fgrid'))}
    root.querySelectorAll('.cll li').forEach(function(el,i){el.style.transitionDelay=(i*.12)+'s'});
    root.querySelectorAll('.stgrid .st').forEach(function(el,i){el.style.transitionDelay=(i*.15)+'s'});
    var nums=[].slice.call(root.querySelectorAll('[data-count]')); if(nums.length){
      var o2=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){o2.disconnect();
        nums.forEach(function(el,i){var to=+el.dataset.count;if(reduce){el.textContent=to;return}var t0=null,d=1600,dl=i*150;
          function step(t){if(!t0)t0=t+dl;var p=Math.min(1,Math.max(0,(t-t0)/d)),e=1-Math.pow(1-p,3);el.textContent=Math.round(to*e);if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step)})}},{threshold:.4});
      o2.observe(root.querySelector('.stgrid'))}
  })();
'''

s = home
a = s.index('  <!-- 1 · HERO: tu foto + el ojo -->')
b = s.index('</div>\n<script>')
s = s[:a] + CONTENT + s[b:]
css = CSS_A.replace('__CHERO__', 'none') + CSS_C.replace('__CONF__', CONF)
s = s.replace('\n/* ojo quemado', css + '\n/* ojo quemado', 1)
s = s.replace('\n  /* ---- Bloque 4: servicios ---- */', JS_A + JS_C + '\n  /* ---- Bloque 4: servicios ---- */', 1)
s = s.replace('<title>Manuel Marín · Sin quemarte las pestañas</title>', '<title>Conferencias para equipos · Manuel Marín</title>')
s = re.sub(r'\.mm \.story \.(kid|fam|desk|grad|guia|reiki|me)\{background-image:url\(data:[^)]+\)', lambda m: '.mm .story .%s{background-image:none' % m.group(1), s)
s = re.sub(r'\.mm \.svph\.(amar|mentor|conf)\{([^}]*?)background-image:url\(data:[^)]+\)', lambda m: '.mm .svph.%s{%sbackground-image:none' % (m.group(1), m.group(2)), s)
s = re.sub(r'(\.mm \.mimg\.c[123]\{background:linear-gradient\(180deg,rgba\(13,27,31,\.05\) 40%,rgba\(13,27,31,\.6\)\),)url\(data:[^)]+\)', r'\1none', s)
s = re.sub(r'(<div class="fimg" aria-hidden="true" style="--img:)url\(data:[^)]+\)', r'\1none', s)
s = re.sub(r'(\.mm \.wphoto\{[^}]*?background:)url\(data:[^)]+\)', r'\1none', s)
s = s.replace('<a href="https://manuelmarin.co/conferencias" target="_top">Conferencias</a>', '<a href="https://manuelmarin.co/conferencias" target="_top" aria-current="page" class="cur">Conferencias</a>')
s = s.replace('\n/* menú de navegación completo + menú móvil */', '\n.mm .nav .menu a.cur{opacity:1;color:var(--yellow)}\n/* menú de navegación completo + menú móvil */', 1)
open(W + 'conferencias.html', 'w').write(s)
print('ok', len(s), 'imgs', len(re.findall('data:image/jpeg', s)))
