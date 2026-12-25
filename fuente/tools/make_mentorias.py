# Genera mentorias.html a partir del home + los estilos de (A)mar Adentro
import re
W = '/home/claude/web-manu/'
home = open(W + 'home.html').read()
src = open(W + 'tools/make_amar.py').read()
ns = {}
exec(src[:src.index('\ns = home\n')], ns)          # trae CSS, JS, SUN de (A)mar sin escribir archivos
CSS_A, JS_A, SUN = ns['CSS'], ns['JS'], ns['SUN']
CSS_A = CSS_A.replace(ns['HERO'], '__MHERO__').replace(ns['MEME'], 'none')

CAL = 'https://calendly.com/manuelmarinlema/15min'
B = 'https://manuelmarin.co'
MHERO = open(W + 'tools/desk.b64').read()
MREIKI = open(W + 'tools/men_reiki.b64').read()

def cta(txt='Agenda tu llamada gratis', cls='cbtn'):
    return '<a class="%s" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">→</span></a>' % (cls, CAL, txt)

PAIN = ["“Tengo una idea hace meses y <b>no sé qué me está frenando</b>.”",
        "“Quiero lanzar mi marca, pero <b>siento que todavía no estoy listo</b>.”",
        "“Sé lo que tengo que hacer, <b>pero no lo hago</b>.”",
        "“Estoy tan cansado del trabajo que <b>no me queda energía</b> para mis sueños.”",
        "“Hago todo lo que se supone, pero <b>siento que algo no fluye</b>.”"]

STEPS = [("Llamada gratis de 20 minutos", "Me cuentas qué quieres lograr y vemos juntos si esto es para ti."),
         ("Diseñamos tu plan", "Definimos qué quieres crear, qué trabajamos primero (fundamentos, historia, oferta, comunicación o ventas) y en qué momento entra el Reiki."),
         ("Sesiones de 1 hora", "Virtuales desde cualquier parte del mundo o presenciales en Medellín.")]

# testimonios: título con el resultado + verbatim largo
T_NEW = [
 ("Susi salió de meses de parálisis y empezó a crear lo que su corazón le pedía.",
  "“Me has desbloqueado los dos bloqueos más grandes que tenía frente a mi proyecto y mis sueños. Llevaba muchísimos meses en parálisis, con mucho miedo y poca claridad, sin tener idea de cómo empezar a crear lo que mi corazón me pedía. Después de hablarlo contigo llegó la claridad, la ilusión de reconectar con el porqué de mi sueño, el cumplirme de verdad, el movimiento, pero con mucha dirección y coherencia. Hoy mis sueños se están gestando, en parte, gracias a ti.”",
  "Susi Warren", "Sesiones 1:1"),
 ("Caro pasó de empujarlo todo a dejarse llevar y confiar.",
  "“Antes de las sesiones de Reiki sentía que había cosas en mi vida que simplemente no fluían, por más que lo trabajara e hiciera conciencia. Fue como si durante las sesiones se abriera espacio y muchas de esas cosas empezaran a moverse. En ese momento, que tenía la cabeza a mil, me sirvió full para estar más tranqui y sentirme más liviana. Siento que me dio una claridad muy bonita para ver y sentir desde otro lugar.”",
  "Carolina Gómez", "Sesiones 1:1"),
 ("María Paula bajó su ansiedad y empezó a ver caminos que no imaginaba posibles.",
  "“Desde la última sesión he estado mejorando poco a poco mi ánimo y escuchando más a mi cuerpo, porque solía somatizar un montón. Mi ansiedad ha bajado, y mi claridad y perspectiva de las cosas han hecho la diferencia: le bajé a darme tanto palo por sobreexigirme y estoy disfrutando más del proceso. Esta semana fue un boost de fe que va más allá de la religión: a través de la compasión con la totalidad, he logrado ver aún más caminos que no imaginé que estarían como posibilidades, y eso me ha direccionado hacia lo que realmente me nace para seguir creando como proyecto de vida.”",
  "María Paula David Lasso", "Sesiones 1:1"),
 ("José David ganó la convocatoria y empezó a creer que sus sueños sí se pueden cumplir.",
  "“Ayer salieron los resultados de una de las convocatorias y gané. Te quiero compartir esta victoria, ya que fuiste una de las personas que me ayudó a creer en mis sueños. Muchas gracias por ayudarme a vibrar alto y a entender que todo eso que está en mi cabeza puede hacerse realidad.”",
  "José David Carranza", "Sesiones 1:1"),
 ("Dayron encontró fuerza en los momentos en que sentía que no tenía más.",
  "“Gracias por estar conmigo en este proceso. De alguna manera inexplicable, tu presencia energética, tu apoyo y hasta esos pequeños gestos que parecen simples han significado mucho más de lo que imaginas. Me has dado fuerza en momentos donde sentía que no tenía más, y eso lo llevo en mi corazón con profundo agradecimiento.”",
  "Dayron Correa Bolívar", "Sesiones 1:1"),
 None,  # Mar, tomado del home (de último)
]
mar = [f for f in re.findall(r'        <figure class="tslide".*?</figure>\n', home, re.S) if 'María Alejandra' in f][0]
figs = []
n = len(T_NEW)
for i, t in enumerate(T_NEW):
    if t is None:
        f = mar
    else:
        f = ('        <figure class="tslide" role="group" aria-roledescription="testimonio" aria-label="x">\n'
             '          <p class="tres">%s</p>\n          <blockquote>%s</blockquote>\n'
             '          <figcaption>%s<span>%s</span></figcaption>\n        </figure>\n') % t
    figs.append(re.sub(r'aria-label="[^"]*"', 'aria-label="%d de %d"' % (i + 1, n), f, count=1))

PLANS = [("Sesión individual", "100", "USD", "1 sesión de 1 hora", "Para desbloquear algo puntual.", False),
         ("4 sesiones", "90", "USD por sesión", "360 USD en total · úsalas en 3 meses", "Para dar el primer paso con tu proyecto.", True),
         ("8 sesiones", "80", "USD por sesión", "640 USD en total · úsalas en 6 meses", "Para crear tu marca y sostenerla, con acompañamiento cercano.", False)]

FAQ = [("¿Me ayudas con mi marca o solo con la mentalidad?", "Con las dos. Trabajamos los fundamentos de tu marca, tu historia, tu oferta, tu comunicación y tus ventas, y también la confianza para sostenerla en los momentos de estrés e incertidumbre. No hago logos, diseño de marca ni manejo de redes, pero sí te doy consejos para lanzarte en redes."),
       ("¿En todas las sesiones hacemos Reiki?", "No. Diseño un plan para ti según lo que necesitas: algunas sesiones son de mentalidad, otras combinan mentalidad y Reiki. Lo decidimos juntos en cada etapa."),
       ("¿Necesito creer en el Reiki o saber de energía?", "No. Solo necesitas estar abierto a probar. Te explico todo paso a paso y avanzamos a tu ritmo."),
       ("¿Las sesiones son virtuales o presenciales?", "Las dos. Virtuales desde cualquier parte del mundo o presenciales en Medellín."),
       ("¿Cuánto cuesta?", "La sesión individual cuesta 100 USD. El paquete de 4 sesiones cuesta 360 USD (90 USD por sesión) y el de 8 cuesta 640 USD (80 USD por sesión). Cada sesión dura 1 hora."),
       ("¿Cuánto tiempo tengo para usar mi paquete?", "Las 4 sesiones se usan en un máximo de 3 meses y las 8 sesiones en un máximo de 6 meses."),
       ("¿Esto es terapia?", "No. Es un acompañamiento para crear tu marca y pasar a la acción, trabajando tu mentalidad y tu energía. No reemplaza un proceso terapéutico; lo complementa."),
       ("¿Qué me sirve más, sesiones 1:1 o (A)mar Adentro?", "Depende de lo que necesitas. Si quieres un método de 3 meses y avanzar con un grupo, (A)mar Adentro. Si necesitas un proceso a tu medida y a tu ritmo, las sesiones 1:1. En la llamada lo vemos juntos."),
       ("¿Y si no sé si es para mí?", "Agenda la llamada gratis. Si no es lo que necesitas, voy a ser el primero en decírtelo.")]

rowlist = ns['rowlist']

CONTENT = '''  <main class="amar men">
    <!-- 1 · Hero -->
    <section class="ahero2" aria-labelledby="ah">
      <div class="eye heye" data-eye></div>
      <h1 id="ah" class="ophr">¿Y si en vez de intentarlo<br class="d"> con más fuerza, <em><span class="nw">lo intentas</span><br class="d"> con más confianza?</em></h1>
      <p class="hsub rv">Un plan hecho a tu medida para crear tu marca y entrenar la confianza para sostenerla, trabajando tu mente y tu energía.</p>
      <div class="rv hact">''' + cta() + '''</div>
    </section>

    <!-- 2 · Dolor -->
    <section class="pain" aria-labelledby="pq">
      <div class="pgrid">
        <div class="aphoto mphoto" data-reveal role="img" aria-label="Un hombre agotado frente a su computador, con la cabeza apoyada en la mano"></div>
        <div class="ptext">
          <p class="q" id="pq">Tal vez llegaste aquí porque…</p>
          <ul class="plist">''' + ''.join('<li class="pl">%s</li>' % p for p in PAIN) + '''</ul>
        </div>
      </div>
    </section>

    <!-- 3 · Mente y energía -->
    <section class="me2" aria-labelledby="met">
      <h2 class="h2c" id="met">No todo se resuelve <em>pensando.</em></h2>
      <p class="lead">Por eso trabajamos tanto tu mentalidad como tu energía.</p>
      <div class="megrid">
        <article class="mecard rv"><div class="meimg mind" aria-hidden="true"></div><div class="metxt"><p class="mek">Mentalidad</p><h3>Cuestionamos los miedos que te frenan, el “no estoy listo” y el “no lo voy a lograr”, y convertimos la confianza <em>en un plan para crear tu marca.</em></h3></div></article>
        <article class="mecard rv"><div class="meimg energy" aria-hidden="true"></div><div class="metxt"><p class="mek">Energía y espiritualidad</p><h3>Con Reiki sueltas el estrés y el cansancio que la mente sola no logra soltar, y <em>conectas con tu esencia y con Dios.</em></h3></div></article>
      </div>
      <p class="menote rv">No hacemos Reiki en todas las sesiones. <b>Diseño un plan para ti</b> según lo que necesitas en cada momento.</p>
    </section>

    <!-- 4 · Cómo funciona -->
    <section class="gains" aria-labelledby="gt">
      <h2 class="h2c" id="gt">Cómo funciona</h2>
      <ol class="glist">''' + ''.join('''
        <li class="gi"><span class="gn">%d</span><div><h3>%s</h3><p>%s</p></div></li>''' % (i + 1, t, d) for i, (t, d) in enumerate(STEPS)) + '''
      </ol>
    </section>

    <!-- 5 · Testimonios -->
    <section class="testi" aria-labelledby="tt" aria-roledescription="carrusel">
      <h2 id="tt">Lo que pasa cuando <em>te desbloqueas.</em></h2>
      <div class="tview" data-tcar tabindex="0" aria-label="Testimonios. Usa las flechas para avanzar.">
        <div class="ttrack">
''' + ''.join(figs) + '''        </div>
      </div>
      <div class="tnav"><button type="button" data-tprev aria-label="Testimonio anterior">←</button><span data-tcount aria-live="polite">01 / ''' + '%02d' % n + '''</span><button type="button" data-tnext aria-label="Testimonio siguiente">→</button></div>
    </section>

    <!-- 6 · Inversión -->
    <section class="plans" aria-labelledby="pt">
      <h2 class="h2c" id="pt">Elige cómo quieres <em>empezar</em></h2>
      <p class="lead">Cada sesión dura 1 hora. Virtual o presencial en Medellín.</p>
      <div class="plgrid">''' + ''.join('''
        <article class="plan%s">%s
          <h3>%s</h3>
          <p class="plnum">%s <span>%s</span></p>
          <p class="pltot">%s</p>
          <p class="plfor">%s</p>
          %s
        </article>''' % (' rec' if r else '', '<p class="plbadge">Recomendada</p>' if r else '', name, num, unit, tot, forw, cta('Agenda tu llamada', 'svbtn' if not r else 'cbtn')) for name, num, unit, tot, forw, r in PLANS) + '''
      </div>
      <p class="plinc">Todas incluyen un <b>plan diseñado para ti</b>, mentalidad y Reiki según tu plan, y sesiones virtuales o presenciales.</p>
    </section>

    <!-- 7 · ¿Sesiones 1:1 o (A)mar Adentro? -->
    <section class="vs" aria-labelledby="vst">
      <h2 class="h2c" id="vst">¿Sesiones 1:1 o <em>(A)mar Adentro?</em></h2>
      <p class="lead">Los dos te llevan a lo mismo: crear una marca conectada contigo y entrenar la confianza para sostenerla.</p>
      <div class="vsgrid">
        <article class="vsc rv"><p class="mek">Sesiones 1:1</p><h3>Un proceso a tu medida y a tu ritmo.</h3><p>Para cuando necesitas un plan solo para ti, con mente y energía.</p></article>
        <article class="vsc rv"><p class="mek">(A)mar Adentro</p><h3>Un método de 3 meses, en grupo.</h3><p>24 sesiones en vivo con gente que va por lo mismo. Abre solo 2 veces al año. Próxima cohorte: agosto de 2027.</p><a class="alink" href="''' + B + '''/amar-adentro" target="_top">Conoce (A)mar Adentro →</a></article>
      </div>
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
        <h2 class="cphr" id="ct">Tu próximo gran paso no necesita más esfuerzo. <em>Necesita confianza.</em></h2>
        <div class="cact">
          <p><strong>Agenda una llamada de 20 minutos conmigo.</strong> Si no es para ti, voy a ser el primero en decírtelo.</p>
          ''' + cta('Agenda tu llamada gratis') + '''
        </div>
      </div>
    </section>
  </main>
'''

CSS_M = '''
/* ===================== Mentorías ===================== */
.mm .hsub{font-size:clamp(16px,1.5vw,19px);line-height:1.6;color:var(--soft);max-width:600px;margin:30px auto 30px}
.mm .hact{display:flex;justify-content:center}
@media (max-width:760px){.mm .ophr br.d{display:none}}
.mm .men .ahero2 .rv{transition-delay:2.2s}
.mm .mphoto{max-width:420px;width:100%;justify-self:center;background-position:50% 50%}
@media (max-width:860px){.mm .mphoto{max-width:260px;width:62%;margin:0 auto}}
/* mente y energía */
.mm .me2{padding:12vh var(--gut)}
.mm .megrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;max-width:1080px;margin:0 auto}
.mm .mecard{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.mm .meimg{min-height:280px;background-size:cover;background-position:50% 30%}
.mm .meimg.mind{background-image:__C1__}
.mm .meimg.energy{background-image:url(__REIKI__)}
.mm .metxt{padding:30px 28px;display:flex;flex-direction:column;justify-content:center}
.mm .mek{font-size:13px;color:var(--yellow);margin:0 0 12px}
.mm .metxt h3{font-family:var(--serif);font-size:clamp(1.1rem,1.5vw,1.3rem);line-height:1.45;margin:0;text-wrap:pretty}
.mm .metxt h3 em,.mm .vsc h3 em{color:var(--yellow)}
.mm .menote{text-align:center;max-width:620px;margin:44px auto 0;font-size:17px;line-height:1.6;color:var(--soft);text-wrap:balance}
.mm .menote b{color:var(--fg);font-weight:600}
@media (max-width:960px){.mm .megrid{grid-template-columns:1fr;max-width:560px}}
@media (max-width:520px){.mm .mecard{grid-template-columns:1fr}.mm .meimg{min-height:0;aspect-ratio:16/10}}
/* precios */
.mm .plans{padding:12vh var(--gut);text-align:center}
.mm .plgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:1080px;margin:0 auto;align-items:center}
.mm .plan{position:relative;border:1px solid var(--line);border-radius:20px;padding:40px 28px 34px;opacity:0;transform:translateY(18px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1),border-color .5s ease}
.mm .plan.in{opacity:1;transform:none}
.mm .plan.rec{border-color:rgba(237,170,86,.6);background:radial-gradient(120% 80% at 50% 0%,rgba(237,170,86,.12),transparent 60%);padding:54px 28px 44px}
.mm .plan.rec.in{transform:scale(1.04)}
.mm .plbadge{position:absolute;top:-14px;left:50%;transform:translateX(-50%);margin:0;font-size:13px;color:var(--ink);background:var(--yellow);padding:5px 14px;border-radius:999px;white-space:nowrap}
.mm .plan h3{font-family:var(--serif);font-size:20px;margin:0 0 18px}
.mm .plnum{font-family:var(--serif);font-size:clamp(2.8rem,4.6vw,3.8rem);line-height:1;margin:0 0 10px}
.mm .plnum span{display:block;font-family:var(--sans);font-size:14px;color:var(--soft);margin-top:10px}
.mm .pltot{font-size:13px;color:var(--soft);margin:0 0 22px;min-height:1.4em}
.mm .plfor{font-size:16px;line-height:1.5;margin:0 auto 28px;max-width:240px}
.mm .men .lead{text-wrap:balance;max-width:880px;font-size:clamp(17px,1.45vw,20px);line-height:1.55;margin:0 auto clamp(44px,6vh,64px)}
.mm .men .h2c{margin-bottom:14px}
.mm .plinc{max-width:620px;margin:48px auto 0;font-size:15px;line-height:1.6;color:var(--soft);text-wrap:balance}
.mm .plinc b{color:var(--fg);font-weight:600}
@media (hover:hover){.mm .plan.in:not(.rec):hover{border-color:rgba(237,170,86,.45)}}
@media (max-width:900px){.mm .plgrid{grid-template-columns:1fr;max-width:400px;gap:28px}.mm .plan.rec.in{transform:none}}
/* mentoría o (A)mar */
.mm .vs{padding:10vh var(--gut)}
.mm .vsgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;max-width:860px;margin:0 auto}
.mm .vsc{border:1px solid var(--line);border-radius:18px;padding:30px 28px}
.mm .vsc h3{font-family:var(--serif);font-size:clamp(1.2rem,1.8vw,1.45rem);line-height:1.35;margin:0 0 10px}
.mm .vsc p:not(.mek){font-size:15px;line-height:1.6;color:var(--soft);margin:0 0 16px}
@media (max-width:760px){.mm .vsgrid{grid-template-columns:1fr;max-width:520px}}
@media (prefers-reduced-motion:reduce){.mm .plan{opacity:1;transform:none;transition:none}}
'''

JS_M = '''
  (function(){var els=[].slice.call(root.querySelectorAll('.plan'));if(!els.length)return;
    var o=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){els.forEach(function(el,i){setTimeout(function(){el.classList.add('in')},reduce?0:i*160)});o.disconnect()}},{threshold:.2});
    o.observe(root.querySelector('.plgrid'))})();
'''

c1 = re.findall(r'\.mm \.mimg\.c1\{background:(linear-gradient\(180deg,rgba\(13,27,31,\.05\) 40%,rgba\(13,27,31,\.6\)\),url\(data:[^)]+\))', home)[0]

s = home
a = s.index('  <!-- 1 · HERO: tu foto + el ojo -->')
b = s.index('</div>\n<script>')
s = s[:a] + CONTENT + s[b:]
css = CSS_A.replace('__MHERO__', MHERO) + CSS_M.replace('__REIKI__', MREIKI).replace('__C1__', c1)
s = s.replace('\n/* ojo quemado', css + '\n/* ojo quemado', 1)
s = s.replace('\n  /* ---- Bloque 4: servicios ---- */', JS_A + JS_M + '\n  /* ---- Bloque 4: servicios ---- */', 1)
s = s.replace('<title>Manuel Marín · Sin quemarte las pestañas</title>', '<title>Sesiones 1:1 · Manuel Marín</title>')
# imágenes del home que esta página no usa
s = re.sub(r'\.mm \.story \.(kid|fam|desk|grad|guia|reiki|me)\{background-image:url\(data:[^)]+\)', lambda m: '.mm .story .%s{background-image:none' % m.group(1), s)
s = re.sub(r'\.mm \.svph\.(amar|mentor|conf)\{([^}]*?)background-image:url\(data:[^)]+\)', lambda m: '.mm .svph.%s{%sbackground-image:none' % (m.group(1), m.group(2)), s)
s = re.sub(r'(\.mm \.mimg\.c[123]\{background:linear-gradient\(180deg,rgba\(13,27,31,\.05\) 40%,rgba\(13,27,31,\.6\)\),)url\(data:[^)]+\)', r'\1none', s)
s = re.sub(r'(<div class="fimg" aria-hidden="true" style="--img:)url\(data:[^)]+\)', r'\1none', s)
s = re.sub(r'(\.mm \.wphoto\{[^}]*?background:)url\(data:[^)]+\)', r'\1none', s)
# menú: Mentorías activo
s = s.replace('<a href="https://manuelmarin.co/sesiones" target="_top">Sesiones 1:1</a>', '<a href="https://manuelmarin.co/sesiones" target="_top" aria-current="page" class="cur">Sesiones 1:1</a>')
s = s.replace('\n/* menú de navegación completo + menú móvil */', '\n.mm .nav .menu a.cur{opacity:1;color:var(--yellow)}\n/* menú de navegación completo + menú móvil */', 1)
open(W + 'mentorias.html', 'w').write(s)
print('ok', len(s), 'testimonios', n, 'data-uris', len(re.findall('data:image/jpeg', s)))
