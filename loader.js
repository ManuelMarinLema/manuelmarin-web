/* Manuel Marín · cargador de páginas para Squarespace
   En cada página de Squarespace va un Code Block con:
     <div data-mm="home"></div>
     <script src="https://manuelmarinlema.github.io/manuelmarin-web/loader.js"></script>
   El cargador trae sqs/<nombre>.html de este repositorio y lo pinta en ese div. */
(function () {
  var me = document.currentScript;
  var base = me ? me.src.replace(/loader\.js.*$/, '') : 'https://manuelmarinlema.github.io/manuelmarin-web/';
  var boxes = document.querySelectorAll('[data-mm]:not([data-mm-done])');
  [].forEach.call(boxes, function (box) {
    box.setAttribute('data-mm-done', '1');
    var page = box.getAttribute('data-mm');
    fetch(base + 'sqs/' + page + '.html', { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
      .then(function (html) {
        box.innerHTML = html;
        // innerHTML no ejecuta scripts: se recrean uno a uno, en orden y en su mismo lugar
        [].forEach.call(box.querySelectorAll('script'), function (old) {
          var s = document.createElement('script');
          [].forEach.call(old.attributes, function (a) { s.setAttribute(a.name, a.value); });
          s.text = old.text;
          old.parentNode.replaceChild(s, old);
        });
      })
      .catch(function () {
        box.innerHTML = '<p style="color:#F2E7D8;text-align:center;padding:30vh 24px;font-family:Georgia,serif;font-size:18px">No pudimos cargar esta página. Recarga en un momento.</p>';
      });
  });
})();
