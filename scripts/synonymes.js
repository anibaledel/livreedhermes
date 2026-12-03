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
// Mots-clés visibles (8) : les 5 termes de l'alt (donc aucun terme d'alt absent de la ligne) + « Yi King (art divinatoire) » + 2 expressions du « pool » choisies par hachage ;
// langues sans pool : les 8 termes d'origine. Le JSON-LD reçoit tout le pool (termesJsonLd).
function hachage(cle, terme) { return crypto.createHash('sha1').update(`${cle}|${terme}`).digest().readUInt32BE(0); }
function termesCles(lang, cle, { yiKing = true } = {}) {
  const pool = (D.concepts.pool || {})[lang];
  if (!pool) return D.gabarits.cles.filter((g) => yiKing || g !== '{yi_div}').map((g) => remplir(g, lang, cle));
  const base = termesAlt(lang, cle).replace(/^[^,、]*?12×12/, (m) => m.replace(/\s*12×12$/, '')).split(/、|, /).map((x) => x.trim());
  const reste = pool.slice().sort((a, b) => hachage(cle, a) - hachage(cle, b)).slice(0, 2);
  return [...base, ...(yiKing ? [variante('yi_div', lang, cle)] : []), ...reste];
}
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
const termesJsonLd = (lang, cle) => [...new Set(termesCles(lang, cle).concat((D.concepts.pool || {})[lang] || [], D.concepts.secret_liste[lang]))];
function phraseSecret(lang) {
  const g = geoPad(), a = (d) => `<a href="https://doi.org/${d.doi}">doi:${d.doi}</a>`;
  return D.phrases_secret[lang].replace('{note}', g.note.titre.split(':')[0]).replace('{doiNote}', a(g.note)).replace('{doiCode}', a(g.code));
}
const aboutSecret = (lang) => { const g = geoPad(); return D.concepts.secret_liste[lang].map((nom, i) => ({ '@type': 'Thing', name: nom, url: `https://doi.org/${(i ? g.code : g.note).doi}` })); };
// Images de carrés et de grilles écrites à la main (prompt 332) : « carré magique, stéganographie, cryptologie », dans la langue de la page
const queueCarres = (lang) => [D.concepts.carre[lang][0], ...D.concepts.secret_liste[lang]].join(', ');
// Liens « définition » vers le lexique du dépôt (prompt 335) : une ligne, les termes en français (le lexique est en français), annoncés par hreflang hors du français
const TERMES_DEFINIS = [['monochrome', 'monochrome'], ['tricolore', 'tricolore'], ['unifié', 'unifie-pattern-unifie'], ['demi-décalage', 'demi-decalage-demi-periode'], ['calque', 'calque']];
const LIBELLE_DEFINITIONS = { fr: 'Définitions au lexique :', en: 'Definitions in the lexicon (in French):', es: 'Definiciones en el léxico (en francés):', th: 'คำนิยามในคลังศัพท์ (ภาษาฝรั่งเศส):', zh: '词汇表中的定义（法语）：', ru: 'Определения в лексиконе (по-французски):', pt: 'Definições no léxico (em francês):', hi: 'शब्दकोश में परिभाषाएँ (फ़्रेंच में):', de: 'Definitionen im Lexikon (auf Französisch):', it: 'Definizioni nel lessico (in francese):', ja: '用語集の定義（フランス語）：' };
const ancreLexique = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const { adresseDans } = require('./langues.js');
const LIBELLE_LEXIQUE = { en: 'Definitions: see the lexicon', es: 'Definiciones: véase el léxico', th: 'คำนิยาม: ดูคลังศัพท์', zh: '定义：见词汇表', ru: 'Определения: см. лексикон', pt: 'Definições: ver o léxico', hi: 'परिभाषाएँ: शब्दकोश देखें', de: 'Definitionen: siehe Lexikon', it: 'Definizioni: vedi il lessico', ja: '定義：用語集を参照' };
// en français : un lien par terme, avec son ancre ; dans les autres langues : le lexique de la langue de la page (règle de tools/check_langue_des_liens.mjs), qui renvoie lui-même au lexique du dépôt (fr)
const lienDefinitions = (lang) => lang === 'fr'
  ? `<p class="lex-defs">${LIBELLE_DEFINITIONS.fr} ` + TERMES_DEFINIS.map(([x, anc]) => `<a href="https://anibal-amiot.com/lexique.html#${anc}">${x}</a>`).join(' · ') + '</p>'
  : `<p class="lex-defs">${LIBELLE_LEXIQUE[lang]} : <a href="https://anibal-amiot.com/${adresseDans('lexique.html', lang)}">${adresseDans('lexique.html', lang)}</a></p>`;
module.exports = { lienDefinitions, queueCarres, variante, termesAlt, termesCles, termesJsonLd, phraseSecret, aboutSecret, TOUS: D };
