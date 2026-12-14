# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026. Mathematical illustration; AI-assisted implementation.
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
out=Path(__file__).resolve().parents[1]/'figures'
x=(np.arange(601)+.5)/601
X,Y=np.meshgrid(x,x)
def of(p,k):return (np.sin(p*np.pi*X)*np.sin(p*np.pi*Y) if k=='s' else np.cos(p*np.pi*X)*np.cos(p*np.pi*Y))
def df(d,k):return (np.sin(d*np.pi*(X+Y))*np.sin(d*np.pi*(Y-X)) if k=='s' else np.cos(d*np.pi*(X+Y))*np.cos(d*np.pi*(Y-X)))
def diag_line(ax,c,summed):
    pts=[]
    for u in [0.,1.]:
        v=c-u if summed else c+u
        if 0<=v<=1:pts.append((u,v))
    for v in [0.,1.]:
        u=c-v if summed else v-c
        if 0<=u<=1:pts.append((u,v))
    pts=list(dict.fromkeys(pts))
    if len(pts)>=2:ax.plot([pts[0][0],pts[-1][0]],[pts[0][1],pts[-1][1]],'k',lw=.55)
def lines(ax,p,ok,d,dk,irregular=False):
    if p:
        vals=[(k+(0 if ok=='s' else .5))/p for k in range(p+1)]
        for v in vals:
            if 0<v<1:ax.axvline(v,color='k',lw=.55);ax.axhline(v,color='k',lw=.55)
    if irregular:
        for v in [1/12,5/12,7/12,11/12]:ax.axvline(v,color='k',lw=.55);ax.axhline(v,color='k',lw=.55)
    if d:
        for k in range(-2*d,2*d+1):
            c=(k+(0 if dk=='s' else .5))/d
            if 0<c<2:diag_line(ax,c,True)
            if -1<c<1:diag_line(ax,c,False)
examples=[(2,'s',None,None,r'(a) $O_s(2)$, $K=8$'),(4,'c',None,None,r'(b) $O_c(4)$, $K=32$'),
 (None,None,3,'s',r'(c) $D_s(3)$, $K=36$'),(None,None,2,'c',r'(d) $D_c(2)$, $K=16$'),
 (2,'s',1,'c',r'(e) $O_s(2)D_c(1)$'+'\n'+r'$K=20$'),(4,'c',4,'s',r'(f) $O_c(4)D_s(4)$'+'\n'+r'$K=160$'),
 (None,None,None,None,'(g) Irregular spacing\nexcluded'),(2,'c',1,'s','(h) Unequal crossing\nexcluded')]
# Check that the six illustrated parameter choices occur in the exact certificate list.
cert=json.loads((out.parent/'checks/certificates-period12.json').read_text())['certificates']
for p,ok,d,dk,_ in examples[:6]:
    assert any(c['p']==p and c['orthogonal_type']==ok and c['d']==d and c['diagonal_type']==dk for c in cert)
assert not any(c['p']==2 and c['orthogonal_type']=='c' and c['d']==1 and c['diagonal_type']=='s' for c in cert)
fig,axs=plt.subplots(2,4,figsize=(10.8,6.1),layout='constrained')
for ax,(p,ok,d,dk,title) in zip(axs.flat,examples):
    F=np.ones_like(X)
    if p:F*=of(p,ok)
    if d:F*=df(d,dk)
    irregular=title.startswith('(g)')
    if irregular:F=(np.cos(4*np.pi*X)-.5)*(np.cos(4*np.pi*Y)-.5)
    ax.pcolormesh(X,Y,F>0,cmap=ListedColormap(['white','#b5b5b5']),shading='auto',rasterized=True)
    lines(ax,p,ok,d,dk,irregular)
    ax.set(xlim=(0,1),ylim=(0,1),aspect='equal',xticks=[0,.5,1],yticks=[0,.5,1])
    ax.tick_params(labelsize=8);ax.set_title(title,fontsize=10)
fig.savefig(out/'period12-examples.png',dpi=240)
fig.savefig(out/'period12-examples.pdf')
