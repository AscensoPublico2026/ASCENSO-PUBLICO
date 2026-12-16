#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Evita el desplazamiento horizontal en móvil por palabras que no caben.

Por qué existe: un párrafo con un término largo e inseparable —por ejemplo
«Descentralización/desconcentración/delegación», que el navegador trata como
una sola palabra porque las barras no son puntos de corte— ensancha la página
entera. En un iPhone de 390 px eso deja la guía arrastrable de lado, que es de
las cosas que primero se notan y peor se ven.

La corrección es tipográfica y mínima: «overflow-wrap: break-word» solo parte
una palabra cuando por sí sola no cabe en la línea, así que no afecta al texto
normal. No se usa «anywhere» porque ese sí corta palabras que sí caben.

Uso:
    python3 scripts/arreglar-desborde-movil.py <archivo.html> [...]
"""
import os, re, sys

REGLA = ('\n/* Un término largo e inseparable no debe ensanchar la página en móvil. */\n'
         'p,li,td,th,dd,dt,.b-texto,.caso-body,.cp-q,.opcion,.q-texto{overflow-wrap:break-word}\n')
MARCA = 'overflow-wrap:break-word'


def main():
    archivos = sys.argv[1:]
    if not archivos:
        raise SystemExit('ERROR: no se recibió ningún archivo.')
    tocados = 0
    for ruta in archivos:
        if not os.path.exists(ruta):
            print(f'  FALTA {ruta}')
            continue
        h = open(ruta, encoding='utf-8').read()
        if MARCA in h:
            print(f'  ya la tiene  {os.path.basename(ruta)[:56]}')
            continue
        m = list(re.finditer(r'</style>', h))
        if not m:
            print(f'  SIN <style>  {os.path.basename(ruta)[:56]}')
            continue
        i = m[-1].start()          # al final del último bloque de estilos
        h = h[:i] + REGLA + h[i:]
        open(ruta, 'w', encoding='utf-8').write(h)
        espejo = 'plataforma/public/seed-guias/' + os.path.basename(ruta)
        if os.path.isdir(os.path.dirname(espejo)):
            open(espejo, 'w', encoding='utf-8').write(h)
        tocados += 1
        print(f'  corregido    {os.path.basename(ruta)[:56]}')
    print(f'\n{tocados} de {len(archivos)} archivos corregidos.')


if __name__ == '__main__':
    main()
