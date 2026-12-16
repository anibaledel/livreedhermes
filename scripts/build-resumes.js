#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande
//
// build-resumes.js — résumés des travaux et des scripts, lisibles par une IA sans accès à Zenodo (prompt 353).
//
// Sources, et rien d'autre :
//   data/resumes.json            un enregistrement par travail (résumé FR et EN, statut daté, DOI, nombres, termes, dépendances)
//   data/scripts.json            un enregistrement par script (rôle, commande exacte, sortie attendue, durée, SHA-256)
//   data/resultats-etablis.json  le statut de chaque nombre qui renvoie à un résultat établi
//   data/travaux.json + research/status.json (scripts/travaux-donnees.js)  le registre des DOI : le contrôle les compare
//   data/lexique.json            les définitions des termes (renvoi à lexique.html#ancre)
//   docs/zenodo/scripts-unified/LISEZMOI_statut.md  le tableau « compte du texte → script → sortie attendue → statut »
//
// Écrit : travaux/<id>.html (une page par travail), travaux/index.html, travaux/tableau-resultats-scripts.html,
//         code/<script>.html, code/index.html, code/raw/<script> (copie octet pour octet), la zone @resumes de llms.txt.
//         llms-full.txt reçoit sa section « Travaux et scripts » de scripts/build-llms-full.js, qui appelle texteLlms() d'ici.
//
// Usage : node scripts/build-resumes.js            écrit les pages
//         node scripts/build-resumes.js --verifie  échoue si une page diverge, si un nombre n'a pas de statut, si l'empreinte d'un
//                                                  script ne correspond pas à sa copie brute, si un DOI diffère de data/travaux.json,
//                                                  si une page nomme un outil d'IA, porte une adresse électronique ou exige JavaScript.
// Puis : node scripts/build-header.js (en-tête, pied, tuiles), comme partout.
'use strict';
const { etatLabel, legendeHtml } = require('./etats.js');
const CZ = require('./citation-zenodo.js');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const lire = (f) => fs.readFileSync(path.join(ROOT, f), 'utf8');
const json = (f) => JSON.parse(lire(f));
const RES = json('data/resumes.json');
const SCR = json('data/scripts.json');
const RE = json('data/resultats-etablis.json').resultats;
const LEX = json('data/lexique.json').hasDefinedTerm;
const registre = require('./travaux-donnees.js').charger();
const AUTEUR = RES.auteur;
const ORCID_URL = `https://orcid.org/${AUTEUR.orcid}`;
const DATE = SCR.date_releve;
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const resParId = new Map(RE.map((r) => [r.id, r]));
const scrParId = new Map(SCR.scripts.map((s) => [s.id, s]));
const travParId = new Map(RES.travaux.map((t) => [t.id, t]));
const lexParAncre = new Map(LEX.map((t) => [t['@id'].split('#')[1], t]));
const MOIS = { fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
  en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'] };
const dateTxt = (iso, l) => { if (!iso) return null; const [a, m, j] = iso.split('-').map(Number); return l === 'fr' ? `${j === 1 ? '1er' : j} ${MOIS.fr[m - 1]} ${a}` : `${j} ${MOIS.en[m - 1]} ${a}`; };

const ERREURS = [];
const echec = (m) => ERREURS.push(m);

// ---- statut d'un nombre ------------------------------------------------------------------------------------------
const STATUTS = ['reproduit', 'releve', 'auteur'];
const PHRASE_AUTEUR = { fr: "compte de l'auteur, non reproduit par un script du dépôt", en: "the author's count, not reproduced by a script of the repository" };
function nombre(w, n) {
  const o = { corpus: n.corpus, note: n.note || null };
  if (n.resultat) {
    const r = resParId.get(n.resultat);
    if (!r) { echec(`${w.id} : nombre « ${n.resultat} » absent de data/resultats-etablis.json`); return null; }
    const sc = r.script && r.script.chemin ? r.script : null;
    const nom = sc ? sc.chemin.split('/').pop() : null;
    o.texte = { fr: r.intitule, en: null }; // l'intitulé est de l'auteur, en français ; la page l'affiche tel quel dans la partie anglaise (lang="fr")
    o.id = r.id;
    o.script = sc ? { nom, adresse: sc.adresse || `${SITE}/${sc.chemin}` } : null;
    const ligne = (r.preuves || []).flatMap((p) => p.lignes || [])[0] || null;
    o.ligne = ligne ? ligne.trim() : null;
    if (r.statut === 'affirme') { o.code = 'auteur'; o.statut = PHRASE_AUTEUR; }
    else if (r.statut === 'verifie_journal_depose') {
      o.code = 'releve';
      o.statut = { fr: `ligne relevée dans un journal déposé sur Zenodo, imprimée par ${nom}`, en: `line found in a log deposited on Zenodo, printed by ${nom}` };
    } else if (r.statut === 'verifie_journal_local') {
      o.code = 'reproduit';
      o.statut = { fr: `reproduit par ${nom} (journal du dépôt)`, en: `reproduced by ${nom} (repository log)` };
    } else if (r.statut === 'verifie_ci') {
      o.code = 'reproduit';
      o.statut = { fr: `reproduit par ${nom}, relancé à chaque exécution de la CI`, en: `reproduced by ${nom}, rerun at every CI run` };
    } else { echec(`${w.id} : statut inconnu « ${r.statut} » pour ${n.resultat}`); return null; }
  } else if (n.script) {
    const s = scrParId.get(n.script);
    if (!s || !s.reproduit[n.reproduit]) { echec(`${w.id} : script « ${n.script} »/${n.reproduit} absent de data/scripts.json`); return null; }
    o.texte = { fr: s.reproduit[n.reproduit].fr, en: s.reproduit[n.reproduit].en };
    o.id = `${s.id}`;
    o.script = { nom: s.nom, id: s.id, adresse: `${SITE}/code/${s.id}.html` };
    o.code = 'reproduit';
    o.statut = { fr: `reproduit par ${s.nom} le ${dateTxt(n.date, 'fr')}`, en: `reproduced by ${s.nom} on ${dateTxt(n.date, 'en')}` };
    o.ligne = s.sortie_attendue[0];
  } else if (n.statut === 'auteur') {
    o.texte = n.texte; o.code = 'auteur'; o.statut = PHRASE_AUTEUR; o.script = null; o.ligne = null; o.id = null;
  } else { echec(`${w.id} : un nombre sans statut (${JSON.stringify(n).slice(0, 80)})`); return null; }
  if (!STATUTS.includes(o.code)) echec(`${w.id} : statut hors liste (${o.code})`);
  return o;
}

// ---- DOI : comparés au registre -----------------------------------------------------------------------------------
const reg = registre.depots || [];
const parConcept = new Map(reg.filter((d) => d.doi).map((d) => [d.doi, d]));
const SIGNALES = [];
function verifierDoi(t) {
  if (!t.doi_concept && !t.doi_version) return;
  const d = parConcept.get(t.doi_concept);
  if (!d) { SIGNALES.push(`${t.id} : DOI ${t.doi_concept || t.doi_version} absent de data/travaux.json (aucune comparaison possible)`); return; }
  const vd = d.versionDoi || d.version_doi;
  // `doi_derniere_version` : la page cite une version antérieure du concept (doi_version) ; c'est la dernière version qui est comparée au registre.
  if (t.doi_derniere_version) { if (t.doi_derniere_version !== vd) echec(`${t.id} : dernière version ${t.doi_derniere_version}, data/travaux.json dit ${vd}`); return; }
  if (vd && t.doi_version !== vd) echec(`${t.id} : DOI de version ${t.doi_version}, data/travaux.json dit ${vd}`);
}

// ---- licences, types ----------------------------------------------------------------------------------------------
const LICENCES = [['CC BY-NC 4.0', 'https://creativecommons.org/licenses/by-nc/4.0/'], ['CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'],
  ['AGPL-3.0-only', 'https://spdx.org/licenses/AGPL-3.0-only.html'], ['AGPL-3.0', 'https://www.gnu.org/licenses/agpl-3.0.html']];
const licenceUrls = (l) => { if (!l) return []; const u = []; let reste = l; for (const [k, v] of LICENCES) { if (reste.includes(k)) { u.push(v); reste = reste.replace(k, ''); } } return u; };
const TYPE_FR = { livre: 'Livre', article: 'Article', note: 'Note', 'jeu de données': 'Jeu de données', code: 'Code' };
const TYPE_EN = { livre: 'Book', article: 'Article', note: 'Note', 'jeu de données': 'Dataset', code: 'Code' };
const doiUrl = (d) => `https://doi.org/${d}`;
// prompt 465 (Search Console : 404) : une page de travail est « travaux/<id>.html » ou, quand elle vient de build-travaux-pages.js, « travaux/<id>/ » ;
// l'adresse est celle qui existe (« travaux/ansate-cross-code.html » n'a jamais existé et était liée depuis deux pages de code).
const urlTravail = (id) => (!fs.existsSync(path.join(ROOT, 'travaux', `${id}.html`)) && fs.existsSync(path.join(ROOT, 'travaux', id, 'index.html'))) ? `${SITE}/travaux/${id}/` : `${SITE}/travaux/${id}.html`;
const urlScript = (id) => `${SITE}/code/${id}.html`;

// Une copie brute peut porter un en-tête de PROVENANCE (champ `raw_provenance` de data/scripts.json, prompt 483, 15 déc. 2026) : deux lignes de commentaire Python ajoutées après la
// première ligne (le shebang, s'il y en a un), qui rendent la copie publique différente de l'archive (même octets, sinon : un fichier identique à deux adresses est un doublon pour
// les moteurs de recherche, et un fichier non HTML ne peut pas porter de canonique). L'ARCHIVE, elle, reste octet pour octet celle du dépôt Zenodo : son SHA-256 est celui de
// data/scripts.json. Seuls les scripts qui portent le champ sont touchés.
function avecProvenance(s, buf) {
  const texte = buf.toString('utf8'), fin = texte.indexOf('\n') + 1, premiere = texte.slice(0, fin);
  const entete = `# Copie publique du site. Fichier d'origine : ${s.source} (${s.raw_provenance}), ${s.octets} octets, sha256 ${s.sha256}.\n# Hors ces deux lignes de provenance, ce fichier est identique à l'original.\n`;
  return Buffer.from(premiere.startsWith('#!') ? premiere + entete + texte.slice(fin) : entete + texte, 'utf8');
}

// les balises citation_* (Google Scholar, Zotero) : celles de la fiche Zenodo de la version, rien d'autre
function metaCitation(t, url) {
  const f = CZ.fiche(t.doi_version);
  if (!f) return '';
  const m = (n, v) => `<meta name="${n}" content="${esc(v)}">`;
  return [m('citation_title', f.titre), m('citation_author', 'Amiot, Anibal Edelberto'), m('citation_publication_date', f.date.replace(/-/g, '/')),
    m('citation_doi', f.doi), m('citation_publisher', 'Zenodo'), ...(f.pdf ? [m('citation_pdf_url', f.pdf)] : []), m('citation_abstract_html_url', url)].join('');
}
// ---- pièces de page ----------------------------------------------------------------------------------------------

const ZONES = (zone) => `<!-- @${zone}:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->\n<!-- @${zone}:end -->`;
const ZONE_HREFLANG = '<!-- @hreflang:start — engendré depuis scripts/langues.js, ne pas éditer ici (voir scripts/build-header.js) -->\n<!-- @hreflang:end -->\n';
const DOCTYPE = (titre, desc, url, extra = '', zoneHreflang = false) => `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${esc(titre)}</title><meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${url}"><meta name="author" content="${esc(AUTEUR.nom)}">${extra}<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/assets/resumes.css">
<!-- @head-icons:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @head-icons:end -->
${zoneHreflang ? ZONE_HREFLANG : ''}</head>
<body>
<div class="wrap">
${ZONES('header')}`;
const FIN = `</div>
<!-- @navtiles:start — engendré depuis scripts/nav-tiles.js, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @navtiles:end -->
${ZONES('footer')}
<!-- @analytics:start — engendré depuis includes/analytics.json, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @analytics:end -->
</body>
</html>
`;
const ld = (o) => `<script type="application/ld+json">\n${JSON.stringify(o, null, 2)}\n</script>`;
const auteurLd = { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: AUTEUR.nom, identifier: ORCID_URL, url: ORCID_URL, sameAs: [ORCID_URL, `${SITE}/a-propos.html#anibal-amiot`] };

function termesHtml(t, l) {
  const items = (t.termes || []).map((a) => {
    const x = lexParAncre.get(a);
    if (!x) { echec(`${t.id} : terme « ${a} » absent du lexique`); return ''; }
    return `<li><a href="${SITE}/lexique.html#${a}">${esc(x.name)}</a> : ${esc(x.description)} <span class="rs-statut">(${esc(x.termCode)}, ${dateTxt(x.dateCreated, 'fr')} ; lexique, entrée en français)</span></li>`;
  }).join('\n');
  return items ? `<ul class="rs-liste">\n${items}\n</ul>` : '';
}
// la section anglaise : les termes de l'auteur renvoient aux entrées du lexique, qui sont en français (aucune traduction n'est inventée)
function termesHtmlEn(t) {
  const items = (t.termes || []).map((a) => {
    const x = lexParAncre.get(a);
    if (!x) return '';
    return `<li><a href="${SITE}/lexique.html#${a}" hreflang="fr"><span lang="fr">${esc(x.name)}</span></a> <span class="rs-statut">(lexicon entry in French; defined by the author, ${dateTxt(x.dateCreated, 'en')})</span></li>`;
  }).filter(Boolean).join('\n');
  return items ? `<h2>Author's terms</h2>\n<ul class="rs-liste">\n${items}\n</ul>\n` : '';
}
const lienDoi = (d) => (d ? `<a href="${doiUrl(d)}">${d}</a>` : null);

function nombresHtml(t, l, resolus) {
  if (!resolus.length) return l === 'fr' ? '<p>Aucun nombre n\'est donné ici.</p>' : '<p>No number is given here.</p>';
  return `<ul class="rs-nb">\n${resolus.map((n) => {
    const txt = n.texte[l] || n.texte.fr;
    const langAttr = n.texte[l] ? '' : ' lang="fr"';
    const sc = n.script ? (n.script.id ? ` <a href="${n.script.adresse}">${esc(n.script.nom)}</a>` : ` <a href="${n.script.adresse}">${esc(n.script.nom)}</a>`) : '';
    return `<li><strong${langAttr}>${esc(txt)}</strong> <span class="rs-corpus">[${l === 'fr' ? 'corpus' : 'corpus'} : ${esc(n.corpus[l])}]</span><br><span class="rs-statut">${l === 'fr' ? 'Statut' : 'Status'} : ${esc(n.statut[l])}.${n.ligne && n.code !== 'auteur' ? ` ${l === 'fr' ? 'Ligne imprimée' : 'Printed line'} : <code>${esc(n.ligne)}</code>.` : ''}${n.script && n.script.adresse ? ` ${l === 'fr' ? 'Script' : 'Script'} :${sc}.` : ''}${n.note ? ` ${esc(n.note[l])}` : ''}</span></li>`;
  }).join('\n')}\n</ul>`;
}

// bloc « en quatre lignes » (prompt 384, point 2) : chaque ligne reprend les chiffres de la page et renvoie à sa question et à son statut
function enTeteHtml(t, l) {
  if (!t.en_tete) return '';
  const qs = new Map((t.questions || []).map((q) => [q.id, q]));
  const lignes = t.en_tete.lignes.map((x) => {
    const liens = x.questions.map((id) => {
      const q = qs.get(id);
      if (!q) { echec(`${t.id} : en_tete renvoie à la question inconnue ${id}`); return ''; }
      const ancre = l === 'fr' ? id : `en-${id}`;
      return `<a href="${Q.urlQuestions(t)}#${ancre}">${esc(q.q[l])}</a> (${l === 'fr' ? 'statut' : 'status'} : ${Q.statutHtml(q, l)})`;
    }).join(' ; ');
    return `<li>${esc(x[l])} — ${liens}</li>`;
  }).join('\n');
  return `<div class="rs-entete" id="${l === 'fr' ? 'en-tete' : 'en-tete-en'}">\n<h2>${esc(t.en_tete.titre[l])}</h2>\n<ol class="rs-liste">\n${lignes}\n</ol>\n<p>${esc(t.en_tete.avertissement[l])}</p>\n</div>\n`;
}

// le suivi éditorial en trois champs séparés (vocabulaire du 13 décembre 2026) : version déposée, version soumise, statut éditorial
function suiviHtml(t, l) {
  if (!t.suivi) return '';
  const L = { fr: ['Version déposée', 'Version soumise', 'Statut éditorial'], en: ['Deposited version', 'Submitted version', 'Editorial status'] }[l];
  return `<dl class="rs-suivi">\n<dt>${L[0]}</dt><dd>${esc(t.suivi.depose[l])}</dd>\n<dt>${L[1]}</dt><dd>${esc(t.suivi.soumis[l])}</dd>\n<dt>${L[2]}</dt><dd>${esc(t.suivi.editorial[l])}</dd>\n</dl>\n`;
}
function pageTravail(t, resolus) {
  const url = urlTravail(t.id);
  const statut = t.statut;
  const doi = t.doi_version || t.doi_concept;
  const desc = `${t.titre.fr} — ${AUTEUR.nom} (ORCID ${AUTEUR.orcid}) — ${statut.fr}${doi ? ` — DOI ${doi}` : ' — pas de DOI'}.`;
  const dependances = t.depend_de.map((id) => { const d = travParId.get(id); return d ? `<li><a href="${urlTravail(id)}">${esc(d.titre.fr)}</a> / <span lang="en">${esc(d.titre.en)}</span></li>` : ''; }).join('\n');
  const scr = t.scripts.map((id) => { const s = scrParId.get(id); return s ? `<li><a href="${urlScript(id)}">${esc(s.nom)}</a> : ${esc(s.role.fr)} <span lang="en">/ ${esc(s.role.en)}</span></li>` : ''; }).join('\n');
  const doiLigne = [t.doi_version ? `version : ${lienDoi(t.doi_version)}` : null, t.doi_concept ? `toutes versions : ${lienDoi(t.doi_concept)}` : null, t.doi_derniere_version ? `dernière version : ${lienDoi(t.doi_derniere_version)}` : null].filter(Boolean).join(' · ') || 'aucun (voir « À compléter »)';
  const doiLigneEn = [t.doi_version ? `version: ${lienDoi(t.doi_version)}` : null, t.doi_concept ? `all versions: ${lienDoi(t.doi_concept)}` : null, t.doi_derniere_version ? `latest version: ${lienDoi(t.doi_derniere_version)}` : null].filter(Boolean).join(' · ') || 'none (see “To be completed”)';
  const ac = t.a_completer.length ? `<ul class="rs-liste">\n${t.a_completer.map((x) => `<li>${esc(x)}</li>`).join('\n')}\n</ul>` : '';
  const ldObj = {
    '@context': 'https://schema.org', '@type': t.schema, '@id': url, url, name: t.titre.fr, alternateName: t.titre.en, inLanguage: ['fr', 'en'],
    author: auteurLd, creator: auteurLd, description: t.resume.en, abstract: t.resume.fr,
    ...(doi ? { identifier: doiUrl(doi), sameAs: [doiUrl(doi), `https://zenodo.org/records/${doi.split('zenodo.')[1]}`, ...(t.doi_concept && t.doi_concept !== doi ? [doiUrl(t.doi_concept)] : []), ...(t.doi_derniere_version ? [doiUrl(t.doi_derniere_version)] : [])] } : {}),
    ...(licenceUrls(t.licence).length ? { license: licenceUrls(t.licence)[0], ...(t.licence ? { copyrightNotice: t.licence } : {}) } : {}),
    ...(t.dates.version ? { dateModified: t.dates.version } : {}), ...(t.dates.premiere ? { datePublished: t.dates.premiere } : {}),
    ...(Q.motsFlat(t).length ? { keywords: Q.motsFlat(t) } : {}),
    ...(t.schema === 'SoftwareSourceCode' ? { programmingLanguage: 'Python' } : {}),
    ...(t.depend_de.length ? { isBasedOn: t.depend_de.map(urlTravail) } : {}),
    ...(t.scripts.length ? { hasPart: t.scripts.map(urlScript) } : {}),
  };
  return `${DOCTYPE(`${t.titre.fr} — résumé, DOI, nombres — Anibal Amiot`, desc, url, metaCitation(t, url))}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>${esc(t.titre.fr)}</h1>
<p><strong>Auteur</strong> : ${esc(AUTEUR.nom)} (<a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>) · <strong>Statut</strong> : ${esc(statut.fr)} (relevé le ${dateTxt(DATE, 'fr')}) · <strong>Dépôt Zenodo (DOI)</strong> : ${doiLigne} · <strong>Nature du document</strong> : ${TYPE_FR[t.type]} · <strong>Licence</strong> : ${t.licence ? esc(t.licence) : 'à compléter par l\'auteur'} · <strong>Version et date de dépôt (Zenodo)</strong> : ${CZ.ligneVersionDate(t.doi_version, 'fr')} · <a href="#citer">citer ce travail</a></p>
${suiviHtml(t, 'fr')}${enTeteHtml(t, 'fr')}<p class="rs-texte" lang="fr">${esc(t.resume.fr)}</p>
<h2>Nombres clés, chacun avec son corpus et son statut</h2>
${nombresHtml(t, 'fr', resolus)}
${CZ.blocCiter(t.doi_version, 'fr', optsCiter(t, 'fr'))}${CZ.blocAnterieures(t.doi_concept, t.doi_version, 'fr')}<p lang="en"><em>${esc(t.titre.en)}</em></p>
${Q.blocTravail(t).fr}
<h2>Termes de l'auteur</h2>
${termesHtml(t, 'fr')}
${dependances ? `<h2>Dépendances : travaux cités ou prolongés</h2>\n<ul class="rs-liste">\n${dependances}\n</ul>` : ''}
${scr ? `<h2>Scripts liés</h2>\n<ul class="rs-liste">\n${scr}\n</ul>` : ''}
${ac ? `<h2>À compléter par l'auteur</h2>\n${ac}` : ''}
<hr>
<div lang="en">
<h2>English</h2>
<p><strong>Author</strong>: ${esc(AUTEUR.nom)} (<a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>) · <strong>Status</strong>: ${esc(statut.en)} (as of ${dateTxt(DATE, 'en')}) · <strong>Nature of the document</strong>: ${TYPE_EN[t.type]} · <strong>Zenodo deposit (DOI)</strong>: ${doiLigneEn} · <strong>Licence</strong>: ${t.licence ? esc(t.licence) : 'to be completed by the author'} · <strong>Version and deposit date (Zenodo)</strong>: ${CZ.ligneVersionDate(t.doi_version, 'en')} · <a href="#citer-en">cite this work</a></p>
${suiviHtml(t, 'en')}${enTeteHtml(t, 'en')}<h2>Summary</h2>
<p class="rs-texte">${esc(t.resume.en)}</p>
<h2>Key numbers, each with its corpus and status</h2>
${nombresHtml(t, 'en', resolus)}
${CZ.blocCiter(t.doi_version, 'en', optsCiter(t, 'en'))}${CZ.blocAnterieures(t.doi_concept, t.doi_version, 'en')}${Q.blocTravail(t).en}
${termesHtmlEn(t)}
</div>
<p>Licence du texte de cette page : CC BY-NC 4.0. Source des données : <a href="${SITE}/data/resumes.json">data/resumes.json</a>. <a href="${SITE}/travaux/tableau-resultats-scripts.html">Tableau compte → script → sortie attendue</a> · <a href="${SITE}/llms-full.txt">llms-full.txt</a></p>
</div></div>
</main>
<!-- @main:end -->
${ld(ldObj)}
${FIN}`;
}


// ---- les pages de référence (reference/<slug>.html) : engendrées depuis les enregistrements, rien d'inventé ---------------
const PREF = json('data/pages-reference.json');
const STATUT_Q = { script: ['vérifié par script', 'checked by script'], article: ['énoncé ou démontré dans le texte', 'stated or proved in the text'], rapporte: ['rapporté du dépôt, non recalculé', 'reported from the record, not recomputed'], ouvert: ['ouvert, non démontré', 'open, not proved'] };
const NOMBRE_STATUT = { auteur: "compte de l'auteur, non reproduit par un script du dépôt" };
// licence et note de citation propres à un travail (data/resumes.json : licence_citation, note_citation), quand la fiche Zenodo est en défaut
const optsCiter = (t, l) => { const o = {}; if (t.licence_citation) o.licence = t.licence_citation; if (t.note_citation) o.note = t.note_citation; return o; };
function pageReference(def) {
  const url = `${SITE}/reference/${def.slug}.html`;
  const t = travParId.get(def.principal);
  if (!t) { echec(`reference/${def.slug} : travail « ${def.principal} » absent de data/resumes.json`); return ''; }
  const manus = json('research/status.json').manuscripts;
  const ms = def.manuscrits.map((id) => manus.find((m) => m.id === id)).filter(Boolean);
  const suiviMs = ms.length ? `<h2>Suivi éditorial des manuscrits</h2>\n<ul class="rs-liste">\n${ms.map((m) => `<li><strong lang="en">${esc(m.title)}</strong><dl class="rs-suivi">\n<dt>Version déposée</dt><dd>${esc(m.public.fr)}</dd>\n<dt>Version soumise</dt><dd>${esc(m.soumise.fr)}</dd>\n<dt>Version de travail</dt><dd>${esc(m.travail.fr)}</dd>\n</dl></li>`).join('\n')}\n</ul>\n` : '';
  const qs = t.questions || [];
  const etiq = PREF.etiquettes || {};
  const lab = (q) => { const tags = (def.statuts || {})[q.id]; if (!tags) { echec(`reference/${def.slug} : pas de statut exact pour ${q.id}`); return (STATUT_Q[q.statut.code] || [q.statut.brut])[0]; } return tags.map((k) => (etiq[k] || { fr: k }).fr).join(' ; '); };
  const etabli = qs.filter((q) => q.statut.code !== 'ouvert' && !q.r.fr.startsWith('Révision 223')).map((q) => `<li><strong>${esc(q.q.fr)}</strong> ${esc(q.r.fr)} <span class="rs-statut">[${esc(lab(q))}]</span></li>`);
  const nomb = (t.nombres || []).map((n0) => nombre(t, n0)).filter(Boolean).map((n) => { const x = n.texte ? n.texte.fr : (n.script ? `${(scrParId.get(n.script) || { nom: n.script }).nom} (reproduit le ${n.date})` : n.resultat); const st = n.statut && n.statut.fr ? n.statut.fr : (n.script ? 'vérifié par script' : ''); return `<li>${esc(x)} <span class="rs-corpus">[${esc(n.corpus.fr)}]</span>${st ? ` <span class="rs-statut">[${esc(st)}]</span>` : ''}</li>`; });
  const ouverts = qs.filter((q) => q.statut.code === 'ouvert').map((q) => `<li><strong>${esc(q.q.fr)}</strong> ${esc(q.r.fr)} <span class="rs-statut">[${esc(lab(q))}]</span></li>`).concat((t.a_completer || []).map((x) => `<li>${esc(x)}</li>`));
  const termes = def.termes.map((a) => { const x = lexParAncre.get(a); if (!x) { echec(`reference/${def.slug} : terme « ${a} » absent du lexique`); return ''; } const o = (def.definitions_termes || {})[a]; return `<li><a href="${SITE}/lexique.html#${a}">${esc(x.name)}</a> : ${esc(o ? o.fr : x.description)}${o ? ' <span class="rs-statut">[définition reformulée pour cette page ; entrée du lexique inchangée]</span>' : ''}</li>`; }).join('\n');
  const aussi = def.voir_aussi.map((id) => { const d = travParId.get(id); return d ? `<li><a href="${urlTravail(id)}">${esc(d.titre.fr)}</a></li>` : ''; }).join('\n');
  const desc = `${def.titre.fr} : définition, ce qui est établi avec son statut, ce qui reste ouvert, dépôts Zenodo et façon de citer — ${AUTEUR.nom}.`;
  const ldObj = { '@context': 'https://schema.org', '@type': 'WebPage', '@id': url, url, name: def.titre.fr, alternateName: def.titre.en, inLanguage: ['fr', 'en'], author: auteurLd, about: { '@id': urlTravail(t.id) }, description: desc };
  return `${DOCTYPE(`${def.titre.fr} — Anibal Amiot`, desc, url, metaCitation(t, url))}
<body>
<div class="wrap">
${ZONES('header')}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>${esc(def.titre.fr)}</h1>
<p lang="en"><em>${esc(def.titre.en)}</em></p>
<p class="rs-meta">Page de référence, engendrée depuis <a href="${SITE}/data/resumes.json">data/resumes.json</a> et <a href="${SITE}/research/status.json">research/status.json</a> ; état au ${dateTxt(PREF.date_etat, 'fr')}. Les statuts suivent le vocabulaire du site : déposé publiquement, soumis, accepté, publié en revue ; la nature du document est un champ distinct.</p>
<h2>En bref</h2>
<p class="rs-texte">${esc(def.definition.fr)}</p>
<p class="rs-texte">${esc(def.portee.fr)}</p>
<p class="rs-texte">${esc(t.resume.fr)}</p>
${suiviHtml(t, 'fr')}
<h2>Ce qui est établi, avec son statut</h2>
<ul class="rs-liste">
${etabli.join('\n') || nomb.join('\n')}
</ul>
${etabli.length && nomb.length ? `<h2>Nombres clés</h2>\n<ul class="rs-liste">\n${nomb.join('\n')}\n</ul>` : ''}
<h2>Ce qui reste ouvert ou à compléter</h2>
<ul class="rs-liste">
${ouverts.join('\n') || '<li>Rien de listé comme ouvert dans les enregistrements.</li>'}
</ul>
${suiviMs}${CZ.blocCiter(t.doi_version, 'fr', optsCiter(t, 'fr'))}${CZ.blocAnterieures(t.doi_concept, t.doi_version, 'fr', { sansLicence: true })}
<h2>Termes du lexique</h2>
<ul class="rs-liste">
${termes}
</ul>
<h2>Où lire</h2>
<ul class="rs-liste">
<li><a href="${urlTravail(t.id)}">Page de résumé : ${esc(t.titre.fr)}</a></li>
${qs.length ? `<li><a href="${SITE}/travaux/${t.id}-questions.html">Questions et réponses</a></li>` : ''}
${aussi}
</ul>
<p>Licence du texte de cette page : CC BY-NC 4.0. <span lang="en">English: ${esc(def.definition.en)} ${esc(def.portee.en)}</span></p>
</div></div>
</main>
<!-- @main:end -->
${ld(ldObj)}
${FIN}`;
}

function pageScript(s) {
  const url = urlScript(s.id);
  const lignes = s.sortie_attendue.join('\n');
  const duree = s.duree.valeur_s == null ? 'non relevée' : `${String(s.duree.valeur_s).replace('.', ',')} s`;
  const dureeEn = s.duree.valeur_s == null ? 'not recorded' : `${s.duree.valeur_s} s`;
  const travaux = s.travaux.map((id) => { const t = travParId.get(id); return t ? `<li><a href="${urlTravail(id)}">${esc(t.titre.fr)}</a></li>` : ''; }).join('\n');
  const rep = s.reproduit.map((r) => `<li>${esc(r.fr)} <span class="rs-corpus">[corpus : ${esc(r.corpus)}]</span></li>`).join('\n');
  const repEn = s.reproduit.map((r) => `<li>${esc(r.en)}</li>`).join('\n');
  const notes = s.notes && s.notes.fr ? `<p>${esc(s.notes.fr)}</p>` : '';
  const notesEn = s.notes && s.notes.en ? `<p>${esc(s.notes.en)}</p>` : '';
  const desc = `${s.nom} : ${s.role.fr} Commande : ${s.commande}. SHA-256 ${s.sha256}.`;
  const ldObj = {
    '@context': 'https://schema.org', '@type': 'SoftwareSourceCode', '@id': url, url, name: s.nom, description: s.role.en, abstract: s.role.fr,
    programmingLanguage: s.nom.endsWith('.js') || s.nom.endsWith('.mjs') ? 'JavaScript' : 'Python', license: licenceUrls(s.licence)[0] || 'https://spdx.org/licenses/AGPL-3.0-only.html',
    author: auteurLd, creator: auteurLd, codeRepository: `${SITE}/${s.raw}`, dateModified: DATE, inLanguage: ['fr', 'en'],
    identifier: { '@type': 'PropertyValue', propertyID: 'SHA-256', value: s.sha256 }, isPartOf: s.travaux.map(urlTravail),
  };
  return `${DOCTYPE(`${s.nom} — script, commande, sortie — Anibal Amiot`, desc, url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>${esc(s.nom)}</h1>
<p><strong>Auteur</strong> : ${esc(AUTEUR.nom)} (<a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>) · <strong>Statut</strong> : ${esc(s.statut.fr)} · <strong>Durée</strong> : ${duree} (${esc(s.duree.machine.fr)} ; dépend de la machine) · <strong>Licence</strong> : ${esc(s.licence)}</p>
<p lang="fr"><strong>Rôle</strong> : ${esc(s.role.fr)}</p>
<p><strong>Commande exacte</strong> (depuis le dossier <code>${esc(s.repertoire)}</code>) : <code>${esc(s.commande)}</code> · <strong>SHA-256</strong> : <code>${s.sha256}</code> (${s.octets} octets) · <strong>Texte brut</strong> : <a href="${SITE}/${s.raw}">${SITE}/${s.raw}</a>${s.raw_provenance ? ` (avec deux lignes de provenance après la première ligne ; le fichier d'origine, dont l'empreinte est donnée ici, est l'<a href="${SITE}/${s.source}">archive</a>)` : ''}</p>
<h2>Sortie attendue</h2>
<pre class="sortie rs-sortie">${esc(lignes)}</pre>
<h2>Comptes du texte qu'il reproduit</h2>
<ul class="rs-liste">\n${rep}\n</ul>
<h2>Entrées et dépendances</h2>
<p>${esc(s.entrees.fr)} Dépendances : ${esc(s.dependances.join(', '))}.</p>
${notes}
<h2>Travaux concernés</h2>
<ul class="rs-liste">\n${travaux}\n</ul>
<hr>
<div lang="en">
<h2>English</h2>
<p><strong>Role.</strong> ${esc(s.role.en)}</p>
<p><strong>Exact command.</strong> <code>${esc(s.commande)}</code> (from the folder <code>${esc(s.repertoire)}</code>). <strong>Duration.</strong> ${dureeEn} (${esc(s.duree.machine.en)}; machine-dependent). <strong>Status.</strong> ${esc(s.statut.en)}.</p>
<p><strong>Inputs.</strong> ${esc(s.entrees.en)}</p>
<p><strong>Counts reproduced.</strong></p>
<ul class="rs-liste">\n${repEn}\n</ul>
${notesEn}
</div>
<p><a href="${SITE}/travaux/tableau-resultats-scripts.html">Tableau compte → script → sortie attendue</a> · <a href="${SITE}/llms-full.txt">llms-full.txt</a></p>
</div></div>
</main>
<!-- @main:end -->
${ld(ldObj)}
${FIN}`;
}

function pageIndexTravaux(resolusParTravail) {
  const url = `${SITE}/travaux/`;
  const liste = RES.travaux.map((t) => {
    const doi = t.doi_version || t.doi_concept;
    return `<li><a href="${urlTravail(t.id)}">${esc(t.titre.fr)}</a> — ${TYPE_FR[t.type]} — ${esc(t.statut.fr)}${t.etat ? ` — état : ${esc(etatLabel(t.etat, 'fr'))}` : ''} — ${doi ? lienDoi(doi) : 'pas de DOI'} — ${resolusParTravail.get(t.id).length} nombre(s)${(t.questions || []).length ? ` — <a href="${SITE}/travaux/${t.id}-questions.html">${t.questions.length} questions</a>` : ''}${(t.mots_cles || []).length ? ` — mots-clés : ${t.mots_cles.slice(0, 6).map((m) => esc(m.terme.fr)).join(', ')}…` : ''}${t.a_completer.length ? ` — ${t.a_completer.length} à compléter` : ''}</li>`;
  }).join('\n');
  const ldObj = { '@context': 'https://schema.org', '@type': 'ItemList', name: 'Travaux d\'Anibal Edelberto Amiot', url, author: auteurLd,
    itemListElement: RES.travaux.map((t, i) => ({ '@type': 'ListItem', position: i + 1, url: urlTravail(t.id), name: t.titre.fr })) };
  return `${DOCTYPE('Travaux : résumés, résultats chiffrés et scripts — Anibal Amiot', `${RES.travaux.length} travaux de ${AUTEUR.nom} : résumé, statut daté, DOI, résultats chiffrés et script qui les reproduit, lisibles sans JavaScript.`, url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Travaux : résumés et résultats chiffrés</h1>
<p>${esc(AUTEUR.nom)} (<a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>) : ${RES.travaux.length} travaux, chacun avec son résumé, son statut daté, son DOI, ses nombres (corpus et statut) et ses scripts. Page statique, sans JavaScript. <span lang="en">${RES.travaux.length} works, each with a summary, a dated status, DOI, numbers (corpus and status) and scripts.</span></p>
${legendeHtml('fr', '')}<ul class="rs-liste">\n${liste}\n</ul>
<p><a href="${SITE}/travaux/tableau-resultats-scripts.html">Tableau compte → script → sortie attendue → statut</a> · <a href="${SITE}/code/">Scripts</a> · <a href="${SITE}/travaux.html">Registre des dépôts Zenodo</a> · <a href="${SITE}/llms-full.txt">llms-full.txt</a></p>
</div></div>
</main>
<!-- @main:end -->
${ld(ldObj)}
${FIN}`;
}

function pageIndexCode() {
  const url = `${SITE}/code/`;
  const lignes = SCR.scripts.map((s) => s.renomme_en ? `<li><a href="${urlScript(s.id)}">${esc(s.nom)}</a> — ancien nom (version 1.0) de <a href="${urlScript(s.renomme_en)}">${esc(scrParId.get(s.renomme_en).nom)}</a> ; <a href="${SITE}/${s.raw}">texte brut</a></li>` : `<li><a href="${urlScript(s.id)}">${esc(s.nom)}</a> — ${esc(s.role.fr)} <code>${esc(s.commande)}</code> — <a href="${SITE}/${s.raw}">texte brut</a></li>`).join('\n');
  const ldObj = { '@context': 'https://schema.org', '@type': 'ItemList', name: 'Scripts d\'Anibal Edelberto Amiot', url, author: auteurLd,
    itemListElement: SCR.scripts.map((s, i) => ({ '@type': 'ListItem', position: i + 1, url: urlScript(s.id), name: s.nom })) };
  return `${DOCTYPE('Scripts : commande, sortie attendue, SHA-256 — Anibal Amiot', `${SCR.scripts.length} scripts de ${AUTEUR.nom} : rôle, commande exacte, sortie attendue, durée, SHA-256 et texte brut.`, url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Scripts : commande exacte, sortie attendue, empreinte</h1>
<p>${SCR.scripts.length} scripts, relevés le ${dateTxt(DATE, 'fr')}. Chaque page donne le rôle, la commande exacte, la sortie attendue, la durée (dépend de la machine), le SHA-256 et un lien vers le texte brut (AGPL-3.0-only). Code de l'auteur ${esc(AUTEUR.nom)}, <a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>. <span lang="en">${SCR.scripts.length} scripts: role, exact command, expected output, duration, SHA-256 and raw text.</span></p>
<ul class="rs-liste">\n${lignes}\n</ul>
<p><a href="${SITE}/travaux/">Travaux</a> · <a href="${SITE}/travaux/tableau-resultats-scripts.html">Tableau compte → script → sortie attendue → statut</a></p>
</div></div>
</main>
<!-- @main:end -->
${ld(ldObj)}
${FIN}`;
}

// ---- le tableau : LISEZMOI_statut.md rendu tel quel ---------------------------------------------------------------
const STATUT_MD = 'docs/zenodo/scripts-unified-v1.1-depot/fichiers/LISEZMOI_statut.md';
const inline = (s) => esc(s).replace(/`([^`]+)`/g, '<code>$1</code>').replace(/(https?:\/\/[^\s<·)]+)/g, '<a href="$1">$1</a>');
function mdVersHtml(md) {
  const out = []; const lignes = md.split('\n'); let i = 0;
  while (i < lignes.length) {
    const l = lignes[i];
    if (/^# /.test(l)) { i++; continue; }
    if (/^## /.test(l)) { out.push(`<h2>${inline(l.slice(3))}</h2>`); i++; continue; }
    if (/^\|/.test(l)) {
      const rows = []; while (i < lignes.length && /^\|/.test(lignes[i])) { rows.push(lignes[i]); i++; }
      const cells = (r) => r.replace(/^\||\|$/g, '').split('|').map((c) => c.trim());
      const [head, , ...body] = rows;
      out.push(`<table class="rs-table">\n<thead><tr>${cells(head).map((c) => `<th>${inline(c)}</th>`).join('')}</tr></thead>\n<tbody>\n${body.map((r) => `<tr>${cells(r).map((c) => `<td>${inline(c)}</td>`).join('')}</tr>`).join('\n')}\n</tbody>\n</table>`);
      continue;
    }
    if (l.trim() === '') { i++; continue; }
    const par = []; while (i < lignes.length && lignes[i].trim() !== '' && !/^(#|\|)/.test(lignes[i])) { par.push(lignes[i]); i++; }
    out.push(`<p>${inline(par.join(' '))}</p>`);
  }
  return out.join('\n');
}
function pageTableau() {
  const url = `${SITE}/travaux/tableau-resultats-scripts.html`;
  const md = lire(STATUT_MD);
  return `${DOCTYPE('Tableau : compte du texte, script, sortie attendue, statut — Anibal Amiot', 'Pour chaque compte des articles Unified Patterns v0.16 et v2.19 : le script qui le reproduit, la sortie attendue et le statut (reproduit ou compte de l\'auteur).', url)}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>Tableau : compte du texte → script → sortie attendue → statut</h1>
<p>Identique au tableau de <code>${STATUT_MD.split('/').pop()}</code> du dépôt de scripts v1.1 (DOI <a href="${doiUrl('10.5281/zenodo.24808801')}">10.5281/zenodo.24808801</a> ; v1.0 : <a href="${doiUrl('10.5281/zenodo.24789029')}">10.5281/zenodo.24789029</a>). Les chemins de scripts sont ceux de l'archive ; les pages des scripts sont sous <a href="${SITE}/code/">/code/</a>. Auteur : ${esc(AUTEUR.nom)}, <a href="${ORCID_URL}">ORCID ${AUTEUR.orcid}</a>. Chaque nombre porte son corpus : 512 grilles du jeu unifié, 256 sources d'ordre 6, 16 représentants ; 576 et 6 400 grilles (quatre miroirs) et 6 976 grilles (Chladni) sont d'autres corpus.</p>
${mdVersHtml(md)}
<p><a href="${SITE}/travaux/">Travaux</a> · <a href="${SITE}/code/">Scripts</a></p>
</div></div>
</main>
<!-- @main:end -->
${ld({ '@context': 'https://schema.org', '@type': 'WebPage', url, name: 'Tableau compte → script → sortie attendue → statut', author: auteurLd, isPartOf: urlTravail('scripts-unified') })}
${FIN}`;
}

// ---- texte brut pour llms.txt et llms-full.txt --------------------------------------------------------------------
function resolusTous() { const m = new Map(); for (const t of RES.travaux) m.set(t.id, t.nombres.map((n) => nombre(t, n)).filter(Boolean)); return m; }
function texteLlms() {
  const R = resolusTous();
  const parts = [`## Travaux et scripts (résumés, résultats chiffrés, scripts) / Works and scripts\n\nChaque travail : résumé, statut daté, DOI, nombres avec corpus et statut, dépendances, scripts. Chaque script : rôle, commande exacte, sortie attendue, SHA-256, texte brut. Pages statiques sans JavaScript : ${SITE}/travaux/ et ${SITE}/code/. Statuts d'un nombre : « reproduit par un script » (ou relevé dans un journal déposé) ; « compte de l'auteur, non reproduit par un script du dépôt ». Relevé le ${DATE}.`];
  for (const t of RES.travaux) {
    const doi = [t.doi_version && `DOI version ${t.doi_version}`, t.doi_concept && `DOI concept ${t.doi_concept}`].filter(Boolean).join(', ') || 'pas de DOI';
    parts.push(`### ${t.titre.fr} / ${t.titre.en}\n${AUTEUR.nom} (ORCID ${AUTEUR.orcid}) — ${TYPE_FR[t.type]} — ${t.statut.fr} / ${t.statut.en} — ${doi}${t.licence ? ` — ${t.licence}` : ''}\n${urlTravail(t.id)}\n\n${t.resume.fr}\n\n${t.resume.en}\n\nNombres :\n${R.get(t.id).map((n) => `- ${n.texte.fr}${n.texte.en && n.texte.en !== n.texte.fr ? ` / ${n.texte.en}` : ''} [corpus : ${n.corpus.fr}] — ${n.statut.fr}`).join('\n') || '- (aucun)'}${t.depend_de.length ? `\n\nDépendances : ${t.depend_de.map(urlTravail).join(' ; ')}` : ''}${t.scripts.length ? `\nScripts : ${t.scripts.map(urlScript).join(' ; ')}` : ''}${t.a_completer.length ? `\n\nÀ compléter par l'auteur :\n${t.a_completer.map((x) => `- ${x}`).join('\n')}` : ''}${Q.texteBrut(t) ? `\n\n${Q.texteBrut(t)}` : ''}`);
  }
  parts.push(`### Scripts\n${SCR.scripts.map((s) => `- ${s.nom} — ${s.role.fr} Commande : ${s.commande} (dossier ${s.repertoire}). SHA-256 ${s.sha256}. ${urlScript(s.id)} ; texte brut ${SITE}/${s.raw}`).join('\n')}`);
  parts.push(`### Tableau compte du texte → script → sortie attendue → statut\n${SITE}/travaux/tableau-resultats-scripts.html\n\n${lire(STATUT_MD).replace(/^# .*\n+/, '')}`);
  return parts.join('\n\n');
}
function zoneLlms() {
  return `<!-- @resumes:start — engendré depuis data/resumes.json et data/scripts.json (scripts/build-resumes.js) -->
## Travaux et scripts

- [Travaux : résumés et résultats chiffrés](${SITE}/travaux/) — ${RES.travaux.length} travaux, chacun avec son statut daté, son DOI, ses nombres (corpus et statut) et ses scripts
- [Scripts : commande, sortie attendue, SHA-256](${SITE}/code/) — ${SCR.scripts.length} scripts, texte brut sous code/raw/<nom du script> (voir la page de chaque script)
- [Tableau compte → script → sortie attendue → statut](${SITE}/travaux/tableau-resultats-scripts.html)
- [Index des travaux lisible par machine (JSON)](${SITE}/works.json) — une entrée par travail : statut daté, DOI, licence, résumé, page, scripts ; même contenu dans ${SITE}/travaux.json
- [llms-full.txt](${SITE}/llms-full.txt) — le contenu textuel de tous les résumés et du tableau, en un seul fichier brut
${RES.travaux.map((t) => `- [${t.titre.fr}](${urlTravail(t.id)}) — ${t.statut.fr}`).join('\n')}
<!-- @resumes:end -->`;
}

// ---- écrire ou vérifier ---------------------------------------------------------------------------------------------
const ZONES_HEADER = 'head-icons|hreflang|header|langues|navtiles|footer|analytics';
const sansZones = (s) => s.replace(/[ \t]*<!-- @analytics:start[\s\S]*?<!-- @analytics:end -->\n?/g, '').replace(new RegExp(`(<!-- @(${ZONES_HEADER}):start[^>]*-->)[\\s\\S]*?(<!-- @\\2:end -->)`, 'g'), '$1$3');
const IA = /\b(claude|anthropic|chatgpt|openai|gpt-?\d|gemini|copilot|llama|mistral|large language model|\bLLM\b)\b/i;
const EMAIL = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/;
const verifie = process.argv.includes('--verifie');

const Q = require('./questions-travaux.js');
Q.init({ SITE, RES, SCR, esc, AUTEUR, ORCID_URL, DOCTYPE, FIN, ld, auteurLd, urlTravail, urlScript, doiUrl, lienDoi, lexParAncre, scrParId, echec });
const QL = require('./questions-langues.js');
QL.init({ SITE, RES, SCR, esc, AUTEUR, ORCID_URL, DOCTYPE, FIN, ld, auteurLd, urlTravail, urlScript, doiUrl, lienDoi, lexParAncre, scrParId, echec }, Q);

function main() {
  const R = resolusTous();
  Q.verifier();
  QL.verifier();
  const pages = new Map();
  for (const t of RES.travaux) { verifierDoi(t); pages.set(`travaux/${t.id}.html`, pageTravail(t, R.get(t.id))); }
  for (const t of Q.avecQuestions()) {
    let h = Q.pageQuestions(t);
    const ls = QL.langues(t);
    if (ls.length) {
      const NOM = { es: 'Español', th: 'ไทย' };
      const liens = ls.map((l) => `<a href="${QL.urlQuestionsL(t, l)}" hreflang="${l}">${NOM[l]} (${l === 'es' ? 'traducción para revisar' : 'แปลรอการตรวจทาน'})</a>`).join(' · ');
      const marque = `<p><a href="${urlTravail(t.id)}">Page du travail</a>`;
      if (!h.includes(marque)) echec(`${t.id} : marque introuvable pour les liens ES/TH`);
      h = h.replace(marque, () => `<p>Autres langues : ${liens}</p>\n${marque}`);
    }
    pages.set(`travaux/${t.id}-questions.html`, h);
  }
  for (const [rel, h] of QL.pages()) pages.set(rel, h);
  if (Q.avecQuestions().length) pages.set('travaux/questions.html', Q.pageToutesQuestions());
  if (Q.avecMots().length) pages.set('travaux/mots-cles.html', Q.pageMotsCles());
  pages.set('travaux/index.html', pageIndexTravaux(R));
  pages.set('travaux/tableau-resultats-scripts.html', pageTableau());
  for (const s of SCR.scripts) pages.set(`code/${s.id}.html`, pageScript(s));
  pages.set('code/index.html', pageIndexCode());
  for (const d of PREF.pages) pages.set(`reference/${d.slug}.html`, pageReference(d));

  // le script : empreinte, copie brute, octet pour octet
  const raws = new Map();
  for (const s of SCR.scripts) {
    const src = path.join(ROOT, s.source);
    if (!fs.existsSync(src)) { echec(`${s.id} : source absente (${s.source})`); continue; }
    const buf = fs.readFileSync(src);
    const h = crypto.createHash('sha256').update(buf).digest('hex');
    if (h !== s.sha256) echec(`${s.id} : SHA-256 de ${s.source} = ${h}, data/scripts.json dit ${s.sha256}`);
    raws.set(s.raw, s.raw_provenance ? avecProvenance(s, buf) : buf);
  }
  for (const [rel, buf] of raws) {
    const abs = path.join(ROOT, rel);
    const h = crypto.createHash('sha256').update(buf).digest('hex');
    if (verifie) {
      if (!fs.existsSync(abs)) echec(`${rel} : copie brute absente`);
      else if (crypto.createHash('sha256').update(fs.readFileSync(abs)).digest('hex') !== h) echec(`${rel} : la copie brute diffère de sa source`);
    } else { fs.mkdirSync(path.dirname(abs), { recursive: true }); fs.writeFileSync(abs, buf); }
  }

  // règles de contenu, sur le HTML qu'on écrit (hors zones de build-header)
  for (const [rel, html] of pages) {
    const corps = sansZones(html);
    if (IA.test(corps.replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, (m) => m))) echec(`${rel} : nomme un outil d'IA (${(IA.exec(corps) || [])[0]})`);
    if (EMAIL.test(corps)) echec(`${rel} : porte une adresse électronique (${(EMAIL.exec(corps) || [])[0]})`);
    const scripts = [...corps.matchAll(/<script\b([^>]*)>/g)].filter((m) => !/type="application\/ld\+json"/.test(m[1]));
    if (scripts.length) echec(`${rel} : exige JavaScript (${scripts.length} balise(s) <script> hors JSON-LD)`);
    if (/\son[a-z]+\s*=/.test(corps)) echec(`${rel} : attribut d'évènement JavaScript`);
  }
  // zone de llms.txt
  const llms = lire('llms.txt'); const zone = zoneLlms();
  const reZone = /<!-- @resumes:start[\s\S]*?<!-- @resumes:end -->/;
  const llmsNeuf = reZone.test(llms) ? llms.replace(reZone, () => zone) : null;
  if (IA.test(zone) || EMAIL.test(zone)) echec('zone @resumes de llms.txt : outil d\'IA ou adresse électronique');

  const ecartsPages = [];
  for (const [rel, neuf] of pages) {
    const abs = path.join(ROOT, rel);
    if (verifie) {
      if (!fs.existsSync(abs) || sansZones(fs.readFileSync(abs, 'utf8')) !== sansZones(neuf)) ecartsPages.push(`${rel} : diffère de sa génération`);
      continue;
    }
    let sortie = neuf;
    if (fs.existsSync(abs)) {
      const ancien = fs.readFileSync(abs, 'utf8');
      for (const m of ancien.matchAll(new RegExp(`<!-- @(${ZONES_HEADER}):start[^>]*-->[\\s\\S]*?<!-- @\\1:end -->`, 'g'))) {
        sortie = sortie.replace(new RegExp(`<!-- @${m[1]}:start[^>]*-->[\\s\\S]*?<!-- @${m[1]}:end -->`), () => m[0]);
      }
    }
    fs.mkdirSync(path.dirname(abs), { recursive: true });
    fs.writeFileSync(abs, sortie);
  }
  if (verifie) {
    if (llmsNeuf === null) echec('llms.txt : zone @resumes absente');
    else if (llmsNeuf !== llms) ecartsPages.push('llms.txt : la zone @resumes diffère de sa génération');
  } else if (llmsNeuf === null) {
    // première pose : avant la zone @travaux
    const m = '<!-- @travaux:start';
    if (!llms.includes(m)) echec('llms.txt : repère @travaux introuvable pour poser la zone @resumes');
    else fs.writeFileSync(path.join(ROOT, 'llms.txt'), llms.replace(m, `${zone}\n\n${m}`));
  } else if (llmsNeuf !== llms) fs.writeFileSync(path.join(ROOT, 'llms.txt'), llmsNeuf);

  for (const e of ecartsPages) echec(e);
  for (const x of SIGNALES) console.log(`SIGNALÉ (n'échoue pas) : ${x}`);
  const aCompleter = RES.travaux.filter((t) => t.a_completer.length);
  console.log(`${RES.travaux.length} travaux, ${SCR.scripts.length} scripts, ${[...R.values()].reduce((a, v) => a + v.length, 0)} nombres (chacun avec son statut) ; ${aCompleter.length} travaux à compléter par l'auteur.`);
  if (ERREURS.length) { for (const e of ERREURS) console.error(`ÉCART ${e}`); console.error('\nRelancer : node scripts/build-resumes.js puis node scripts/build-header.js'); process.exit(1); }
  console.log(verifie ? 'Résumés et scripts à jour.' : 'Pages écrites. Puis : node scripts/build-header.js');
}
if (require.main === module) main();
module.exports = { texteLlms, zoneLlms, pagesUrls: () => [...RES.travaux.map((t) => `travaux/${t.id}.html`), 'travaux/index.html', 'travaux/tableau-resultats-scripts.html', ...Q.avecQuestions().map((t) => `travaux/${t.id}-questions.html`), ...(Q.avecQuestions().length ? ['travaux/questions.html'] : []), ...(Q.avecMots().length ? ['travaux/mots-cles.html'] : []), ...SCR.scripts.map((s) => `code/${s.id}.html`), 'code/index.html'] };
