#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
lecture_cubes_quatre_axes.py — cinq vérifications sur la lecture binaire des cubes à quatre axes, pour l'article « Unified Patterns » (prompt 303, qui remplace les 298 et 301 ; suite de tools/orbites_produits_quatre_axes.py).

Mêmes objets que les outils précédents : les grilles parfaites (6 976 : 576 entre les cases, a = 11, et 6 400 par les centres, a = 0), leurs CUBES (même teinte fixe, même socle : 20 = 5 + 15), les UNITÉS d'un cube (paires d'orbites {O, σO} dont la teinte n'est pas la teinte fixe ;
basculer une unité échange les deux teintes mobiles sur ses cases), la lecture binaire de assets/lecture-binaire.js (576 coordonnées : 144 cases × 4 bits N, E, S, O).

1. LECTURE = RECOPIE D'UNE UNITÉ. Dans chaque cube, chacune des 576 coordonnées de la lecture vaut, sur les 2^U grilles, u_i ⊕ constante pour EXACTEMENT UNE unité i (u_i : le bit « l'unité i est basculée ») ; aucune coordonnée n'est constante ;
   chaque unité en recopie au moins une ; les classes de coordonnées par unité partitionnent les 576. Tailles des classes par cube.
2. CASES À QUATRE VOISINS JAUNES. Les cubes où une case O a ses quatre voisins O (sur le tore) ; pour chacune de ces cases, ses voisins diagonaux colorés (non O) sont dans UNE seule unité et basculent ensemble sur tout le cube.
3. DÉNOMBREMENTS, teinte O FIXÉE (π = échange de V et M, images (M, V, O)) : grilles admissibles, dont à lecture définie (la lecture binaire ne lève pas d'erreur), et « définie » égale « parfaite » grille pour grille avec ce choix ; supports admissibles (les ensembles de cases O) ;
   la lecture est définie pour une grille d'un cube si et seulement si elle l'est pour toutes les grilles de ce cube. Information complémentaire, HORS ARTICLE : aux trois teintes fixes possibles, 7 104 = 3 × 2 368 et 69 888 = 3 × 23 296 grilles admissibles (tools/formes_quatre_axes_enum.py), et plus de grilles à lecture définie que de parfaites.
4. LECTURE COMMUNE (la paire {δ, δ̄} est démontrée dans le brouillon par un certificat à deux cubes par placement, annexe A ; ce calcul est un contrôle). Pour chaque placement, l'intersection des ensembles de lectures des cubes ; la lecture commune à tous les cubes des DEUX placements ; les multiplicités des lectures (nombre de cubes où une lecture apparaît) ; le nombre de lectures distinctes.
5. LE LOSANGE. x = r − 5,5, y = c − 5,5 (a = 11) ou x = r − 6, y = c − 6 (a = 0) ; D = {|x| + |y| < 6} (pour a = 0 sans la case (6, 6)) ; σD son image par le demi-décalage (r + 6, c + 6) ; Z le complément de D ∪ σD. (a) |D| = |σD| = 60, |Z| = 24 ;
   (a bis) Z est l'anneau |x| + |y| = 6 pour a = 11, et les 22 cases à |x| + |y| = 6 plus (6, 6) et (0, 0) pour a = 0 ; (b) Z est contenu dans chaque support parfait et dans chaque support admissible ; (c) dans chaque cube, la grille d_S (V sur D \\ S, M sur σD \\ S, O sur S) existe, est dans le cube, et sa lecture est la même δ pour tous les supports du placement ; aucune case n'est V dans un cube et M
   dans un autre pour les grilles de lecture δ. δ est dessinée en 12 × 12 (4 bits par case) pour chaque placement (option --delta).

Nombres attendus : lus dans data/resultats-etablis.json (résultats « formes-quatre-axes-lecture-copie-unite », « …-cases-quatre-voisins-jaunes », « …-denombrements-teinte-o-fixee », « …-lecture-commune », « …-losange »), pas recopiés ici.
Aucun sens n'est attribué aux motifs.

  python3 tools/lecture_cubes_quatre_axes.py            imprime les nombres
  python3 tools/lecture_cubes_quatre_axes.py --verifie  échoue si un nombre diffère de data/resultats-etablis.json
  python3 tools/lecture_cubes_quatre_axes.py --essai    un nombre faussé, une coordonnée qui ne recopie aucune unité et une grille de support retirée sont refusés
  python3 tools/lecture_cubes_quatre_axes.py --delta    dessine δ en 12 × 12 (4 bits par case) pour chaque placement
"""
import copy
import json
import os
import subprocess
import sys
from collections import Counter

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import formes_quatre_axes_enum as enum  # noqa: E402
import fermeture_quatre_axes_cube as ferm  # noqa: E402
import orbites_produits_quatre_axes as op  # noqa: E402

N = 12
LET = enum.LET
PI_VM = (1, 0, 2)  # π : V → M, M → V, O → O (la teinte O est fixe)
PLEIN = (1 << 576) - 1
IDS = ('formes-quatre-axes-lecture-copie-unite', 'formes-quatre-axes-cases-quatre-voisins-jaunes', 'formes-quatre-axes-denombrements-teinte-o-fixee', 'formes-quatre-axes-lecture-commune', 'formes-quatre-axes-losange')


def attendus():
    with open(os.path.join(RACINE, 'data/resultats-etablis.json'), encoding='utf-8') as h:
        res = {r['id']: r['valeur'] for r in json.load(h)['resultats']}
    manque = [i for i in IDS if i not in res]
    if manque:
        sys.exit(f'ÉCART : résultat(s) manquant(s) dans data/resultats-etablis.json : {", ".join(manque)}')
    return {i: res[i] for i in IDS}


def profil(tailles):
    c = Counter(tailles)
    return ', '.join(f'{t}' if n == 1 else f'{t}×{n}' for t, n in sorted(c.items()))


def cube_donnees(P, a):
    """Pour chaque cube : (clé, profil, unités, grilles triées, matrice des unités basculées, matrice des 576 coordonnées, base)."""
    orb, oid, sg = ferm.structure(a)
    cubes, unites = op.cubes_de(P, orb, sg)
    out = []
    for key in sorted(cubes):
        rows_l = sorted(cubes[key])
        U = unites[key]
        cols = [tuple(LET.index(r[orb[k][0][0]][orb[k][0][1]]) for k in range(len(orb))) for r in rows_l]
        base = cols[0]
        M = np.array([[int(c[k] != base[k]) for (k, k2) in U] for c in cols], dtype=np.uint8)
        B = np.array([np.unpackbits(np.frombuffer(P[r][1].to_bytes(72, 'big'), dtype=np.uint8)) for r in rows_l], dtype=np.uint8)
        taille_u = [len(orb[k]) + len(orb[k2]) for (k, k2) in U]
        out.append({'cle': key, 'profil': profil(taille_u), 'unites': U, 'grilles': rows_l, 'M': M, 'B': B, 'orb': orb, 'oid': oid, 'fx': key[0], 'socle': frozenset(key[1])})
    return out


# ---------- 1. la lecture recopie une unité ----------
def copie(cube):
    M, B = cube['M'], cube['B']
    U = M.shape[1]
    if len(M) != 2 ** U:
        return None
    const = np.array([((B ^ M[:, i][:, None]) == (B ^ M[:, i][:, None])[0]).all(axis=0) for i in range(U)])  # (U, 576) : la coordonnée j vaut u_i ⊕ constante
    n = const.sum(axis=0)
    exactement_une = bool((n == 1).all())
    constantes = int((B == B[0]).all(axis=0).sum())
    classes = const.sum(axis=1)
    partition = exactement_une and int(classes.sum()) == 576
    return {'exactement_une': exactement_une, 'constantes': constantes, 'chaque_unite': bool((classes >= 1).all()), 'partition': partition, 'classes': sorted(int(x) for x in classes)}


# ---------- 2. les cases à quatre voisins jaunes ----------
def quatre_voisins_jaunes(cube):
    orb, oid = cube['orb'], cube['oid']
    unite_de = {}
    for i, (k, k2) in enumerate(cube['unites']):
        unite_de[k] = i; unite_de[k2] = i
    cases = {}
    for rows in cube['grilles']:
        for r in range(N):
            for c in range(N):
                if rows[r][c] == 'O' and all(rows[(r + dr) % N][(c + dc) % N] == 'O' for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    cases.setdefault((r, c), 0)
                    cases[(r, c)] += 1
    if not cases:
        return None
    diag = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    toutes_unites, relations_ok, mobiles_ok = set(), True, True
    for (r, c) in cases:
        # sur tout le cube : les voisins diagonaux colorés (dans la grille de base) restent les mêmes cases ; leurs couleurs basculent ensemble
        rel = None
        voisins = [((r + dr) % N, (c + dc) % N) for dr, dc in diag]
        base = cube['grilles'][0]
        colores = [p for p in voisins if base[p[0]][p[1]] != 'O']
        unites_c = {unite_de.get(oid[p]) for p in colores}
        if None in unites_c:
            mobiles_ok = False
        toutes_unites |= {u for u in unites_c if u is not None}
        if len(unites_c) != 1:
            relations_ok = False
        for rows in cube['grilles']:
            sig = tuple(tuple(rows[p[0]][p[1]] == rows[q[0]][q[1]] for q in colores) for p in colores)
            rel = sig if rel is None else rel
            if sig != rel:
                relations_ok = False
    return {'cases': len(cases), 'unites': len(cube['unites']), 'unites_des_voisins_diagonaux': len(toutes_unites), 'une_seule_unite_et_ensemble': relations_ok and mobiles_ok}


# ---------- 3. les dénombrements avec la teinte O fixée ----------
def definies_et_admissibles():
    res = enum.toutes()
    fl = json.loads(subprocess.run(['node', os.path.join(RACINE, 'tools/formes_quatre_axes_milieu_lecture.mjs'), '--definies'], capture_output=True, text=True, check=True).stdout)
    out = {}
    for nom in ('entre', 'milieu'):
        assert len(fl[nom]) == len(res[nom])
        out[nom] = [(pi, rows, d) for (pi, rows), d in zip(res[nom], fl[nom])]
    return out


def denombrements(tout, L):
    """La teinte O est FIXÉE (π = échange de V et M) : les nombres de l'article. Le décompte aux trois teintes fixes n'est qu'une information complémentaire (clés « complement_trois_teintes »), non attribuée à l'article."""
    o = {}
    supports_admissibles = {}
    for nom in ('entre', 'milieu'):
        g = [(tuple(rows), d) for pi, rows, d in tout[nom] if pi == PI_VM]
        parfaites = set(L[nom])  # les grilles parfaites (lisibles, 72 / 72, lecture inversée par le décalage), toutes teintes fixes confondues
        definies_O = {rows for rows, d in g if d}
        supports = {}
        for rows, d in g:
            socle = frozenset((r, c) for r in range(N) for c in range(N) if rows[r][c] == 'O')
            supports.setdefault(socle, set()).add(d)
        o[nom] = {'admissibles_O_fixee': len(g), 'definies': len(definies_O), 'parfaites': len(parfaites), 'definie_egale_parfaite': definies_O == parfaites,
                  'supports': len(supports), 'definie_ssi_pour_tout_le_cube': all(len(v) == 1 for v in supports.values()),
                  'complement_trois_teintes': {'admissibles': len(tout[nom]), 'triple_de_O_fixee': len(tout[nom]) == 3 * len(g), 'definies': sum(d for _, _, d in tout[nom])}}
        supports_admissibles[nom] = list(supports)
    return o, supports_admissibles


# ---------- 4. la lecture commune ----------
def lecture_commune(cubes_par_placement):
    o, ens = {}, {}
    for nom, cubes in cubes_par_placement.items():
        lectures = [set(int.from_bytes(np.packbits(row).tobytes(), 'big') for row in cube['B']) for cube in cubes]
        ens[nom] = lectures
        commun = set.intersection(*lectures)
        mult = Counter(v for s in lectures for v in s)
        o[nom] = {'cubes': len(cubes), 'communes': len(commun), 'complementaires': len(commun) == 2 and all((v ^ PLEIN) in commun for v in commun),
                  'multiplicites': {str(k): n for k, n in sorted(Counter(mult.values()).items())}, 'lectures_distinctes': len(mult)}
        # les certificats à deux cubes (prompt 307, facultatif) : les paires de cubes dont l'intersection des ensembles de lectures est EXACTEMENT la lecture commune {δ, δ̄} ; le graphe dont les sommets sont les cubes et les arêtes ces paires
        # (notre lecture de « le graphe de connexité de ces paires » : le prompt ne le définit pas) ; les « triangles témoins » de l'annexe A du brouillon ne sont pas contrôlés ici (non définis dans le prompt)
        paires = [(i, j) for i in range(len(lectures)) for j in range(i + 1, len(lectures)) if (lectures[i] & lectures[j]) == commun]
        parent = list(range(len(lectures)))
        def racine(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x
        for i, j in paires:
            parent[racine(i)] = racine(j)
        o[nom]['paires_de_cubes_a_deux_lectures'] = len(paires)
        o[nom]['graphe_de_ces_paires_connexe'] = len({racine(i) for i in range(len(lectures))}) == 1
        o[nom]['sommets_isoles'] = sum(1 for i in range(len(lectures)) if not any(i in e for e in paires))
    commun_les_deux = set.intersection(*ens['entre'], *ens['milieu'])
    o['communes_aux_deux_placements'] = len(commun_les_deux)
    return o, ens


# ---------- 5. le losange ----------
def losange(a):
    cx = 5.5 if a == 11 else 6
    D = {(r, c) for r in range(N) for c in range(N) if abs(r - cx) + abs(c - cx) < 6}
    if a == 0:
        D.discard((6, 6))
    sD = {((r + 6) % N, (c + 6) % N) for (r, c) in D}
    Z = {(r, c) for r in range(N) for c in range(N)} - D - sD
    return D, sD, Z


def drap(b):
    """La lecture δ (entier de 576 bits) en 12 × 12 cases de 4 bits N, E, S, O."""
    s = format(b, '0576b')
    return [[s[(r * N + c) * 4:(r * N + c) * 4 + 4] for c in range(N)] for r in range(N)]


def dessin(nom, b):
    return f'δ ({nom}) :\n' + '\n'.join(' '.join(x) for x in drap(b))


def le_losange(nom, a, cubes, supports_admissibles, P, lectures_cubes):
    D, sD, Z = losange(a)
    o = {'D': len(D), 'sD': len(sD), 'Z': len(Z), 'D_sD_disjoints': not (D & sD)}
    # la composition de Z (prompt 305) : a = 11, l'anneau |x| + |y| = 6 (24 cases) ; a = 0, les 22 cases à |x| + |y| = 6 (distance 6 de (6, 6)) plus (6, 6) et (0, 0)
    cx = 5.5 if a == 11 else 6
    anneau = {(r, c) for r in range(N) for c in range(N) if abs(r - cx) + abs(c - cx) == 6}
    o['Z_est_la_composition_annoncee'] = Z == (anneau if a == 11 else anneau | {(6, 6), (0, 0)}) and len(anneau) == (24 if a == 11 else 22)
    o['Z_dans_les_supports_parfaits'] = sum(1 for c in cubes if Z <= c['socle'])
    o['supports_parfaits'] = len(cubes)
    o['Z_dans_les_supports_admissibles'] = sum(1 for s in supports_admissibles if Z <= s)
    o['supports_admissibles'] = len(supports_admissibles)
    lect, existe, dans_cube = set(), 0, 0
    tous_V, tous_M = set(), set()
    for cube in cubes:
        S = cube['socle']
        d_S = tuple(''.join('O' if (r, c) in S else ('V' if (r, c) in D else ('M' if (r, c) in sD else '?')) for c in range(N)) for r in range(N))
        if any('?' in row for row in d_S):
            continue  # D ∪ σD ∪ S ne couvre pas la grille : d_S n'existe pas
        existe += 1
        if d_S in P:
            dans_cube += d_S in set(cube['grilles'])
            lect.add(P[d_S][1])
    o['d_S_existe'] = existe; o['d_S_dans_le_cube'] = dans_cube
    o['lecture_delta_unique'] = len(lect) == 1
    delta = next(iter(lect)) if len(lect) == 1 else None
    o['delta_commune_a_tous_les_cubes'] = bool(delta is not None and all(delta in s for s in lectures_cubes))
    if delta is not None:
        for cube in cubes:
            for rows in cube['grilles']:
                if P[rows][1] == delta:
                    for r in range(N):
                        for c in range(N):
                            (tous_V if rows[r][c] == 'V' else tous_M if rows[r][c] == 'M' else set()).add((r, c))
    o['cases_V_dans_un_cube_et_M_dans_un_autre'] = len(tous_V & tous_M)
    return o, delta


def calcule():
    L = op.lectures()
    cubes = {'entre': cube_donnees(L['entre'], 11), 'milieu': cube_donnees(L['milieu'], 0)}
    r1, r2, r3, r4, r5, deltas = {}, {}, None, None, {}, {}
    for nom in ('entre', 'milieu'):
        reps, ok = Counter(), True
        for cube in cubes[nom]:
            c = copie(cube)
            ok &= bool(c and c['exactement_une'] and c['constantes'] == 0 and c['chaque_unite'] and c['partition'])
            reps[(cube['profil'], tuple(c['classes']))] += 1
        r1[nom] = {'cubes': len(cubes[nom]), 'toutes_proprietes': ok, 'repartitions': [{'profil': p, 'classes': list(cl), 'cubes': n} for (p, cl), n in sorted(reps.items())]}
        liste, un = [], 0
        for cube in cubes[nom]:
            q = quatre_voisins_jaunes(cube)
            if q:
                liste.append({'profil': cube['profil'], **q})
        r2[nom] = {'cubes_concernes': len(liste), 'detail': liste}
    tout = definies_et_admissibles()
    r3, supports_adm = denombrements(tout, L)
    r4, ens = lecture_commune(cubes)
    for nom, a in (('entre', 11), ('milieu', 0)):
        o, delta = le_losange(nom, a, cubes[nom], supports_adm[nom], L[nom], ens[nom])
        r5[nom] = o; deltas[nom] = delta
    out = {IDS[0]: r1, IDS[1]: r2, IDS[2]: r3, IDS[3]: r4, IDS[4]: r5}
    return out, deltas


def ecarts(o, att):
    e = []
    for i in IDS:
        if o[i] != att[i]:
            for nom in sorted(set(o[i]) | set(att[i])):
                if o[i].get(nom) != att[i].get(nom):
                    e.append(f'{i} : {nom} = {json.dumps(o[i].get(nom), ensure_ascii=False)[:200]}, attendu {json.dumps(att[i].get(nom), ensure_ascii=False)[:200]}')
    return e


def lignes(o):
    out = []
    r = o[IDS[0]]
    for nom, t in (('entre', 'entre les cases'), ('milieu', 'sur le milieu des cases')):
        x = r[nom]
        out.append(f'OK    lecture = recopie d\'une unité {t} : {x["cubes"]} cubes, chaque coordonnée recopie exactement une unité (aucune constante, chaque unité en recopie au moins une, partition des 576) : {"oui" if x["toutes_proprietes"] else "NON"}.')
        for g in x['repartitions']:
            out.append(f'OK    tailles des classes ({t}) : {g["cubes"]} cube{"s" if g["cubes"] > 1 else ""} de profil ({g["profil"]}) : {", ".join(map(str, g["classes"]))}.')
    r = o[IDS[1]]
    for nom, t in (('entre', 'entre les cases'), ('milieu', 'sur le milieu des cases')):
        x = r[nom]
        out.append(f'OK    cases à quatre voisins jaunes {t} : {x["cubes_concernes"]} cube{"s" if x["cubes_concernes"] > 1 else ""} concerné{"s" if x["cubes_concernes"] > 1 else ""}' + ''.join(f' ; profil ({d["profil"]}), {d["unites"]} unités, {d["cases"]} cases, voisins diagonaux dans {d["unites_des_voisins_diagonaux"]} unité{"s" if d["unites_des_voisins_diagonaux"] > 1 else ""}, une seule unité et ensemble sur tout le cube : {"oui" if d["une_seule_unite_et_ensemble"] else "NON"}' for d in x['detail']) + '.')
    r = o[IDS[2]]
    for nom, t in (('entre', 'entre les cases'), ('milieu', 'sur le milieu des cases')):
        x = r[nom]; c = x['complement_trois_teintes']
        out.append(f'OK    dénombrements, teinte O fixée, {t} : {x["admissibles_O_fixee"]} grilles admissibles, {x["definies"]} à lecture définie, {x["parfaites"]} parfaites, « définie » égale « parfaite » grille pour grille : {"oui" if x["definie_egale_parfaite"] else "NON"} ; {x["supports"]} supports admissibles ; lecture définie pour une grille d\'un cube si et seulement si pour toutes celles du cube : {"oui" if x["definie_ssi_pour_tout_le_cube"] else "NON"}.')
        out.append(f'OK    information complémentaire, hors article ({t}) : aux trois teintes fixes possibles, {c["admissibles"]} grilles admissibles ({"3 fois" if c["triple_de_O_fixee"] else "PAS 3 fois"} celles de la teinte O fixée), dont {c["definies"]} à lecture définie.')
    r = o[IDS[3]]
    for nom, t in (('entre', 'entre les cases'), ('milieu', 'sur le milieu des cases')):
        x = r[nom]
        out.append(f'OK    lecture commune {t} : {x["communes"]} lecture{"s" if x["communes"] > 1 else ""} présente{"s" if x["communes"] > 1 else ""} dans les {x["cubes"]} cubes (complémentaires l\'une de l\'autre : {"oui" if x["complementaires"] else "non"}) ; {x["lectures_distinctes"]} lectures distinctes ; multiplicités {json.dumps(x["multiplicites"])} ; {x["paires_de_cubes_a_deux_lectures"]} paires de cubes dont l\'intersection est exactement cette paire de lectures, graphe de ces paires sur les {x["cubes"]} cubes connexe : {"oui" if x["graphe_de_ces_paires_connexe"] else "NON"} ({x["sommets_isoles"]} cube(s) sans paire).')
    out.append(f'OK    lecture commune aux deux placements : {r["communes_aux_deux_placements"]}.')
    r = o[IDS[4]]
    for nom, t in (('entre', 'entre les cases (a = 11)'), ('milieu', 'par les centres (a = 0)')):
        x = r[nom]
        out.append(f'OK    losange {t} : |D| = {x["D"]}, |σD| = {x["sD"]} (disjoints : {"oui" if x["D_sD_disjoints"] else "non"}), |Z| = {x["Z"]} ({"l\'anneau |x| + |y| = 6" if nom == "entre" else "les 22 cases à |x| + |y| = 6, plus (6, 6) et (0, 0)"} : {"oui" if x["Z_est_la_composition_annoncee"] else "NON"}) ; Z dans {x["Z_dans_les_supports_parfaits"]} supports parfaits sur {x["supports_parfaits"]} et dans {x["Z_dans_les_supports_admissibles"]} supports admissibles sur {x["supports_admissibles"]} ; '
                   f'd_S existe pour {x["d_S_existe"]} cubes et est dans le cube pour {x["d_S_dans_le_cube"]} ; lecture δ unique : {"oui" if x["lecture_delta_unique"] else "non"}, présente dans tous les cubes : {"oui" if x["delta_commune_a_tous_les_cubes"] else "non"} ; cases V dans un cube et M dans un autre pour la lecture δ : {x["cases_V_dans_un_cube_et_M_dans_un_autre"]}.')
    return out


def essai(o, att):
    if ecarts(o, att):
        sys.exit('ÉCHEC --essai : les nombres vrais ne passent pas : ' + '; '.join(ecarts(o, att)))
    f = copy.deepcopy(att); f[IDS[4]]['entre']['Z'] += 1
    if not ecarts(o, f):
        sys.exit('ÉCHEC --essai : un nombre faussé est passé.')
    # une coordonnée qui ne recopie aucune unité : la propriété est vue en défaut
    cubes = cube_donnees(op.lectures()['entre'], 11)
    cube = cubes[0]; B = cube['B'].copy(); B[0, 0] ^= 1  # un seul bit changé dans une grille : la coordonnée 0 ne recopie plus aucune unité
    faux = dict(cube); faux['B'] = B
    c = copie(faux)
    if c and c['exactement_une']:
        sys.exit('ÉCHEC --essai : une coordonnée qui ne recopie aucune unité est passée.')
    # une grille retirée du cube : le cube n'a plus 2^U grilles
    faux = dict(cube); faux['M'] = cube['M'][1:]; faux['B'] = cube['B'][1:]
    if copie(faux) is not None:
        sys.exit('ÉCHEC --essai : une grille retirée du cube est passée.')
    print('OK    --essai : un nombre faussé, une coordonnée qui ne recopie aucune unité et une grille retirée du cube sont refusés (3 sur 3).')


if __name__ == '__main__':
    if '--delta' in sys.argv:
        o, deltas = calcule()
        for nom in ('entre', 'milieu'):
            print(dessin(nom, deltas[nom]) if deltas[nom] is not None else f'δ ({nom}) : non unique')
        sys.exit(0)
    att = attendus()
    o, deltas = calcule()
    if '--essai' in sys.argv:
        essai(o, att)
    else:
        e = ecarts(o, att)
        if '--verifie' in sys.argv and e:
            for x in e:
                print('ÉCART ' + x, file=sys.stderr)
            sys.exit(1)
        for l in lignes(o):
            print(l)
        for x in e:
            print('écart avec data/resultats-etablis.json : ' + x)
