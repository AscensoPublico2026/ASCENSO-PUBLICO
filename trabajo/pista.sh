#!/bin/bash
cd /home/claude/ascenso-publico
python3 - "$1" <<'PY'
import json,re,sys,importlib.util,os
spec=importlib.util.spec_from_file_location('a','scripts/auditar-pgn.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ABS=re.compile(r'\b(?:nunca|siempre|jam[áa]s|ning[úu]n|ninguna|ninguno|todos|todas|en ning[úu]n caso|'
               r'en todos los casos|autom[áa]ticamente|sin excepci[oó]n|obligatoriamente|[uú]nicamente|'
               r'[uú]nic[ao]s?|s[oó]lo|solo|[ií]ntegramente|absolut[ao]s?|imposible)\b',re.I)
cat=json.load(open('biblioteca/biblioteca.json',encoding='utf-8'))['guias']
tot=p=lg=0; det={}
for g in [x for x in cat if x.get('plan')==sys.argv[1] and x.get('archivo') and 'guias/' in x['archivo']]:
    if not os.path.exists(g['archivo']): continue
    Q,_=m.preguntas(open(g['archivo'],encoding='utf-8').read()); mal=[]
    for i,q in enumerate(Q,1):
        ops=q['ops']; c=q['c']
        if len(ops)!=4 or not 0<=c<4: continue
        tot+=1
        marc=[j for j,o in enumerate(ops) if ABS.search(o)]
        if marc and c not in marc and len(marc)>=2: p+=1; mal.append(i)
        L=[len(o) for o in ops]; d=max(L[j] for j in range(4) if j!=c)
        if L[c]/d>1.20: lg+=1; print(f'  ¡LARGA! {os.path.basename(g["archivo"])[:40]} P{i}: {L[c]/d:.2f}×')
    if mal: det[os.path.basename(g['archivo'])[:46]]=mal
for k,v in det.items(): print(f'  {len(v):2}  {k:48} {v}')
print(f'revisadas {tot} · con pista de absolutos: {p} · correcta demasiado larga: {lg}')
if tot==0:
    raise SystemExit('ERROR: no se leyó ninguna pregunta. Uso: pista.sh <plan-id>. '
                     'Un auditor que no lee nada no puede informar que todo está bien.')
PY
