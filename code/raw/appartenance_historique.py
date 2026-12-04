# Auteur : Anibal Edelberto Amiot — 3 déc. 2026 — Licence : AGPL-3.0-only.
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
"""Historical UP membership in fixed coordinates. Python 3 + NumPy.
The certificate path is relative to this file, not the process working directory.
"""
from pathlib import Path
import json
import numpy as np
DOC=json.loads((Path(__file__).parent/'classification-code-historique.json').read_text())
S=np.array(DOC['fixed_support'],dtype=bool)
H=np.array(DOC['parity_check'],dtype=np.uint8)
Q0=np.array(DOC['q0'],dtype=np.uint8)
GROUPS=DOC['groups']
def appartient(grid, noms_du_fichier=False):
    """Return membership and a certificate. Input: 12x12 integers V=0,M=1,O=2.
    If noms_du_fichier=False, allow any fixed tint (global tint renaming).
    Spatial translations are not silently applied.
    """
    a=np.asarray(grid)
    if a.shape!=(12,12) or not np.isin(a,[0,1,2]).all():
        return {'appartient':False,'raison':'grille attendue : 12x12 valeurs 0,1,2'}
    fixed=[t for t in range(3) if np.array_equal(a==t,S)]
    if len(fixed)!=1:return {'appartient':False,'raison':'support de teinte fixe different du support historique'}
    fx=fixed[0]
    if noms_du_fichier and fx not in [1,2]:
        return {'appartient':False,'raison':'teinte fixe hors des conventions du fichier de 512 grilles'}
    other=[t for t in range(3) if t!=fx]
    d=(a[~S]==other[1]).astype(np.uint8)^Q0
    syndrome=(H@d)%2
    if syndrome.any():
        return {'appartient':False,'raison':'relations de parite non satisfaites','syndrome_non_nul':np.flatnonzero(syndrome).tolist()}
    w=[int(d[g[0][0]]) for g in GROUPS]
    alpha=int(d[GROUPS[0][1][0]]^d[GROUPS[0][0][0]])
    beta=int(d[GROUPS[0][2][0]]^d[GROUPS[0][0][0]])
    return {'appartient':True,'teinte_fixe':int(fx),'bits_niveaux':w,'alpha':alpha,'beta':beta}
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        obj=json.loads(Path(sys.argv[1]).read_text());g=obj.get('grid',obj) if isinstance(obj,dict) else obj
        print(json.dumps(appartient(g),ensure_ascii=False))
    else:
        B=np.array(DOC['generator'],dtype=np.uint8)
        for n in range(256):
            bits=np.array([(n>>j)&1 for j in range(8)],dtype=np.uint8)
            q=Q0^((bits@B)%2)
            for fx in range(3):
                a=np.full((12,12),fx,dtype=np.uint8);o=[j for j in range(3) if j!=fx];a[~S]=np.array(o)[q]
                assert appartient(a)['appartient']
                assert appartient(a,True)['appartient']==(fx in [1,2])
        bad=json.loads((Path(__file__).parent/'temoin-hors-corpus-historique.json').read_text())
        assert not appartient(bad['grid'])['appartient']
        print('OK : 256 champs normalises x 3 noms de teinte fixe ; convention du fichier 512 ; temoin exterieur rejete.')
