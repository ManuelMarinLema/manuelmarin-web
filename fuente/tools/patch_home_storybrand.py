import re
p='home.html'; s=open(p).read()
ns={}
src=open('tools/make_amar.py').read()
m=re.search(r"^SUN = '''.*?'''", src, re.S|re.M); SUN=eval(m.group(0)[6:])
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:80],s.count(old)); s=s.replace(old,new)
# hero
rep('Cumple tus metas<br>sin quemarte las pestañas.<svg','Haz que pase<br>sin quemarte las pestañas.<svg')
# frase scroll + subtítulo
rep('<h2>Para líderes y marcas personales que quieren<br class="d"> <em>lograr metas más grandes sin burnout</em>, al entrenar<br class="d"> la confianza en sí mismos y en Dios.</h2>',
    '<h2>Nadie debería dejar que el miedo<br class="d"> decida <em>la vida que vive</em>.</h2>')
rep('<p class="sub">Entrena tu mentalidad y energía para hacer que pase.</p>',
    '<p class="sub">Te ayudo a crear una marca conectada contigo y a entrenar la confianza para sostenerla.</p>')
# tal vez te pasa
TP='''    <section class="tp" aria-labelledby="tpq">
      <p class="q" id="tpq">Tal vez te pasa…</p>
      <ul class="tplist">
        <li class="tpl">“Por fuera todo funciona, pero <b>por dentro me siento vacío</b>.”</li>
        <li class="tpl">“Tengo mil ideas, pero <b>le doy mil vueltas y no hago nada</b>.”</li>
        <li class="tpl">“<b>¿Así va a ser el resto de mi vida?</b>”</li>
        <li class="tpl">“Me da miedo que hacer marca personal sea <b>volverme un personaje en redes</b>.”</li>
      </ul>
    </section>

    <section class="why" data-why'''
rep('    <section class="why" data-why',TP)
# why
rep(re.search(r'<p class="wphr">.*?</p>',s).group(0),'<p class="wphr">Prefiero dedicarme a lo que me apasiona que arrepentirme a los 80 de <em>no haber sido valiente</em>.</p>')
rep(re.search(r'<p class="wsub">.*?</p>',s).group(0),'<p class="wsub">Fui el niño juicioso, el que hace las cosas bien y puede con todo. Trabajé en marketing y diseño, me iba bien y me ascendían, pero cada lunes sentía un vacío horrible. Vivía en piloto automático, cansado e irritable, y aun así me quedé más tiempo del que quería, porque <b>el miedo estaba decidiendo por mí</b>: miedo a decepcionar a los que quería, a no estar listo, a que no funcionara. Hasta que me pregunté: <b>¿es esta la vida que quiero seguir viviendo hasta el día que me muera?</b> Ahí me lancé a crear mi propia marca sin tener todo claro, con las ganas, el disfrute y la pasión de hacer que pasara. Entre errores y aprendizajes encontré el sistema para sostenerla, y entendí que <b>no basta la estrategia: hace falta conectar con quien eres, soltar los miedos y confiar en Dios y en tu potencial</b>. Hoy ayudo a quienes sienten ese vacío a crear una marca conectada con ellos y a <b>entrenar la confianza para sostenerla</b>.</p>')
# método
rep('<h2>El camino a entrenar tu confianza</h2>','<h2>El camino para crear tu marca</h2>')
rep('<p>Reconoce las creencias y miedos que te frenan para entrenar una mentalidad que te impulse.</p>','<p>Suelta los miedos que te frenan, el “no estoy listo” y el “no lo voy a lograr”.</p>')
rep('<p>Siéntate con tu verdad interior para dejar de pelear con la vida y usar la energía a tu favor.</p>','<p>Conecta con tu esencia y con Dios para saber qué quieres crear de verdad y entrenar la confianza para mantenerlo.</p>')
rep('<p>Convierte tu historia en un “para qué” que te llene de ganas de levantarte en la mañana.</p>','<p>Construye el sistema para hacer que pase y sostenerlo, sin quemarte.</p>')
# servicios: reordenar y textos
rep('<span class="svprom">En 90 días entrenas la confianza para cumplir grandes metas sin quemarte las pestañas.</span>','<span class="svprom">En 3 meses creas una marca conectada contigo y entrenas la confianza para sostenerla.</span>')
rep('<span class="svprom">Desbloquea tu próximo paso en sesiones hechas a tu medida.</span>','<span class="svprom">Crea lo tuyo con un plan hecho a tu medida.</span>')
rows=re.findall(r'      <article class="svrow">.*?</article>\n',s,re.S); assert len(rows)==3
a,se,co=rows
def renum(r,n):
    r=re.sub(r'aria-controls="sv0\d"','aria-controls="sv0%d"'%n,r); r=re.sub(r'id="sv0\d"','id="sv0%d"'%n,r)
    return re.sub(r'<span class="svnum">0\d</span>','<span class="svnum">0%d</span>'%n,r)
s=s.replace(''.join(rows),renum(se,1)+renum(co,2)+renum(a,3))
# CSS + JS
CSS='''
/* tal vez te pasa */
.mm .tp{padding:6vh var(--gut) 14vh;text-align:center}
.mm .tp .q{font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,2vw,1.6rem);margin:0 0 40px}
.mm .tplist{list-style:none;padding:0;margin:0 auto;max-width:620px;text-align:left}
.mm .tpl{position:relative;padding-left:40px;font-size:clamp(17px,1.6vw,20px);line-height:1.5;margin:0 0 22px;color:var(--soft);text-wrap:pretty;opacity:0;transform:translateY(14px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .tpl::before{content:"";position:absolute;left:0;top:.2em;width:22px;height:22px;background:__SUN__ center/contain no-repeat}
.mm .tpl b{color:var(--yellow);font-weight:600}
.mm .tpl.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.mm .tpl{opacity:1;transform:none;transition:none}}
'''.replace('__SUN__',SUN)
rep('\n/* ojo quemado',CSS+'\n/* ojo quemado')
JS='''
  /* ---- Tal vez te pasa: las frases aparecen una a una ---- */
  var tpl=[].slice.call(root.querySelectorAll('.tpl'));
  if(tpl.length&&'IntersectionObserver' in window){var tio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=tpl.indexOf(e.target);setTimeout(function(){e.target.classList.add('in')},i%4*140);tio.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});tpl.forEach(function(l){tio.observe(l)})}else tpl.forEach(function(l){l.classList.add('in')});
'''
rep('\n  /* ---- Bloque 4: servicios ---- */',JS+'\n  /* ---- Bloque 4: servicios ---- */')
open(p,'w').write(s); print('ok')
