// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// synonymes.js — une variante par concept, choisie par hachage de la clé de l'image (prompt 332). Source : data/synonymes.json.
//   termesAlt(lang, cle)  → « unified pattern 12×12, Jacquard weaving, generative art, magic square, Yi King » (une variante par concept)
//   termesCles(lang, cle) → les 8 mots-clés (légende, JSON-LD) ; « Yi King (art divinatoire) » seulement avec { yiKing: true }
// Un concept sans variante pour la langue donnée fait échouer la construction, plutôt qu'écrire « undefined » dans une page.
const crypto = require('crypto');
const path = require('path');
const D = require(path.join(__dirname, '..', 'data', 'synonymes.json'));

function variante(concept, lang, cle) {
  const liste = (D.concepts[concept] || {})[lang];
  if (!liste || !liste.length) throw new Error(`data/synonymes.json : concept « ${concept} » sans variante en « ${lang} »`);
  const h = crypto.createHash('sha1').update(`${concept}|${cle}`).digest().readUInt32BE(0);
  return liste[h % liste.length];
}
function remplir(gabarit, lang, cle) {
  return gabarit.replace(/\{(\w+)\}/g, (_, c) => variante(c, lang, cle));
}
const termesAlt = (lang, cle) => remplir(D.gabarits.alt[lang], lang, cle);
const termesCles = (lang, cle, { yiKing = true } = {}) =>
  D.gabarits.cles.filter((g) => yiKing || g !== '{yi_div}').map((g) => remplir(g, lang, cle));
module.exports = { variante, termesAlt, termesCles, TOUS: D };
