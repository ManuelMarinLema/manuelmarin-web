/**
 * Rueda de la vida — base de datos en Google Sheets
 * Guarda cada rueda (doPost) y devuelve el historial de un correo (doGet).
 * Instalación: Extensiones → Apps Script → pegar este código → Implementar → Nueva implementación →
 * Tipo: Aplicación web · Ejecutar como: Yo · Quién tiene acceso: Cualquier persona → copiar la URL que termina en /exec.
 */
const HOJA = 'Respuestas';
const AREAS = ['abundancia', 'ocio', 'relaciones', 'profesion', 'crecimiento', 'fisico', 'espiritualidad'];
const AREAS_N = ['Abundancia', 'Ocio y hobbies', 'Relaciones', 'Profesión', 'Crecimiento personal', 'Físico y salud', 'Espiritualidad'];
const DIMS = ['vision', 'mentalidad', 'paz', 'accion', 'disfrute'];
const DIMS_N = ['Visión', 'Mentalidad', 'Paz', 'Acción', 'Disfrute'];

function encabezado_() {
  const h = ['Fecha', 'Nombre', 'Correo', 'Autoriza datos', 'Promedio'];
  AREAS_N.forEach(a => h.push(a));
  DIMS_N.forEach(d => h.push('Interior · ' + d));
  AREAS_N.forEach(a => DIMS_N.forEach(d => h.push(a + ' · ' + d)));
  return h;
}

function hoja_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(HOJA);
  if (!sh) {
    sh = ss.insertSheet(HOJA);
    sh.appendRow(encabezado_());
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, sh.getLastColumn()).setFontWeight('bold');
  }
  return sh;
}

// Evita que un texto escrito por la persona se interprete como fórmula
function texto_(v) {
  const s = String(v == null ? '' : v).slice(0, 200);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function num_(v) {
  const n = Number(v);
  return isFinite(n) ? Math.max(0, Math.min(10, n)) : '';
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const d = JSON.parse(e.postData.contents);
    const correo = String(d.email || '').trim().toLowerCase();
    if (!correo || correo.indexOf('@') < 1) return salida_({ ok: false });
    const fila = [new Date(), texto_(d.nombre), correo, d.autoriza ? 'Sí' : 'No', num_(d.total)];
    AREAS.forEach(a => fila.push(num_((d.areas || {})[a])));
    DIMS.forEach(x => fila.push(num_((d.dims || {})[x])));
    const r = d.respuestas || [];
    for (let i = 0; i < AREAS.length * DIMS.length; i++) fila.push(num_(r[i]));
    hoja_().appendRow(fila);
    return salida_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

function doGet(e) {
  const correo = String((e.parameter || {}).email || '').trim().toLowerCase();
  if (!correo) return salida_({ ok: false, historial: [] });
  const datos = hoja_().getDataRange().getValues();
  const historial = [];
  for (let i = 1; i < datos.length; i++) {
    const f = datos[i];
    if (String(f[2]).trim().toLowerCase() !== correo) continue;
    const areas = {}, dims = {};
    AREAS.forEach((a, k) => areas[a] = f[5 + k]);
    DIMS.forEach((x, k) => dims[x] = f[5 + AREAS.length + k]);
    historial.push({ fecha: f[0] instanceof Date ? f[0].toISOString() : String(f[0]), total: f[4], areas: areas, dims: dims });
  }
  return salida_({ ok: true, historial: historial });
}

function salida_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
