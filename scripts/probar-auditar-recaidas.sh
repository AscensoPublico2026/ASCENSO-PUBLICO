#!/usr/bin/env bash
# Comprueba que auditar-recaidas.py sí detecta cada error que dice vigilar.
# Un auditor que no puede fallar no sirve de nada: se le planta cada error, uno
# por uno, en una guía limpia y se exige que lo denuncie.
set -euo pipefail
cd "$(dirname "$0")/.."
F=guias/GEN-03-PGN-3PU15J-marco-institucional.html
PLAN=pgn-profesional-3pu15-104
BAK=$(mktemp); cp "$F" "$BAK"
restaurar() { cp "$BAK" "$F"; rm -f "$BAK"; }
trap restaurar EXIT

base=$(python3 scripts/auditar-recaidas.py $PLAN | tail -1 | grep -oE 'CRITICO [0-9]+ · ALTO [0-9]+')
fallos=0
probar () {
  cp "$BAK" "$F"
  python3 - "$1" <<'PY'
import sys
F='guias/GEN-03-PGN-3PU15J-marco-institucional.html'
h=open(F,encoding='utf-8').read(); a='<p class="lead">'; i=h.find(a)
open(F,'w',encoding='utf-8').write(h[:i+len(a)]+sys.argv[1]+' '+h[i+len(a):])
PY
  n=$(python3 scripts/auditar-recaidas.py $PLAN | tail -1 | grep -oE 'CRITICO [0-9]+ · ALTO [0-9]+')
  if [ "$n" = "$base" ]; then printf '  NO LO VE  %s\n' "$2"; fallos=$((fallos+1))
  else printf '  detectado %s\n' "$2"; fi
}
probar 'La Defensoría del Pueblo actúa bajo la suprema dirección del Procurador General.' 'Defensoría bajo suprema dirección (A.L. 02/2015)'
probar 'La PGN conserva íntegramente la función disciplinaria con carácter jurisdiccional.' 'función disciplinaria jurisdiccional (C-030 de 2023)'
probar 'La Ley 734 quedó íntegramente derogada por la Ley 1952.' 'Ley 734 derogada del todo (art. 265)'
probar 'El poder preferente corresponde solo a ella.' 'poder preferente solo a la PGN (art. 3)'
probar 'El Decreto 1165 de 2019 es el régimen disciplinario vigente.' 'Decreto 1165 como régimen disciplinario'
probar 'La reserva se funda en el Estatuto Tributario, artículo 583.' 'reserva fundada en el Estatuto Tributario'
probar 'Las equivalencias están en el artículo 20 del Decreto Ley 262 de 2000.' 'equivalencias atribuidas al Decreto 262'
probar 'El apoyo técnico-científico está en el numeral 2 del artículo 10.' 'numeral 2 del art. 10 (es el 3)'
probar 'El numeral 5 regula las comisiones conjuntas.' 'numeral 5 para comisiones conjuntas (es el 6)'
probar 'La DNIE está vinculada al Despacho del Procurador.' 'DNIE vinculada (es adscrita)'
probar 'El expediente corresponde al código 202 de la entidad.' 'identificación de cargo de la DIAN'
probar 'Esta es la Convocatoria 106-2026 de la Procuraduría.' 'convocatoria ajena'
probar 'Consulta la guía 3PU15C del curso anterior.' 'código de guía de otro curso'
probar 'El proceso del empleo es exclusivamente disciplinario.' 'proceso reducido a disciplinario'
probar 'Las vacantes están todas en Bogotá.' 'vacantes todas en Bogotá'
probar 'La convocatoria ofrece 16 cargos en total.' 'total de cargos ajeno'
probar 'El puntaje se informa así: {{MSG_ALTO}}.' 'marcador de plantilla sin reemplazar'
probar 'Vas en el Día 5 de 21 del plan.' 'badge de 21 días'
probar 'Descarga el formato en dian.gov.co/formatos.' 'enlace a la DIAN'
echo
if [ "$fallos" -gt 0 ]; then echo "FALLÓ: $fallos reglas no detectan su propio error."; exit 1; fi
echo "Las 19 reglas detectan el error que vigilan."
