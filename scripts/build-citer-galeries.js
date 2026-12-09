// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 9 décembre 2026
//
// build-citer-galeries.js — le bloc « Citer cette galerie » des galeries françaises : date de dépôt, version, DOI de version et licence,
// tirés de l'instantané des fiches Zenodo (scripts/citation-zenodo.js). Une galerie n'a pas de DOI propre : le bloc donne la fiche du dépôt
// que la page cite déjà (le livre, ou le corpus de 256 grilles) et le dit. Zone @citer, posée avant </main>, jamais ailleurs.
//   node scripts/build-citer-galeries.js            écrit les zones
//   node scripts/build-citer-galeries.js --verifie  échoue si une zone diverge
'use strict';
const fs = require('fs');
const path = require('path');
const CZ = require('./citation-zenodo.js');
const RACINE = path.join(__dirname, '..');
const GALERIES = [
  { page: 'galerie-patterns-unifies.html', doi: '10.5281/zenodo.24396535', note: "Cette galerie n'a pas de DOI propre. Elle cite le corpus de 256 grilles (paragraphe « Corpus citable » plus haut) : voici sa fiche Zenodo." },
  { page: 'galerie-bicolore.html', doi: '10.5281/zenodo.23184828', note: "Cette galerie n'a pas de DOI propre. La page renvoie au livre La Livrée d'Hermès (DOI en bas de page) : voici la fiche Zenodo de sa version 3.0." },
  { page: 'galerie-animations.html', doi: '10.5281/zenodo.23184828', note: "Cette galerie n'a pas de DOI propre. La page renvoie au livre La Livrée d'Hermès (DOI en bas de page) : voici la fiche Zenodo de sa version 3.0." },
];
const A = '<!-- @citer:start — engendré par scripts/build-citer-galeries.js, ne pas éditer ici -->';
const Z = '<!-- @citer:end -->';
const verifie = process.argv.includes('--verifie');
let ecarts = 0;
for (const g of GALERIES) {
  const f = path.join(RACINE, g.page);
  let s = fs.readFileSync(f, 'utf8');
  const corps = CZ.blocCiter(g.doi, 'fr', { titre: 'Citer cette galerie', note: { fr: g.note } });
  const bloc = `${A}\n<div class="citer-bloc" style="max-width:64ch;margin:36px auto 0;padding:0 16px;color:var(--dim);font-size:calc(13px + var(--fs-bump));line-height:1.6;">\n${corps}</div>\n${Z}`;
  const rx = new RegExp(`${A.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\\s\\S]*?${Z.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`);
  const neuf = rx.test(s) ? s.replace(rx, () => bloc) : s.replace(/\n(\s*)<\/main>/, (m, sp) => `\n${bloc}\n${sp}</main>`);
  if (!/<\/main>/.test(s)) { console.error(`ÉCART ${g.page} : pas de </main>`); ecarts++; continue; }
  if (neuf !== s) { if (verifie) { console.error(`ÉCART ${g.page} : zone @citer différente`); ecarts++; } else fs.writeFileSync(f, neuf, 'utf8'); }
}
if (verifie) { if (ecarts) process.exit(1); console.log(`OK    ${GALERIES.length} galeries : bloc « Citer cette galerie » conforme`); }
else console.log(`${GALERIES.length} galeries : bloc « Citer cette galerie » écrit`);
