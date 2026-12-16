#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Edita el texto de una opción de respuesta, localizada por guía, pregunta y letra.

Por qué existe: cuando en una pregunta los absolutos («siempre», «nunca», «en
ningún caso») aparecen solo en los distractores, el aspirante acierta sin saber
la materia: le basta descartar la opción que suena tajante. La corrección NO es
quitarle el absoluto a los distractores —eso deja la correcta como la única sin
absoluto, que es la misma pista al revés—, sino que la opción correcta use el
lenguaje categórico que la propia norma emplea, cuando de verdad lo emplea.

Este parchador reemplaza un fragmento dentro de UNA opción concreta, no en todo
el archivo: así un cambio no se propaga a pasajes parecidos de otras preguntas.

Entrada: un JSON con una lista de objetos
    {"archivo": "...", "pregunta": 7, "opcion": "C",
     "buscar": "fragmento actual", "poner": "fragmento nuevo"}
«opcion» puede omitirse: entonces se edita la opción marcada como correcta.

Uso:
    python3 scripts/parchar-opcion.py trabajo/parches.json
"""
import json, os, re, sys

ESPEJO = 'plataforma/public/seed-guias/'


def bloques(h):
    """Devuelve (inicio, fin, correcta) de cada div.pregunta, en orden."""
    out = []
    for m in re.finditer(r'<div class="pregunta" data-correcta?="(\d)">', h):
        ini = m.end()
        fin = h.find('<div class="feedback', ini)
        if fin < 0:
            fin = h.find('</div>', ini)
        out.append((ini, fin, int(m.group(1))))
    return out


def parchar_json(ruta, h, lista):
    """Para las guías que llevan las preguntas en «const preguntas=[…]».

    Se decodifica el arreglo, se cambia la opción y se vuelve a escribir un
    objeto por línea, como estaba, para que el diff siga siendo legible.
    """
    m0 = re.search(r'const preguntas\s*=\s*(\[)', h)
    if not m0:
        return None, 0, len(lista)
    # El arreglo es JavaScript y puede llevar una coma final, que JSON rechaza.
    # Se delimita contando corchetes y se quita esa coma antes de decodificar.
    ini = m0.start(1)
    prof = 0
    cad = esc = False
    for k in range(ini, len(h)):
        c = h[k]
        if esc:
            esc = False
        elif c == '\\':
            esc = True
        elif c == '"':
            cad = not cad
        elif not cad:
            if c == '[':
                prof += 1
            elif c == ']':
                prof -= 1
                if prof == 0:
                    fin = k + 1
                    break
    else:
        return None, 0, len(lista)
    arr = json.loads(re.sub(r',(\s*[\]}])', r'\1', h[ini:fin]))
    hechos = fallos = 0
    for p in lista:
        n = p['pregunta']
        if not 1 <= n <= len(arr):
            print(f'  SIN P{n}  {os.path.basename(ruta)} (tiene {len(arr)})')
            fallos += 1
            continue
        q = arr[n - 1]
        if p.get('caso'):
            q['ctx'] = q.get('ctx', '').rstrip() + ' ' + p['caso']
            hechos += 1
            continue
        j = 'ABCD'.index(p['opcion']) if p.get('opcion') else q.get('correcta', -1)
        ops = q.get('ops') or []
        if not 0 <= j < len(ops) or p['buscar'] not in ops[j]:
            print(f'  NO CALZA P{n}{"ABCD"[j] if 0 <= j < 4 else "?"} '
                  f'{os.path.basename(ruta)}: «{p["buscar"][:50]}»')
            fallos += 1
            continue
        ops[j] = ops[j].replace(p['buscar'], p['poner'], 1)
        hechos += 1
    cuerpo = ',\n'.join('  ' + json.dumps(q, ensure_ascii=False) for q in arr)
    return h[:m0.start(1)] + '[\n' + cuerpo + '\n]' + h[fin:], hechos, fallos


def main():
    if len(sys.argv) < 2:
        raise SystemExit('ERROR: falta el archivo de parches.')
    parches = json.load(open(sys.argv[1], encoding='utf-8'))
    if not parches:
        raise SystemExit('ERROR: el archivo de parches está vacío.')

    porarch = {}
    for p in parches:
        porarch.setdefault(p['archivo'], []).append(p)

    hechos = fallos = 0
    for arch, lista in porarch.items():
        ruta = arch if os.path.exists(arch) else ('guias/' + arch)
        if not os.path.exists(ruta):
            ruta = 'simulacro/' + arch
        if not os.path.exists(ruta):
            print(f'  FALTA  {arch}')
            fallos += len(lista)
            continue
        h = open(ruta, encoding='utf-8').read()
        if not bloques(h):                      # formato «const preguntas=[…]»
            nh, hh, ff = parchar_json(ruta, h, lista)
            hechos += hh
            fallos += ff
            if nh is not None:
                open(ruta, 'w', encoding='utf-8').write(nh)
                if os.path.isdir(ESPEJO):
                    open(ESPEJO + os.path.basename(ruta), 'w', encoding='utf-8').write(nh)
            else:
                print(f'  FORMATO DESCONOCIDO  {arch}')
            continue
        # De atrás hacia delante, para que los índices no se corran.
        for p in sorted(lista, key=lambda x: -x['pregunta']):
            B = bloques(h)
            n = p['pregunta']
            if not 1 <= n <= len(B):
                print(f'  SIN P{n}  {arch} (tiene {len(B)})')
                fallos += 1
                continue
            ini, fin, corr = B[n - 1]
            cuerpo = h[ini:fin]
            if p.get('caso'):
                # El caso es el primer párrafo; la pregunta, el último.
                ps = list(re.finditer(r'<p class="q-texto">(.*?)</p>', cuerpo, re.S))
                if len(ps) < 2:
                    print(f'  P{n} de {arch} no tiene caso y pregunta separados')
                    fallos += 1
                    continue
                corte = ini + ps[0].end(1)
                h = h[:corte] + ' ' + p['caso'] + h[corte:]
                hechos += 1
                continue
            letra = p.get('opcion') or 'ABCD'[corr]
            m = re.search(r'(<span class="letra">' + letra + r'</span><span>)(.*?)(</span>)',
                          cuerpo, re.S)
            if not m:
                print(f'  SIN OPCIÓN {letra} en P{n} de {arch}')
                fallos += 1
                continue
            texto = m.group(2)
            if p['buscar'] not in texto:
                print(f'  NO CALZA P{n}{letra} {arch}: «{p["buscar"][:50]}»')
                fallos += 1
                continue
            nuevo = texto.replace(p['buscar'], p['poner'], 1)
            h = h[:ini] + cuerpo[:m.start(2)] + nuevo + cuerpo[m.end(2):] + h[fin:]
            hechos += 1
        open(ruta, 'w', encoding='utf-8').write(h)
        esp = ESPEJO + os.path.basename(ruta)
        if os.path.isdir(ESPEJO):
            open(esp, 'w', encoding='utf-8').write(h)

    print(f'\nparches aplicados: {hechos} · fallidos: {fallos}')
    if fallos:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
