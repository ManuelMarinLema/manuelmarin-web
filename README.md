# manuelmarin.co · web de Manuel Marín

Este repositorio guarda las páginas de manuelmarin.co. Squarespace las carga desde aquí, así que **para cambiar la web se cambia este repositorio**. En Squarespace no se vuelve a pegar código.

## Cómo funciona

Cada página de Squarespace tiene un Code Block con 3 líneas, y esas líneas no cambian nunca:

```html
<style>#header,.header,#footer-sections{display:none!important}html,body{background:#1F3A40}</style>
<div data-mm="home"></div>
<script src="https://manuelmarinlema.github.io/manuelmarin-web/loader.js"></script>
```

`loader.js` trae `sqs/<nombre>.html` y lo pinta dentro del `div`.

| Página en Squarespace | `data-mm` | Archivo |
|---|---|---|
| `/` (Inicio) | `home` | `sqs/home.html` |
| `/amar-adentro` | `amar-adentro` | `sqs/amar-adentro.html` |
| `/sesiones` | `sesiones` | `sqs/sesiones.html` |
| `/conferencias` | `conferencias` | `sqs/conferencias.html` |
| `/conoceme` | `conoceme` | `sqs/conoceme.html` |
| `/haz-que-pase` | `haz-que-pase` | `sqs/haz-que-pase.html` |
| `/tabla-de-decision` | `tabla-de-decision` | `sqs/tabla-de-decision.html` |
| `/test-miedo` | `test-miedo` | `sqs/test-miedo.html` |
| `/test-rueda-de-la-vida` | `test-rueda-de-la-vida` | `sqs/test-rueda-de-la-vida.html` |

Después de subir un cambio, GitHub Pages lo publica en 1 o 2 minutos.

## Carpetas

- `sqs/`: la versión de cada página para Squarespace. Es lo que se ve en la web.
- `fuente/`: las páginas completas (`*.html`) y los generadores (`fuente/tools/make_*.py`). Para regenerar, ejecuta los scripts desde `fuente/`:
  - `make_mentorias.py`, `make_conferencias.py`, `make_tests.py` y `make_rueda.py` crean las páginas.
  - `make_sqs_*.py` crean la versión para Squarespace.
  - `home.html` y `amar-adentro.html` se editan a mano. **No** se regeneran con `make_amar.py`.
- `loader.js`: el cargador.

## Más adelante: la web completa con el dominio

Este mismo repositorio puede servir manuelmarin.co directamente desde GitHub Pages, con su dominio propio. Las páginas completas de `fuente/` ya funcionan solas. Para mudarse hay que:

1. Organizarlas en carpetas (`/index.html`, `/sesiones/index.html`, …).
2. Configurar el dominio en Settings → Pages.
3. Apuntar el DNS a GitHub.
