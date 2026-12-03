# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Anibal Edelberto Amiot
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
from pathlib import Path
import numpy as np,json,csv,itertools
from .verify_general import geometry
R=Path(__file__).resolve().parent
T={(z['sign'],z['row_fold'],z['column_fold']):z for z in json.loads((R/'dictionnaire3-templates.json').read_text())['local_templates']}
def rref(A):
 A=np.array(A,dtype=np.uint8).copy();piv=[];i=0
 for j in range(A.shape[1]):
  cand=np.flatnonzero(A[i:,j])
  if not len(cand):continue
  k=i+int(cand[0]);A[[i,k]]=A[[k,i]]
  for z in np.flatnonzero(A[:,j]):
   if z!=i:A[z]^=A[i]
  piv.append(j);i+=1
  if i==len(A):break
 return A,piv

def matrix(t,sign):
 F=geometry(t,sign);vp=list(zip(*np.where(F==1)));q=len(vp);groups={};rows=[]
 for k,(i,j)in enumerate(vp):groups.setdefault(tuple(sorted((i//3,j//3))),[]).append(k)
 for (a,b),ids in groups.items():
  if a==b:continue
  rho=T[(sign,a%2,b%2)]['pairing_permutation']
  for j in [1,2]:
   row=np.zeros(q,dtype=np.uint8)
   for k in [ids[rho[0]],ids[3],ids[rho[j]],ids[3+j]]:row[k]^=1
   rows.append(row)
 H=np.array(rows,dtype=np.uint8).reshape((-1,q));assert len(rref(H)[1])==t*(t-1)
 Hn=np.vstack([H,np.eye(1,q,dtype=np.uint8)]);rr,piv=rref(Hn);free=[j for j in range(q)if j not in piv];gens=[]
 for j in free:
  v=np.zeros(q,dtype=np.uint8);v[j]=1
  for i,k in enumerate(piv):v[k]=rr[i,j]
  assert not np.any(Hn@v%2);gens.append(v.tolist())
 assert len(gens)==2*t*t+t-1
 return H,Hn,gens

def main():
 reports=[];matrices={}
 for t in [1,3,5,7]:
  for sign in [1,-1]:
   H,Hn,g=matrix(t,sign);key=f't{t}-cross{1 if sign==1 else 3}';matrices[key]={'H':H.tolist(),'H_normalized':Hn.tolist(),'generator_rows_normalized':g}
   reports.append({'order':6*t,'cross':1 if sign==1 else 3,'local_bit_count':3*t*t,'independent_parity_checks':t*(t-1),'unnormalized_dimension':2*t*t+t,'normalized_dimension':len(g),'relative_fraction_in_full_normalized_fibre':f'2^(-{t*(t-1)})'})
 checked=0;fail_regular=0
 if not (R/'table-solutions.csv').exists():raise FileNotFoundError("table-solutions.csv est absent : ce fichier du dossier 47 (une ligne par solution du corpus fini) n'est pas livré avec ce dossier ; placez-le dans "+str(R)+" pour lancer ce script. Voir LISEZMOI.md, section « Dépendance de parites3.py ».")
 for z in csv.DictReader((R/'table-solutions.csv').open()):
  if z['constant_class_cross']!='True':continue
  # Geometry hash identifies the cross independently of group/word.
  import hashlib
  t=int(z['order'])//6;sign=next(s for s in [1,-1]if hashlib.sha256(geometry(t,s).tobytes()).hexdigest()[:24]==z['figure_id']);H,_,_=matrix(t,sign);b=np.array(list(map(int,z['local_bits'])),dtype=np.uint8);passes=not np.any(H@b%2)
  assert passes==(z['all_tiles3_in_dictionary']=='True');checked+=1
  fail_regular+=int(z['family']=='regular'and not passes)
 # All 64 words in each of the eight six-bit templates: parity criterion is exact.
 for key,z in T.items():
  rho=z['pairing_permutation'];valid={tuple(w)for w in z['valid_words']};accepted=set()
  for w in itertools.product([0,1],repeat=6):
   if len({w[3+j]^w[rho[j]]for j in range(3)})==1:accepted.add(w)
  assert accepted==valid
  minimum=min(sum(w)for w in valid if any(w));assert minimum==2
 out={'results':reports,'finite_corpus_membership_comparisons':checked,'all_eight_local_templates_exhaustively_checked':True,'local_offdiagonal_code_length':6,'local_offdiagonal_code_dimension':4,'local_offdiagonal_minimum_distance':2,'global_code_minimum_distance':1,'global_distance_reason':'unconstrained diagonal-block bits remain; normalization removes only one bit','matrix_and_generator':matrices}
 (R/'parites3-resultats.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items()if k!='matrix_and_generator'},indent=2))
if __name__=='__main__':main()
