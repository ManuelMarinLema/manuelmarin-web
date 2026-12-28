# Genera conoceme.html a partir del home (antes de recortar la historia)
import re
home = open('/home/claude/web-manu/tools/home.pre-why.html').read()
HERO = open('/home/claude/web-manu/tools/con_hero.b64').read()
B = 'https://manuelmarin.co'

story = home[home.index('    <section class="story" data-story'):home.index('    <section class="method"')]
story = story.replace('<section class="story" data-story', '<section class="story open" data-story', 1)
story = re.sub(r'\s*<div class="stmore">.*?</div>\n', '\n', story, flags=re.S)

# --- Historia alineada con la historia maestra (28 dic 2026) ---
def _r(a, b):
    global story
    assert story.count(a) == 1, a[:60]
    story = story.replace(a, b)
_r('Toda la vida pensé que el éxito<br class="d"> <em>dependía del esfuerzo.</em>', 'De sentirme en piloto automático<br class="d"> a <em>tener la valentía para crear mi marca.</em>')
_r('<p>El de las mejores notas, el que se graduó con honores, el que nunca era un problema. Independiente, perfeccionista y autoexigente.</p>', '<p>El de las mejores notas, el que hace las cosas bien, el que puede con todo y nunca es un problema para nadie.</p>')
_r('<h3>Crecí creyendo que los sueños se pagan con sangre, sudor y lágrimas.</h3>', '<h3>Crecí creyendo que el éxito dependía del esfuerzo.</h3>')
_r('<p>Vi a mi papá luchar cada día por su sueño de ser independiente, y a mi mamá dejar los suyos para dedicarle su vida a empresas que no siempre la valoraban.</p>', '<p>Que para merecer lo que soñaba tenía que trabajar más duro que todos, hacerlo perfecto y poder con todo.</p>')
story = story.replace('aria-label="Manuel de niño caminando junto a su mamá"', 'aria-label="Manuel de niño caminando"')
_r('<h3>Por más que aprendía, no avanzaba.</h3>', '<h3>Durante 5 años trabajé en marketing y diseño.</h3>')
_r('<p>Más libros, más podcasts, más esfuerzo. Cada lunes me costaba más levantarme con un vacío en el pecho, repitiéndome que solo tenía que intentarlo más duro.</p>', '<p>Me iba bien, me subían el sueldo y me ascendían, pero cada lunes sentía un vacío horrible. Vivía en piloto automático, cansado y sintiendo que la vida se me estaba pasando.</p>')
story = story.replace('aria-label="Manuel Marín el día de su grado como ingeniero"', 'aria-label="Manuel Marín el día de su grado"')
_r('<h3>Me independicé, me enfermé y perdí lo que había construido.</h3>', '<h3>El miedo estaba decidiendo por mí.</h3>')
_r('<p>Mi negocio de Reiki dependía solo de mi tiempo. De tanto estrés por ser perfecto y cumplir las metas, me enfermé. Llegó mi peor mes: no sabía cómo iba a pagar las facturas.</p>', '<p>Miedo a decepcionar a los que quería, a no estar listo, a que no funcionara, a no tener idea de a qué dedicarme. Ese miedo me mantuvo en cargos que no disfrutaba más tiempo del que quería.</p>')
_r('<h3>Ahí entendí que estaba creando desde el miedo.</h3>', '<h3>Hasta que me pregunté: ¿es esta la vida que quiero tener hasta el día que me muera?</h3>')
_r('<p>A pesar del esfuerzo, la inversión y todo lo que sabía, lo hacía todo para demostrar que podía. Había perdido la pasión. Dios me quitó lo que yo estaba endiosando para que me preguntara para qué hago lo que hago.</p>', '<p>Me dio más miedo llegar a los 80 arrepentido que arriesgarme.</p>')
_r('<h3>El avance no depende de lo que sabes, sino de <em>los miedos que no has soltado.</em></h3>', '<h3>Me lancé sin tener todo claro.</h3>')
_r('<p>Esos miedos me hacían creer que no valía si no me esforzaba, me ponían máscaras para encajar y me obligaban a controlarlo todo. Ningún libro me iba a quitar eso.</p>', '<p>Empecé a subir videos para mostrar al Manu espiritual que quería servir. Lo que me sostuvo no fue tenerlo todo resuelto, sino la confianza, las ganas, el disfrute y la pasión de hacer que las cosas pasaran.</p>')
_r('<h3>Hoy sé que no hay que quemarse las pestañas para alcanzar los sueños.</h3>', '<h3>Entre errores y aprendizajes, encontré el sistema para sostener mi marca.</h3>')
_r('<p>La confianza no llega con más conocimiento. Llega cuando te sientas con tus miedos, los transformas y le crees más a Dios que a ellos.</p>', '<p>Y entendí que no basta la estrategia: hace falta conectar con quien eres, soltar los miedos y confiar en Dios y en tu potencial.</p>')
_r('<p>Por eso te ayudo a alcanzar tus metas <em>desde la confianza en ti y en Dios.</em></p>', '<p>Por eso hoy te ayudo a crear una marca conectada contigo y a entrenar <em>la confianza para sostenerla.</em></p>')

BEL = [("nadie debería dejar que el miedo decida <em>la vida que vive.</em>", "Ni el miedo a no estar listo, ni el miedo a que no funcione."),
       ("no hay que quemarse las pestañas <em>para hacer que pase.</em>", "La confianza en ti y en Dios te lleva más lejos que el agotamiento."),
       ("solo hay dos personas que no puedes decepcionar: <em>tu yo de 8 y tu yo de 80.</em>", "Es la pregunta que me hago antes de cada decisión importante.")]

HELLO = '''    <section class="chero" aria-labelledby="ch">
      <div class="agrid">
        <div class="atext">
          <h2 id="ch" class="atitle rv">Hola, soy <em>Manuel Marín.</em></h2>
          <p class="asub rv">Ayudo a quienes se sienten en piloto automático a crear una marca conectada con ellos y a entrenar la confianza para sostenerla, cuestionando los miedos que los frenan, conectando con su esencia y con Dios, y creando el sistema para hacer que pase.</p>
        </div>
        <div class="aphoto" data-reveal role="img" aria-label="Manuel Marín caminando entre plantas, sonriendo"></div>
      </div>
    </section>
'''

CONTENT = '''  <main class="con">
''' + story.replace('<section class="story open" data-story', '<section class="story open first" id="historia" data-story', 1) + '''
    <section class="beliefs" aria-labelledby="bt">
      <h2 class="h2c" id="bt">Creo que</h2>
      <ol class="glist">''' + ''.join('''
        <li class="gi"><span class="gn">%d</span><div><h3>%s</h3><p>%s</p></div></li>''' % (i + 1, t, d) for i, (t, d) in enumerate(BEL)) + '''
      </ol>
    </section>

''' + HELLO + '''
    <section class="close" data-close aria-labelledby="ct">
      <div class="cstick">
        <div class="cglow" aria-hidden="true"></div>
        <h2 class="cphr" id="ct">Hoy entiendo que mis grietas me prepararon para <em>acompañarte en las tuyas.</em></h2>
        <div class="cact">
          <p><strong>Empecemos por saber qué te frena.</strong> El test es gratis y toma 3 minutos.</p>
          <div class="cbtns"><a class="cbtn" href="''' + B + '''/test-miedo" target="_top">Haz el test <span aria-hidden="true">→</span></a><a class="cbtn ghost" href="''' + B + '''/sesiones" target="_top">Conoce las sesiones 1:1</a></div>
        </div>
      </div>
    </section>
  </main>
'''

CSS = '''
/* ===================== Conóceme ===================== */
.mm .con section{border-top:0}
.mm .h2c{font-size:clamp(1.75rem,3vw,2.5rem);line-height:1.2;text-align:center;margin:0 auto 9vh;padding:0 var(--gut)}
.mm .rv{opacity:0;transform:translateY(16px);transition:opacity 1.1s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1)}
.mm .rv.in{opacity:1;transform:none}
.mm .chero{padding:10vh var(--gut) 14vh}
.mm .story.first{padding-top:22vh;scroll-snap-align:start}
.mm .agrid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(40px,6vw,96px);align-items:center;max-width:1180px;margin:0 auto;width:100%}
.mm .akick{font-size:14px;color:var(--soft);margin:0 0 18px}
.mm .akick b{color:var(--yellow);font-weight:600}
.mm .atitle{font-size:clamp(2.2rem,4.6vw,4rem);line-height:1.06;letter-spacing:-.02em;margin:0 0 24px}
.mm .atitle em{color:var(--yellow)}
.mm .asub{font-size:clamp(16px,1.4vw,19px);line-height:1.6;max-width:560px;margin:0 0 18px}
.mm .asub.soft{color:var(--soft);margin-bottom:28px}
.mm .alink{font-size:15px;text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:3px}
.mm .aphoto{aspect-ratio:4/5;border-radius:18px;background:url(__HERO__) 50% 30%/cover;clip-path:inset(14% 0 0 0 round 18px);opacity:0;transform:scale(1.04);transition:clip-path 1.4s cubic-bezier(.77,0,.175,1),opacity .8s ease,transform 1.8s cubic-bezier(.16,1,.3,1)}
.mm .aphoto.in{clip-path:inset(0 0 0 0 round 18px);opacity:1;transform:none}
@media (max-width:860px){.mm .agrid{grid-template-columns:1fr;gap:34px}.mm .aphoto{order:-1;max-width:260px;width:62%;margin:0 auto}.mm .atext{text-align:center}.mm .asub{margin-left:auto;margin-right:auto}}
.mm .skick{text-align:center;font-size:14px;color:var(--yellow);margin:0 0 14px}
.mm .story .sth em{color:var(--yellow)}
.mm .beliefs{padding:12vh var(--gut)}
.mm .glist{list-style:none;padding:0;margin:0 auto;max-width:860px}
.mm .gi{display:grid;grid-template-columns:90px 1fr;gap:24px;align-items:start;padding:40px 0;border-top:1px solid var(--line);opacity:.2;transition:opacity .9s cubic-bezier(.16,1,.3,1)}
.mm .gi.on{opacity:1}
.mm .gn{font-family:var(--serif);font-size:clamp(3rem,6vw,5rem);line-height:1;color:var(--yellow)}
.mm .gi h3{font-family:var(--serif);font-size:clamp(1.3rem,2.2vw,1.8rem);line-height:1.3;margin:0 0 12px}
.mm .gi h3 em{color:var(--yellow)}
.mm .gi p{font-size:16px;line-height:1.7;color:var(--soft);margin:0;max-width:620px}
@media (max-width:760px){.mm .gi{grid-template-columns:54px 1fr;gap:14px;padding:30px 0}}
.mm .cbtns{display:flex;flex-wrap:wrap;justify-content:center;gap:14px}
.mm .cbtn.ghost{background:none;border:1px solid var(--accent);color:var(--fg);font-weight:400}
@media (hover:hover){.mm .cbtn.ghost:hover{background:rgba(237,170,86,.12)}}
@media (prefers-reduced-motion:reduce){.mm .rv,.mm .gi{opacity:1;transform:none;transition:none}.mm .aphoto{opacity:1;clip-path:none;transform:none}}
'''.replace('__HERO__', HERO)

JS = '''
  /* ---- Conóceme: apariciones ---- */
  (function(){
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});
    root.querySelectorAll('.rv,[data-reveal]').forEach(function(el,i){io2.observe(el)});
    root.querySelectorAll('.chero .rv').forEach(function(el,i){el.style.transitionDelay=(i*.16)+'s'});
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
s = s.replace('<title>Manuel Marín · Sin quemarte las pestañas</title>', '<title>Conóceme · Manuel Marín</title>')
# quitar imágenes que esta página no usa
s = re.sub(r'(\.mm \.mimg\.c[123]\{background:linear-gradient\([^)]*\)[^)]*\)),url\(data:[^)]+\)', r'\1', s)
s = re.sub(r'\.mm \.svph\.(amar|mentor|conf)\{([^}]*?)background-image:url\(data:[^)]+\)', lambda m: '.mm .svph.%s{%sbackground-image:none' % (m.group(1), m.group(2)), s)
s = s.replace('<a href="https://manuelmarin.co/conoceme" target="_top">Conóceme</a>', '<a href="https://manuelmarin.co/conoceme" target="_top" aria-current="page" class="cur">Conóceme</a>')
s = s.replace('\n/* menú de navegación completo + menú móvil */', '\n.mm .nav .menu a.cur{opacity:1;color:var(--yellow)}\n/* menú de navegación completo + menú móvil */', 1)
open('/home/claude/web-manu/conoceme.html', 'w').write(s)
print('ok', len(s), 'uris', len(re.findall('data:image', s)))
