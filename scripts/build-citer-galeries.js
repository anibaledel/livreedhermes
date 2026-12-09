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
const TITRE = { fr: 'Citer cette galerie', en: 'Cite this gallery', es: 'Citar esta galería', th: 'อ้างอิงแกลเลอรีนี้' };
const NOTE_CORPUS = {
  fr: "Cette galerie n'a pas de DOI propre. Elle cite le corpus de 256 grilles (paragraphe « Corpus citable » plus haut) : voici sa fiche Zenodo.",
  en: 'This gallery has no DOI of its own. It cites the 256-grid corpus (see the citable-corpus paragraph above): here is its Zenodo record.',
  es: 'Esta galería no tiene DOI propio. Cita el corpus de 256 cuadrículas (véase el párrafo del corpus citable más arriba): aquí está su ficha de Zenodo.',
  th: 'แกลเลอรีนี้ไม่มี DOI ของตนเอง โดยอ้างอิงคลังตัวอย่าง 256 ตาราง (ดูย่อหน้าที่อ้างถึงคลังตัวอย่างด้านบน) นี่คือหน้า Zenodo ของคลังนั้น',
};
const NOTE_LIVRE = {
  fr: "Cette galerie n'a pas de DOI propre. La page renvoie au livre La Livrée d'Hermès (DOI en bas de page) : voici la fiche Zenodo de sa version 3.0.",
  en: "This gallery has no DOI of its own. The page points to the book La Livrée d'Hermès (DOI at the foot of the page): here is the Zenodo record of its version 3.0.",
  es: 'Esta galería no tiene DOI propio. La página remite al libro La Livrée d\'Hermès (DOI al pie de la página): aquí está la ficha de Zenodo de su versión 3.0.',
  th: 'แกลเลอรีนี้ไม่มี DOI ของตนเอง หน้านี้อ้างอิงหนังสือ La Livrée d\'Hermès (DOI อยู่ท้ายหน้า) นี่คือหน้า Zenodo ของเวอร์ชัน 3.0',
};
const CORPUS = '10.5281/zenodo.24396535', LIVRE = '10.5281/zenodo.23184828';
const GALERIES = [
  { page: 'galerie-patterns-unifies.html', lang: 'fr', doi: CORPUS, note: NOTE_CORPUS },
  { page: 'galerie-bicolore.html', lang: 'fr', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'galerie-animations.html', lang: 'fr', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'en/three-colour-gallery/index.html', lang: 'en', doi: CORPUS, note: NOTE_CORPUS },
  { page: 'en/two-colour-gallery/index.html', lang: 'en', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'en/animations/index.html', lang: 'en', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'es/galeria-tricolor/index.html', lang: 'es', doi: CORPUS, note: NOTE_CORPUS },
  { page: 'es/galeria-bicolor/index.html', lang: 'es', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'es/animaciones/index.html', lang: 'es', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'th/three-colour-gallery/index.html', lang: 'th', doi: CORPUS, note: NOTE_CORPUS },
  { page: 'th/two-colour-gallery/index.html', lang: 'th', doi: LIVRE, note: NOTE_LIVRE },
  { page: 'th/animations/index.html', lang: 'th', doi: LIVRE, note: NOTE_LIVRE },
];
const A = '<!-- @citer:start — engendré par scripts/build-citer-galeries.js, ne pas éditer ici -->';
const Z = '<!-- @citer:end -->';
const verifie = process.argv.includes('--verifie');
let ecarts = 0;
for (const g of GALERIES) {
  const f = path.join(RACINE, g.page);
  let s = fs.readFileSync(f, 'utf8');
  const corps = CZ.blocCiter(g.doi, g.lang, { titre: TITRE[g.lang], note: { [g.lang]: g.note[g.lang] } });
  const bloc = `${A}\n<div class="citer-bloc" style="max-width:64ch;margin:36px auto 0;padding:0 16px;color:var(--dim);font-size:calc(13px + var(--fs-bump));line-height:1.6;">\n${corps}</div>\n${Z}`;
  const rx = new RegExp(`${A.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\\s\\S]*?${Z.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`);
  const neuf = rx.test(s) ? s.replace(rx, () => bloc) : s.replace(/\n(\s*)<\/main>/, (m, sp) => `\n${bloc}\n${sp}</main>`);
  if (!/<\/main>/.test(s)) { console.error(`ÉCART ${g.page} : pas de </main>`); ecarts++; continue; }
  if (neuf !== s) { if (verifie) { console.error(`ÉCART ${g.page} : zone @citer différente`); ecarts++; } else fs.writeFileSync(f, neuf, 'utf8'); }
}
if (verifie) { if (ecarts) process.exit(1); console.log(`OK    ${GALERIES.length} galeries : bloc « Citer cette galerie » conforme`); }
else console.log(`${GALERIES.length} galeries : bloc « Citer cette galerie » écrit`);
