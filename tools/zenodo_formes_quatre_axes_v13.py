#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : voir LICENSE
"""
zenodo_formes_quatre_axes_v13.py — la version 1.3 du lot « les 288 formes à quatre axes » (prompt 317), à partir de la v1.2 (tools/zenodo_formes_quatre_axes_v12.py) : on AJOUTE les scripts de l'article « Four-Mirror Unified Grids on a 12×12 Torus… »
(section 8 du brouillon : couverture_quatre_axes.py, fermeture_quatre_axes_cube.py, orbites_produits_quatre_axes.py, codage_six_traits_quatre_axes.py, grammaire_six_niveaux_quatre_axes.py), les fichiers qu'ils lisent, et les scripts de vérification indépendants d'Anibal.

AJOUTS : scripts-article/ (les cinq scripts, tools/formes_quatre_axes_enum.py, tools/formes_quatre_axes_milieu_lecture.mjs, tools/corpus_256.mjs, assets/lecture-binaire.js, scripts/extract-hexagram-data.js, tirage-livree-hermes.html, et data/resultats-etablis.json,
couches-quatre-axes.json, referent_360_v3.json, formes-quatre-axes-288.json, corpus-256.json : la même arborescence que le dépôt, pour que les scripts tournent tels quels) et son README.md ; verif_article/ (docs/zenodo/verif_article/ : les sept scripts d'Anibal et leurs sorties,
SANS la source du brouillon de l'article, non publié). Deux de ces copies sont NEUTRALISÉES : data/resultats-etablis.json (35 mentions d'un assistant de programmation dans des descriptions de machine et une note) et tirage-livree-hermes.html (une ligne de crédit et un commentaire) :
la règle du projet est qu'aucun nom d'IA n'entre dans un document déposé (voir tools/zenodo_formes_quatre_axes.py, lot de 288 formes). Aucune valeur n'est changée ; le README le dit. Seuls changent, par rapport à la v1.2 : LISEZMOI.md (titre « version 1.3 » et une ligne) et SHA256SUMS.txt. Tous les fichiers de la v1.2 restent, à l'octet près.

CONTRÔLES (imprimés) : la v1.2 est intacte ; dans une COPIE PROPRE de l'archive v1.3, les cinq scripts avec --verifie sortent avec le code 0, et chaque script de verif_article/ redonne, mot pour mot, la sortie enregistrée ;
sommes de contrôle justes ; le zip s'ouvre ; aucun nom d'IA, aucun __pycache__ ni .pkl dans l'archive.
  python3 tools/zenodo_formes_quatre_axes_v13.py            écrit docs/zenodo/formes-quatre-axes-288-v1.3.zip et imprime les contrôles
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V12 = os.path.join(RACINE, 'docs/zenodo/formes-quatre-axes-288-v1.2.zip')
V13 = os.path.join(RACINE, 'docs/zenodo/formes-quatre-axes-288-v1.3.zip')
CINQ = ['couverture_quatre_axes', 'fermeture_quatre_axes_cube', 'orbites_produits_quatre_axes', 'codage_six_traits_quatre_axes', 'grammaire_six_niveaux_quatre_axes']
SCRIPTS_ARTICLE = ([f'tools/{s}.py' for s in CINQ] + ['tools/formes_quatre_axes_enum.py', 'tools/formes_quatre_axes_milieu_lecture.mjs', 'tools/corpus_256.mjs', 'assets/lecture-binaire.js',
                    'scripts/extract-hexagram-data.js', 'tirage-livree-hermes.html', 'data/resultats-etablis.json', 'data/couches-quatre-axes.json', 'data/referent_360_v3.json',
                    'data/formes-quatre-axes-288.json', 'data/corpus-256.json'])
VERIF = 'docs/zenodo/verif_article'
# (script, arguments, fichier de sortie attendu)
SORTIES = [('audit297.py', [], 'audit297.txt'), ('cert.py', [], 'cert.txt'), ('ex3.py', [], 'ex3.txt'), ('hist.py', [], 'hist.txt')] + \
          [(f'{s}.py', [a], f'{s}{a}.txt') for s in ('common', 'diam', 'conn') for a in ('11', '0')]
LIGNE = ('**v1.3** : ajout des scripts de l\'article sur les grilles unifiées à quatre miroirs d\'un tore 12 × 12 (cubes affines, lecture binaire, code à six traits, grammaire à six niveaux) : `scripts-article/` (les cinq scripts du dépôt avec leurs données, '
         'à lancer avec `--verifie`) et `verif_article/` (vérifications indépendantes et leurs sorties) ; voir `scripts-article/README.md` ; rien d\'autre ne change (mêmes données, grilles, couples et images).')


def neutraliser(rel, contenu):
    """Les copies déposées de data/resultats-etablis.json et de tirage-livree-hermes.html, sans nom d'IA : seules les mentions sont retirées."""
    t = contenu.decode('utf-8')
    if rel == 'data/resultats-etablis.json':
        t = t.replace('conteneur de session Claude Code', 'conteneur de session').replace('dans la session Claude Code par', 'dans une session de calcul par')
    elif rel == 'tirage-livree-hermes.html':
        t = t.replace('      <span class="credit-sep">·</span>\n      <span>Créé en collaboration avec Claude</span>\n', '').replace('/* TODO Claude Code (draft, à valider) :', '/* TODO (draft, à valider) :')
    else:
        return contenu
    assert not re.search(r'(?i)claude|anthropic', t), f'{rel} : une mention reste'
    return t.encode('utf-8')


def lire_zip(chemin):
    with zipfile.ZipFile(chemin) as z:
        assert z.testzip() is None
        return {n: z.read(n) for n in z.namelist()}


def sommes(fichiers):
    return ''.join(f'{hashlib.sha256(c).hexdigest()}  {n}\n' for n, c in sorted(fichiers.items()) if n != 'SHA256SUMS.txt').encode('utf-8')


def construire():
    v12 = lire_zip(V12)
    v13 = dict(v12)
    for rel in SCRIPTS_ARTICLE:
        v13[f'scripts-article/{rel}'] = neutraliser(rel, open(os.path.join(RACINE, rel), 'rb').read())
    v13['scripts-article/README.md'] = open(os.path.join(RACINE, 'docs/zenodo/scripts-article-README.md'), 'rb').read()
    for nom in sorted(os.listdir(os.path.join(RACINE, VERIF))):
        v13[f'verif_article/{nom}'] = open(os.path.join(RACINE, VERIF, nom), 'rb').read()
    t = v12['LISEZMOI.md'].decode('utf-8').replace("La Livrée d'Hermès, version 1.2", "La Livrée d'Hermès, version 1.3", 1)
    premiere, reste = t.split('\n', 1)
    lignes = reste.split('\n')
    i = next(k for k, l in enumerate(lignes) if l.startswith('**v1.2**'))
    lignes.insert(i + 1, '')
    lignes.insert(i + 2, LIGNE)
    v13['LISEZMOI.md'] = (premiere + '\n' + '\n'.join(lignes)).encode('utf-8')
    v13['SHA256SUMS.txt'] = sommes(v13)
    with zipfile.ZipFile(V13, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nom in sorted(v13):
            zi = zipfile.ZipInfo(nom, (2026, 11, 26, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, v13[nom])
    return v12, v13


def extraire(v13):
    w = tempfile.mkdtemp(prefix='v13-')
    with zipfile.ZipFile(V13) as z:
        z.extractall(w)
    return w


def controles(v12, v13):
    ok = True
    def dit(c, m):
        nonlocal ok
        ok &= bool(c)
        print(('OK    ' if c else 'ÉCART ') + m)
    changes = sorted(n for n in v12 if v12[n] != v13[n])
    dit(all(n in v13 for n in v12) and changes == ['LISEZMOI.md', 'SHA256SUMS.txt'], f'v1.2 → v1.3 : les {len(v12)} fichiers de la v1.2 sont présents ; seuls changent {", ".join(changes)} ({len(v12) - len(changes)} autres à l\'octet près)')
    ajoutes = sorted(n for n in v13 if n not in v12)
    dit(len(ajoutes) > 0 and all(n.startswith(('scripts-article/', 'verif_article/')) for n in ajoutes), f'{len(ajoutes)} fichiers ajoutés, tous dans scripts-article/ ({sum(n.startswith("scripts-article/") for n in ajoutes)}) ou verif_article/ ({sum(n.startswith("verif_article/") for n in ajoutes)})')
    dit(not any(n.endswith('article-draft10-source.md') for n in v13), 'la source du brouillon de l\'article n\'est pas dans l\'archive (article non publié)')
    import difflib, json
    for rel in ('data/resultats-etablis.json', 'tirage-livree-hermes.html'):
        orig = open(os.path.join(RACINE, rel), encoding='utf-8').read().split('\n')
        nouv = v13[f'scripts-article/{rel}'].decode('utf-8').split('\n')
        diff = [l for l in difflib.unified_diff(orig, nouv, lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
        avec = sum(bool(re.search(r'(?i)claude', l)) for l in orig)
        dit(all(re.search(r'(?i)claude|credit-sep', l[1:]) or l[0] == '+' for l in diff) and sum(bool(re.search(r'(?i)claude', l[1:])) for l in diff if l[0] == '-') == avec, f'copie neutralisée de {rel} : {sum(l[0] == "-" for l in diff)} lignes retirées ou changées (dont {avec} portaient une mention, le reste étant le séparateur de la ligne de crédit) ; aucune autre ligne ne diffère')
    j0 = json.load(open(os.path.join(RACINE, 'data/resultats-etablis.json'), encoding='utf-8'))
    j1 = json.loads(v13['scripts-article/data/resultats-etablis.json'].decode('utf-8'))
    dit([(r['id'], r['valeur']) for r in j0['resultats']] == [(r['id'], r['valeur']) for r in j1['resultats']], f'resultats-etablis.json de l\'archive : les {len(j1["resultats"])} résultats et leurs valeurs sont ceux du dépôt')
    mal = [n for n in v13 if '__pycache__' in n or n.endswith('.pkl')]
    dit(not mal, f'aucun __pycache__ ni .pkl dans l\'archive ({mal or "aucun"})')
    ia = [n for n in ajoutes if re.search(rb'(?i)claude|anthropic', v13[n])]
    dit(not ia, f'aucun nom d\'IA dans les fichiers ajoutés ({ia or "aucun"})')
    # copie propre : les cinq scripts avec --verifie
    w = extraire(v13)
    try:
        for s in CINQ:
            r = subprocess.run([sys.executable, f'tools/{s}.py', '--verifie'], cwd=os.path.join(w, 'scripts-article'), capture_output=True, text=True)
            lignes_ok = sum(1 for l in r.stdout.split('\n') if l.startswith('OK'))
            dit(r.returncode == 0 and lignes_ok > 0, f'copie propre : tools/{s}.py --verifie → code {r.returncode}, {lignes_ok} lignes OK')
        # copie propre : les scripts de verif_article/ redonnent leur sortie enregistrée
        for script, args, sortie in SORTIES:
            r = subprocess.run([sys.executable, script, *args], cwd=os.path.join(w, 'verif_article'), capture_output=True, text=True)
            attendu = open(os.path.join(w, 'verif_article', sortie), encoding='utf-8').read()
            dit(r.returncode == 0 and r.stdout == attendu, f'copie propre : verif_article/{script} {" ".join(args)} → sortie identique à {sortie} (code {r.returncode})')
    finally:
        shutil.rmtree(w, ignore_errors=True)
    z = lire_zip(V13)
    dit(z == v13, f'le zip v1.3 s\'ouvre ({len(z)} fichiers, {os.path.getsize(V13)} octets)')
    lignes = z['SHA256SUMS.txt'].decode().strip().split('\n')
    faux = [nom for h, nom in (l.split('  ', 1) for l in lignes) if hashlib.sha256(z[nom]).hexdigest() != h]
    dit(not faux and len(lignes) == len(z) - 1, f'les {len(lignes)} sommes de contrôle sont justes (fichiers fautifs : {faux or "aucun"})')
    return ok


if __name__ == '__main__':
    v12, v13 = construire()
    sys.exit(0 if controles(v12, v13) else 1)
