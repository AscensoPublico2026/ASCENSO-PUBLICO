#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renumera los días de un curso ya generado, incluidas las referencias cruzadas.

Por qué existe: cuando un curso se clona de otro y el plan cambia de longitud
—porque se añaden o se quitan guías—, no basta con cambiar la insignia «Día N
de 21» de cada archivo. El día aparece además en el botón «Finalizar Día N»,
en el kicker del encabezado, en el aviso de cierre y, sobre todo, en las
REFERENCIAS CRUZADAS: el simulacro dice de qué día viene cada pregunta
(«Día 9 · Estructura de la PGN») y las guías se remiten entre sí. Si solo se
cambia la insignia, el alumno encuentra días que no existen o que apuntan a
otra materia.

El remapeo se aplica en UNA sola pasada con un diccionario, no encadenando
reemplazos: encadenarlos haría que 16→17 y después 17→18 movieran dos veces el
mismo día.

Uso:
    python3 scripts/remapear-dias.py <mapa.json> <archivo.html> [...]

mapa.json = {"total": 23, "dias": {"16": 17, "17": 18, "18": 21, ...}}
Los días que no aparecen en «dias» se dejan como están.
"""
import json, os, re, sys


def remapear(html, mapa, total, total_viejo=None):
    """Devuelve (html_nuevo, cuentas). Un día sin entrada en el mapa no cambia."""
    n = {'insignia': 0, 'dia': 0}

    def nuevo(d):
        return mapa.get(str(d), d)

    # UNA sola pasada. Dos pasadas aplicarían el mapa dos veces: la primera
    # convierte «Día 16 de 21» en «Día 17 de 23» y la segunda vuelve a ver un
    # «Día 17» y lo mueve a 18. Así desaparecieron los días 17 y 20 la primera
    # vez que se corrió esto. El grupo opcional « de M» hace que la insignia y
    # las menciones sueltas se resuelvan en el mismo barrido.
    def f(m):
        d = int(m.group(2))
        if d > 40:
            return m.group(0)
        if m.group(3):
            n['insignia'] += 1
            return f'{m.group(1)}{nuevo(d)} de {total}'
        n['dia'] += 1
        return f'{m.group(1)}{nuevo(d)}'

    html = re.sub(r'\b(D[íi]a\s+)(\d{1,2})(\s+de\s+\d{1,2}\b)?', f, html)

    return html, n


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    total, mapa = cfg['total'], cfg.get('dias', {})
    archivos = sys.argv[2:]
    if not archivos:
        raise SystemExit('ERROR: no se recibió ningún archivo.')
    for ruta in archivos:
        if not os.path.exists(ruta):
            print(f'  FALTA {ruta}')
            continue
        h = open(ruta, encoding='utf-8').read()
        h2, n = remapear(h, mapa, total)
        if h2 != h:
            open(ruta, 'w', encoding='utf-8').write(h2)
            espejo = 'plataforma/public/seed-guias/' + os.path.basename(ruta)
            if os.path.exists(os.path.dirname(espejo)):
                open(espejo, 'w', encoding='utf-8').write(h2)
        print(f'  {os.path.basename(ruta)[:52]:54} insignias {n["insignia"]:2} · menciones de día {n["dia"]:3}')
    print(f'\nTotal de días fijado en {total} para {len(archivos)} archivos.')


if __name__ == '__main__':
    main()
