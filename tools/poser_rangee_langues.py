#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès. AGPL v3 / licence commerciale sur demande : voir LICENSE
#
# poser_rangee_langues.py — pose le marqueur @langues (vide) juste après le <h1> des pages qui doivent porter la rangée « Autres langues »
# (scripts/langues.js : toute page qui a une jumelle) et ne l'ont pas encore. build-header.js remplit ensuite la zone. Relançable : une page
# qui porte déjà le marqueur n'est pas touchée. Usage : python3 tools/poser_rangee_langues.py [fichier…]  (sans argument : la liste de node)
import re, subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARQUEUR = ("<!-- @langues:start — engendré depuis scripts/langues.js, ne pas éditer ici (voir scripts/build-header.js) -->\n"
            "<!-- @langues:end -->\n")
def a_traiter():
    js = ("const L=require('./scripts/langues.js'),fs=require('fs');"
          "for(const [f] of L.RANGEE_PAR_FICHIER){const s=fs.existsSync(f)?fs.readFileSync(f,'utf8'):'';"
          "if(!s.includes('@langues:start'))console.log(f);}")
    return [x for x in subprocess.run(['node', '-e', js], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n') if x]
def main():
    fichiers = sys.argv[1:] or a_traiter(); n = 0
    for f in fichiers:
        p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
        if '@langues:start' in s: continue
        if len(re.findall(r'<h1[\s>]', s)) != 1: print(f'IGNORÉ (un seul <h1> attendu) : {f}'); continue
        m = re.search(r'</h1>[^\n]*\n', s)
        if not m: print(f'IGNORÉ (</h1> en fin de ligne introuvable) : {f}'); continue
        open(p, 'w', encoding='utf-8').write(s[:m.end()] + MARQUEUR + s[m.end():]); n += 1
    print(f'{n} page(s) reçoivent le marqueur @langues')
main()
