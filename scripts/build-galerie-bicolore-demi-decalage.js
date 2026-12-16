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
// le dépôt du catalogue (version 1.0.0 publiée le 16 décembre 2026) : on cite le DOI de concept dans le texte (il mène toujours à la dernière version) et le DOI de version dans la référence complète
const CAT_CONCEPT = '10.5281/zenodo.25277284', CAT_VERSION = '10.5281/zenodo.25277286';
const CAT_TITRE = 'Catalogue UP : 111 classes tricolores et 253 classes bicolores à demi-décalage, en trois lectures séparées, avec code et données';
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const verifie = process.argv.includes('--verifie');
const corpus = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/corpus-256.json'), 'utf8'));
const CAT = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/catalogue-up/classes-111-253.json'), 'utf8'));
const COL = { V: '#662d91', M: '#ee2a7b', O: '#fbb040' };

const PAIRES = [
  ['BASE-YANG', 'PAR2-YANG-YIN-MUT'], ['BASE-YANG-MUT', 'PAR2-YIN-MUT-YANG-MUT'],
  ['PAR2-YIN-YANG', 'PAR3-SANS-YANG-MUT'], ['PAR2-YIN-YANG-MUT', 'PAR3-SANS-YANG'],
];

async function main() {
  const { lectureBinaire, TRIANGLES, QUARTS } = await import(path.join(ROOT, 'assets/lecture-binaire.js'));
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
  // ---- le catalogue : 111 classes tricolores (noyau 64, 884 35, 409 12) et leurs lectures, dessinées par le moteur du site ----
  const casesDe = (t) => Array.from({ length: 144 }, (_, i) => { const [n, e, s_, o] = [...t.slice(4 * i, 4 * i + 4)].map(Number);
    if (n === e && e === s_ && s_ === o) return { type: 'pleine', bit: n };
    if (n === e && s_ === o) return { type: 'coupee', diagonale: '\\', triangles: [{ points: TRIANGLES['\\'].NE, bit: n }, { points: TRIANGLES['\\'].SO, bit: s_ }] };
    if (n === o && e === s_) return { type: 'coupee', diagonale: '/', triangles: [{ points: TRIANGLES['/'].NO, bit: n }, { points: TRIANGLES['/'].SE, bit: s_ }] };
    return { type: 'quatre', triangles: [n, e, s_, o].map((bit, k) => ({ cote: 'NESO'[k], points: QUARTS['NESO'[k]], bit })) }; });
  const cr = (svg) => svg.replace('<svg ', '<svg shape-rendering="crispEdges" ');
  const svgTricolore = (g) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 12" width="600" height="600" shape-rendering="crispEdges">\n${g.map((l, r) => [...l].map((k, c) => `<rect x="${c}" y="${r}" width="1" height="1" fill="${COL[k]}"/>`).join('')).join('\n')}\n</svg>\n`;
  const lecturesEgales = (nom, tricolore, triangles, aplat) => {
    const { cases } = lectureBinaire(tricolore, nom);
    const t = cases.map((k) => (k.type === 'pleine' ? [k.bit, k.bit, k.bit, k.bit] : k.type === 'coupee' ? (k.diagonale === '\\' ? [k.triangles[0].bit, k.triangles[0].bit, k.triangles[1].bit, k.triangles[1].bit] : [k.triangles[0].bit, k.triangles[1].bit, k.triangles[1].bit, k.triangles[0].bit]) : k.triangles.map((x) => x.bit)).join('')).join('');
    if (t !== triangles) throw new Error(`${nom} : triangles locaux ≠ lecture-binaire.js`);
    const { bits } = aplatDemiDecalage(tricolore, layerOf, nom);
    if (Array.from({ length: 12 }, (_, r) => Array.from(bits.slice(r * 12, r * 12 + 12)).join('')).join('') !== aplat.join('')) throw new Error(`${nom} : aplat ≠ bicolore-aplat.js`);
  };
  const ligneClasse = (dossier, nom, libelle, meta, c, ecrireTri = true) => {
    lecturesEgales(nom, c.tricolore, c.triangles, c.aplat);
    const base = `${DIR_SVG}/${dossier}/${nom}`;
    ecrire(`${base}-tricolore.svg`, svgTricolore(c.tricolore));
    ecrire(`${base}-triangles.svg`, cr(motifSvg(casesDe(c.triangles), [...PALETTE_DEFAUT], APLAT, { size: 600 })));
    ecrire(`${base}-aplat.svg`, cr(motifSvg(c.aplat.join('').split('').map(Number), [...PALETTE_DEFAUT], APLAT, { size: 600 })));
    const img = (k, alt) => `<img src="${base}-${k}.svg" width="200" height="200" loading="lazy" decoding="async" alt="${esc(alt)}">`;
    return `<div class="cat-ligne"><div class="cat-nom"><b>${esc(libelle)}</b><span>${esc(meta)}</span></div>
  <figure>${img('tricolore', libelle + ' : grille tricolore')}<figcaption>tricolore</figcaption></figure>
  <figure>${img('triangles', libelle + ' : triangles locaux')}<figcaption>triangles locaux</figcaption></figure>
  <figure>${img('aplat', libelle + ' : aplat')}<figcaption>aplat</figcaption></figure></div>`;
  };
  const noyau = CAT.noyau.map((c, i) => ligneClasse('noyau', c.id, `Classe ${String(i + 1).padStart(2, '0')}`, `représentant ${c.id} · ${c.membres} grille${c.membres > 1 ? 's' : ''} de la classe`, c)).join('\n');
  const c884 = CAT['884'].map((c) => ligneClasse('884', c.classe, c.classe, `source ${c.source} · ${c.membres} source${c.membres > 1 ? 's' : ''} du 884`, c)).join('\n');
  const c409 = CAT['409'].map((c) => ligneClasse('409', c.export_id, c.export_id, `classe source ${c.classe_source} · champ ${c.champ} du 409 (représentant ${c.export_id.slice(-1)} de deux classes d'aplat)`, c)).join('\n');
  const dir409 = fs.readdirSync(path.join(ROOT, DIR_SVG, '409-directionnel')).filter((x) => x.endsWith('.png')).sort();
  if (dir409.length !== 20) throw new Error(`409-directionnel : ${dir409.length} images, 20 attendues`);
  const figDir = dir409.map((n) => { const nom = n.replace('.png', ''); const lib = nom.startsWith('historique') ? `Historique ${nom.slice(-2)}` : `Nouvelle ${nom.slice(-2)}`;
    return `<figure class="gb-fig"><a class="gb-zoom" href="${DIR_SVG}/409-directionnel/${n}"><img class="gb-bi" src="${DIR_SVG}/409-directionnel/${n}" width="200" height="200" loading="lazy" decoding="async" alt="${esc(lib)} : lecture directionnelle du 409"></a><figcaption><b>${esc(lib)}</b></figcaption></figure>`; }).join('\n');
  const comptes = CAT.comptes;
  if (comptes.classes_tricolores.total !== 111 || comptes.classes_bicolores.total !== 253 || 111 + 123 + 20 - 1 !== 253) throw new Error('comptes du catalogue : 111 tricolores, 253 bicolores attendus');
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
  const titre = "Galerie bicolore à demi-décalage : 111 classes tricolores, 253 bicolores — La Livrée d'Hermès";
  const desc = "Le catalogue des motifs unifiés à demi-décalage vérifié : 111 classes tricolores (noyau, 884, 409) et 253 classes bicolores en trois lectures séparées.";
  const url = `${SITE}/${PAGE}`;
  const ld = {
    '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': `${url}#page`, url, name: titre, description: desc, inLanguage: 'fr',
    author: { '@id': `${SITE}/a-propos.html#anibal-amiot` }, license: 'https://creativecommons.org/licenses/by-nc/4.0/',
    isBasedOn: [{ '@type': 'Dataset', '@id': `https://doi.org/${CAT_CONCEPT}`, name: CAT_TITRE, url: `https://doi.org/${CAT_CONCEPT}`, version: '1.0.0', datePublished: '2026-12-16',
      creator: { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: 'Anibal Edelberto Amiot', url: `${SITE}/a-propos.html`, sameAs: ['https://orcid.org/0009-0002-6414-9448'] },
      license: 'https://creativecommons.org/licenses/by-nc/4.0/', isAccessibleForFree: true, description: 'Le catalogue de cette galerie : 111 classes tricolores et 253 classes bicolores à demi-décalage, avec le code et les données.' },
    { '@type': 'Dataset', '@id': `https://doi.org/${DOI_CONCEPT}`, name: 'Corpus de 256 grilles unifiées 12×12 (tricolore et lecture binaire) — La Livrée d\'Hermès', url: `https://doi.org/${DOI_CONCEPT}`,
      description: 'Corpus de référence de 256 grilles tricolores 12×12 (teintes V, M, O) du couple yang / yang_mut : 4 paires de familles × 64 hexagrammes, 128 paires {motif, négatif}, 64 classes à translation torique près ; le décalage (6,6) échange les teintes V et M ; lecture binaire en quatre triangles par case.',
      creator: { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: 'Anibal Edelberto Amiot', url: `${SITE}/a-propos.html`, sameAs: ['https://orcid.org/0009-0002-6414-9448'] },
      license: 'https://creativecommons.org/licenses/by-nc/4.0/', isAccessibleForFree: true }],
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
  <p class="gb-intro">Le catalogue des motifs unifiés à demi-décalage vérifié : 111 classes tricolores et 253 classes bicolores, présentées par origine et par lecture, sans les mélanger. Brouillon, non lié.</p>
</header>
</div>
<div class="gb-page" id="gb-page">
<section class="gb-regle" aria-labelledby="gb-regle-t">
  <h2 id="gb-regle-t">Ce que montre cette galerie</h2>
  <p>Chaque motif est une grille unifiée de 12 × 12 cases en trois classes (V, M, jaune) dont le décalage de (6, 6) échange V et M ; le <a href="lexique.html#demi-decalage-demi-periode">demi-décalage</a> ne laisse en place que la teinte jaune. Les motifs <a href="lexique.html#tricolore">tricolores</a> sont lus en deux couleurs (<a href="lexique.html#bicolore">bicolore</a>) par trois lectures distinctes, qu'il ne faut jamais prendre pour des variantes l'une de l'autre :</p>
  <ul>
    <li><b>Triangles locaux</b> : la règle de lecture binaire du 3 octobre 2026 (assets/lecture-binaire.js) coupe chaque case jaune en triangles selon ses voisins immédiats.</li>
    <li><b>Aplat</b> : un seul bit par case, déduit du corpus tricolore par la règle <code>layer_nearest_offset_order</code> (assets/bicolore-aplat.js) : une case jaune prend le bit de la case non jaune la plus proche du même niveau de construction, à distance égale la plus proche dans l'ordre des décalages. Le lexique n'a pas encore d'entrée « aplat ».</li>
    <li><b>Triangles directionnels du 409</b> : la lecture du paquet Zenodo 25015733 (bicolore_up.py), où chaque triangle prend la couleur de la première case non jaune rencontrée dans sa direction. Elle diffère de la lecture locale sur 16 cases par grille du noyau.</li>
  </ul>
  <p>Ce n'est ni la <a href="galerie-bicolore.html">Galerie bicolore</a> (142 motifs fermés sur le cube, un autre système), ni la <a href="galerie-bicolore-up.html">Galerie bicolore UP</a> (gammes de classes), ni la <a href="galerie-patterns-unifies.html">Galerie tricolore</a> (les grilles en trois classes).</p>
  <p class="gb-auteur">Une classe tricolore : translations entières du tore, rotations et réflexions, échange V/M (jaune fixe) ; une classe bicolore : translations entières, rotations et réflexions, complément. « Nouveau » veut dire extérieur au catalogue sous ces conventions, pas inédit dans toute la littérature.</p>
</section>
<section class="gb-encadre" aria-labelledby="gb-comptes">
  <h2 id="gb-comptes">Les comptes</h2>
  <table class="cat-comptes">
    <caption>Classes du catalogue</caption>
    <thead><tr><th scope="col">Origine</th><th scope="col">Classes tricolores</th><th scope="col">Statut</th></tr></thead>
    <tbody>
      <tr><th scope="row"><a href="#origine-noyau">Noyau</a> (corpus de 256 grilles)</th><td>64</td><td>demi-décalage strict vérifié sur les 256 grilles</td></tr>
      <tr><th scope="row"><a href="#origine-884">884</a> (corpus historique)</th><td>35</td><td>classes absentes du noyau ; 62 sources, critère (6,6) réappliqué : 62 sur 62</td></tr>
      <tr><th scope="row"><a href="#origine-409">409</a> (paquet Zenodo)</th><td>12</td><td>classes absentes du noyau ; 64 champs, critère (6,6) : 64 sur 64</td></tr>
      <tr><th scope="row">Total</th><td>111</td><td>64 + 35 + 12</td></tr>
    </tbody>
  </table>
  <table class="cat-comptes">
    <caption>Classes bicolores, par lecture</caption>
    <thead><tr><th scope="col">Lecture</th><th scope="col">Classes</th></tr></thead>
    <tbody>
      <tr><th scope="row">Triangles locaux</th><td>111</td></tr>
      <tr><th scope="row">Aplat</th><td>123</td></tr>
      <tr><th scope="row">Triangles directionnels du 409</th><td>20</td></tr>
      <tr><th scope="row">Intersection connue (N01 : triangles locaux et aplat)</th><td>− 1</td></tr>
      <tr><th scope="row">Réunion</th><td>253</td></tr>
    </tbody>
  </table>
  <p>111 + 123 + 20 − 1 = 253. Le total porte sur les lectures effectivement calculées : il ne dit pas que chaque classe a toutes les lectures possibles.</p>
</section>
<section class="gb-sous cat-origine" id="origine-noyau" aria-labelledby="t-noyau">
  <h3 id="t-noyau">Origine 1 — le noyau : 64 classes (256 grilles)</h3>
  <p class="gb-note">Corpus de référence de 256 grilles, quatre paires de familles de 64, <a href="https://doi.org/${DOI_CONCEPT}">doi:${DOI_CONCEPT}</a>. Demi-décalage strict vérifié sur les 256 grilles (script de vérification du corpus). Un représentant par classe ; le détail des 256 grilles est plus bas.</p>
  <div class="cat-lignes">
${noyau}
  </div>
</section>
<section class="gb-sous cat-origine" id="origine-884" aria-labelledby="t-884">
  <h3 id="t-884">Origine 2 — le corpus historique 884 : 35 classes propres</h3>
  <p class="gb-note">Le « 884 » est une version historique du catalogue (12 septembre 2026, reconstruite depuis l'historique du dépôt), remplacée par le corpus de 512 grilles de la <a href="galerie-patterns-unifies.html">Galerie tricolore</a> : ce n'est pas le corpus actuel. Ses 62 grilles extérieures au noyau forment 35 classes, chacune avec une seule classe d'aplat. Un représentant par classe.</p>
  <div class="cat-lignes">
${c884}
  </div>
</section>
<section class="gb-sous cat-origine" id="origine-409" aria-labelledby="t-409">
  <h3 id="t-409">Origine 3 — le paquet Zenodo 409 : 12 classes propres</h3>
  <p class="gb-note">Les 48 champs « nouveaux » du paquet <a href="https://doi.org/10.5281/zenodo.25015733">doi:10.5281/zenodo.25015733</a> forment 12 classes tricolores. Triangles locaux : 12 classes ; aplat : 24, car la règle d'aplat est orientée et la source de chaque classe donne deux classes d'aplat : deux représentants (A et B) par classe, 24 lignes. Les 8 champs historiques du paquet sont des grilles du noyau.</p>
  <div class="cat-lignes">
${c409}
  </div>
</section>
<section class="gb-sous cat-origine" id="lecture-directionnelle" aria-labelledby="t-dir">
  <h3 id="t-dir">Lecture à part — les triangles directionnels du 409 : 20 classes</h3>
  <p class="gb-note">Images déposées dans le paquet <a href="https://doi.org/10.5281/zenodo.25015733">doi:10.5281/zenodo.25015733</a> (lecture bicolore_up.py) : 12 classes nouvelles et 8 classes historiques. Cette lecture n'est pas celle des triangles locaux : elle n'est présentée ici que pour elle-même.</p>
  <div class="gb-grille">
${figDir}
  </div>
</section>
<section class="gb-sous" id="detail-noyau" aria-labelledby="t-detail">
  <h3 id="t-detail">Détail du noyau : les 256 grilles, par famille</h3>
  <div class="gb-barre" role="group" aria-label="Style" id="gb-style">
    <span class="gb-lbl">Style</span>
    <button type="button" data-style="tri" aria-pressed="true">Triangles locaux</button>
    <button type="button" data-style="aplat" aria-pressed="false">Aplat</button>
  </div>
</section>
${sections.join('\n')}
<section class="gb-encadre" aria-labelledby="gb-citer">
  <h2 id="gb-citer">Citer cette galerie</h2>
  <p>Cette galerie n'a pas de DOI propre. Son catalogue est déposé sur Zenodo : <em>${esc(CAT_TITRE)}</em>, <a href="https://doi.org/${CAT_CONCEPT}">doi:${CAT_CONCEPT}</a> (toutes versions), version 1.0.0 : <a href="https://doi.org/${CAT_VERSION}">doi:${CAT_VERSION}</a>. Il s'appuie sur le corpus de 256 grilles, <a href="https://doi.org/${DOI_CONCEPT}">doi:${DOI_CONCEPT}</a> (toutes versions), version 1.0 : <a href="https://doi.org/${DOI_VERSION}">doi:${DOI_VERSION}</a>, sur le paquet 409, <a href="https://doi.org/10.5281/zenodo.25015733">doi:10.5281/zenodo.25015733</a>, et sur l'article, <a href="https://doi.org/10.5281/zenodo.23991050">doi:10.5281/zenodo.23991050</a>.</p>
  <p>Amiot, Anibal Edelberto (2026). ${esc(CAT_TITRE)} (version 1.0.0). Zenodo. https://doi.org/${CAT_VERSION}</p>
  <p>Pour le noyau seul : Amiot, Anibal Edelberto (2026). Corpus de 256 grilles unifiées 12×12 (tricolore et lecture binaire) — La Livrée d'Hermès (version 1.0). Zenodo. https://doi.org/${DOI_VERSION}</p>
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
