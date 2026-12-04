#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprueba que el CALENDARIO del curso sea coherente: un día, una guía.

Por qué existe: las auditorías anteriores revisaban el contenido de cada guía
—sus normas, su redacción, sus preguntas— y ninguna miraba el plan. Así llegó
a producción el curso del Técnico Investigador con 24 guías metidas en 21 días:
los días 3 y 4 llevaban DOS guías completas de unas 11.000 palabras cada una,
es decir el doble de carga que los demás. El cliente lo vio antes que nosotros,
porque en el encabezado de las guías se leía «Día 3 de 21» dos veces.

Se revisa:
  · que ningún día lleve más de una guía larga (el día 1 puede llevar dos, la
    presentación y «Conoce tu entidad», que son cortas y así está en todos los
    planes);
  · que los días vayan de 1 a N sin huecos;
  · que la insignia «Día X de N» del HTML diga el mismo N en todas las guías y
    que ese N sea el último día del plan;
  · que el día de la insignia coincida con el día de biblioteca.json.

Uso:
    python3 scripts/auditar-plan-dias.py <plan-id> [...]
    python3 scripts/auditar-plan-dias.py            # todos los planes
"""
import json, os, re, sys, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
BIB = 'biblioteca/biblioteca.json'

# Una guía por debajo de este tamaño se considera corta: dos de estas en un
# mismo día no desequilibran la jornada. El par del día 1 ronda los 55 KB; las
# guías de desarrollo, entre 150 y 195 KB.
CORTA = 90_000
INSIGNIA = re.compile(r'Día\s+(\d+)\s+de\s+(\d+)')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bib = json.load(open(BIB, encoding='utf-8'))['guias']
    planes = args or sorted({g['plan'] for g in bib if g.get('plan')})
    hallazgos, leidas = [], 0

    for plan in planes:
        gs = [g for g in bib if g.get('plan') == plan and g.get('archivo')]
        gs = [g for g in gs if os.path.exists(g['archivo'])]
        if not gs:
            continue
        leidas += len(gs)
        por_dia = collections.defaultdict(list)
        totales = collections.Counter()
        for g in gs:
            html = open(g['archivo'], encoding='utf-8').read()
            tam = os.path.getsize(g['archivo'])
            m = INSIGNIA.search(html)
            dia_html, total_html = (int(m.group(1)), int(m.group(2))) if m else (None, None)
            por_dia[g['dia']].append((g['codigo'], tam, dia_html))
            if total_html:
                totales[total_html] += 1
            if dia_html is not None and dia_html != g['dia']:
                hallazgos.append(('CRITICO', plan, g['codigo'],
                    f'la insignia dice «Día {dia_html}» y el plan lo tiene en el día {g["dia"]}'))
            if m is None:
                hallazgos.append(('ALTO', plan, g['codigo'], 'no tiene insignia de día'))

        # 1. días con más de una guía larga
        for d, lista in sorted(por_dia.items()):
            largas = [c for c, tam, _ in lista if tam >= CORTA]
            if len(largas) > 1:
                hallazgos.append(('CRITICO', plan, f'día {d}',
                    f'{len(largas)} guías largas el mismo día: {", ".join(largas)}. '
                    f'Es el doble de carga que los demás días'))
            elif len(lista) > 2:
                hallazgos.append(('ALTO', plan, f'día {d}',
                    f'{len(lista)} guías el mismo día: {", ".join(c for c, _, _ in lista)}'))

        # 2. huecos en la numeración
        dias = sorted(por_dia)
        faltan = [d for d in range(1, max(dias) + 1) if d not in por_dia]
        if faltan:
            hallazgos.append(('ALTO', plan, '(plan)', f'días sin guía: {faltan}'))

        # 3. el total de la insignia debe ser único y coincidir con el último día
        if len(totales) > 1:
            hallazgos.append(('CRITICO', plan, '(plan)',
                f'las guías no dicen el mismo total de días: {dict(totales)}'))
        elif totales:
            total = next(iter(totales))
            if total != max(dias):
                hallazgos.append(('CRITICO', plan, '(plan)',
                    f'las guías anuncian «de {total}» pero el plan llega al día {max(dias)}'))

    if leidas == 0:
        raise SystemExit('ERROR: no se leyó ninguna guía. Una auditoría que no lee '
                         'no puede informar que todo está bien. Revise el plan-id.')
    sev = collections.Counter(h[0] for h in hallazgos)
    print(f'Guías revisadas: {leidas} · planes: {len(planes)} · '
          f'CRITICO {sev["CRITICO"]} · ALTO {sev["ALTO"]}')
    for s in ('CRITICO', 'ALTO'):
        for h in [x for x in hallazgos if x[0] == s]:
            print(f'  [{h[0]}] {h[1]} · {h[2]}: {h[3]}')
    return 1 if sev['CRITICO'] else 0


if __name__ == '__main__':
    sys.exit(main())
