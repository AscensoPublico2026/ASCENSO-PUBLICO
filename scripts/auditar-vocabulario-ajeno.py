#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Marca vocabulario propio de OTRA entidad o de OTRA materia dentro de un curso de la PGN.

Por qué existe: las guías se construyen reutilizando guías de otros cargos y de
otras entidades. Los reemplazos de identidad cambian el nombre del empleo, pero
no el sustrato temático. Así, la guía de cadena de custodia del Técnico
Investigador se armó sobre una guía de control ADUANERO y llegó a producción
con 38 restos: el Estatuto Tributario como fundamento de la reserva
disciplinaria, inventarios de mercancía, «declaración de importación»,
«subpartida», el RUT, filas de tabla tituladas «Aduanera» y «Cambiaria», y una
afirmación falsa —que el Decreto 1165 de 2019 es el «régimen disciplinario
vigente», cuando es el régimen de aduanas—.

Ninguna de las cinco auditorías anteriores lo veía, porque ninguna buscaba
vocabulario de otra materia.

Mencionar otra entidad o régimen para CONTRASTARLO es legítimo y frecuente: «la
carrera general la administra la CNSC, pero la PGN no depende de ella» es
justamente lo que hay que enseñar. Por eso cada hallazgo se descarta si la
frase que lo contiene trae un marcador de contraste.

Uso:
    python3 scripts/auditar-vocabulario-ajeno.py <plan-id> [...]
    python3 scripts/auditar-vocabulario-ajeno.py            # todos los planes
"""
import json, os, re, sys, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
BIB = 'biblioteca/biblioteca.json'

# Vocabulario que no pertenece a una actuación disciplinaria de la PGN.
# La severidad es CRITICO cuando la palabra arrastra una norma o una figura de
# otro régimen, y ALTO cuando puede ser un resto de redacción.
TERMINOS = {
    'CRITICO': [
        r'Estatuto Tributario', r'Decreto\s+1165\s+de\s+2019', r'Decreto\s+2685\s+de\s+1999',
        r'declaraci[óo]n de (?:importaci[óo]n|exportaci[óo]n|cambio)', r'subpartidas?',
        r'\bRUT\b', r'r[ée]gimen (?:aduanero|cambiario|tributario)', r'\bLA/FT\b',
        r'reporte de operaci[óo]n sospechosa', r'\bROS\b', r'lavado de activos',
        r'\bDIAN\b', r'Direcci[óo]n de Impuestos y Aduanas',
        r'retenci[óo]n en la fuente', r'declaraci[óo]n de renta', r'\bUGPP\b',
    ],
    'ALTO': [
        r'\baduaner?[oa]s?\b', r'\baduanas?\b', r'mercanc[íi]as?', r'arancel\w*',
        r'contrabando', r'decomis\w*', r'\bestibas?\b', r'zona franca',
        r'depositari[oa]s?', r'contribuyentes?', r'\bAnalista\s+I{1,2}\b',
        r'inmovilizaci[óo]n de (?:mercanc|veh)', r'gestor ambiental',
    ],
}

# Marcadores de contraste: la mención es deliberada y didáctica.
CONTRASTE = re.compile(
    r'\bno\s+(?:es|son|lo|la|se|depende|aplica|administra|pertenece|corresponde|rige)\b'
    r'|a diferencia de|por el contrario|en cambio|frente a|distinto de|distinta de'
    r'|no confund|no se trata de|otras entidades|r[ée]gimen general|mientras que'
    r'|solo para aclarar|para contrastar|es trampa|distractor|por ejemplo'
    r'|norma especial|prevalece la especial|reglas propias|r[ée]gimen especial'
    r'|otr[ao]s? (?:reg[íi]menes|materias|entidades|cargos)',
    re.I)

# Hay materias donde un término «ajeno» es el correcto. La guía de
# compensación y nómina tiene que hablar de retención en la fuente y del
# Estatuto Tributario, porque son la norma aplicable al pago del servidor. Las
# excepciones se declaran por archivo y por término, nunca en bloque: una
# excepción amplia volvería inútil la auditoría.
EXCEPCIONES = {
    # La guía de hacienda de las Delegadas para la Economía cita literalmente
    # la falta gravísima de «realizar actos tendientes a la evasión de impuestos
    # o a la violación del régimen aduanero o cambiario», y nombra a la DIAN
    # entre las entidades cuya gestión fiscal se vigila.
    # La guía de Fuerza Pública trata el control de armas, municiones y
    # explosivos: la incautación y el decomiso son sus figuras propias.
    r'fuerza-publica': [r'decomis\w*', r'incautaci[óo]n\w*'],
    r'hacienda-presupuesto-contabilidad': [
        r'Estatuto Tributario', r'r[ée]gimen (?:aduanero|cambiario|tributario)',
        r'\baduaner?[oa]s?\b', r'\baduanas?\b',
        r'tributari[oa]s?', r'\bDIAN\b',
        r'Direcci[óo]n de Impuestos y Aduanas', r'contribuyentes?',
    ],
    r'compensacion-nomina|nomina-seguridad-social': [
        r'Estatuto Tributario', r'retenci[óo]n en la fuente', r'declaraci[óo]n de renta',
        r'\bUGPP\b', r'contribuyentes?',
    ],
}


def permitido(nombre, termino):
    for patron_arch, terminos in EXCEPCIONES.items():
        if re.search(patron_arch, nombre, re.I):
            for t in terminos:
                if re.fullmatch(t, termino, re.I):
                    return True
    return False


def frases(html):
    """Texto visible partido en frases, sin perder lo que vive en tablas.

    Las celdas se unen con un separador en vez de cortarse, porque una fila
    como «Reserva · Estatuto Tributario, art. 583 · Uso exclusivo» se entiende
    entera o no se entiende. Un extractor anterior las descartaba por cortas y
    así perdía 78 de 100 citas.
    """
    s = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', html)
    s = re.sub(r'</t[dh]>', ' · ', s)
    s = re.sub(r'</(?:tr|li|p|h[1-6]|div)>', '\n', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = s.replace('&nbsp;', ' ')
    s = re.sub(r'&[a-z]+;', ' ', s)
    out = []
    for linea in s.split('\n'):
        linea = re.sub(r'\s+', ' ', linea).strip(' ·')
        if not linea:
            continue
        if ' · ' in linea:
            out.append(linea)
        else:
            out += [x.strip() for x in re.split(r'(?<=[.;!?])\s+', linea) if x.strip()]
    return out


def guias_del_plan(plan_id):
    d = json.load(open(BIB, encoding='utf-8'))['guias']
    return [g for g in d if g.get('plan') == plan_id and g.get('archivo')]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bib = json.load(open(BIB, encoding='utf-8'))['guias']
    planes = args or sorted({g['plan'] for g in bib if g.get('plan')})
    hallazgos, leidas, frases_leidas = [], 0, 0
    for plan in planes:
        for g in guias_del_plan(plan):
            arch = g['archivo']
            if not os.path.exists(arch):
                continue
            leidas += 1
            nombre = os.path.basename(arch)
            for f in frases(open(arch, encoding='utf-8').read()):
                frases_leidas += 1
                if CONTRASTE.search(f):
                    continue
                for sev, pats in TERMINOS.items():
                    for p in pats:
                        m = re.search(p, f, re.I)
                        if m and not permitido(nombre, m.group(0)):
                            hallazgos.append((sev, plan, nombre, m.group(0), f[:190]))
                            break
    if leidas == 0 or frases_leidas == 0:
        raise SystemExit('ERROR: no se leyó ninguna guía. Una auditoría que no lee '
                         'no puede informar que todo está bien. Revise el plan-id.')
    sev = collections.Counter(h[0] for h in hallazgos)
    print(f'Guías revisadas: {leidas} · frases: {frases_leidas} · '
          f'CRITICO {sev["CRITICO"]} · ALTO {sev["ALTO"]}')
    for s in ('CRITICO', 'ALTO'):
        for h in [x for x in hallazgos if x[0] == s]:
            print(f'  [{h[0]}] {h[2]}: «{h[3]}» → …{h[4]}…')
    return 1 if sev['CRITICO'] else 0


if __name__ == '__main__':
    sys.exit(main())
