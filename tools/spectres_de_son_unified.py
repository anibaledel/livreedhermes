#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
"""
spectres_de_son_unified.py — parmi des spectres de sons (réels ou synthétiques), lesquels répondent au critère
« unified », et que valent-ils face au corpus (prompt 327). Lecture seule ; aucun sens n'est attribué aux sons ni aux motifs.

PASSAGE SON → COQUES (écrit d'abord, tolérance explicite)
  Loi de la note Chladni v2.16 (§4.4, §4.17, §4.26) : f_K = 128·√K Hz (acoustique), variante f_K = 64·K Hz (plaque), K = m² + n²
  de la DCT-II 12×12 (m, n ≤ 11, donc 1 ≤ K ≤ 242 ; f_K va de 128 à 1 991 Hz, resp. de 64 à 15 488 Hz).
  Un partiel (f, énergie p) est RAMENÉ À LA COQUE K* qui minimise l'écart en cents |1200·log2(f / f_K*)| parmi les entiers voisins de
  K_f = (f/128)² (resp. f/64), à condition que cet écart soit ≤ τ = ±25 cents. Sinon l'énergie est comptée à part :
  « hors grille » (f en dessous de f_1 ou au-dessus de f_242 sans coque à ±τ) ou « hors tolérance » (dans la plage mais loin de toute coque).
  Justification de τ : un quart de ton ; couvre l'écart entre tempérament égal et justesse pour la quinte (2 cents), les tierces
  (14 et 16 cents), mais pas la septième harmonique (31 cents) ; au-dessus de la sensibilité de hauteur (5 à 10 cents).
  Limite explicite : l'écart entre deux coques voisines est 865/K cents (acoustique) : dès K ≥ 35 il est inférieur à 2τ, toute fréquence
  trouve alors une coque à ±25 cents et l'affectation n'est plus sélective. D'où un contrôle nul : le même spectre transposé par les
  23 rapports 2^((2j+1)/48), j = 0..22 (la transposition d'un demi-octave exact envoie K sur 2K et conserve les classes : elle est écartée), ramené par la même règle ; un taux n'est cité comme sélectif que s'il dépasse nettement ce contrôle.
  Le passage existant du site (assets/musique-chladni-moteur.js, bandesDuSon, f = fref·√K/2, fref = 220) n'est pas repris tel quel : ses
  cercles sont les K du TORE (DFT, K_dct = 4·K_DFT, anchre 220 Hz à K_DFT = 4), il prend le maximum de trois cases en amplitude avec une pente
  de compensation des graves et un seuil de silence, et il perd les coques K ≡ 2 (mod 8) (K_DFT non entier). Voir le rapport.
  Spectre d'un son = liste de partiels (f_i, p_i) ; pour un signal audio : les bins de la FFT (fenêtre de Hann, DC écarté), p = |X|².

CRITÈRE UNIFIED CÔTÉ SON (prompt 326)
  Pour une grille unifiée symétrique par rapport au centre : teinte fixe sur K ≡ 0 (mod 8), contraste sur K ≡ 2 ou 4 (mod 8), sans coque
  commune. Un spectre est « unified » s'il se décompose en partie FIXE (K ≡ 0) + partie CONTRASTE (K ≡ 2, 4), à la tolérance près.
  Taux = énergie sur K ≡ 0, 2, 4 (mod 8) / énergie ramenée aux coques ou hors tolérance dans la plage de la grille (l'énergie hors grille est
  donnée à part). Seuil : taux ≥ 95 % ET supérieur au contrôle nul.

Usage : python3 tools/spectres_de_son_unified.py [--verifie | --ecrire | --planches]
"""
import hashlib
import io
import itertools
import json
import os
import subprocess
import sys
import wave
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction

import numpy as np

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, 'tools'))
import cube_edges as CE  # noqa: E402
import spectre_d_abord as SD  # noqa: E402

SORTIE = os.path.join(RACINE, 'docs', 'spectres-de-son-unified-sortie.txt')
KMAX = 242
TAU = 25.0
SEUIL = 0.95
LOIS = ('acoustique', 'plaque')
AUDIO56 = os.path.join(RACINE, 'data', 'chladni-v2.16', 'audio56')
MP3 = os.path.join(RACINE, 'assets', 'musiques-chladni')
CONTROLE = [2.0 ** ((2 * j + 1) / 48.0) for j in range(23)]   # décalages de 1/48 d'octave : jamais √2 ni une puissance de 2 (K → 2K ou 4K respecte les classes)


def fK(K, loi):
    if loi == 'site220':
        return 110.0 * np.sqrt(K)
    return 128.0 * np.sqrt(K) if loi == 'acoustique' else 64.0 * np.asarray(K, float)


def classe(K):
    r = K % 8
    return 'F' if r == 0 else ('C' if r in (2, 4) else 'X')


CL = np.array([classe(K) if K else 'X' for K in range(KMAX + 1)])
ISF = (CL == 'F')
ISC = (CL == 'C')


# ── le passage ──────────────────────────────────────────────────────────────
def passage(f, p, loi, tau=TAU):
    """Ramène les partiels (f, p) aux coques. Renvoie dict : E (vecteur sur K = 0..242), tol, bas, haut, tot."""
    f = np.asarray(f, float)
    p = np.asarray(p, float)
    ok = (f > 0) & (p > 0)
    f, p = f[ok], p[ok]
    Kf = (f / 128.0) ** 2 if loi == 'acoustique' else ((f / 110.0) ** 2 if loi == 'site220' else f / 64.0)
    Kr = np.rint(Kf).astype(int)
    meilleur = np.full(len(f), 1, int)
    dev = np.full(len(f), np.inf)
    for d in (-1, 0, 1):
        c = np.clip(Kr + d, 1, KMAX)
        dd = np.abs(1200.0 * np.log2(f / fK(c, loi)))
        mieux = dd < dev
        dev = np.where(mieux, dd, dev)
        meilleur = np.where(mieux, c, meilleur)
    ass = dev <= tau
    E = np.bincount(meilleur[ass], weights=p[ass], minlength=KMAX + 1)
    reste = ~ass
    bas = float(p[reste & (f < fK(1, loi))].sum())
    haut = float(p[reste & (f > fK(KMAX, loi))].sum())
    tot = float(p.sum())
    return {'E': E, 'bas': bas, 'haut': haut, 'tol': tot - float(E.sum()) - bas - haut, 'tot': tot}


def bilan(r):
    """Taux et parts, sur l'énergie de la plage de la grille (hors grille exclue)."""
    E = r['E']
    ef, ec = float(E[ISF].sum()), float(E[ISC].sum())
    ex = float(E.sum()) - ef - ec
    plage = float(E.sum()) + r['tol']
    taux = (ef + ec) / plage if plage > 0 else 0.0
    sur = ef + ec + ex
    return {'taux': taux, 'cond': (ef + ec) / sur if sur > 0 else 0.0, 'F': ef / plage if plage else 0, 'C': ec / plage if plage else 0,
            'X': ex / plage if plage else 0, 'tol': r['tol'] / plage if plage else 0, 'hors': (r['bas'] + r['haut']) / r['tot'] if r['tot'] else 0,
            'plage': plage}


def controle_nul(f, p, loi):
    t = [bilan(passage(np.asarray(f) * s, p, loi))['taux'] for s in CONTROLE]
    return float(np.mean(t)), float(np.max(t))


def parties(r):
    """Parties fixe (K ≡ 0) et contraste (K ≡ 2, 4), normalisées à somme 1 (vecteurs sur K = 0..242)."""
    E = r['E'].copy()
    E[E < 1e-3 * E.sum()] = 0.0                     # les fuites spectrales de la fenêtre (< 0,1 % de l'énergie ramenée) ne sont pas des coques
    F = np.where(ISF, E, 0.0)
    C = np.where(ISC, E, 0.0)
    return (F / F.sum() if F.sum() > 0 else None), (C / C.sum() if C.sum() > 0 else None)


def ks_utilises(E, seuil=0.01):
    tot = E.sum()
    return [K for K in range(KMAX + 1) if tot > 0 and E[K] / tot >= seuil]


# ── les sources ─────────────────────────────────────────────────────────────
def lire_wav(chemin):
    w = wave.open(chemin)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float) / 32768.0
    return x, w.getframerate()


def spectre_signal(x, sr):
    n = len(x)
    X = np.fft.rfft(x * np.hanning(n))
    f = np.arange(len(X)) * sr / n
    return f[1:], np.abs(X[1:]) ** 2


def sources_wav():
    man = json.load(open(os.path.join(AUDIO56, 'audio-manifest56.json'), encoding='utf-8'))
    out = []
    for m in man:
        x, sr = lire_wav(os.path.join(AUDIO56, m['file']))
        assert hashlib.sha256((x * 32768.0).astype('<i2').tobytes()).hexdigest() == m['pcm_sha256'], m['file']
        seg = x[sr:2 * sr]                                   # une seconde stable, comme le décodeur de la note
        f, p = spectre_signal(seg, sr)
        out.append((f"sonification {m['model']} classe {m['id']}", f, p, m['model'], sorted(int(k) for k in m['frequencies_Hz'])))
    return out


def sources_mp3():
    out = []
    for nom in sorted(os.listdir(MP3)):
        if not nom.endswith('.mp3'):
            continue
        brut = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(MP3, nom), '-ac', '1', '-ar', '32000', '-f', 'f32le', '-'],
                              capture_output=True, check=True).stdout
        x = np.frombuffer(brut, dtype='<f4').astype(float)
        f, p = spectre_signal(x, 32000)
        out.append((f'site {nom}', f, p))
    return out


def notes(f0, ratios, nmax=32, ampl=lambda n: 1.0 / n):
    f, p = [], []
    for r in ratios:
        for n in range(1, nmax + 1):
            fr = f0 * float(r) * n
            if fr <= 16000:
                f.append(fr)
                p.append(ampl(n) ** 2)
    return np.array(f), np.array(p)


def accords_synthetiques():
    """Dyades p/q (1 < p/q ≤ 2, p ≤ 9, q ≤ 8 réduits), triades, tétrades ; harmoniques entières d'amplitude 1/n."""
    F = Fraction
    out = [('unisson', [F(1)])]
    dy = sorted({F(p, q) for p in range(2, 10) for q in range(1, 9) if 1 < F(p, q) <= 2})
    for r in dy:
        out.append((f'dyade {r.numerator}/{r.denominator}', [F(1), r]))
    tri = {'majeur 4:5:6': [1, F(5, 4), F(3, 2)], 'mineur 10:12:15': [1, F(6, 5), F(3, 2)], 'sus4 6:8:9': [1, F(4, 3), F(3, 2)], 'sus2': [1, F(9, 8), F(3, 2)],
           'augmenté': [1, F(5, 4), F(8, 5)], 'quarte-sixte': [1, F(4, 3), F(5, 3)], 'sixte': [1, F(5, 4), F(5, 3)], 'harmonique 4:6:7': [1, F(3, 2), F(7, 4)]}
    for nom, r in tri.items():
        out.append((f'triade {nom}', [F(x) for x in r]))
    tet = {'septième de dominante harmonique 4:5:6:7': [1, F(5, 4), F(3, 2), F(7, 4)], 'septième majeure': [1, F(5, 4), F(3, 2), F(15, 8)],
           'septième mineure': [1, F(6, 5), F(3, 2), F(9, 5)], 'neuvième ajoutée': [1, F(5, 4), F(3, 2), F(9, 4)], 'majeur avec octave': [1, F(5, 4), F(3, 2), F(2)],
           'quarte-quinte-octave': [1, F(4, 3), F(3, 2), F(2)]}
    for nom, r in tet.items():
        out.append((f'tétrade {nom}', [F(x) for x in r]))
    return out


def instruments(f0):
    out = []
    n = np.arange(1, 33)
    out.append(('corde idéale (harmoniques n·f0, amplitude 1/n)', n * f0, (1.0 / n) ** 2))
    B = 4e-4
    out.append(('corde raide, B = 4e-4 (f_n = n·f0·√(1+B·n²), amplitude 1/n)', n * f0 * np.sqrt(1 + B * n * n), (1.0 / n) ** 2))
    rat = np.array([0.5, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0])
    out.append(('cloche idéale à tierce mineure (0,5 ; 1 ; 1,2 ; 1,5 ; 2 ; 2,5 ; 3 ; 4)·f0, amplitude 1/(i+1)', rat * f0, (1.0 / (np.arange(8) + 1)) ** 2))
    return out


# ── le corpus de référence ──────────────────────────────────────────────────
def corpus_meta():
    doc = json.load(open(CE.DATA, encoding='utf-8'))
    layer_of, familles = CE.familles_depuis_referent_360(doc)
    vus = {}
    for f, a, b in CE.couples_unifies(familles, layer_of):
        A, B = familles[f][a], familles[f][b]
        pi = CE.involution(A, B)
        fixe = SD.T.index(next(t for t in SD.T if pi[t] == t))
        for n in range(64):
            g = CE.phi(n, A, B, layer_of)
            gi = SD.to_int(g)
            k = gi.tobytes()
            hab = CE.habillage(g, pi)[0] is not None
            if k not in vus:
                vus[k] = {'g': gi, 'fixe': fixe, 'famille': f, 'couple': f'{a}/{b}', 'n': n, 'hab': hab}
            else:
                vus[k]['hab'] = vus[k]['hab'] or hab
    return list(vus.values())


def references():
    corp = corpus_meta()
    for c in corp:
        Wf, Wm, Wc = SD.signature(c['g'], c['fixe'])
        c['Wf'], c['Wm'], c['Wc'] = Wf, Wm, Wc
    Q = SD.quatre_miroirs()
    SD.QUATRE = Q
    ref = {'corpus': corp}
    for nom in ('entre', 'milieu'):
        L = []
        for g, f in Q[nom]:
            Wf, Wm, Wc = SD.signature(g, f)
            L.append({'Wf': Wf, 'Wc': Wc})
        ref[nom] = L
    return ref


def plus_proche(v, L, cle):
    A = np.array([x[cle] for x in L])
    d = np.sqrt(((A - v) ** 2).sum(1))
    i = int(np.argmin(d))
    return i, float(d[i])


# ── rapport ─────────────────────────────────────────────────────────────────
def ligne(nom, loi, r, f=None, p=None, controle=True):
    b = bilan(r)
    txt = f'{nom} [{loi}] : taux {b["taux"] * 100:6.2f} % (fixe {b["F"] * 100:5.1f}, contraste {b["C"] * 100:5.1f}, autres coques {b["X"] * 100:5.1f}, hors tolérance {b["tol"] * 100:5.1f} ; hors grille {b["hors"] * 100:5.1f} % de l\'énergie totale)'
    if controle and f is not None:
        m, mx = controle_nul(f, p, loi)
        txt += f' ; contrôle nul moyen {m * 100:5.1f} % max {mx * 100:5.1f} %'
    return b, txt


def rapport():
    print('Spectres de son et critère « unified » (prompt 327)\n')
    print(f'Passage : f_K = 128·√K Hz (acoustique) ou 64·K Hz (plaque), 1 ≤ K ≤ 242, tolérance ±{TAU:.0f} cents, seuil {SEUIL * 100:.0f} % ; énergie hors grille et hors tolérance comptée à part.')
    print(f'Contrôle nul : le même spectre transposé par 2^((2j+1)/48), j = 0..22 ({len(CONTROLE)} transpositions ; K → 2K, transposition de √2, envoie les classes sur elles-mêmes et est donc écarté).')
    print('Écart entre coques voisines (acoustique) : 865/K cents ; il passe sous 2τ = 50 cents à K ≥ 18 et sous τ à K ≥ 35.\n')
    ref = references()
    corp = ref['corpus']
    print(f'référence : corpus {len(corp)} grilles ; spectres de teinte fixe distincts {len({SD.cle(c["Wf"]) for c in corp})} ; spectres de contraste distincts {len({SD.cle(c["Wc"]) for c in corp})} ;'
          f' 288 : fixes {len({SD.cle(x["Wf"]) for x in ref["entre"]})}, contrastes {len({SD.cle(x["Wc"]) for x in ref["entre"]})} ; 3 200 : fixes {len({SD.cle(x["Wf"]) for x in ref["milieu"]})}, contrastes {len({SD.cle(x["Wc"]) for x in ref["milieu"]})}\n')
    passes = []          # (nom, loi, r, F, C, bilan)

    def traiter(nom, loi, f, p, controle=True, detail=True):
        r = passage(f, p, loi)
        b, txt = ligne(nom, loi, r, f, p, controle)
        if detail:
            print('   ' + txt)
        F, C = parties(r)
        if b['taux'] >= SEUIL:
            passes.append((nom, loi, r, F, C, b, controle_nul(f, p, loi) if controle else (None, None)))
        return b

    print('== Étape 1-2 — sources et isolement ==')
    print('(a) les dix sonifications additives de la note (data/chladni-v2.16/audio56/, 48 kHz, 3 s ; FFT d\'une seconde, Hann) :')
    for nom, f, p, modele, ks in sources_wav():
        for loi in LOIS:
            r = passage(f, p, loi)
            b, txt = ligne(nom, loi, r, f, p)
            tag = ' (loi de la source)' if loi == modele else ' (autre loi)'
            print('   ' + txt + tag + (f' ; K utilisés (≥ 1 %) {ks_utilises(r["E"])}' if loi == modele else ''))
            F, C = parties(r)
            if b['taux'] >= SEUIL and loi == modele:
                passes.append((nom, loi, r, F, C, b, controle_nul(f, p, loi)))
    print('(b) accords synthétiques sur le fondamental f0 = 256 Hz (K = 4, ancre de la loi), harmoniques entières, amplitude 1/n, n·f ≤ 16 kHz :')
    ac = accords_synthetiques()
    for f0 in (256.0, 220.0):
        resume = Counter()
        for nom, ratios in ac:
            f, p = notes(f0, ratios)
            for loi in LOIS:
                detail = (f0 == 256.0)
                b = traiter(f'{nom} (f0 = {f0:.0f} Hz)', loi, f, p, controle=True, detail=detail)
                resume[(loi, b['taux'] >= SEUIL)] += 1
        print(f'   f0 = {f0:.0f} Hz : {len(ac)} accords ; taux ≥ {SEUIL * 100:.0f} % : acoustique {resume[("acoustique", True)]}, plaque {resume[("plaque", True)]} ; en dessous : acoustique {resume[("acoustique", False)]}, plaque {resume[("plaque", False)]}')
    print('(c) les sept fichiers MP3 du site (assets/musiques-chladni/, 60 s, mono, 32 kHz ; FFT du fichier entier, Hann) ; troisième loi « site220 » : f_K = 110·√K Hz (fref = 220 du moteur du site, K = 4 à 220 Hz) :')
    for nom, f, p in sources_mp3():
        for loi in LOIS + ('site220',):
            traiter(nom, loi, f, p)
    print('(d) instruments synthétiques calculés par le code (f0 = 256 Hz, puis 220 Hz) :')
    for f0 in (256.0, 220.0):
        for nom, f, p in instruments(f0):
            for loi in LOIS:
                traiter(f'{nom} f0 = {f0:.0f}', loi, f, p, detail=(f0 == 256.0))
    print('(e) contrôles négatifs : sinus de 1 000 Hz ; bruit blanc de 3 s (graine 327) :')
    traiter('sinus 1 000 Hz', 'acoustique', np.array([1000.0]), np.array([1.0]))
    traiter('sinus 1 000 Hz', 'plaque', np.array([1000.0]), np.array([1.0]))
    rng = np.random.RandomState(327)
    f, p = spectre_signal(rng.randn(144000), 48000)
    for loi in LOIS:
        traiter('bruit blanc', loi, f, p)
    print()

    print(f'== Spectres qui passent le seuil ({len(passes)}) : comparaison au corpus (étape 3) ==')
    sel = []
    for nom, loi, r, F, C, b, (cm, cx) in passes:
        sel.append((nom, loi, F, C, b, cm, cx))
    # on ne garde que ceux qui dépassent nettement le contrôle nul (marge 10 points)
    sel_net = [s for s in sel if s[5] is None or s[4]['taux'] - s[6] >= 0.10]
    print(f'passent {SEUIL * 100:.0f} % : {len(sel)} ; dont au-dessus du maximum du contrôle nul d\'au moins 10 points : {len(sel_net)}')
    comp = []
    for nom, loi, F, C, b, cm, cx in sel:
        marque = 'sélectif' if (cm is None or b['taux'] - cx >= 0.10) else 'non sélectif (contrôle nul proche)'
        kf = [K for K in range(KMAX + 1) if F is not None and F[K] > 1e-9]
        kc = [K for K in range(KMAX + 1) if C is not None and C[K] > 1e-9]
        print(f'- {nom} [{loi}] : taux {b["taux"] * 100:.2f} %, contrôle nul max {cx * 100:.1f} % : {marque}')
        print(f'     partie fixe : K {kf if len(kf) <= 12 else str(kf[:6]) + " … " + str(kf[-3:]) + " (" + str(len(kf)) + " coques)"} ; partie contraste : K {kc if len(kc) <= 14 else str(kc[:7]) + " … " + str(kc[-3:]) + " (" + str(len(kc)) + " coques)"}')
        dist = []
        for cible, L in (('corpus', corp), ('288', ref['entre']), ('3 200', ref['milieu'])):
            df = plus_proche(F, L, 'Wf')[1] if F is not None else None
            dc = plus_proche(C, L, 'Wc')[1] if C is not None else None
            dist.append(f'{cible} : fixe {"—" if df is None else f"{df:.4f}"}, contraste {"—" if dc is None else f"{dc:.4f}"}')
        print('     distance L2 à la teinte fixe / au contraste le plus proche : ' + ' ; '.join(dist))
        if F is not None and C is not None:
            d = [np.sqrt(((c['Wf'] - F) ** 2).sum() + ((c['Wc'] - C) ** 2).sum()) for c in corp]
            i = int(np.argmin(d))
            c = corp[i]
            print(f'     grille du corpus portant à la fois partie fixe et contraste (distance combinée minimale) : {c["famille"]} ({c["couple"]}) n = {c["n"]}, ' +
                  f'{"habillable" if c["hab"] else "non habillable"}, distance {d[i]:.4f}' + (' : exacte' if d[i] < 1e-6 else ''))
            comp.append((nom, loi, i, d[i]))
    print()

    print('== Étape 4 — sens inverse : les 96 spectres du corpus, synthétisés (f_K avec amplitude √W_K, phases nulles, 3 s à 48 kHz) ==')
    spec = {}
    for c in corp:
        spec.setdefault(SD.cle(c['Wc']), c)
    sr, T = 48000, 3.0
    t = np.arange(int(sr * T)) / sr
    for champ, nomchamp in (('Wf', 'teinte fixe'), ('Wm', 'teinte mobile'), ('Wc', 'contraste')):
        for loi in LOIS:
            taux = []
            for c in spec.values():
                W = c[champ]
                x = sum(np.sqrt(W[K]) * np.cos(2 * np.pi * float(fK(K, loi)) * t) for K in range(1, KMAX + 1) if W[K] > 1e-12)
                f, p = spectre_signal(x, sr)
                r = passage(f, p, loi)
                E = r['E']
                tot = E.sum() + r['tol']
                taux.append((E[ISF].sum() + E[ISC].sum()) / tot if tot > 0 else 0.0)
            taux = np.array(taux)
            print(f'   {nomchamp:14s} [{loi:10s}] : {len(taux)} spectres ; énergie sur K ≡ 0, 2, 4 (mod 8) : minimum {taux.min() * 100:.2f} %, moyenne {taux.mean() * 100:.2f} %, 100 % pour {int((taux > 1 - 1e-6).sum())}')
    classes_K = defaultdict(float)
    for c in spec.values():
        for K in range(1, KMAX + 1):
            classes_K[(CL[K])] += c['Wm'][K]
    tot = sum(classes_K.values())
    print(f'   répartition de l\'énergie de la teinte mobile (poids W_K) sur les 96 spectres : K ≡ 0 : {classes_K["F"] / tot * 100:.2f} %, K ≡ 2, 4 : {classes_K["C"] / tot * 100:.2f} %, autres : {classes_K["X"] / tot * 100:.2f} %')
    print()
    return passes, comp, corp, ref


def planches(passes, comp, corp):
    from PIL import Image, ImageDraw
    sortie = os.path.join(RACINE, 'docs', 'triskele-cubes')
    os.makedirs(sortie, exist_ok=True)
    COUL = [(102, 45, 145), (238, 42, 123), (251, 176, 64)]
    PX = 10
    N = 12
    choisis = []
    vus = set()
    for nom, loi, i, d in comp:
        if (loi, i) in vus:
            continue
        vus.add((loi, i))
        choisis.append((nom, loi, i, d))
        if len(choisis) == 8:
            break
    if not choisis:
        print('aucune planche : aucun spectre avec partie fixe et contraste')
        return
    bw = 200
    W = 8 + len(choisis) * 0 + 2 * (bw + 8) + (N * PX + 8)
    H = 8 + len(choisis) * (N * PX + 8)
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    spectres = {(n, l): (F, C) for n, l, r, F, C, b, _ in passes}
    for row, (nom, loi, i, dist) in enumerate(choisis):
        y0 = 8 + row * (N * PX + 8)
        F, C = spectres[(nom, loi)]
        for col, V in enumerate((F, C)):
            x = 8 + col * (bw + 8)
            d.rectangle([x, y0, x + bw - 1, y0 + N * PX - 1], outline=(200, 200, 200))
            if V is not None:
                top = V.max()
                for K in range(1, KMAX + 1):
                    if V[K] > 1e-9:
                        bx = x + 2 + int(K * (bw - 4) / 245)
                        hg = int(V[K] / top * (N * PX - 6))
                        d.rectangle([bx, y0 + N * PX - 2 - hg, bx + 2, y0 + N * PX - 2], fill=(60, 60, 60) if col == 0 else (150, 60, 60))
        g = corp[i]['g']
        x = 8 + 2 * (bw + 8)
        for r in range(N):
            for c in range(N):
                d.rectangle([x + c * PX, y0 + r * PX, x + (c + 1) * PX - 1, y0 + (r + 1) * PX - 1], fill=COUL[g[r, c]])
    im.save(os.path.join(sortie, 'planche-sons-et-corpus.png'))
    print('image écrite : docs/triskele-cubes/planche-sons-et-corpus.png')


def main():
    arg = sys.argv[1:]
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        passes, comp, corp, ref = rapport()
    texte = tampon.getvalue()
    if '--verifie' in arg:
        attendu = open(SORTIE, encoding='utf-8').read()
        if texte != attendu:
            for i, (x, y) in enumerate(itertools.zip_longest(attendu.splitlines(), texte.splitlines())):
                if x != y:
                    print(f'ÉCART ligne {i + 1} :\n  attendu : {x}\n  obtenu  : {y}')
                    break
            sys.exit(1)
        print(f'OK    la sortie ({len(texte.splitlines())} lignes) est celle de docs/spectres-de-son-unified-sortie.txt')
        return
    sys.stdout.write(texte)
    if '--ecrire' in arg:
        open(SORTIE, 'w', encoding='utf-8').write(texte)
    if '--planches' in arg:
        planches(passes, comp, corp)


if __name__ == '__main__':
    main()
