#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mide si las preguntas del simulacro exigen pensar o se resuelven de un vistazo.

Las otras auditorías comprueban que el material sea correcto y coherente. Esta
comprueba algo distinto: que la pregunta esté BIEN CONSTRUIDA como prueba. Una
pregunta puede ser impecable jurídicamente y aun así no servir, porque la
respuesta se adivina sin leer el caso.

Estándar que aplica (el de la prueba real de la convocatoria):

  CONTEXTO   Un caso situacional extenso, que describa personas, decisiones en
             tensión y datos que haya que separar de lo accesorio. Mínimo 400
             caracteres; por debajo de 420 no es un caso, es un pretexto.
  ENUNCIADO  Una pregunta larga, que precise qué se pregunta y desde qué papel.
             Mínimo 60 caracteres.
  OPCIONES   Cuatro, homogéneas en extensión y en registro, todas plausibles
             para quien no domina el tema.

Las seis formas en que una opción se delata sin leer el caso, que es lo que
esta auditoría persigue:

  1. LONGITUD     La correcta es notablemente más larga que las demás. Es el
                  delator más común: quien no sabe marca la más elaborada.
  2. DESNIVEL     Una opción es mucho más corta que el resto y se descarta sola.
  3. ABSOLUTOS    «nunca», «siempre», «ningún», «todos», «en ningún caso» casi
                  solo aparecen en los distractores, así que señalan cuáles son.
  4. VAGUEDAD     «todas las anteriores», «ninguna de las anteriores», «A y B».
  5. CALCO        Un distractor no comparte vocabulario con los demás: se ve
                  que es de otro tema y se descarta por ajeno.
  6. SESGO        La correcta cae casi siempre en la misma letra.

Uso:
    python3 scripts/auditar-calidad-simulacro.py <archivo.html> [...]
    python3 scripts/auditar-calidad-simulacro.py --plan <plan-id>
"""
import json, os, re, sys, collections, glob, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
BIB = 'biblioteca/biblioteca.json'

CTX_MIN, CTX_FLOJO = 560, 420
Q_MIN = 60
OP_MIN, OP_MAX = 110, 320
RATIO_OPS = 1.70          # más largo / más corto entre las cuatro
RATIO_CORRECTA = 1.15     # correcta / distractor más largo

ABSOLUTOS = re.compile(
    r'\b(?:nunca|siempre|jam[áa]s|ning[úu]n|ninguna|ninguno|todos|todas|'
    r'cualquier(?:a)?|en ning[úu]n caso|en todos los casos|basta con|'
    r'autom[áa]ticamente|sin excepci[oó]n|obligatoriamente|[uú]nicamente|'
    r'[uú]nic[ao]s?|[ií]ntegramente|de pleno derecho|absolut[ao]s?|'
    r'solo|s[oó]lo|imposible|prohibido absolutamente)\b', re.I)
VAGAS = re.compile(
    r'\b(?:todas las anteriores|ninguna de las anteriores|a y b|b y c|'
    r'ambas son correctas|todas son correctas|ninguna es correcta)\b', re.I)

NOTAS = []

VACIAS = set('''de la el los las un una y o a en que se del al por con para su sus
es son como lo le les no ni si pero ese esa este esta sobre entre desde hasta
cuando donde cual cuales quien mas menos muy ya solo tambien porque segun
puede deben debe ante bajo tras asi aunque sino cada todo toda otro otra'''.split())


def palabras(t):
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return {w for w in re.findall(r'[a-z]{4,}', t) if w not in VACIAS}


def cargar(arch):
    """[(origen, {nivel,tema,ctx,q,ops,correcta,expl})] del simulacro."""
    s = open(arch, encoding='utf-8').read()
    out = []
    m = re.search(r'const\s+preguntas\s*=\s*\[', s)
    if not m:
        print(f'⚠️  {arch}: no se encontró el arreglo «preguntas»')
        return out
    # Se delimita contando corchetes, no con una expresión regular: el arreglo
    # contiene arreglos anidados («ops») y cualquier atajo corta mal. Una
    # auditoría que no puede leer el archivo debe decirlo, no pasar en silencio.
    ini = m.end() - 1
    prof, dentro, esc, fin = 0, False, False, None
    for i in range(ini, len(s)):
        c = s[i]
        if esc:
            esc = False
            continue
        if c == '\\':
            esc = True
            continue
        if c == '"':
            dentro = not dentro
            continue
        if dentro:
            continue
        if c == '[':
            prof += 1
        elif c == ']':
            prof -= 1
            if prof == 0:
                fin = i + 1
                break
    if fin is None:
        print(f'⚠️  {arch}: el arreglo «preguntas» no cierra')
        return out
    try:
        datos = json.loads(s[ini:fin])
    except json.JSONDecodeError as e:
        print(f'⚠️  {arch}: no se pudo leer el arreglo de preguntas ({e})')
        return out
    if not isinstance(datos, list) or not datos:
        print(f'⚠️  {arch}: el arreglo «preguntas» quedó vacío')
        return out
    for i, d in enumerate(datos, 1):
        out.append((f'P{i}', d))
    return out


def revisar(origen, d, hall, arch):
    def mal(sev, msg):
        hall.append((sev, os.path.basename(arch), origen, msg))

    ctx = re.sub(r'\s+', ' ', d.get('ctx', '')).strip()
    q = re.sub(r'\s+', ' ', d.get('q', '')).strip()
    ops = [re.sub(r'\s+', ' ', o).strip() for o in d.get('ops', [])]
    cor = d.get('correcta')

    # --- contexto y enunciado
    if len(ctx) < CTX_FLOJO:
        mal('CRITICO', f'el caso tiene {len(ctx)} caracteres: no plantea una situación ({CTX_MIN} mínimo)')
    elif len(ctx) < CTX_MIN:
        mal('ALTO', f'el caso tiene {len(ctx)} caracteres: corto para obligar a pensar ({CTX_MIN} mínimo)')
    if len(q) < Q_MIN:
        mal('ALTO', f'el enunciado tiene {len(q)} caracteres: demasiado escueto («{q[:60]}»)')

    if len(ops) != 4:
        mal('CRITICO', f'tiene {len(ops)} opciones')
        return
    if not isinstance(cor, int) or not 0 <= cor < 4:
        mal('CRITICO', f'índice de la correcta fuera de rango ({cor!r})')
        return

    # --- extensión de las opciones
    largos = [len(o) for o in ops]
    for i, L in enumerate(largos):
        if L < OP_MIN:
            mal('ALTO', f'la opción {"ABCD"[i]} tiene {L} caracteres: se descarta por escueta')
        elif L > OP_MAX:
            mal('MEDIO', f'la opción {"ABCD"[i]} tiene {L} caracteres: desborda a las demás')
    if min(largos) and max(largos) / min(largos) > RATIO_OPS:
        mal('ALTO', f'desnivel de extensión {max(largos)}/{min(largos)} = '
                    f'{max(largos)/min(largos):.2f}× (máximo {RATIO_OPS}): la más larga canta')
    distr = [L for i, L in enumerate(largos) if i != cor]
    if max(distr) and largos[cor] / max(distr) > RATIO_CORRECTA:
        mal('CRITICO', f'la correcta ({largos[cor]}) es {largos[cor]/max(distr):.2f}× el distractor '
                       f'más largo ({max(distr)}): se adivina sin leer el caso')

    # --- delatores de forma
    abs_d = [i for i, o in enumerate(ops) if ABSOLUTOS.search(o)]
    if abs_d and cor not in abs_d and len(abs_d) >= 2:
        mal('ALTO', 'los absolutos («nunca», «siempre», «únicamente») están solo en los '
                    f'distractores {", ".join("ABCD"[i] for i in abs_d)}: señalan la correcta por descarte')
    for i, o in enumerate(ops):
        if VAGAS.search(o):
            mal('CRITICO', f'la opción {"ABCD"[i]} usa una fórmula vaga («todas las anteriores» o similar)')

    # --- un distractor ajeno al tema se descarta por extraño
    # Un distractor se descarta por ajeno cuando DESTACA frente a las otras
    # tres, no cuando su solapamiento es bajo en términos absolutos: en un
    # juego de opciones sobre instituciones distintas las cuatro comparten
    # poco vocabulario, y marcarlas todas no informa de nada.
    vocab = [palabras(o) for o in ops]
    comps = []
    for i, v in enumerate(vocab):
        otros = set.union(*[w for j, w in enumerate(vocab) if j != i]) if len(vocab) > 1 else set()
        comps.append(len(v & otros) / len(v) if v else 1.0)
    # Se probó esta medida y NO sirve para lo que se quería: al revisar a mano
    # lo que marcaba, resultaron distractores buenos —uno reproducía palabra
    # por palabra la creencia que un personaje del caso sostiene— e incluso
    # señaló la opción CORRECTA de una pregunta. El solapamiento de vocabulario
    # no mide plausibilidad: una opción que defiende otra tesis usa otras
    # palabras, y eso es exactamente lo que debe hacer. Queda como nota
    # informativa, nunca como hallazgo, porque reescribir opciones para
    # satisfacerla empeoraría la prueba. La plausibilidad se revisa a mano.
    for i, c in enumerate(comps):
        resto = sorted(comps[:i] + comps[i + 1:])
        mediana = resto[len(resto) // 2]
        if len(vocab[i]) >= 6 and mediana > 0 and c < mediana * 0.45 and c < 0.15:
            NOTAS.append(f'{origen}: la opción {"ABCD"[i]} comparte el {c:.0%} de su vocabulario '
                         f'frente al {mediana:.0%} de las otras (revisar a mano si es plausible)')
    # Misma medida de solapamiento y misma conclusión que arriba: no distingue
    # un caso decorativo de uno bien escrito cuyas opciones usan otro léxico.
    # Nota informativa, no hallazgo.
    if len(ctx) >= CTX_FLOJO:
        pc = palabras(ctx)
        if pc and len(palabras(' '.join(ops)) & pc) / max(1, len(palabras(' '.join(ops)))) < 0.05:
            NOTAS.append(f'{origen}: las opciones comparten poco léxico con el caso '
                         '(revisar a mano si el caso es decorativo)')


def main():
    args = sys.argv[1:]
    archivos = []
    if '--plan' in args:
        plan = args[args.index('--plan') + 1]
        cat = json.load(open(BIB, encoding='utf-8'))['guias']
        archivos = [g['archivo'] for g in cat
                    if g.get('plan') == plan and g.get('archivo')
                    and 'simulacro' in g['archivo']]
    else:
        for a in args:
            archivos.extend(glob.glob(a))
    if not archivos:
        print('no se encontró ningún simulacro')
        return 1

    hall, total = [], 0
    letras = collections.Counter()
    resumen = []
    for arch in archivos:
        P = cargar(arch)
        total += len(P)
        ctxs, qs = [], []
        for origen, d in P:
            revisar(origen, d, hall, arch)
            letras['ABCD'[d['correcta']] if isinstance(d.get('correcta'), int)
                   and 0 <= d['correcta'] < 4 else '?'] += 1
            ctxs.append(len(re.sub(r'\s+', ' ', d.get('ctx', '')).strip()))
            qs.append(len(re.sub(r'\s+', ' ', d.get('q', '')).strip()))
        if P:
            resumen.append((os.path.basename(arch), len(P),
                            sum(ctxs) // len(ctxs), min(ctxs), sum(qs) // len(qs), min(qs)))

    # sesgo de letra
    if total:
        esperado = total / 4
        for L, n in letras.items():
            if L != '?' and abs(n - esperado) > max(4, esperado * 0.45):
                hall.append(('ALTO', '(conjunto)', '—',
                             f'la correcta cae {n} veces en la letra {L} de {total} preguntas '
                             f'(se esperarían ~{esperado:.0f}): sesgo aprovechable'))

    print(f'{"simulacro":42} {"preg":>5} {"ctx medio":>10} {"ctx mín":>8} {"q medio":>8} {"q mín":>6}')
    for r in resumen:
        print(f'{r[0][:42]:42} {r[1]:>5} {r[2]:>10} {r[3]:>8} {r[4]:>8} {r[5]:>6}')
    print(f'\nreparto de la correcta: ' + ' · '.join(f'{L}={letras[L]}' for L in 'ABCD'))

    sev = collections.Counter(h[0] for h in hall)
    if '--notas' in sys.argv:
        print(f'\nNotas informativas ({len(NOTAS)}), no son hallazgos:')
        for n in NOTAS:
            print(f'  · {n}')
    elif NOTAS:
        print(f'\n({len(NOTAS)} notas informativas de vocabulario; se ven con --notas)')
    print(f'\nPreguntas revisadas: {total} · CRITICO {sev["CRITICO"]} · '
          f'ALTO {sev["ALTO"]} · MEDIO {sev["MEDIO"]}')
    for s_ in ('CRITICO', 'ALTO', 'MEDIO'):
        for h in [x for x in hall if x[0] == s_]:
            print(f'  [{h[0]}] {h[2]}: {h[3]}')
    return 1 if sev['CRITICO'] else 0


if __name__ == '__main__':
    sys.exit(main())
