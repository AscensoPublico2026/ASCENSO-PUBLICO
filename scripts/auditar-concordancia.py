#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detecta la concordancia de género que rompen los reemplazos de identidad.

Por qué existe: las guías se arman sustituyendo el vocabulario de la guía de
origen. Cuando el sustantivo de origen es femenino y el de destino masculino
—«la mercancía» → «el elemento», «la bodega» → «el almacén de evidencias», «la
aprehensión» → «el aseguramiento»—, el reemplazo cambia el sustantivo pero deja
atrás el artículo, el demostrativo y el adjetivo. El resultado son frases que
el estudiante ve en la primera lectura: «la almacén de evidencia», «el elemento
física», «el elemento esté bien guardada», «Una aseguramiento», «La elemento
pasa a la Nación». En una sola guía había 43.

La función castellano() del generador corrige los casos que ya conocíamos
(contracciones y denominaciones de empleo); esta auditoría busca los que no.

Se revisan tres patrones:
  1. artículo o demostrativo femenino + sustantivo masculino
  2. sustantivo masculino + adjetivo o participio femenino
  3. sustantivo masculino + cópula + adjetivo femenino

Tolera etiquetas en línea entre las palabras, porque muchas roturas quedan
ocultas tras un <strong> y un detector que parta por etiquetas no las ve.

Uso:
    python3 scripts/auditar-concordancia.py <plan-id> [...]
    python3 scripts/auditar-concordancia.py            # todos los planes
"""
import json, os, re, sys, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
BIB = 'biblioteca/biblioteca.json'

# Sustantivos masculinos que introducen los reemplazos de identidad.
MASC_SG = ['almac[eé]n', 'elemento', 'aseguramiento', 'custodio', 'inventario',
           'r[oó]tulo', 'precinto', 'bulto', 'expediente', 'informe', 'documento',
           'empleo', 'cargo', 'punto de atenci[oó]n']
MASC_PL = ['almacenes', 'elementos', 'aseguramientos', 'custodios', 'inventarios',
           'r[oó]tulos', 'precintos', 'bultos', 'expedientes', 'informes', 'documentos',
           'empleos', 'cargos', 'puntos de atenci[oó]n']
# Sustantivos femeninos que también introducen los reemplazos.
FEM_SG = ['evidencia', 'diligencia', 'constancia', 'actuaci[oó]n', 'dependencia']

ADJ_FEM = (r'f[ií]sica|guardada|averiada|homog[eé]nea|voluminosa|asegurada|descrita|'
           r'verificada|completa|id[oó]nea|rota|abierta|cerrada|sellada|precintada|'
           r'perecedera|peligrosa|afectada|alterada|da[ñn]ada|recaudada|practicada|'
           r'incorporada|remitida|firmada|suscrita|foliada|clasificada|custodiada|'
           r'entregada|retenida|contada|rotulada|registrada|anotada|observada|hallada|'
           r'encontrada|revisada|examinada|analizada|nueva|misma|previa|propia')
ADJ_MASC = (r'f[ií]sico|guardado|averiado|homog[eé]neo|voluminoso|asegurado|descrito|'
            r'verificado|completo|id[oó]neo|roto|abierto|sellado|alterado|da[ñn]ado|'
            r'firmado|suscrito|foliado|entregado|registrado|hallado|nuevo|mismo|previo|propio')
# La cópula lleva tilde a propósito: sin ella, «el inventario esta misma tarde»
# se lee como cópula + adjetivo y produce un falso positivo. Y se excluye «ni»,
# porque «no reemplaza el expediente ni está abierta» tiene otro sujeto.
COP = r'(?:es|son|está|están|estaba|estaban|quedó|quedaron|resultará|resulta|sea|sean|esté|estén|fue|fueron|será)'
T = r'(?:\s*(?:<[^>]+>)\s*|\s+)'      # separador tolerante a etiquetas en línea


def construir():
    reglas = []
    for n in MASC_SG:
        reglas.append(('artículo', re.compile(r'\b(una|la|esta|esa|aquella)' + T + r'(' + n + r')\b', re.I)))
        reglas.append(('adjetivo', re.compile(r'\b(?:el|un|del|al|este|ese)' + T + n + T + r'(' + ADJ_FEM + r')\b', re.I)))
        reglas.append(('cópula', re.compile(r'\b(?:el|un|este|ese)' + T + n + T + r'(?:(?!\bni\b)\w+' + T + r'){0,2}?' + COP + T + r'(?:muy' + T + r'|bien' + T + r')?(' + ADJ_FEM + r')\b', re.I)))
    for n in MASC_PL:
        reglas.append(('artículo', re.compile(r'\b(unas|las|estas|esas|aquellas)' + T + r'(' + n + r')\b', re.I)))
    for n in FEM_SG:
        reglas.append(('artículo', re.compile(r'\b(uno|un|el|este|ese|aquel)' + T + r'(' + n + r')\b', re.I)))
        reglas.append(('adjetivo', re.compile(r'\b(?:la|una|de la|a la|esta|esa)' + T + n + T + r'(' + ADJ_MASC + r')\b', re.I)))
    return reglas


REGLAS = construir()
# «el acta», «un acta», «el agua»: femeninos que llevan artículo masculino en
# singular por empezar con a tónica. No son errores.
EXCEPCION = re.compile(r'\b(?:el|un)\s+(?:acta|agua|área|aula|alma)\b', re.I)


def visible(html):
    s = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', html)
    s = s.replace('&nbsp;', ' ')
    return re.sub(r'[ \t]+', ' ', s)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bib = json.load(open(BIB, encoding='utf-8'))['guias']
    planes = args or sorted({g['plan'] for g in bib if g.get('plan')})
    hallazgos, leidas = [], 0
    for plan in planes:
        for g in [x for x in bib if x.get('plan') == plan and x.get('archivo')]:
            arch = g['archivo']
            if not os.path.exists(arch):
                continue
            leidas += 1
            nombre = os.path.basename(arch)
            t = visible(open(arch, encoding='utf-8').read())
            vistos = set()
            for tipo, rx in REGLAS:
                for m in rx.finditer(t):
                    frag = re.sub(r'<[^>]+>', ' ', m.group(0))
                    frag = re.sub(r'\s+', ' ', frag).strip()
                    if EXCEPCION.fullmatch(frag):
                        continue
                    clave = (m.start() // 40, frag.lower())
                    if clave in vistos:
                        continue
                    vistos.add(clave)
                    ctx = re.sub(r'<[^>]+>', ' ', t[max(0, m.start() - 90):m.end() + 90])
                    hallazgos.append((plan, nombre, tipo, frag, re.sub(r'\s+', ' ', ctx).strip()))
    if leidas == 0:
        raise SystemExit('ERROR: no se leyó ninguna guía. Una auditoría que no lee '
                         'no puede informar que todo está bien. Revise el plan-id.')
    print(f'Guías revisadas: {leidas} · concordancias rotas: {len(hallazgos)}')
    por = collections.Counter(h[1] for h in hallazgos)
    for nombre, n in por.most_common():
        print(f'\n  {n:3}  {nombre}')
        for h in [x for x in hallazgos if x[1] == nombre][:12]:
            print(f'        [{h[2]}] «{h[3]}» → …{h[4]}…')
    return 1 if hallazgos else 0


if __name__ == '__main__':
    sys.exit(main())
