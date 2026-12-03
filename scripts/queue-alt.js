// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// queue-alt.js — la queue « carré magique, stéganographie, cryptologie » des alt d'images de carrés (prompt 332 ; décision de l'auteur, 2026-12-01), pour les pages que
// ENGENDRE un script (articles, gammes…) : tools/ajouter_termes_images.py les laisse de côté, c'est le générateur qui pose la queue, d'après la même règle (mots du texte de l'alt)
// et les mêmes termes (data/synonymes.json : carre, secret_liste), dans la langue de la page.
const path = require('path');
const SYN = require(path.join(__dirname, '..', 'data', 'synonymes.json')).concepts;
const RX = /carr[ée]|grille|cases|damier|square|grid|cells|motif|pattern|pavage|tiling|hexagram|plaque|calque|quadrat|cuadrado|cuadrícula|patrón/i;
const queue = (lang) => [SYN.carre[lang][0], ...SYN.secret_liste[lang]].join(', ');
function avecQueue(alt, lang) {
  if (!alt || !RX.test(alt) || alt.includes(queue(lang))) return alt;
  return `${alt} — ${queue(lang)}`;
}
module.exports = { queue, avecQueue };
