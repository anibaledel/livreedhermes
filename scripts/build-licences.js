#!/usr/bin/env node
/* build-licences.js — engendre licences.html et licence-commerciale.html depuis data/licences.json
   (énoncés validés par l'auteur, prompt 373) et data/travaux.json (articles sous CC BY).
   Usage : node scripts/build-licences.js            écrit
           node scripts/build-licences.js --verifie  n'écrit rien, échoue si une page diverge ou viole une règle
   Puis : node scripts/build-header.js
   Règles : pas de prix, pas d'achat, pas d'adresse électronique, aucun nom d'outil d'IA, lisible sans JavaScript. */
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const ORCID = 'https://orcid.org/0009-0002-6414-9448';
const LIC = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/licences.json'), 'utf8'));
const TRAV = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/travaux.json'), 'utf8'));
const VERIFIE = process.argv.includes('--verifie');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const NOMS = { fr: 'Français', en: 'English', es: 'Español', th: 'ไทย', zh: '中文', ru: 'Русский', pt: 'Português', hi: 'हिन्दी', de: 'Deutsch', it: 'Italiano', ja: '日本語' };
const ZONE = (z) => `<!-- @${z}:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->\n<!-- @${z}:end -->`;
const echecs = [];
const echec = (m) => echecs.push(m);

const ccby = TRAV.depots.filter((d) => d.licence === 'CC BY 4.0').map((d) => d.titre);
const enonces = (l) => LIC.enonces.map((e) => e[l] || e.en);
const bloc = (l) => {
  const r = l === 'fr' ? '' : ` <span class="lic-relire">(${esc(LIC.relire[l])})</span>`;
  return `<section lang="${l}" class="lic-langue">\n<h3>${esc(NOMS[l])}</h3>\n<ol>\n${enonces(l).map((e) => `<li>${esc(e)}</li>`).join('\n')}\n</ol>${r ? `\n<p class="lic-relire">${esc(LIC.relire[l])}</p>` : ''}\n</section>`;
};
const tableau = (l) => {
  const t = LIC.tableau[l];
  const lignes = t.lignes.map((r, i) => {
    let lic = esc(r[1]);
    const url = LIC.licences_urls[r[1]];
    if (url) lic = `<a href="${url}" rel="license noopener">${esc(r[1])}</a>`;
    let cel0 = esc(r[0]);
    if (i === 2) cel0 += `<br><small>${ccby.map(esc).join(' · ')}</small>`;
    return `<tr><td>${cel0}</td><td>${lic}</td><td>${esc(r[2])}</td><td>${esc(r[3])}${i < 2 || i === 3 ? ` — <a href="licence-commerciale.html">${esc(t.cols[3])}</a>` : ''}</td></tr>`;
  }).join('\n');
  return `<section lang="${l}" class="lic-langue">\n<h3>${esc(NOMS[l])}</h3>\n<table class="lic-tab">\n<caption>${esc(t.titre)}</caption>\n<thead><tr>${t.cols.map((c) => `<th scope="col">${esc(c)}</th>`).join('')}</tr></thead>\n<tbody>\n${lignes}\n</tbody>\n</table>\n${l === 'fr' ? '' : `<p class="lic-relire">${esc(LIC.relire[l])}</p>\n`}</section>`;
};
const HEAD = (titre, desc, url, ld) => `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${esc(titre)}</title><meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${url}"><link rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/"><meta name="author" content="Anibal Edelberto Amiot"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/assets/resumes.css">
<meta property="og:title" content="${esc(titre)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:locale" content="fr_FR"><meta property="og:url" content="${url}"><meta name="twitter:card" content="summary">
<!-- @head-icons:start — engendré depuis includes/, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @head-icons:end -->
<script type="application/ld+json">
${JSON.stringify(ld, null, 2)}
</script>
</head>
<body>
<div class="wrap">
${ZONE('header')}
<main id="contenu">`;
const FIN = `</main>
</div>
<!-- @navtiles:start — engendré depuis scripts/nav-tiles.js, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @navtiles:end -->
${ZONE('footer')}
<!-- @analytics:start — engendré depuis includes/analytics.json, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @analytics:end -->
</body>
</html>
`;
const auteur = { '@type': 'Person', name: 'Anibal Edelberto Amiot', alternateName: 'Anibal Amiot', identifier: ORCID, url: ORCID, sameAs: [ORCID] };
const ldPage = (nom, desc, url) => ({ '@context': 'https://schema.org', '@type': 'WebPage', name: nom, description: desc, url, inLanguage: LIC.langues, author: auteur, copyrightHolder: auteur, copyrightYear: 2026, license: LIC.licences_urls['CC BY-NC 4.0'], isAccessibleForFree: true, creditText: `Anibal Edelberto Amiot, ${nom}, 2026` });

const pages = {};
{
  const titre = 'Licences du site : gratuit, accès complet, CC BY-NC';
  const desc = "Rien à acheter : tout est libre en lecture et en téléchargement. Textes et images CC BY-NC 4.0, articles CC BY 4.0, code AGPL-3.0-only.";
  const url = `${SITE}/licences.html`;
  pages['licences.html'] = `${HEAD(titre, desc, url, ldPage('Licences', desc, url))}
<h1>Licences</h1>
<p class="lic-ligne">${esc(LIC.ligne.fr)}</p>
<h2>Trois énoncés</h2>
${LIC.langues.map(bloc).join('\n')}
<h2>Type de contenu, licence, ce qui est permis</h2>
<p>Chaque ligne renvoie au texte officiel de la licence et à la page <a href="licence-commerciale.html">licence commerciale</a>. Ce tableau ne résume pas le texte des licences : seul le texte officiel fait foi.</p>
${['fr', 'en', 'es', 'th'].map(tableau).join('\n')}
<p>Textes officiels : <a href="${LIC.licences_urls['CC BY-NC 4.0']}" rel="license noopener">CC BY-NC 4.0</a> · <a href="${LIC.licences_urls['CC BY 4.0']}" rel="license noopener">CC BY 4.0</a> · <a href="${LIC.licences_urls['AGPL-3.0-only']}" rel="license noopener">AGPL-3.0</a>. Auteur : Anibal Edelberto Amiot (<a href="${ORCID}">ORCID 0009-0002-6414-9448</a>).</p>
<p class="lic-pied">© Anibal Edelberto Amiot — <a href="licence-commerciale.html">licence commerciale sur demande</a></p>
${FIN}`;
}
{
  const titre = 'Licence commerciale sur demande : images et code';
  const desc = "La licence commerciale des images et du code est possible sur demande, par le formulaire de contact du site ; réponse au cas par cas.";
  const url = `${SITE}/licence-commerciale.html`;
  pages['licence-commerciale.html'] = `${HEAD(titre, desc, url, ldPage('Licence commerciale', desc, url))}
<h1>Licence commerciale</h1>
<p class="lic-ligne">${esc(LIC.ligne.fr)}</p>
${LIC.langues.map((l) => `<p lang="${l}"><strong>${esc(NOMS[l])}</strong> : ${esc(enonces(l)[2])}</p>`).join('\n')}
<p>La demande se fait par le <a href="contact.html">formulaire de contact du site</a> ; la réponse est donnée au cas par cas.</p>
<p><em>Conditions (usages accordés, tarif, durée) : à compléter par l'auteur.</em></p>
<p>Voir aussi <a href="licences.html">les licences du site</a>.</p>
${FIN}`;
}
const INTERDITS = [[/[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}/, 'adresse électronique'], [/\b(Claude|Anthropic|ChatGPT|OpenAI|Gemini|Copilot)\b/i, "nom d'outil d'IA"], [/€|\bEUR\b|\$\s?\d|\bprix\b.*\d/i, 'prix'], [/"offers"/, 'offers'], [/amazon|kdp|add to cart|acheter maintenant/i, 'achat'], [/<script(?![^>]*ld\+json)/i, 'JavaScript']];
let ecarts = 0;
for (const [f, html] of Object.entries(pages)) {
  for (const [re, nom] of INTERDITS) if (re.test(html)) echec(`${f} : ${nom}`);
  for (const l of LIC.langues) for (const [i, e] of enonces(l).entries()) if ((f === 'licences.html' || i === 2) && !html.includes(esc(e))) echec(`${f} : énoncé ${i + 1} (${l}) absent`);
  if (!html.includes('licences.html') && f !== 'licences.html') echec(`${f} : lien vers licences.html absent`);
}
for (const [f, html] of Object.entries(pages)) {
  const chemin = path.join(ROOT, f);
  if (VERIFIE) {
    // Le contenu propre à la page : <title>, description, JSON-LD et <main>. Le reste (zones de includes/) est celui de build-header.js.
    const noyau = (h) => [/<title>[\s\S]*?<\/title>/, /<meta name="description"[^>]*>/, /<script type="application\/ld\+json">[\s\S]*?<\/script>/, /<main[\s\S]*?<\/main>/].map((re) => (re.exec(h) || [''])[0].replace(/\s+/g, ' ').trim()).join('\n');
    if (!fs.existsSync(chemin) || noyau(fs.readFileSync(chemin, 'utf8')) !== noyau(html)) { console.log(`ÉCART ${f} : ne correspond plus à data/licences.json`); ecarts++; }
  }
  else if (!echecs.length) { fs.writeFileSync(chemin, html); console.log('ÉCRIT', f); }
}
for (const l of LIC.langues) if (!LIC.ligne[l] || !LIC.lien[l] || !LIC.relire[l]) echec(`data/licences.json : langue ${l} incomplète`);
if (echecs.length) { echecs.forEach((m) => console.log('ÉCHEC', m)); process.exit(1); }
if (VERIFIE) { if (ecarts) process.exit(1); console.log('OK licences.html et licence-commerciale.html à jour'); }
