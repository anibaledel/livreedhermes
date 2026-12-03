#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
# AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
#
# fabriquer_pdf.py — fabrique les PDF FR et EN de « Unified Patterns » v2.19 (copie de travail harmonisée du 6 nov. 2026) à partir des Markdown de sources/.
# Chaîne : pandoc (Markdown → HTML, formules en MathML) puis Chromium (Playwright) → PDF A4. Les sources ne sont pas modifiées ;
# l'auteur, la version et la note de version passent en métadonnées de la page de titre (les deux lignes du corps, devenues doubles, sont retirées de la copie de travail).
# Usage : python3 docs/zenodo/unified-patterns-v2-19/fabriquer_pdf.py [dossier de sortie]
import re, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent
SORTIE = Path(sys.argv[1]) if len(sys.argv) > 1 else ICI
LANGUES = {'en': ('Version 2.19 — 5 November 2026', 'Unified Patterns v2.19 (EN)'), 'fr': ('Version 2.19 — 5 novembre 2026', 'Unified Patterns v2.19 (FR)')}
tmp = Path(tempfile.mkdtemp())
for l, (version, titre) in LANGUES.items():
    src = (ICI / 'sources' / f'unified-patterns-v2.19-{l}-working.md').read_text(encoding='utf-8')
    note = re.match(r'> (.+)\n', src).group(1)
    corps = src.replace(f'\n{version}\n', '\n', 1).replace('\nAnibal Edelberto Amiot\n', '\n', 1)
    corps = re.sub(r'\A> .+\n', '', corps)
    md = tmp / f'{l}.md'; md.write_text(corps, encoding='utf-8')
    html = tmp / f'{l}.html'
    subprocess.run(['pandoc', str(md), '-s', '--mathml', '--toc', '--toc-depth=2', '-c', str(ICI / 'fabriquer.css'), '--metadata', f'pagetitle={titre}', '--metadata', 'author=Anibal Edelberto Amiot', '--metadata', f'date={version}', '--metadata', f'subtitle={note}', '-o', str(html)], check=True, stderr=subprocess.DEVNULL)
    pdf = SORTIE / f'unified-patterns-v2.19-{l}-6nov.pdf'
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{html}');await p.waitForTimeout(500);
await p.pdf({{path:'{pdf}',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin:{{top:'22mm',bottom:'20mm',left:'20mm',right:'20mm'}}}});await b.close()}})();"""
    (tmp / 'mk.js').write_text(js)
    subprocess.run(['node', str(tmp / 'mk.js')], check=True, env={**__import__('os').environ, 'NODE_PATH': '/opt/node-tools/node_modules'})
    print('écrit', pdf)
