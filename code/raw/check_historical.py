# SPDX-License-Identifier: AGPL-3.0-only
# Pointwise concordance with the original revision-223 reference and Figure 3.
from pathlib import Path
import json,csv,hashlib
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
refpath=root/'original-rev223/data/referent_256_v3.json';ref=json.loads(refpath.read_text())
generated=json.loads((root/'data/reconstructed-order6-sources.json').read_text())['sources'];lookup={tuple(np.array(s['labels']).ravel()):s for s in generated}
imagepath=root/'figures/figure-3.png';im=np.array(Image.open(imagepath).convert('RGB'));black=(im<5).all(2)
ys=np.flatnonzero(black.sum(1)>im.shape[1]*.8);xs=np.flatnonzero(black.sum(0)>im.shape[0]*.8);x0,x1=int(xs[0]),int(xs[-1]);y0,y1=int(ys[0]),int(ys[-1]);tones=np.array([13,77,166,255]);rows=[]
for f in sorted(ref['forms'],key=lambda f:(f['row'],f['col'])):
 L=np.full((6,6),-1,dtype=np.int8)
 for a,color in enumerate(['bleu','rouge','vert','jaune']):
  for r,c in f[color+'_positions']:L[r,c]=a
 s=lookup[tuple(L.ravel())];gid=s['generated_id'];figure=gid//128;diagonal=gid%2;P=L if diagonal==0 else L[:,::-1];db=[int(P[i,i]==3) for i in range(3)];vb=[]
 for i in range(3):
  j=next(j for j in range(3) if j!=i and ((j-i)%3!=(1 if figure==0 else 2)))
  vb.append(int(P[i,j] in [2,3]))
 # Rebuild from the declared octet, without using the generated ID.
 rebuilt=np.full((6,6),-1,dtype=np.int8);K=np.array([1,0,2,3])
 def put(r,c,w):
  for (u,v),a in zip([(r,c),(r,5-c),(5-r,c),(5-r,5-c)],w):rebuilt[u,v]=a
 for i in range(3):put(i,i,[2+db[i]]*4)
 for i in range(3):
  j=next(j for j in range(3) if j!=i and ((j-i)%3!=(1 if figure==0 else 2)))
  w=([[0,0,2,2],[2,2,0,0]] if db[i] else [[1,1,3,3],[3,3,1,1]])[vb[i]];put(i,j,w);put(j,i,K[np.array(w).reshape(2,2).T.flatten()])
 if diagonal:rebuilt=rebuilt[:,::-1]
 assert np.array_equal(rebuilt,L)
 # Read the atlas's cell centres; its 16 rows/columns contain six cells + unit gaps.
 for i in range(6):
  for j in range(6):
   x=round(x0+(7*f['col']+j+.5)*(x1-x0)/111);y=round(y0+(7*f['row']+i+.5)*(y1-y0)/111);gray=int(im[y,x,0]);a=int(np.abs(tones-gray).argmin());assert gray==int(tones[a]) and a==int(L[i,j])
 octet=[figure,diagonal,*db,*vb]
 rows.append({'figure3_row':f['row']+1,'figure3_column':f['col']+1,'historical_row_zero_based':f['row'],'historical_column_zero_based':f['col'],'historical_id':f['id'],'generated_id':gid,'figure_bit':figure,'reflection_bit':diagonal,'d0':db[0],'d1':db[1],'d2':db[2],'v0':vb[0],'v1':vb[1],'v2':vb[2],'octet':''.join(map(str,octet)),'values_sha256':hashlib.sha256(np.array(s['values'],dtype='<i2').tobytes()).hexdigest()})
assert len(rows)==256 and len({r['generated_id'] for r in rows})==256 and len({r['octet'] for r in rows})==256
out=root/'data/figure3-concordance.csv'
with out.open('w',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
report={'historical_sources_matched':256,'pointwise_label_comparisons':9216,'atlas_cell_centres_matched':9216,'octets_reconstructing_exact_sources':256,'row_column_convention':'Figure 3 uses 1..16; original JSON uses 0..15','historical_reference_sha256':hashlib.sha256(refpath.read_bytes()).hexdigest(),'atlas_sha256':hashlib.sha256(imagepath.read_bytes()).hexdigest(),'octet_order':['figure','reflection','d0','d1','d2','v0','v1','v2'],'diagonal_convention':'0 principal, 1 secondary obtained by left-right reflection','antipodal_bits':'0 V, 1 J','vertical_bits':'for a principal representative: bit 0 BBVV or RRJJ; bit 1 VVBB or JJRR; choose the pair cancelling the corresponding d orbit'}
(root/'reports/historical-concordance.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
