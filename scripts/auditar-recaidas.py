#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprueba que no reaparezca ningún error ya encontrado y corregido antes.

Por qué existe: a lo largo del proyecto se han corregido errores concretos
—afirmaciones jurídicas falsas, restos de la guía de la que se clonó un curso,
marcadores de plantilla sin reemplazar— y la forma de que no vuelvan no es
acordarse de ellos, sino dejarlos escritos. Cada regla de abajo corresponde a
un error que de verdad existió, con la razón por la que es un error.

Uso:
    python3 scripts/auditar-recaidas.py <plan>
"""
import importlib.util, json, os, re, sys

_e = importlib.util.spec_from_file_location(
    'coh', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'auditar-coherencia-preguntas.py'))
COH = importlib.util.module_from_spec(_e)
_e.loader.exec_module(COH)

# (expresión, severidad, explicación). La expresión se busca sobre el texto
# visible, no sobre el HTML, salvo las que miran marcadores de plantilla.
REGLAS = [
    (r'(?:Defensor[íi]a|Defensor del Pueblo)[^.;]{0,170}bajo la suprema direcci[óo]n'
     r'|bajo la suprema direcci[óo]n[^.;]{0,170}(?:Defensor[íi]a|Defensor del Pueblo)',
     'CRITICO', 'El A.L. 02 de 2015 reformó el art. 281 CP: la Defensoría tiene autonomía '
                'administrativa y financiera y su Defensor lo elige la Cámara de ternas del Presidente.'),

    (r'[íi]ntegramente[^.;]{0,120}(?:funci[óo]n disciplinaria|car[áa]cter jurisdiccional)'
     r'|funci[óo]n disciplinaria[^.;]{0,120}[íi]ntegramente',
     'CRITICO', 'La C-030 de 2023 declaró que la función disciplinaria de la PGN sobre elegidos '
                'por voto popular es administrativa, no jurisdiccional.'),

    (r'Ley 734[^.;]{0,120}[íi]ntegramente derogad',
     'CRITICO', 'El art. 265 de la Ley 1952 mantiene la Ley 734 para conductas anteriores al '
                '29 de marzo de 2022.'),

    (r'poder (?:disciplinario )?preferente[^.;]{0,120}(?:solo a ella|[úu]nicamente a la Procuradur[íi]a)',
     'CRITICO', 'El art. 3 de la Ley 1952 también reconoce poder preferente a las personerías '
                'municipales y distritales frente a la administración.'),

    (r'Decreto 1165 de 2019[^.;]{0,90}r[ée]gimen disciplinario',
     'CRITICO', 'El Decreto 1165 de 2019 es la regulación aduanera, no un régimen disciplinario.'),

    (r'Estatuto Tributario[^.;]{0,40}art[íi]?c?u?l?o?\.?\s*583',
     'CRITICO', 'La reserva de la actuación disciplinaria es del art. 115 de la Ley 1952, no del '
                'Estatuto Tributario.'),

    (r'art[íi]?c?u?l?o?\.?\s*20 del Decreto[ -]Ley 262',
     'ALTO', 'Las equivalencias entre estudios y experiencia son del art. 20 del Decreto Ley 263 '
             'de 2000; el art. 20 del 262 es la División de Seguridad.'),

    (r'numeral 2 del art[íi]?c?u?l?o?\.?\s*10[^.;]{0,120}(?:t[ée]cnico[- ]cient[íi]fic|DNIE)'
     r'|(?:t[ée]cnico[- ]cient[íi]fic\w*|DNIE)[^.;]{0,120}numeral 2 del art[íi]?c?u?l?o?\.?\s*10',
     'ALTO', 'El apoyo técnico-científico del art. 10 del Decreto Ley 262 es el numeral 3.'),

    (r'numeral 5[^.;]{0,120}comisiones conjuntas|comisiones conjuntas[^.;]{0,120}numeral 5',
     'ALTO', 'Las comisiones conjuntas son el numeral 6 del art. 10; el numeral 5 es coordinar '
             'las seccionales.'),

    (r'Decreto[ -]Ley 262[^.;]{0,60}art[íi]?c?u?l?o?s?\.?\s*10 y 16',
     'ALTO', 'El art. 16 del Decreto Ley 262 es la Oficina de Tecnología.'),

    (r'DNIE[^.;]{0,60}vinculad[ao]|vinculad[ao][^.;]{0,60}DNIE',
     'ALTO', 'La norma dice que la DNIE está adscrita al Despacho, no vinculada.'),

    (r'c[óo]d(?:igo)?\.?\s*202\b|subproceso de fiscalizaci[óo]n y liquidaci[óo]n',
     'CRITICO', 'Identificación de un cargo de otra entidad (la DIAN), no de la PGN.'),

    # Marcadores de plantilla sin reemplazar (se buscan sobre el HTML).
    (r'\{\{[A-Z_]+\}\}', 'CRITICO', 'Marcador de plantilla sin reemplazar.'),
    (r'D[íi]a\s+\d{1,2}\s+de\s+21\b', 'CRITICO', 'El plan es de 23 días.'),
    (r'dian\.gov\.co', 'CRITICO', 'Enlace a la DIAN.'),
]

SOLO_HTML = {r'\{\{[A-Z_]+\}\}', r'dian\.gov\.co'}

# Una guía puede citar la fórmula equivocada justamente para negarla: «muchos
# materiales todavía repiten que el Defensor actúa bajo la suprema dirección
# del Procurador; esa fórmula fue derogada por el A.L. 02 de 2015». Eso es
# enseñar, no equivocarse, así que una coincidencia rodeada de negación o
# contraste no se denuncia.
# Ojo: aquí NO pueden ir palabras que también aparezcan en los errores que se
# buscan. «Derogada» estaba en las dos listas, así que «la Ley 734 quedó
# íntegramente derogada» —que es el error— se leía como si fuera el contraste
# que lo niega, y la regla no disparaba nunca.
CONTRASTE = re.compile(
    r'\bno\b|\bnunca\b|ya no|dej[óo] de|error|err[óo]ne|falso|mito|incorrect|'
    r'todav[íi]a (?:se )?repit|suele(?:n)? (?:decir|repetir|creer)|antes de|'
    r'texto original|a diferencia de|en cambio|\bpero\b|sin embargo|'
    r'ten cuidado|\bojo\b|cuidado con', re.I)


# El guardia de contraste solo vale para las fórmulas jurídicas, que una guía
# puede citar para negarlas. No vale para los restos del curso de origen: ahí
# el «no» suele ser parte del propio error («tu cargo NO tiene esta función:
# el proceso es exclusivamente el disciplinario»), y aplicarles el guardia
# dejó pasar justo el pasaje más grave de todo el curso.
SIN_GUARDIA = {
    r'exclusivamente (?:el |lo )?disciplinari|[úu]nicamente (?:el |lo )?disciplinari',
    r'tod[oa]s (?:ell[oa]s )?en Bogot[áa]',
    r'c[óo]d(?:igo)?\.?\s*202\b|subproceso de fiscalizaci[óo]n y liquidaci[óo]n',
    r'D[íi]a\s+\d{1,2}\s+de\s+21\b',
    r'dian\.gov\.co',
}


def hay_contraste(texto_, ini, fin):
    """¿La coincidencia está dentro de una frase que la niega o la contrasta?"""
    izq = texto_.rfind('.', 0, ini)
    der = texto_.find('.', fin)
    frase = texto_[(izq + 1 if izq >= 0 else 0):(der if der >= 0 else len(texto_))]
    # Se mira también la frase anterior, que es donde suele ir el «ojo» o el
    # «muchos materiales repiten».
    izq2 = texto_.rfind('.', 0, max(izq, 0))
    previa = texto_[(izq2 + 1 if izq2 >= 0 else 0):(izq if izq >= 0 else 0)]
    return bool(CONTRASTE.search(frase) or CONTRASTE.search(previa))


def reglas_del_plan(plan, guias):
    """Reglas contra los restos del curso del que se clonó este.

    No pueden escribirse fijas: «4TI15O» es un resto en el curso de la 104-2026
    y es el código propio en el del Técnico Investigador. Se derivan del plan:
    su propio código de guía y su propia convocatoria salen de sus archivos y
    de su ficha, y se denuncia cualquier otro.
    """
    codigos = set()
    for g in guias:
        m = re.search(r'(?:^|[-/])((?:[0-9][A-Z]{2}[0-9]{2}|[0-9][A-Z]{2}[0-9]{2})[A-Z])(?:[-.]|$)',
                      os.path.basename(g))
        if m:
            codigos.add(m.group(1))
    propio = max(codigos, key=lambda c: sum(c in os.path.basename(g) for g in guias)) if codigos else None

    fichas = json.load(open('referencias/pgn/fichas-cargo.json', encoding='utf-8'))
    ficha = fichas.get(plan)
    if not isinstance(ficha, dict):
        ficha = next((v for k, v in fichas.items()
                      if isinstance(v, dict) and v.get('plan') == plan), None)
    conv = None
    if ficha:
        c = ficha.get('convocatoria') or ficha.get('conv')
        if isinstance(c, list):
            c = c[0]
        if c:
            conv = re.search(r'\d{2,4}-\d{4}', str(c))
            conv = conv.group(0) if conv else None

    reglas = []
    otros = [c for c in ('3PU15C', '3PU15J', '3PU17L', '3PU17V', '4TI15O', '4TC17B') if c != propio]
    if propio:
        reglas.append(('|'.join(otros), 'CRITICO',
                       f'Código de guía de otro curso; el de este plan es {propio}.'))
    if conv:
        reglas.append((r'\b(?!' + conv.replace('-', r'\-') + r')\d{3}-20\d{2}\b', 'CRITICO',
                       f'Número de convocatoria ajeno; esta es la {conv}.'))
    if ficha:
        proceso = str(ficha.get('proceso', ''))
        if 'Preventiv' in proceso and 'Disciplinari' in proceso:
            reglas.append((r'exclusivamente (?:el |lo )?disciplinari|[úu]nicamente (?:el |lo )?disciplinari', 'CRITICO',
                           f'El proceso de este cargo es «{proceso}», no solo disciplinario.'))
        n = ficha.get('numero_cargos')
        if n:
            reglas.append((r'(?:ofrece|oferta de|en total|total de|convocatoria de)\s+'
                           r'(?!' + str(n) + r'\b)\d{1,3}\s+(?:cargos|vacantes)\b', 'ALTO',
                           f'Total de cargos distinto al de la ficha ({n}).'))
            reglas.append((r'tod[oa]s (?:ell[oa]s )?en Bogot[áa]', 'CRITICO',
                           'La oferta de este cargo no está toda en Bogotá.'))
    reglas.append((r'\{\{[A-Z_]+\}\}', 'CRITICO', 'Marcador de plantilla sin reemplazar.'))
    return reglas, propio, conv

# La guía de hacienda cita literalmente la falta gravísima sobre el régimen
# aduanero y cambiario, y la de fuerza pública trata el decomiso de armas.
EXENTAS = {
    r'hacienda-presupuesto-contabilidad': [r'Estatuto Tributario[^.;]{0,40}art'],
}


def texto(html):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


def texto_afirmado(ruta, html):
    """Lo que la guía afirma: el desarrollo, la opción correcta y el acierto.

    Las opciones falsas y la retroalimentación del error dicen cosas falsas a
    propósito —ese es su oficio— así que buscar en ellas una afirmación
    errónea señala siempre el distractor bien escrito. «El bloque de
    constitucionalidad trasladó la función disciplinaria a la Corte IDH» es
    exactamente el disparate que el aspirante debe aprender a descartar.
    """
    cuerpo = re.sub(r'<div class="pregunta".*?(?=<div class="pregunta"|</section|</body)', ' ',
                    html, flags=re.S)
    cuerpo = re.sub(r'const (?:preguntas|feedbacks)\s*=.*?(?=\n\s*(?:const|function|</script))', ' ',
                    cuerpo, flags=re.S)
    # Las opciones de los puntos de control son distractores igual que las de
    # las preguntas. Su explicación (data-exp) sí es lo que la guía afirma, y
    # se conserva porque va en un atributo, que el borrado de etiquetas no toca.
    exp = ' · '.join(m.group(1) for m in re.finditer(r'data-exp="([^"]*)"', cuerpo))
    cuerpo = re.sub(r'<div class="cp-op"[^>]*>.*?</div>', ' ', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<button class="cp-opt"[^>]*>.*?</button>', ' ', cuerpo, flags=re.S)
    partes = [texto(cuerpo), exp]
    try:
        P = COH.preguntas(html)
        F = COH.feedbacks(html) or COH.feedbacks_inline(P, html)
        for n, c, _enun, ops in P:
            if 0 <= c < len(ops):
                partes.append(ops[c])
            if n in F:
                partes.append(F[n][0])          # solo la del acierto
    except Exception as e:
        raise SystemExit(f'ERROR al leer las preguntas de {os.path.basename(ruta)}: {e}')
    return re.sub(r'\s+', ' ', ' · '.join(partes))


def main():
    if len(sys.argv) < 2:
        raise SystemExit('ERROR: falta el plan. Uso: auditar-recaidas.py <plan>')
    plan = sys.argv[1]
    guias = [g['archivo'] for g in json.load(open('biblioteca/biblioteca.json', encoding='utf-8'))['guias']
             if g.get('plan') == plan and g.get('archivo')]
    guias = [g for g in guias if os.path.exists(g)]
    if not guias:
        raise SystemExit(f'ERROR: no se encontró ninguna guía del plan «{plan}». '
                         'Un auditor que no puede leer no puede informar que todo está bien.')

    extra, propio, conv = reglas_del_plan(plan, guias)
    sin_guardia_plan = {p for p, _s, _m in extra}   # restos del origen, nunca didácticos
    hall = []
    for ruta in guias:
        html = open(ruta, encoding='utf-8').read()
        t = texto_afirmado(ruta, html)
        base = os.path.basename(ruta)
        for pat, sev, por in REGLAS + extra:
            if any(re.search(k, base) and any(re.search(e, pat) or e == pat for e in v)
                   for k, v in EXENTAS.items()):
                continue
            donde = html if pat in SOLO_HTML else t
            m = re.search(pat, donde, re.I)
            guardia = (pat not in SOLO_HTML and pat not in SIN_GUARDIA
                       and pat not in sin_guardia_plan)
            if m and not (guardia and hay_contraste(donde, m.start(), m.end())):
                ctx = re.sub(r'\s+', ' ', donde[max(0, m.start() - 60):m.end() + 60])
                hall.append((sev, base, por, ctx))

    for sev in ('CRITICO', 'ALTO'):
        for s, b, por, ctx in hall:
            if s == sev:
                print(f'  [{s}] {b}\n        {por}\n        …{ctx}…')
    print(f'Guías revisadas: {len(guias)} · código propio: {propio} · '
          f'convocatoria: {conv} · reglas: {len(REGLAS) + len(extra)} · '
          f'CRITICO {sum(1 for h in hall if h[0] == "CRITICO")} · '
          f'ALTO {sum(1 for h in hall if h[0] == "ALTO")}')


if __name__ == '__main__':
    main()
