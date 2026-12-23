# Rueda de la vida v2 — 35 afirmaciones 0-10 (último mes), mapa interior por dimensiones e historial por correo (Google Sheet)
import json
W = '/home/claude/web-manu/'
src = open(W + 'tools/make_tests.py').read()
ns = {}
exec(src[:src.index("build(MIEDO_HTML")], ns)
build = ns['build']

# Pega aquí la URL de la app web de Google Apps Script (termina en /exec). Vacía = la rueda funciona sin guardar.
SCRIPT_URL = open(W + 'tools/rueda_script_url.txt').read().strip() if __import__('os').path.exists(W + 'tools/rueda_script_url.txt') else ''

DIMS = [("vision", "Visión"), ("mentalidad", "Mentalidad"), ("paz", "Paz"), ("accion", "Acción"), ("disfrute", "Disfrute")]
DIM_TXT = {"vision": "Qué tan claro tienes lo que quieres", "mentalidad": "Qué tanto crees que es posible y que lo mereces",
           "paz": "Qué tan tranquilo te sientes por dentro", "accion": "Qué tanto te estás moviendo hacia lo que quieres",
           "disfrute": "Qué tanto eliges disfrutar lo que vives"}

AREAS = [
 {"key": "abundancia", "name": "Abundancia", "short": "Abundancia",
  "items": ["Tengo claro cuánto dinero quiero tener y para qué lo quiero.",
            "Creo que merezco ganar bien haciendo lo que amo.",
            "Pensar en mi dinero me da tranquilidad, no angustia.",
            "En el último mes tomé acciones concretas para mejorar mis finanzas.",
            "Disfruto lo que tengo hoy, sin sentir que nunca es suficiente."],
  "habits": ["Revisa tus números 10 minutos cada domingo: cuánto entró, cuánto salió y una decisión para la semana.", "Apenas te llegue dinero, aparta un porcentaje fijo para ti, aunque sea pequeño."]},
 {"key": "ocio", "name": "Ocio y hobbies", "short": "Ocio",
  "items": ["Sé qué actividades me llenan y me recargan.",
            "Siento que tengo derecho a descansar y a divertirme, aunque tenga cosas pendientes.",
            "Cuando me doy tiempo para mí, lo vivo sin culpa y sin ansiedad.",
            "En el último mes le di espacio real a algo que me gusta hacer.",
            "Cuando hago algo solo por gusto, estoy presente y lo disfruto."],
  "habits": ["Agenda un bloque fijo a la semana solo para algo que te guste y protégelo como una cita.", "Haz una lista de 5 cosas que te daban alegría y recupera una esta semana."]},
 {"key": "relaciones", "name": "Relaciones", "short": "Relaciones",
  "items": ["Tengo claro qué relaciones quiero construir y con quién.",
            "Creo que merezco relaciones que me nutran y sean recíprocas.",
            "Mis relaciones me dan más paz que preocupación.",
            "En el último mes dediqué tiempo de calidad a las personas que quiero.",
            "Disfruto de verdad el tiempo con las personas importantes para mí."],
  "habits": ["Cada semana llama a alguien que quieras: elige un día fijo y hazlo recurrente.", "Agenda un plan presencial a la semana y vívelo sin celular."]},
 {"key": "profesion", "name": "Profesión", "short": "Profesión",
  "items": ["Sé qué quiero construir en mi trabajo y para qué.",
            "Confío en que soy capaz de lograr lo que quiero en mi profesión.",
            "Puedo trabajar sin vivir con estrés constante.",
            "En el último mes avancé con acciones concretas hacia mis metas profesionales.",
            "Disfruto lo que hago la mayor parte del tiempo."],
  "habits": ["Cada mañana define la tarea que de verdad mueve la aguja y hazla antes que nada.", "Bloquea 90 minutos sin distracciones para trabajo profundo, 3 veces por semana."]},
 {"key": "crecimiento", "name": "Crecimiento personal", "short": "Crecimiento",
  "items": ["Tengo claro en qué quiero crecer como persona.",
            "Creo que tengo el poder de cambiar lo que no me gusta de mí.",
            "Me trato con compasión mientras crezco, sin exigirme de más.",
            "En el último mes puse en práctica algo nuevo que aprendí.",
            "Disfruto el proceso de crecer, no solo el resultado."],
  "habits": ["Dedica 10 minutos al día a aprender algo que quieras mejorar y aplica una sola idea.", "Cada noche escribe una línea: qué aprendí hoy."]},
 {"key": "fisico", "name": "Físico y salud", "short": "Salud",
  "items": ["Tengo claro qué necesitan mi cuerpo, mi mente y mi alma para estar bien.",
            "Creo que puedo tener la energía y la salud que quiero.",
            "Me siento tranquilo con mi cuerpo y mi salud.",
            "En el último mes fui consistente en cuidar de mí como se debe.",
            "Cuidar de mi cuerpo, mi mente y mi alma se siente divertido; no lo vivo desde la obligación."],
  "habits": ["Mueve tu cuerpo 20 minutos, 3 veces por semana. Empieza pequeño y sé constante.", "Fija una hora para dormir y respétala al menos 5 noches."]},
 {"key": "espiritualidad", "name": "Espiritualidad", "short": "Espiritualidad",
  "items": ["Tengo claro qué le da sentido a mi vida.",
            "Confío en que la vida o Dios me sostiene aun cuando las cosas no salen como quiero.",
            "La mayor parte del tiempo me siento en paz profunda por dentro.",
            "En el último mes dediqué tiempo a algo que me conecta conmigo (meditar, orar, escribir, estar en la naturaleza…).",
            "Disfruto estar vivo, sobre todo en los días normales."],
  "habits": ["Dedica 5 minutos al despertar a meditar, orar o escribir, antes de tocar el celular.", "Sal a la naturaleza una vez por semana, sin pantallas."]},
]
QS = [[a["key"], d[0], t] for a in AREAS for d, t in zip(DIMS, a["items"])]

CSS_R = '''
/* ===== rueda v2 ===== */
.mm .rnotes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:640px;margin:0 auto 34px;text-align:left}
.mm .rnotes p{margin:0;font-size:14px;line-height:1.6;color:var(--soft);border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.mm .rnotes b{color:var(--fg);font-weight:600}
.mm .rgate{display:flex;flex-direction:column;gap:10px;max-width:440px;margin:0 auto}
.mm .rgate input[type=text],.mm .rgate input[type=email]{padding:15px 20px;border-radius:999px;border:1px solid var(--line);background:rgba(13,27,31,.35);color:var(--fg);font:inherit;font-size:16px;outline:none;transition:border-color .3s ease}
.mm .rgate input::placeholder{color:var(--soft)}
.mm .rgate input:focus{border-color:var(--yellow)}
.mm .rgate input.bad{border-color:#D47E45}
.mm .rok{display:flex;gap:12px;align-items:flex-start;text-align:left;font-size:13px;line-height:1.55;color:var(--soft);margin:6px 4px 8px;cursor:pointer}
.mm .rok input{flex:none;width:18px;height:18px;margin:2px 0 0;accent-color:#EDAA56}
.mm .rok.bad{color:#E0905A}
.mm .rgate .cbtn{border:0;cursor:pointer;font:inherit;align-self:center;margin-top:6px}
.mm .qhint{text-align:center;font-size:13px;color:var(--soft);margin:-22px 0 30px}
.mm .scale{display:grid;grid-template-columns:repeat(11,minmax(0,1fr));gap:7px;max-width:640px;margin:0 auto}
.mm .sv{aspect-ratio:1;min-height:40px;border-radius:12px;border:1px solid var(--line);background:rgba(13,27,31,.22);color:var(--fg);font-family:var(--serif);font-size:17px;cursor:pointer;opacity:0;transform:translateY(10px);transition:opacity .5s cubic-bezier(.16,1,.3,1),transform .5s cubic-bezier(.16,1,.3,1),background .3s ease,border-color .3s ease,color .3s ease}
.mm .sv.in{opacity:1;transform:none}
@media (hover:hover){.mm .sv:hover{border-color:rgba(237,170,86,.7);background:rgba(237,170,86,.1)}}
.mm .sv.pick{background:var(--yellow);border-color:var(--yellow);color:var(--ink)}
.mm .sv.was{border-color:rgba(237,170,86,.55)}
.mm .sv:focus-visible{outline:2px solid var(--yellow);outline-offset:3px}
.mm .slab{display:flex;justify-content:space-between;max-width:640px;margin:12px auto 0;font-size:13px;color:var(--soft)}
@media (max-width:560px){.mm .scale{grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}.mm .sv{aspect-ratio:auto;height:48px}.mm .slab{display:none}.mm .scale::after{content:"0 = nada de acuerdo · 10 = totalmente de acuerdo";grid-column:1/-1;text-align:center;font-size:12px;color:var(--soft);margin-top:6px}}
/* resultado */
.mm .rdate{font-size:14px;color:var(--soft);margin:0 0 8px}
.mm .rtot{font-family:var(--serif);font-size:clamp(1.2rem,2vw,1.5rem);margin:6px 0 30px}
.mm .rtot b{font-weight:400;color:var(--yellow)}
.mm .dl{display:inline-block;font-family:var(--sans);font-size:13px;padding:2px 9px;border-radius:999px;margin-left:8px;vertical-align:middle;white-space:nowrap}
.mm .dl.up{color:#0d1b1f;background:var(--yellow)}
.mm .dl.dn{color:#F2E7D8;background:rgba(212,126,69,.55)}
.mm .dl.eq{color:var(--soft);border:1px solid var(--line)}
.mm .rlegend{display:flex;justify-content:center;gap:22px;font-size:13px;color:var(--soft);margin:0 0 26px}
.mm .rlegend i{display:inline-block;width:22px;height:0;border-top:2.5px solid #EDAA56;vertical-align:middle;margin-right:8px}
.mm .rlegend i.prev{border-top:2px dashed rgba(242,231,216,.6)}
.mm .alist{max-width:620px;margin:0 auto;text-align:left}
.mm .arow{display:grid;grid-template-columns:1fr auto;align-items:center;gap:6px 14px;padding:14px 0;border-top:1px solid var(--line)}
.mm .arow:last-child{border-bottom:1px solid var(--line)}
.mm .arow .an{font-family:var(--serif);font-size:19px}
.mm .arow .as{font-family:var(--serif);font-size:19px;color:var(--yellow);text-align:right}
.mm .bar{grid-column:1/-1;position:relative;height:4px;border-radius:4px;background:var(--line);overflow:visible}
.mm .bar i{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:4px;background:var(--yellow);transition:width 1.4s cubic-bezier(.16,1,.3,1)}
.mm .bar u{position:absolute;top:-4px;width:2px;height:12px;background:rgba(242,231,216,.7);border-radius:2px}
.mm .imap{max-width:620px;margin:0 auto;text-align:left}
.mm .irow{padding:16px 0;border-top:1px solid var(--line)}
.mm .irow:last-child{border-bottom:1px solid var(--line)}
.mm .irow .ih{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.mm .irow .in2{font-family:var(--serif);font-size:20px}
.mm .irow .is{font-family:var(--serif);font-size:20px;color:var(--yellow)}
.mm .irow p{margin:4px 0 10px;font-size:14px;color:var(--soft)}
.mm .hist{list-style:none;padding:0;margin:0 auto;max-width:520px;text-align:left}
.mm .hist li{display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid var(--line);font-size:15px}
.mm .hist li:last-child{border-bottom:1px solid var(--line)}
.mm .hist li b{font-family:var(--serif);font-weight:400;color:var(--yellow)}
.mm .rsave{font-size:13px;color:var(--soft);margin:18px 0 0}
'''

RUEDA_HTML = '''  <main class="amar tmain">
    <section class="tz" id="tz" aria-live="polite">
      <div class="tzin">
        <div class="tintro" id="rIntro">
          <div class="eye heye" data-eye></div>
          <p class="tkick">Rueda de la vida · 6 minutos</p>
          <h1 class="ophr">¿Cómo está girando <em>tu vida</em>?</h1>
          <p class="tlead rv">35 afirmaciones sobre las 7 áreas de tu vida. Responde de 0 a 10 qué tan de acuerdo estás, pensando en <b>el último mes</b>. Si ya la habías hecho antes, al final verás cuánto has cambiado.</p>
          <form class="rgate rv" id="rGate" novalidate>
            <input type="text" id="rName" autocomplete="name" placeholder="Tu nombre" aria-label="Tu nombre">
            <input type="email" id="rEmail" autocomplete="email" placeholder="Tu correo (el mismo cada vez)" aria-label="Tu correo">
            <label class="rok" id="rOkL"><input type="checkbox" id="rOk"><span>Autorizo a Manuel Marín a guardar mis respuestas para acompañar mi proceso, según la Ley 1581 de 2012 de protección de datos personales.</span></label>
            <p class="gerr" id="rErr" role="alert" hidden></p>
            <button class="cbtn" type="submit">Empezar <span aria-hidden="true">→</span></button>
          </form>
          <p class="tmeta rv">Responde con honestidad. Es solo para ti y para tu proceso.</p>
        </div>

        <div class="qwrap" id="rQuiz" hidden>
          <div class="qtop"><div class="qbar"><i id="rFill"></i></div><span class="qcount" id="rCount"></span></div>
          <p class="qarea" id="rArea"></p>
          <h2 class="qh" id="rQ"></h2>
          <p class="qhint">En el último mes, ¿qué tan de acuerdo estás?</p>
          <div class="scale" id="rScale" role="group" aria-label="Elige de 0 a 10"></div>
          <div class="slab"><span>0 · Nada de acuerdo</span><span>Totalmente de acuerdo · 10</span></div>
          <button class="qback" id="rBack" type="button">← Atrás</button>
        </div>

        <div class="tres" id="rRes" hidden>
          <div id="rPdf">
            <div class="eye heye" data-eye></div>
            <p class="tkick">Tu rueda hoy</p>
            <p class="rdate" id="rDate"></p>
            <h2 class="rname" style="font-size:clamp(2.2rem,5vw,3.6rem)" id="rHi"></h2>
            <p class="rtot" id="rTot"></p>
            <div class="radar" id="rRadar"></div>
            <div class="rlegend" id="rLeg" hidden><span><i></i>Hoy</span><span><i class="prev"></i><span id="rLegP">La vez anterior</span></span></div>
            <div class="alist rv2" id="rAreas"></div>

            <div class="tsec">
              <h2 class="rv2">Tu mapa <em>interior</em></h2>
              <p class="tsub rv2">Cómo estás por dentro, sumando las 7 áreas. Aquí se notan primero los cambios de mentalidad y de paz, aunque afuera todavía no se vean.</p>
              <div class="imap rv2" id="rInner"></div>
            </div>

            <div class="tsec" id="rHistS" hidden>
              <h2 class="rv2">Tu <em>camino</em></h2>
              <p class="tsub rv2" id="rHistT"></p>
              <ul class="hist rv2" id="rHist"></ul>
            </div>

            <div class="tsec">
              <h2 class="rv2">¿Qué puedes hacer <em>este mes</em>?</h2>
              <p class="tsub rv2">Un hábito pequeño para cada una de las 3 áreas que más piden tu atención. Elige uno y ponle una alarma recurrente, así no dependes de acordarte.</p>
              <div id="rHab"></div>
            </div>
          </div>
          <div class="ttools"><button class="tghost" id="rPdfBtn" type="button">Descargar mi rueda en PDF</button><button class="tplain" id="rAgain" type="button">Volver a empezar</button><p class="rsave" id="rSave"></p></div>
        </div>
      </div>
    </section>
  </main>
'''

RUEDA_JS = r'''
  /* ---- Rueda de la vida v2 ---- */
  (function(){ if(!root.querySelector('#rGate')) return;
    var $=T.$, URL_=''' + json.dumps(SCRIPT_URL) + r''';
    var AREAS=''' + json.dumps(AREAS, ensure_ascii=False) + r''', QS=''' + json.dumps(QS, ensure_ascii=False) + r''';
    var DIMS=''' + json.dumps(DIMS, ensure_ascii=False) + r''', DTX=''' + json.dumps(DIM_TXT, ensure_ascii=False) + r''';
    var i=0, ans=[], email='', name='', hist=null, histP=null, local=[];
    function A(k){ for(var j=0;j<AREAS.length;j++) if(AREAS[j].key===k) return AREAS[j]; }
    function f1(v){ return (Math.round(v*10)/10).toFixed(1).replace('.',','); }
    function esc(s){ return String(s).replace(/[&<>"']/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
    function fdate(iso){ try{ return new Date(iso).toLocaleDateString('es-CO',{day:'numeric',month:'long',year:'numeric'}); }catch(e){ return ''; } }
    function delta(now,prev){ if(prev==null||isNaN(prev)) return ''; var d=Math.round((now-prev)*10)/10;
      if(Math.abs(d)<0.05) return '<span class="dl eq">= igual</span>'; return '<span class="dl '+(d>0?'up':'dn')+'">'+(d>0?'▲ +':'▼ ')+f1(d)+'</span>'; }
    function loadHist(){ if(!URL_) return Promise.resolve([]);
      return new Promise(function(res){ var done=false, t=setTimeout(function(){ if(!done){ done=true; res([]); } },9000);
        fetch(URL_+'?email='+encodeURIComponent(email)).then(function(r){ return r.json(); }).then(function(j){ if(!done){ done=true; clearTimeout(t); res((j&&j.historial)||[]); } })
        .catch(function(){ if(!done){ done=true; clearTimeout(t); res([]); } }); }); }
    var okL=$('rOkL'), ok=$('rOk'), er=$('rErr'), nm=$('rName'), em=$('rEmail');
    [nm,em].forEach(function(x){ x.addEventListener('input',function(){ x.classList.remove('bad'); er.hidden=true; }); });
    ok.addEventListener('change',function(){ okL.classList.remove('bad'); er.hidden=true; });
    $('rGate').addEventListener('submit',function(e){ e.preventDefault();
      var n=nm.value.trim(), v=em.value.trim().toLowerCase();
      if(!n){ er.textContent='Escribe tu nombre para empezar.'; er.hidden=false; nm.classList.add('bad'); nm.focus(); return; }
      if(!T.valid(v)){ er.textContent='Escribe un correo válido. Usa siempre el mismo para ver tu evolución.'; er.hidden=false; em.classList.add('bad'); em.focus(); return; }
      if(!ok.checked){ er.textContent='Para guardar tu rueda necesito tu autorización.'; er.hidden=false; okL.classList.add('bad'); return; }
      name=n; email=v; histP=loadHist().then(function(h){ hist=h; return h; });
      $('rIntro').hidden=true; $('rQuiz').hidden=false; i=0; ans=[]; render(); T.top($('tz')); });
    $('rBack').onclick=function(){ if(i>0){ i--; render(); } };
    $('rAgain').onclick=function(){ histP=loadHist().then(function(h){ h=(h||[]).slice(); local.forEach(function(l){ var t=new Date(l.fecha).getTime(); if(!h.some(function(x){ return Math.abs(new Date(x.fecha).getTime()-t)<180000; })) h.push(l); }); return h; }); i=0; ans=[]; $('rRes').hidden=true; $('rQuiz').hidden=false; render(); T.top($('tz')); };
    root.addEventListener('keydown',function(e){ if($('rQuiz').hidden) return; if(/^[0-9]$/.test(e.key)){ var b=$('rScale').children[+e.key]; if(b) b.click(); } });
    function render(){ var Q=QS[i], w=$('rQuiz');
      $('rCount').textContent=('0'+(i+1)).slice(-2)+' / '+QS.length; $('rFill').style.width=(i/QS.length*100)+'%'; $('rBack').disabled=i===0;
      var newArea=!i||QS[i-1][0]!==Q[0]; w.classList.add('out');
      setTimeout(function(){ $('rArea').textContent=A(Q[0]).name; $('rQ').textContent=Q[2]; w.classList.remove('out');
        var box=$('rScale'); box.innerHTML='';
        for(var v=0; v<=10; v++){ (function(v){ var b=document.createElement('button'); b.type='button'; b.className='sv'+(ans[i]===v?' was':''); b.textContent=v; b.setAttribute('aria-label',v+' de 10');
          b.addEventListener('click',function(){ if(box.dataset.lock) return; box.dataset.lock=1; b.classList.add('pick');
            setTimeout(function(){ delete box.dataset.lock; ans[i]=v; i++; if(i<QS.length) render(); else result(); }, reduce?0:260); });
          box.appendChild(b); setTimeout(function(){ b.classList.add('in'); }, reduce?0:40+v*28); })(v); }
      }, reduce?0:(newArea?260:180)); }
    function compute(){ var ar={}, dm={}; AREAS.forEach(function(a){ ar[a.key]=[]; }); DIMS.forEach(function(d){ dm[d[0]]=[]; });
      QS.forEach(function(q,k){ ar[q[0]].push(ans[k]); dm[q[1]].push(ans[k]); });
      var avg=function(xs){ return xs.reduce(function(s,x){ return s+x; },0)/xs.length; }, A2={}, D2={};
      Object.keys(ar).forEach(function(k){ A2[k]=Math.round(avg(ar[k])*10)/10; }); Object.keys(dm).forEach(function(k){ D2[k]=Math.round(avg(dm[k])*10)/10; });
      return {areas:A2, dims:D2, total:Math.round(avg(ans)*10)/10}; }
    function radar(sc,prev){ var cx=260, cy=225, R=140, n=AREAS.length;
      function ang(k){ return (-90+k*360/n)*Math.PI/180; } function pt(k,r){ return [cx+r*Math.cos(ang(k)), cy+r*Math.sin(ang(k))]; }
      function poly(f){ return AREAS.map(function(a,k){ var p=pt(k,f(k)); return p[0].toFixed(1)+','+p[1].toFixed(1); }).join(' '); }
      var s='<svg viewBox="0 0 520 460" role="img" aria-label="Tu rueda de la vida">';
      [2,4,6,8,10].forEach(function(l){ s+='<polygon points="'+poly(function(){ return R*l/10; })+'" fill="none" stroke="rgba(242,231,216,'+(l===10?.28:.1)+')" stroke-width="1"/>'; });
      AREAS.forEach(function(a,k){ var p=pt(k,R); s+='<line x1="'+cx+'" y1="'+cy+'" x2="'+p[0].toFixed(1)+'" y2="'+p[1].toFixed(1)+'" stroke="rgba(242,231,216,.1)"/>'; });
      if(prev) s+='<polygon points="'+poly(function(k){ return R*(+prev[AREAS[k].key]||0)/10; })+'" fill="none" stroke="rgba(242,231,216,.6)" stroke-width="2" stroke-dasharray="6 5" stroke-linejoin="round"/>';
      s+='<g class="rpoly"><polygon points="'+poly(function(k){ return R*sc[AREAS[k].key]/10; })+'" fill="rgba(237,170,86,.22)" stroke="#EDAA56" stroke-width="2.5" stroke-linejoin="round"/>';
      AREAS.forEach(function(a,k){ var d=pt(k,R*sc[a.key]/10); s+='<circle cx="'+d[0].toFixed(1)+'" cy="'+d[1].toFixed(1)+'" r="4.5" fill="#EDAA56"/>'; }); s+='</g>';
      AREAS.forEach(function(a,k){ var lp=pt(k,R+22), c=Math.cos(ang(k)), an=c>.25?'start':(c<-.25?'end':'middle');
        s+='<g class="rlab" style="transition-delay:'+(1+k*.08)+'s"><text x="'+lp[0].toFixed(1)+'" y="'+(lp[1]-2).toFixed(1)+'" text-anchor="'+an+'" fill="#F2E7D8" font-family="Open Sans,sans-serif" font-size="13">'+a.short+'</text>';
        s+='<text x="'+lp[0].toFixed(1)+'" y="'+(lp[1]+15).toFixed(1)+'" text-anchor="'+an+'" fill="#EDAA56" font-family="Libre Baskerville,serif" font-size="13">'+f1(sc[a.key])+'</text></g>'; });
      $('rRadar').innerHTML=s+'</svg>'; $('rRadar').classList.remove('in');
      new IntersectionObserver(function(es,o){ if(es[0].isIntersecting){ setTimeout(function(){ $('rRadar').classList.add('in'); },reduce?0:150); o.disconnect(); } },{threshold:.3}).observe($('rRadar')); }
    function bars(scope){ var bs=[].slice.call(scope.querySelectorAll('.bar i'));
      var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.style.width=e.target.dataset.w; io.unobserve(e.target); } }); },{threshold:.2});
      bs.forEach(function(b){ io.observe(b); }); }
    function save(r){ var el=$('rSave'); if(!URL_){ el.textContent=''; return; }
      var row=QS.map(function(q,k){ return ans[k]; });
      fetch(URL_,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({nombre:name,email:email,autoriza:true,total:r.total,areas:r.areas,dims:r.dims,respuestas:row})})
        .then(function(){ el.textContent='Tu rueda quedó guardada. La próxima vez usa el mismo correo para ver tu evolución.'; })
        .catch(function(){ el.textContent='No pudimos guardar tu rueda. Descárgala en PDF para no perderla.'; }); }
    function result(){ $('rFill').style.width='100%'; var r=compute();
      local.push({fecha:new Date().toISOString(),total:r.total,areas:r.areas,dims:r.dims}); $('rQuiz').hidden=true; $('rRes').hidden=false; $('rLeg').hidden=true; $('rHistS').hidden=true; $('rHi').innerHTML=esc(name.split(' ')[0])+', así está tu vida <em style="color:var(--yellow)">hoy</em>';
      $('rDate').textContent=fdate(new Date().toISOString());
      $('rTot').innerHTML='Tu promedio: <b>'+f1(r.total)+'</b> / 10';
      radar(r.areas,null); T.top($('tz'));
      (histP||Promise.resolve([])).then(function(h){ h=(h||[]).slice().sort(function(a,b){ return new Date(a.fecha)-new Date(b.fecha); });
        var last=h.length?h[h.length-1]:null, first=h.length?h[0]:null;
        if(last){ radar(r.areas,last.areas); $('rLeg').hidden=false; $('rLegP').textContent='La vez anterior ('+fdate(last.fecha)+')';
          $('rTot').innerHTML='Tu promedio: <b>'+f1(r.total)+'</b> / 10 '+delta(r.total,+last.total); }
        var sorted=AREAS.slice().sort(function(a,b){ return r.areas[a.key]-r.areas[b.key]; });
        $('rAreas').innerHTML=AREAS.map(function(a){ var v=r.areas[a.key], p=last?+last.areas[a.key]:null;
          return '<div class="arow"><span class="an">'+a.name+'</span><span class="as">'+f1(v)+(last?delta(v,p):'')+'</span><div class="bar"><i data-w="'+(v*10)+'%"></i>'+(last?'<u style="left:calc('+(p*10)+'% - 1px)"></u>':'')+'</div></div>'; }).join('');
        $('rInner').innerHTML=DIMS.map(function(d){ var v=r.dims[d[0]], p=last?+last.dims[d[0]]:null;
          return '<div class="irow"><div class="ih"><span class="in2">'+d[1]+'</span><span class="is">'+f1(v)+(last?delta(v,p):'')+'</span></div><p>'+DTX[d[0]]+'</p><div class="bar"><i data-w="'+(v*10)+'%"></i>'+(last?'<u style="left:calc('+(p*10)+'% - 1px)"></u>':'')+'</div></div>'; }).join('');
        if(h.length){ $('rHistS').hidden=false;
          $('rHistT').innerHTML='Esta es tu rueda número '+(h.length+1)+'. Desde la primera ('+fdate(first.fecha)+'), tu promedio '+(r.total>=+first.total?'subió ':'cambió ')+delta(r.total,+first.total)+'.';
          $('rHist').innerHTML=h.map(function(x){ return '<li><span>'+fdate(x.fecha)+'</span><b>'+f1(+x.total)+'</b></li>'; }).join('')+'<li><span>Hoy</span><b>'+f1(r.total)+'</b></li>'; }
        $('rHab').innerHTML=sorted.slice(0,3).map(function(a){ return '<div class="tcard rv2"><div class="ch"><h3>'+a.name+'</h3><span class="sc">'+f1(r.areas[a.key])+'</span></div><ul class="hab"><li>'+a.habits[0]+'</li></ul></div>'; }).join('');
        T.reveal($('rRes')); bars($('rRes')); save(r); });
    }
    $('rPdfBtn').onclick=function(){ T.pdf($('rPdf'),'mi-rueda-de-la-vida.pdf',this,'.qback'); };
  })();
'''

ns['CSS_T'] = ns['CSS_T'] + CSS_R
# build() usa CSS_T del namespace del módulo exec'd; lo reasignamos en sus globals
build.__globals__['CSS_T'] = ns['CSS_T']
build(RUEDA_HTML, RUEDA_JS, 'Rueda de la vida · Manuel Marín', 'test-rueda.html')
