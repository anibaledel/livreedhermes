# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
from pathlib import Path
import json,html,subprocess
import numpy as np
from appartenance_historique import appartient
z=json.load(open('classification-code-historique.json'));S=np.array(z['fixed_support'],bool);q0=np.array(z['q0'],np.uint8);B=np.array(z['generator'],np.uint8)
def grid(q):
 a=np.full((12,12),2,np.uint8);a[~S]=q;return a
ref=grid(q0);bad=np.array(json.load(open('temoin-hors-corpus-historique.json'))['grid'])
rng=np.random.default_rng(20261203);general=ref.copy();done=set()
for r,c in zip(*np.where(~S)):
 if (r,c) in done:continue
 rr,cc=(r+6)%12,(c+6)%12;b=int(rng.integers(2));general[r,c]=b;general[rr,cc]=1-b;done|={(r,c),(rr,cc)}
assert not appartient(general)['appartient']
def valid(a):
 assert [int((a==t).sum()) for t in range(3)]==[48]*3
 assert np.array_equal(np.roll(a,(6,6),(0,1)),np.array([1,0,2])[a])
 assert np.array_equal(a==2,S)
for a in [ref,bad,general]:valid(a)
P=['#773388','#d41a70','#eea124']
def start(w,h):return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="white"/>']
def txt(o,t,x,y,n=18):o.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="black">{html.escape(t)}</text>')
def cells(o,a,x,y,step=10,repeat=1,changes=None):
 for r in range(12*repeat):
  for c in range(12*repeat):
   o.append(f'<rect x="{x+c*step}" y="{y+r*step}" width="{step}" height="{step}" fill="{P[a[r%12,c%12]]}"/>')
   if changes is not None and changes[r%12,c%12]:
    o.append(f'<rect x="{x+c*step+.9}" y="{y+r*step+.9}" width="{step-1.8}" height="{step-1.8}" fill="none" stroke="black" stroke-width="1.4"/>')
 for k in range(repeat+1):
  o.append(f'<path d="M{x+k*12*step},{y}v{12*repeat*step} M{x},{y+k*12*step}h{12*repeat*step}" fill="none" stroke="black" stroke-width="1"/>')
def save(o,name):
 o.append('</svg>');Path(name+'.svg').write_text(''.join(o));subprocess.run(['inkscape',name+'.svg','--export-type=png','--export-filename='+name+'.png'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
o=start(1200,520)
for j,(title,a) in enumerate([('Grammaire historique',ref),('Échange de deux cellules',bad),('Orientations indépendantes',general)]):
 x=20+j*395;txt(o,title,x,30,21);cells(o,a,x,55,10,3,changes=(a!=ref) if j==1 else None)
 txt(o,'Dans la grammaire' if j==0 else 'Hors grammaire à coordonnées fixées',x,447,17)
 txt(o,'48 V, 48 M, 48 O ; même support O',x,475,16)
txt(o,'Répétitions 3 × 3 ; limites des cellules de période en noir. Les six cases encadrées répètent les deux modifications.',20,510,17)
# Correct repeated witness count: 2 changes x 9 tiles.
o[-1]=o[-1].replace('Les six cases encadrées','Les cases encadrées')
save(o,'figure-comparaison-trois-motifs')
o=start(1050,1220)
entries=[('Référence : tous les bits à zéro',ref,None)]
for i in range(8):
 a=grid(q0^B[i]);valid(a);assert appartient(a)['appartient'];d=int((a!=ref).sum());assert d==(16 if i<6 else 48)
 label=f'w{i+1} : 16 cellules échangées' if i<6 else ('α : 48 cellules échangées' if i==6 else 'β : 48 cellules échangées')
 entries.append((label,a,a!=ref))
for i,(label,a,ch) in enumerate(entries):
 x=25+(i%3)*345;y=35+(i//3)*385;txt(o,label,x,y,18);cells(o,a,x,y+25,24,changes=ch)
 txt(o,'Support O conservé ; 48 / 48 / 48',x,y+340,15)
txt(o,'Chaque panneau active un seul paramètre depuis la référence. Contours noirs : cellules modifiées.',25,1190,17)
save(o,'figure-huit-parametres')
data={'seed':20261203,'reference':ref.tolist(),'two_cell_witness':bad.tolist(),'independent_example':general.tolist(),'basis_effects':[int(x.sum()) for x in B],'membership':[appartient(a) for a in [ref,bad,general]],'parameters':[{'parameter':('w'+str(i+1) if i<6 else ['alpha','beta'][i-6]),'grid':grid(q0^B[i]).tolist(),'changed_cells':int(B[i].sum())} for i in range(8)]}
Path('planches-unified-patterns-v0.14.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
print('Trois champs vérifiés ; huit effets :',data['basis_effects'])
