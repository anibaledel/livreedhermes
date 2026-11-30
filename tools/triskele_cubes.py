#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
"""
triskele_cubes.py — test de l'intuition « triskèle de compléments aux angles »
des cubes (prompt 322). Lecture seule sur les données ; rien n'est écrit sauf
avec --planches (images) ; aucun sens n'est attribué aux motifs.

Les 64 carrés : les 64 assemblages d'ordre 12 de data/transcription-64.json
(quatre blocs 6×6 du damier de data/referent_256_v3.json, lus par
tools/lldh_commun.py::assemblage). Trois formes par carré :
    jaune = les cases « jaune » ; gris = les cases « vert » (#94abbc, gris-bleu) ;
    jonction = l'union des cases « bleu » et « rouge ».
σ = la translation (6, 6) du tore 12×12. « Complément » = l'effet de σ.

Usage : python3 tools/triskele_cubes.py            imprime tous les nombres
        python3 tools/triskele_cubes.py --verifie  recompare à docs/triskele-cubes-sortie.txt
        python3 tools/triskele_cubes.py --planches écrit docs/triskele-cubes/*.png
"""
import io
import itertools
import json
import os
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import cube_edges as CE  # noqa: E402
from lldh_commun import assemblage, carres  # noqa: E402

N = 12
FORMES = ('J', 'G', 'B')                 # jaune, gris, jonction bleu∪rouge
NOM = {'J': 'jaune', 'G': 'gris', 'B': 'jonction'}
FUSION = {'jaune': 'J', 'vert': 'G', 'rouge': 'B', 'bleu': 'B'}
SORTIE = os.path.join(RACINE, 'docs', 'triskele-cubes-sortie.txt')
NSEUIL = 6                               # « à n cases près »


def sigma(m):
    return np.roll(np.roll(m, 6, 0), 6, 1)


# ── Données : les 64 carrés, leurs trois masques ────────────────────────────
def charger_carres():
    G = carres()
    T = json.load(open(os.path.join(RACINE, 'data', 'transcription-64.json'), encoding='utf-8'))['assemblages']
    out = []
    for t in T:
        g4 = assemblage(G, t['rang'], t['colonne'])
        g3 = np.array([[FUSION[x] for x in r] for r in g4])
        out.append({'rang': t['rang'], 'col': t['colonne'], 'fond': t['fond'], 'g4': np.array(g4),
                    'g3': g3, 'M': {f: (g3 == f) for f in FORMES}})
    return out


def hist(valeurs):
    c = Counter(valeurs)
    return ', '.join(f'{k}:{c[k]}' for k in sorted(c))


# ── Étape 2 ─────────────────────────────────────────────────────────────────
def etape2(C):
    print('== Étape 2 — les trois masques de chacun des 64 carrés ==')
    tailles = Counter(tuple(int(c['M'][f].sum()) for f in FORMES) for c in C)
    part = all((sum(c['M'][f].astype(int) for f in FORMES) == 1).all() for c in C)
    print(f'tailles (jaune, gris, jonction) : {dict(tailles)}')
    print(f'les trois masques partitionnent la grille 12×12 : {"oui, 64 carrés sur 64" if part else "NON"}')
    print(f'fonds (familles retenues pour l\'étape 3) : {dict(Counter(c["fond"] for c in C))}')
    print(f'cases des quatre couleurs avant fusion (jaune, vert, rouge, bleu) : '
          f'{dict(Counter(tuple(sorted(Counter(c["g4"].ravel().tolist()).items())) for c in C))}')
    print()


# ── Étape 3 ─────────────────────────────────────────────────────────────────
def etape3(C):
    print('== Étape 3 — superpositions deux à deux ==')
    print('Dans un même carré : pour deux formes distinctes, ∩ = 0, ∪ = 96, Δ = 96 (partition) ; 64 carrés sur 64.')
    print('Entre deux carrés a < b (X dans a, Y dans b) : |X∪Y| = 96 − |X∩Y| et |XΔY| = 96 − 2|X∩Y|, donc ∩ suffit.')
    for etiq, paires in (('toutes les paires de carrés', list(itertools.combinations(range(64), 2))),
                         ('paires d\'un même fond', [(a, b) for a, b in itertools.combinations(range(64), 2) if C[a]['fond'] == C[b]['fond']])):
        print(f'-- {etiq} : {len(paires)} paires')
        print('   X dans a, Y dans b : min / moyenne / max de |X∩Y| ; nombre de paires à masques identiques (∩ = 48) ; à masques disjoints (∩ = 0)')
        for X in FORMES:
            for Y in FORMES:
                v = [int((C[a]['M'][X] & C[b]['M'][Y]).sum()) for a, b in paires]
                if X != Y:
                    v += [int((C[b]['M'][X] & C[a]['M'][Y]).sum()) for a, b in paires]
                print(f'   {NOM[X]:8s} ∩ {NOM[Y]:8s} : {min(v):3d} / {sum(v) / len(v):6.2f} / {max(v):3d} ; ∩=48 : {sum(x == 48 for x in v)} ; ∩=0 : {sum(x == 0 for x in v)}')
    print()


# ── Étape 4 ─────────────────────────────────────────────────────────────────
def etape4(C):
    print('== Étape 4 — demi-période : M, σM, complément de M ==')
    print('Le complément de M dans la grille a 96 cases, M en a 48 : σM = complément(M) est impossible par la taille (σ est une bijection).')
    for X in FORMES:
        rel = Counter()
        for c in C:
            m = c['M'][X]
            s = sigma(m)
            if (s == m).all():
                rel['σM = M'] += 1
            elif (s == ~m).all():
                rel['σM = complément'] += 1
            else:
                autre = [Y for Y in FORMES if Y != X and (s == c['M'][Y]).all()]
                rel[f'σM = {NOM[autre[0]]}' if autre else 'aucun des deux (ni une autre forme)'] += 1
        print(f'{NOM[X]:8s} : ' + ' ; '.join(f'{k} : {v}' for k, v in sorted(rel.items())))
    tot = Counter()
    for c in C:
        tot[tuple(next((Y for Y in FORMES if (sigma(c['M'][X]) == c['M'][Y]).all()), '?') for X in FORMES)] += 1
    print('image de (jaune, gris, jonction) par σ, forme par forme (? = pas une des trois formes) : ' + ' ; '.join(f'{k} : {v}' for k, v in sorted(tot.items())))
    for fond in sorted({c['fond'] for c in C}):
        sous = [c for c in C if c['fond'] == fond]
        print(f'  fond {fond} ({len(sous)} carrés) : jaune fixé {sum((sigma(c["M"]["J"]) == c["M"]["J"]).all() for c in sous)}, '
              f'gris fixé {sum((sigma(c["M"]["G"]) == c["M"]["G"]).all() for c in sous)}, jonction fixée {sum((sigma(c["M"]["B"]) == c["M"]["B"]).all() for c in sous)}')
    print()


# ── Étape 5 ─────────────────────────────────────────────────────────────────
def modes_plaque():
    """ψ_{m,n}± = cos(mπx)cos(nπy) ± cos(nπx)cos(mπy), x = (c+½)/12, 0 ≤ m ≤ n ≤ 6 (ψ_{m,m} = cos·cos)."""
    x = (np.arange(N) + .5) / N
    out = []
    for m in range(7):
        for n in range(m, 7):
            a = np.outer(np.cos(m * np.pi * x), np.cos(n * np.pi * x))
            b = np.outer(np.cos(n * np.pi * x), np.cos(m * np.pi * x))
            if m == n:
                out.append((f'({m},{n})', a))
            else:
                out.append((f'({m},{n})+', a + b))
                out.append((f'({m},{n})−', a - b))
    return out


def etape5(C):
    print('== Étape 5 — forme × mode de plaque carrée ==')
    print('Définition retenue (le texte de la note Chladni n\'est pas dans le dépôt, seule sa fiche Zenodo l\'est) :')
    print('  mode ψ± = cos(mπx)cos(nπy) ± cos(nπx)cos(mπy) échantillonné au centre des 144 cases (x=(c+½)/12), 0≤m≤n≤6 ;')
    print('  aplats = régions de signe {ψ>0} et {ψ<0} (les cases où |ψ|<1e-9 ne sont dans aucun aplat) ;')
    print('  distance d(forme, mode) = min sur les 64 carrés, les 2 aplats, la forme et son complément, de |forme Δ aplat|.')
    modes = modes_plaque()
    print(f'  {len(modes)} modes ; seuil « à n cases près » : n = {NSEUIL}')
    meilleur = {X: (10 ** 9, None) for X in FORMES}
    ex = {X: 0 for X in FORMES}
    pres = {X: 0 for X in FORMES}
    lignes = []
    for nom, psi in modes:
        regs = [psi > 1e-9, psi < -1e-9]
        row = []
        for X in FORMES:
            dmin = 10 ** 9
            nex = npres = 0
            for i, c in enumerate(C):
                for m in (c['M'][X], ~c['M'][X]):
                    for r in regs:
                        d = int((m ^ r).sum())
                        dmin = min(dmin, d)
                        nex += d == 0
                        npres += d <= NSEUIL
            row.append((dmin, nex, npres))
            ex[X] += nex
            pres[X] += npres
            if dmin < meilleur[X][0]:
                meilleur[X] = (dmin, nom)
        lignes.append((nom, row))
    print('  mode      jaune(d,exact,≤n)   gris(d,exact,≤n)   jonction(d,exact,≤n)   [d = distance minimale ; exact = nombre de (carré, aplat, forme ou complément) à 0 ; ≤n = à ≤ 6 cases]')
    for nom, row in lignes:
        print(f'  {nom:9s} ' + '   '.join(f'{d:3d},{e:3d},{p:3d}' for d, e, p in row))
    print('  Inclusion (forme ⊂ aplat, sans complément, mode (0,0) exclu car constant) : minimum de |forme \\ aplat| sur les 64 carrés, 49 modes, 2 aplats ; nombre de cas où la forme est entièrement dans un aplat')
    for X in FORMES:
        dm, nb = 10 ** 9, 0
        for nom, psi in modes:
            if nom == '(0,0)':
                continue          # ψ constant : l'aplat est la grille entière, inclusion triviale
            for c in C:
                for r in (psi > 1e-9, psi < -1e-9):
                    d = int((c['M'][X] & ~r).sum())
                    dm = min(dm, d)
                    nb += d == 0
        print(f'  {NOM[X]:8s} : minimum {dm} ; formes entièrement incluses dans un aplat : {nb} cas')
    for X in FORMES:
        print(f'{NOM[X]:8s} : distance minimale {meilleur[X][0]} (mode {meilleur[X][1]}) ; coïncidences exactes {ex[X]} ; à ≤ {NSEUIL} cases {pres[X]}')
    print()


# ── Étape 6 ─────────────────────────────────────────────────────────────────
NOMS = CE.NOMS_FACES


def centre(face, r, c):
    O, ec, er = CE.FACES[face]
    return tuple(int(round(2 * (O[k] + ec[k] * (c + .5) + er[k] * (r + .5)))) for k in range(3))   # coordonnées ×2


CENTRES = {(NOMS.index(f), r, c): centre(f, r, c) for f in NOMS for r in range(N) for c in range(N)}
INV_CENTRES = {v: k for k, v in CENTRES.items()}
SOMMETS = list(itertools.product((0, 24), repeat=3))        # coordonnées ×2 : 0 ou 24


PERMS = {'r': (2, 0, 1), 's01': (1, 0, 2), 's02': (2, 1, 0), 's12': (0, 2, 1)}


def voisinage(v, k, perm='r'):
    """Cases de surface à distance ≤ k du sommet v dans chaque coordonnée (3 blocs k×k), avec leur image par la
    rotation d'ordre 3 ('r') ou par la réflexion échangeant deux des trois faces ('sij' : seules les cases des
    faces i et j sont gardées ; la case image est sur l'autre face)."""
    sgn = [1 if v[i] == 0 else -1 for i in range(3)]
    pm = PERMS[perm]
    cases = []
    for (f, r, c), p in CENTRES.items():
        q = [abs(p[i] - v[i]) for i in range(3)]
        if all(x <= 2 * k for x in q) and min(q) == 0:
            if perm != 'r':
                i, j = int(perm[1]), int(perm[2])
                if q[i] != 0 and q[j] != 0:
                    continue
            qp = (q[pm[0]], q[pm[1]], q[pm[2]])
            pp = tuple(v[i] + sgn[i] * qp[i] for i in range(3))
            cases.append(((f, r, c), INV_CENTRES[pp]))
    return cases


VOIS = {}
for _v in SOMMETS:
    for _k in (1, 6):
        _c = voisinage(_v, _k)
        P = np.array([p for p, q in _c])
        Q = np.array([q for p, q in _c])
        VOIS[(_v, _k)] = (P, Q, sorted(set(P[:, 0].tolist())))
        for _s in ('s01', 's02', 's12'):
            _c = voisinage(_v, _k, _s)
            VOIS[(_v, _k, _s)] = (np.array([p for p, q in _c]), np.array([q for p, q in _c]), sorted(set(np.array([p for p, q in _c])[:, 0].tolist())))
COMBOS = np.array(list(itertools.product(range(8), repeat=3)))


def habillages(g, pi):
    """TOUS les habillages (k_0..k_5) respectant la règle d'arête."""
    R = CE.variantes(g)
    adm = {}
    for (i, j), cell in CE.ARETES.items():
        adm[(i, j)] = {(a, b) for a in range(8) for b in range(8)
                       if all(R[b][r2][c2] == pi[R[a][r1][c1]] for (r1, c1), (r2, c2) in cell)}
        if not adm[(i, j)]:
            return R, []
    sol = []

    def rec(ks):
        i = len(ks)
        if i == 6:
            sol.append(tuple(ks))
            return
        for k in range(8):
            if all((ks[j], k) in adm[(j, i)] for j in range(i) if (j, i) in adm):
                rec(ks + [k])
    rec([])
    return R, sol


def tests_sommets(R, sol, pi):
    """Pour chaque sommet v, k ∈ {1, 6} et teinte t (0..2 = V, M, O) : tableaux booléens (un par habillage) de
    T1 (invariance par r) et T2 (complément : teinte(r(p)) = π(teinte(p))) ; T0 (angles sur la teinte fixée)."""
    Ra = np.array([[['VMO'.index(x) for x in r] for r in m] for m in R])           # (8, 12, 12)
    pia = [('VMO'.index(pi[t])) for t in 'VMO']
    D = np.array(sol)
    res = {}
    for v in SOMMETS:
        for k in (1, 6):
            P, Q, faces = VOIS[(v, k)]
            pos = {f: i for i, f in enumerate(faces)}
            TP = Ra[COMBOS[:, [pos[f] for f in P[:, 0]]], P[:, 1], P[:, 2]]
            TQ = Ra[COMBOS[:, [pos[f] for f in Q[:, 0]]], Q[:, 1], Q[:, 2]]
            idx = (D[:, faces[0]], D[:, faces[1]], D[:, faces[2]])
            for t in range(3):
                inv = ((TP == t) == (TQ == t)).all(1).reshape(8, 8, 8)
                comp = ((TQ == t) == (TP == pia[t])).all(1).reshape(8, 8, 8)
                res[(v, k, t, 'T1')] = inv[idx]
                res[(v, k, t, 'T2')] = comp[idx]
            for sg in ('s01', 's02', 's12'):
                P3, Q3, _ = VOIS[(v, k, sg)]
                TP3 = Ra[COMBOS[:, [pos[f] for f in P3[:, 0]]], P3[:, 1], P3[:, 2]]
                TQ3 = Ra[COMBOS[:, [pos[f] for f in Q3[:, 0]]], Q3[:, 1], Q3[:, 2]]
                for t in range(3):
                    res[(v, k, t, sg)] = ((TQ3 == t) == (TP3 == pia[t])).all(1).reshape(8, 8, 8)[idx]
            if k == 1:
                fixe = [t for t in range(3) if pia[t] == t][0]
                res[(v, 'T0')] = (TP == fixe).all(1).reshape(8, 8, 8)[idx]
    return res


def etape6(C):
    print('== Étape 6 — angles des cubes ==')
    doc = json.load(open(CE.DATA, encoding='utf-8'))
    layer_of, familles = CE.familles_depuis_referent_360(doc)
    corpus = {}      # grille (octets) → liste de (famille, a, b, n)
    retenus = []     # (famille, a, b, n, g, pi, R, dressings)
    for f, a, b in CE.couples_unifies(familles, layer_of):
        A, B = familles[f][a], familles[f][b]
        pi = CE.involution(A, B)
        for n in range(64):
            g = CE.phi(n, A, B, layer_of)
            corpus.setdefault(np.array(g).tobytes(), []).append((f, a, b, n))
            R, sol = habillages(g, pi)
            if sol:
                retenus.append((f, a, b, n, g, pi, R, sol))
    grilles_retenues = {np.array(x[4]).tobytes() for x in retenus}
    fam_ret = sorted({x[0] for x in retenus})
    print(f'triplets du corpus : {sum(len(v) for v in corpus.values())} ; grilles distinctes : {len(corpus)}')
    print(f'triplets habillables : {len(retenus)} ; grilles distinctes : {len(grilles_retenues)} ; familles : {fam_ret}')
    nd = Counter(len(x[7]) for x in retenus)
    print(f"nombre d'habillages (éléments (k_0..k_5) de D4^6 respectant la règle d'arête) par triplet habillable : {dict(sorted(nd.items()))}")
    lien = {}
    for i, c in enumerate(C):
        for p in itertools.permutations('VMO'):
            h = np.array([[dict(zip(FORMES, p))[x] for x in r] for r in c['g3']])
            if h.tobytes() in corpus:
                lien[i] = (dict(zip(FORMES, p)), corpus[h.tobytes()], h.tobytes() in grilles_retenues)
                break
    print(f'carrés (sur 64) qui sont une grille du corpus (à renommage de teintes près) : {len(lien)} ; habillables : {sum(1 for v in lien.values() if v[2])}')
    for i, (rename, ts, ok) in sorted(lien.items()):
        print(f'  carré ({C[i]["rang"]},{C[i]["col"]}) fond {C[i]["fond"]} : jaune={rename["J"]}, gris={rename["G"]}, jonction={rename["B"]} ; {ts[0][0]} ({ts[0][1]},{ts[0][2]}) n={ts[0][3]} ; habillable : {"oui" if ok else "non"}')
    print()
    print("-- Définition : sommet v (8), trois faces qui s'y rejoignent, rotation r d'ordre 3 autour de la diagonale du cube passant par v ;")
    print("   case p du voisinage (blocs k×k des trois faces ; k = 1 : les trois cases d'angle ; k = 6 : trois quadrants), r(p) sa case image sur la face suivante.")
    print("   (T0) angle : les trois cases d'angle portent la teinte fixée par π (Proposition 1).")
    print("   (T1) invariance : la forme X vue autour du sommet est invariante par r : X(r(p)) = X(p) pour toute case p du voisinage.")
    print("   (T2) complément : sur la face suivante la forme est son complément par la demi-période : teinte(r(p)) = π(teinte(p)) pour toute case p.")
    sig_ok = all(np.array_equal(sigma(np.array(x[4])), np.vectorize(lambda t, pi=x[5]: pi[t])(np.array(x[4]))) for x in retenus)
    print(f'   π échange les deux teintes mobiles et fixe la troisième ; g∘σ = π∘g sur les {len(retenus)} triplets habillables : {"oui" if sig_ok else "NON"}')
    print("   (T3) triskèle : chacune des trois réflexions s_ij (plan contenant la diagonale, échangeant les faces i et j) envoie la forme sur son complément :")
    print("        teinte(s_ij(p)) = π(teinte(p)) pour toute case p des faces i et j (à k = 1 c'est la règle d'arête elle-même) ; (T3) = les trois réflexions ensemble.")
    print('   Remarque : (T1) et (T2) ensemble donnent teinte = π³(teinte) = π(teinte) : elles ne peuvent tenir ensemble que sur la teinte fixée par π.')
    tests = {}
    stats = defaultdict(Counter)       # (famille, clé) → compteurs sur (habillage, sommet)
    grilles = defaultdict(Counter)     # (famille, clé) → compteurs sur grilles (≥ 1 habillage dont les 8 sommets vérifient)
    for x in retenus:
        f, a, b, n, g, pi, R, sol = x
        res = tests_sommets(R, sol, pi)
        tests[(f, a, b, n)] = res
        fixe = 'VMO'.index(next(t for t in 'VMO' if pi[t] == t))
        mob = [t for t in range(3) if t != fixe]
        roles = {fixe: 'fixe', mob[0]: 'mobile1', mob[1]: 'mobile2'}
        t0 = np.array([res[(v, 'T0')] for v in SOMMETS])
        stats[(f, 'T0')]['vrai'] += int(t0.sum())
        stats[(f, 'T0')]['total'] += t0.size
        grilles[(f, 'T0')]['vrai'] += int(t0.all(0).any())
        grilles[(f, 'T0')]['total'] += 1
        for k in (1, 6):
            for t in range(3):
                for T in ('T1', 'T2', 'T3'):
                    if T == 'T3':
                        arr = np.array([res[(v, k, t, 's01')] & res[(v, k, t, 's02')] & res[(v, k, t, 's12')] for v in SOMMETS])
                    else:
                        arr = np.array([res[(v, k, t, T)] for v in SOMMETS])
                    cle = (f, f'{T} k={k} {roles[t]}')
                    stats[cle]['vrai'] += int(arr.sum())
                    stats[cle]['total'] += arr.size
                    grilles[cle]['vrai'] += int(arr.all(0).any())
                    grilles[cle]['total'] += 1
    print('-- Résultats par famille : « (habillage, sommet) » = un sommet d\'un habillage ; « grilles » = grilles dont au moins un habillage vérifie l\'énoncé aux 8 sommets.')
    for f in fam_ret:
        nt = sum(1 for x in retenus if x[0] == f)
        print(f'famille {f} : {nt} triplets habillables, {sum(len(x[7]) for x in retenus if x[0] == f)} habillages')
        s, g_ = stats[(f, 'T0')], grilles[(f, 'T0')]
        print(f'   T0 (angles sur la teinte fixée par π) : {s["vrai"]} / {s["total"]} (habillage, sommet) ; {g_["vrai"]} / {g_["total"]} grilles')
        for k in (1, 6):
            for role in ('fixe', 'mobile1', 'mobile2'):
                for T, nom in (('T1', 'invariance'), ('T2', 'complément'), ('T3', 'triskèle')):
                    s, g_ = stats[(f, f'{T} k={k} {role}')], grilles[(f, f'{T} k={k} {role}')]
                    print(f'   k={k} teinte {role:8s} {T} {nom:10s} : {s["vrai"]:7d} / {s["total"]:7d} (habillage, sommet) ; {g_["vrai"]:3d} / {g_["total"]:3d} grilles')
    print("-- Les carrés ci-dessus qui sont habillables, forme par forme (au moins un habillage dont les 8 sommets vérifient, k = 6) :")
    for i, (rename, ts, ok) in sorted(lien.items()):
        if not ok:
            continue
        res = tests[ts[0]]
        ligne = []
        for forme in FORMES:
            t = 'VMO'.index(rename[forme])
            o1 = bool(np.array([res[(v, 6, t, 'T1')] for v in SOMMETS]).all(0).any())
            o2 = bool(np.array([res[(v, 6, t, 'T2')] for v in SOMMETS]).all(0).any())
            o3 = bool(np.array([res[(v, 6, t, 's01')] & res[(v, 6, t, 's02')] & res[(v, 6, t, 's12')] for v in SOMMETS]).all(0).any())
            ligne.append(f'{NOM[forme]} T1 {"oui" if o1 else "non"} T2 {"oui" if o2 else "non"} T3 {"oui" if o3 else "non"}')
        print(f'   carré ({C[i]["rang"]},{C[i]["col"]}) : ' + ' ; '.join(ligne))
    print()
    return retenus, lien


def retenus_par(retenus, t):
    return next(x for x in retenus if (x[0], x[1], x[2], x[3]) == t)


# ── Planches ─────────────────────────────────────────────────────────────────
def planches(C, lien):
    from PIL import Image, ImageDraw
    sortie = os.path.join(RACINE, 'docs', 'triskele-cubes')
    os.makedirs(sortie, exist_ok=True)
    COUL = {'jaune': (241, 161, 2), 'vert': (148, 171, 188), 'rouge': (235, 103, 37), 'bleu': (49, 98, 135)}
    FM = {'J': (241, 161, 2), 'G': (148, 171, 188), 'B': (60, 60, 60)}
    PX = 14

    def dessin(grille, coul):
        im = Image.new('RGB', (N * PX, N * PX))
        d = ImageDraw.Draw(im)
        for r in range(N):
            for c in range(N):
                d.rectangle([c * PX, r * PX, (c + 1) * PX - 1, (r + 1) * PX - 1], fill=coul(grille[r][c]))
        return im

    def masque(m, col):
        return dessin(m, lambda v: col if v else (245, 240, 228))

    def planche(nom, lignes, en_tete):
        W = max(len(l) for l in lignes) * (N * PX + 8) + 8
        H = len(lignes) * (N * PX + 8) + 8
        im = Image.new('RGB', (W, H), (255, 255, 255))
        for i, l in enumerate(lignes):
            for j, x in enumerate(l):
                im.paste(x, (8 + j * (N * PX + 8), 8 + i * (N * PX + 8)))
        im.save(os.path.join(sortie, nom))
        return nom

    choisis = [0, 1, 2, 3, 8, 20, 36, 63]
    L1 = []
    for i in choisis:
        c = C[i]
        L1.append([dessin(c['g4'], lambda v: COUL[v]), masque(c['M']['J'], FM['J']), masque(c['M']['G'], FM['G']), masque(c['M']['B'], FM['B']),
                   masque(sigma(c['M']['J']), FM['J']), masque(sigma(c['M']['G']), FM['G']), masque(sigma(c['M']['B']), FM['B'])])
    planche('planche-masques.png', L1, '')
    L2 = []
    for i in choisis:
        c = C[i]
        J, Gm, B = c['M']['J'], c['M']['G'], c['M']['B']
        L2.append([dessin(c['g4'], lambda v: COUL[v]),
                   dessin(J.astype(int) + 2 * sigma(J).astype(int), lambda v: [(245, 240, 228), (241, 161, 2), (120, 120, 200), (80, 160, 80)][v]),
                   dessin(Gm.astype(int) + 2 * sigma(Gm).astype(int), lambda v: [(245, 240, 228), (148, 171, 188), (120, 120, 200), (80, 160, 80)][v]),
                   dessin(B.astype(int) + 2 * sigma(B).astype(int), lambda v: [(245, 240, 228), (60, 60, 60), (120, 120, 200), (80, 160, 80)][v])])
    planche('planche-formes-et-demi-periode.png', L2, '')
    # Chladni : les meilleures coïncidences, le motif d'origine à côté
    modes = dict(modes_plaque())
    L3 = []
    for X in FORMES:
        meilleur = (10 ** 9, None)
        for nom, psi in modes.items():
            for i, c in enumerate(C):
                for m in (c['M'][X], ~c['M'][X]):
                    for r, sg in ((psi > 1e-9, '+'), (psi < -1e-9, '-')):
                        d = int((m ^ r).sum())
                        if d < meilleur[0]:
                            meilleur = (d, (nom, i, m, r))
        nom, i, m, r = meilleur[1]
        L3.append([dessin(C[i]['g4'], lambda v: COUL[v]), masque(m, FM[X]), masque(r, (90, 90, 90))])
    planche('planche-chladni-meilleures-coincidences.png', L3, '')
    print('images écrites dans docs/triskele-cubes/ :', sorted(os.listdir(sortie)))


# ── Programme principal ─────────────────────────────────────────────────────
def tout():
    C = charger_carres()
    print(f'Triskèle de compléments aux angles — {len(C)} carrés (assemblages d\'ordre 12 de data/transcription-64.json)\n')
    etape2(C)
    etape3(C)
    etape4(C)
    etape5(C)
    retenus, lien = etape6(C)
    return C, lien


def main():
    arg = sys.argv[1:]
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        C, lien = tout()
    texte = tampon.getvalue()
    if '--verifie' in arg:
        attendu = open(SORTIE, encoding='utf-8').read()
        if texte != attendu:
            a, b = attendu.splitlines(), texte.splitlines()
            for i, (x, y) in enumerate(itertools.zip_longest(a, b)):
                if x != y:
                    print(f'ÉCART ligne {i + 1} :\n  attendu : {x}\n  obtenu  : {y}')
                    break
            sys.exit(1)
        print(f'OK    la sortie ({len(texte.splitlines())} lignes) est celle de docs/triskele-cubes-sortie.txt')
        return
    sys.stdout.write(texte)
    if '--ecrire' in arg:
        open(SORTIE, 'w', encoding='utf-8').write(texte)
    if '--planches' in arg:
        planches(C, lien)


if __name__ == '__main__':
    main()
