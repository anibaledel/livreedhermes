#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
"""
chladni_aplats_v2.py — l'étape 5 du prompt 322 refaite avec la définition exacte des aplats de la note
« Chladni expanded note v2.16 » (dépôt 10.5281/zenodo.24631961 ; prompt 323). Lecture seule ; aucun sens
n'est attribué aux motifs.

Définitions (sections de la note, version 2.16) :
  §4.1 Théorème 2, §4.2 Théorème 3, §4.3 : modes propres de la plaque de côté 12 à bords guidés
      cos(mπx/12)cos(nπy/12) (m, n ≥ 0) ou simplement appuyés sin(mπx/12)sin(nπy/12) (m, n ≥ 1) ;
      sous-espace propre m² + n² = K ; combinaisons dégénérées (cos·cos ± permuté, sin·sin ± permuté).
      Le produit φ(x)φ(y) n'a de lignes de niveau droites qu'à zéro (§4.3) : il n'est pas traité comme un aplat droit
      (il n'entre ici que par ses lignes nodales, comme tout mode, sans autre prétention).
  §4.6 Théorème 5 : les onze accords T0 (ya, ay, yi, iy, yaay, yayi, ayyi, yiiy, yaayyi, yaayiy, yaayyiiy) sont
      exactement des motifs de signe de modes explicites (table du §4.6), sur un seul cercle m² + n² = K.
  §3.1, §3.6 (présent dans la note sous « Which drawings a plate can show », §3.7 de la version 2.16) :
      127 = 2⁷ − 1 unions de niveaux complets des sept générateurs diagonaux.
  §4 intro : règle de parité — une région est sombre selon la parité du nombre de bandes d'axes qui la séparent
      d'une référence ; XOR sur les SYSTÈMES de bandes (dédoublonnés), pas sur la liste des droites
      (scripts/regle_parite.py du dépôt de la note).
Échantillonnage : centres des 144 cases du 12×12 (x = c + ½, y = r + ½), car les trois formes sont des masques de
cases. Les cases dont le centre est sur une ligne nodale sont dites NODALES et sont traitées explicitement :
  « strict »  : un aplat n'est comparé strictement que s'il n'a AUCUNE case nodale ;
  « joker »   : sinon, les cases nodales sont des jokers (elles ne comptent ni pour ni contre) ; on donne leur nombre.
Les aplats comparés à une forme F : A = F, A = complément(F), A = σF, A = σ·complément(F).
La distance est le nombre de cases non nodales où A et la cible diffèrent.

Usage : python3 tools/chladni_aplats_v2.py [--verifie | --ecrire | --planches]
"""
import io
import itertools
import json
import math
import os
import sys
from contextlib import redirect_stdout

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import triskele_cubes as TK  # noqa: E402

N = 12
FORMES = TK.FORMES
NOM = TK.NOM
DONNEES = os.path.join(RACINE, 'data', 'chladni-v2.16')
SORTIE = os.path.join(RACINE, 'docs', 'triskele-cubes-chladni-v2-sortie.txt')
KMAX = 40
SEUIL = 6

_X1 = (np.arange(N) + .5)[None, :].repeat(N, 0)      # x = c + ½ (colonne)
_Y1 = (np.arange(N) + .5)[:, None].repeat(N, 1)      # y = r + ½ (ligne)
_OFFS = [(1 / 6, -1 / 3), (1 / 3, -1 / 6), (1 / 3, 1 / 6), (1 / 6, 1 / 3), (-1 / 6, 1 / 3), (-1 / 3, 1 / 6), (-1 / 3, -1 / 6), (-1 / 6, -1 / 3)]
# C8 : les 8 triangles de chaque case (barycentres), comme pts_C8 de la note ; l'ordre est (case, triangle)
_X8 = np.array([[_X1[r, c] + dx for dx, dy in _OFFS] for r in range(N) for c in range(N)])
_Y8 = np.array([[_Y1[r, c] + dy for dx, dy in _OFFS] for r in range(N) for c in range(N)])
ECH = {'C1': (_X1, _Y1), 'C8': (_X8, _Y8)}
XS, YS = ECH['C1']


def echantillon(nom):
    global XS, YS
    XS, YS = ECH[nom]


# ── la règle de parité (scripts/regle_parite.py de la note) ─────────────────
def cle(nature, ecart):
    if nature in ('H', 'V'):
        u = 6 + ecart
    elif nature == 'D+':
        u = 12 + 2 * ecart
    else:
        u = 2 * ecart
    return (nature, round(u % 12, 6))


def u_de(nature, x, y):
    return y if nature == 'H' else x if nature == 'V' else (x + y if nature == 'D+' else y - x)


def masque_cle(k):
    """(parité, nodale) d'un système de bandes (nature, c) sur les 144 centres."""
    nat, c = k
    u = u_de(nat, XS, YS)
    par = (np.floor((u - c) / 12.0).astype(int) & 1).astype(np.uint8)
    nod = (np.abs(((u - c) + 6) % 12 - 6) < 1e-9)
    return par.ravel(), nod.ravel()          # (cases,) en C1, (cases × 8 triangles) à plat en C8


def charge_donnees():
    gens = json.load(open(os.path.join(DONNEES, 'generateurs_v2.json'), encoding='utf-8'))
    cat = json.load(open(os.path.join(DONNEES, 'catalogue-axes.json'), encoding='utf-8'))
    G = {g['id']: {cle(n, e) for n, e in g['lines']} for g in gens['generators']}
    F = {nom: {cle(a['nature'], a['ecart']) for a in v} for nom, v in cat['familles'].items()}
    return gens, G, F


def matrice_unions(ensembles):
    """Pour chaque union non vide d'ensembles de clés : (parités, nodales), par XOR sur les clés dédoublonnées."""
    noms = list(ensembles)
    cles = sorted({k for s in ensembles.values() for k in s})
    idx = {k: i for i, k in enumerate(cles)}
    P = np.array([masque_cle(k)[0] for k in cles], dtype=np.int32)
    Z = np.array([masque_cle(k)[1] for k in cles], dtype=np.int32)
    inc = np.zeros((len(noms), len(cles)), dtype=np.int32)
    for i, nm in enumerate(noms):
        for k in ensembles[nm]:
            inc[i, idx[k]] = 1
    n = len(noms)
    codes = np.arange(1, 1 << n)
    bits = ((codes[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int32)       # (unions, n)
    K = (bits @ inc > 0).astype(np.int32)                                           # clés présentes
    par = ((K @ P) % 2).astype(np.uint8)
    nod = (K @ Z) > 0
    return noms, codes, par, nod, len(cles)


# ── les cibles : 64 carrés × 3 formes × 4 relations ─────────────────────────
RELATIONS = ('F', '~F', 'σF', 'σ~F')


def cibles(C, rep=1):
    """Cibles : chaque case répétée rep fois (rep = 8 : la forme relevée sur les 8 triangles de ses cases)."""
    T, etiq = [], []
    for ci, c in enumerate(C):
        for X in FORMES:
            m = c['M'][X]
            for nom, t in (('F', m), ('~F', ~m), ('σF', TK.sigma(m)), ('σ~F', TK.sigma(~m))):
                T.append(np.repeat(t.ravel().astype(np.int32), rep))
                etiq.append((X, ci, nom))
    return np.array(T), etiq


def distances(par, nod, T):
    """D[a, t] = nombre de cases non nodales de a où par ≠ T[t]."""
    V = (~nod).astype(np.float32)
    A = par.astype(np.float32)
    VA = V * A
    Tf = T.astype(np.float32)
    D = VA.sum(1)[:, None] + V @ Tf.T - 2 * VA @ Tf.T
    return np.rint(D).astype(np.int32)


# ── les ensembles d'aplats ──────────────────────────────────────────────────
def mode_signes(f):
    """Signe d'un mode aux 144 centres : (parité 1 si W<0, nodale si |W| < 1e-9)."""
    w = f(XS, YS)
    return (w < -1e-9).astype(np.uint8).ravel(), (np.abs(w) < 1e-9).ravel()


def cc(m, Z):
    return np.cos(m * np.pi * Z / 12)


def ss(m, Z):
    return np.sin(m * np.pi * Z / 12)


CHORDS = [  # (accord, représentant de la table du §4.6, K) ; coefficient scalaire sans effet sur le signe
    ('ya', ('G', 'D', 0, 2), 4), ('ay', ('G', 'S', 0, 2), 4), ('yi', ('S', 'S', 2, 2), 8), ('iy', ('G', 'S', 2, 2), 8),
    ('yaay', ('G', 'D', 0, 4), 16), ('yayi', ('S', 'D', 2, 4), 20), ('ayyi', ('S', 'S', 2, 4), 20),
    ('yiiy', ('S', 'S', 4, 4), 32), ('yaayyi', ('S', 'D', 2, 6), 40), ('yaayiy', ('G', 'D', 2, 6), 40),
    ('yaayyiiy', ('S', 'D', 4, 8), 80)]


def formule(typ, signe, m, n):
    base = cc if typ == 'G' else ss
    if signe == 'S':
        return lambda x, y: base(m, x) * base(n, y) + base(n, x) * base(m, y)
    return lambda x, y: base(m, x) * base(n, y) - base(n, x) * base(m, y)


def ensemble_127(G):
    diag = [g for g in sorted(G) if g.startswith('L')]
    return diag


def construire(C, rep):
    gens, G, FAMS = charge_donnees()
    T, etiq = cibles(C, rep)
    ens = {}
    # (a) 127 unions des sept générateurs diagonaux
    diag = {g: G[g] for g in sorted(G) if g.startswith('L')}
    noms, codes, par, nod, nk = matrice_unions(diag)
    ens['(a) 127 unions de niveaux diagonaux complets (parité)'] = (par, nod, [' + '.join(noms[i] for i in range(len(noms)) if c >> i & 1) for c in codes])
    # (b) les onze accords T0 : motif de signe du mode de la table, avec K
    P, Z, lab = [], [], []
    for nom, (typ, sg, m, n), K in CHORDS:
        p, z = mode_signes(formule(typ, sg, m, n))
        P.append(p), Z.append(z), lab.append(f'{nom} : {"guidé" if typ == "G" else "appuyé"} {typ}{sg}({m},{n}) K={K}')
    ens['(b) les onze accords T0 (Théorème 5, signes des modes de la table)'] = (np.array(P), np.array(Z), lab)
    # (c) sous-espaces propres K ≤ 40 : combinaisons à coefficients 0/±1, cos·cos (guidé) et sin·sin (appuyé)
    for typ, nomtyp, mmin in (('G', 'guidé', 0), ('S', 'appuyé', 1)):
        P, Z, lab = [], [], []
        base = cc if typ == 'G' else ss
        for K in range(1, KMAX + 1):
            reps = [(m, n) for m in range(mmin, 7) for n in range(m, 7) if m * m + n * n == K]
            fns = []
            for m, n in reps:
                fns.append(((m, n), lambda x, y, m=m, n=n: base(m, x) * base(n, y)))
                if m != n:
                    fns.append(((n, m), lambda x, y, m=m, n=n: base(n, x) * base(m, y)))
            if not fns:
                continue
            for coef in itertools.product((-1, 0, 1), repeat=len(fns)):
                nz = [c for c in coef if c]
                if not nz or nz[0] != 1:
                    continue
                p, z = mode_signes(lambda x, y, coef=coef, fns=fns: sum(c * f(x, y) for c, (_, f) in zip(coef, fns)))
                P.append(p), Z.append(z)
                lab.append(f'{nomtyp} K={K} ' + ' '.join(f'{"+" if c > 0 else "−"}{base.__name__[0]}{mn[0]}{mn[1]}' for c, (mn, _) in zip(coef, fns) if c))
        ens[f'(c) sous-espaces propres K ≤ {KMAX}, {nomtyp} (coefficients 0/±1)'] = (np.array(P), np.array(Z), lab)
    # (d) toutes les unions des quinze générateurs de la seconde découpe ; (e) des seize familles de la première
    noms, codes, par, nod, nk = matrice_unions(G)
    ens['(d) 32 767 unions des 15 générateurs (seconde découpe, parité)'] = (par, nod, [' + '.join(noms[i] for i in range(len(noms)) if c >> i & 1) for c in codes])
    noms, codes, par, nod, nk = matrice_unions(FAMS)
    ens['(e) 65 535 unions des 16 familles (première découpe, parité)'] = (par, nod, [' + '.join(noms[i] for i in range(len(noms)) if c >> i & 1) for c in codes])
    return gens, G, FAMS, T, etiq, ens


def verif_accords(gens, G):
    """Le motif de signe de chaque accord = la figure de parité de l'union de ses générateurs (aux centres, joker sur les cases nodales)."""
    base = {'ya': 'L0', 'ay': 'L180', 'yi': 'YI6', 'iy': 'IY6'}
    print('-- contrôle interne : motif de signe du mode de la table = figure de parité de l\'accord (centres des cases, ± complément)')
    for fam in gens['families15']:
        mode = [c for c in CHORDS if c[0] == fam['name']]
        cles = set().union(*[G[g] for g in fam['generators']])
        par = 0
        nod = False
        for k in cles:
            p, z = masque_cle(k)
            par = par ^ p
            nod = nod | z
        if not mode:
            print(f'   {fam["name"]:9s} : pas de mode dans la table (accord exclu par le Théorème 6)')
            continue
        _, (typ, sg, m, n), K = mode[0]
        p2, z2 = mode_signes(formule(typ, sg, m, n))
        v = ~(nod | z2)
        d = int(((par ^ p2) & v).sum())
        dc = int((((1 - par) ^ p2) & v).sum())
        print(f'   {fam["name"]:9s} K={K:3d} : cases nodales {int((nod | z2).sum()):3d} ; écart {min(d, dc)} case(s) sur {int(v.sum())}')


def bilan(C, ech, rep, titre, joker):
    echantillon(ech)
    gens, G, FAMS, T, etiq, ens = construire(C, rep)
    print(f'##### {titre}')
    print(f'cibles : {len(T)} = 64 carrés × 3 formes × 4 relations {RELATIONS}, chaque case relevée sur {rep} point(s) d\'échantillon')
    if ech == 'C1':
        verif_accords(gens, G)
    print()
    for nom, (par, nod, lab) in ens.items():
        D = distances(par, nod, T)
        strict = (~nod).all(1)
        uni = np.array([(par[i].reshape(-1, rep) == par[i].reshape(-1, rep)[:, :1]).all() for i in range(len(par))]) if rep > 1 else strict
        print(f'== {nom} : {len(par)} aplats ; sans point nodal : {int(strict.sum())}' + (f' ; constants sur chaque case : {int(uni.sum())}' if rep > 1 else '') + f' ; points nodaux par aplat : min {int(nod.sum(1).min())}, max {int(nod.sum(1).max())}')
        for X in FORMES:
            cols = [j for j, e in enumerate(etiq) if e[0] == X]
            Dx = D[:, cols]
            ex_strict = int(((Dx == 0) & strict[:, None]).sum())
            dmin = int(np.where(strict[:, None], Dx, 10 ** 9).min()) if strict.any() else None
            if dmin is not None and dmin < 10 ** 9:
                a, j = np.unravel_index(int(np.argmin(np.where(strict[:, None], Dx, 10 ** 9))), Dx.shape)
                e = etiq[cols[j]]
                meil = f'distance minimale {dmin} point(s) (carré ({C[e[1]]["rang"]},{C[e[1]]["col"]}), relation {e[2]}, aplat « {lab[a]} »)'
            else:
                meil = 'aucun aplat sans point nodal'
            par_rel = ', '.join(f'{r} {int(sum(((D[:, k] == 0) & strict).any() for k, ee in enumerate(etiq) if ee[0] == X and ee[2] == r))}' for r in RELATIONS)
            ligne = f'   {NOM[X]:8s} : coïncidences exactes {ex_strict} (carrés sur 64 ayant un aplat exact, par relation : {par_rel}) ; à ≤ {SEUIL * rep // 1 if rep > 1 else SEUIL} point(s) {int(((Dx <= (SEUIL * rep if rep > 1 else SEUIL)) & strict[:, None]).sum())} ; {meil}'
            print(ligne)
            if joker:
                nj = nod.sum(1)
                for w in (0, 24, 48, 96):
                    ok = nj <= w
                    print(f'            avec cases nodales comme jokers, aplats à ≤ {w} case(s) nodale(s) : coïncidences exactes {int(((Dx == 0) & ok[:, None]).sum())}')
        print()
    return gens, G, FAMS, T, etiq, ens


def rapport(C):
    print('Aplats de la note Chladni v2.16 contre les trois formes des 64 carrés (prompt 323)\n')
    print('Deux échantillonnages. C8 (principal) : les 1152 barycentres de triangles de la note (8 par case), sans point sur une ligne ;')
    print('une forme (masque de cases) est relevée sur ses 8 triangles par case ; une coïncidence exacte exige l\'égalité des 1152 signes.')
    print('C1 (secondaire) : les 144 centres de cases, où beaucoup de lignes passent (cases nodales) ; les jokers sont donnés à titre indicatif.\n')
    c1 = bilan(C, 'C1', 1, 'Échantillonnage C1 : centres des cases', True)
    c8 = bilan(C, 'C8', 8, 'Échantillonnage C8 : barycentres des 8 triangles par case', False)
    return c8


def planches(C, ens, T, etiq):
    """Pour chaque forme, le meilleur aplat C8 (distance minimale) à côté du motif d'origine et de la forme."""
    from PIL import Image, ImageDraw
    sortie = os.path.join(RACINE, 'docs', 'triskele-cubes')
    os.makedirs(sortie, exist_ok=True)
    COUL = {'jaune': (241, 161, 2), 'vert': (148, 171, 188), 'rouge': (235, 103, 37), 'bleu': (49, 98, 135)}
    FM = {'J': (241, 161, 2), 'G': (148, 171, 188), 'B': (60, 60, 60)}
    PX = 14

    def dessin(fct):
        im = Image.new('RGB', (N * PX, N * PX))
        d = ImageDraw.Draw(im)
        for r in range(N):
            for c in range(N):
                d.rectangle([c * PX, r * PX, (c + 1) * PX - 1, (r + 1) * PX - 1], fill=fct(r, c))
        return im

    lignes = []
    for X in FORMES:
        best = None
        for nom, (par, nod, lab) in ens.items():
            D = distances(par, nod, T)
            for j, e in enumerate(etiq):
                if e[0] != X:
                    continue
                a = int(np.argmin(D[:, j]))
                cand = (int(D[a, j]), nom, a, j)
                if best is None or cand[0] < best[0]:
                    best = cand
        d, nom, a, j = best
        e = etiq[j]
        par, nod, lab = ens[nom]
        c = C[e[1]]
        cible = T[j].reshape(N * N, 8)
        A = par[a].reshape(N * N, 8)
        frac = A.mean(1).reshape(N, N)
        faux = (A != cible).any(1).reshape(N, N)
        lignes.append([dessin(lambda r, cc_: COUL[c['g4'][r][cc_]]),
                       dessin(lambda r, cc_: FM[X] if c['M'][X][r, cc_] else (245, 240, 228)),
                       dessin(lambda r, cc_: (int(245 - 155 * frac[r, cc_]),) * 3 if not faux[r, cc_] else (int(245 - 100 * frac[r, cc_]), 90, 90))])
    W = 3 * (N * PX + 8) + 8
    H = len(lignes) * (N * PX + 8) + 8
    im = Image.new('RGB', (W, H), (255, 255, 255))
    for i, l in enumerate(lignes):
        for j, x in enumerate(l):
            im.paste(x, (8 + j * (N * PX + 8), 8 + i * (N * PX + 8)))
    im.save(os.path.join(sortie, 'planche-chladni-v2-meilleurs-aplats.png'))
    print('image écrite : docs/triskele-cubes/planche-chladni-v2-meilleurs-aplats.png')


def tout():
    C = TK.charger_carres()
    return C, rapport(C)


def main():
    arg = sys.argv[1:]
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        C, (gens, G, FAMS, T, etiq, ens) = tout()
    texte = tampon.getvalue()
    if '--verifie' in arg:
        attendu = open(SORTIE, encoding='utf-8').read()
        if texte != attendu:
            for i, (x, y) in enumerate(itertools.zip_longest(attendu.splitlines(), texte.splitlines())):
                if x != y:
                    print(f'ÉCART ligne {i + 1} :\n  attendu : {x}\n  obtenu  : {y}')
                    break
            sys.exit(1)
        print(f'OK    la sortie ({len(texte.splitlines())} lignes) est celle de {os.path.relpath(SORTIE, RACINE)}')
        return
    sys.stdout.write(texte)
    if '--ecrire' in arg:
        open(SORTIE, 'w', encoding='utf-8').write(texte)
    if '--planches' in arg:
        planches(C, ens, T, etiq)


if __name__ == '__main__':
    main()
