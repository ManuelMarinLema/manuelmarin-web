import re
p='home.html'; s=open(p).read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:90],s.count(old)); s=s.replace(old,new)
# 1 · frase que se ilumina = mensaje central; sin subtítulo
rep('<h2>Nadie debería dejar que el miedo<br class="d"> decida <em>la vida que vive</em>.</h2>',
    '<h2>Te ayudo a crear una marca conectada contigo<br class="d"> y a entrenar <em>la confianza para sostenerla</em>.</h2>')
rep('''        <div class="go after">
          <p class="sub">Te ayudo a crear una marca conectada contigo y a entrenar la confianza para sostenerla.</p>
        </div>
''','')
rep("vgo.classList.toggle('show',lit>=vw.length)","if(vgo)vgo.classList.toggle('show',lit>=vw.length)")
# 2 · "Nadie debería…" debajo de Tal vez te pasa
rep('''      </ul>
    </section>

    <section class="why" data-why''','''      </ul>
      <p class="tpend">Nadie debería dejar que el miedo decida <em>la vida que vive</em>.</p>
    </section>

    <section class="why" data-why''')
# 3 · historia en toggle
m=re.search(r'(<p class="wsub">.*?</p>)\s*(<a class="go wgo"[^>]*>.*?</a>)',s,re.S)
rep(m.group(0),'''<button class="wtog" type="button" aria-expanded="false" aria-controls="wmore">Lee mi historia<span class="wchev" aria-hidden="true"></span></button>
          <div class="wmore" id="wmore"><div>
          %s
          %s
          </div></div>'''%(m.group(1),m.group(2)))
CSS='''
.mm .tpend{font-family:var(--serif);font-size:clamp(1.25rem,1.9vw,1.6rem);line-height:1.4;margin:56px auto 0;max-width:620px;text-wrap:balance;opacity:0;transform:translateY(14px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}
.mm .tpend em{color:var(--yellow)}
.mm .tpend.in{opacity:1;transform:none}
/* historia plegable */
.mm .wtog{display:inline-flex;align-items:center;gap:12px;background:none;border:0;padding:4px 0;color:var(--fg);font:inherit;font-size:15px;opacity:0;transition:opacity .8s ease}
.mm .why.done .wtog{opacity:1}
.mm .wchev{position:relative;width:30px;height:30px;border:1px solid var(--accent);border-radius:50%;transition:transform .5s cubic-bezier(.16,1,.3,1),background .3s}
.mm .wchev::before{content:"";position:absolute;left:50%;top:45%;width:7px;height:7px;border-right:1.5px solid var(--accent);border-bottom:1.5px solid var(--accent);transform:translate(-50%,-50%) rotate(45deg)}
.mm .wtog:hover .wchev{background:rgba(237,170,86,.12)}
.mm .wtog[aria-expanded="true"] .wchev{transform:rotate(180deg)}
.mm .wmore{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s cubic-bezier(.16,1,.3,1)}
.mm .wmore>div{overflow:hidden;min-height:0}
.mm .wmore .wsub{margin-top:22px}
.mm .why.open .wmore{grid-template-rows:1fr}
@media (prefers-reduced-motion:reduce){.mm .tpend{opacity:1;transform:none;transition:none}.mm .wtog{opacity:1}.mm .wmore{transition:none}}
'''
rep('\n/* ojo quemado',CSS+'\n/* ojo quemado')
JS='''
  /* ---- Historia plegable ---- */
  var wt=root.querySelector('.wtog');
  if(wt){var wy=root.querySelector('.why');wt.addEventListener('click',function(){var o=!wy.classList.contains('open');wy.classList.toggle('open',o);wt.setAttribute('aria-expanded',o)})}
'''
rep("var tpl=[].slice.call(root.querySelectorAll('.tpl'));","var tpl=[].slice.call(root.querySelectorAll('.tpl,.tpend'));")
rep("i%4*140","Math.min(i,4)*140")
rep('\n  /* ---- Bloque 4: servicios ---- */',JS+'\n  /* ---- Bloque 4: servicios ---- */')
# 4 · etiqueta
rep('<p class="frole">Mentor de transformación</p>','<p class="frole">Marca y espiritualidad</p>')
open(p,'w').write(s); print('ok')
