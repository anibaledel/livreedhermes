#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""
expressions_principales.py — le tableau « page → expression principale » du 333 v3, branché sur le site (prompt 332), en LECTURE SEULE.

  python3 -I tools/expressions_principales.py [--json]

Lit data/expressions-principales-333v3.json (le tableau, tel que l'auteur l'a accepté le 3 décembre 2026) et rapporte, pour chaque page :
  (1) où figure l'expression principale : <title>, description, <h1>, texte visible (sans tenir compte de la casse ni des accents) ;
  (2) les deux conditions de l'auteur : « Jacquard » seulement sur les pages de motifs et d'animations ; aucune annonce « motifs textiles sur mesure » ;
Code de sortie 1 si une condition est violée (point 2). Le point 1 est un RAPPORT : une expression absente de la page est une décision à prendre avec l'auteur, pas une correction automatique.
"""
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
D = json.loads((RACINE / 'data/expressions-principales-333v3.json').read_text(encoding='utf-8'))
BASE = json.loads((RACINE / 'data/expressions-principales-baseline.json').read_text(encoding='utf-8'))
AUTRES_LANGUES = re.compile(r'(^|/)(hexagrams|hexagramas|esagrammi|hexagramme|animations|animaciones|360-layers|360-capas)/')


def plie(s):
    s = unicodedata.normalize('NFD', html.unescape(s).lower().replace('’', "'"))
    return re.sub(r'\s+', ' ', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


def champs(t):
    title = re.search(r'<title>([\s\S]*?)</title>', t)
    desc = re.search(r'<meta name="description" content="([^"]*)"', t)
    h1 = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', t)
    corps = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', t)
    corps = re.sub(r'<[^>]+>', ' ', corps)
    return {'title': plie(title.group(1) if title else ''), 'description': plie(desc.group(1) if desc else ''), 'h1': plie(re.sub(r'<[^>]+>', ' ', h1.group(1)) if h1 else ''), 'texte': plie(corps)}


def page_de_motif_ou_animation(rel):
    return rel.startswith(tuple(D['conditions']['jacquard_seulement_sur'])) or bool(AUTRES_LANGUES.search(rel))


def main():
    rapport, violations, existants, exceptions = [], [], [], []
    for x in D['pages']:
        f = RACINE / x['page']
        if not f.exists():
            rapport.append((x['page'], x['expression_principale'], ['page absente'])); continue
        c = champs(f.read_text(encoding='utf-8'))
        e = re.sub(r'\s*\([^)]*\)', '', x['expression_principale'])  # « patterns unifiés (motifs unifiés) » : le terme avant la parenthèse
        variantes = {plie(e), plie(x['expression_principale'])}
        for m in re.findall(r'\(([^)]*)\)', x['expression_principale']):
            variantes.add(plie(m))
        ou = [k for k, v in c.items() if any(var and var in v for var in variantes)]
        rapport.append((x['page'], x['expression_principale'], ou))
    for f in sorted(RACINE.glob('**/*.html')):
        rel = str(f.relative_to(RACINE))
        if rel.startswith(('node_modules/', 'pagefind/', 'includes/') + tuple(D['conditions']['exclus_du_controle'])):
            continue
        t = f.read_text(encoding='utf-8', errors='ignore')
        vis = plie(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', t)))
        meta = plie(' '.join(re.findall(r'<meta[^>]+content="([^"]*)"', t)) + ' ' + ' '.join(re.findall(r'"(?:keywords|description|name)":\s*"([^"]*)"', t)))
        tot = vis + ' ' + meta
        n_sm = sum(tot.count(plie(x)) for x in D['conditions']['expressions_interdites'])
        n_j = tot.count('jacquard')
        av = BASE['pages'].get(rel, {'jacquard': 0, 'sur_mesure': 0})
        if n_sm > av['sur_mesure']:
            violations.append(f"{rel} : « motifs textiles sur mesure » ajouté ({av['sur_mesure']} → {n_sm})")
        if n_j > av['jacquard'] and not page_de_motif_ou_animation(rel) and rel in D['conditions']['exceptions_a_valider']:
            exceptions.append(f"{rel} ({av['jacquard']} → {n_j}) : {D['conditions']['exceptions_a_valider'][rel]}")
        elif n_j > av['jacquard'] and not page_de_motif_ou_animation(rel):
            violations.append(f"{rel} : « Jacquard » ajouté hors des pages de motifs et d'animations ({av['jacquard']} → {n_j})")
        if n_sm and n_sm == av['sur_mesure']:
            existants.append(rel)
    if '--json' in sys.argv:
        print(json.dumps({'rapport': rapport, 'violations': violations}, ensure_ascii=False, indent=1))
    else:
        print('Expression principale : où elle figure (title, description, h1, texte)')
        for p, e, ou in rapport:
            print(f"  {'OK    ' if ou else 'ABSENTE'} {p:<34} « {e} » : {', '.join(ou) if ou else 'nulle part'}")
        print(f"\n« motifs textiles sur mesure » DÉJÀ présent avant le 332 (texte de l'auteur, non modifié) : {', '.join(existants) or 'aucune page'}")
        print('Exceptions à valider par l\'auteur (« Jacquard » ajouté par citation de définition ou de titre) :')
        for x in exceptions:
            print('  ?', x)
        print(f"{len(violations)} violation(s) des conditions, comptées depuis le commit {BASE['commit']} (Jacquard ajouté hors motifs/animations ; « motifs textiles sur mesure » ajouté) :")
        for v in violations[:60]:
            print('  ÉCART', v)
        if len(violations) > 60:
            print(f'  … et {len(violations) - 60} autres')
    sys.exit(1 if violations else 0)


if __name__ == '__main__':
    main()
