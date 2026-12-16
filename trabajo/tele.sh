#!/bin/bash
# cuenta enunciados telegráficos por guía del plan, de forma fiable
cd /home/claude/ascenso-publico
python3 - "$1" <<'PY'
import json,sys,importlib.util,os
spec=importlib.util.spec_from_file_location('a','scripts/auditar-pgn.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
plan=sys.argv[1]
cat=json.load(open('biblioteca/biblioteca.json',encoding='utf-8'))['guias']
tot=0
for g in [x for x in cat if x.get('plan')==plan and x.get('archivo') and 'guias/' in x['archivo']]:
    if not os.path.exists(g['archivo']): continue
    Q,_=m.preguntas(open(g['archivo'],encoding='utf-8').read())
    mal=[i+1 for i,q in enumerate(Q) if q.get('ask') and len(q['ask'])<90]
    tot+=len(mal)
    if mal: print(f'  {len(mal):2}  {os.path.basename(g["archivo"])[:46]:48} {mal}')
print(f'TOTAL enunciados telegráficos: {tot}')
PY
