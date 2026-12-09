// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 9 décembre 2026
//
// etats.js — la légende des états de publication, lue dans data/etats.json : une seule source pour /research/
// (tools/build_research.py), /travaux.html et ses versions (scripts/build-travaux.js) et /travaux/ (scripts/build-resumes.js).
// Les langues autres que le français utilisent le texte anglais, balisé lang="en" : aucune traduction non relue.
'use strict';
const fs = require('fs');
const path = require('path');
const ETATS = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'etats.json'), 'utf8'));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const L = (lang) => (lang === 'fr' ? 'fr' : 'en');
const TITRE = { fr: 'États', en: 'States' };
const PHRASE = {
  fr: "Une seule légende, identique sur /research/, /travaux.html et /travaux/. Un travail sans état n'a pas d'état de publication établi : rien n'est présumé.",
  en: 'One legend, identical on /research/, /travaux.html and /travaux/. A work with no state has no established publication state: nothing is presumed.',
};
function etatLabel(code, lang) { return code ? ETATS.etats[code][L(lang)] : null; }
function legendeHtml(lang, indent = '    ') {
  const l = L(lang);
  const attr = lang !== 'fr' && lang !== 'en' ? ' lang="en"' : '';
  const items = ETATS.ordre.map((k) => `${indent}  <li><strong>${esc(ETATS.etats[k][l])}</strong> — ${esc(ETATS.etats[k]['def_' + l])}</li>`).join('\n');
  return `${indent}<div class="rs-legende-bloc"${attr}>\n${indent}<h3>${TITRE[l]}</h3>\n${indent}<p class="travaux-meta">${esc(PHRASE[l])}</p>\n${indent}<ul class="rs-legende">\n${items}\n${indent}</ul>\n${indent}</div>\n`;
}
module.exports = { ETATS, etatLabel, legendeHtml };
