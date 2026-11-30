#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
"""
spectre_trois_formes.py — spectre de chacune des trois formes de 48 cases (jaune, gris, jonction bleu ∪ rouge)
des 64 carrés d'ordre 12, et de leurs accords (prompt 324, qui remplace le 323 : aucune règle de parité).
Lecture seule ; aucun sens n'est attribué aux motifs.

Méthode (note Chladni v2.16, dépôt 10.5281/zenodo.24631961) :
  §4.16  base cosinus de Neumann aux centres des cases, 0 ≤ m, n < N = 12, b_m(x) = α_m cos(mπx/L),
         α_0 = N^(-1/2), α_m = (2/N)^(1/2) : la DCT-II orthonormée ; poids de coque w_K = Σ_{m²+n²=K} C_mn² / Σ C_mn² ;
  §4.26  « Exact radial signatures » : poids radiaux W_K, avec les deux échelles f_K = 128√K Hz (loi acoustique)
         et f_K = 64 K Hz (loi de plaque), toutes deux ancrées à 256 Hz pour K = 4 ;
  §« Pitch and timbre in an order-18 family of 256 » (sans numéro dans la version 2.16, après §4.27) : W_K = somme des |D_mn|²
         sur m² + n² = K divisée par l'énergie totale ; synthèse additive d'amplitudes √W_K ;
  §4.17  « A calibrated acoustic illustration » : f_K = 128√K Hz avec c/L = 256 Hz ;
  §4.28  « The spectrum of the tiling » : DFT sur Z12², spectre à trois teintes P(k) = Σ_X |ĝ_X(k)|², k ≠ 0, pic dominant
         modulo les symétries (signes et échange de k1, k2), toutes les fréquences à 1e-6 (relatif) du maximum comptées.
Champ d'une forme M : l'indicatrice 0/1 sur le 12×12, moyenne retirée (D_00 = 0, énergie totale 32 = 48 − 48²/144).
Accord d'une forme : les K de plus grand poids, par poids décroissant (à égalité, K croissant), jusqu'à porter au moins
90 % de l'énergie ; les K de poids égal (à 1e-9) au dernier K retenu sont gardés aussi. Fondamentale d'un accord : sa plus petite
fréquence retenue ; rapports f_K / fondamentale.
"""
import hashlib
import io
import itertools
import os
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import triskele_cubes as TK  # noqa: E402

N = 12
FORMES = TK.FORMES
NOM = TK.NOM
SEUIL = 0.90
TOL = 1e-9
SORTIE = os.path.join(RACINE, 'docs', 'triskele-cubes-spectre-sortie.txt')
CSV = os.path.join(RACINE, 'docs', 'triskele-cubes-spectre-accords.csv')


# ── DCT-II orthonormée ──────────────────────────────────────────────────────
def base(n):
    m = np.arange(n)[:, None]
    x = np.arange(n)[None, :]
    a = np.where(m == 0, np.sqrt(1.0 / n), np.sqrt(2.0 / n))
    return a * np.cos(m * np.pi * (x + .5) / n)


B12, B6 = base(12), base(6)


def dct(F):
    b = B12 if F.shape[0] == 12 else B6
    return b @ F @ b.T


def poids(M):
    """W_K de l'indicatrice M (moyenne retirée) : dictionnaire {K: W_K}, K ≥ 1, et l'énergie totale."""
    F = M.astype(float)
    F = F - F.mean()
    D = dct(F)
    n = F.shape[0]
    E = float((D ** 2).sum())
    W = defaultdict(float)
    for m in range(n):
        for k in range(n):
            if (m, k) != (0, 0):
                W[m * m + k * k] += D[m, k] ** 2
    return {K: w / E for K, w in W.items() if w / E > TOL * 1e-3}, E, D


def f128(K):
    return 128.0 * np.sqrt(K)


def f64(K):
    return 64.0 * K


def accord(W):
    """Les K qui portent 90 % de l'énergie (voir l'en-tête) ; renvoie la liste triée par K."""
    ordre = sorted(W, key=lambda K: (-W[K], K))
    cum, keep = 0.0, []
    for K in ordre:
        if keep and cum >= SEUIL - 1e-12 and W[K] < W[keep[-1]] - TOL:
            break
        keep.append(K)
        cum += W[K]
    return sorted(keep)


def vecteur(W):
    kmax = 2 * 11 * 11
    v = np.zeros(kmax + 1)
    for K, w in W.items():
        v[K] = w
    return v


def pic_fourier(M_list):
    """Pic dominant du spectre à trois teintes (ou d'une seule forme) : classes (|k1|, |k2|) repliées, k1 ≤ k2."""
    P = sum(np.abs(np.fft.fft2(M.astype(float))) ** 2 for M in M_list)
    P[0, 0] = 0
    mx = P.max()
    cl = set()
    for k1 in range(N):
        for k2 in range(N):
            if P[k1, k2] >= mx * (1 - 1e-6) and (k1, k2) != (0, 0):
                a, b = min(k1, N - k1), min(k2, N - k2)
                cl.add((min(a, b), max(a, b)))
    return sorted(cl)


def fmt_acc(W, acc):
    f0 = f128(acc[0])
    return ' '.join(f'K{K}:{W[K]:.3f}' for K in acc) + '  | f(128√K) = ' + ' '.join(f'{f128(K):.0f}' for K in acc) + ' Hz ; rapports ' + ' '.join(f'{f128(K) / f0:.3f}' for K in acc)


# ── Étapes 1 à 4 ────────────────────────────────────────────────────────────
def etapes_1_4(C):
    S = []                         # par carré : {forme: (W, E, D, acc)}
    for c in C:
        d = {}
        for X in FORMES:
            W, E, D = poids(c['M'][X])
            d[X] = (W, E, D, accord(W))
        S.append(d)
    print('== Étape 1 — spectre d\'une forme (DCT-II orthonormée, moyenne retirée, w_K = Σ|D_mn|² sur m²+n²=K / énergie) ==')
    print(f'énergie totale de chaque indicatrice moyenne retirée : {sorted({round(S[i][X][1], 9) for i in range(64) for X in FORMES})} (= 48 − 48²/144)')
    print(f'poids : somme sur K = 1 ; contrôle max |Σ_K W_K − 1| = {max(abs(sum(S[i][X][0].values()) - 1) for i in range(64) for X in FORMES):.2e}')
    nz = Counter(len(S[i][X][0]) for i in range(64) for X in FORMES)
    print(f'nombre de K non nuls (poids > 1e-12) par forme : min {min(nz)}, max {max(nz)}')
    print('Exemples détaillés (carrés (0,0), (1,3), (7,7)) : K, W_K, f_K = 128√K Hz, f_K = 64K Hz, pour les K de l\'accord à 90 %')
    for (r, cc) in ((0, 0), (1, 3), (7, 7)):
        i = next(i for i, c in enumerate(C) if (c['rang'], c['col']) == (r, cc))
        for X in FORMES:
            W, E, D, acc = S[i][X]
            print(f'  carré ({r},{cc}) {NOM[X]:8s} ({len(W)} K non nuls, accord : {len(acc)} K, énergie portée {sum(W[K] for K in acc):.4f})')
            print('     ' + ' ; '.join(f'K={K} W={W[K]:.4f} f={f128(K):.1f}|{f64(K):.0f} Hz' for K in acc))
    # contrôle Fourier du pavage (§4.28)
    pics = Counter()
    pics_forme = {X: Counter() for X in FORMES}
    for c in C:
        pics[tuple(pic_fourier([c['M'][X] for X in FORMES]))] += 1
        for X in FORMES:
            pics_forme[X][tuple(pic_fourier([c['M'][X]]))] += 1
    print('-- contrôle (§4.28) : pic dominant du spectre de Fourier du pavage (DFT sur Z12², spectre à trois teintes, classes repliées) :')
    print('   ' + ' ; '.join(f'{k} : {v}' for k, v in sorted(pics.items())))
    for X in FORMES:
        print(f'   forme seule {NOM[X]:8s} : ' + ' ; '.join(f'{k} : {v}' for k, v in sorted(pics_forme[X].items())))
    print()

    print(f'== Étape 2 — accord d\'une forme : les K de plus grand poids jusqu\'à {int(SEUIL * 100)} % de l\'énergie (K de poids égal au dernier gardés) ; fondamentale = plus petite fréquence retenue ==')
    tailles = {X: Counter(len(S[i][X][3]) for i in range(64)) for X in FORMES}
    for X in FORMES:
        print(f'   {NOM[X]:8s} : nombre de K de l\'accord, distribution {dict(sorted(tailles[X].items()))}')
    fond = {X: Counter(S[i][X][3][0] for i in range(64)) for X in FORMES}
    for X in FORMES:
        print(f'   {NOM[X]:8s} : fondamentale (K le plus bas de l\'accord), distribution {dict(sorted(fond[X].items()))}')
    print()

    print('== Étape 3 — accords entre les trois formes d\'un même carré ==')
    (a_com, a_pair, a_seul) = (Counter(), Counter(), Counter())
    for i in range(64):
        ens = {X: set(S[i][X][3]) for X in FORMES}
        tous = ens['J'] & ens['G'] & ens['B']
        paires = (ens['J'] & ens['G'] | ens['J'] & ens['B'] | ens['G'] & ens['B']) - tous
        seuls = {X: ens[X] - set().union(*[ens[Y] for Y in FORMES if Y != X]) for X in FORMES}
        a_com[len(tous)] += 1
        a_pair[len(paires)] += 1
        a_seul[tuple(len(seuls[X]) for X in FORMES)] += 1
    print(f'(a) K communs aux trois formes : nombre par carré, distribution {dict(sorted(a_com.items()))}')
    print(f'    K communs à exactement deux formes : {dict(sorted(a_pair.items()))}')
    print(f'    K propres à une seule forme (jaune, gris, jonction) : {dict(sorted(a_seul.items()))}')
    # (b) identité de complément
    err = max(float(np.abs(S[i]['J'][2][1:, :].ravel() + S[i]['G'][2][1:, :].ravel() + S[i]['B'][2][1:, :].ravel()).max()) for i in range(64))
    errs = max(float(np.abs(S[i]['J'][2] + S[i]['G'][2] + S[i]['B'][2]).max()) for i in range(64))
    print(f'(b) identité de complément 1_J + 1_G + 1_B = 1 : D_J + D_G + D_B = 0 pour (m, n) ≠ (0, 0) ; écart maximal sur les 64 carrés : {errs:.2e} (zéro machine)')
    additif, cross, ineg = 0, [], 0
    tot_cross = []
    for i in range(64):
        for (X, Y, Z) in (('G', 'B', 'J'), ('J', 'B', 'G'), ('J', 'G', 'B')):
            # |D_Z|² = |D_X + D_Y|² (coque par coque) : W_Z = W_X + W_Y + 2 <D_X, D_Y>_K / E
            DX, DY = S[i][X][2], S[i][Y][2]
            inner = defaultdict(float)
            for m in range(N):
                for k in range(N):
                    if (m, k) != (0, 0):
                        inner[m * m + k * k] += DX[m, k] * DY[m, k]
            E = S[i][X][1]
            WZ = S[i][Z][0]
            ec = max(abs(WZ.get(K, 0.0) - S[i][X][0].get(K, 0.0) - S[i][Y][0].get(K, 0.0) - 2 * inner[K] / E) for K in inner)
            cross.append(ec)
            tot_cross.append(sum(inner.values()) / E)
            additif += all(abs(v) < 1e-12 for v in inner.values())
            ineg += all(np.sqrt(WZ.get(K, 0.0)) <= np.sqrt(S[i][X][0].get(K, 0.0)) + np.sqrt(S[i][Y][0].get(K, 0.0)) + 1e-12 for K in inner)
    print(f'    conséquence sur les poids : W_Z(K) = W_X(K) + W_Y(K) + 2⟨D_X, D_Y⟩_K / E, avec ⟨⟩_K = produit scalaire des coefficients de la coque K ; vérifié à {max(cross):.2e}')
    print(f'    Σ_K ⟨D_X, D_Y⟩_K / E = {sorted({round(t, 9) for t in tot_cross})} (= −16/32 : les supports sont disjoints, la moyenne retirée donne −16)')
    print(f'    additivité coque par coque (⟨D_X, D_Y⟩_K = 0 pour tout K) : {additif} sur 192 (carré, forme complément) ; inégalité √W_Z ≤ √W_X + √W_Y : {ineg} sur 192')
    # (c) somme des poids par K
    sommes = []
    for i in range(64):
        Ks = set().union(*[set(S[i][X][0]) for X in FORMES])
        for K in Ks:
            sommes.append(sum(S[i][X][0].get(K, 0.0) for X in FORMES))
    print(f'(c) W_J + W_G + W_B par K, sur les K non nuls des 64 carrés : minimum {min(sommes):.4f}, maximum {max(sommes):.4f} ; la somme sur K vaut 3 (un par forme) ; elle n\'est pas constante en K')
    egal = sum(1 for i in range(64) if len({tuple(np.round(vecteur(S[i][X][0]), 9)) for X in FORMES}) == 1)
    deux = sum(1 for i in range(64) if len({tuple(np.round(vecteur(S[i][X][0]), 9)) for X in FORMES}) == 2)
    print(f'    carrés dont les trois formes ont le même spectre complet : {egal} ; deux formes sur trois : {deux}')
    # (d) σ(M) contre M
    sym = Counter()
    for i, c in enumerate(C):
        for X in FORMES:
            W, E, D, acc = S[i][X]
            Ws, Es, Ds = poids(TK.sigma(c['M'][X]))
            v1, v2 = vecteur(W), vecteur(Ws)
            meme = bool(np.allclose(v1, v2, atol=1e-12))
            supp = set(W) == set(Ws)
            sym[(X, 'même spectre complet' if meme else 'spectre différent')] += 1
            sym[(X, 'même support K' if supp else 'support K différent')] += 1
            sym[(X, 'même accord à 90 %' if sorted(accord(Ws)) == acc else 'accord différent')] += 1
            sym[(X, 'même énergie')] += abs(E - Es) < 1e-9
            sym[(X, 'même pondération Σ_K K·W_K')] += abs(sum(K * w for K, w in W.items()) - sum(K * w for K, w in Ws.items())) < 1e-9
    print('(d) spectre de σ(M) contre celui de M (σ = translation (6, 6) ; la DCT n\'est pas invariante par translation) :')
    for X in FORMES:
        print(f'    {NOM[X]:8s} : ' + ' ; '.join(f'{k[1]} {v}' for k, v in sorted(sym.items(), key=lambda kv: kv[0][1]) if k[0] == X))
    # parité de m + n : D_mn(σM) = (−1)^{...} ? mesure directe
    ok_par = 0
    for i, c in enumerate(C):
        for X in FORMES:
            m = c['M'][X].astype(float)
            Dm = dct(m - m.mean())
            Ds = dct(TK.sigma(c['M'][X]).astype(float) - m.mean())
            ok_par += bool((np.abs(Dm) - np.abs(Ds) < 1e-10).all() and (np.abs(Ds) - np.abs(Dm) < 1e-10).all())
    print(f'    |D_mn(σM)| = |D_mn(M)| pour tous (m, n) : {ok_par} sur 192')
    loi = pair = 0
    for i, c in enumerate(C):
        for X in FORMES:
            m = c['M'][X].astype(float)
            Dm = dct(m - m.mean())
            Ds = dct(TK.sigma(c['M'][X]).astype(float) - m.mean())
            sg = np.array([[(-1) ** ((a + b) // 2) if (a % 2 == 0 and b % 2 == 0) else 0 for b in range(N)] for a in range(N)])
            loi += bool(np.abs(Ds - sg * Dm).max() < 1e-10)
            pair += bool(np.abs(Dm[(np.add.outer(np.arange(N), np.arange(N)) % 2) == 1]).max() < 1e-10)
    print(f'    loi observée : D_mn(σM) = (−1)^((m+n)/2) D_mn(M) pour m, n pairs, et D_mn = 0 si m + n est impair : {loi} sur 192 ; D_mn = 0 pour m + n impair : {pair} sur 192')
    print('    donc : le spectre (les poids W_K, les accords) ne change pas ; ce qui change, ce sont les signes des coefficients (phases), non les modules')
    print()
    return S


# ── Étape 4 ─────────────────────────────────────────────────────────────────
def etape4(C, S):
    print('== Étape 4 — sur les 64 carrés ==')
    ens = [{X: set(S[i][X][3]) for X in FORMES} for i in range(64)]
    trois = sum(1 for e in ens if e['J'] == e['G'] == e['B'])
    deux = sum(1 for e in ens if len({frozenset(e[X]) for X in FORMES}) == 2)
    aucun = 64 - trois - deux
    print(f'ensembles de K dominants (accords à 90 %) : mêmes pour les trois formes : {trois} ; pour deux formes sur trois : {deux} ; trois ensembles distincts : {aucun}')
    for X, Y in (('J', 'G'), ('J', 'B'), ('G', 'B')):
        print(f'   {NOM[X]} = {NOM[Y]} : {sum(1 for e in ens if e[X] == e[Y])} carrés')
    print('nombre de spectres distincts (vecteur W_K complet, arrondi 1e-9) par forme : ' + ', '.join(
        f'{NOM[X]} {len({tuple(np.round(vecteur(S[i][X][0]), 9)) for i in range(64)})}' for X in FORMES))
    fonds = sorted({c['fond'] for c in C})
    for X in FORMES:
        cnt = Counter(K for i in range(64) for K in S[i][X][3])
        print(f'K dominants, {NOM[X]} (tous fonds) : ' + ' '.join(f'K{K}:{v}' for K, v in sorted(cnt.items())))
        for fd in fonds:
            cf = Counter(K for i, c in enumerate(C) if c['fond'] == fd for K in S[i][X][3])
            print(f'      fond {fd:10s} ({sum(1 for c in C if c["fond"] == fd)} carrés) : ' + ' '.join(f'K{K}:{v}' for K, v in sorted(cf.items())))
    print('-- lien avec la symétrie de la forme (étape 4 du prompt 322) :')
    rel = {'fixe': [], 'echange': [], 'aucune': []}
    for i, c in enumerate(C):
        for X in FORMES:
            m = c['M'][X]
            s = TK.sigma(m)
            if (s == m).all():
                rel['fixe'].append((i, X))
            elif any((s == c['M'][Y]).all() for Y in FORMES if Y != X):
                rel['echange'].append((i, X))
            else:
                rel['aucune'].append((i, X))
    for k, nom in (('fixe', 'σM = M'), ('echange', 'σM = une autre forme du carré'), ('aucune', 'σM n\'est aucune des trois formes')):
        L = rel[k]
        v = Counter(len(S[i][X][3]) for i, X in L)
        print(f'   {nom} : {len(L)} (carré, forme) ; taille de l\'accord, distribution {dict(sorted(v.items()))} ; fondamentale K {dict(sorted(Counter(S[i][X][3][0] for i, X in L).items()))}')
    pairs_eq = 0
    pairs_tot = 0
    for i, c in enumerate(C):
        for X in FORMES:
            for Y in FORMES:
                if X < Y and (TK.sigma(c['M'][X]) == c['M'][Y]).all():
                    pairs_tot += 1
                    pairs_eq += bool(np.allclose(vecteur(S[i][X][0]), vecteur(S[i][Y][0]), atol=1e-12))
    print(f'   quand σ échange deux formes X et Y du carré : spectres de X et de Y identiques dans {pairs_eq} cas sur {pairs_tot}')
    print()


def ecrire_csv(C, S):
    lignes = ['rang,colonne,fond,forme,K,W_K,f128_Hz,f64_Hz']
    for i, c in enumerate(C):
        for X in FORMES:
            W = S[i][X][0]
            for K in S[i][X][3]:
                lignes.append(f'{c["rang"]},{c["col"]},{c["fond"]},{NOM[X]},{K},{W[K]:.6f},{f128(K):.3f},{f64(K):.0f}')
    return '\n'.join(lignes) + '\n'


# ── Étape 5 : le triskèle ───────────────────────────────────────────────────
def blocs_sommet(R, ks, v, k=6):
    """Pour chaque face au sommet v : le bloc k×k (étiquettes de teinte, indices 0..2) autour du sommet, et la face entière."""
    P, Q, faces = TK.VOIS[(v, k)]
    out = {}
    for f in faces:
        sel = P[P[:, 0] == f]
        rows = sorted(set(sel[:, 1]))
        cols = sorted(set(sel[:, 2]))
        face = np.array([['VMO'.index(x) for x in r] for r in R[ks[f]]])
        out[f] = (face[np.ix_(rows, cols)], face)
    return out


def vec_W(M):
    W, E, D = poids(M)
    n = M.shape[0]
    v = np.zeros(2 * (n - 1) ** 2 + 1)
    for K, w in W.items():
        v[K] = w
    return v


def etape5():
    print('== Étape 5 — lien avec le triskèle : spectres des teintes sur les faces et les quadrants d\'un sommet ==')
    import cube_edges as CE
    import json
    doc = json.load(open(CE.DATA, encoding='utf-8'))
    layer_of, familles = CE.familles_depuis_referent_360(doc)
    print('Définition : pour un triplet habillable, un habillage (k_0..k_5), un sommet v et une teinte t, M_t(face) = indicatrice de la teinte t sur la face ;')
    print('   quadrant = le bloc 6×6 de la face au coin v ; W_K de M_t par la DCT-II orthonormée de la taille du bloc (12 ou 6), moyenne retirée.')
    print('   Comme les poids W_K sont invariants par D4 (une réflexion ou une rotation du bloc ne fait que permuter ou changer le signe des D_mn),')
    print('   l\'orientation donnée à une face par l\'habillage est sans effet sur les spectres. π(t) = la teinte échangée par π (π(fixe) = fixe).')
    print('   (S1) W(M_t, quadrant de la face i) = W(M_t, quadrant de la face j) ;  (S2) W(M_t, quadrant i) = W(M_π(t), quadrant j) ;')
    print('   (S3) même énoncés sur les faces entières ;  (S4) W(M_t) = W(M_π(t)) sur une même face (σ(M_t) = M_π(t) : spectre de la translation).')
    stats = defaultdict(Counter)
    ctl = defaultdict(Counter)
    rnd = np.random.RandomState(0)
    n_trip = 0
    for f, a, b in CE.couples_unifies(familles, layer_of):
        A, B = familles[f][a], familles[f][b]
        pi = CE.involution(A, B)
        for n in range(64):
            g = CE.phi(n, A, B, layer_of)
            R, sol = TK.habillages(g, pi)
            if not sol:
                continue
            n_trip += 1
            fixe = 'VMO'.index(next(t for t in 'VMO' if pi[t] == t))
            mob = [t for t in range(3) if t != fixe]
            roles = {fixe: 'fixe', mob[0]: 'mobile1', mob[1]: 'mobile2'}
            pii = {'VMO'.index(t): 'VMO'.index(pi[t]) for t in 'VMO'}
            for source, cible, ks_list in (('habillage admissible', stats, [sol[0], sol[len(sol) // 2]]),
                                           ('habillage au hasard', ctl, [tuple(rnd.randint(0, 8, 6)) for _ in range(2)])):
                for ks in ks_list:
                    for v in TK.SOMMETS:
                        bl = blocs_sommet(R, ks, v)
                        fs = sorted(bl)
                        for t in range(3):
                            tp = pii[t]
                            for (i, j) in itertools.combinations(fs, 2):
                                for lab, idx in (('quadrant', 0), ('face', 1)):
                                    Wi = vec_W(bl[i][idx] == t)
                                    s1 = np.allclose(Wi, vec_W(bl[j][idx] == t), atol=1e-12)
                                    s2 = np.allclose(Wi, vec_W(bl[j][idx] == tp), atol=1e-12)
                                    cible[(f, lab, roles[t], 'S1' if lab == 'quadrant' else 'S3a')]['vrai' if s1 else 'faux'] += 1
                                    cible[(f, lab, roles[t], 'S2' if lab == 'quadrant' else 'S3b')]['vrai' if s2 else 'faux'] += 1
                            for lab, idx in (('quadrant', 0), ('face', 1)):
                                for i in fs:
                                    s4 = np.allclose(vec_W(bl[i][idx] == t), vec_W(bl[i][idx] == tp), atol=1e-12)
                                    cible[(f, lab, roles[t], 'S4')]['vrai' if s4 else 'faux'] += 1
    print(f'triplets habillables : {n_trip} ; deux habillages admissibles par triplet, 8 sommets, 3 paires de faces ; contrôle : deux habillages tirés au hasard (graine 0), mêmes comptes')
    fams = sorted({k[0] for k in stats})
    for f in fams:
        print(f'famille {f} :')
        for lab in ('quadrant', 'face'):
            for role in ('fixe', 'mobile1', 'mobile2'):
                cles = ('S1', 'S2') if lab == 'quadrant' else ('S3a', 'S3b')
                txt = []
                for c in cles + ('S4',):
                    s, k = stats[(f, lab, role, c)], ctl[(f, lab, role, c)]
                    txt.append(f'{c} {s["vrai"]}/{s["vrai"] + s["faux"]} (contrôle {k["vrai"]}/{k["vrai"] + k["faux"]})')
                print(f'   {lab:8s} teinte {role:8s} : ' + ' ; '.join(txt))
    print()
    return stats


# ── Images ──────────────────────────────────────────────────────────────────
def planches(C, S):
    from PIL import Image, ImageDraw
    sortie = os.path.join(RACINE, 'docs', 'triskele-cubes')
    os.makedirs(sortie, exist_ok=True)
    COUL = {'jaune': (241, 161, 2), 'vert': (148, 171, 188), 'rouge': (235, 103, 37), 'bleu': (49, 98, 135)}
    FM = {'J': (241, 161, 2), 'G': (148, 171, 188), 'B': (60, 60, 60)}
    PX = 10
    choisis = [0, 1, 2, 3, 8, 20, 36, 63]
    bw, bh = 190, N * PX
    W = 8 + (N * PX + 8) + 3 * (N * PX + 8 + bw + 8)
    H = 8 + len(choisis) * (N * PX + 8)
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    Kmax = 60
    for row, i in enumerate(choisis):
        c = C[i]
        y0 = 8 + row * (N * PX + 8)
        x = 8
        for r in range(N):
            for cc in range(N):
                d.rectangle([x + cc * PX, y0 + r * PX, x + (cc + 1) * PX - 1, y0 + (r + 1) * PX - 1], fill=COUL[c['g4'][r][cc]])
        x += N * PX + 8
        for X in FORMES:
            for r in range(N):
                for cc in range(N):
                    d.rectangle([x + cc * PX, y0 + r * PX, x + (cc + 1) * PX - 1, y0 + (r + 1) * PX - 1], fill=FM[X] if c['M'][X][r, cc] else (245, 240, 228))
            x += N * PX + 8
            W_ = S[i][X][0]
            d.rectangle([x, y0, x + bw - 1, y0 + bh - 1], outline=(200, 200, 200))
            top = max(W_.values())
            for K, w in W_.items():
                if K <= Kmax:
                    bx = x + 2 + int(K * (bw - 4) / Kmax)
                    hgt = int(w / top * (bh - 6))
                    col = FM[X] if K in S[i][X][3] else (190, 190, 190)
                    d.rectangle([bx, y0 + bh - 2 - hgt, bx + 2, y0 + bh - 2], fill=col)
            x += bw + 8
    im.save(os.path.join(sortie, 'planche-spectre-trois-formes.png'))
    print('image écrite : docs/triskele-cubes/planche-spectre-trois-formes.png')


def tout():
    C = TK.charger_carres()
    print('Spectre des trois formes de 48 cases des 64 carrés d\'ordre 12 et de leurs accords (prompt 324)\n')
    S = etapes_1_4(C)
    etape4(C, S)
    csv = ecrire_csv(C, S)
    print(f'-- accords des 192 (carré, forme) : {len(csv.splitlines()) - 1} lignes dans docs/triskele-cubes-spectre-accords.csv ; sha256 {hashlib.sha256(csv.encode()).hexdigest()[:16]}\n')
    etape5()
    return C, S, csv


def main():
    arg = sys.argv[1:]
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        C, S, csv = tout()
    texte = tampon.getvalue()
    if '--verifie' in arg:
        attendu = open(SORTIE, encoding='utf-8').read()
        if texte != attendu or open(CSV, encoding='utf-8').read() != csv:
            for i, (x, y) in enumerate(itertools.zip_longest(attendu.splitlines(), texte.splitlines())):
                if x != y:
                    print(f'ÉCART ligne {i + 1} :\n  attendu : {x}\n  obtenu  : {y}')
                    break
            sys.exit(1)
        print(f'OK    la sortie ({len(texte.splitlines())} lignes) et le CSV sont ceux de docs/')
        return
    sys.stdout.write(texte)
    if '--ecrire' in arg:
        open(SORTIE, 'w', encoding='utf-8').write(texte)
        open(CSV, 'w', encoding='utf-8').write(csv)
    if '--planches' in arg:
        planches(C, S)


if __name__ == '__main__':
    main()
