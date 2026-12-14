# SPDX-License-Identifier: AGPL-3.0-only
# Anibal Edelberto Amiot, 2026; mathematical illustration.
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
out=Path(__file__).resolve().parents[1]/'figures'
x=np.linspace(0,np.pi,801)
X,Y=np.meshgrid(x,x)
A=np.cos(2*Y)-np.cos(2*X);D=np.cos(2*X)*np.cos(2*Y)
fig,axs=plt.subplots(1,3,figsize=(9,3.2),layout='constrained')
for ax,F,title in zip(axs,[A,A*D,None],['A: one eigenspace','AD: excluded','Interior crossing of AD']):
    if F is not None:
        ax.pcolormesh(X/np.pi,Y/np.pi,F>0,cmap=ListedColormap(['#fff','#bbb']),shading='auto',rasterized=True)
        # Draw mathematical line sets exactly, rather than sampled zero contours.
        ax.plot([0,1],[0,1],'k',lw=.8);ax.plot([0,1],[1,0],'k',lw=.8)
        if title.startswith('AD'):
            for a in [.25,.75]:ax.axvline(a,color='k',lw=.8);ax.axhline(a,color='k',lw=.8)
        ax.set_xlim(0,1);ax.set_ylim(0,1);ax.set_xlabel('X / pi');ax.set_ylabel('Y / pi')
    else:
        for ang in [0,np.pi/4,np.pi/2]:
            v=np.array([np.cos(ang),np.sin(ang)])
            ax.plot([-v[0],v[0]],[-v[1],v[1]],'k',lw=1)
        ax.text(.52,.15,'45°',fontsize=10);ax.text(.16,.55,'45°',fontsize=10);ax.text(-.62,.38,'90°',fontsize=10)
        ax.set_xlim(-1,1);ax.set_ylim(-1,1);ax.set_axis_off()
    ax.set_aspect('equal');ax.set_title(title,fontsize=10)
fig.savefig(out/'first-depth.png',dpi=240)
fig.savefig(out/'first-depth.pdf')
