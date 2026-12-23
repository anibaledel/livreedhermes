/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   lib-galerie-1056.js — logique commune aux deux pages du corpus de 1 056 (galerie-1056-tri.html, galerie-1056-bi.html) :
   écrite une seule fois ici et appelée par scripts/build-galerie-1056-tri.js et scripts/build-galerie-1056-bi.js (un
   script par lecture, « lecture » = 'tri' ou 'bi'), pour ne pas recopier deux fois la même page.

   Sources : data/galerie-1056.json (textes, français seulement pour l'instant — même logique que
   scripts/build-galerie-bicolore-up.js, « les autres langues viendront avec leur relecture ») et
   data/galerie-1056-images.json (les 1 056 motifs rangés par échiquier, engendré par tools/generate_galerie_1056.py
   depuis data/up1056-centre.json). Seize échiquiers de 64 classes + 32 classes réservées, chacun un <details> natif :
   la page se lit entièrement sans JavaScript (le contenu est dans le HTML, <details> s'ouvre au clavier et à la
   souris sans script). Chaque motif porte un lien vers sa lecture jumelle (bicolore <-> tricolore) sur l'autre page.
   Aucun traceur. Images chargées à la demande (loading="lazy").

   Usage (par les deux scripts) : node scripts/build-galerie-1056-<lecture>.js            écrit la page
                                   node scripts/build-galerie-1056-<lecture>.js --verifie  échoue si elle est périmée
   ============================================================ */
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/galerie-1056.json'), 'utf8'));
const IM = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/galerie-1056-images.json'), 'utf8'));
// Le nom réel des 64 hexagrammes (pinyin + nom français, numérotés King Wen — le numéro traditionnel, celui que
// les gens cherchent : voir scripts/hexagram-titres.js) : HEX_KW est extrait de tirage-livree-hermes.html, la
// source unique déjà utilisée par scripts/generate-hexagram-pages.js et scripts/generate-motif-pages.js. Un alt
// qui ne porterait que des numéros (id, position) d'une image à l'autre est un gabarit répété que les moteurs
// pénalisent (prompt d'Anibal, 23 décembre 2026).
const HEX_KW = require('./extract-hexagram-data.js').HEX_KW;
const hexagramName = (kw) => { const [pinyin, nom] = HEX_KW[kw]; return `${pinyin}, ${nom}`; };

// Les mots-clés de l'alt (volet « design et motifs », demande d'Anibal du 23 décembre 2026 : « un atlas de motifs
// textiles périodiques qui traduit les 64 hexagrammes du Yi King et les 16 signes de géomancie en formes
// géométriques »). Six thèmes fournis par l'auteur, répartis selon le contexte de chaque image plutôt qu'au
// hasard uniforme (pas scripts/synonymes.js : ce vocabulaire est propre à cette galerie, pas au reste du site).
//   - tricolore (galerie-1056-tri.html) : Formes + Couleurs (teintes du tricolore, triangles locaux) + Textile.
//   - bicolore (galerie-1056-bi.html) : Couleurs (échange des couleurs) + Géométrie (propriétés de la
//     construction, formulées de façon variable) + Yi King (tous les motifs) ou Géomancie (Board 1 seulement :
//     c'est l'échiquier où s'appliquent les 16 signes — les classes réservées et les autres échiquiers reçoivent
//     le volet Yi King général, qui leur reste exact, plutôt que « 16 signes »/« bigrammes » hors de propos).
const MOTS = {
  formes: ['motifs unifiés (UP)', 'maille 12 × 12', 'motif périodique', 'pavage', 'échiquier de motifs', 'atlas visuel de motifs'],
  couleursTri: ['palette tricolore', 'teinte mauve', 'teinte magenta', 'teinte orange', 'triangles locaux'],
  couleursBi: ['palette bicolore', 'échange des couleurs', 'mauve et magenta'],
  geometrie: ['motif invariant sur le tore', 'quatre diagonales périodiques', 'quart de tour centré', 'demi-décalage diagonal', 'symétrie du motif', 'invariance de la construction'],
  yiKing: ['64 hexagrammes', 'lecture à six cases', 'code binaire', 'ordre par poids binaire', 'hexagramme complémentaire'],
  geomancie: ['16 signes de géomancie', 'bigramme supérieur', 'bigramme inférieur', 'deux phases géométriques', 'quatre classes de supports bicolores'],
  textile: ['étoffe', 'jacquard', 'rapport de motif', 'superposition de calques', 'tirage', 'motif à porter'],
};
// Un tirage déterministe (haché sur l'identifiant de l'image, jamais aléatoire : une image donnée garde toujours
// le même alt d'une régénération à l'autre) de n termes DISTINCTS pris dans l'union des thèmes donnés.
const crypto = require('crypto');
const hash32 = (s) => crypto.createHash('sha1').update(s).digest().readUInt32BE(0);
function tirer(themes, graine, n) {
  const pool = [].concat(...themes.map((t) => MOTS[t]));
  const pris = pool.slice();
  for (let i = pris.length - 1; i > 0; i--) { const j = hash32(`${graine}|${i}`) % (i + 1); [pris[i], pris[j]] = [pris[j], pris[i]]; }
  return pris.slice(0, n);
}
// Les mots-clés d'une figure donnée, selon la page (tri/bi) et, en bicolore, selon l'échiquier (Board 1 : géomancie ; sinon Yi King général).
function motsDe(c, lecture) {
  const graine = `${c.id}-${lecture}`;
  if (lecture === 'tri') return tirer(['formes', 'couleursTri', 'textile'], graine, 4);
  const voletOrdonne = c.board === 1 ? 'geomancie' : 'yiKing';
  return [...tirer(['couleursBi', 'geometrie'], graine, 3), tirer([voletOrdonne], `${graine}|dernier`, 1)[0]];
}

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const remplir = (g, v) => g.replace(/\{(\w+)\}/g, (m, k) => (k in v ? v[k] : m));
const zone = (nom, corps) => `<!-- @${nom}:start — engendré par scripts/lib-galerie-1056.js (scripts/build-galerie-1056-${nom.endsWith('bi') || nom.includes('-bi-') ? 'bi' : 'tri'}.js) depuis data/galerie-1056.json, ne pas éditer ici -->\n${corps.replace(/\n+$/, '')}\n<!-- @${nom}:end -->`;

// Dimensions : PNG (en-tête IHDR) ou SVG (attributs width/height sur la racine).
function dimensions(f) {
  const abs = path.join(ROOT, f);
  if (f.endsWith('.svg')) {
    const s = fs.readFileSync(abs, 'utf8');
    const m = /<svg[^>]*\bwidth="(\d+(?:\.\d+)?)"[^>]*\bheight="(\d+(?:\.\d+)?)"/.exec(s);
    if (!m) throw new Error(`dimensions SVG introuvables : ${f}`);
    return [Math.round(Number(m[1])), Math.round(Number(m[2]))];
  }
  const b = fs.readFileSync(abs);
  return [b.readUInt32BE(16), b.readUInt32BE(20)];
}

function construire(lecture) {
  if (lecture !== 'tri' && lecture !== 'bi') throw new Error("lecture attendue : 'tri' ou 'bi'");
  const autre = lecture === 'tri' ? 'bi' : 'tri';
  const T = G.textes.fr, A = G.adresses.fr;
  const PAGE = A[lecture], PAGE_AUTRE = A[autre];
  const canon = `${SITE}/${PAGE}`;
  const vignetteCle = lecture === 'tri' ? 'tricolore_vignette' : 'bicolore_vignette';
  const svgCle = lecture === 'tri' ? 'tricolore_svg' : 'bicolore_svg';

  const figure = (c) => {
    const [w, h] = dimensions(c[vignetteCle]);
    const nom = remplir(T.classeNom, { id: c.id, position: c.position });
    const hex = hexagramName(c.king_wen);
    const lieu = c.board != null ? remplir(T.altLieuBoard, { board: c.board, position: c.position }) : remplir(T.altLieuReservee, { position: c.position });
    const mots = motsDe(c, lecture).join(', ');
    const alt = remplir(T.alt, { hex, lieu, lecture: T[`lecture${lecture === 'tri' ? 'Tri' : 'Bi'}`], kw: c.king_wen, mots });
    const meta = c.king_wen != null
      ? `${remplir(T.kingWen, { n: c.king_wen })} · ${remplir(T.hexagramme, { bits: c.hexagram_bits })}`
      : remplir(T.hexagramme, { bits: c.hexagram_bits });
    return `<figure class="gb-fig" id="${esc(c.id)}">
  <a class="gb-zoom" href="${esc(c[svgCle])}" aria-label="${esc(remplir(T.agrandir, { nom }))}"><img class="gb-bi" src="${esc(c[vignetteCle])}" width="${w}" height="${h}" loading="lazy" decoding="async" alt="${esc(alt)}"></a>
  <figcaption><b>${esc(nom)}</b><span>${esc(meta)}</span><a class="gb-autre" href="${esc(PAGE_AUTRE)}#${esc(c.id)}">${esc(remplir(T.voirAutre, { lecture: T[`lecture${autre === 'tri' ? 'Tri' : 'Bi'}`] }))}</a><a class="gb-autre" href="${esc(c[svgCle])}" download>${esc(T.telechargerSvg)}</a></figcaption>
</figure>`;
  };

  const echiquiers = IM.sections.filter((s) => s.numero !== null).map((s) => {
    const poids = Math.min(...s.classes.map((c) => c.binary_weight));
    return `<details class="gb-echiquier" id="gb-${s.id}" open>
  <summary>${esc(remplir(T.echiquier, { n: s.numero }))}</summary>
  <p class="gb-note gb-petit">${esc(remplir(T.echiquierIntro, { poids }))}</p>
  <div class="gb-grille">
${s.classes.map(figure).join('\n')}
  </div>
</details>`;
  });
  const reservees = IM.sections.find((s) => s.id === 'reservees');
  const detailsReservees = `<details class="gb-echiquier" id="gb-reservees">
  <summary>${esc(T.reservees)}</summary>
  <p class="gb-note gb-petit">${esc(T.reserveesIntro)}</p>
  <div class="gb-grille">
${reservees.classes.map(figure).join('\n')}
  </div>
</details>`;

  const corps = `<div class="atalanta-zone" style="--atalanta-plate:url(/assets/atalanta/plate-23-galerie.avif);">
<header class="atalanta-block" style="padding:32px 24px;">
  <span class="corner tl"></span><span class="corner tr"></span><span class="corner bl"></span><span class="corner br"></span>
  <span class="corner2 tl2"></span><span class="corner2 tr2"></span><span class="corner2 bl2"></span><span class="corner2 br2"></span>
  <nav class="breadcrumb" aria-label="${esc(T.ariane)}">
    <a href="${esc(A.accueil)}">${esc(T.accueil)}</a><span class="sep">/</span><span aria-current="page">${esc(T[`miette${lecture === 'tri' ? 'Tri' : 'Bi'}`])}</span>
  </nav>
  <h1>${esc(T[`h1${lecture === 'tri' ? 'Tri' : 'Bi'}`])}</h1>
  <p class="gb-intro">${esc(remplir(T.quiEstQuoi, { ici: T[`lecture${lecture === 'tri' ? 'Tri' : 'Bi'}`], autre: T[`lecture${autre === 'tri' ? 'Tri' : 'Bi'}`] }))}</p>
</header>
</div>
<div class="gb-page" id="gb-page">
<section class="gb-regle" aria-labelledby="gb-regle-t">
  <h2 id="gb-regle-t">${esc(T.onglets)}</h2>
  <p>${esc(T.intro1)}</p>
  <p>${esc(T.intro2)}</p>
  <p>${esc(T.intro3)}</p>
  <p class="gb-auteur">${esc(T.auteurLigne)}</p>
</section>
${echiquiers.join('\n')}
${detailsReservees}
<section class="gb-encadre" aria-labelledby="gb-sources">
  <h2 id="gb-sources">${esc(T.sourcesTitre)}</h2>
  <p>${esc(T.sources)}<a href="https://doi.org/${G.zenodo.doi_livree_hermes}">${esc(T.lienLivree)}</a>${esc(T.sourcesSuite)}<a href="https://doi.org/${G.zenodo.doi_corpus_256_animation}">${esc(T.lienCorpus256)}</a>${esc(T.sourcesFin)}</p>
</section>
<section class="gb-encadre" aria-labelledby="gb-vocab">
  <h2 id="gb-vocab">${esc(T.vocabTitre)}</h2>
  <p>${esc(T.vocab)}<a href="${esc(A.lexique)}">${esc(T.lienLexique)}</a>${esc(T.vocabSuite)}</p>
</section>
<section class="gb-encadre" aria-labelledby="gb-ancien">
  <h2 id="gb-ancien">${esc(T.ancienTitre)}</h2>
  <p>${esc(T.ancien)}</p>
</section>
<p class="gb-licence">${esc(T.licenceLigne)}</p>
</div>`;

  const titre = T[`titre${lecture === 'tri' ? 'Tri' : 'Bi'}`];
  const description = T[`description${lecture === 'tri' ? 'Tri' : 'Bi'}`];
  const og = IM.sections[0].classes[0][vignetteCle];
  const tete = zone(`galerie-1056-${lecture}-tete`, [
    `<title>${esc(titre)}</title>`,
    `<meta name="description" content="${esc(description)}">`,
    `<meta name="author" content="Anibal Edelberto Amiot">`,
    `<link rel="canonical" href="${canon}">`,
    `<meta property="og:title" content="${esc(titre)}">`,
    `<meta property="og:description" content="${esc(description)}">`,
    `<meta property="og:image" content="${SITE}/${og}">`,
    `<meta property="og:url" content="${canon}">`,
    `<meta property="og:type" content="website">`,
    `<meta name="twitter:card" content="summary_large_image">`,
    `<meta name="twitter:title" content="${esc(titre)}">`,
    `<meta name="twitter:description" content="${esc(description)}">`,
    `<link rel="stylesheet" href="assets/fonts/barlow-semi-condensed/barlow-semi-condensed.css">`,
    `<link rel="stylesheet" href="style.css">`,
    `<link rel="stylesheet" href="assets/fonts.css">`,
    `<link rel="stylesheet" href="assets/breadcrumb.css">`,
    `<link rel="stylesheet" href="assets/atalanta-bg.css">`,
    `<link rel="stylesheet" href="assets/galerie-bicolore-up.css">`,
    `<link rel="stylesheet" href="assets/galerie-1056.css">`,
  ].join('\n'));
  return { PAGE, tete, corps: zone(`galerie-1056-${lecture}`, corps) };
}

function ecrire(lecture) {
  const verifie = process.argv.includes('--verifie');
  const { PAGE, tete, corps } = construire(lecture);
  const f = path.join(ROOT, PAGE);
  const avant = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
  const nomTete = `galerie-1056-${lecture}-tete`, nomCorps = `galerie-1056-${lecture}`;
  let s;
  if (avant && avant.includes(`<!-- @${nomCorps}:start`)) {
    s = avant
      .replace(new RegExp(`<!-- @${nomTete}:start[\\s\\S]*?<!-- @${nomTete}:end -->`), () => tete)
      .replace(new RegExp(`<!-- @${nomCorps}:start[\\s\\S]*?<!-- @${nomCorps}:end -->`), () => corps);
  } else {
    s = `<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n${tete}\n</head>\n<body>\n<div class="wrap">\n<main id="contenu">\n<!-- @langues:start -->\n<!-- @langues:end -->\n${corps}\n</main>\n</div>\n</body>\n</html>\n`;
  }
  if (s === avant) { console.log(`${PAGE} : déjà conforme.`); return; }
  if (verifie) { console.error(`PÉRIMÉ ${PAGE}\nRelancer : node scripts/build-galerie-1056-${lecture}.js && node scripts/build-header.js`); process.exit(1); }
  fs.mkdirSync(path.dirname(f), { recursive: true });
  fs.writeFileSync(f, s, 'utf8');
  console.log(`${PAGE} écrite.`);
}

module.exports = { ecrire };
