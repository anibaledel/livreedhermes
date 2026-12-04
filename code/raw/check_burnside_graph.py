# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,collections
ROOT=Path(__file__).resolve().parent;report=json.load(open(ROOT/'general-results.json'));checked=0
for case in report['burnside']:
 N=case['N'];expected={tuple(t['translation']):t['fixed_fields_id'] for t in case['terms']}
 for tr in expected:
  edges=[[] for _ in range(N*N)]
  for r in range(N):
   for c in range(N):
    i=r*N+c
    for dr,dc,s in [(N//2,N//2,1),(tr[0],tr[1],0)]:
     j=((r+dr)%N)*N+(c+dc)%N;edges[i].append((j,s));edges[j].append((i,s))
  seen={};components=[]
  for i in range(N*N):
   if i in seen:continue
   seen[i]=0;todo=[i];size=0;forced=False
   while todo:
    u=todo.pop();size+=1
    for v,s in edges[u]:
     if v in seen:forced|=seen[v]!=(seen[u]^s)
     else:seen[v]=seen[u]^s;todo.append(v)
   components.append((size,forced))
  target=N*N//3;dp={0:1}
  for size,forced in components:
   new=collections.defaultdict(int)
   for count,value in dp.items():
    if count+size<=target:new[count+size]+=value
    if not forced:new[count]+=2*value
   dp=dict(new)
  assert dp.get(target,0)==expected[tr],(N,tr);checked+=1
print('Independent signed-cell-graph DP agrees with all',checked,'Burnside fixed-field counts.')
(ROOT/'burnside-cross-check.json').write_text(json.dumps({'checked_translation_terms':checked,'agreement':True,'method':'signed-cell-graph component DP, independent of cyclic-order formula'},indent=2))
