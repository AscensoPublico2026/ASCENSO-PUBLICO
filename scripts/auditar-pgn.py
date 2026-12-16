#!/usr/bin/env python3
"""AUDITOR MAESTRO de guías PGN — Ascenso Público.

Revisa TODAS las guías y simulacros que usan los planes PGN (plataforma/lib/autocargarGuias.ts)
contra el estándar de referencias/PROCESO-CURSOS-GUIAS.md §3, y detecta FUGAS según el curso
o cursos que usan cada guía (referencias/pgn/identidades.json).

Uso:
  python3 scripts/auditar-pgn.py                  # todo, informe en referencias/pgn/AUDITORIA.md + .json
  python3 scripts/auditar-pgn.py --plan pgn-profesional-3pu17-lina
  python3 scripts/auditar-pgn.py --archivo guias/X.html --plan <plan>   # una guía nueva antes de publicar
  python3 scripts/auditar-pgn.py --js               # además ejecuta cada página en Chromium (errores JS)

Severidad:  CRITICO (no se puede entregar) · ALTO (corregir antes de reutilizar) · MEDIO (mejora).
"""
import re, json, html, sys, os, subprocess, argparse, collections, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ID = json.load(open('referencias/pgn/identidades.json', encoding='utf-8'))

def txt(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

# ---------------------------------------------------------------- planes
def cargar_planes():
    ts = open('plataforma/lib/autocargarGuias.ts', encoding='utf-8').read()
    planes = {}
    for m in re.finditer(r'id:\s*"(pgn-[^"]+)",\s*nombre:\s*"([^"]+)"(.*?)\n  \},', ts, re.S):
        planes[m.group(1)] = {'nombre': m.group(2),
                              'guias': [(c, int(d)) for c, d in re.findall(r'codigo:\s*"([^"]+)",\s*dia:\s*(\d+)', m.group(3))]}
    return planes

def cargar_biblioteca():
    return {e['codigo']: e for e in json.load(open('biblioteca/biblioteca.json', encoding='utf-8'))['guias']}

# ---------------------------------------------------------------- preguntas
def preguntas(s):
    """Devuelve lista de dict(ctx, ops, c) en cualquiera de los 4 formatos."""
    Q = []
    for c, b in re.findall(r'<div class="pregunta" data-correcta?="(\d)">(.*?)<div class="feedback', s, re.S):
        ps = [txt(p) for p in re.findall(r'<p class="q-texto">(.*?)</p>', b, re.S)]
        ops = [txt(o) for o in re.findall(r'<span class="letra">.</span>\s*<span>(.*?)</span>\s*</div>', b, re.S)]
        if not ops:
            ops = [txt(o) for o in re.findall(r'<div class="opcion"[^>]*>(.*?)</div>', b, re.S)]
        # Se conserva 'ctx' con todo junto, como estaba, y se añade 'ask' con
        # el enunciado solo —el último párrafo— para poder medirlo aparte.
        Q.append({'ctx': ' '.join(ps), 'ask': ps[-1] if len(ps) > 1 else '',
                  'ops': ops, 'c': int(c)})
    if Q: return Q, 'html'
    m0 = re.search(r'const preguntas\s*=\s*(\[)', s)
    if m0:
        try:
            arr, _ = json.JSONDecoder().raw_decode(s[m0.start(1):])
            for q in arr:
                Q.append({'ctx': (q.get('ctx', '') + ' ' + q.get('q', '')).strip(),
                          'ask': q.get('q', ''), 'ops': q.get('ops', []), 'c': q.get('correcta', -1)})
            if Q: return Q, 'json'
        except Exception:
            Q = []
    m = re.search(r'const preguntas\s*=\s*\[(.*?)\n\s*\];', s, re.S)
    if m:
        body = m.group(1)
        lines = [l.strip().rstrip(',') for l in body.split('\n') if l.strip().startswith('{')]
        ok = True
        for l in lines:
            try:
                q = json.loads(l)
                Q.append({'ctx': (q.get('ctx', '') + ' ' + q.get('q', '')).strip(),
                          'ask': q.get('q', ''), 'ops': q.get('ops', []), 'c': q.get('correcta', -1)})
            except Exception:
                ok = False; break
        if Q and ok: return Q, 'jsonl'
        Q = []
        for mm in re.finditer(r'\{[^{}]*?(?:ctx|q)\s*:\s*(["\'`])(.*?)\1.*?ops\s*:\s*\[(.*?)\]\s*,\s*correcta\s*:\s*(\d)', body, re.S):
            seg = mm.group(0)
            ctx = ' '.join(x[1] for x in re.findall(r'\b(?:ctx|q)\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', seg, re.S))
            ops = [x[1] for x in re.findall(r'(["\'`])((?:\\.|(?!\1).)*)\1', mm.group(3), re.S)]
            Q.append({'ctx': ctx, 'ask': '', 'ops': ops, 'c': int(mm.group(4))})
        if Q: return Q, 'jsarr'
    return [], None

def nfeedbacks(s):
    m = re.search(r'feedbacks\s*=\s*\{(.*?)\n\s*\};', s, re.S)
    return len(re.findall(r'(?m)^\s*\d+\s*:\s*\{', m.group(1))) if m else None

# ---------------------------------------------------------------- fugas
def patrones_identidad(curso):
    c = ID['cursos'][curso]
    pats = [re.escape(c['codigo'])] + [re.escape(x) for x in c['conv']] + [r'\b' + re.escape(n) + r'\b' for n in c['nombres']]
    return pats

def fugas(s, duenos):
    """Identidad que NO pertenece a TODOS los cursos dueños de la guía."""
    propios_cod = {ID['cursos'][d]['codigo'] for d in duenos}
    propios_conv = set(x for d in duenos for x in ID['cursos'][d]['conv'])
    propios_nom = set(x for d in duenos for x in ID['cursos'][d]['nombres'])
    comun_cod = set.intersection(*[{ID['cursos'][d]['codigo']} for d in duenos]) if duenos else set()
    comun_conv = set.intersection(*[set(ID['cursos'][d]['conv']) for d in duenos]) if duenos else set()
    out = []
    plano = txt(s)
    cods = {c['codigo'] for c in ID['cursos'].values()}
    for cod in cods:
        for m in re.finditer(re.escape(cod) + r'(?![0-9])', plano):
            if cod not in comun_cod:
                tipo = 'código de otro curso' if cod not in propios_cod else 'código específico en guía COMPARTIDA'
                out.append((tipo, plano[max(0, m.start()-60):m.end()+40]))
    for m in re.finditer(r'(?<![\d.])(\d{1,3}-2026)\b', plano):
        n = m.group(1)
        if n == '999-2026': continue
        if n not in comun_conv and re.search(r'(?i)conv', plano[max(0, m.start()-25):m.start()]):
            tipo = 'convocatoria ajena' if n not in propios_conv else 'convocatoria específica en guía COMPARTIDA'
            out.append((tipo, plano[max(0, m.start()-60):m.end()+30]))
    for nom in ID['nombres_otros_clientes']:
        if nom in propios_nom and len(duenos) == 1: continue
        for m in re.finditer(r'\b' + re.escape(nom) + r'\b', plano):
            out.append(('nombre de cliente', plano[max(0, m.start()-60):m.end()+40]))
    return out

def avisos_entidad(s):
    plano = txt(s); out = []
    for p in ID['entidades_ajenas']:
        for m in re.finditer(p, plano):
            out.append(plano[max(0, m.start()-60):m.end()+40])
    if re.search(r'(?i)CNSC', plano):
        for m in re.finditer(r'CNSC', plano):
            frag = plano[max(0, m.start()-80):m.end()+60]
            if not re.search(r'(?i)\bno\b|régimen especial|ni la|sin la|distint', frag):
                out.append('CNSC: ' + frag)
    return out


# ---------------------------------------------------------------- normas (lint jurídico)
# Normas derogadas, compiladas o sustituidas: si aparecen SIN aclarar que ya no rigen, se marca para revisión.
NORMAS = [
    (r'Ley 734 de 2002|Código Disciplinario Único|\bCDU\b', 'Ley 734 de 2002 (CDU) fue derogada por la Ley 1952 de 2019 (CGD), vigente desde el 29-mar-2022'),
    (r'art(?:ículo|\.)?\s*3[45]\b[^.;]{0,25}(?:de la |del )?(?:Ley 1952|CGD|Código General Disciplinario)|(?:Ley 1952 de 2019|CGD)[^.;]{0,15}art(?:ículo|\.)?\s*3[45]\b', 'En la Ley 1952 (CGD) los deberes están en el art. 38 y las prohibiciones en el art. 39 (los arts. 34/35 eran de la Ley 734)'),
    (r'Decreto (?:Ley )?01 de 1984|Código Contencioso Administrativo\b(?! y)', 'El CCA (Decreto 01/1984) fue sustituido por el CPACA (Ley 1437 de 2011)'),
    (r'Sala Jurisdiccional Disciplinaria|Sala Disciplinaria del Consejo Superior', 'La Sala Jurisdiccional Disciplinaria fue reemplazada por la Comisión Nacional de Disciplina Judicial (A.L. 02 de 2015)'),
    (r'Ley 640 de 2001', 'La Ley 640 de 2001 fue derogada por la Ley 2220 de 2022 (Estatuto de Conciliación, vigente desde el 30-dic-2022)'),
    (r'Decreto 1510 de 2013', 'Decreto 1510/2013 fue compilado en el Decreto 1082 de 2015'),
    (r'Decreto 1227 de 2005|Decreto 2539 de 2005', 'Compilado en el Decreto 1083 de 2015 (modificado por el Decreto 815 de 2018)'),
    (r'Decreto 943 de 2014', 'MECI: compilado en el Decreto 1083/2015 y actualizado por el Decreto 1499 de 2017 (MIPG)'),
    (r'Ley 1437 de 2011.{0,40}art(?:ículo|\.)? ?(?:13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29|30|31|32|33)\b.{0,60}(?:inexequible|Ley 1437 original)', 'Arts. 13-33 CPACA: sustituidos por la Ley 1755 de 2015'),
    (r'Ley 190 de 1995 .{0,30}vigente', 'Revisar vigencia de la Ley 190/1995 citada como vigente'),
    # Solo cuando el sujeto es la Defensoría: «la PGN ejerce la suprema
    # dirección del Ministerio Público» es el art. 275 CP y es correcto.
    (r'(?:Defensor[íi]a|Defensor del Pueblo)[^.;]{0,170}bajo la suprema direcci[óo]n'
     r'|bajo la suprema direcci[óo]n[^.;]{0,170}(?:Defensor[íi]a|Defensor del Pueblo)'
     r'|todas act[úu]an bajo la suprema direcci[óo]n', 'El A.L. 02 de 2015 reformó el art. 281 CP: el Defensor del Pueblo ejerce sus funciones de manera autónoma y es elegido por la Cámara de Representantes de terna del Presidente; la fórmula "bajo la suprema dirección del Procurador General" ya no está vigente para la Defensoría'),
    (r'Defensor(?:ía)? del Pueblo[^.;]{0,80}(?:elegid[oa]|elige)[^.;]{0,40}Senado', 'Desde el A.L. 02 de 2015 el Defensor del Pueblo lo elige la Cámara de Representantes, no el Senado'),
]
# Marcadores de que la guía ACLARA la vigencia de la norma que cita, o de que
# la cita como la CREENCIA DE UN PERSONAJE del caso para corregirla después.
# Lo segundo hace falta porque un caso bien escrito pone el error en boca de
# un compañero («estudia con un material que cita la Ley 734»), y la
# aclaración vive en las opciones, fuera de la ventana de 120 caracteres.
ACLARA = re.compile(r'(?i)derog|sustitu|reemplaz|compilad|anterior|antigu|ya no|hoy|'
                   r'dej[óo] de|antes de|antes regía|históric|recopil|durante años|'
                   r'giró en torno|distractor|vigente hasta|régimen previo|transici|'
                   r'material que cita|cuadernillo|sostiene que|afirma que|cree que|'
                   r'un compañero|le dice que|insiste en que|est[áa] estudiando|'
                   r'estudia con|circula entre|memorizaron|ha o[íi]do')

def lint_normas(s):
    plano = txt(s); out = []
    for pat, nota in NORMAS:
        for m in re.finditer(pat, plano):
            frag = plano[max(0, m.start()-120):m.end()+120]
            if not ACLARA.search(frag):
                out.append((nota, plano[max(0, m.start()-70):m.end()+50]))
    return out

# ---------------------------------------------------------------- guía
def auditar_html(path, duenos, dias, es_sim=False):
    s = open(path, encoding='utf-8').read()
    if path.startswith('bases/'):   # medir como quedará instanciada (largo típico de la identidad)
        for a_, b_ in (('{{CARGO}}', 'Profesional Universitario'), ('{{COD}}', '9XX-99'), ('{{CONV}}', '999-2026'), ('{{DIA}}', '9'), ('{{GUIA}}', 'BASE-XX-01')):
            s = s.replace(a_, b_)
    R = {'archivo': path, 'duenos': duenos, 'dias': sorted(set(dias)), 'hallazgos': []}
    H = R['hallazgos']
    def add(sev, cat, msg): H.append({'sev': sev, 'cat': cat, 'msg': msg})

    # estructura
    for tag in ['section', 'main', 'div', 'table', 'details']:
        o = len(re.findall(r'<' + tag + r'[ >]', s)); c = s.count('</' + tag + '>')
        if o != c: add('CRITICO', 'html', f'<{tag}> desbalanceado {o}/{c}')
    m = re.search(r'<section class="section[^"]*" data-sec="2">(.*?)</section>', s, re.S)
    dev = m.group(1) if m else ''
    R['palabras'] = len(txt(dev).split())
    tipo = 'sim' if es_sim else ('intro' if '/INTRO' in path else ('ent' if '/ENT-' in path else 'guia'))
    if '{{' in s and not dias and not es_sim and tipo == 'guia':
        pass
    R['tipo'] = tipo
    if tipo == 'guia':
        if R['palabras'] < 10000: add('ALTO' if R['palabras'] >= 7000 else 'CRITICO', 'contenido', f"Desarrollo con {R['palabras']} palabras (mín. 10.000)")
        k = {'tablas': dev.count('<table'), 'practica': dev.count('class="practica"') + dev.count('class="caso"'),
             'acordeon': len(re.findall(r'<details', dev)), 'ojo': len(re.findall(r'class="(?:[a-z-]+ )*ojo(?: [a-z-]+)*"', dev)), 'flujo': dev.count('class="flujo"'),
             'checkpoint': s.count('class="checkpoint"'), 'mark': dev.count('<mark>'),
             'modulos': len(re.findall(r'<h[34][ >]', dev))}
        R['interactividad'] = k
        if k['checkpoint'] < 3: add('ALTO', 'interactividad', f"solo {k['checkpoint']} checkpoints (mín. 3)")
        if k['practica'] < 3: add('MEDIO', 'interactividad', f"solo {k['practica']} ejemplos 'En la práctica'")
        if k['tablas'] < 3: add('MEDIO', 'interactividad', f"solo {k['tablas']} tablas")
        if k['acordeon'] < 2: add('MEDIO', 'interactividad', f"solo {k['acordeon']} acordeones")
        if k['ojo'] < 2: add('MEDIO', 'interactividad', f"solo {k['ojo']} 'Ojo en la prueba'")
        if 'Idea clave' not in s: add('ALTO', 'cierre', "falta box 'Idea clave'")
        if 'Frase para recordar' not in s: add('ALTO', 'cierre', "falta '⚡ Frase para recordar'")
        if 'class="fuentes"' not in s: add('ALTO', 'cierre', "falta bloque .fuentes")
        nl = len(re.findall(r'target="_blank"', s))
        if nl < 2: add('ALTO', 'cierre', f"solo {nl} enlaces a normas (target=_blank)")
    if 'id="readbar"' not in s and tipo != 'sim': add('MEDIO', 'diseño', 'falta barra de progreso #readbar')
    # día
    if dias:
        for d in sorted(set(dias)):
            D = f'Día {d}'
            # El total de días lo fija el plan, no este auditor: los cursos con 14
            # guías funcionales van a 23 días. La coherencia del total la revisa
            # scripts/auditar-plan-dias.py.
            okb = re.search(r'📅 ' + D + r' de \d+', s); okf = re.search(r'Finalizar ' + D + r'\s*<', s)
            okk = re.search(r'kicker[^>]*>\s*(?:🎯\s*)?' + D + r'\b', s)
            if es_sim:
                # un simulacro no tiene botón «Finalizar Día N» ni el kicker de una guía:
                # se le exige la insignia del día y que el kicker lo mencione
                falt = [n for n, v in (('insignia', okb), ('kicker', okk)) if not v]
            else:
                falt = [n for n, v in (('insignia', okb), ('botón Finalizar', okf), ('kicker', okk)) if not v]
            if falt: add('ALTO', 'día', f"{D}: falta/incoherente en {', '.join(falt)}")
        otros = set(int(x) for x in re.findall(r'Finalizar Día (\d+)', s)) | set(int(x) for x in re.findall(r'📅 Día (\d+) de \d+', s))
        if otros - set(dias): add('CRITICO', 'día', f"muestra días ajenos {sorted(otros - set(dias))} (plan: {sorted(set(dias))})")
    # preguntas
    Q, fmt = preguntas(s); R['formato'] = fmt; R['npreg'] = len(Q)
    if tipo != 'intro':
        if not Q and tipo != 'ent': add('CRITICO', 'preguntas', 'no se detectó mini-simulacro')
        elif tipo == 'guia' and len(Q) < 8: add('ALTO', 'preguntas', f'solo {len(Q)} preguntas en el mini-simulacro')
    if Q:
        ctx = [len(q['ctx']) for q in Q]; ops = [len(o) for q in Q for o in q['ops']]
        R['ctx_min'] = min(ctx); R['op_min'] = min(ops) if ops else 0
        R['dist'] = ''.join('ABCD'[q['c']] if 0 <= q['c'] < 4 else '?' for q in Q)
        cortos = [i+1 for i, q in enumerate(Q) if len(q['ctx']) < 450]
        if cortos: add('ALTO', 'preguntas', f"{len(cortos)} preguntas con caso <450 car.: {cortos[:12]}")
        # El enunciado tiene que decir desde qué papel se pregunta y qué hechos
        # del caso son decisivos. «¿Qué debe hacer?» (16 caracteres) no es una
        # pregunta de juicio situacional: se puede contestar sin leer el caso.
        # Pero una pregunta corta después de un caso extenso NO es telegráfica:
        # «¿Es correcta esa interpretación?» tras 600 caracteres de situación es
        # exactamente como pregunta la prueba. Lo que delata una pregunta pobre
        # es que ni el caso ni la pregunta den en qué pensar, así que se exigen
        # las dos cosas; medir solo la pregunta señalaba 157 preguntas buenas y
        # escondía las pocas que de verdad no plantean nada.
        tele = [i+1 for i, q in enumerate(Q)
                if q.get('ask') and len(q['ask']) < 90
                and len(q['ctx']) - len(q['ask']) < 420]
        if tele: add('ALTO', 'preguntas',
                     f"{len(tele)} preguntas sin nada que pensar "
                     f"(enunciado <90 car. y caso <420 car.): {tele[:12]}")
        # El umbral es 1400 y no 1000: el cliente pidió expresamente casos
        # largos que obliguen a pensar, y un caso de mil caracteres son unas
        # ciento setenta palabras, que es el tamaño normal de un juicio
        # situacional. Lo que hay que señalar es el caso inflado, no el rico.
        largos = [i+1 for i, q in enumerate(Q) if len(q['ctx']) > 1400]
        if largos: add('MEDIO', 'preguntas', f"{len(largos)} casos inflados (>1400 car.): {largos[:12]}")
        malos4 = [i+1 for i, q in enumerate(Q) if len(q['ops']) != 4]
        if malos4: add('CRITICO', 'preguntas', f"preguntas sin 4 opciones: {malos4[:12]}")
        oc = [i+1 for i, q in enumerate(Q) if q['ops'] and min(len(o) for o in q['ops']) < 120]
        if oc: add('ALTO', 'preguntas', f"{len(oc)} preguntas con opciones <120 car.: {oc[:12]}")
        dest = []
        for i, q in enumerate(Q):
            if len(q['ops']) == 4 and 0 <= q['c'] < 4:
                L = [len(o) for o in q['ops']]; ot = [l for j, l in enumerate(L) if j != q['c']]
                if L[q['c']] > max(ot) * 1.2: dest.append(i+1)
        if dest: add('ALTO', 'preguntas', f"{len(dest)} preguntas donde la correcta se delata por larga: {dest[:15]}")
        dup = [i+1 for i, q in enumerate(Q) if len(set(q['ops'])) < len(q['ops'])]
        if dup: add('CRITICO', 'preguntas', f"opciones repetidas en: {dup}")
        cnt = collections.Counter(R['dist'])
        if len(Q) >= 8 and max(cnt.values()) > len(Q) * 0.45: add('MEDIO', 'preguntas', f"respuestas concentradas en una letra: {dict(cnt)}")
        nf = nfeedbacks(s)
        if fmt == 'html' and nf is not None and nf != len(Q): add('CRITICO', 'preguntas', f"{len(Q)} preguntas pero {nf} retroalimentaciones")
        if es_sim:
            func = len(Q); lk = len(re.findall(r'(?m)^\s*\{\s*"?comp"?\s*:', s)) or s.count('stmt:') or s.count('"stmt"')
            R['likert'] = lk
            if func < 50: add('CRITICO', 'simulacro', f'solo {func} preguntas funcionales (deben ser 50)')
    # fugas
    for tipo_f, frag in fugas(s, duenos): add('CRITICO', 'fuga', f"{tipo_f}: «…{frag}…»")
    for nota, frag in lint_normas(s): add('ALTO', 'norma', f"{nota}: «…{frag}…»")
    R['avisos_entidad'] = avisos_entidad(s)
    return R

def js_check(path):
    js = '\n'.join(re.findall(r'<script>(.*?)</script>', open(path, encoding='utf-8').read(), re.S))
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f: f.write(js)
    r = subprocess.run(['node', '--check', f.name], capture_output=True, text=True); os.unlink(f.name)
    return r.stderr.strip().split('\n')[0] if r.returncode else None

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan'); ap.add_argument('--archivo'); ap.add_argument('--js', action='store_true')
    ap.add_argument('--salida', default='referencias/pgn/AUDITORIA'); ap.add_argument('--bases', action='store_true')
    a = ap.parse_args()
    planes = cargar_planes(); bib = cargar_biblioteca()
    uso = collections.defaultdict(list)
    for pid, p in planes.items():
        if a.plan and pid != a.plan: continue
        for c, d in p['guias']: uso[c].append((pid, d))
    objetivos = []
    if a.bases:
        import glob as _g
        for p in sorted(_g.glob('bases/pgn/*/*.html')):
            objetivos.append((p, [], [], '/SIM-' in p))
        a.salida = 'referencias/pgn/AUDITORIA-BASES'
    elif a.archivo:
        objetivos.append((a.archivo, [a.plan] if a.plan else [], [], a.archivo.startswith('simulacro/')))
    else:
        for c, L in sorted(uso.items()):
            if c not in bib: print('SIN REGISTRO', c); continue
            objetivos.append((bib[c]['archivo'], sorted({p for p, _ in L}), [d for _, d in L], bib[c]['archivo'].startswith('simulacro/')))
    res = []
    for path, duenos, dias, sim in objetivos:
        if not os.path.exists(path):
            res.append({'archivo': path, 'duenos': duenos, 'hallazgos': [{'sev': 'CRITICO', 'cat': 'archivo', 'msg': 'no existe'}]}); continue
        R = auditar_html(path, duenos, dias, sim)
        e = js_check(path)
        if e: R['hallazgos'].append({'sev': 'CRITICO', 'cat': 'js', 'msg': e})
        res.append(R)
    # salida
    tot = collections.Counter(h['sev'] for r in res for h in r['hallazgos'])
    print(f"Guías auditadas: {len(res)} · CRITICO {tot['CRITICO']} · ALTO {tot['ALTO']} · MEDIO {tot['MEDIO']}")
    limpias = sum(1 for r in res if not any(h['sev'] in ('CRITICO', 'ALTO') for h in r['hallazgos']))
    print(f"Guías sin hallazgos críticos/altos: {limpias}/{len(res)}")
    if a.archivo:
        for h in res[0]['hallazgos']: print(f"  [{h['sev']}] {h['cat']}: {h['msg']}")
        for x in res[0].get('avisos_entidad', [])[:10]: print('  [REVISAR] ', x)
        return 1 if any(h['sev'] in ('CRITICO', 'ALTO') for h in res[0]['hallazgos']) else 0
    json.dump(res, open(a.salida + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 0

if __name__ == '__main__':
    sys.exit(main())
