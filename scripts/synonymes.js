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

// Stéganographie et cryptologie : mots-clés JSON-LD complets (au-delà des 8 de la légende), phrase visible et DOI tirés de data/travaux.json (jamais écrits ici)
const { charger } = require('./travaux-donnees.js');
let _geo = null;
function geoPad() {
  if (_geo) return _geo;
  const depots = charger().depots;
  const note = depots.find((d) => d.research_id === 'geo-pad-note'), code = depots.find((d) => d.research_id === 'geo-pad-code');
  if (!note || !code || !note.doi || !code.doi) throw new Error('data/travaux.json : geo-pad-note et geo-pad-code (avec doi) sont requis par scripts/synonymes.js');
  _geo = { note, code };
  return _geo;
}
const termesJsonLd = (lang, cle) => termesCles(lang, cle).concat(D.concepts.secret_liste[lang]);
function phraseSecret(lang) {
  const g = geoPad(), a = (d) => `<a href="https://doi.org/${d.doi}">doi:${d.doi}</a>`;
  return D.phrases_secret[lang].replace('{note}', g.note.titre.split(':')[0]).replace('{doiNote}', a(g.note)).replace('{doiCode}', a(g.code));
}
const aboutSecret = (lang) => { const g = geoPad(); return D.concepts.secret_liste[lang].map((nom, i) => ({ '@type': 'Thing', name: nom, url: `https://doi.org/${(i ? g.code : g.note).doi}` })); };
module.exports = { variante, termesAlt, termesCles, termesJsonLd, phraseSecret, aboutSecret, TOUS: D };
