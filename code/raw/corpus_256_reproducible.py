# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
from pathlib import Path
import json,numpy as np,hashlib
from four_axes_functions import binary
ROOT=Path(__file__).resolve().parent;x=json.load(open(ROOT/'data/jeu-unifie-96.json'));lev=np.array(x['layer_of']);full={}
for p in x['plaques']:
 a=full.setdefault((p['famille'],p['couche']),np.full((12,12),255,np.uint8))
 for j,col in enumerate(x['colors']):
  for r,c in p[col+'_positions']:a[r,c]=j
entries=[];keys=set()
for fam in sorted({k[0] for k in full}):
 for word in range(64):
  bits=np.array([(word>>i)&1 for i in range(6)]);g=np.where(bits[lev-1],full[fam,'YANG'],full[fam,'YANG-MUT']).astype(np.uint8)
  assert g.tobytes() not in keys;keys.add(g.tobytes());entries.append({'family':fam,'site_word':word,'bits_level_1_to_6':bits.tolist(),'tricolore':[''.join('VMO'[c] for c in row) for row in g]})
grids=np.array([[['VMO'.index(c) for c in r] for r in e['tricolore']] for e in entries],np.uint8);flags,defined,tri=binary(grids);assert len(entries)==256 and flags.all()
translation={};half={}
for i,(g,e) in enumerate(zip(grids,entries)):
 halfkey=min(g.tobytes(),np.roll(g,(6,6),(0,1)).tobytes());tkey=min(np.roll(g,(r,c),(0,1)).tobytes() for r in range(12) for c in range(12));half.setdefault(halfkey,[]).append(i);translation.setdefault(tkey,[]).append(i);e['binary_144x4_NESW']=tri[i].reshape(144,4).astype(int).tolist()
assert len(half)==128 and len(translation)==64 and all(len(x)==4 for x in translation.values())
obj={'scope':'mathematical reconstruction from the effective reference; no King Wen metadata or site-layout compatibility asserted','word_convention':'site_word=sum(bits[i]*2**i); level 1 is bit 0; 1 selects YANG, 0 YANG-MUT','grids':entries,'half_shift_pairs':list(half.values()),'translation_classes':list(translation.values())};(ROOT/'corpus-256-mathematical.json').write_text(json.dumps(obj,indent=2));print('256 grids, 128 half-shift pairs, 64 full-translation classes; all independent binary checks passed. No King Wen numbering required.')
