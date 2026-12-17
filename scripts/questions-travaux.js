// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 4 décembre 2026
//
// questions-travaux.js — questions et mots-clés des travaux (prompts 368 et 370) : pages /travaux/<id>-questions.html, /travaux/questions.html,
// /travaux/mots-cles.html, blocs « Mots-clés » des pages de travail, texte brut pour llms-full.txt. Lu par scripts/build-resumes.js,
// qui lui passe ses outils (init). Sources : `questions` et `mots_cles` de data/resumes.json (jamais éditer les pages à la main).
// Règles : chaque réponse a un statut ; chaque question une `source` interne (non affichée) ; pas de « premier / inédit / sans précédent » ;
// un terme du vocabulaire de l'auteur renvoie à son ancre du lexique ; sans JavaScript.
'use strict';

let C = null;
const init = (ctx) => { C = ctx; };

const STATUT_TXT = {
  article: { fr: "énoncé de l'article (§ cité)", en: 'statement of the article (section cited)' },
  definition: { fr: "définition de l'auteur, datée (lexique)", en: "the author's dated definition (lexicon)" },
  script: { fr: 'reproduit par le script nommé, relancé le 4 décembre 2026 depuis le paquet de scripts v1.1', en: 'reproduced by the named script, rerun on 4 December 2026 from script package v1.1' },
  rappele: { fr: "résultat rappelé d'un autre travail, non recalculé ici", en: 'result recalled from another work, not recomputed here' },
  rapporte: { fr: 'rapporté du dépôt, non recalculé', en: 'reported from the deposit, not recomputed' },
  soumission: { fr: 'contrôlé indépendamment le 4 décembre 2026, avec un script du paquet de soumission ; ce script est fourni avec la soumission et n\'est pas dans la version 1.1 publiée ; publication à confirmer', en: 'independently checked on 4 December 2026, with a script of the submission package; the script ships with the submission and is not in the published version 1.1; publication to be confirmed' },
  recompte: { fr: 'recompté le 4 décembre 2026 sur le fichier public du dépôt, par une vérification locale non versée au dépôt', en: 'recounted on 4 December 2026 on the public file of the deposit, by a local check not stored in the repository' },
  ouvert: { fr: 'ouvert : non démontré', en: 'open: not proved' },
  // prompt du 9 décembre 2026 : script du dépôt relancé à la date de la question (statut.date) ; limite écrite par l'auteur dans son texte
  reproduit: { fr: 'reproduit par', en: 'reproduced by' },
  limite: { fr: "limite déclarée par l'auteur dans son texte", en: "limit declared by the author in the text" },
};
const MOIS = { fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'], en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'] };
const dateLongue = (iso, l) => { const [y, m, d] = iso.split('-').map(Number); return l === 'fr' ? `${d === 1 ? '1er' : d} ${MOIS.fr[m - 1]} ${y}` : `${MOIS.en[m - 1]} ${d}, ${y}`; };
const fs = require('fs');
const path = require('path');
const RACINE = path.join(__dirname, '..');
let CODES = null;
const codeParChemin = (c) => { if (!CODES) CODES = new Map(JSON.parse(fs.readFileSync(path.join(RACINE, 'data/codes.json'), 'utf8')).codes.map((x) => [x.chemin, x])); return CODES.get(c); };
const CATEGORIES = { vocabulaire: { fr: "Vocabulaire de l'auteur", en: "The author's vocabulary" }, standard: { fr: 'Termes mathématiques usuels', en: 'Standard mathematical terms' }, corpus: { fr: 'Corpus et objets', en: 'Corpora and objects' }, requete: { fr: 'Formulations de recherche', en: 'Search phrasings' } };
const INTERDITS = /\b(premier|inédit|inédite|sans précédent|first ever|unprecedented)\b/i;

const urlQuestions = (t) => `${C.SITE}/travaux/${t.id}-questions.html`;
const avecQuestions = () => C.RES.travaux.filter((t) => (t.questions || []).length);
const avecMots = () => C.RES.travaux.filter((t) => (t.mots_cles || []).length);

function lienLexique(a) {
  const x = C.lexParAncre.get(a);
  return x ? `<a href="${C.SITE}/lexique.html#${a}">${C.esc(x.name)}</a>` : null;
}

function verifier() {
  for (const t of C.RES.travaux) {
    for (const q of t.questions || []) {
      if (!q.id || !/^q-\d{3}$/.test(q.id)) C.echec(`${t.id} : identifiant de question invalide (${q.id})`);
      if (!q.source) C.echec(`${t.id}/${q.id} : question sans « source »`);
      if (!q.statut || !STATUT_TXT[q.statut.code]) C.echec(`${t.id}/${q.id} : réponse sans statut reconnu`);
      if (q.statut && q.statut.code === 'soumission' && !(q.scripts_soumission || []).length) C.echec(`${t.id}/${q.id} : statut « soumission » sans script nommé`);
      if (q.statut && q.statut.code === 'reproduit') {
        if (!(q.depot_scripts || []).length) C.echec(`${t.id}/${q.id} : statut « reproduit » sans script du dépôt nommé`);
        if (!q.statut.date || !/^\d{4}-\d{2}-\d{2}$/.test(q.statut.date)) C.echec(`${t.id}/${q.id} : statut « reproduit » sans date de relance (statut.date)`);
        for (const c of q.depot_scripts || []) if (!codeParChemin(c)) C.echec(`${t.id}/${q.id} : script « ${c} » absent de data/codes.json`);
        for (const j of q.journaux || []) if (!fs.existsSync(path.join(RACINE, j))) C.echec(`${t.id}/${q.id} : journal « ${j} » introuvable`);
        if (!(q.journaux || []).length) C.echec(`${t.id}/${q.id} : statut « reproduit » sans journal déposé`);
      }
      if (q.section && (!q.section.fr || !q.section.en)) C.echec(`${t.id}/${q.id} : renvoi « section » sans forme FR et EN`);
      if (q.statut && q.statut.code === 'script') {
        if (!(q.scripts || []).length) C.echec(`${t.id}/${q.id} : statut « script » sans script nommé`);
        for (const s of q.scripts || []) if (!C.scrParId.get(s)) C.echec(`${t.id}/${q.id} : script « ${s} » absent de data/scripts.json`);
      }
      for (const a of q.lexique || []) if (!C.lexParAncre.get(a)) C.echec(`${t.id}/${q.id} : ancre du lexique « ${a} » introuvable`);
      for (const l of ['fr', 'en']) { if (!q.q[l] || !q.r[l]) C.echec(`${t.id}/${q.id} : texte ${l} manquant`); if (INTERDITS.test(q.r[l])) C.echec(`${t.id}/${q.id} : formule de priorité (« premier / inédit / sans précédent »)`); }
    }
    // raccord régional (prompt 381) : les chiffres sont ceux de l'étude 55 et de verifier_raccord.py ; aucun écart toléré
    const RACCORD = { 'q-065': ['124', '62', '10/10/32/10', '20/64', '64/64'], 'q-066': ['20/64'], 'q-068': ['13', '15', '8', '16'], 'q-069': ['128'] };
    for (const q of t.questions || []) {
      for (const tok of RACCORD[q.id] || []) if (!q.r.fr.includes(tok)) C.echec(`${t.id}/${q.id} : le chiffre « ${tok} » du raccord régional manque dans la réponse`);
      for (const l of ['fr', 'en']) {
        const txt = `${q.q[l]} ${q.r[l]}`;
        if (/sous-espace|subspace/i.test(txt) && /\b124\b/.test(txt)) C.echec(`${t.id}/${q.id} : « sous-espace » à propos des 124 champs (le filtre n'est pas linéaire)`);
        if (/(verifier_raccord|test_lectures|verification55)[^.]*(dans la v1\.1|in v1\.1)/i.test(txt) && !/pas dans|not in/i.test(txt)) C.echec(`${t.id}/${q.id} : présente un script de la soumission comme étant dans la v1.1`);
      }
    }
    const ids = (t.questions || []).map((q) => q.id);
    if (new Set(ids).size !== ids.length) C.echec(`${t.id} : identifiants de questions en double`);
    for (const m of t.mots_cles || []) {
      if (!m.terme || !m.terme.fr || !m.terme.en) C.echec(`${t.id} : mot-clé sans forme FR et EN`);
      if (m.categorie === 'vocabulaire' && !m.lexique) { /* un terme du vocabulaire sans ancre : le lexique ne le porte pas (liste à compléter) */ }
      if (m.lexique && !C.lexParAncre.get(m.lexique)) C.echec(`${t.id} : mot-clé « ${m.terme.fr} » : ancre du lexique « ${m.lexique} » introuvable`);
      for (const s of m.synonymes || []) if (!s || s === m.terme.fr) C.echec(`${t.id} : synonyme vide ou identique au terme (${m.terme.fr})`);
    }
  }
}

function statutBase(q, l) {
  const c = q.statut.code;
  let base = STATUT_TXT[c][l];
  if (c === 'article') base = l === 'fr' ? "énoncé de l'article" : 'statement of the article';
  if (c === 'recompte' && q.statut.date) base = base.replace(l === 'fr' ? '4 décembre 2026' : '4 December 2026', dateLongue(q.statut.date, l));
  if (q.section && (c === 'article' || c === 'limite')) base += `, ${q.section[l]}`;
  return base;
}

function statutHtml(q, l) {
  const sc = (q.scripts || []).map((s) => { const x = C.scrParId.get(s); return x ? `<a href="${C.urlScript(s)}">${C.esc(x.nom)}</a>` : ''; }).join(', ');
  const base = statutBase(q, l);
  const ss = (q.scripts_soumission || []).map((s) => `<code>${C.esc(s)}</code>`).join(', ');
  let rep = '';
  if (q.statut.code === 'reproduit') {
    const lst = (q.depot_scripts || []).map((c) => { const x = codeParChemin(c); return x ? `<a href="${C.esc(x.adresse)}"><code>${C.esc(c)}</code></a>` : `<code>${C.esc(c)}</code>`; }).join(', ');
    const jr = (q.journaux || []).map((j) => `<a href="${C.SITE}/${C.esc(j)}">${C.esc(path.basename(j))}</a>`).join(', ');
    rep = ` ${lst}, ${l === 'fr' ? 'relancé le' : 'rerun on'} ${dateLongue(q.statut.date, l)} (${l === 'fr' ? 'journal' : 'log'} : ${jr})${q.section ? ` · ${C.esc(q.section[l])}` : ''}`;
  }
  return `${C.esc(base)}${sc ? ` : ${sc}` : ''}${ss ? ` : ${ss}` : ''}${rep}`;
}

function statutTexte(q) {
  const base = statutBase(q, 'fr');
  const sc = (q.scripts || []).length ? ` (${q.scripts.join(', ')})` : '';
  const rep = q.statut.code === 'reproduit' ? ` ${(q.depot_scripts || []).join(', ')}, relancé le ${dateLongue(q.statut.date, 'fr')}${q.section ? ` · ${q.section.fr}` : ''}` : '';
  return `${base}${sc}${rep}`;
}

function blocQuestion(t, q, l) {
  const lex = (q.lexique || []).map(lienLexique).filter(Boolean).join(' · ');
  const variantes = l === 'fr' && q.variantes && q.variantes.fr ? `<p class="rs-corpus">Autres formulations : ${q.variantes.fr.map(C.esc).join(' · ')}</p>` : '';
  const id = l === 'fr' ? q.id : `en-${q.id}`;
  return `<h3 id="${id}">${C.esc(q.q[l])}</h3>
<p>${C.esc(q.r[l])}</p>
${variantes}<p class="rs-statut">${l === 'fr' ? 'Statut' : 'Status'} : ${statutHtml(q, l)}${lex ? ` · ${l === 'fr' ? 'Lexique' : 'Lexicon'} : ${lex}` : ''} · <a href="${urlQuestions(t)}#${id}">${l === 'fr' ? 'lien vers cette question' : 'link to this question'}</a></p>`;
}

function parThemes(t) {
  const m = new Map();
  for (const q of t.questions) { const k = q.theme.code; if (!m.has(k)) m.set(k, { theme: q.theme, qs: [] }); m.get(k).qs.push(q); }
  return [...m.values()];
}

function pageQuestions(t) {
  const url = urlQuestions(t);
  const doi = t.doi_version || t.doi_concept;
  const desc = `${t.questions.length} questions sur « ${t.titre.fr} » (${C.AUTEUR.nom}, ORCID ${C.AUTEUR.orcid}) : définitions, comptes, preuves, limites, avec statut et script.`;
  const fr = parThemes(t).map((g) => `<h2>${C.esc(g.theme.fr)}</h2>\n${g.qs.map((q) => blocQuestion(t, q, 'fr')).join('\n')}`).join('\n');
  const en = parThemes(t).map((g) => `<h2>${C.esc(g.theme.en)}</h2>\n${g.qs.map((q) => blocQuestion(t, q, 'en')).join('\n')}`).join('\n');
  const ldObj = {
    '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url, url, name: `Questions sur ${t.titre.fr}`, inLanguage: ['fr', 'en'], author: C.auteurLd, about: C.urlTravail(t.id),
    ...(doi ? { identifier: C.doiUrl(doi) } : {}), license: 'https://creativecommons.org/licenses/by-nc/4.0/', isAccessibleForFree: true,
    mainEntity: t.questions.map((q) => ({ '@type': 'Question', name: q.q.fr, answerCount: 1, acceptedAnswer: { '@type': 'Answer', text: q.r.fr } })),
  };
  return `${C.DOCTYPE(`Questions : ${t.titre.fr} — Anibal Amiot`, desc, url, '', require('./langues.js').GROUPES.some((g) => g.pages.some(([, , f]) => f === `travaux/${t.id}-questions.html`)))}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Questions sur « ${C.esc(t.titre.fr)} »</h1>
<!-- @langues:start — engendré depuis scripts/langues.js, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @langues:end -->
<p><strong>Auteur</strong> : ${C.esc(C.AUTEUR.nom)} (<a href="${C.ORCID_URL}">ORCID ${C.AUTEUR.orcid}</a>) · <strong>Travail</strong> : <a href="${C.urlTravail(t.id)}">${C.esc(t.titre.fr)}</a> (${C.esc(t.statut.fr)}) · <strong>Dépôt Zenodo (DOI)</strong> : ${doi ? C.lienDoi(doi) : 'aucun'} · ${t.questions.length} questions, une par énoncé. Chaque réponse porte son statut (prouvé dans l'article, reproduit par un script et la date, rappelé d'un autre travail, rapporté, ouvert). Ce qui manque est signalé « à compléter par l'auteur » sur la page du travail.</p>
${fr}
<hr>
<div lang="en">
<h2>English</h2>
<p>${t.questions.length} questions, one per statement; each answer carries its status. Author: ${C.esc(C.AUTEUR.nom)} (<a href="${C.ORCID_URL}">ORCID ${C.AUTEUR.orcid}</a>). Work: <a href="${C.urlTravail(t.id)}">${C.esc(t.titre.en)}</a>.</p>
${en}
</div>
<p><a href="${C.urlTravail(t.id)}">Page du travail</a> · <a href="${C.SITE}/travaux/questions.html">Toutes les questions</a> · <a href="${C.SITE}/travaux/mots-cles.html">Mots-clés</a> · <a href="${C.SITE}/travaux/">Travaux</a></p>
</div></div>
</main>
<!-- @main:end -->
${C.ld(ldObj)}
${C.FIN}`;
}

function motsListe(t, l) {
  const cats = {};
  for (const m of t.mots_cles) (cats[m.categorie] = cats[m.categorie] || []).push(m);
  return Object.entries(CATEGORIES).filter(([k]) => cats[k]).map(([k, nom]) => `<h3>${C.esc(nom[l])}</h3>
<ul class="rs-liste">
${cats[k].map((m) => {
    const lex = m.lexique ? lienLexique(m.lexique) : null;
    const terme = lex && l === 'fr' ? lex : C.esc(m.terme[l] || m.terme.en);
    const autre = l === 'fr' ? `<span lang="en">${C.esc(m.terme.en)}</span>${m.terme.es ? ` · <span lang="es">${C.esc(m.terme.es)}</span>` : ''}${m.terme.th ? ` · <span lang="th">${C.esc(m.terme.th)}</span> <span class="rs-corpus">(traduction à relire)</span>` : ''}` : `<span lang="fr">${C.esc(m.terme.fr)}</span>`;
    return `<li>${terme} — ${autre}${(m.synonymes || []).length ? ` <span class="rs-corpus">(${l === 'fr' ? 'aussi' : 'also'} : ${m.synonymes.map(C.esc).join(' ; ')})</span>` : ''}</li>`;
  }).join('\n')}
</ul>`).join('\n');
}

// bloc inséré dans la page du travail : mots-clés (FR puis EN) et lien vers les questions
function blocTravail(t) {
  if (!(t.mots_cles || []).length && !(t.questions || []).length) return { fr: '', en: '' };
  const lienQ = (t.questions || []).length ? `<p><a href="${urlQuestions(t)}">${t.questions.length} questions et réponses sur ce travail</a>, chacune avec son statut.</p>` : '';
  const lienQen = (t.questions || []).length ? `<p><a href="${urlQuestions(t)}#en-q-001">${t.questions.length} questions and answers on this work</a>, each with its status.</p>` : '';
  return {
    fr: `${(t.mots_cles || []).length ? `<h2>Mots-clés</h2>\n${motsListe(t, 'fr')}` : ''}\n${lienQ}`,
    en: `${(t.mots_cles || []).length ? `<h2>Keywords</h2>\n${motsListe(t, 'en')}` : ''}\n${lienQen}`,
  };
}
const motsFlat = (t) => (t.mots_cles || []).flatMap((m) => [m.terme.fr, m.terme.en, ...(m.terme.es ? [m.terme.es] : []), ...(m.synonymes || [])]);

function pageToutesQuestions() {
  const url = `${C.SITE}/travaux/questions.html`;
  const corps = avecQuestions().map((t) => `<h2><a href="${C.urlTravail(t.id)}">${C.esc(t.titre.fr)}</a> — ${t.questions.length} questions</h2>
<ul class="rs-liste">
${t.questions.map((q) => `<li><a href="${urlQuestions(t)}#${q.id}">${C.esc(q.q.fr)}</a> <span class="rs-corpus">(${C.esc(STATUT_TXT[q.statut.code].fr.split(' (')[0].split(',')[0])})</span> / <span lang="en">${C.esc(q.q.en)}</span></li>`).join('\n')}
</ul>`).join('\n');
  const total = avecQuestions().reduce((a, t) => a + t.questions.length, 0);
  return `${C.DOCTYPE('Toutes les questions des travaux — Anibal Amiot', `${total} questions sur les travaux de ${C.AUTEUR.nom}, groupées par travail, chacune avec la réponse, son statut et le script.`, url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Questions sur les travaux</h1>
<p>${total} questions, groupées par travail ; chaque question renvoie à sa réponse, à son statut et au script qui reproduit le nombre. ${C.esc(C.AUTEUR.nom)} (<a href="${C.ORCID_URL}">ORCID ${C.AUTEUR.orcid}</a>). Autres travaux : questions à venir, relues par l'auteur avant mise en ligne.</p>
${corps}
<p><a href="${C.SITE}/travaux/">Travaux</a> · <a href="${C.SITE}/travaux/mots-cles.html">Mots-clés</a></p>
</div></div>
</main>
<!-- @main:end -->
${C.ld({ '@context': 'https://schema.org', '@type': 'CollectionPage', url, name: 'Questions sur les travaux', author: C.auteurLd, isAccessibleForFree: true })}
${C.FIN}`;
}

function pageMotsCles() {
  const url = `${C.SITE}/travaux/mots-cles.html`;
  const idx = new Map();
  for (const t of avecMots()) for (const m of t.mots_cles) {
    const k = m.terme.fr.toLowerCase();
    if (!idx.has(k)) idx.set(k, { m, travaux: [] });
    idx.get(k).travaux.push(t);
  }
  const lignes = [...idx.values()].sort((a, b) => a.m.terme.fr.localeCompare(b.m.terme.fr, 'fr')).map(({ m, travaux }) => {
    const lex = m.lexique ? lienLexique(m.lexique) : null;
    return `<li id="${C.esc(m.terme.fr.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'terme')}"><strong>${lex || C.esc(m.terme.fr)}</strong> — <span lang="en">${C.esc(m.terme.en)}</span>${m.terme.es ? ` · <span lang="es">${C.esc(m.terme.es)}</span>` : ''}${(m.synonymes || []).length ? ` <span class="rs-corpus">(${m.synonymes.map(C.esc).join(' ; ')})</span>` : ''} : ${travaux.map((t) => `<a href="${C.urlTravail(t.id)}">${C.esc(t.id)}</a> (<a href="${urlQuestions(t)}">${(t.questions || []).length} questions</a>)`).join(', ')}</li>`;
  }).join('\n');
  return `${C.DOCTYPE('Mots-clés des travaux, avec synonymes — Anibal Amiot', `Index des mots-clés et de leurs synonymes (vocabulaire de ${C.AUTEUR.nom}, termes mathématiques usuels, corpus) vers les travaux et leurs questions.`, url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Mots-clés et synonymes</h1>
<p>Index inversé : un mot-clé, ses formes dans d'autres langues et ses synonymes, vers les travaux qui l'emploient. Les termes du vocabulaire de l'auteur renvoient à leur entrée du lexique. ${C.esc(C.AUTEUR.nom)} (<a href="${C.ORCID_URL}">ORCID ${C.AUTEUR.orcid}</a>).</p>
<ul class="rs-liste">
${lignes}
</ul>
<p><a href="${C.SITE}/travaux/">Travaux</a> · <a href="${C.SITE}/travaux/questions.html">Questions</a></p>
</div></div>
</main>
<!-- @main:end -->
${C.ld({ '@context': 'https://schema.org', '@type': 'DefinedTermSet', url, name: 'Mots-clés des travaux', author: C.auteurLd, isAccessibleForFree: true, hasDefinedTerm: [...idx.values()].map(({ m }) => ({ '@type': 'DefinedTerm', name: m.terme.fr, alternateName: [m.terme.en, ...(m.synonymes || [])] })) })}
${C.FIN}`;
}

// texte brut (llms-full.txt) : mots-clés avec synonymes, puis questions-réponses
function texteBrut(t) {
  const out = [];
  if ((t.mots_cles || []).length) out.push(`Mots-clés / Keywords : ${t.mots_cles.map((m) => `${m.terme.fr} (${m.terme.en}${(m.synonymes || []).length ? `; ${m.synonymes.join('; ')}` : ''})`).join(' | ')}`);
  if ((t.questions || []).length) out.push(`Questions (${t.questions.length}) — ${urlQuestions(t)}\n${t.questions.map((q) => `- ${q.id} Q : ${q.q.fr} / ${q.q.en}\n  R : ${q.r.fr} / ${q.r.en}\n  Statut : ${statutTexte(q)}`).join('\n')}`);
  return out.join('\n');
}

module.exports = { init, verifier, statutHtml, pageQuestions, pageToutesQuestions, pageMotsCles, blocTravail, texteBrut, urlQuestions, avecQuestions, avecMots, motsFlat };
