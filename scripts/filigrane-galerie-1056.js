#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   Filigrane discret sur les images publiques de la galerie du corpus de
   1 056 (galerie-1056-tri.html / galerie-1056-bi.html) : demande d'Anibal
   suite au renoncement au script anti-copie (clic droit bloqué, etc. —
   inefficace et contraire à la convention « sans JS » du site). Le script
   anti-copie a été abandonné ; ce filigrane protège à la place les SVG
   publics affichés/téléchargeables sur le site, sans gêner la lecture du
   motif ni introduire de JavaScript.

   Aucune convention de filigrane existante n'a été trouvée ailleurs dans
   le dépôt (scripts d'export export-galerie-vector.js,
   export-galerie-pinterest.js, export-galerie-hires.js : aucun filigrane,
   ce sont des livrables "propres" pour impression/stock). Celui-ci est
   donc propre à la galerie-1056, et n'affecte aucun autre export.

   Principe : un élément SVG surimposé (pas de rasterisation), un texte
   diagonal très discret (nom de domaine, faible opacité), au centre de
   chaque motif, qui n'empêche pas de lire le motif mais rend une copie
   isolée de l'image facilement identifiable comme provenant du site.

   Portée : UNIQUEMENT assets/galerie-1056/{tri,bi}/*.svg (les images
   publiques du site, affichées en grand via les liens « agrandir » et
   « télécharger SVG » des deux pages). Ne touche JAMAIS :
     - les fichiers du paquet de reproduction Zenodo
       (depot-1056-galerie-centree, brouillon 25554651) : dépôt
       scientifique, fichiers propres, sans filigrane ;
     - data/up1056-centre.json (données sources, non des images) ;
     - les 22 autres galeries du site (hors sujet de cette demande).

   Les vignettes PNG (assets/galerie-1056/thumb-{tri,bi}/*.png, affichées
   dans la grille des deux pages) sont ensuite régénérées depuis les SVG
   filigranés via rsvg-convert, à la même largeur (120 px) que la
   génération d'origine (voir render_1056_gallery.py, --thumb-px 120) :
   le filigrane se retrouve donc aussi sur l'image réellement visible
   dans la grille, pas seulement sur le SVG plein format.

   Idempotent : un SVG déjà filigrané (marqueur id="gb-filigrane") n'est
   pas re-filigrané. --verifie : échoue si un SVG du périmètre n'a pas son
   filigrane, sans rien écrire.

   Usage :
     node scripts/filigrane-galerie-1056.js             (applique + régénère les vignettes)
     node scripts/filigrane-galerie-1056.js --verifie    (contrôle seul, n'écrit rien)
   ============================================================ */

const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const REPO_ROOT = path.join(__dirname, '..');
const A = path.join(REPO_ROOT, 'assets', 'galerie-1056');
const DOMAINE = 'anibal-amiot.com';
const MARQUEUR_ID = 'gb-filigrane';
const THUMB_PX = 120; // identique à render_1056_gallery.py --thumb-px (valeur par défaut)

const VERIFIE = process.argv.includes('--verifie');

function filigrane(viewBoxSize) {
  const c = viewBoxSize / 2;
  // Texte diagonal centré, faible opacité, double passe blanc+noir pour
  // rester lisible comme filigrane (jamais comme gêne) sur les trois
  // teintes de la palette tricolore (mauve/magenta/orange) ou les octets
  // bicolores : un filet clair + un filet sombre, chacun très transparent,
  // se superposent pour donner un contraste minimal quel que soit le fond.
  return (
    `<g id="${MARQUEUR_ID}" aria-hidden="true" font-family="Helvetica, Arial, sans-serif" ` +
    `font-size="${Math.round(viewBoxSize * 0.075)}" text-anchor="middle" ` +
    `transform="rotate(-32 ${c} ${c})">` +
    `<text x="${c}" y="${c}" fill="#000000" fill-opacity="0.16">${DOMAINE}</text>` +
    `<text x="${c}" y="${c}" fill="#ffffff" fill-opacity="0.16" transform="translate(0.6 0.6)">${DOMAINE}</text>` +
    `</g>`
  );
}

function viewBoxTaille(svg) {
  const m = svg.match(/viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"/);
  if (!m) throw new Error('viewBox introuvable');
  return Math.max(parseFloat(m[1]), parseFloat(m[2]));
}

function appliquer(fichier) {
  const svg = fs.readFileSync(fichier, 'utf8');
  if (svg.includes(`id="${MARQUEUR_ID}"`)) return false; // déjà filigrané
  const taille = viewBoxTaille(svg);
  const g = filigrane(taille);
  if (!svg.includes('</svg>')) throw new Error(`</svg> introuvable dans ${fichier}`);
  const svgFiligrane = svg.replace('</svg>', `${g}</svg>`);
  if (!VERIFIE) fs.writeFileSync(fichier, svgFiligrane);
  return true;
}

function dossiers() {
  return ['tri', 'bi'].map((d) => path.join(A, d));
}

function main() {
  let total = 0;
  let manquants = 0;
  for (const dossier of dossiers()) {
    const fichiers = fs.readdirSync(dossier).filter((f) => f.endsWith('.svg')).sort();
    for (const f of fichiers) {
      total++;
      const chemin = path.join(dossier, f);
      const svg = fs.readFileSync(chemin, 'utf8');
      const dejaFiligrane = svg.includes(`id="${MARQUEUR_ID}"`);
      if (VERIFIE) {
        if (!dejaFiligrane) {
          manquants++;
          console.error(`MANQUE   ${path.relative(REPO_ROOT, chemin)} : pas de filigrane`);
        }
      } else if (!dejaFiligrane) {
        appliquer(chemin);
      }
    }
  }

  if (VERIFIE) {
    if (manquants > 0) {
      console.error(`ÉCHEC   ${manquants}/${total} SVG de la galerie-1056 sans filigrane.`);
      process.exit(1);
    }
    console.log(`OK      filigrane présent sur les ${total} SVG de la galerie-1056 (tri + bi).`);
    return;
  }

  console.log(`Filigrane appliqué : ${total} SVG (tri + bi) dans assets/galerie-1056/.`);

  // Régénération des vignettes PNG depuis les SVG filigranés, à la même
  // largeur que la génération d'origine (render_1056_gallery.py).
  let vignettes = 0;
  for (const lecture of ['tri', 'bi']) {
    const srcDir = path.join(A, lecture);
    const dstDir = path.join(A, `thumb-${lecture}`);
    const fichiers = fs.readdirSync(srcDir).filter((f) => f.endsWith('.svg')).sort();
    for (const f of fichiers) {
      const svgPath = path.join(srcDir, f);
      const pngPath = path.join(dstDir, f.replace(/\.svg$/, '.png'));
      execFileSync('rsvg-convert', ['-w', String(THUMB_PX), '-h', String(THUMB_PX), '-o', pngPath, svgPath]);
      vignettes++;
    }
  }
  console.log(`Vignettes PNG régénérées depuis les SVG filigranés : ${vignettes} (thumb-tri + thumb-bi, ${THUMB_PX}px).`);
}

main();
