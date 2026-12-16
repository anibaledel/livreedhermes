#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   Les pages Outils des dix langues autres que le français, rangées en quatre catégories comme outils.html (prompt 459, 14 déc. 2026 ; ici le 16) :
   Son et animations · Création · Galeries et téléchargements · Encodage. Les cartes ne changent pas de page ni d'ordre à l'intérieur d'une catégorie ;
   leur titre est celui de la tuile de navigation de la langue (scripts/nav-tiles.js pour l'anglais, scripts/nav-tiles-libelles.js pour les autres) : un nom par
   application, le même partout (Défilé, 360 calques, Galerie tricolore, Unified Patterns…). Les noms des catégories sont nouveaux (par IA, à relire :
   TODO-RELECTURE.md). Le reste de chaque page n'est pas touché ; le JSON-LD (hasPart) reprend les mêmes noms.

   Usage : node scripts/build-outils-categories.js            écrit les dix pages
           node scripts/build-outils-categories.js --verifie  échoue si l'une d'elles est périmée
   ============================================================ */
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const { GROUPES, SITE } = require('./langues.js');
const { TUILES } = require('./nav-tiles.js');
const { TUILES_I18N } = require('./nav-tiles-libelles.js');
const verifie = process.argv.includes('--verifie');
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const CATEGORIES = [
  { id: 'son-animations', tuiles: ['voir-sa-musique', 'cymatique', 'defile', 'galerie-animations'] },
  { id: 'creation', tuiles: ['creation-motifs', 'bicolore', 'bicolore-v2', 'impression'] },
  { id: 'galeries', tuiles: ['quadricolore', 'galerie-tricolore', 'galerie-bicolore', 'motifs-svg'] },
  { id: 'encodage', tuiles: ['encodeur'] },
];
const FICHIER_TUILE = { 'musique-chladni.html': 'voir-sa-musique', 'chladni.html': 'cymatique', 'fonds-ecran.html': 'defile', 'galerie-animations.html': 'galerie-animations',
  'creation-motifs-yi-king.html': 'creation-motifs', 'bicolore.html': 'bicolore', 'creation-bicolore-v2.html': 'bicolore-v2', '360-calques.html': 'impression',
  'unified-patterns.html': 'quadricolore', 'galerie-patterns-unifies.html': 'galerie-tricolore', 'galerie-bicolore.html': 'galerie-bicolore', 'telechargements.html': 'motifs-svg', 'encodeur.html': 'encodeur' };
const NOMS = {
  en: ['Sound and animation', 'Creation', 'Galleries and downloads', 'Encoding'],
  es: ['Sonido y animaciones', 'Creación', 'Galerías y descargas', 'Codificación'],
  th: ['เสียงและแอนิเมชัน', 'สร้างสรรค์', 'แกลเลอรีและดาวน์โหลด', 'การเข้ารหัส'],
  zh: ['声音与动画', '创作', '图库与下载', '编码'],
  ru: ['Звук и анимации', 'Создание', 'Галереи и загрузки', 'Кодирование'],
  pt: ['Som e animações', 'Criação', 'Galerias e transferências', 'Codificação'],
  hi: ['ध्वनि और एनिमेशन', 'रचना', 'दीर्घाएँ और डाउनलोड', 'एन्कोडिंग'],
  de: ['Klang und Animationen', 'Erstellen', 'Galerien und Downloads', 'Kodierung'],
  it: ['Suono e animazioni', 'Creazione', 'Gallerie e download', 'Codifica'],
  ja: ['音とアニメーション', 'つくる', 'ギャラリーとダウンロード', 'エンコード'],
};
const CSS = `  .tools-cat{ max-width:1120px; margin:0 auto 36px; }
  .tools-cat-titre{ font-size:calc(19px + var(--fs-bump)); font-weight:400; color:var(--gold); margin:0 0 14px; padding-bottom:8px; border-bottom:1px solid var(--line); }
  .article-card h3{ font-size:calc(15.5px + var(--fs-bump)); font-weight:400; margin:0 0 8px; line-height:1.25; color:var(--white); }
  .article-card:hover h3{ color:var(--gold); }
`;
// groupe de traduction d'un fichier (n'importe quelle langue) → le fichier français du groupe
const FRANCAIS = new Map();
for (const g of GROUPES) { const fr = g.pages.find(([l]) => l === 'fr'); if (!fr) continue; for (const [, , f] of g.pages) FRANCAIS.set(f, fr[2]); }
const fichierDe = (url) => { const r = url.slice(SITE.length + 1); const f = r === '' ? 'index.html' : (r.endsWith('/') ? r + 'index.html' : r); return FRANCAIS.get(f) || f; };
const etiquette = (id, lang) => (lang === 'en' ? TUILES.find((t) => t.id === id).en.label : TUILES_I18N[id][lang].label);

const CSS_ZONE = /[ \t]*\/\* @outils-categories-css:start[\s\S]*?@outils-categories-css:end \*\/\n?/;
const ecarts = [];
for (const lang of Object.keys(NOMS)) {
  const adresse = GROUPES.find((g) => g.nom === 'outils').pages.find(([l]) => l === lang)[2];
  const f = path.join(ROOT, adresse), avant = fs.readFileSync(f, 'utf8');
  let s = avant;
  // la région des cartes : la grille d'origine (page à la main), ou la zone déjà écrite ici
  const ZONE_RE = /[ \t]*<!-- @outils-categories:start[\s\S]*?<!-- @outils-categories:end -->/;
  let deb, fin;
  const dejaEcrite = ZONE_RE.exec(s);
  if (dejaEcrite) { deb = dejaEcrite.index; fin = deb + dejaEcrite[0].length; }
  else {
    deb = s.indexOf('<div class="article-grid">'); if (deb > 0) deb = s.lastIndexOf('\n', deb) + 1; const finGrille = s.indexOf('\n    </div>\n  </div>', deb);
    if (deb < 0 || finGrille < 0) throw new Error(`${adresse} : grille de cartes introuvable`);
    fin = finGrille + '\n    </div>'.length;
  }
  const corps = s.slice(deb, fin);
  const cartes = corps.match(/ *<a class="article-card"[\s\S]*?<\/a>\n?/g) || [];
  const parTuile = new Map(), noms = new Map();
  for (const c of cartes) {
    const href = /href="([^"]+)"/.exec(c)[1], id = FICHIER_TUILE[fichierDe(href)];
    if (!id) throw new Error(`${adresse} : carte inconnue (${href})`);
    const label = etiquette(id, lang); noms.set(href, label);
    let carte = c.replace(/<h[23]>[\s\S]*?<\/h[23]>/, `<h3>${esc(label)}</h3>`).replace(/\n$/, '');
    // le Défilé : la phrase de sa tuile (celle d'outils.html), l'ancienne parlait de « fonds d'écran »
    if (id === 'defile') carte = carte.replace(/(<p class="article-excerpt">)[\s\S]*?(<\/p>)/, `$1${esc(lang === 'en' ? TUILES.find((t) => t.id === id).en.excerpt : TUILES_I18N[id][lang].excerpt)}$2`);
    parTuile.set(id, carte);
  }
  if (parTuile.size !== cartes.length) throw new Error(`${adresse} : deux cartes pour une même application`);
  const sections = CATEGORIES.map((c, i) => {
    const l = c.tuiles.filter((t) => parTuile.has(t)).map((t) => parTuile.get(t));
    if (!l.length) return '';
    return `    <section class="tools-cat" aria-labelledby="cat-${c.id}">\n      <h2 class="tools-cat-titre" id="cat-${c.id}">${esc(NOMS[lang][i])}</h2>\n      <div class="article-grid">\n${l.join('\n')}\n      </div>\n    </section>`;
  }).filter(Boolean).join('\n');
  // la grille unique devient quatre sections : on remplace de « <div class="article-grid"> » à la fin de la grille (le </div> de la grille compris)
  s = s.slice(0, deb) + `    <!-- @outils-categories:start — engendré par scripts/build-outils-categories.js, ne pas éditer ici -->\n${sections}\n    <!-- @outils-categories:end -->` + s.slice(fin);
  // le JSON-LD : mêmes noms
  s = s.replace(/("@type": "WebApplication", "name": ")([^"]*)(", "inLanguage": "[^"]+", "url": ")([^"]+)(")/g, (m, a, n, b, u, c) => (noms.has(u) ? `${a}${noms.get(u).replace(/"/g, '\\"')}${b}${u}${c}` : m));
  // le CSS
  s = s.replace(CSS_ZONE, '');
  const marq = s.indexOf('  .article-card{');
  if (marq < 0) throw new Error(`${adresse} : .article-card{ introuvable`);
  s = s.slice(0, marq) + `  /* @outils-categories-css:start — engendré par scripts/build-outils-categories.js, ne pas éditer ici */\n${CSS}  /* @outils-categories-css:end */\n` + s.slice(marq);
  if (s !== avant) { ecarts.push(adresse); if (!verifie) fs.writeFileSync(f, s, 'utf8'); }
}
if (verifie) {
  if (ecarts.length) { console.error(`${ecarts.length} page(s) Outils périmée(s) : ${ecarts.join(', ')}\nRelancer : node scripts/build-outils-categories.js`); process.exit(1); }
  console.log('Les pages Outils des dix langues sont rangées en quatre catégories, conformes à leur source.');
} else console.log(`${ecarts.length} page(s) Outils écrite(s) sur ${Object.keys(NOMS).length}.`);
