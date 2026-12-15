#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   La page « Galerie bicolore à demi-décalage » (galerie-bicolore-demi-decalage.html) : les 256 grilles de data/corpus-256.json (quatre paires de
   familles de 64, demi-décalage strictement vérifié, DOI 10.5281/zenodo.24396534), lues en deux couleurs par la règle des triangles
   (assets/lecture-binaire.js) et dessinées par assets/bicolore-fonds.js (motifSvg, fond P pour les cases pleines) dans la palette par défaut du site
   (assets/couleurs.js). Deux SVG par grille : assets/galerie-bicolore-demi-decalage/<id>.svg (triangles) et <id>-aplat.svg, engendrés ici depuis le corpus — aucune
   image à la main. Deux styles : « triangles » (lecture binaire) et « aplat » (un bit par case, règle layer_nearest_offset_order,
   assets/bicolore-aplat.js, prompt 476). Page en brouillon : noindex, non liée,
   hors sitemap (groupe sitemap:false de scripts/langues.js). Sans JavaScript, sans traceur ; images chargées à la demande.

   Usage : node scripts/build-galerie-bicolore-demi-decalage.js            écrit les SVG et la page
           node scripts/build-galerie-bicolore-demi-decalage.js --verifie  échoue si l'un d'eux est périmé
   ============================================================ */
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const PAGE = 'galerie-bicolore-demi-decalage.html';
const DIR_SVG = 'assets/galerie-bicolore-demi-decalage';
const DOI_CONCEPT = '10.5281/zenodo.24396534', DOI_VERSION = '10.5281/zenodo.24396535';
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const verifie = process.argv.includes('--verifie');
const corpus = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/corpus-256.json'), 'utf8'));

const PAIRES = [
  ['BASE-YANG', 'PAR2-YANG-YIN-MUT'], ['BASE-YANG-MUT', 'PAR2-YIN-MUT-YANG-MUT'],
  ['PAR2-YIN-YANG', 'PAR3-SANS-YANG-MUT'], ['PAR2-YIN-YANG-MUT', 'PAR3-SANS-YANG'],
];

async function main() {
  const { lectureBinaire } = await import(path.join(ROOT, 'assets/lecture-binaire.js'));
  const { motifSvg, APLAT } = await import(path.join(ROOT, 'assets/bicolore-fonds.js'));
  const { PALETTE_DEFAUT } = await import(path.join(ROOT, 'assets/couleurs.js'));
  const { aplatDemiDecalage } = await import(path.join(ROOT, 'assets/bicolore-aplat.js'));
  const layerOf = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/referent_360_v3.json'), 'utf8')).layer_of;
  const ecarts = [];
  const ecrire = (rel, texte) => {
    const f = path.join(ROOT, rel), avant = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
    if (avant === texte) return;
    ecarts.push(rel);
    if (!verifie) { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, texte, 'utf8'); }
  };
  for (const e of corpus.entrees) {
    const { cases } = lectureBinaire(e.tricolore, e.id);
    const svg = motifSvg(cases, [...PALETTE_DEFAUT], APLAT, { size: 600 }).replace('<svg ', '<svg shape-rendering="crispEdges" ');
    ecrire(`${DIR_SVG}/${e.id}.svg`, svg);
    const { bits } = aplatDemiDecalage(e.tricolore, layerOf, e.id);
    ecrire(`${DIR_SVG}/${e.id}-aplat.svg`, motifSvg(Array.from(bits), [...PALETTE_DEFAUT], APLAT, { size: 600 }).replace('<svg ', '<svg shape-rendering="crispEdges" '));
  }
  const figure = (e) => {
    const f0 = e.familles[0], kw = e.kingwen_par_famille[f0], ns = e.n_site_par_famille[f0];
    const src = `${DIR_SVG}/${e.id}.svg`, srcA = `${DIR_SVG}/${e.id}-aplat.svg`;
    return `<figure class="gb-fig">
  <a class="gb-zoom gb-style-tri" href="${src}" aria-label="Agrandir ${esc(e.id)}, triangles"><img class="gb-bi" src="${src}" width="300" height="300" loading="lazy" decoding="async" alt="Motif bicolore ${esc(e.id)} : grille 12 × 12 à demi-décalage vérifié, lue en triangles"></a>
  <a class="gb-zoom gb-style-aplat" href="${srcA}" aria-label="Agrandir ${esc(e.id)}, aplat"><img class="gb-bi" src="${srcA}" width="300" height="300" loading="lazy" decoding="async" alt="Motif bicolore ${esc(e.id)} : grille 12 × 12 à demi-décalage vérifié, en aplat (une couleur par case)"></a>
  <figcaption><b>${esc(e.id)}</b> · n° ${ns} du site · King Wen ${kw}</figcaption>
</figure>`;
  };
  const sections = PAIRES.map(([a, b]) => {
    const es = corpus.entrees.filter((e) => e.familles[0] === a && e.familles[1] === b);
    if (es.length !== 64) throw new Error(`${a} / ${b} : ${es.length} grilles, 64 attendues`);
    const id = a.toLowerCase();
    return `<section class="gb-sous" id="famille-${id}" aria-labelledby="t-${id}">
  <h3 id="t-${id}">${esc(a)} = ${esc(b)}</h3>
  <p class="gb-note gb-petit">64 grilles : les deux noms désignent les mêmes grilles (paire de familles du corpus). Chaque image est un SVG (deux styles), la légende donne l'identifiant du corpus, le numéro du site et le numéro King Wen.</p>
  <div class="gb-grille">
${es.map(figure).join('\n')}
  </div>
</section>`;
  });
  if (sections.length !== 4 || corpus.entrees.length !== 256) throw new Error('256 grilles en 4 paires de 64 attendues');
  const titre = "Galerie bicolore à demi-décalage : 256 motifs lus en triangles — La Livrée d'Hermès";
  const desc = "256 grilles 12 × 12 à demi-décalage vérifié, lues en deux couleurs par la règle des triangles : quatre familles de 64 motifs, d'après le corpus de référence.";
  const url = `${SITE}/${PAGE}`;
  const ld = {
    '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': `${url}#page`, url, name: titre, description: desc, inLanguage: 'fr',
    author: { '@id': `${SITE}/a-propos.html#anibal-amiot` }, license: 'https://creativecommons.org/licenses/by-nc/4.0/',
    isBasedOn: { '@type': 'Dataset', '@id': `https://doi.org/${DOI_CONCEPT}`, name: 'Corpus de 256 grilles unifiées 12×12 (tricolore et lecture binaire) — La Livrée d\'Hermès', url: `https://doi.org/${DOI_CONCEPT}`,
      description: 'Corpus de référence de 256 grilles tricolores 12×12 (teintes V, M, O) du couple yang / yang_mut : 4 paires de familles × 64 hexagrammes, 128 paires {motif, négatif}, 64 classes à translation torique près ; le décalage (6,6) échange les teintes V et M ; lecture binaire en quatre triangles par case.',
      creator: { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: 'Anibal Edelberto Amiot', url: `${SITE}/a-propos.html`, sameAs: ['https://orcid.org/0009-0002-6414-9448'] },
      license: 'https://creativecommons.org/licenses/by-nc/4.0/', isAccessibleForFree: true },
    isPartOf: { '@id': `${SITE}/#website` },
  };
  const tete = [
    `<title>${esc(titre)}</title>`, `<meta name="description" content="${esc(desc)}">`, '<meta name="author" content="Anibal Edelberto Amiot">',
    '<meta name="robots" content="noindex, nofollow">', `<link rel="canonical" href="${url}">`,
    `<meta property="og:title" content="${esc(titre)}">`, `<meta property="og:description" content="${esc(desc)}">`, `<meta property="og:url" content="${url}">`, '<meta property="og:type" content="website">',
    `<script type="application/ld+json">\n${JSON.stringify(ld, null, 2)}\n</script>`,
    '<link rel="stylesheet" href="assets/fonts/barlow-semi-condensed/barlow-semi-condensed.css">', '<link rel="stylesheet" href="style.css">',
    '<link rel="stylesheet" href="assets/fonts.css">', '<link rel="stylesheet" href="assets/breadcrumb.css">', '<link rel="stylesheet" href="assets/atalanta-bg.css">',
    '<link rel="stylesheet" href="assets/galerie-bicolore-up.css">', '<link rel="stylesheet" href="assets/galerie-bicolore-demi-decalage.css">',
  ].join('\n');
  const corps = `<div class="atalanta-zone" style="--atalanta-plate:url(/assets/atalanta/plate-23-galerie.avif);">
<header class="atalanta-block" style="padding:32px 24px;">
  <span class="corner tl"></span><span class="corner tr"></span><span class="corner bl"></span><span class="corner br"></span>
  <span class="corner2 tl2"></span><span class="corner2 tr2"></span><span class="corner2 bl2"></span><span class="corner2 br2"></span>
  <nav class="breadcrumb" aria-label="Fil d'Ariane">
    <a href="https://anibal-amiot.com/">Accueil</a><span class="sep">/</span><span aria-current="page">Galerie bicolore à demi-décalage</span>
  </nav>
  <h1>Galerie bicolore à demi-décalage</h1>
  <p class="gb-intro">Les 256 grilles du corpus de référence, quatre familles de 64, lues en deux couleurs : seul le demi-décalage strictement vérifié compte. Brouillon, non lié.</p>
</header>
</div>
<div class="gb-page" id="gb-page">
<div class="gb-barre" role="group" aria-label="Style" id="gb-style">
  <span class="gb-lbl">Style</span>
  <button type="button" data-style="tri" aria-pressed="true">Triangles</button>
  <button type="button" data-style="aplat" aria-pressed="false">Aplat</button>
</div>
<section class="gb-regle" aria-labelledby="gb-regle-t">
  <h2 id="gb-regle-t">Ce que montre cette galerie</h2>
  <p>Chaque motif est une grille unifiée de 12 × 12 cases en trois classes (V, M, jaune) dont le décalage de (6, 6) échange V et M. La lecture binaire (règle d'Anibal Edelberto Amiot du 3 octobre 2026) coupe chaque case jaune en triangles et rend le motif en deux couleurs : c'est le style « triangles ». Le style « aplat » donne une seule couleur par case : une case jaune prend le bit de la case non jaune la plus proche (distance de Manhattan sur le tore) parmi celles du même niveau de construction, à distance égale la plus proche dans l'ordre des décalages (règle <code>layer_nearest_offset_order</code>, assets/bicolore-aplat.js).</p>
  <p>Ce n'est ni la <a href="galerie-bicolore.html">Galerie bicolore</a> (142 motifs fermés sur le cube, un autre système), ni la <a href="galerie-bicolore-up.html">Galerie bicolore UP</a> (gammes de classes), ni la <a href="galerie-patterns-unifies.html">Galerie tricolore</a> (les grilles en trois classes).</p>
  <p class="gb-auteur">Rendu : assets/lecture-binaire.js et assets/bicolore-fonds.js, les mêmes que sur le reste du site.</p>
</section>
${sections.join('\n')}
<section class="gb-encadre" aria-labelledby="gb-citer">
  <h2 id="gb-citer">Citer cette galerie</h2>
  <p>Cette galerie n'a pas de DOI propre : elle cite le corpus de 256 grilles, <a href="https://doi.org/${DOI_CONCEPT}">doi:${DOI_CONCEPT}</a> (toutes versions), version 1.0 : <a href="https://doi.org/${DOI_VERSION}">doi:${DOI_VERSION}</a>.</p>
  <p>Amiot, Anibal Edelberto (2026). Corpus de 256 grilles unifiées 12×12 (tricolore et lecture binaire) — La Livrée d'Hermès (version 1.0). Zenodo. https://doi.org/${DOI_VERSION}</p>
</section>
<p class="gb-licence">Images et textes : CC BY-NC 4.0 ; code : AGPL-3.0-only, licence commerciale sur demande (<a href="licences.html">Licences</a>). © 2026 Anibal Edelberto Amiot.</p>
</div>
<script src="assets/galerie-bicolore-demi-decalage.js" defer></script>`;
  const zone = (nom, c) => `<!-- @${nom}:start — engendré par scripts/build-galerie-bicolore-demi-decalage.js, ne pas éditer ici -->\n${c}\n<!-- @${nom}:end -->`;
  const f = path.join(ROOT, PAGE), avant = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
  let s;
  if (avant && avant.includes('<!-- @galerie-dh:start')) {
    s = avant.replace(/<!-- @galerie-dh-tete:start[\s\S]*?<!-- @galerie-dh-tete:end -->/, () => zone('galerie-dh-tete', tete)).replace(/<!-- @galerie-dh:start[\s\S]*?<!-- @galerie-dh:end -->/, () => zone('galerie-dh', corps));
  } else {
    s = `<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n${zone('galerie-dh-tete', tete)}\n</head>\n<body>\n<div class="wrap">\n<main id="contenu">\n<!-- @langues:start -->\n<!-- @langues:end -->\n${zone('galerie-dh', corps)}\n</main>\n</div>\n</body>\n</html>\n`;
  }
  ecrire(PAGE, s);
  if (verifie) {
    if (ecarts.length) { console.error(`${ecarts.length} fichier(s) périmé(s) : ${ecarts.slice(0, 5).join(', ')}…\nRelancer : node scripts/build-galerie-bicolore-demi-decalage.js && node scripts/build-header.js`); process.exit(1); }
    console.log('La galerie bicolore à demi-décalage est conforme à ses sources (512 SVG et la page).');
  } else console.log(`${ecarts.length} fichier(s) écrit(s) (512 SVG + la page).`);
}
main().catch((e) => { console.error(e); process.exit(1); });
