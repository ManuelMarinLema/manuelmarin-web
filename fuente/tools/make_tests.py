# Genera test-miedo.html y test-rueda.html con el sistema visual del sitio (nav, ojo, cursor, degradado, profundidad)
import re, json
W = '/home/claude/web-manu/'
home = open(W + 'home.html').read()
src = open(W + 'tools/make_amar.py').read()
ns = {}
exec(src[:src.index('\ns = home\n')], ns)
CSS_A, JS_A = ns['CSS'], ns['JS']
CSS_A = CSS_A.replace(ns['HERO'], 'none').replace(ns['MEME'], 'none')
SUN = ns['SUN']

WEBHOOK = 'https://hook.us2.make.com/exucx3n9ioyk1nmvdgz8dy31ssl3oxin'
CAL_SES = 'https://calendly.com/manuelmarinlema/15min'
WA = 'https://chat.whatsapp.com/F3axjbSggOM6Ya1mIXFhVU'
B = 'https://manuelmarin.co'

# ------------------------------------------------------------------ estilos comunes de los tests
CSS_T = '''
/* ===================== Tests ===================== */
.mm .tz{min-height:100vh;padding:120px var(--gut) 90px;display:flex;flex-direction:column;align-items:center}
.mm .tzin{width:100%;max-width:760px;margin:0 auto}
.mm .tz [hidden]{display:none!important}
.mm .tkick{font-size:14px;color:var(--yellow);margin:0 0 14px;text-align:center}
.mm .tz .heye{width:64px;margin:0 auto 30px;color:var(--cream)}
.mm .tintro{text-align:center}
.mm .tintro .ophr{font-size:clamp(2.2rem,5.4vw,4rem);margin:0 auto 26px}
.mm .tintro .tlead{font-size:clamp(16px,1.5vw,19px);line-height:1.65;color:var(--soft);max-width:600px;margin:0 auto 34px;text-wrap:pretty}
.mm .tintro .tlead b{color:var(--fg);font-weight:600}
.mm .gate{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;max-width:520px;margin:0 auto}
.mm .gate input{flex:1 1 240px;min-width:0;padding:15px 20px;border-radius:999px;border:1px solid var(--line);background:rgba(13,27,31,.35);color:var(--fg);font:inherit;font-size:16px;outline:none;transition:border-color .3s ease}
.mm .gate input::placeholder{color:var(--soft)}
.mm .gate input:focus{border-color:var(--yellow)}
.mm .gate input.bad{border-color:#D47E45}
.mm .gate .cbtn{border:0;cursor:pointer;font:inherit}
.mm .gerr{flex-basis:100%;text-align:center;font-size:14px;color:#E0905A;margin:6px 0 0}
.mm .tmeta{font-size:13px;color:var(--soft);margin:22px 0 0;text-align:center}
/* preguntas */
.mm .qtop{display:flex;align-items:center;gap:16px;margin:0 0 48px}
.mm .qbar{flex:1;height:3px;background:var(--line);border-radius:3px;overflow:hidden}
.mm .qbar i{display:block;height:100%;width:0;background:var(--yellow);border-radius:3px;transition:width .6s cubic-bezier(.16,1,.3,1)}
.mm .qcount{font-family:var(--serif);font-size:14px;color:var(--soft);font-variant-numeric:tabular-nums}
.mm .qarea{text-align:center;font-size:14px;color:var(--yellow);margin:0 0 12px}
.mm .qh{font-family:var(--serif);font-size:clamp(1.5rem,3vw,2.3rem);line-height:1.3;text-align:center;margin:0 auto 36px;max-width:640px;text-wrap:balance}
.mm .qopts{display:flex;flex-direction:column;gap:12px}
.mm .qo{display:flex;align-items:center;gap:16px;text-align:left;width:100%;padding:17px 22px;border-radius:16px;border:1px solid var(--line);background:rgba(13,27,31,.22);color:var(--fg);font:inherit;font-size:16px;line-height:1.5;cursor:pointer;opacity:0;transform:translateY(12px);transition:opacity .6s cubic-bezier(.16,1,.3,1),transform .6s cubic-bezier(.16,1,.3,1),border-color .35s ease,background .35s ease}
.mm .qo.in{opacity:1;transform:none}
.mm .qo::before{content:"";flex:none;width:20px;height:20px;background:__SUN__ center/contain no-repeat;opacity:.25;transition:opacity .35s ease,transform .5s cubic-bezier(.16,1,.3,1)}
@media (hover:hover){.mm .qo:hover{border-color:rgba(237,170,86,.6);background:rgba(237,170,86,.06)}.mm .qo:hover::before{opacity:1;transform:rotate(45deg)}}
.mm .qo.pick{border-color:var(--yellow);background:rgba(237,170,86,.12)}
.mm .qo.pick::before{opacity:1}
.mm .qo:focus-visible{outline:2px solid var(--yellow);outline-offset:3px}
.mm .qh,.mm .qarea{transition:opacity .45s ease,transform .6s cubic-bezier(.16,1,.3,1)}
.mm .qwrap.out .qh,.mm .qwrap.out .qarea{opacity:0;transform:translateY(-10px)}
.mm .qback{display:block;margin:26px auto 0;background:none;border:0;color:var(--soft);font:inherit;font-size:14px;cursor:pointer}
.mm .qback:disabled{opacity:.3;cursor:default}
/* resultado */
.mm .tres{text-align:center}
.mm .rname{font-family:var(--serif);font-size:clamp(2.8rem,7vw,5rem);line-height:1.05;letter-spacing:-.02em;margin:0 0 10px}
.mm .rpct{font-family:var(--serif);font-size:clamp(2rem,4vw,3rem);color:var(--yellow);margin:0}
.mm .rtier,.mm .rpaz{font-size:16px;color:var(--soft);max-width:560px;margin:0 auto 14px}
.mm .rpaz{margin-top:10px;color:var(--fg)}
.mm .rtell{font-family:var(--serif);font-style:italic;font-size:clamp(1.1rem,1.8vw,1.35rem);line-height:1.5;color:var(--yellow);max-width:600px;margin:38px auto 26px;text-wrap:balance}
.mm .rfear{font-family:var(--serif);font-size:clamp(1.4rem,2.6vw,2rem);line-height:1.35;max-width:620px;margin:0 auto 60px;text-wrap:balance}
.mm .rfear em{color:var(--yellow)}
.mm .tcard{text-align:left;border:1px solid var(--line);border-radius:20px;padding:30px 30px;margin:0 0 18px;background:rgba(13,27,31,.18)}
.mm .tcard h3{font-family:var(--serif);font-size:20px;margin:0 0 12px}
.mm .tcard p{margin:0;font-size:16px;line-height:1.7;color:var(--soft)}
.mm .tcard p+p{margin-top:12px}
.mm .tcard .secline{font-family:var(--serif);font-size:19px;color:var(--fg);margin:0 0 8px}
.mm .tcard .secline span{color:var(--yellow)}
.mm .tcard ul{list-style:none;padding:0;margin:8px 0 0}
.mm .tcard li{font-size:15px;color:var(--fg);margin:4px 0}
.mm .tcard li span{color:var(--soft)}
.mm .tcard .note{font-size:13px;opacity:.7}
/* mapa de energía */
.mm .emap{display:flex;gap:22px;align-items:stretch;margin:6px 0 16px}
.mm .escale{position:relative;width:54px;flex:none;min-height:260px;border-radius:14px;overflow:hidden;background:linear-gradient(to top,#D47E45 0%,#EDAA56 34%,#3E6A72 64%,#B1CAD1 100%)}
.mm .e200{position:absolute;left:0;right:0;border-top:2px dashed rgba(255,255,255,.85)}
.mm .emk{position:absolute;left:50%;bottom:4%;width:16px;height:16px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px rgba(13,27,31,.35),0 0 18px rgba(255,255,255,.7);transform:translate(-50%,50%);transition:bottom 1.8s cubic-bezier(.16,1,.3,1) .3s}
.mm .elabels{flex:1;display:flex;flex-direction:column;justify-content:space-between;font-size:14px}
.mm .elabels b{display:block;font-family:var(--serif);font-weight:400;font-size:16px}
.mm .elabels span{color:var(--soft)}
.mm .elabels .you b{color:#E0905A}
.mm .elabels .goal b{color:var(--fg)}
.mm .elabels .ref b{color:var(--soft)}
/* siguiente paso */
.mm .tnext{margin-top:12vh;text-align:center}
.mm .tnext h2{font-size:clamp(1.9rem,4vw,3rem);line-height:1.2;margin:0 0 22px}
.mm .tnext h2 em{color:var(--yellow)}
.mm .tnext p{font-size:17px;line-height:1.7;color:var(--soft);max-width:600px;margin:0 auto 18px;text-wrap:pretty}
.mm .tnext p b{color:var(--fg);font-weight:600}
.mm .tnext .tbig{font-family:var(--serif);font-size:clamp(1.3rem,2.2vw,1.7rem);line-height:1.45;color:var(--fg);max-width:640px;margin:8px auto 30px}
.mm .tnext .tbig em{color:var(--yellow)}
.mm .tacts{display:flex;flex-wrap:wrap;gap:16px 24px;justify-content:center;align-items:center;margin:8px 0 0}
.mm .tlink{font-size:15px;color:var(--fg);text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:3px}
.mm .tlist{list-style:none;padding:0;margin:24px auto 30px;max-width:600px;text-align:left}
.mm .tlist li{position:relative;padding-left:36px;margin:0 0 16px;font-size:16px;line-height:1.6;color:var(--soft)}
.mm .tlist li::before{content:"";position:absolute;left:0;top:.2em;width:20px;height:20px;background:__SUN__ center/contain no-repeat}
.mm .tlist li b{color:var(--fg);font-weight:600}
.mm .ttools{display:flex;flex-direction:column;align-items:center;gap:14px;margin-top:10vh}
.mm .tghost{background:none;border:1px solid var(--accent);color:var(--fg);border-radius:999px;padding:12px 22px;font:inherit;font-size:15px;cursor:pointer;transition:background .4s ease,color .4s ease}
@media (hover:hover){.mm .tghost:hover{background:var(--accent);color:var(--ink)}}
.mm .tplain{background:none;border:0;color:var(--soft);font:inherit;font-size:14px;cursor:pointer}
/* aparición del resultado */
.mm .rv2{opacity:0;transform:translateY(16px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .rv2.in{opacity:1;transform:none}
@media (max-width:760px){.mm .tz{padding-top:100px}.mm .tcard{padding:24px 22px}.mm .qo{padding:15px 18px}.mm .qtop{margin-bottom:36px}}
@media (prefers-reduced-motion:reduce){.mm .qo,.mm .rv2{opacity:1;transform:none;transition:none}.mm .emk{transition:none}}
/* rueda */
.mm .radar{max-width:520px;margin:0 auto 10px}
.mm .radar svg{width:100%;height:auto;display:block;overflow:visible}
.mm .radar .rpoly{transform-origin:260px 225px;transform:scale(0);transition:transform 1.6s cubic-bezier(.16,1,.3,1) .2s}
.mm .radar.in .rpoly{transform:scale(1)}
.mm .radar .rlab{opacity:0;transition:opacity .8s ease}
.mm .radar.in .rlab{opacity:1}
.mm .tareas{max-width:620px;margin:0 auto}
.mm .tarea{padding:18px 0;border-top:1px solid var(--line)}
.mm .tarea:last-child{border-bottom:1px solid var(--line)}
.mm .tarea .tn{font-family:var(--serif);font-size:20px}
.mm .tarea .ts{font-family:var(--serif);color:var(--yellow);margin-left:10px}
.mm .tarea p{margin:6px 0 0;color:var(--soft);font-size:15px}
.mm .tcard .ch{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.mm .tcard .ch .sc{font-family:var(--serif);color:var(--yellow);font-size:19px}
.mm .tcard .hl2{font-size:14px;color:var(--yellow);margin:0 0 10px}
.mm .tcard ul.hab li{position:relative;padding-left:22px;margin:0 0 10px;font-size:16px;line-height:1.6}
.mm .tcard ul.hab li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--yellow)}
.mm .ofc{text-align:left;border:1px solid rgba(237,170,86,.45);border-radius:20px;padding:30px;margin:0 0 18px;background:radial-gradient(120% 80% at 0% 0%,rgba(237,170,86,.09),transparent 60%)}
.mm .ofc .otag{font-family:var(--serif);font-style:italic;color:var(--yellow);font-size:clamp(1.2rem,2vw,1.5rem);margin:0 0 10px}
.mm .ofc h3{font-family:var(--serif);font-size:22px;margin:0 0 8px}
.mm .ofc .owhy{font-size:14px;color:var(--yellow);margin:0 0 10px}
.mm .ofc p{font-size:16px;line-height:1.65;color:var(--soft);margin:0 0 10px}
.mm .ofc p b{color:var(--fg);font-weight:600}
.mm .ofc .oprice{font-size:14px;margin:0 0 20px}
.mm .tsec{margin-top:12vh}
.mm .tsec>h2{font-size:clamp(1.9rem,4vw,3rem);line-height:1.2;text-align:center;margin:0 0 16px}
.mm .tsec>h2 em{color:var(--yellow)}
.mm .tsec>.tsub{text-align:center;color:var(--soft);max-width:560px;margin:0 auto 36px;font-size:16px;line-height:1.65}
'''.replace('__SUN__', SUN)

# ------------------------------------------------------------------ JS común
JS_COMMON = r'''
  var T = window.__mmT = {};
  T.$ = function(id){ return root.querySelector('#'+id); };
  T.valid = function(e){ return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e); };
  T.hook = function(data){ if(!T.WEBHOOK) return; try{
    var fr=document.createElement('iframe'); fr.name='mk_sink_'+Date.now(); fr.style.display='none'; document.body.appendChild(fr);
    var f=document.createElement('form'); f.method='POST'; f.action=T.WEBHOOK; f.target=fr.name; f.style.display='none';
    Object.keys(data).forEach(function(k){ var i=document.createElement('input'); i.type='hidden'; i.name=k; i.value=data[k]; f.appendChild(i); });
    document.body.appendChild(f); f.submit(); }catch(e){} };
  T.top = function(el){ var y=(el||root).getBoundingClientRect().top+scrollY-90; scrollTo({top:Math.max(0,y),behavior:reduce?'auto':'smooth'}); };
  T.reveal = function(scope){ var els=[].slice.call(scope.querySelectorAll('.rv2')); els.forEach(function(el){ el.classList.remove('in'); });
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); },{rootMargin:'0px 0px -10% 0px'});
    els.forEach(function(el){ io.observe(el); }); };
  T.options = function(box, list, onPick){
    box.innerHTML='';
    list.forEach(function(o, k){ var b=document.createElement('button'); b.type='button'; b.className='qo'; b.textContent=o[0];
      b.addEventListener('click', function(){ if(box.dataset.lock) return; box.dataset.lock=1; b.classList.add('pick'); setTimeout(function(){ delete box.dataset.lock; onPick(o); }, reduce?0:320); });
      box.appendChild(b); setTimeout(function(){ b.classList.add('in'); }, reduce?0:80+k*70); });
  };
  T.pdf = function(el, name, btn, hideSel){
    function go(){ var lbl=btn.textContent; btn.textContent='Generando PDF…'; btn.disabled=true;
      var hide=[].slice.call(root.querySelectorAll(hideSel)); var prev=hide.map(function(x){ return x.style.display; }); hide.forEach(function(x){ x.style.display='none'; });
      (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(function(){
        return html2canvas(el,{backgroundColor:'#16292D',scale:2,useCORS:true}); }).then(function(c){
        var pw=595.28, ih=c.height*(pw/c.width), pdf=new window.jspdf.jsPDF({orientation:'p',unit:'pt',format:[pw,ih]});
        pdf.setFillColor(22,41,45); pdf.rect(0,0,pw,ih,'F'); pdf.addImage(c.toDataURL('image/png'),'PNG',0,0,pw,ih,'','FAST'); pdf.save(name);
      }).catch(function(){ alert('Hubo un problema generando el PDF. Inténtalo de nuevo.'); }).then(function(){
        hide.forEach(function(x,i){ x.style.display=prev[i]; }); btn.textContent=lbl; btn.disabled=false; }); }
    if(window.html2canvas && window.jspdf) return go();
    var srcs=['https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js','https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'], n=0;
    btn.textContent='Preparando PDF…';
    srcs.forEach(function(u){ var s=document.createElement('script'); s.src=u; s.onload=function(){ if(++n===2) go(); }; s.onerror=function(){ alert('No se pudo cargar el generador de PDF. Revisa tu conexión.'); }; document.head.appendChild(s); });
  };
  T.gate = function(formId, inputId, errId, onOk){
    var f=T.$(formId), inp=T.$(inputId), er=T.$(errId);
    inp.addEventListener('input', function(){ er.hidden=true; inp.classList.remove('bad'); });
    f.addEventListener('submit', function(e){ e.preventDefault(); var v=inp.value.trim();
      if(!v){ er.textContent='Escribe tu correo para empezar.'; er.hidden=false; inp.classList.add('bad'); inp.focus(); return; }
      if(!T.valid(v)){ er.textContent='Asegúrate de que sea un correo válido.'; er.hidden=false; inp.classList.add('bad'); inp.focus(); return; }
      onOk(v); });
  };
'''


def build(content, js, title, fname, cur_href=None):
    s = home
    a = s.index('  <!-- 1 · HERO: tu foto + el ojo -->')
    b = s.index('</div>\n<script>')
    s = s[:a] + content + s[b:]
    s = s.replace('\n/* ojo quemado', CSS_A + CSS_T + '\n/* ojo quemado', 1)
    s = s.replace('\n  /* ---- Bloque 4: servicios ---- */', JS_A + JS_COMMON + js + '\n  /* ---- Bloque 4: servicios ---- */', 1)
    s = s.replace('<title>Manuel Marín · Sin quemarte las pestañas</title>', '<title>%s</title>' % title)
    # imágenes del home que estas páginas no usan
    s = re.sub(r'\.mm \.story \.(kid|fam|desk|grad|guia|reiki|me)\{background-image:url\(data:[^)]+\)', lambda m: '.mm .story .%s{background-image:none' % m.group(1), s)
    s = re.sub(r'\.mm \.svph\.(amar|mentor|conf)\{([^}]*?)background-image:url\(data:[^)]+\)', lambda m: '.mm .svph.%s{%sbackground-image:none' % (m.group(1), m.group(2)), s)
    s = re.sub(r'(\.mm \.mimg\.c[123]\{background:linear-gradient\(180deg,rgba\(13,27,31,\.05\) 40%,rgba\(13,27,31,\.6\)\),)url\(data:[^)]+\)', r'\1none', s)
    s = re.sub(r'(<div class="fimg" aria-hidden="true" style="--img:)url\(data:[^)]+\)', r'\1none', s)
    s = re.sub(r'(\.mm \.wphoto\{[^}]*?background:)url\(data:[^)]+\)', r'\1none', s)
    if cur_href:
        s = s.replace('<a class="mtest" href="%s" target="_top">' % cur_href, '<a class="mtest cur" aria-current="page" href="%s" target="_top">' % cur_href)
    open(W + fname, 'w').write(s)
    print(fname, len(s), 'imgs', len(re.findall('data:image/jpeg', s)))


# ================================================================== TEST DEL MIEDO
TYPES = {
 "exigente": {"name": "El Exigente", "tell": "“Nunca está suficientemente bien. Lo lograste… pero pudiste hacerlo mejor.”", "fear": "Debajo de esa exigencia hay un miedo más profundo: <em>no ser suficiente.</em>", "drain": "Te mides solo por el resultado, y cada logro sube la vara. La meta se aleja justo cuando la tocas. Es agotador y nunca te alcanza.", "freq": 175, "freqName": "Orgullo · 175", "freqNote": "un poder frágil que depende de que todo salga perfecto"},
 "afanado": {"name": "El Afanado", "tell": "“Ya, ya, rápido. La próxima meta sí me va a llenar.”", "fear": "Debajo del afán hay un miedo a <em>quedarte quieto y sentirte vacío.</em>", "drain": "Vives en la prisa: la mente no para, el cuerpo tampoco. Logras cosas pero nunca llegas, porque el afán siempre te pide que hagas más y estés ocupado.", "freq": 125, "freqName": "Deseo · 125", "freqNote": "correr sin llegar, siempre detrás de lo que sigue"},
 "paralizado": {"name": "El Paralizado", "tell": "“Cuando esté listo. Lo tengo que pensar más.” Y el lunes… sigues igual.", "fear": "Debajo de tu preparación realmente hay un miedo <em>a fallar.</em> Te imaginas el peor escenario y por eso nunca das el primer paso.", "drain": "Esperas tener certeza para arrancar, y la certeza no llega. Mientras tanto, la vida que quieres se sigue posponiendo.", "freq": 100, "freqName": "Miedo · 100", "freqNote": "la raíz: la certeza que esperas nunca llega sola"},
 "complaciente": {"name": "El Camaleón", "tell": "“¿Qué van a pensar? Tengo que mantener mi imagen.” Y haces lo que se espera de ti.", "fear": "Debajo de complacer hay un miedo <em>al rechazo</em> que te aleja de ser tu versión más auténtica.", "drain": "Tu energía se va en no decepcionar a nadie, y tu verdad queda de última. Terminas con una vida que se ve bien por fuera pero vacía por dentro.", "freq": 30, "freqName": "Culpa · 30", "freqNote": "cuidar tu imagen te aleja de tu verdad"},
 "controlador": {"name": "El Controlador", "tell": "“Si no lo hago yo, sale mal.” Te cuesta demasiado soltar, no confías.", "fear": "Debajo del control hay un miedo <em>a fracasar y que crean que no eres valioso.</em>", "drain": "Cargas todo porque soltar te da pánico. Cada día estás más cansado, más estresado y te vuelves el cuello de botella de tu propia vida, siempre preocupado de lo que va a salir mal.", "freq": 150, "freqName": "Control · 150", "freqNote": "cargarlo todo te tensa y te frena"},
}
QUESTIONS = [
 {"q": "Tienes una idea que te emociona. ¿Qué pasa primero?", "a": [["La mejoro en mi cabeza hasta que esté perfecta", "exigente"], ["Quiero lanzarla ya, antes de perder el impulso", "afanado"], ["No sé por dónde empezar, normalmente lo dejo para después", "paralizado"], ["Pienso en el impacto que tendría en mi imagen o reputación", "complaciente"], ["Planeo cómo revisar cada detalle para que no falle", "controlador"], ["La empiezo con lo que tengo y la ajusto en el camino", "paz"]]},
 {"q": "Es domingo en la noche. ¿Qué sientes?", "a": [["Que pude haber hecho más, que no rindió como debía", "exigente"], ["Ansiedad por todo lo que voy a hacer esta semana", "afanado"], ["Que otra semana se fue y no arranqué lo que quería", "paralizado"], ["Que puedo hacerlo mejor para que reconozcan mi trabajo", "complaciente"], ["Repasando todo lo que tiene que estar bajo control", "controlador"], ["Tranquilo, con ganas de lo que trae la semana", "paz"]]},
 {"q": "Alguien te felicita por un logro. ¿Qué te dice tu voz interna?", "a": [["“Sí, pero pude hacerlo mejor”", "exigente"], ["“Gracias… aunque todavía queda mucho por hacer”", "afanado"], ["“Ojalá supieran lo que me costó decidirme”", "paralizado"], ["“¡Por fin se dan cuenta!”", "complaciente"], ["“Salió bien porque siempre estuve pendiente”", "controlador"], ["“Gracias.” Y me lo disfruto sin buscarle el pero", "paz"]]},
 {"q": "Lo que más te frena de dar un paso grande es…", "a": [["Que no quede perfecto", "exigente"], ["Sacarle el tiempo que necesita, vivo corriendo", "afanado"], ["La sigo posponiendo sin querer", "paralizado"], ["Que dañe mi imagen o decepcionar a alguien", "complaciente"], ["No saber si va a salir como quiero", "controlador"], ["Casi nada. Me da miedo, pero lo doy igual", "paz"]]},
 {"q": "Cuando algo sale mal, por dentro te dices…", "a": [["“Debí saber que iba a pasar, fue mi culpa”", "exigente"], ["“Otro retraso y tanto por hacer, no tengo tiempo para esto”", "afanado"], ["“Por eso mejor no me arriesgo”", "paralizado"], ["“¿Qué van a pensar de mí?”", "complaciente"], ["“Si lo hubiera hecho yo, no pasa”", "controlador"], ["“¿Qué aprendo de esto?” Me dolió, pero sigo", "paz"]]},
 {"q": "Parar para descansar o no hacer nada se siente…", "a": [["Como que estoy fallando o perdiendo el tiempo", "exigente"], ["Imposible, no soy capaz de parar la mente", "afanado"], ["Bien… aunque me da miedo quedarme ahí de más", "paralizado"], ["Culposo si hay alguien a quien podría estar ayudando", "complaciente"], ["Incómodo, siento que algo se me va de las manos", "controlador"], ["Necesario. Descanso sin culpa y vuelvo con más energía", "paz"]]},
 {"q": "Si fueras del todo honesto contigo, lo que más te asusta es…", "w": 2, "a": [["Esforzarme al máximo y que aun así no sea suficiente", "exigente"], ["Parar y sentir que sigo sintiéndome vacío", "afanado"], ["Arriesgarme, fallar y confirmar que no era capaz", "paralizado"], ["Que me rechacen o no sea suficiente por ser mi versión más real", "complaciente"], ["Soltar el control y que todo se me derrumbe", "controlador"]]},
]

MIEDO_HTML = '''  <main class="amar tmain">
    <section class="tz" id="tz" aria-live="polite">
      <div class="tzin">
        <!-- intro -->
        <div class="tintro" id="tIntro">
          <div class="eye heye" data-eye></div>
          <p class="tkick">Test gratis · 1 minuto</p>
          <h1 class="ophr">¿Qué miedo te está <em>frenando?</em></h1>
          <p class="tlead rv">La mayoría no cree que sea el miedo lo que los frena. Pensamos que es falta de tiempo, de disciplina o de estrategia. En estas 7 preguntas descubres <b>qué cara del miedo te está alejando de tus metas y qué hacer para soltarla.</b></p>
          <form class="gate rv" id="tGate" novalidate>
            <input type="email" id="tEmail" autocomplete="email" placeholder="Tu mejor correo" aria-label="Tu correo">
            <button class="cbtn" type="submit">Empezar el test <span aria-hidden="true">→</span></button>
            <p class="gerr" id="tErr" role="alert" hidden></p>
          </form>
          <p class="tmeta rv">Sé honesto, nadie te está mirando.</p>
        </div>

        <!-- preguntas -->
        <div class="qwrap" id="tQuiz" hidden>
          <div class="qtop"><div class="qbar"><i id="tFill"></i></div><span class="qcount" id="tCount"></span></div>
          <h2 class="qh" id="tQ"></h2>
          <div class="qopts" id="tOpts"></div>
          <button class="qback" id="tBack" type="button">← Atrás</button>
        </div>

        <!-- resultado -->
        <div class="tres" id="tRes" hidden>
          <div id="tPdf">
            <div class="eye heye" data-eye></div>
            <p class="tkick">Tu resultado</p>
            <p class="rtier" id="rTier" hidden></p>
            <h2 class="rname" id="rName"></h2>
            <p class="rpct" id="rPct"></p>
            <p class="rpaz" id="rPaz" hidden></p>
            <p class="rtell rv2" id="rTell"></p>
            <p class="rfear rv2" id="rFear"></p>

            <div class="tcard rv2"><h3 id="rDrainT">Cómo te drena la energía</h3><p id="rDrain"></p></div>
            <div class="tcard rv2" id="rMapC">
              <h3>Tu energía hoy</h3>
              <div class="emap">
                <div class="escale"><div class="e200" id="rL200"></div><div class="emk" id="rMk"></div></div>
                <div class="elabels">
                  <div class="goal"><b>Amor · 500</b><span>Crear desde la plenitud</span></div>
                  <div class="goal" id="rMid"><b id="rMidN">Valentía · 200</b><span id="rMidT">El salto: dar el paso con el miedo al lado</span></div>
                  <div class="you" id="rBot"><b id="rFreqN"></b><span id="rFreqT"></span></div>
                </div>
              </div>
              <p id="rUnder"></p>
              <p class="note">Nos apoyamos en el mapa de consciencia de David Hawkins: un marco para ubicarte y ver el salto que sigue.</p>
            </div>
            <div class="tcard rv2" id="rSec" hidden>
              <h3>Tus miedos secundarios</h3>
              <p class="secline"><span id="rSecN"></span> · <span id="rSecP"></span></p>
              <p id="rSecT"></p>
              <div id="rRest" hidden><p class="note" style="margin-top:14px">También aparecen en ti:</p><ul id="rRestL"></ul></div>
            </div>
          </div>

          <!-- siguiente paso: evento (hasta el 3 dic) o sesiones 1:1 -->
          <div class="tnext" id="nEvt" hidden>
            <h2 class="rv2">¿Cuál es el <em>siguiente paso?</em></h2>
            <p class="rv2">El miedo no tiene que dirigir tu vida, porque la valentía se entrena. <b>Soltar el miedo te devuelve la energía, la confianza y la capacidad de tomar acción por lo que tanto quieres.</b></p>
            <p class="tbig rv2">Por eso creé <em>Del miedo a la valentía</em>, un evento en vivo y gratis de 3 días (1, 2 y 3 de diciembre, 7:00 pm hora Colombia).</p>
            <ul class="tlist rv2"><li><b>Qué te llevas:</b> ver tu miedo de frente, soltarlo en vivo y una herramienta para volver a tu energía cuando el miedo aparezca.</li><li><b>Cómo funciona:</b> día 1, mirarte · día 2, sentir y soltar · día 3, transformar.</li></ul>
            <p class="rv2">Entra al grupo privado de WhatsApp: ahí llega el link de cada sesión.</p>
            <div class="tacts rv2"><a class="cbtn" id="nWa" href="''' + WA + '''" target="_blank" rel="noopener">Entrar al grupo de WhatsApp <span aria-hidden="true">→</span></a></div>
          </div>
          <div class="tnext" id="nSes" hidden>
            <h2 class="rv2">¿Cuál es el <em>siguiente paso?</em></h2>
            <p class="rv2">El miedo no tiene que dirigir tu vida, porque la valentía se entrena. <b>Soltar el miedo te devuelve la energía, la confianza y la capacidad de tomar acción por lo que tanto quieres.</b></p>
            <p class="tbig rv2">En las Sesiones 1:1 trabajamos tu mente y tu energía para que <em id="nWho">tu miedo</em> deje de decidir por ti, y cumplas grandes metas sin quemarte las pestañas.</p>
            <div class="tacts rv2"><a class="cbtn" id="nCal" href="''' + CAL_SES + '''" target="_blank" rel="noopener">Agenda tu llamada gratis <span aria-hidden="true">→</span></a><a class="tlink" id="nMore" href="''' + B + '''/sesiones" target="_top">Conoce las Sesiones 1:1 →</a></div>
            <p class="tmeta rv2">Es una llamada de 20 minutos. Si no es para ti, voy a ser el primero en decírtelo.</p>
          </div>

          <div class="ttools"><button class="tghost" id="tPdfBtn" type="button">Descargar mi resultado en PDF</button><button class="tplain" id="tAgain" type="button">Volver a empezar</button></div>
        </div>
      </div>
    </section>
  </main>
'''

MIEDO_JS = r'''
  /* ---- Test del miedo ---- */
  (function(){ if(!root.querySelector('#tGate')) return;
    var $=T.$; T.WEBHOOK=''' + json.dumps(WEBHOOK) + r''';
    var TYPES=''' + json.dumps(TYPES, ensure_ascii=False) + r''', QS=''' + json.dumps(QUESTIONS, ensure_ascii=False) + r''';
    var EVT_END=Date.parse('2026-12-03T20:30:00-05:00');
    var i=0, ans=[], email='', cur=null, ORD=[];
    function shuffle(a){ for(var k=a.length-1;k>0;k--){ var j=Math.floor(Math.random()*(k+1)); var t=a[k]; a[k]=a[j]; a[j]=t; } return a; }
    T.gate('tGate','tEmail','tErr', function(v){ email=v; T.hook({email:v,etapa:'inicio',origen:'test-del-miedo-a-la-valentia'});
      ORD=QS.map(function(q){ return shuffle(q.a.slice()); }); $('tIntro').hidden=true; $('tQuiz').hidden=false; i=0; ans=[]; render(); T.top($('tz')); });
    $('tBack').onclick=function(){ if(i>0){ i--; ans.pop(); render(); } };
    $('tAgain').onclick=function(){ i=0; ans=[]; $('tRes').hidden=true; ORD=QS.map(function(q){ return shuffle(q.a.slice()); }); $('tQuiz').hidden=false; render(); T.top($('tz')); };
    function render(){ var Q=QS[i], w=$('tQuiz');
      $('tCount').textContent=('0'+(i+1)).slice(-2)+' / '+('0'+QS.length).slice(-2);
      $('tFill').style.width=(i/QS.length*100)+'%'; $('tBack').disabled=i===0;
      w.classList.add('out');
      setTimeout(function(){ $('tQ').textContent=Q.q; w.classList.remove('out');
        T.options($('tOpts'), ORD[i]||Q.a, function(o){ ans[i]=o[1]; i++; if(i<QS.length) render(); else result(); }); }, reduce?0:220); }
    function result(){ $('tFill').style.width='100%';
      var W=QS.map(function(q){ return q.w||1; }), total=0, tally={};
      ans.forEach(function(t,k){ tally[t]=(tally[t]||0)+W[k]; total+=W[k]; }); total=total||1;
      var order=Object.keys(TYPES).filter(function(t){ return tally[t]; }).sort(function(a,b){ return tally[b]-tally[a]; });
      var win=order[0]||'paralizado', r=TYPES[win]; cur=win;
      T.hook({email:email,miedo:win,perfil:r.name,etapa:'resultado',origen:'test-del-miedo-a-la-valentia'});
      $('rName').textContent=r.name; $('rPct').textContent=Math.round(tally[win]/total*100)+'%';
      $('rTell').textContent=r.tell; $('rFear').innerHTML=r.fear;
      var sec=order[1];
      if(sec){ $('rSecN').textContent=TYPES[sec].name; $('rSecP').textContent=Math.round(tally[sec]/total*100)+'%'; $('rSecT').innerHTML=TYPES[sec].fear+' '+TYPES[sec].drain;
        var rest=order.slice(2); $('rRestL').innerHTML=rest.map(function(t){ return '<li>'+TYPES[t].name+' <span>· '+Math.round(tally[t]/total*100)+'%</span></li>'; }).join(''); $('rRest').hidden=!rest.length; $('rSec').hidden=false; }
      else $('rSec').hidden=true;
      var pazN=ans.filter(function(t){ return t==='paz'; }).length, pazW=ans.reduce(function(s,t,k){ return s+(t==='paz'?W[k]:0); },0);
      var tier=pazN>=5?3:(pazN>=3?2:1);
      if(pazN>0){ $('rPaz').textContent='Y un '+Math.round(pazW/total*100)+'% de tus respuestas ya salen desde la valentía.'; $('rPaz').hidden=false; } else $('rPaz').hidden=true;
      var TT={2:'Ya diste varios pasos con el miedo al lado. Pero cuando algo de verdad te importa, todavía se asoma este:',3:'Vives buena parte de tu vida desde la valentía. Aun así, este es el miedo que más se te asoma cuando algo te importa:'};
      if(tier>1){ $('rTier').textContent=TT[tier]; $('rTier').hidden=false; } else $('rTier').hidden=true;
      var UN={1:'Esta es tu frecuencia hoy. Desde aquí, por más que te esfuerces, los resultados no llegan hasta que no superas esos miedos más profundos.',2:'Esta es tu frecuencia hoy: justo en el umbral. Ya das pasos con el miedo al lado; el reto ahora es sostenerlo cuando algo de verdad te importa.',3:'Esta es tu frecuencia hoy: por encima del umbral. El miedo todavía aparece, pero ya no decide por ti. El siguiente paso es soltar lo que aún se asoma y crear desde ahí.'};
      $('rUnder').textContent=UN[tier];
      var SOFT={exigente:'Cuando algo te importa de verdad, vuelve la vara alta: lo revisas una vez más, le encuentras el pero y el logro te dura poco. Te frena menos que antes, pero justo en lo que más quieres te quita el disfrute.',afanado:'Cuando hay mucho en juego, la mente se acelera y vuelves a correr. Haces más pero disfrutas menos, y parar se siente como perder el tiempo.',paralizado:'Cuando el paso es grande, aparece la duda y lo dejas para cuando esté más claro. Te pasa sobre todo con lo que más quieres, y por eso es lo que más cuesta.',complaciente:'Cuando una decisión puede incomodar a alguien, te guardas un poco de ti. Cedes en lo pequeño para no decepcionar, y lo que de verdad quieres queda en pausa.',controlador:'Cuando algo importa, vuelves a querer tenerlo todo bajo control. Te cuesta delegar y soltar, y esa carga extra te quita más energía de la que crees.'};
      $('rDrainT').textContent=tier>1?'Cómo te drena cuando aparece':'Cómo te drena la energía'; $('rDrain').textContent=tier>1?SOFT[win]:r.drain;
      $('rFreqN').textContent=r.freqName;
      if(tier===1){ $('rMid').className='goal'; $('rMidN').textContent='Valentía · 200'; $('rMidT').textContent='El salto: dar el paso con el miedo al lado'; $('rBot').className='you'; $('rFreqT').textContent=r.freqNote; }
      else { $('rMid').className='you'; $('rMidN').textContent=tier===2?'Valentía · 200':'Valentía · 200+'; $('rMidT').textContent=tier===2?'Aquí estás: ya das el paso con el miedo al lado':'Aquí estás: el miedo aparece, pero ya no decide por ti'; $('rBot').className='ref'; $('rFreqT').textContent='A donde te jala tu miedo cuando algo te importa'; }
      var pc=function(v){ return Math.max(4,Math.min(96,v/540*100)); };
      $('rL200').style.bottom=pc(200)+'%'; var mk=$('rMk'); mk.style.bottom='4%';
      var target=pc(tier===3?300:(tier===2?200:r.freq))+'%';
      new IntersectionObserver(function(es,o){ if(es[0].isIntersecting){ mk.style.bottom=target; o.disconnect(); } },{threshold:.4}).observe($('rMapC'));
      $('nWho').textContent=r.name.replace(/^El /,'tu ');
      var evt=Date.now()<EVT_END; $('nEvt').hidden=!evt; $('nSes').hidden=evt;
      $('tQuiz').hidden=true; $('tRes').hidden=false; T.top($('tz')); T.reveal($('tRes'));
      var nm=$('rName'); nm.style.opacity=0; setTimeout(function(){ nm.style.transition='opacity 1.2s ease'; nm.style.opacity=1; },reduce?0:250);
    }
    var sentE=false, sentS=false;
    $('nWa').addEventListener('click',function(){ if(!sentE){ sentE=true; T.hook({email:email,miedo:cur,perfil:(TYPES[cur]||{}).name||'',etapa:'evento',origen:'test-del-miedo-a-la-valentia'}); } });
    $('nCal').addEventListener('click',function(){ if(!sentS){ sentS=true; T.hook({email:email,miedo:cur,perfil:(TYPES[cur]||{}).name||'',etapa:'sesiones',origen:'test-del-miedo-a-la-valentia'}); } });
    $('tPdfBtn').onclick=function(){ T.pdf($('tPdf'),'mi-resultado-del-miedo.pdf',this,'.qback'); };
  })();
'''

build(MIEDO_HTML, MIEDO_JS, '¿Qué miedo te frena? · Manuel Marín', 'test-miedo.html', 'https://manuelmarin.co/test-miedo')

