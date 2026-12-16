#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   Les applications sur l'accueil des dix langues autres que le français (prompt 480 suite, 16 décembre 2026) : le même bandeau que l'accueil français,
   « Lancer les applications » (un bouton sous les boutons du livre), et les trois cartes (Voir sa musique, Défilé, Créer un motif) en tête de la section
   « Explorer », avec un lien vers la page des outils. Les noms et les phrases des cartes sont ceux des tuiles de navigation (scripts/nav-tiles.js, en ;
   scripts/nav-tiles-libelles.js, les autres) : aucun nom nouveau. Seuls le libellé du bouton et la phrase du lien vers les outils sont nouveaux (par IA, à relire :
   TODO-RELECTURE.md). Un outil sans page dans la langue renvoie à la page française, avec hreflang="fr" ; les adresses viennent de scripts/langues.js.
   Trois zones écrites ici, dans chaque accueil : @applications-css, @applications-bouton, @applications. Le reste de l'accueil n'est pas touché.

   Usage : node scripts/build-accueil-applications.js            écrit les dix accueils
           node scripts/build-accueil-applications.js --verifie  échoue si l'un d'eux est périmé
   ============================================================ */
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const { SITE, urlDans } = require('./langues.js');
const { TUILES } = require('./nav-tiles.js');
const { TUILES_I18N } = require('./nav-tiles-libelles.js');
const verifie = process.argv.includes('--verifie');
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// Le libellé du bouton / du titre du bloc, et la phrase qui précède le nom de la page des outils (par IA, à relire).
const TEXTES = {
  en: { lancer: 'Launch the apps', toutes: 'All the applications: the page ' },
  es: { lancer: 'Lanzar las aplicaciones', toutes: 'Todas las aplicaciones: la página ' },
  th: { lancer: 'เปิดแอปพลิเคชัน', toutes: 'แอปพลิเคชันทั้งหมด: หน้า ' },
  zh: { lancer: '启动应用', toutes: '全部应用：' },
  ru: { lancer: 'Запустить приложения', toutes: 'Все приложения: страница ' },
  pt: { lancer: 'Lançar as aplicações', toutes: 'Todas as aplicações: a página ' },
  hi: { lancer: 'एप्लिकेशन खोलें', toutes: 'सभी एप्लिकेशन: पृष्ठ ' },
  de: { lancer: 'Anwendungen starten', toutes: 'Alle Anwendungen: die Seite ' },
  it: { lancer: 'Avvia le applicazioni', toutes: 'Tutte le applicazioni: la pagina ' },
  ja: { lancer: 'アプリを起動', toutes: 'すべてのアプリ：' },
};
const CARTES = [
  { id: 'voir-sa-musique', page: 'musique-chladni.html', img: 'assets/figure-chladni-exemple-j3-re.webp', w: 360 },
  { id: 'defile', page: 'fonds-ecran.html', img: 'assets/nav-icons/fond-ecran.png', w: 128 },
  { id: 'creation-motifs', page: 'creation-motifs-yi-king.html', img: 'assets/nav-icons/creation-motifs.png', w: 128 },
];
const CSS = `  .home-acces{ display:flex; justify-content:center; align-items:center; gap:12px; flex-wrap:wrap; margin:14px 0 4px; }
  .home-acces a.appli{ border:1px solid var(--gold); color:var(--gold); text-decoration:none; font-size:calc(14px + var(--fs-bump)); letter-spacing:.08em; text-transform:uppercase; padding:12px 26px; font-weight:bold; }
  .home-acces a.appli:hover,.home-acces a.appli:focus-visible{ background:var(--gold); color:#000; }
  .apps-bloc{ margin:0 0 28px; }
  .apps-bloc h3{ font-size:calc(15px + var(--fs-bump)); font-weight:400; color:var(--gold); letter-spacing:.12em; text-transform:uppercase; text-align:center; margin:0 0 14px; }
  .apps-cartes{ display:grid; grid-template-columns:repeat(3, 1fr); gap:16px; }
  .app-carte{ display:flex; flex-direction:column; border:1px solid var(--line-strong); color:var(--dim); text-decoration:none; transition:border-color .12s ease, color .12s ease; }
  .app-carte img{ width:100%; height:150px; object-fit:contain; background:var(--panel); padding:12px; display:block; border-bottom:1px solid var(--line); box-sizing:border-box; }
  .app-texte{ display:flex; flex-direction:column; }
  .app-carte b{ display:block; color:var(--white); font-weight:400; font-size:calc(16px + var(--fs-bump)); margin:14px 18px 6px; }
  .app-carte span{ font-size:calc(13px + var(--fs-bump)); line-height:1.6; margin:0 18px 16px; }
  .app-carte:hover, .app-carte:focus-visible{ border-color:var(--gold); }
  .app-carte:hover b, .app-carte:focus-visible b{ color:var(--gold); }
  .apps-toutes{ margin:14px 0 0; text-align:center; }
  .apps-toutes a{ display:inline-block; padding:12px 18px; color:var(--gold); }
  @media (max-width:699px){ .apps-cartes{ grid-template-columns:1fr; } .app-carte{ flex-direction:row; align-items:center; } .app-carte img{ width:96px; height:96px; flex-shrink:0; border-bottom:0; border-right:1px solid var(--line); } .app-carte b{ margin:10px 14px 4px; } .app-carte span{ margin:0 14px 10px; } }
`;
const zone = (nom, c, ouvrant = '') => `${ouvrant}<!-- @${nom}:start — engendré par scripts/build-accueil-applications.js, ne pas éditer ici -->\n${c}\n<!-- @${nom}:end -->`;
const ZONE = (nom) => new RegExp(`[ \\t]*<!-- @${nom}:start[\\s\\S]*?<!-- @${nom}:end -->\\n?`);
const zoneCss = (c) => `  /* @applications-css:start — engendré par scripts/build-accueil-applications.js, ne pas éditer ici */\n${c}\n  /* @applications-css:end */\n`;
const ZONE_CSS = /[ \t]*\/\* @applications-css:start[\s\S]*?@applications-css:end \*\/\n?/;

function libelle(id, lang) {
  if (lang === 'en') { const t = TUILES.find((x) => x.id === id); return t.en; }
  const t = TUILES_I18N[id] && TUILES_I18N[id][lang];
  if (!t) throw new Error(`${id} : pas de texte en ${lang} dans nav-tiles-libelles.js`);
  return t;
}
const adresse = (page, lang) => urlDans(`${SITE}/${page}`, lang);
const francais = (url, page) => url === `${SITE}/${page}`;

function blocs(lang) {
  const T = TEXTES[lang], pre = '../';
  const cartes = CARTES.map((c) => {
    const l = libelle(c.id, lang), url = adresse(c.page, lang);
    return `      <a class="app-carte" href="${url}"${francais(url, c.page) ? ' hreflang="fr"' : ''}><img src="${pre}${c.img}" alt="" width="${c.w}" height="${c.w}" loading="lazy"><div class="app-texte"><b>${esc(l.label)}</b><span>${esc(l.excerpt)}</span></div></a>`;
  }).join('\n');
  const outils = adresse('outils.html', lang), nomOutils = libelle('outils', lang).label;
  const bloc = `      <div class="apps-bloc" id="applications">\n        <h3>${esc(T.lancer)}</h3>\n        <div class="apps-cartes">\n${cartes}\n        </div>\n        <p class="apps-toutes"><a href="${outils}"${francais(outils, 'outils.html') ? ' hreflang="fr"' : ''}>${esc(T.toutes)}${esc(nomOutils)}</a></p>\n      </div>`;
  return { bloc };
}

const ecarts = [];
for (const lang of Object.keys(TEXTES)) {
  const f = path.join(ROOT, lang, 'index.html'), avant = fs.readFileSync(f, 'utf8');
  let s = avant;
  const { bloc } = blocs(lang);
  // 1. le CSS (hors la ligne .home-acces si la page l'a déjà : en, es, th)
  s = s.replace(ZONE_CSS, '');
  const css = /\.home-acces\{/.test(s) ? CSS.split('\n').filter((l) => !/^  \.home-acces\{/.test(l)).join('\n') : CSS;
  const marq = s.indexOf('  .en-cards{');
  if (marq < 0) throw new Error(`${lang} : .en-cards{ introuvable`);
  s = s.slice(0, marq) + zoneCss(css.replace(/\n$/, '')) + s.slice(marq);
  // 2. le bouton : dans la rangée « home-acces » quand l'accueil en a une (en, es, th : à côté de « Travaux »), sinon dans une rangée posée après la zone du livre
  s = s.replace(ZONE('applications-bouton'), '');
  const lien = `<a class="appli" href="#applications">${esc(TEXTES[lang].lancer)}</a>`;
  if (s.includes('<div class="home-acces">')) s = s.replace('<div class="home-acces">\n', `<div class="home-acces">\n${zone('applications-bouton', lien, '      ')}\n`);
  else {
    const fin = '<!-- @accueil-livre:end -->\n';
    if (!s.includes(fin)) throw new Error(`${lang} : ni rangée home-acces ni zone @accueil-livre`);
    s = s.replace(fin, `${fin}    <div class="home-acces">\n${zone('applications-bouton', lien, '      ')}\n    </div>\n`);
  }
  // 3. les trois cartes, en tête de la section Explorer
  s = s.replace(ZONE('applications'), '');
  const m = /(<section class="en-section">\s*<h2>[^<]*<\/h2>\n)(\s*<div class="en-cards">)/.exec(s);
  if (!m) throw new Error(`${lang} : section Explorer introuvable`);
  s = s.replace(m[0], `${m[1]}${zone('applications', bloc, '      ')}\n${m[2]}`);
  if (s !== avant) { ecarts.push(`${lang}/index.html`); if (!verifie) fs.writeFileSync(f, s, 'utf8'); }
}
if (verifie) {
  if (ecarts.length) { console.error(`${ecarts.length} accueil(s) périmé(s) : ${ecarts.join(', ')}\nRelancer : node scripts/build-accueil-applications.js`); process.exit(1); }
  console.log('Les applications des accueils (dix langues) sont conformes à leur source.');
} else console.log(`${ecarts.length} accueil(s) écrit(s) sur ${Object.keys(TEXTES).length}.`);
