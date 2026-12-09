#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   La page « Galerie bicolore UP » (galerie-bicolore-up.html) : les motifs unifiés 12 × 12 lus en deux couleurs par la règle des
   triangles (dossiers 397, 400, 408 et 409, Anibal Edelberto Amiot, 9 décembre 2026). Écrite depuis deux sources :
   data/galerie-bicolore-up.json (les textes, le DOI de concept du dépôt) et data/galerie-bicolore-up-images.json (les images, engendrées par
   tools/generate_galerie_bicolore_up.py). Deux zones écrites ici : @galerie-up-tete et @galerie-up ; le reste (en-tête, pied, hreflang) est posé par
   scripts/build-header.js. Français pour l'instant ; les autres langues viendront avec leur relecture.

   La page se lit sans JavaScript : tous les panneaux sont dans le HTML, la lecture bicolore est celle qui s'affiche, chaque légende lie la lecture
   tricolore. Aucun traceur. Les images sont chargées à la demande (loading="lazy").

   Usage : node scripts/build-galerie-bicolore-up.js            écrit la page
           node scripts/build-galerie-bicolore-up.js --verifie  échoue si elle est périmée
   ============================================================ */
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const { LANGUES } = require('./langues.js');
const { avecQueue } = require('./queue-alt.js');
const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/galerie-bicolore-up.json'), 'utf8'));
const IM = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/galerie-bicolore-up-images.json'), 'utf8'));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const remplir = (g, v) => g.replace(/\{(\w+)\}/g, (m, k) => (k in v ? v[k] : m));
const zone = (nom, corps) => `<!-- @${nom}:start — engendré par scripts/build-galerie-bicolore-up.js depuis data/galerie-bicolore-up.json, ne pas éditer ici -->\n${corps.replace(/\n+$/, '')}\n<!-- @${nom}:end -->`;
const fichierDe = (u) => (u.endsWith('/') ? `${u}index.html` : u);
const dimensions = (f) => { const b = fs.readFileSync(path.join(ROOT, f)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };

const erreurs = [];
if (!/^10\.5281\/zenodo\.\d+$/.test(G.zenodo.doi_concept)) erreurs.push('DOI de concept absent ou mal formé');
for (const s of IM.sections) for (const c of s.classes) for (const k of ['tricolore', 'bicolore', 'svg']) if (c[k] && !fs.existsSync(path.join(ROOT, c[k]))) erreurs.push(`image absente : ${c[k]}`);
if (erreurs.length) { for (const e of erreurs) console.error(`ÉCHEC ${e}`); process.exit(1); }

function page(l) {
  const T = G.textes[l], A = G.adresses[l], u = A.page, canon = `${SITE}/${u}`, p = '../'.repeat(fichierDe(u).split('/').length - 1);
  const origine = (o, ext) => (o === 'H' ? T.origineH : ext ? T.origineE : T.origineN);
  const figure = (c, nom, orig, extra = '', exterieure = false) => {
    const [w, h] = dimensions(c.bicolore);
    const altBi = avecQueue(remplir(T.alt, { nom, lecture: T.lectureBi.toLowerCase(), origine: orig, regle: T.reglesCourt }), l);
    const altTri = avecQueue(remplir(T.alt, { nom, lecture: T.lectureTri.toLowerCase(), origine: orig, regle: T.reglesCourt }), l);
    const [wt, ht] = dimensions(c.tricolore);
    return `<figure class="gb-fig" data-origine="${c.origine}"${c.pic ? ` data-pic="${c.pic.join(',')}"` : ''} data-nom="${esc(nom)}" data-orig="${esc(orig)}" data-bi="${p}${c.bicolore}" data-tri="${p}${c.tricolore}"${c.svg ? ` data-svg="${p}${c.svg}"` : ''}>
  <a class="gb-zoom" href="${p}${c.bicolore}" aria-label="${esc(remplir(T.agrandir, { nom }))}"><img class="gb-bi" src="${p}${c.bicolore}" width="${w}" height="${h}" loading="lazy" decoding="async" alt="${esc(altBi)}"><img class="gb-tri" src="${p}${c.tricolore}" width="${wt}" height="${ht}" loading="lazy" decoding="async" alt="${esc(altTri)}"></a>
  <figcaption><b>${esc(nom)}</b><a class="gb-autre" href="${p}${c.tricolore}">${esc(remplir(T.autreLecture, { lecture: T.lectureTri.toLowerCase() }))}</a></figcaption>
</figure>`;
  };
  const sec = (id) => IM.sections.find((s) => s.id === id).classes;
  const sous = (id, titre) => {
    const cl = sec(id);
    const fig = (c) => { const nom = remplir(T.classeIso, { id: c.id, origine: origine(c.origine) }); return figure(c, nom, origine(c.origine)); };
    return `<div class="gb-sous" id="gb-${id}" data-sous="${id}">
  <h3>${esc(titre)}</h3>
  <h4>${esc(T.refsTitre)}</h4>
  <div class="gb-grille">
${cl.filter((c) => c.origine === 'H').map(fig).join('\n')}
  </div>
  <h4>${esc(T.nouvellesTitre)}</h4>
  <div class="gb-grille">
${cl.filter((c) => c.origine === 'N').map(fig).join('\n')}
  </div>
</div>`;
  };
  const c12 = sec('ordre12-314');
  const fig12 = (c) => figure(c, remplir(T.classe12, { id: c.id, origine: origine(c.origine, true), a: c.pic[0], b: c.pic[1] }), origine(c.origine, true));
  const corps = `<div class="atalanta-zone" style="--atalanta-plate:url(/assets/atalanta/plate-23-galerie.avif);">
<header class="atalanta-block" style="padding:32px 24px;">
  <span class="corner tl"></span><span class="corner tr"></span><span class="corner bl"></span><span class="corner br"></span>
  <span class="corner2 tl2"></span><span class="corner2 tr2"></span><span class="corner2 bl2"></span><span class="corner2 br2"></span>
  <nav class="breadcrumb" aria-label="${esc(T.ariane)}">
    <a href="${A.accueil}">${esc(T.accueil)}</a><span class="sep">/</span><span aria-current="page">${esc(T.miette)}</span>
  </nav>
  <h1>${esc(T.h1)}</h1>
  <p class="gb-intro">${esc(T.intro)}</p>
</header>
</div>
<div class="gb-page" id="gb-page">
<section class="gb-regle" aria-labelledby="gb-regle-t">
  <h2 id="gb-regle-t">${esc(T.reglesCourt.split(' : ')[0])}</h2>
  <p>${esc(T.regle1)}</p>
  <p>${esc(T.regle2)}</p>
  <p class="gb-auteur">${esc(T.auteurLigne)}</p>
</section>
<div class="gb-barre" role="group" aria-label="${esc(T.lectureLabel)}" id="gb-lecture">
  <span class="gb-lbl">${esc(T.lectureLabel)}</span>
  <button type="button" data-lecture="bi" aria-pressed="true">${esc(T.lectureBi)}</button>
  <button type="button" data-lecture="tri" aria-pressed="false">${esc(T.lectureTri)}</button>
</div>
<div class="gb-barre" role="tablist" id="gb-onglets">
  <button type="button" role="tab" data-onglet="ordre6" aria-selected="true">${esc(T.onglets.ordre6)}</button>
  <button type="button" role="tab" data-onglet="ordre12" aria-selected="false">${esc(T.onglets.ordre12)}</button>
</div>
<section class="gb-panneau" id="gb-ordre6" data-panneau="ordre6">
  <p class="gb-note">${esc(T.ordre6Intro)}</p>
  <div class="gb-barre" role="group" id="gb-bascule6">
    <button type="button" data-sous="ordre6-isometries-12" aria-pressed="true">${esc(T.classesIso)}</button>
    <button type="button" data-sous="ordre6-translations-24" aria-pressed="false">${esc(T.classesTrans)}</button>
  </div>
${sous('ordre6-isometries-12', T.classesIso)}
${sous('ordre6-translations-24', T.classesTrans)}
</section>
<section class="gb-panneau" id="gb-ordre12" data-panneau="ordre12">
  <p class="gb-note">${esc(T.ordre12Intro)}</p>
  <div class="gb-barre" role="group" aria-label="${esc(T.filtreLabel)}" id="gb-filtres">
    <span class="gb-lbl">${esc(T.filtreLabel)}</span>
    <button type="button" data-filtre="tous" aria-pressed="true">${esc(T.filtreTous)}</button>
    <button type="button" data-filtre="H" aria-pressed="false">${esc(T.filtreH)}</button>
    <button type="button" data-filtre="N" aria-pressed="false">${esc(T.filtreN)}</button>
    <button type="button" data-filtre="pic44" aria-pressed="false">${esc(T.filtrePic)}</button>
  </div>
  <p class="gb-note gb-petit">${esc(T.filtreNote)}</p>
  <div class="gb-grille" id="gb-grille12">
${c12.map(fig12).join('\n')}
  </div>
</section>
<dialog id="gb-dialog" aria-label="${esc(T.h1)}">
  <button type="button" class="gb-fermer" id="gb-fermer">${esc(T.fermer)}</button>
  <img id="gb-grand" alt="">
  <div class="gb-legende">
    <b id="gb-nom"></b> · <span id="gb-orig"></span>
    <p>${esc(T.regle1)}</p>
    <p>${esc(T.regle2)}</p>
    <p class="gb-auteur">${esc(T.auteurLigne)}</p>
    <p class="gb-liens"><a id="gb-png" download href="#">${esc(T.telechargerPng)}</a> <a id="gb-svg" download href="#">${esc(T.telechargerSvg)}</a></p>
  </div>
</dialog>
<section class="gb-encadre" aria-labelledby="gb-vocab">
  <h2 id="gb-vocab">${esc(T.vocabTitre)}</h2>
  <p>${esc(T.vocab)}${l === 'fr' ? `<a href="${A.lexique}#bicolore">${esc(T.lienBicolore)}</a> · <a href="${A.lexique}#tricolore">${esc(T.lienTricolore)}</a> · <a href="${A.lexique}#unifie-pattern-unifie">${esc(T.lienUnifie)}</a>${esc(T.vocabSuite)}` : `<a href="${A.lexique}">${esc(T.lienLexique)}</a>${esc(T.vocabSuite)}`}</p>
  <h2>${esc(T.depotTitre)}</h2>
  <p>${esc(T.depotOrdre6)}<a href="https://doi.org/${G.zenodo.doi_concept}">${G.zenodo.doi_concept}</a>${esc(G.zenodo.ordre12_depose ? T.depotOrdre12Depose : T.depotOrdre12)}</p>
  <p><a href="${A.gammes}"${/gammes\.html$/.test(A.gammes) && l !== 'fr' ? ' hreflang="fr"' : ''}>${esc(T.retourGammes)}</a></p>
</section>
<p class="gb-licence">${esc(T.licenceLigne)}</p>
</div>
<script src="${p}assets/galerie-bicolore-up.js" defer></script>`;
  const tete = zone('galerie-up-tete', [
    `<title>${esc(T.titre)}</title>`,
    `<meta name="description" content="${esc(T.description)}">`,
    `<meta name="author" content="Anibal Edelberto Amiot">`,
    `<link rel="canonical" href="${canon}">`,
    `<meta property="og:title" content="${esc(T.titre)}">`,
    `<meta property="og:description" content="${esc(T.description)}">`,
    `<meta property="og:image" content="${SITE}/${sec('ordre6-isometries-12')[0].bicolore}">`,
    `<meta property="og:url" content="${canon}">`,
    `<meta property="og:type" content="website">`,
    `<meta name="twitter:card" content="summary_large_image">`,
    `<meta name="twitter:title" content="${esc(T.titre)}">`,
    `<meta name="twitter:description" content="${esc(T.description)}">`,
    `<link rel="stylesheet" href="${p}assets/fonts/barlow-semi-condensed/barlow-semi-condensed.css">`,
    `<link rel="stylesheet" href="${p}style.css">`,
    `<link rel="stylesheet" href="${p}assets/fonts.css">`,
    `<link rel="stylesheet" href="${p}assets/breadcrumb.css">`,
    `<link rel="stylesheet" href="${p}assets/atalanta-bg.css">`,
    `<link rel="stylesheet" href="${p}assets/galerie-bicolore-up.css">`,
  ].join('\n'));
  return { l, u, tete, corps: zone('galerie-up', corps) };
}

const verifie = process.argv.includes('--verifie');
const ecarts = [];
let ecrites = 0;
const langues = Object.keys(G.textes);
for (const { l, u, tete, corps } of langues.map(page)) {
  const f = path.join(ROOT, fichierDe(u));
  const avant = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
  let s;
  if (avant && avant.includes('<!-- @galerie-up:start')) {
    s = avant.replace(/<!-- @galerie-up-tete:start[\s\S]*?<!-- @galerie-up-tete:end -->/, () => tete).replace(/<!-- @galerie-up:start[\s\S]*?<!-- @galerie-up:end -->/, () => corps);
  } else {
    const lang = LANGUES[l].hreflang || l;
    s = `<!DOCTYPE html>\n<html lang="${lang}">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n${tete}\n</head>\n<body>\n<div class="wrap">\n<main id="contenu">\n<!-- @langues:start -->\n<!-- @langues:end -->\n${corps}\n</main>\n</div>\n</body>\n</html>\n`;
  }
  if (s === avant) continue;
  ecarts.push(fichierDe(u));
  if (!verifie) { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s, 'utf8'); ecrites++; }
}
if (verifie) {
  if (ecarts.length) { console.error(`${ecarts.length} page(s) ne correspondent pas à leur source : ${ecarts.join(', ')}\nRelancer : node scripts/build-galerie-bicolore-up.js && node scripts/build-header.js`); process.exit(1); }
  console.log(`La galerie bicolore UP est conforme à ses sources (${langues.join(', ')}).`);
} else console.log(`${ecrites} page(s) écrites sur ${langues.length}.`);
