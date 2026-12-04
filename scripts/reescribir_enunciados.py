#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lee y reescribe el ENUNCIADO de las preguntas de una guía, sin tocar el resto.

En los archivos de contenido cada pregunta es una tupla

    (correcta, caso, enunciado, [opA, opB, opC, opD], feedback_ok, feedback_no)

dentro de la lista «P». Este utilitario localiza el tercer elemento de cada
tupla con el árbol de sintaxis de Python —no con expresiones regulares— y lo
sustituye por sus posiciones exactas de línea y columna. Así no hay riesgo de
estropear las comillas, los acentos o los saltos de línea del archivo.

    python3 scripts/reescribir_enunciados.py --ver <archivo.py>
    python3 scripts/reescribir_enunciados.py --aplicar <archivo.py> <nuevos.py>

El archivo de reemplazos define NUEVOS = {1: 'enunciado…', 2: '…'} con el
número de la pregunta empezando en 1.
"""
import ast, io, sys, importlib.util


def nodos(ruta, con_ops=False):
    """[(n, nodo_caso, nodo_enunciado)] de las preguntas de la lista P.

    Con con_ops=True devuelve [(n, nodo_enunciado, [nodos_de_opcion])], para
    poder reescribir una opción concreta sin tocar las demás.
    """
    src = open(ruta, encoding='utf-8').read()
    arbol = ast.parse(src)
    lista = None
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Assign):
            for t in nodo.targets:
                if isinstance(t, ast.Name) and t.id == 'P' and isinstance(nodo.value, ast.List):
                    lista = nodo.value
    if lista is None:
        raise SystemExit(f'{ruta}: no se encontró la lista P')
    out = []
    for i, el in enumerate(lista.elts, 1):
        if not isinstance(el, ast.Tuple) or len(el.elts) < 3:
            raise SystemExit(f'{ruta}: la pregunta {i} no tiene la forma esperada')
        if con_ops:
            if len(el.elts) < 4 or not isinstance(el.elts[3], ast.List):
                raise SystemExit(f'{ruta}: la pregunta {i} no tiene lista de opciones')
            out.append((i, el.elts[2], el.elts[3].elts))
        else:
            out.append((i, el.elts[1], el.elts[2]))
    return src, out


def texto(nodo):
    return nodo.value if isinstance(nodo, ast.Constant) else None


def ver(ruta):
    src, N = nodos(ruta)
    print(f'### {ruta} · {len(N)} preguntas')
    for n, caso, ask in N:
        c, a = texto(caso), texto(ask)
        print(f'\n--[{n}]-- enunciado actual ({len(a) if a else "?"} car.): {a}')
        print(f'  CASO: {c}')


def aplicar(ruta, ruta_nuevos):
    spec = importlib.util.spec_from_file_location('nuevos', ruta_nuevos)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    NUEVOS = m.NUEVOS
    src, N = nodos(ruta)
    lineas = src.splitlines(keepends=True)
    # se aplica de atrás hacia adelante para que las posiciones no se corran
    cambios = 0
    for n, _caso, ask in sorted(N, key=lambda x: -x[2].lineno):
        if n not in NUEVOS:
            continue
        nuevo = NUEVOS[n]
        if len(nuevo) < 90:
            raise SystemExit(f'{ruta} P{n}: el enunciado nuevo tiene {len(nuevo)} caracteres (mínimo 90)')
        if ask.lineno != ask.end_lineno:
            raise SystemExit(f'{ruta} P{n}: el enunciado ocupa varias líneas; se requiere revisión manual')
        # OJO: ast entrega col_offset y end_col_offset como desplazamientos en
        # BYTES de la línea codificada en UTF-8, no en caracteres. Estas líneas
        # están llenas de acentos, así que cortar la cadena por esos números
        # desalinea el corte y se come la coma que separa la tupla. Hay que
        # trabajar sobre los bytes y decodificar después.
        li = ask.lineno - 1
        bruto = lineas[li].encode('utf-8')
        lit = repr(nuevo).encode('utf-8')
        lineas[li] = (bruto[:ask.col_offset] + lit + bruto[ask.end_col_offset:]).decode('utf-8')
        cambios += 1
    open(ruta, 'w', encoding='utf-8').write(''.join(lineas))
    # comprobación: el archivo sigue siendo Python válido y las preguntas siguen ahí
    src2, N2 = nodos(ruta)
    assert len(N2) == len(N), 'cambió el número de preguntas'
    print(f'{ruta}: {cambios} enunciados reescritos · {len(N2)} preguntas intactas')


def ver_ops(ruta):
    """Imprime, por pregunta, la opción marcada como correcta."""
    src, N = nodos(ruta, con_ops=True)
    arbol = ast.parse(src)
    corr = {}
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Assign):
            for t in nodo.targets:
                if isinstance(t, ast.Name) and t.id == 'P' and isinstance(nodo.value, ast.List):
                    for i, el in enumerate(nodo.value.elts, 1):
                        corr[i] = el.elts[0].value
    print(f'### {ruta}')
    for n, ask, ops in N:
        c = corr[n]
        print(f'\n--[{n}]-- correcta = {"ABCD"[c]}')
        print(f'  ASK: {texto(ask)}')
        for j, o in enumerate(ops):
            marca = '*' if j == c else ' '
            print(f'  {"ABCD"[j]}{marca} {texto(o)}')


def aplicar_ops(ruta, ruta_nuevos):
    """NUEVOS = {pregunta: {indice_opcion: 'texto nuevo'}}"""
    spec = importlib.util.spec_from_file_location('nuevos', ruta_nuevos)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    NUEVOS = m.NUEVOS
    src, N = nodos(ruta, con_ops=True)
    lineas = src.splitlines(keepends=True)
    tareas = []
    for n, _ask, ops in N:
        for j, nuevo in NUEVOS.get(n, {}).items():
            nodo = ops[j]
            if nodo.lineno != nodo.end_lineno:
                raise SystemExit(f'{ruta} P{n} op{j}: la opción ocupa varias líneas')
            tareas.append((nodo, nuevo, n, j))
    # de atrás hacia adelante, por línea y columna, para no correr posiciones
    cambios = 0
    for nodo, nuevo, n, j in sorted(tareas, key=lambda x: (-x[0].lineno, -x[0].col_offset)):
        li = nodo.lineno - 1
        bruto = lineas[li].encode('utf-8')
        lit = repr(nuevo).encode('utf-8')
        lineas[li] = (bruto[:nodo.col_offset] + lit + bruto[nodo.end_col_offset:]).decode('utf-8')
        cambios += 1
    open(ruta, 'w', encoding='utf-8').write(''.join(lineas))
    src2, N2 = nodos(ruta, con_ops=True)
    assert len(N2) == len(N), 'cambió el número de preguntas'
    for n, _a, ops in N2:
        assert len(ops) == 4, f'la pregunta {n} quedó con {len(ops)} opciones'
    print(f'{ruta}: {cambios} opciones reescritas · {len(N2)} preguntas intactas')


if __name__ == '__main__':
    if sys.argv[1] == '--ver-ops':
        ver_ops(sys.argv[2])
    elif sys.argv[1] == '--aplicar-ops':
        aplicar_ops(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == '--ver':
        ver(sys.argv[2])
    elif sys.argv[1] == '--aplicar':
        aplicar(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
