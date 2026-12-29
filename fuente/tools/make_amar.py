# Genera amar-adentro.html a partir del home (mismo sistema: cursor, ojo, menú, degradado, profundidad)
import re
home = open('/home/claude/web-manu/home.html').read()
HERO = open('/home/claude/web-manu/tools/amar_hero.b64').read()
CAL = 'https://calendly.com/hola-manuelmarin/cuentame-de-tus-suenos'
B = 'https://manuelmarin.co'

# ---------- testimonios de (A)mar Adentro, tomados del home ----------
figs = re.findall(r'        <figure class="tslide".*?</figure>\n', home, re.S)
figs = [f for f in figs if '<span>(A)mar Adentro</span>' in f]
n = len(figs)
figs = [re.sub(r'aria-label="[^"]*"', 'aria-label="%d de %d"' % (i + 1, n), f, count=1) for i, f in enumerate(figs)]

def cta(txt='Agenda tu llamada gratis', cls='cbtn'):
    return '<a class="%s" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">→</span></a>' % (cls, CAL, txt)

PAIN = ["“Por mucho que hago, <b>nunca es suficiente</b>; siempre siento que pude hacerlo mejor.”",
        "“Vivo corriendo y haciendo mil cosas, pero <b>aún no logro lo que quiero</b>.”",
        "“Sé el potencial que tengo, pero <b>llevo meses aplazando</b> dar el primer paso.”",
        "“Siempre lo doy todo, pero <b>los demás no lo valoran</b> o pasan por encima de mí.”",
        "“Si no lo hago yo, siento que sale mal; <b>no logro soltar y vivo estresado</b>.”"]
SUN = '''url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 32 32'%3E%3Cpath d='M16.00 3.50 L17.40 8.94 L20.78 4.45 L20.00 10.01 L24.84 7.16 L21.99 12.00 L27.55 11.22 L23.06 14.60 L28.50 16.00 L23.06 17.40 L27.55 20.78 L21.99 20.00 L24.84 24.84 L20.00 21.99 L20.78 27.55 L17.40 23.06 L16.00 28.50 L14.60 23.06 L11.22 27.55 L12.00 21.99 L7.16 24.84 L10.01 20.00 L4.45 20.78 L8.94 17.40 L3.50 16.00 L8.94 14.60 L4.45 11.22 L10.01 12.00 L7.16 7.16 L12.00 10.01 L11.22 4.45 L14.60 8.94 Z' fill='%23EDAA56'/%3E%3C/svg%3E")'''
MEME = open('/home/claude/web-manu/tools/meme.b64').read()

GAINS = [("Saber por fin qué quieres y cómo hacer que pase.",
          "La claridad de qué quieres en realidad, no lo que esperan de ti, y el paso a paso para empezar a construirlo. Dejas de pelear contra la corriente y entiendes que nunca se trató de esfuerzo, sino de energía."),
         ("La confianza para sostener tus sueños cuando se sienta difícil.",
          "Aprendes a soltar el miedo y a regular tu mente, tu cuerpo y tus emociones para volver a la calma cuando dudes de ti. Tu valor empieza a venir desde adentro, y eso es lo que te sostiene los días difíciles."),
         ("Ser la versión de ti que toma acción y sigue creciendo.",
          "Transformas tu energía y te conviertes en quien sí puede lograrlo: alguien que actúa confiando en su valor y crea desde su esencia. Dejas de solo vivir tu vida para empezar a crearla.")]

MODS = [("Cuestionar", "Ver el miedo y el ruido", "Te haces consciente de las historias que te frenan y de lo que de verdad quieres.",
         ["¿Por dónde empezar a cambiar tu vida?", "¿Cómo romper el ciclo de una vida estancada?", "¿Cómo ver más oportunidades?", "¿Cómo soltar cualquier creencia limitante?", "¿Por qué conseguir lo que quieres no te hace feliz?", "¿Cómo soltar las identidades que te limitan y elegir las que te impulsan?", "¿Cómo encontrar y usar tus fortalezas a tu favor?", "¿Cómo diseñar tu vida en vez de vivirla por accidente?"]),
        ("Conectar", "Volver a tu verdad", "Aprendes a calmarte en los momentos difíciles, a sentir lo que venías ignorando y a confiar.",
         ["¿Cómo superar el miedo y la resistencia?", "¿Cómo calmar el ruido de tu mente?", "¿Cómo hacer las paces con las emociones incómodas?", "¿Cómo cambiar tu estado de ánimo con tu cuerpo?", "¿Cómo soltar el control y confiar?", "¿Cómo convertir tu dolor en tu propósito?", "¿Cómo encontrar tu fuerza en lo que ya eres?"]),
        ("Crear", "Convertirte en quien lo logra", "Encuentras un para qué poderoso y encarnas tu versión más valiente.",
         ["¿Cómo encontrar un para qué poderoso y conectar con la gente?", "¿Cómo contar tu historia y ser un mejor comunicador?", "¿Cómo alcanzar grandes metas sin quemarte las pestañas?", "¿Cómo usar las amenazas a tu favor?", "¿Cómo usar tu peor versión a tu favor?", "¿Cómo convertirte en tu versión más poderosa?", "¿Cómo seguir creciendo a partir de aquí?"])]

INCL = [("24 sesiones en vivo", "Martes y jueves, 3 meses, más de 36 horas de mentoría conmigo."),
        ("Espacio para tus preguntas", "En cada clase resolvemos dudas y compartimos el progreso."),
        ("Comunidad privada", "Un grupo que te sostiene en los días en que tú no puedes."),
        ("Club de hábitos y retos semanales", "Para sostener lo que empiezas, semana a semana."),
        ("Herramientas para el miedo", "Métodos prácticos para gestionar el miedo, las emociones y volver a la calma."),
        ("Plantillas de Notion", "Para dar forma a tus metas y proyectos, y medirlos."),
        ("Tu progreso medido", "Mides las áreas de tu vida antes y después para ver el cambio real."),
        ("Invitados expertos", "Sesiones con invitados que amplían lo que entrenamos."),
        ("Grabaciones por 6 meses", "Si no puedes estar en vivo, no te pierdes nada.")]

FIT = [("Es para ti si…", ["Por más que aprendes, trabajas y creces, sientes que los resultados no llegan y que eres “uno más”.",
                          "Has logrado metas y hasta reconocimiento, pero por dentro queda un vacío y la pregunta “¿esto era todo?”.",
                          "Te esfuerzas muchísimo, pero en el fondo te da pánico que descubran que no eres tan capaz como creen.",
                          "Sabes que vales, pero vives teniéndolo que demostrar, como si tu valor dependiera de lo que logras.",
                          "Tienes sueños grandes y sientes que llegaste al techo de lo que el esfuerzo solo te puede dar."]),
       ("Te ayudará a…", ["Potenciar tu vida profesional y personal desde la autenticidad y la esencia.",
                         "Tener claridad de lo que quieres de verdad y de quién eres cuando no tienes nada que demostrar.",
                         "Soltar los miedos que te frenan y te hacen sentir que no vales por mucho que te esfuerces.",
                         "Dar el primer paso real hacia eso que llevas meses aplazando, y sostenerlo.",
                         "No hacerlo solo: un grupo que te sostiene en los días en que tú no puedes."]),
       ("No es para ti si…", ["Prefieres pagar el costo de tus errores antes que invertir en tu crecimiento y confianza.",
                             "Prefieres culpar a la suerte o al destino en vez de tomar acción y hacer que las cosas pasen.",
                             "Buscas una solución mágica que no requiera valentía, apertura ni vulnerabilidad.",
                             "Solo quieres acumular más información, pero no vas a hacer nada con ella.",
                             "No estás dispuesto a mirarte de frente ni a invertir en tu transformación."])]

FAQ = [("¿Cuál es el horario y cada cuánto nos vemos?", "Nos vemos en vivo dos veces por semana durante 3 meses: 24 sesiones en total, los martes y jueves de 7:00 a 8:30 pm, hora Colombia."),
       ("¿Cuándo empieza la próxima cohorte?", "Empieza el martes 19 de enero de 2027. (A)mar Adentro abre solo dos veces al año, y las inscripciones de esta cohorte cierran el 15 de diciembre."),
       ("¿Cuánto cuesta?", "La inversión es de 1.370 USD, con garantía de devolución de 60 días: si haces el trabajo y no ves cambios, te devuelvo tu dinero."),
       ("¿Qué pasa si no puedo asistir a todas las clases en vivo?", "Nada se pierde. Todas las clases quedan grabadas y las tienes por 6 meses, así que las ves a tu ritmo y te pones al día cuando quieras."),
       ("Ya hice otros cursos y no me funcionaron. ¿Qué hace diferente a este?", "Aquí no vienes a acumular más información: es un entrenamiento, y vas creando tu nueva versión con cada clase. Y si haces el trabajo y no te funciona, tienes 60 días para pedir tu reembolso."),
       ("¿Necesito experiencia o saber de espiritualidad y energía?", "No. Empezamos desde cero y el entrenamiento te lleva paso a paso."),
       ("¿Esto es terapia?", "No. Es un entrenamiento para transformar tu energía, tu mentalidad y pasar a la acción. No reemplaza un proceso terapéutico; lo complementa."),
       ("Creo que puedo solo, ¿para qué lo necesito?", "Claro que puedes. La pregunta es cuántas veces lo has intentado ya. Puedes pagar por tus mentores o pagar con errores y tiempo perdido."),
       ("¿Y si no sé si es para mí?", "Agenda la llamada gratis. Si no es lo que necesitas, voy a ser el primero en decírtelo: prefiero que adentro esté solo la gente que está segura de su inversión. Los dos ganamos siendo honestos.")]

def rowlist(items, prefix, kind):
    out = ''
    for i, it in enumerate(items):
        if kind == 'mod':
            name, sub, prom, topics = it
            head = '<span class="svnum">%02d</span><span class="mimg c%d mthumb" aria-hidden="true"></span><span class="svname">%s<small>%s</small></span><span class="svprom">%s</span>' % (i + 1, i + 1, name, sub, prom)
            body = '<div class="svgrid one"><div><p class="svlbl">Las preguntas que resolvemos, clase a clase</p><ul class="topics">%s</ul></div></div>' % ''.join('<li>%s</li>' % t for t in topics)
        else:
            q, a = it
            head = '<span class="svnum">%02d</span><span class="svname faqq">%s</span>' % (i + 1, q)
            body = '<div class="svgrid one"><div><p>%s</p></div></div>' % a
        out += '''        <article class="svrow%s">
          <button class="svhead" type="button" aria-expanded="false" aria-controls="%s%d">%s<span class="svpm" aria-hidden="true"></span></button>
          <div class="svbody" id="%s%d"><div>%s</div></div>
        </article>
''' % (' faq' if kind == 'faq' else '', prefix, i, head, prefix, i, body)
    return out

CONTENT = '''  <main class="amar">
    <!-- 1 · Hero: el dolor -->
    <section class="ahero2" aria-labelledby="ah">
      <div class="eye heye" data-eye></div>
      <h1 id="ah" class="ophr">El esfuerzo tiene muy buen marketing, pero <em>resultados mediocres.</em></h1>
      <p class="scue" aria-hidden="true">Sigue bajando ↓</p>
    </section>

    <!-- 2 · Dolor -->
    <section class="pain" aria-labelledby="pq">
      <div class="pgrid">
        <div class="pmeme" data-reveal role="img" aria-label="Meme “This is fine”: un perro tomando café tranquilo mientras su casa se incendia"></div>
        <div class="ptext">
          <p class="q" id="pq">Tal vez este seas tú…</p>
          <ul class="plist">''' + ''.join('<li class="pl">%s</li>' % p for p in PAIN) + '''</ul>
          <p class="ptest rv">¿Quieres saber exactamente qué te frena? <a href="''' + B + '''/test-miedo" target="_top">Haz el test gratis</a> · toma 3 minutos</p>
        </div>
      </div>
    </section>

    <!-- 3 · La verdad -->
    <section class="truth" data-truth aria-label="El problema de fondo">
      <div class="tgrid">
      <p class="t1">Creemos que los resultados llegan con saber más y esforzarnos al límite, pero eso solo nos quema, nos quita la chispa interna y nos aleja de nuestras metas.</p>
      <p class="t2">No crecemos al nivel de nuestro conocimiento, <em>sino al de nuestra confianza</em> para enfrentar <span class="nw">los miedos</span> que nos frenan.</p>
      </div>
    </section>

    <!-- 4 · La promesa -->
    <section class="vtext" data-vtext>
      <div class="stick">
        <h2>En 90 días entrenas la confianza en ti y en Dios para alcanzar <em>grandes metas sin quemarte las pestañas.</em></h2>
        <div class="go after"></div>
      </div>
    </section>

    <!-- 4 · Presentación del entrenamiento -->
    <section class="ahero pres" aria-labelledby="prt">
      <div class="agrid">
        <div class="atext">
          <p class="akick rv"><b>Entrenamiento en vivo</b></p>
          <h2 id="prt" class="atitle rv">Entrenamiento<br><em>(A)mar Adentro</em></h2>
          <p class="asub rv">En 3 meses te conviertes en quien cumple sus metas desde la confianza para no quemarte las pestañas, al soltar los miedos que te frenan, conectar con tu energía para dejar de pelear con la vida y crear un para qué que te inspire a tomar acción.</p>
          <ul class="chips rv"><li>24 sesiones en vivo</li><li>Martes y jueves · 7:00 pm</li><li>Abre solo 2 veces al año</li></ul>
          <div class="rv aact">''' + cta() + '''<a class="alink" href="#como">Ver cómo funciona ↓</a></div>
        </div>
        <div class="aphoto" data-reveal role="img" aria-label="Manuel Marín dando una clase en vivo desde su computador"></div>
      </div>
    </section>

    <!-- 4 · Lo que te llevas -->
    <section class="gains" aria-labelledby="gt">
      <h2 class="h2c" id="gt">Al terminar, no vas a saber más cosas.<br class="d"> Vas a <em>ser quien puede tomar acción</em> con confianza por sus sueños.</h2>
      <ol class="glist">''' + ''.join('''
        <li class="gi"><span class="gn">%d</span><div><h3>%s</h3><p>%s</p></div></li>''' % (i + 1, t, d) for i, (t, d) in enumerate(GAINS)) + '''
      </ol>
    </section>

    <!-- 7 · Los 3 pilares -->
    <section class="method" id="como" aria-label="El método">
      <h2>Los 3 pilares del entrenamiento</h2>
      <p class="mlead">Tres módulos, un mismo camino: el método CCC</p>
      <div class="mgrid">
        <article class="mcard" tabindex="0"><div class="mimg c1"><span class="mnum">01</span><span class="mname">Cuestionar</span><div class="minfo"><h3>Cuestionar</h3><p>Reconoce las creencias y miedos que te frenan para entrenar una mentalidad que te impulse.</p></div></div></article>
        <article class="mcard" tabindex="0"><div class="mimg c2"><span class="mnum">02</span><span class="mname">Conectar</span><div class="minfo"><h3>Conectar</h3><p>Siéntate con tu verdad interior para dejar de pelear con la vida y usar la energía a tu favor.</p></div></div></article>
        <article class="mcard" tabindex="0"><div class="mimg c3"><span class="mnum">03</span><span class="mname">Crear</span><div class="minfo"><h3>Crear</h3><p>Convierte tu historia en un “para qué” que te llene de ganas de levantarte en la mañana.</p></div></div></article>
      </div>
      <div class="svlist mods">
''' + rowlist(MODS, 'md', 'mod') + '''      </div>
    </section>

    <!-- 7 · Testimonios -->
    <section class="testi" aria-labelledby="tt" aria-roledescription="carrusel">
      <h2 id="tt">Lo que pasa cuando <em>dejas de quemarte.</em></h2>
      <div class="tview" data-tcar tabindex="0" aria-label="Testimonios. Usa las flechas para avanzar.">
        <div class="ttrack">
''' + ''.join(figs) + '''        </div>
      </div>
      <div class="tnav"><button type="button" data-tprev aria-label="Testimonio anterior">←</button><span data-tcount aria-live="polite">01 / ''' + '%02d' % n + '''</span><button type="button" data-tnext aria-label="Testimonio siguiente">→</button></div>
    </section>

    <!-- 8 · ¿Es para ti? -->
    <section class="fit" aria-labelledby="fitt">
      <h2 class="h2c" id="fitt">¿Es para ti este viaje?</h2>
      <div class="panels">''' + ''.join('<article class="panel"><h3>%s</h3><ul>%s</ul></article>' % (h, ''.join('<li>%s</li>' % x for x in L)) for h, L in FIT) + '''</div>
    </section>

    <!-- 6 · Qué incluye -->
    <section class="incl" aria-labelledby="it">
      <h2 class="h2c" id="it">Lo que vives <em>adentro</em></h2>
      <p class="lead">Creamos juntos: tus sueños son los de todos.</p>
      <div class="igrid">''' + ''.join('<div class="ii"><h3>%s</h3><p>%s</p></div>' % x for x in INCL) + '''</div>
    </section>

    <!-- 9 · Inversión -->
    <section class="price" aria-labelledby="pt">
      <div class="pcard rv">
        <p class="pkick">Cohorte 3 · Inicia el martes 19 de enero de 2027</p>
        <h2 id="pt">Tu inversión</h2>
        <p class="pnum">1.370 <span>USD</span></p>
        <p class="pnote">(A)mar Adentro abre <b>solo 2 veces al año</b>. Inscripciones abiertas hasta el 15 de diciembre.</p>
        <ul class="pchips"><li>24 sesiones en vivo</li><li>3 meses</li><li>Martes y jueves · 7:00–8:30 pm (hora Colombia)</li><li>Grabaciones por 6 meses</li></ul>
        ''' + cta('Agenda tu llamada gratis') + '''
        <p class="pguar"><b>Garantía de 60 días.</b> Si haces el trabajo y no ves cambios, te devuelvo tu dinero.</p>
      </div>
      <p class="pquote rv">Lo más costoso nunca se paga con dinero. Se paga con oportunidades perdidas, paz mental y ese vacío en el pecho a los 80, viendo lo que pudo ser si te hubieras atrevido.</p>
    </section>

    <!-- 10 · Preguntas frecuentes -->
    <section class="svc faqs" aria-labelledby="ft">
      <h2 id="ft">Preguntas frecuentes</h2>
      <div class="svlist">
''' + rowlist(FAQ, 'fq', 'faq') + '''      </div>
    </section>

    <!-- 11 · Cierre -->
    <section class="close" data-close aria-labelledby="ct">
      <div class="cstick">
        <div class="cglow" aria-hidden="true"></div>
        <h2 class="cphr" id="ct">¿Cuánto más estás dispuesto a esperar para <em>hacer que pase?</em></h2>
        <div class="cact">
          <p><strong>Agenda una llamada de 20 minutos conmigo.</strong> Si no es para ti, voy a ser el primero en decírtelo.</p>
          ''' + cta('Agenda tu llamada gratis') + '''
        </div>
      </div>
    </section>
  </main>
'''

CSS = '''
/* ===================== (A)mar Adentro ===================== */
.mm .amar section{border-top:0}
.mm .h2c{font-size:clamp(1.75rem,3vw,2.5rem);line-height:1.2;text-align:center;margin:0 auto 18px;padding:0 var(--gut)}
.mm .h2c em,.mm .atitle em,.mm .incl em,.mm .vtext em{color:var(--yellow)}
.mm .lead{text-align:center;color:var(--soft);margin:0 auto 56px;max-width:520px;padding:0 var(--gut)}
.mm .rv{opacity:0;transform:translateY(16px);transition:opacity 1.1s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1)}
.mm .rv.in{opacity:1;transform:none}
.mm .cbtn{white-space:nowrap}

/* hero del dolor */
.mm .ahero2{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:110px var(--gut) 80px;position:relative}
.mm .ahero2 .heye{width:72px;margin:0 auto 38px;color:var(--cream)}
.mm .ophr{font-size:clamp(2.2rem,5.2vw,4.4rem);line-height:1.1;letter-spacing:-.02em;max-width:1000px;margin:0 auto}
.mm .ophr em{color:var(--yellow)}
.mm .ophr .w{opacity:.12;transition:opacity .7s ease}
.mm .ophr .w.on{opacity:1}
.mm .scue{position:absolute;bottom:28px;left:0;right:0;text-align:center;font-size:13px;color:var(--soft);margin:0}
.mm .pres{min-height:0;padding:12vh var(--gut)}
.mm .amar .vtext{padding:22vh 0 18vh!important}
.mm .amar .vtext h2{font-size:clamp(1.6rem,3vw,2.6rem);line-height:1.3;max-width:900px!important;text-wrap:balance}
@media (prefers-reduced-motion:reduce){.mm .ophr .w{opacity:1}}

/* dolor con meme */
.mm .pgrid{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(36px,6vw,90px);align-items:center;max-width:1120px;margin:0 auto;text-align:left}
.mm .pmeme{aspect-ratio:1;border-radius:18px;background:url(__MEME__) center/cover;transform:rotate(-2deg) scale(.94);opacity:0;transition:opacity .9s ease,transform 1.2s cubic-bezier(.16,1,.3,1);box-shadow:0 30px 60px rgba(0,0,0,.35)}
.mm .pmeme.in{opacity:1;transform:rotate(-2deg)}
@media (hover:hover){.mm .pmeme.in:hover{transform:rotate(0) scale(1.02)}}
.mm .ptext .q{text-align:left}
.mm .ptext .plist{margin:0 0 30px;max-width:none}
.mm .ptext .pl{text-wrap:pretty;position:relative;padding-left:40px;text-align:left;color:var(--soft)}
.mm .ptext .pl::before{content:"";position:absolute;left:0;top:.18em;width:22px;height:22px;background:__SUN__ center/contain no-repeat}
.mm .ptext .pl b{color:var(--fg);font-weight:700}
.mm .ptext .ptest{text-align:left}
@media (max-width:860px){.mm .pgrid{grid-template-columns:1fr;gap:34px}.mm .pmeme{max-width:300px;width:78%;margin:0 auto}}
/* la verdad */
.mm .truth{padding:18vh var(--gut) 12vh}
.mm .tgrid{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr);gap:clamp(36px,6vw,100px);align-items:center;max-width:1240px;margin:0 auto}
.mm .truth .t1{font-size:clamp(17px,1.5vw,20px);line-height:1.65;color:var(--soft);margin:0;padding-left:22px;border-left:2px solid var(--yellow)}
.mm .truth .t2{font-family:var(--serif);font-size:clamp(1.8rem,3.4vw,3.1rem);line-height:1.2;margin:0;text-wrap:pretty}
.mm .truth .t2 em{color:var(--yellow)}
.mm .nw{white-space:nowrap}
@media (max-width:860px){.mm .tgrid{grid-template-columns:1fr;gap:34px}}
.mm .truth .w{opacity:.14;transition:opacity .45s ease}
.mm .truth .w.on{opacity:1}
@media (prefers-reduced-motion:reduce){.mm .truth .w{opacity:1}.mm .pmeme{opacity:1;transform:none}}
/* hero */
.mm .ahero{min-height:100vh;display:flex;align-items:center;padding:110px var(--gut) 60px}
.mm .agrid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(40px,6vw,96px);align-items:center;max-width:1180px;margin:0 auto;width:100%}
.mm .akick{font-size:14px;color:var(--soft);margin:0 0 18px}
.mm .akick b{color:var(--yellow);font-weight:600}
.mm .atitle{font-size:clamp(2.5rem,5.4vw,4.6rem);line-height:1.06;letter-spacing:-.02em;margin:0 0 24px}
.mm .asub{font-size:clamp(16px,1.4vw,19px);line-height:1.6;max-width:560px;margin:0 0 26px}
.mm .chips{list-style:none;padding:0;margin:0 0 30px;display:flex;flex-wrap:wrap;gap:10px}
.mm .chips li{margin:0;font-size:14px;padding:8px 16px;border:1px solid var(--line);border-radius:999px}
.mm .aact{display:flex;flex-wrap:wrap;align-items:center;gap:22px}
.mm .alink{font-size:15px;color:var(--soft);text-decoration:none}
@media (hover:hover){.mm .alink:hover{color:var(--fg)}}
.mm .aphoto{aspect-ratio:4/5;border-radius:18px;background:url(__HERO__) 50% 30%/cover;clip-path:inset(14% 0 0 0 round 18px);opacity:0;transform:scale(1.04);transition:clip-path 1.4s cubic-bezier(.77,0,.175,1),opacity .8s ease,transform 1.8s cubic-bezier(.16,1,.3,1)}
.mm .aphoto.in{clip-path:inset(0 0 0 0 round 18px);opacity:1;transform:none}
@media (max-width:860px){.mm .agrid{grid-template-columns:1fr;gap:34px}.mm .aphoto{order:-1;max-width:260px;width:62%;margin:0 auto}.mm .atext{text-align:center}.mm .asub{margin-left:auto;margin-right:auto}.mm .chips,.mm .aact{justify-content:center}}
/* dolor */
.mm .pain{padding:14vh var(--gut) 12vh;text-align:center}
.mm .pain .q{font-weight:400;font-family:var(--serif);font-size:clamp(1.3rem,2vw,1.6rem);margin:0 0 40px}
.mm .plist{list-style:none;padding:0;margin:0 auto 48px;max-width:680px}
.mm .pl{text-wrap:balance;font-size:clamp(17px,1.6vw,20px);line-height:1.5;margin:0 0 22px;opacity:0;transform:translateY(14px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .pl.in{opacity:1;transform:none}
.mm .presol{font-family:var(--serif);font-size:clamp(1.2rem,1.9vw,1.5rem);line-height:1.45;max-width:760px;margin:0 auto 22px;text-wrap:balance}
.mm .ptest{font-size:14px;color:var(--soft)}
.mm .ptest a{color:var(--fg);font-weight:700}
/* lo que te llevas */
.mm .gains{padding:12vh var(--gut) 12vh}
.mm .gains .h2c{margin-bottom:9vh}
.mm .glist{list-style:none;padding:0;margin:0 auto;max-width:860px}
.mm .gi{display:grid;grid-template-columns:90px 1fr;gap:24px;align-items:start;padding:40px 0;border-top:1px solid var(--line);opacity:.2;transition:opacity .9s cubic-bezier(.16,1,.3,1)}
.mm .gi.on{opacity:1}
.mm .gn{font-family:var(--serif);font-size:clamp(3rem,6vw,5rem);line-height:1;color:var(--yellow)}
.mm .gi h3{font-family:var(--serif);font-size:clamp(1.3rem,2.2vw,1.8rem);line-height:1.3;margin:0 0 12px}
.mm .gi p{font-size:16px;line-height:1.7;color:var(--soft);margin:0;max-width:620px}
@media (max-width:760px){.mm .gi{grid-template-columns:54px 1fr;gap:14px;padding:30px 0}}
/* módulos (debajo de las tarjetas) */
.mm .mods{margin-top:72px;text-align:left}
.mm .svgrid.one{grid-template-columns:1fr!important}
.mm .topics{columns:2;column-gap:40px;padding-left:18px}
.mm .topics li{break-inside:avoid}
@media (max-width:760px){.mm .topics{columns:1}}

/* módulos: en celular, sin repetir tarjetas; cada fila lleva su imagen */
.mm .mthumb{display:none}
@media (max-width:760px){
  .mm .method .mgrid{display:none}
  .mm .mods{margin:8px var(--gut) 0}
  .mm .mods .topics{padding-left:18px}
  .mm .mods .svhead{grid-template-columns:64px minmax(0,1fr) 16px}
  .mm .mods .svnum{display:none}
  .mm .mods .mthumb{display:block;grid-column:1;grid-row:1 / span 2;width:64px;height:80px;aspect-ratio:auto;border-radius:10px;background-size:cover}
  .mm .mods .svname{grid-column:2;grid-row:1}
  .mm .mods .svprom{grid-column:2;grid-row:2}
  .mm .mods .svpm{grid-column:3;grid-row:1}
  .mm .mods .svgrid{padding:0 0 26px 0}
}
/* qué incluye */
.mm .incl{padding:12vh var(--gut)}
.mm .igrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;max-width:1080px;margin:0 auto;background:var(--line);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.mm .ii{background:var(--bg);padding:30px 28px;opacity:0;transform:translateY(12px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1),background-color .4s ease}
.mm .ii.in{opacity:1;transform:none}
@media (hover:hover){.mm .ii:hover{background:rgba(237,170,86,.07)}}
.mm .ii h3{font-family:var(--serif);font-size:19px;line-height:1.3;margin:0 0 8px}
.mm .ii p{font-size:15px;line-height:1.6;color:var(--soft);margin:0}
@media (max-width:860px){
  .mm .igrid{display:block;background:none;border:0;border-radius:0;max-width:560px}
  .mm .ii{position:relative;background:none;padding:22px 0 22px 40px;border-top:1px solid var(--line)}
  .mm .ii:last-child{border-bottom:1px solid var(--line)}
  .mm .ii::before{content:"";position:absolute;left:0;top:25px;width:22px;height:22px;background:__SUN__ center/contain no-repeat}
  .mm .ii h3{font-size:18px;margin-bottom:4px}
}
/* es para ti */
.mm .fit{padding:12vh var(--gut)}
.mm .fit .h2c{margin-bottom:56px}
.mm .panels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:1140px;margin:0 auto}
.mm .panel{border:1px solid var(--line);border-radius:18px;padding:30px 28px 18px;opacity:0;transform:translateY(18px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1),border-color .5s ease,background .5s ease}
.mm .panel.in{opacity:1;transform:none}
@media (hover:hover){.mm .panels:hover .panel.in:not(:hover){opacity:.4}.mm .panel.in:hover{transform:translateY(-6px) scale(1.02);border-color:rgba(237,170,86,.55);background:rgba(237,170,86,.06)}}
.mm .panel h3{font-family:var(--serif);font-size:20px;margin:0 0 22px}
.mm .panel ul{list-style:none;padding:0;margin:0}
.mm .panel li{position:relative;padding-left:22px;margin:0 0 14px;font-size:15px;line-height:1.6}
.mm .panel li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--yellow)}
@media (max-width:900px){.mm .panels{grid-template-columns:1fr;max-width:560px}}
/* inversión */
.mm .price{padding:12vh var(--gut);text-align:center}
.mm .pcard{max-width:640px;margin:0 auto;padding:48px 40px;border:1px solid rgba(237,170,86,.45);border-radius:22px;background:radial-gradient(120% 80% at 50% 0%,rgba(237,170,86,.1),transparent 60%)}
.mm .pkick{font-size:14px;color:var(--yellow);margin:0 0 8px}
.mm .pcard h2{font-size:clamp(1.5rem,2.4vw,2rem);margin:0 0 8px}
.mm .pnum{font-family:var(--serif);font-size:clamp(3.2rem,7vw,5rem);line-height:1;margin:6px 0 18px}
.mm .pnum span{font-family:var(--sans);font-size:18px;color:var(--soft);margin-left:6px}
.mm .pnote{font-size:16px;margin:0 auto 22px;max-width:460px}
.mm .pnote b{color:var(--yellow);font-weight:600}
.mm .pchips{list-style:none;padding:0;margin:0 0 30px;display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
.mm .pchips li{margin:0;font-size:13px;padding:7px 14px;border:1px solid var(--line);border-radius:999px}
.mm .pguar{font-size:14px;color:var(--soft);margin:22px 0 0}
.mm .pguar b{color:var(--fg);font-weight:600}
.mm .pquote{font-family:var(--serif);font-style:italic;font-size:clamp(1.1rem,1.7vw,1.35rem);line-height:1.5;color:var(--soft);max-width:680px;margin:56px auto 0;text-wrap:balance}
/* preguntas frecuentes */
.mm .faqs .svhead{grid-template-columns:44px minmax(0,1fr) 20px}
.mm .faqq{font-size:clamp(1.05rem,1.6vw,1.25rem)!important}
.mm .faqs .svgrid{padding:0 36px 30px 64px}
.mm .faqs .svgrid p{color:var(--soft);max-width:680px}
@media (max-width:760px){.mm .faqs .svhead{grid-template-columns:32px minmax(0,1fr) 16px}.mm .faqs .svgrid{padding:0 0 26px 46px}}
@media (prefers-reduced-motion:reduce){.mm .rv,.mm .pl,.mm .gi,.mm .ii,.mm .panel{opacity:1;transform:none;transition:none}.mm .aphoto{opacity:1;clip-path:none;transform:none}}
'''.replace('__HERO__', HERO).replace('__MEME__', MEME).replace('__SUN__', SUN)

JS = '''
  /* ---- (A)mar Adentro: apariciones ---- */
  (function(){
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}})},{rootMargin:'0px 0px -15% 0px'});
    root.querySelectorAll('.rv,[data-reveal]').forEach(function(el){io2.observe(el)});
    (function(){var tr=root.querySelector('[data-truth]');if(!tr)return;var ws=[];
      tr.querySelectorAll('p').forEach(function(h){var wk=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),ns=[];while(wk.nextNode())ns.push(wk.currentNode);
        ns.forEach(function(n){var f=document.createDocumentFragment();n.textContent.split(/(\\s+)/).forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(document.createTextNode(' '));return}var w=document.createElement('span');w.className='w';w.textContent=p;f.appendChild(w)});n.parentNode.replaceChild(f,n)})});
      ws=[].slice.call(tr.querySelectorAll('.w'));if(reduce){ws.forEach(function(w){w.classList.add('on')});return}
      (function loop(){var r=tr.getBoundingClientRect(),pr=Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height*.9))),n=Math.floor(pr*ws.length);ws.forEach(function(w,i){w.classList.toggle('on',i<n)});requestAnimationFrame(loop)})()})();
    root.querySelectorAll('.pres .rv').forEach(function(el,i){el.style.transitionDelay=(i*.14)+'s'});
    (function(){var h=root.querySelector('.ophr');if(!h)return;var wk=document.createTreeWalker(h,NodeFilter.SHOW_TEXT),ns=[];while(wk.nextNode())ns.push(wk.currentNode);
      ns.forEach(function(n){var f=document.createDocumentFragment();n.textContent.split(/(\\s+)/).forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(document.createTextNode(' '));return}var w=document.createElement('span');w.className='w';w.textContent=p;f.appendChild(w)});n.parentNode.replaceChild(f,n)});
      [].slice.call(h.querySelectorAll('.w')).forEach(function(w,i){setTimeout(function(){w.classList.add('on')},reduce?0:500+i*150)})})();

    function group(sel,step,wrapSel){var els=[].slice.call(root.querySelectorAll(sel));if(!els.length)return;
      var o=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){els.forEach(function(el,i){setTimeout(function(){el.classList.add('in')},reduce?0:i*step)});o.disconnect()}},{threshold:.2});
      o.observe(root.querySelector(wrapSel))}
    group('.pl',600,'.plist');group('.ii',110,'.igrid');group('.panel',180,'.panels');
    var gis=[].slice.call(root.querySelectorAll('.gi'));
    function gl(){var mid=innerHeight*.62;gis.forEach(function(g){if(g.getBoundingClientRect().top<mid)g.classList.add('on')});if(gis.some(function(g){return !g.classList.contains('on')}))requestAnimationFrame(gl)}
    if(reduce)gis.forEach(function(g){g.classList.add('on')});else requestAnimationFrame(gl);
  })();
'''

s = home
a = s.index('  <!-- 1 · HERO: tu foto + el ojo -->')
b = s.index('</div>\n<script>')
s = s[:a] + CONTENT + s[b:]
s = s.replace('\n/* ojo quemado', CSS + '\n/* ojo quemado', 1)
s = s.replace('\n  /* ---- Bloque 4: servicios ---- */', JS + '\n  /* ---- Bloque 4: servicios ---- */', 1)
s = s.replace('<title>Manuel Marín · Sin quemarte las pestañas</title>', '<title>(A)mar Adentro · Manuel Marín</title>')
# quitar imágenes del home que esta página no usa (historia, servicios, hero del home)
s = re.sub(r'\.mm \.story \.(kid|fam|desk|grad|guia|reiki|me)\{background-image:url\(data:[^)]+\)', lambda m: '.mm .story .%s{background-image:none' % m.group(1), s)
s = re.sub(r'\.mm \.svph\.(amar|mentor|conf)\{([^}]*?)background-image:url\(data:[^)]+\)', lambda m: '.mm .svph.%s{%sbackground-image:none' % (m.group(1), m.group(2)), s)
# marcar (A)mar Adentro activo en el menú
s = s.replace('<a href="https://manuelmarin.co/amar-adentro" target="_top">(A)mar Adentro</a>', '<a href="https://manuelmarin.co/amar-adentro" target="_top" aria-current="page" class="cur">(A)mar Adentro</a>')
s = s.replace('\n/* menú de navegación completo + menú móvil */', '\n.mm .nav .menu a.cur{opacity:1;color:var(--yellow)}\n/* menú de navegación completo + menú móvil */', 1)
open('/home/claude/web-manu/amar-adentro.html', 'w').write(s)
print('ok', len(s), 'testimonios', n, 'data-uris', len(re.findall('data:image', s)))
