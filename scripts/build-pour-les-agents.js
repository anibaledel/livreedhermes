#!/usr/bin/env node
/* © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
   AGPL v3 / licence commerciale sur demande : voir LICENSE

   build-pour-les-agents.js — engendre pour-les-agents.html (prompt 330) : UNE page statique, sans JavaScript, qui donne à un lecteur automatique
   les URL absolues des pages clés, les DOI, le dépôt, et la manière de vérifier un chiffre. Sources : data/travaux.json (les dépôts et leurs DOI),
   data/resultats-etablis.json (les résultats : script, statut, ligne imprimée). Rien n'est écrit à la main dans la page.

     node scripts/build-pour-les-agents.js            écrit
     node scripts/build-pour-les-agents.js --verifie  n'écrit rien, échoue si la page ne correspond plus aux données
*/
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const DEPOT = 'https://github.com/anibaledel/livreedhermes';
const verifie = process.argv.includes('--verifie');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const travaux = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/travaux.json'), 'utf8')).depots;
const resultats = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/resultats-etablis.json'), 'utf8')).resultats;
const STATUTS = { verifie_journal_depose: 'vérifié sur un journal déposé sur Zenodo', verifie_journal_local: 'vérifié sur un journal d\'exécution versé dans le dépôt', verifie_ci: 'vérifié par la CI (le script échoue si le résultat ne tient plus)', releve_journal_depose: 'relevé dans un journal déposé', affirme: 'affirmé, sans script' };

const PAGES = [
  ['/', 'Accueil'], ['/llms.txt', 'llms.txt : présentation et liste des dépôts, pour les modèles de langage'], ['/sitemap.xml', 'sitemap.xml : toutes les pages'], ['/robots.txt', 'robots.txt : ce que les robots peuvent lire'],
  ['/chiffres-et-sources.html', 'Chiffres et sources : chaque nombre du site, le script qui le reproduit, la ligne qu\'il imprime'], ['/travaux.html', 'Travaux : les dépôts Zenodo, leurs DOI, leurs scripts'], ['/travaux/', 'Travaux : résumé, statut daté, DOI, nombres (corpus et statut) et scripts de chaque travail, sans JavaScript'], ['/code/', 'Scripts : rôle, commande exacte, sortie attendue, SHA-256 et texte brut'], ['/travaux/tableau-resultats-scripts.html', 'Tableau : compte du texte, script, sortie attendue, statut'], ['/llms-full.txt', 'llms-full.txt : tous les résumés, les résultats et le tableau en un seul fichier brut'],
  ['/works.json', 'Index des travaux (JSON) : statut daté, DOI, licence, résumé, page, scripts'], ['/data/resultats-etablis.json', 'Résultats établis (JSON) : énoncé, valeur, script, ligne imprimée, statut'], ['/data/referents.json', 'Index des référents de données : adresse, empreinte, générateur, vérificateurs'],
  ['/data/codes.json', 'Index des scripts : adresse, empreinte, licence, durées, même octet que Zenodo ou non'], ['/data/SHA256SUMS.txt', 'Empreintes SHA-256 des référents'],
  ['/unified-patterns.html', 'Unified Patterns : définition, critère du demi-décalage'], ['/lexique.html', 'Lexique : dix notions clés, puis le lexique du dépôt (chaque terme cité avec sa source, sa date et son auteur)'], ['/lexique.html#lexique-du-depot', 'Lexique du dépôt : les termes, leurs définitions citées et leurs sources'], ['/data/lexique.json', 'Lexique du dépôt (JSON-LD DefinedTermSet), identique au lexique de la page'], ['/a-propos.html', 'À propos de l\'auteur'], ['/research/', 'État des travaux', 'en'],
];

const doi = (d) => (d ? `https://doi.org/${d}` : '');
const lignes = [];
const corps = [];
corps.push(`<h1 class="pro-title">Pour les lecteurs automatiques</h1>
  <p class="pro-intro">Cette page est écrite en HTML simple, sans JavaScript : tout ce qu'elle dit est dans le texte servi. Elle rassemble, en URL absolues, les pages à lire pour vérifier les chiffres et les travaux du site <a href="${SITE}/">${SITE}</a>.</p>`);

// Provenance et paternité (prompt 335, 3 bis) : texte statique ; les pièces d'antériorité viennent de research/status.json (DOI et dates), jamais écrites ici
const works = JSON.parse(fs.readFileSync(path.join(ROOT, 'research/status.json'), 'utf8')).works.filter((w) => (w.version_doi || w.doi) && w.date).sort((x, y) => String(x.date).localeCompare(String(y.date)));
corps.push(`<h2 id="provenance">Provenance et paternité</h2>
  <p>Les principes, les définitions et les demandes de ce site sont d'Anibal Amiot (ORCID <a href="https://orcid.org/0009-0002-6414-9448">0009-0002-6414-9448</a>). Les outils d'IA sont cités pour leur rôle ; ils ne sont ni auteurs ni co-auteurs. Avant de présenter un résultat comme nouveau, citer la source et la date.</p>
  <p>Pièces d'antériorité : le livre <i>La Livrée d'Hermès</i>, page 034 (numéro imprimé ; page 48 du PDF) : <a href="${SITE}/book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf#page=48">${SITE}/book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf#page=48</a> ; la note Chladni v2.16, §4.28 (<a href="https://doi.org/10.5281/zenodo.24631961">doi:10.5281/zenodo.24631961</a>, 28 novembre 2026) ; les archives Zenodo, avec leurs DOI et leurs dates :</p>
  <ul class="agents-liste">\n` + works.map((w) => `    <li>${w.date} — ${esc(w.title)} — <a href="https://doi.org/${w.version_doi || w.doi}">doi:${w.version_doi || w.doi}</a></li>`).join('\n') + `\n  </ul>
  <p>Le lexique du dépôt, avec la source et la date de chaque définition : <a href="${SITE}/lexique.html#lexique-du-depot">${SITE}/lexique.html#lexique-du-depot</a>.</p>`);
corps.push('<h2>Pages et fichiers à lire</h2>\n  <ul class="agents-liste">\n' + PAGES.map(([p, t, lg]) => `    <li><a href="${SITE}${p}"${lg ? ` hreflang="${lg}"` : ''}>${SITE}${p}</a>${lg ? ` (${lg})` : ''} — ${esc(t)}</li>`).join('\n') + '\n  </ul>');
corps.push(`<h2>Le dépôt</h2>\n  <p>Code, données et journaux : <a href="${DEPOT}">${DEPOT}</a> (code sous AGPL v3, contenus sous CC BY-NC 4.0 ; licence commerciale sur demande). Les scripts cités ci-dessous sont à la racine de ce dépôt, sous <code>tools/</code>, <code>scripts/</code> ou <code>docs/sources/</code> ; chacun porte une adresse absolue dans <a href="${SITE}/data/resultats-etablis.json">${SITE}/data/resultats-etablis.json</a>.</p>`);
corps.push(`<h2>Comment vérifier un chiffre</h2>
  <ol>
    <li>Ouvrir <a href="${SITE}/chiffres-et-sources.html">${SITE}/chiffres-et-sources.html</a> : la ligne du chiffre donne le script, la commande et la ligne qu'il imprime.</li>
    <li>Cloner le dépôt (<code>git clone ${DEPOT}.git</code>) et lancer la commande depuis la racine (<code>python3 tools/croix_ansee.py</code>, <code>node tools/corpus_256.mjs --verifie</code>, …).</li>
    <li>Comparer la sortie à la ligne imprimée du journal déposé, toutes lignes sauf la dernière (la durée, qui dépend de la machine).</li>
    <li>Pour tout relire d'un coup : <code>node tools/check_resultats_etablis.mjs</code> (journaux déposés) et <code>node tools/check_sorties_ci.mjs .github/workflows/check-referents.yml</code> (scripts lancés par la CI).</li>
  </ol>`);
corps.push('<h2>Les dépôts Zenodo (DOI « toutes versions »)</h2>\n  <ul class="agents-liste">\n' + travaux.filter((d) => d.doi || d.versionDoi).map((d) => {
  const t = d.titreZenodo || d.titre;
  return `    <li>${esc(t)} — <a href="${doi(d.doi || d.versionDoi)}">${d.doi || d.versionDoi}</a>${d.licence ? ` (${esc(d.licence)})` : ''}${d.page ? ` — page : <a href="${SITE}/travaux/${d.page}/">${SITE}/travaux/${d.page}/</a>` : ''}</li>`;
}).join('\n') + '\n  </ul>');
const avecScript = resultats.filter((r) => r.script && r.script.chemin);
corps.push(`<h2>Résultats établis : ${resultats.length} (${avecScript.length} avec un script)</h2>
  <p>Chaque ligne : le résultat, le script (chemin dans le dépôt et adresse absolue), le statut de la preuve, et la première ligne imprimée. Le détail, avec les journaux, est dans <a href="${SITE}/data/resultats-etablis.json">${SITE}/data/resultats-etablis.json</a>.</p>
  <table class="agents-table"><thead><tr><th>Résultat</th><th>Script</th><th>Statut</th><th>Ligne imprimée</th></tr></thead><tbody>
` + resultats.map((r) => {
  const s = r.script && r.script.chemin ? `<a href="${r.script.adresse || `${SITE}/${r.script.chemin}`}">${esc(r.script.chemin)}</a>` : '—';
  const l = (((r.preuves || [])[0] || {}).lignes || [])[0];
  return `    <tr><td>${esc(r.intitule)}</td><td>${s}</td><td>${esc(STATUTS[r.statut] || r.statut)}</td><td>${l ? `<code class="sortie">${esc(l)}</code>` : '—'}</td></tr>`;
}).join('\n') + '\n  </tbody></table>');

const jsonld = {
  '@context': 'https://schema.org',
  '@graph': [
    { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: 'Anibal Edelberto Amiot', sameAs: ['https://www.wikidata.org/wiki/Q141191562', 'https://orcid.org/0009-0002-6414-9448'] },
    { '@type': 'WebSite', '@id': `${SITE}/#website`, name: 'La Livrée d\'Hermès', url: `${SITE}/` },
    { '@type': 'WebPage', '@id': `${SITE}/pour-les-agents.html#page`, name: 'Pour les lecteurs automatiques', url: `${SITE}/pour-les-agents.html`, inLanguage: 'fr',
      description: 'Les URL absolues des pages clés, les DOI, le dépôt et la manière de vérifier un chiffre du site, en HTML simple sans JavaScript.', isPartOf: { '@id': `${SITE}/#website` }, about: { '@id': `${SITE}/a-propos.html#anibal-amiot` } },
    { '@type': 'Dataset', '@id': `${SITE}/data/resultats-etablis.json#dataset`, name: 'Résultats établis de La Livrée d\'Hermès', url: `${SITE}/data/resultats-etablis.json`,
      description: `Les ${resultats.length} résultats établis du projet : l'énoncé, la valeur, le script qui le reproduit, la ligne qu'il imprime et le statut de la preuve.`, creator: { '@type': 'Person', '@id': `${SITE}/a-propos.html#anibal-amiot`, name: 'Anibal Edelberto Amiot', url: `${SITE}/a-propos.html`, sameAs: ['https://orcid.org/0009-0002-6414-9448', 'https://www.wikidata.org/wiki/Q141191562'] },
      license: 'https://creativecommons.org/licenses/by-nc/4.0/', inLanguage: 'fr', isBasedOn: DEPOT },
  ],
};
const fil = { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: 'Accueil', item: `${SITE}/` }, { '@type': 'ListItem', position: 2, name: 'Pour les lecteurs automatiques', item: `${SITE}/pour-les-agents.html` }] };
const TITRE = 'Pour les lecteurs automatiques — URL, DOI, scripts et vérification des chiffres';
const DESC = 'Les URL absolues des pages clés du site, les DOI des dépôts Zenodo, le dépôt GitHub et la manière de vérifier un chiffre, en HTML simple sans JavaScript.';

const html = `<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${esc(TITRE)}</title>
<meta name="description" content="${esc(DESC)}">
<meta property="og:title" content="${esc(TITRE)}">
<meta property="og:description" content="${esc(DESC)}">
<meta property="og:image" content="${SITE}/assets/title-logo-footer-og.png">
<meta property="og:url" content="${SITE}/pour-les-agents.html">
<meta property="og:type" content="website">
<link rel="canonical" href="${SITE}/pour-les-agents.html">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(TITRE)}">
<meta name="twitter:description" content="${esc(DESC)}">
<meta name="twitter:image" content="${SITE}/assets/title-logo-footer-og.png">
<script type="application/ld+json">
${JSON.stringify(jsonld, null, 2)}
</script>
<script type="application/ld+json">
${JSON.stringify(fil, null, 2)}
</script>
<style>
  *{box-sizing:border-box;}
  html{ overflow-x:hidden; }
  body{ margin:0; background:var(--bg); color:var(--white); min-height:100vh; overflow-x:hidden; }
  .wrap{ max-width:1120px; margin:0 auto; padding:32px 24px 64px; }
  .pro-title{ max-width:64ch; margin:6px auto 12px; font-size:26px; font-weight:400; line-height:1.35; text-align:center; }
  .pro-intro{ max-width:64ch; margin:0 auto 22px; color:var(--dim); font-size:15px; line-height:1.8; text-align:center; }
  main h2{ color:var(--gold); font-size:16px; font-weight:400; letter-spacing:.04em; margin:34px 0 12px; }
  main p, main li{ color:var(--dim); font-size:14px; line-height:1.7; overflow-wrap:anywhere; }
  main a{ color:var(--gold); }
  main code{ color:var(--white); font-size:13px; }
  .agents-liste{ padding-left:1.2em; }
  .agents-table{ width:100%; border-collapse:collapse; font-size:13px; }
  .agents-table th, .agents-table td{ border:1px solid var(--line); padding:6px 8px; text-align:left; vertical-align:top; overflow-wrap:anywhere; }
  .agents-table th{ color:var(--white); font-weight:400; }
  @media (max-width:768px){ .wrap{ padding:20px 16px 48px; } .agents-table{ font-size:12px; } }
</style>
<link rel="stylesheet" href="assets/fonts/barlow-semi-condensed/barlow-semi-condensed.css">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="assets/fonts.css">
<!-- @head-icons:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @head-icons:end -->
</head>
<body>
<div class="wrap">
<!-- @header:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @header:end -->
<!-- @main:start -->
<main id="contenu">
  ${corps.join('\n  ')}
</main>
<!-- @main:end -->
<!-- @footer:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @footer:end -->
</div>
</body>
</html>
`;
const sortie = path.join(ROOT, 'pour-les-agents.html');
if (verifie) {
  // la page existe déjà avec son en-tête et son pied engendrés : on compare le contenu entre <main> et </main>
  const actuel = fs.existsSync(sortie) ? fs.readFileSync(sortie, 'utf8') : '';
  const main = (t) => (t.match(/<main id="contenu">[\s\S]*?<\/main>/) || [''])[0];
  const jl = (t) => (t.match(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g) || []).join('');
  if (main(actuel) !== main(html) || jl(actuel) !== jl(html)) { console.error('ÉCART pour-les-agents.html ne correspond plus à data/travaux.json et data/resultats-etablis.json. Relancer : node scripts/build-pour-les-agents.js puis node scripts/build-header.js'); process.exit(1); }
  console.log(`OK    pour-les-agents.html (${resultats.length} résultats, ${travaux.length} dépôts)`);
} else {
  if (fs.existsSync(sortie)) { // on garde l'en-tête et le pied déjà engendrés
    const cur = fs.readFileSync(sortie, 'utf8');
    const garde = (t, a, b) => { const i = t.indexOf(a), j = t.indexOf(b); return i >= 0 && j > i ? t.slice(i, j + b.length) : null; };
    let out = html;
    for (const [a, b] of [['<!-- @head-icons:start', '<!-- @head-icons:end -->'], ['<!-- @header:start', '<!-- @header:end -->'], ['<!-- @footer:start', '<!-- @footer:end -->']]) {
      const x = garde(cur, a, b), y = garde(html, a, b); if (x && y) out = out.replace(y, x);
    }
    fs.writeFileSync(sortie, out);
  } else fs.writeFileSync(sortie, html);
  console.log(`pour-les-agents.html écrit : ${resultats.length} résultats, ${travaux.length} dépôts. Puis : node scripts/build-header.js`);
}
