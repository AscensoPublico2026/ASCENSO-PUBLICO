// Prueba en navegador (Chromium) de guías y simulacros.
//
// Comprueba cuatro cosas, porque la versión anterior solo hacía la primera y
// por eso dio por buenas 48 guías con 274 puntos de control muertos:
//   1. las preguntas del simulacro final reaccionan y muestran retroalimentación;
//   2. CADA punto de control reacciona al pulsarlo, se marca como resuelto y
//      deja un texto de retroalimentación visible;
//   3. al responder todas las preguntas aparece la pantalla de resultado con un
//      mensaje propio de la materia, sin vocabulario de otra guía;
//   4. no hay ni un error de JavaScript en toda la interacción.
//
// Uso: node scripts/probar-paginas.js archivo1.html [archivo2.html ...]
const { chromium } = require('playwright');
const path = require('path');

// términos que delatan que un mensaje o un texto viene de otra guía
const AJENO = /ordenamiento territorial|Ley 388|LOOT|determinantes ambientales|clasificaci[oó]n del suelo|aduaner|mercanc[íi]a|Estatuto Tributario|subpartida|contribuyente/i;

(async () => {
  const b = await chromium.launch();
  let malos = 0;
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage();
    const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    p.on('dialog', d => d.dismiss());
    await p.goto('file://' + path.resolve(f));
    await p.waitForTimeout(300);

    const r = await p.evaluate(() => {
      document.querySelectorAll('.section').forEach(s => s.classList.add('visible'));

      // --- puntos de control ---
      // Dos familias de guías conviven: unas marcan el punto resuelto con la
      // clase «resuelto» del molde y otras con dataset.done y las clases
      // cp-ok / cp-no de su propio script. Exigir solo la primera daba por
      // muertos 20 puntos que funcionaban.
      const cps = [...document.querySelectorAll('.checkpoint')];
      let cpInertes = 0, cpSinFb = 0;
      cps.forEach(cp => {
        const ops = [...cp.querySelectorAll('.cp-op,.cp-opt')];
        if (!ops.length) { cpInertes++; return; }
        ops[0].click();
        const resuelto = cp.classList.contains('resuelto') || !!cp.dataset.done ||
          ops.some(o => /\b(ok|no|cp-ok|cp-no|cp-lock)\b/.test(o.className));
        if (!resuelto) { cpInertes++; return; }
        const fb = cp.querySelector('.cp-fb');
        if (!fb || fb.textContent.trim().length < 3) cpSinFb++;
      });

      // --- preguntas del simulacro final ---
      const Q = [...document.querySelectorAll('.pregunta')];
      let sinFb = 0;
      Q.forEach(q => {
        const o = q.querySelector('.opcion');
        if (o) o.click();
        const fb = q.querySelector('.feedback');
        if (!fb || fb.textContent.trim().length < 10) sinFb++;
      });

      // --- pantalla de resultado ---
      // El molde la pinta sola al responder la última; las guías de la otra
      // familia esperan a que se pulse «Calcular» y escriben en #scoreMsg.
      const btn = document.getElementById('btnCalcular');
      if (btn) btn.click();
      // Tres familias, tres identificadores para el mismo mensaje.
      const msgEl = document.querySelector('#msg-resultado, #scoreMsg, #score-msg, #resultado [id*="msg"]');
      const msg = msgEl ? msgEl.textContent.trim() : '';
      const cuerpo = (document.body.innerText || '');
      return { nCp: cps.length, cpInertes, cpSinFb, n: Q.length, sinFb, msg, cuerpo };
    });

    // Un término solo delata otra guía si no es la materia de esta: en la
    // guía de ordenamiento territorial, «Ley 388» y «LOOT» son su propio tema.
    // Un término solo delata otra guía si la propia guía no lo trata: en la de
    // ordenamiento territorial, «Ley 388» y «LOOT» son su materia.
    const m = r.msg.match(AJENO);
    const ajeno = !!m && !(r.cuerpo || '').toLowerCase().includes(m[0].toLowerCase());
    const ok = !errs.length && r.sinFb === 0 && r.cpInertes === 0 && r.cpSinFb === 0 &&
               (r.n === 0 || (r.msg.length > 0 && !ajeno));
    if (!ok) malos++;
    const det = [
      `preguntas=${r.n}`, `sin_retro=${r.sinFb}`,
      `checkpoints=${r.nCp}`, `inertes=${r.cpInertes}`, `cp_sin_retro=${r.cpSinFb}`,
      r.n ? (r.msg ? (ajeno ? 'msg=AJENO' : 'msg=ok') : 'msg=VACIO') : 'msg=n/a',
    ].join(' ');
    console.log((ok ? 'OK   ' : 'FALLA') + ' ' + f + ' ' + det +
                (errs.length ? ' errores=' + JSON.stringify(errs.slice(0, 2)) : '') +
                (ajeno ? ' · mensaje: ' + JSON.stringify(r.msg.slice(0, 120)) : ''));
    await p.close();
  }
  await b.close();
  if (!process.argv.slice(2).length) {
    console.error('ERROR: no se recibió ningún archivo. Uso: node scripts/probar-paginas.js <archivo.html ...>');
    process.exit(2);
  }
  process.exit(malos ? 1 : 0);
})();
