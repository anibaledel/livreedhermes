#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Anibal Edelberto Amiot
# Date des travaux : 4 décembre 2026
"""pages_courtes.py — pages du sitemap dont le texte propre (hors en-tête, navigation, pied, scripts, légendes) fait moins de 80 mots (prompt 376, 5.3).
Usage : python3 tools/pages_courtes.py             liste, groupée par type
        python3 tools/pages_courtes.py --verifie   échoue si une page de data/pages-courtes-validees.json a moins de 80 mots
Le décompte est approximatif (mots d'une langue latine, thaï ou CJK par caractère) : il sert à trier, non à juger."""
import sys
import re,os,collections,json,html
urls=re.findall(r'<loc>https://anibal-amiot\.com/([^<]*)</loc>',open('sitemap.xml').read())
def words(s):
    s=re.sub(r'<!-- @(head-icons|header|navtiles|footer|analytics|jsonld-page):start[\s\S]*?<!-- @\1:end -->','',s)
    s=re.sub(r'<(script|style|svg|nav|footer|figcaption|noscript|template)\b[\s\S]*?</\1>','',s)
    m=re.search(r'<main\b[\s\S]*?</main>',s); 
    s2=m.group(0) if m else s
    s2=re.sub(r'<(nav|footer|figcaption)\b[\s\S]*?</\1>','',s2)
    s2=re.sub(r'<[^>]+>',' ',s2); s2=html.unescape(s2)
    return len(re.findall(r"[^\W\d_][\w'’-]*|[฀-๿]+|[一-鿿぀-ヿ]",s2))
rows=[]
for u in urls:
    p=u or 'index.html'
    if p.endswith('/'): p+='index.html'
    if not os.path.exists(p) or not p.endswith('.html'): continue
    s=open(p,encoding='utf-8').read()
    rows.append((words(s),p))
def typ(p):
    if re.match(r'^(fr/)?motifs/|^[a-z]{2}/motifs/|^en/patterns/',p) or '/patterns/' in p or p.startswith('motifs/'): return 'motifs'
    if 'hexag' in p or 'esagrammi' in p: return 'hexagrammes'
    if re.search(r'galerie|gallery|galeria|galleria|bicolore|tricolore|quadricolore|animations|gammes|pattern-scales|escalas|galerie',p): return 'galeries'
    if re.search(r'encodeur|encoder|codificador|calques|360|layers|capas|creer|create|crear|creation|chladni|cymat|cimatica|voir-sa-musique|see-your-music|ver-tu|outil|tools|herramientas|telechargements|downloads|fonds-ecran|wallpaper',p): return 'outils'
    return 'autres'
g=collections.defaultdict(list)
for w,p in rows:
    if w<80: g[typ(p)].append((w,p))
if '--verifie' in sys.argv:
    import json as _j
    val=_j.load(open('data/pages-courtes-validees.json',encoding='utf-8'))['pages']
    mauvais=[(w,p) for w,p in rows if p in val and w<80]
    for w,p in mauvais: print('ÉCHEC',p,w,'mots (< 80)')
    print('OK    pages validées : %d, toutes ≥ 80 mots'%len(val) if not mauvais else '%d page(s) trop courte(s)'%len(mauvais)); sys.exit(1 if mauvais else 0)
print(len(rows),'pages lues')
for k,v in g.items(): print(k,len(v))
for k in ('outils','galeries','autres'):
    print('==',k)
    for w,p in sorted(g[k])[:60]: print(w,p)
