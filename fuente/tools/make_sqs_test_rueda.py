import re,base64,io
from PIL import Image
s=open('/home/claude/web-manu/test-rueda.html').read()
out=[];last=0
for m in re.finditer(r'data:image/([a-z]+);base64,([A-Za-z0-9+/=]+)',s):
    if m.group(1)=='png':
        out.append(s[last:m.end()]);last=m.end();continue
    c=s[max(0,m.start()-120):m.start()];im=Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGB')
    hero='aphoto' in c; gray=any(k in c for k in ['.kid{','.fam{','.grad{','.reiki{'])
    W=1280 if hero else 520
    if im.width>W: im=im.resize((W,int(W*im.height/im.width)),Image.LANCZOS)
    if gray: im=im.convert('L')
    b=io.BytesIO();im.save(b,'JPEG',quality=58 if hero else 62,optimize=True,progressive=True)
    out.append(s[last:m.start()]+'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode());last=m.end()
out.append(s[last:]);s=''.join(out)
s=s.replace('https://manuelmarin.co/','/').replace('href="https://manuelmarin.co"','href="/"')
head=s[s.index('<link rel="preconnect"'):s.index('</style>')+8]
body=s[s.index('<div class="mm">'):s.index('</body>')]
inj='''
/* Squarespace: el bloque ocupa todo el ancho y la página no muestra su header/footer */
.mm{position:relative;width:100vw;left:50%;margin-left:-50vw}
#header,.header,#footer-sections,.sqs-announcement-bar-dropzone{display:none!important}
#page,#sections,.page-section,.page-section .content-wrapper,.page-section .content,.fluid-engine,.fe-block,.sqs-block,.sqs-block-content,.code-block{overflow:visible!important;padding:0!important;max-width:none!important}
.page-section .section-background{background:transparent!important}
.mm h1,.mm h2,.mm h3,.mm h4{color:var(--fg)}
.mm a{color:inherit}'''
head=head.replace('html,body{margin:0;background:#1F3A40}','html,body{margin:0;background:#1F3A40}'+inj,1)
assert inj in head
o='<!-- Rueda de la vida · pegar completo en UN Code Block de Squarespace (página /test-rueda-de-la-vida) -->\n'+head+'\n'+body
open('/home/claude/web-manu/test-rueda-de-la-vida-squarespace.html','w').write(o);open('/mnt/user-data/outputs/test-rueda-de-la-vida-squarespace.html','w').write(o)
print(len(o),sorted(set(re.findall(r'href="(/[^"]*)"',o))))
