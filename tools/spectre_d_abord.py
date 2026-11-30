#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
"""
spectre_d_abord.py — partir des spectres qui répondent au critère « unified », puis regarder ce que le corpus contient
(prompt 326, qui remplace le 325). Lecture seule ; aucun sens n'est attribué aux motifs.

Méthode du spectre (identique au 324, note Chladni v2.16 §4.16, §4.26, §4.17) : DCT-II orthonormée de l'indicatrice
moyenne retirée, W_K = Σ_{m²+n²=K}|D_mn|² / énergie, f_K = 128√K Hz, accord = K de plus grand poids jusqu'à 90 %.
Critère exact « unified » : voir verif_equivalence() (g∘σ = π∘g ⇔ teinte fixe à fréquences k1+k2 paires seulement et
contraste des deux autres à fréquences k1+k2 impaires seulement, sur Z12², σ = (6, 6)).

Usage : python3 tools/spectre_d_abord.py [--verifie | --ecrire | --planches]
"""
import hashlib
import io
import itertools
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import cube_edges as CE  # noqa: E402
import couverture_quatre_axes as CQ  # noqa: E402
import formes_quatre_axes_enum as ENUM  # noqa: E402
import triskele_cubes as TK  # noqa: E402

N = 12
T = 'VMO'
SORTIE = os.path.join(RACINE, 'docs', 'triskele-cubes-spectre-d-abord-sortie.txt')
KMAX = 2 * 11 * 11
FORMES = TK.FORMES
NOM = TK.NOM


# ── spectre (DCT-II orthonormée) ────────────────────────────────────────────
def _base(n):
    m = np.arange(n)[:, None]
    x = np.arange(n)[None, :]
    return np.where(m == 0, np.sqrt(1.0 / n), np.sqrt(2.0 / n)) * np.cos(m * np.pi * (x + .5) / n)


B12 = _base(12)
KMAP = (np.arange(12)[:, None] ** 2 + np.arange(12)[None, :] ** 2).ravel()


def wvec(F):
    """W_K (K = 0..242) du champ F (12×12), moyenne retirée ; W_0 = 0."""
    F = np.asarray(F, float)
    F = F - F.mean()
    D = B12 @ F @ B12.T
    E = float((D ** 2).sum())
    if E < 1e-12:
        return np.zeros(KMAX + 1)
    return np.bincount(KMAP, weights=(D ** 2).ravel(), minlength=KMAX + 1) / E


def cle(W):
    return np.rint(W * 1e9).astype(np.int64).tobytes()


def accord(W):
    ordre = sorted((K for K in range(KMAX + 1) if W[K] > 1e-12), key=lambda K: (-W[K], K))
    cum, keep = 0.0, []
    for K in ordre:
        if keep and cum >= 0.90 - 1e-12 and W[K] < W[keep[-1]] - 1e-9:
            break
        keep.append(K)
        cum += W[K]
    return tuple(sorted(keep))


def support(W):
    return tuple(K for K in range(KMAX + 1) if W[K] > 1e-12)


# ── grilles unifiées et leur signature ──────────────────────────────────────
def sigma(g):
    return np.roll(np.roll(g, 6, 0), 6, 1)


def fixe_directe(g):
    """Teintes f telles que g∘σ = π∘g avec π = l'échange des deux autres teintes (f fixe)."""
    out = []
    s = sigma(g)
    for f in range(3):
        a, b = [t for t in range(3) if t != f]
        pg = np.where(g == a, b, np.where(g == b, a, g))
        if (s == pg).all():
            out.append(f)
    return out


def fixe_fourier(g, tol=1e-8):
    out = []
    par = (np.add.outer(np.arange(N), np.arange(N)) % 2)
    for f in range(3):
        a, b = [t for t in range(3) if t != f]
        Ff = np.fft.fft2((g == f).astype(float))
        Fc = np.fft.fft2((g == a).astype(float) - (g == b).astype(float))
        if np.abs(Ff[par == 1]).max() < tol and np.abs(Fc[par == 0]).max() < tol:
            out.append(f)
    return out


NONEGAL = [0]


def signature(g, f):
    a, b = [t for t in range(3) if t != f]
    Wf, Wa, Wb = wvec(g == f), wvec(g == a), wvec(g == b)
    Wc = wvec((g == a).astype(float) - (g == b).astype(float))
    if not np.allclose(Wa, Wb, atol=1e-12):
        NONEGAL[0] += 1
        if cle(Wb) < cle(Wa):
            Wa = Wb          # représentant canonique des deux spectres mobiles (ils diffèrent : pas de symétrie centrale de la grille)
    return Wf, Wa, Wc


def multiset(g):
    return tuple(sorted(cle(wvec(g == t)) for t in range(3)))


def verif_equivalence():
    print('== Critère exact « unified » : énoncé et vérification ==')
    print('Énoncé. Sur Z12², σ = (6, 6) multiplie le coefficient ĥ(k1, k2) d\'un champ h par ω^(−6(k1+k2)) = (−1)^(k1+k2). g∘σ = π∘g (π fixe f et échange a, b)')
    print('  ⇔ 1_f∘σ = 1_f et 1_a∘σ = 1_b ⇔ ĥ_f = 0 hors k1+k2 pair, et (1_a − 1_b)^ = 0 hors k1+k2 impair.')
    print('Preuve. (⇒) ĥ_f(−1)^k = ĥ_f donne ĥ_f = 0 aux k impairs ; ĥ_b = (−1)^k ĥ_a donne (ĥ_a − ĥ_b) = ĥ_a(1 − (−1)^k) = 0 aux k pairs.')
    print('  (⇐) 1_a + 1_b = 1 − 1_f : sa transformée est −ĥ_f aux k ≠ 0 donc nulle aux k impairs ; avec le contraste nul aux k pairs, ĥ_a = (somme + contraste)/2 et ĥ_b = (somme − contraste)/2')
    print('  vérifient ĥ_b = (−1)^k ĥ_a (aux k pairs ĥ_a = ĥ_b ; aux impairs ĥ_a = −ĥ_b), c\'est-à-dire 1_a∘σ = 1_b ; au k = 0 les effectifs de a et b sont égaux.')
    rnd = np.random.RandomState(326)
    cas = []
    # grilles unifiées aléatoires : une teinte fixe, un orbite {p, σp} reçoit (f,f), (a,b) ou (b,a)
    for _ in range(400):
        f = rnd.randint(3)
        a, b = [t for t in range(3) if t != f]
        g = np.zeros((N, N), int)
        for r in range(N):
            for c in range(N):
                if r >= 6 or (r < 6 and False):
                    continue
        for r in range(6):
            for c in range(N):
                v = rnd.randint(3)
                x, y = (f, f) if v == 0 else ((a, b) if v == 1 else (b, a))
                g[r, c] = x
                g[(r + 6) % N, (c + 6) % N] = y
        cas.append(('unifiée aléatoire', g))
    for k in range(400):
        g = cas[k][1].copy()
        r, c = rnd.randint(N), rnd.randint(N)
        g[r, c] = (g[r, c] + 1 + rnd.randint(2)) % 3
        cas.append(('unifiée perturbée d\'une case', g))
    for _ in range(400):
        cas.append(('aléatoire', rnd.randint(0, 3, (N, N))))
    corpus = corpus_grilles()
    for g, f, _ in corpus:
        cas.append(('corpus', g))
    for nom, gs in (('quatre miroirs, entre les cases', QUATRE['entre']), ('quatre miroirs, par les centres', QUATRE['milieu'])):
        for g, f in gs[:400]:
            cas.append((nom, g))
    for c in TK.charger_carres():
        g = np.array([[{'J': 0, 'G': 1, 'B': 2}[x] for x in r] for r in c['g3']])
        cas.append(('64 carrés', g))
    bilan = defaultdict(lambda: [0, 0, 0])
    for nom, g in cas:
        d, fo = fixe_directe(g), fixe_fourier(g)
        bilan[nom][0] += 1
        bilan[nom][1] += (d == fo)
        bilan[nom][2] += bool(d)
    total = sum(v[0] for v in bilan.values())
    accord_tot = sum(v[1] for v in bilan.values())
    for nom, v in bilan.items():
        print(f'   {nom:34s} : {v[0]:4d} grilles ; direct et Fourier donnent la même liste de teintes fixes : {v[1]:4d} ; unifiées : {v[2]:4d}')
    print(f'   total : {accord_tot} accords sur {total} grilles ' + ('(équivalence vérifiée)' if accord_tot == total else '(ÉCART)'))
    print('   Conséquence sur les poids (DCT-II, grilles à symétrie centrale, observée au 324 et ici) : D_mn(σM) = ε(m, n) D_mn(M), avec ε = +1 si m, n pairs et m + n ≡ 0 (mod 4),')
    print('   ε = −1 si m, n pairs et m + n ≡ 2 (mod 4), ε = −1 si m, n impairs, et D_mn = 0 si m + n est impair. Pour une grille unifiée (D_a = ε D_b avec a, b échangés par σ),')
    print('   le champ de la teinte fixe n\'a de poids que sur K ≡ 0 (mod 8) et le contraste que sur K ≡ 2 ou 4 (mod 8) : les deux spectres n\'ont aucune coque K commune. Contrôle par jeu ci-dessous.')
    print()
    return accord_tot == total


# ── les jeux de grilles ─────────────────────────────────────────────────────
def to_int(g):
    return np.array([[T.index(x) for x in r] for r in g])


def corpus_grilles():
    """(grille, teinte fixe, habillable) pour les 512 grilles distinctes du corpus."""
    doc = json.load(open(CE.DATA, encoding='utf-8'))
    layer_of, familles = CE.familles_depuis_referent_360(doc)
    vus = {}
    for f, a, b in CE.couples_unifies(familles, layer_of):
        A, B = familles[f][a], familles[f][b]
        pi = CE.involution(A, B)
        fixe = T.index(next(t for t in T if pi[t] == t))
        for n in range(64):
            g = CE.phi(n, A, B, layer_of)
            gi = to_int(g)
            k = gi.tobytes()
            hab = CE.habillage(g, pi)[0] is not None
            if k in vus:
                assert vus[k][1] == fixe, 'teinte fixe incohérente'
                vus[k][2] = vus[k][2] or hab
            else:
                vus[k] = [gi, fixe, hab]
    return [tuple(v) for v in vus.values()]


def quatre_miroirs():
    res = ENUM.toutes()
    out = subprocess.run(['node', os.path.join(RACINE, 'tools/formes_quatre_axes_milieu_lecture.mjs'), '--drapeaux'], capture_output=True, text=True, check=True).stdout
    fl = json.loads(out)
    jeux = {}
    for nom in ('entre', 'milieu'):
        vus = {}
        for (pi, rows), fl_ in zip(res[nom], fl[nom]):
            if not fl_:
                continue
            g = CQ.arr(rows)
            c = CQ.canon(g)
            if c not in vus:
                vus[c] = (g, next(t for t in range(3) if pi[t] == t))
        jeux[nom] = list(vus.values())
    return jeux


QUATRE = None


def non_unifiees():
    """Grilles Φ(n, A, B) de tous les couples ordonnés de toutes les familles du référent 360 qui ne sont unifiées pour aucune teinte fixe."""
    doc = json.load(open(CE.DATA, encoding='utf-8'))
    layer_of, familles = CE.familles_depuis_referent_360(doc)
    vus = {}
    for f, teintes in sorted(familles.items()):
        for a, b in itertools.permutations(sorted(teintes), 2):
            A, B = teintes[a], teintes[b]
            for n in range(64):
                g = to_int(CE.phi(n, A, B, layer_of))
                vus.setdefault(g.tobytes(), g)
    gs = list(vus.values())
    non = [g for g in gs if not fixe_directe(g)]
    return len(gs), non


# ── rapport ─────────────────────────────────────────────────────────────────
def sigs(jeu):
    """jeu : liste de (g, f) → liste de signatures (Wf, Wm, Wc)."""
    return [signature(g, f) for g, f in jeu]


def decrire(nom, jeu):
    NONEGAL[0] = 0
    S = sigs(jeu)
    fx = Counter(T[f] for g, f in jeu)
    d = lambda i: len({cle(s[i]) for s in S})
    dom = lambda i: len({accord(s[i]) for s in S})
    tri = len({(cle(s[0]), cle(s[1]), cle(s[2])) for s in S})
    print(f'{nom:34s} : {len(jeu):5d} grilles (spectres des deux teintes mobiles différents : {NONEGAL[0]}) ; teinte fixe {dict(sorted(fx.items()))} ; spectres distincts : fixe {d(0)}, mobile {d(1)}, contraste {d(2)}, triplet {tri} ; ensembles de K dominants distincts : fixe {dom(0)}, mobile {dom(1)}, contraste {dom(2)}')
    return S


def orbites_motifs(corpus):
    """Classes du corpus sous σ et les permutations globales de teintes : les « 128 motifs »."""
    def canon(g):
        best = None
        for p in itertools.permutations(range(3)):
            pg = np.array(p)[g]
            for h in (pg, sigma(pg)):
                k = h.tobytes()
                if best is None or k < best:
                    best = k
        return best
    cl = defaultdict(list)
    for g, f, hab in corpus:
        cl[canon(g)].append((g, f, hab))
    return [v[0] for v in cl.values()]


def rapport():
    global QUATRE
    print('Spectres d\'abord : signatures des grilles unifiées, puis ce que le corpus contient (prompt 326)\n')
    QUATRE = quatre_miroirs()
    ok = verif_equivalence()
    corpus = corpus_grilles()
    hab = [(g, f) for g, f, h in corpus if h]
    cor = [(g, f) for g, f, h in corpus]
    motifs = [(g, f) for g, f, h in orbites_motifs(corpus)]
    entre, milieu = QUATRE['entre'], QUATRE['milieu']
    print('== Étape 1 — spectres des jeux de grilles unifiées (signature = spectres de la teinte fixe, d\'une teinte mobile, du contraste des deux mobiles) ==')
    S = {}
    for nom, jeu in (('corpus (512 grilles)', cor), ('motifs (corpus modulo σ et teintes)', motifs), ('habillables sur un cube', hab),
                     ('quatre miroirs entre les cases', entre), ('quatre miroirs par les centres', milieu)):
        S[nom] = decrire(nom, jeu)
    print('   (quand les deux teintes mobiles ont des spectres différents, le représentant est celui de plus petite clé ; le champ de contraste est 1_a − 1_b)')
    print('forme spectrale sur les K, par jeu (teinte fixe : K ≡ 0 mod 8 ; contraste : K ≡ 2 ou 4 mod 8 ; supports disjoints) :')
    for nom, L in S.items():
        n0 = sum(all(K % 8 == 0 for K in support(Wf)) for Wf, Wm, Wc in L)
        n1 = sum(all(K % 8 in (2, 4) for K in support(Wc)) for Wf, Wm, Wc in L)
        n2 = sum(not (set(support(Wf)) & set(support(Wc))) for Wf, Wm, Wc in L)
        print(f'   {nom:34s} : fixe ⊂ {{K ≡ 0 mod 8}} : {n0}/{len(L)} ; contraste ⊂ {{K ≡ 2, 4 mod 8}} : {n1}/{len(L)} ; supports fixe et contraste disjoints : {n2}/{len(L)}')
    print('   (les grilles « par les centres » ne sont pas symétriques par rapport au centre de la plaque : la DCT-II y garde des coefficients de parité mixte et la règle ne s\'y applique pas)')
    print()

    print('== Étape 2 — signatures réalisées par le corpus, les quatre miroirs, les habillables ==')
    C_ = S['corpus (512 grilles)']
    H_ = S['habillables sur un cube']
    Q_ = S['quatre miroirs entre les cases'] + S['quatre miroirs par les centres']
    ens = lambda L, i: {cle(s[i]) for s in L}
    ensT = lambda L: {(cle(s[0]), cle(s[1]), cle(s[2])) for s in L}
    ensD = lambda L, i: {accord(s[i]) for s in L}
    for etiq, f in (('spectre de la teinte fixe', lambda L: ens(L, 0)), ('spectre d\'une teinte mobile', lambda L: ens(L, 1)),
                    ('spectre du contraste', lambda L: ens(L, 2)), ('triplet (fixe, mobile, contraste)', ensT),
                    ('K dominants de la teinte fixe', lambda L: ensD(L, 0)), ('K dominants du contraste', lambda L: ensD(L, 2))):
        c, h, q = f(C_), f(H_), f(Q_)
        print(f'{etiq:36s} : corpus {len(c)} ; habillables {len(h)} ; quatre miroirs {len(q)} ; union {len(c | q)} ; corpus∩quatre miroirs {len(c & q)} ; corpus seul {len(c - q)} ; quatre miroirs seul {len(q - c)} ; habillables∩quatre miroirs {len(h & q)} ; habillables hors corpus {len(h - c)}')
    print()

    # Étape 3 : retour aux 64 carrés
    print('== Étape 3 — retour aux 64 carrés : les trois formes de chaque carré face aux signatures réalisées ==')
    Ct = TK.charger_carres()
    tousF = {}                       # clé du spectre d'un champ → {'rôle': {jeux}}
    for nom, L in S.items():
        for Wf, Wm, Wc in L:
            tousF.setdefault(cle(Wf), set()).add(('fixe', nom))
            tousF.setdefault(cle(Wm), set()).add(('mobile', nom))
    realisees_F = {cle(s[0]) for L in S.values() for s in L}
    realisees_M = {cle(s[1]) for L in S.values() for s in L}
    realisees_D = {accord(s[0]) for L in S.values() for s in L} | {accord(s[1]) for L in S.values() for s in L}
    # lecture 1 : même vecteur de poids ; lecture 2 : même ensemble de K dominants ; lecture 3 : forme spectrale compatible (K ≡ 0 mod 8)
    r1 = Counter()
    r2 = Counter()
    r3 = Counter()
    unif = []
    fixe_carre = Counter()
    for ci, c in enumerate(Ct):
        g = np.array([[{'J': 0, 'G': 1, 'B': 2}[x] for x in r] for r in c['g3']])
        fs = fixe_directe(g)
        if fs:
            unif.append(ci)
            fixe_carre['JGB'[fs[0]]] += 1
        for X in FORMES:
            W = wvec(c['M'][X])
            k = cle(W)
            r1[(X, 'fixe')] += k in realisees_F
            r1[(X, 'mobile')] += k in realisees_M
            r1[(X, 'fixe ou mobile')] += (k in realisees_F) or (k in realisees_M)
            r2[X] += accord(W) in realisees_D
            r3[(X, 'K ≡ 0 mod 8 (compatible avec une teinte fixe)')] += all(K % 8 == 0 for K in support(W))
            r3[(X, 'K ≡ 4 mod 8 seul')] += all(K % 8 == 4 for K in support(W))
    print(f'carrés dont le 3-teintes (jaune, gris, jonction) est une grille unifiée (critère exact, une teinte fixe) : {len(unif)} sur 64 ; teinte fixe : {dict(sorted(fixe_carre.items()))}')
    print('(a) spectre d\'une forme appartenant à l\'ensemble des signatures réalisées par une grille unifiée (tous jeux : corpus, quatre miroirs, habillables) :')
    for X in FORMES:
        print(f'    {NOM[X]:8s} : vecteur de poids identique à celui d\'une teinte fixe {r1[(X, "fixe")]}, d\'une teinte mobile {r1[(X, "mobile")]}, de l\'une ou l\'autre {r1[(X, "fixe ou mobile")]} ; mêmes K dominants (90 %) qu\'un champ réalisé {r2[X]} ; support compatible K ≡ 0 (mod 8) : {r3[(X, "K ≡ 0 mod 8 (compatible avec une teinte fixe)")]} (sur 64)')
    print('(b) teinte fixe : pour chaque forme dont le vecteur est celui d\'un champ de grille unifiée, le rôle de ce champ dans la grille et le jeu :')
    for X in FORMES:
        cnt = Counter()
        for ci, c in enumerate(Ct):
            k = cle(wvec(c['M'][X]))
            for role, jeu in sorted(tousF.get(k, ())):
                cnt[(role, jeu)] += 1
        print(f'    {NOM[X]:8s} : ' + ('; '.join(f'{r} dans {j} : {v}' for (r, j), v in sorted(cnt.items())) if cnt else 'aucune'))
    # (c) les 16 formes à accord de deux fréquences (K = 32, 128)
    sel = [(ci, X) for ci, c in enumerate(Ct) for X in FORMES if accord(wvec(c['M'][X])) == (32, 128)]
    print(f'(c) formes dont l\'accord à 90 % est {{K = 32, K = 128}} : {len(sel)} (carré, forme)')
    refs = [('corpus', S['corpus (512 grilles)']), ('habillables', S['habillables sur un cube']), ('288 entre les cases', S['quatre miroirs entre les cases']), ('3 200 par les centres', S['quatre miroirs par les centres'])]
    for nom, L in refs:
        fx = {cle(s[0]) for s in L}
        mb = {cle(s[1]) for s in L}
        ac = {accord(s[0]) for s in L} | {accord(s[1]) for s in L}
        n1 = sum(1 for ci, X in sel if cle(wvec(Ct[ci]['M'][X])) in fx)
        n2 = sum(1 for ci, X in sel if cle(wvec(Ct[ci]['M'][X])) in mb)
        n3 = sum(1 for ci, X in sel if (32, 128) in ac)
        print(f'    {nom:24s} : vecteur de poids identique à celui d\'une teinte fixe {n1}/{len(sel)} ; d\'une teinte mobile {n2}/{len(sel)} ; accord {{32, 128}} présent comme accord d\'un champ (fixe ou mobile) : {"oui" if n3 else "non"}')
    # distance la plus proche pour toutes les formes, par jeu
    def dist_min(W, L, i):
        A = np.array([s[i] for s in L])
        return float(np.sqrt(((A - W) ** 2).sum(1)).min())
    print('    distance minimale (norme L2 sur le vecteur W_K) au spectre d\'une teinte fixe du jeu, pour les 16 formes à {32, 128} :')
    for nom, L in refs:
        d = [dist_min(wvec(Ct[ci]['M'][X]), L, 0) for ci, X in sel]
        print(f'      {nom:24s} : min {min(d):.4f} ; max {max(d):.4f}')
    print('    distance minimale à l\'ensemble des champs fixes réalisés (tous jeux), pour les 192 formes : ')
    allf = [s for L in S.values() for s in L]
    dall = {}
    for X in FORMES:
        dd = [dist_min(wvec(Ct[ci]['M'][X]), allf, 0) for ci in range(64)]
        dm = [min(dist_min(wvec(Ct[ci]['M'][X]), allf, 0), dist_min(wvec(Ct[ci]['M'][X]), allf, 1)) for ci in range(64)]
        dall[X] = dm
        print(f'      {NOM[X]:8s} : à un champ fixe : distance nulle {sum(x < 1e-6 for x in dd)} ; médiane {np.median(dd):.4f} ; maximum {max(dd):.4f} ; à un champ fixe ou mobile : nulle {sum(x < 1e-6 for x in dm)}, médiane {np.median(dm):.4f}')
    print('liste des carrés dont une forme a un vecteur de poids réalisé par une grille unifiée (champ fixe ou mobile), forme(s) concernée(s) :')
    liste = []
    for ci, c in enumerate(Ct):
        fo = [NOM[X] for X in FORMES if cle(wvec(c['M'][X])) in (realisees_F | realisees_M)]
        if fo:
            liste.append((ci, fo))
    print('   ' + ' ; '.join(f'({Ct[ci]["rang"]},{Ct[ci]["col"]}) {"+".join(fo)}' for ci, fo in liste))
    print(f'   nombre de carrés : {len(liste)} sur 64')
    print()

    # Étape 4 : collisions
    print('== Étape 4 — collisions : grilles du corpus qui partagent un spectre pondéré avec une grille non unifiée ==')
    nb_tot, non = non_unifiees()
    print(f'population de grilles non unifiées : parmi les {nb_tot} grilles distinctes Φ(n, A, B) de tous les couples ordonnés des familles du référent 360, {len(non)} ne sont unifiées pour aucune teinte fixe ; plus les {64 - len(unif)} carrés non unifiés ; total {len(non) + 64 - len(unif)}')
    carres_non = [np.array([[{'J': 0, 'G': 1, 'B': 2}[x] for x in r] for r in Ct[ci]['g3']]) for ci in range(64) if ci not in unif]
    pop = non + carres_non
    ms_non = defaultdict(list)
    ct_non = defaultdict(list)
    for i, g in enumerate(pop):
        ms_non[multiset(g)].append(i)
        for z in range(3):
            a, b = [t for t in range(3) if t != z]
            ct_non[cle(wvec((g == a).astype(float) - (g == b).astype(float)))].append(i)
    coll1, coll2 = [], []
    for ig, (g, f, h) in enumerate(corpus):
        k = tuple(sorted(cle(wvec(g == t)) for t in range(3)))
        if k in ms_non:
            coll1.append((ig, ms_non[k]))
        a, b = [t for t in range(3) if t != f]
        kc = cle(wvec((g == a).astype(float) - (g == b).astype(float)))
        if kc in ct_non:
            coll2.append((ig, ct_non[kc]))
    spect_corpus = len({tuple(sorted(cle(wvec(g == t)) for t in range(3))) for g, f, h in corpus})
    print(f'lecture A (mêmes spectres pondérés des trois teintes, à permutation des teintes près) : {len(coll1)} grilles du corpus sur {len(corpus)} partagent leur triplet de spectres avec au moins une grille non unifiée ({len({tuple(sorted(cle(wvec(corpus[i][0] == t)) for t in range(3))) for i, _ in coll1})} triplets sur {spect_corpus} distincts) ; nombre de grilles non unifiées concernées : {len({j for _, js in coll1 for j in js})}')
    print(f'lecture B (même spectre pondéré du champ de contraste, la teinte nulle étant la fixe pour le corpus, l\'une des trois pour la grille non unifiée) : {len(coll2)} grilles du corpus sur {len(corpus)} ; grilles non unifiées concernées : {len({j for _, js in coll2 for j in js})}')
    tri = defaultdict(list)
    for ig, (g, f, h) in enumerate(corpus):
        tri[tuple(sorted(cle(wvec(g == t)) for t in range(3)))].append(ig)
    print(f'dans le corpus lui-même : {len(corpus)} grilles, {len(tri)} spectres pondérés (triplets) distincts ; grilles par spectre : {dict(sorted(Counter(len(v) for v in tri.values()).items()))}')
    mo = orbites_motifs(corpus)
    trim = Counter(tuple(sorted(cle(wvec(g == t)) for t in range(3))) for g, f, h in mo)
    print(f'                          {len(mo)} motifs (modulo σ et teintes), {len(trim)} spectres distincts ; motifs par spectre : {dict(sorted(Counter(trim.values()).items()))} (collisions entre grilles toutes deux unifiées)')
    spec_hab = {tuple(sorted(cle(wvec(g == t)) for t in range(3))) for g, f, h in corpus if h}
    spec_non = {tuple(sorted(cle(wvec(g == t)) for t in range(3))) for g, f, h in corpus if not h}
    print(f'habillables et non habillables du corpus : {len(spec_hab)} spectres portés par des grilles habillables, {len(spec_non)} par des grilles non habillables ; communs aux deux : {len(spec_hab & spec_non)} ; spectres du corpus sans aucune grille habillable : {len(spec_non - spec_hab)}')
    print('exemples de la lecture A (indices dans le corpus ; la planche les dessine) :', [ig for ig, _ in coll1[:6]])
    print()
    return S, corpus, pop, coll1, coll2, ok


def planches(S, corpus, pop, coll1, coll2):
    from PIL import Image, ImageDraw
    sortie = os.path.join(RACINE, 'docs', 'triskele-cubes')
    os.makedirs(sortie, exist_ok=True)
    COUL = [(102, 45, 145), (238, 42, 123), (251, 176, 64)]
    PX = 10

    def dessin(g):
        im = Image.new('RGB', (N * PX, N * PX))
        d = ImageDraw.Draw(im)
        for r in range(N):
            for c in range(N):
                d.rectangle([c * PX, r * PX, (c + 1) * PX - 1, (r + 1) * PX - 1], fill=COUL[g[r, c]])
        return im

    # 1. deux motifs du corpus (modulo σ et teintes) qui partagent le même spectre pondéré : le motif d'origine à côté
    mo = orbites_motifs(corpus)
    par = defaultdict(list)
    for g, f, h in mo:
        par[tuple(sorted(cle(wvec(g == t)) for t in range(3)))].append(g)
    paires = [v[:2] for v in par.values() if len(v) >= 2][:8]
    W = 2 * (N * PX + 8) + 8
    H = len(paires) * (N * PX + 8) + 8
    im = Image.new('RGB', (W, H), (255, 255, 255))
    for row, (g1, g2) in enumerate(paires):
        im.paste(dessin(g1), (8, 8 + row * (N * PX + 8)))
        im.paste(dessin(g2), (8 + N * PX + 8, 8 + row * (N * PX + 8)))
    im.save(os.path.join(sortie, 'planche-memes-spectres-corpus.png'))
    print('image écrite : docs/triskele-cubes/planche-memes-spectres-corpus.png')
    # 2. les carrés : motif d'origine, les trois formes, et la grille du corpus dont une teinte mobile a le spectre de la jonction
    Ct = TK.charger_carres()
    FM = {'J': (241, 161, 2), 'G': (148, 171, 188), 'B': (60, 60, 60)}
    COUL4 = {'jaune': (241, 161, 2), 'vert': (148, 171, 188), 'rouge': (235, 103, 37), 'bleu': (49, 98, 135)}
    cle_mob = {}
    for g, f, h in corpus:
        for t in range(3):
            if t != f:
                cle_mob.setdefault(cle(wvec(g == t)), g)
    choisis = [0, 1, 2, 3, 8, 20, 36, 63]
    W = 5 * (N * PX + 8) + 8
    H = len(choisis) * (N * PX + 8) + 8
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for row, i in enumerate(choisis):
        c = Ct[i]
        y0 = 8 + row * (N * PX + 8)
        x = 8
        for r in range(N):
            for cc in range(N):
                d.rectangle([x + cc * PX, y0 + r * PX, x + (cc + 1) * PX - 1, y0 + (r + 1) * PX - 1], fill=COUL4[c['g4'][r][cc]])
        for X in FORMES:
            x += N * PX + 8
            for r in range(N):
                for cc in range(N):
                    d.rectangle([x + cc * PX, y0 + r * PX, x + (cc + 1) * PX - 1, y0 + (r + 1) * PX - 1], fill=FM[X] if c['M'][X][r, cc] else (245, 240, 228))
        x += N * PX + 8
        gm = cle_mob.get(cle(wvec(c['M']['B'])))
        if gm is not None:
            im.paste(dessin(gm), (x, y0))
    im.save(os.path.join(sortie, 'planche-carres-et-spectre-corpus.png'))
    print('image écrite : docs/triskele-cubes/planche-carres-et-spectre-corpus.png')


def tout():
    S, corpus, pop, coll1, coll2, ok = rapport()
    return S, corpus, pop, coll1, coll2


def main():
    arg = sys.argv[1:]
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        S, corpus, pop, coll1, coll2 = tout()
    texte = tampon.getvalue()
    if '--verifie' in arg:
        attendu = open(SORTIE, encoding='utf-8').read()
        if texte != attendu:
            for i, (x, y) in enumerate(itertools.zip_longest(attendu.splitlines(), texte.splitlines())):
                if x != y:
                    print(f'ÉCART ligne {i + 1} :\n  attendu : {x}\n  obtenu  : {y}')
                    break
            sys.exit(1)
        print(f'OK    la sortie ({len(texte.splitlines())} lignes) est celle de docs/triskele-cubes-spectre-d-abord-sortie.txt')
        return
    sys.stdout.write(texte)
    if '--ecrire' in arg:
        open(SORTIE, 'w', encoding='utf-8').write(texte)
    if '--planches' in arg:
        planches(S, corpus, pop, coll1, coll2)


if __name__ == '__main__':
    main()
