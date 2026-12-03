#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// test_lisibilite_agents.mjs — « lecteur sans JavaScript » (prompt 330) : chaque page clé est récupérée par un simple GET, sans exécuter de JavaScript,
// et le texte servi est compté tel qu'un lecteur automatique le voit. Le test vérifie :
//   - HTTP 200 sur chaque page clé et sur chaque fichier de découverte (llms.txt, sitemap.xml, robots.txt) ;
//   - /chiffres-et-sources.html et /travaux.html : au moins N noms de scripts (.py, .mjs), et sur la page Chiffres des lignes imprimées (blocs « sortie ») ;
//   - /chiffres-et-sources.html : les chiffres clés des travaux récents (6 400 et 576 grilles, 3 200 et 288 formes, 3 488, 19 et 63 supports, 23 296 et 2 368 grilles,
//     5 702 et 516 lectures, K = 32 et K = 128) ;
//   - l'accueil lie en URL absolue (https://anibal-amiot.com/…) llms.txt, sitemap.xml, robots.txt, /chiffres-et-sources.html et /travaux.html ; le pied de page
//     de chaque page échantillonnée aussi ; /pour-les-agents.html existe et liste ces mêmes URL ;
//   - llms.txt liste les mêmes URL absolues et la page Chiffres ; robots.txt déclare le Sitemap.
// Rapport : par page, le nombre de scripts distincts, de nombres lisibles et de lignes imprimées (avant / après : lancer le test avant et après le changement).
//
// Usage : node tools/test_lisibilite_agents.mjs [--base https://anibal-amiot.com | --local] [--json] [--essai] [--sitemap]
//   --sitemap : compte les URL de sitemap.xml et vérifie HTTP 200 sur chacune (prompt 331, E)
//   --local : sert le dépôt (tools/lib_fonds_site.mjs) ; les liens absolus sont vérifiés par leur chemin
//   --essai : une page privée de ses scripts et de ses lignes imprimées doit être refusée
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { servirDepot } from './lib_fonds_site.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = 'https://anibal-amiot.com';
const args = process.argv.slice(2), essai = args.includes('--essai'), json = args.includes('--json');
let base = args.includes('--base') ? args[args.indexOf('--base') + 1] : SITE, serveur = null;
if (args.includes('--local')) { serveur = await servirDepot(ROOT); base = serveur.url; }
// Les seuils sont le nombre RÉEL de résultats établis (data/resultats-etablis.json, data/travaux.json), pas un chiffre rond :
//   - Chiffres : autant de noms de scripts que de scripts distincts des résultats de la page ; chaque « commande » de la page est suivie de sa sortie ;
//   - Travaux : autant de scripts et de lignes imprimées que de résultats cités par les blocs « Vérifier » (champ verifier de data/travaux.json) ;
//   - chaque résultat « affirmé » (sans ligne imprimée) est LISTÉ dans le rapport : l'écart est l'information, il n'est pas masqué par un seuil.
const lireJson = (f) => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8'));
const RES = lireJson('data/resultats-etablis.json').resultats;
const baseNom = (s) => s.split('/').pop();
const scriptsPage = new Set(RES.filter((r) => r.page === 'chiffres-et-sources.html' && r.script?.chemin).map((r) => baseNom(r.script.chemin)));
const citesTravaux = lireJson('data/travaux.json').depots.flatMap((d) => d.verifier || []);
const scriptsTravaux = new Set(citesTravaux.map((id) => baseNom(RES.find((r) => r.id === id).script.chemin)));
const MIN_SCRIPTS = { '/chiffres-et-sources.html': scriptsPage.size, '/travaux.html': scriptsTravaux.size };
const MIN_SORTIES = { '/travaux.html': citesTravaux.length };
const AFFIRMES = RES.filter((r) => r.statut === 'affirme').map((r) => r.id);
const PAGES = ['/', '/chiffres-et-sources.html', '/travaux.html', '/pour-les-agents.html', '/unified-patterns.html', '/lexique.html', '/a-propos.html'];
const DECOUVERTE = ['/llms.txt', '/sitemap.xml', '/robots.txt'];
const CLES = ['/llms.txt', '/sitemap.xml', '/robots.txt', '/chiffres-et-sources.html', '/travaux.html'];
const CHIFFRES = [['6 400 grilles', /6[ ,.]?400/], ['576 grilles', /\b576\b/], ['3 200 formes', /3[ ,.]?200/], ['288 formes', /\b288\b/], ['3 488 formes', /3[ ,.]?488/], ['19 supports', /\b19\b/], ['63 supports', /\b63\b/],
  ['23 296 grilles', /23[ ,.]?296/], ['2 368 grilles', /2[ ,.]?368/], ['5 702 lectures', /5[ ,.]?702/], ['516 lectures', /\b516\b/], ['spectres K = 32', /K\s*=\s*32\b/], ['spectres K = 128', /K\s*=\s*128\b/]];

const echecs = [], ko = (m) => echecs.push(m);
async function get(p) { try { const r = await fetch(base + p, { redirect: 'follow' }); return { status: r.status, texte: r.status === 200 ? await r.text() : '' }; } catch (e) { return { status: 0, texte: '', erreur: String(e.message || e) }; } }
const nbsp = (s) => s.replace(/[   ]/g, ' ');
function visible(html) { return nbsp(html.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ')); }
const scripts = (t) => [...new Set(t.match(/[A-Za-z0-9_./-]+\.(?:py|mjs)\b/g) || [])];
const nombres = (t) => (t.match(/\d[\d ]*[\d]|\d/g) || []).length;
const sorties = (html) => (html.match(/<(?:code|pre)[^>]*class="[^"]*\bsortie\b[^"]*"/g) || []).length; // une ligne imprimée : <pre class="sortie"> (blocs de la page Chiffres) ou <code class="sortie"> (cellules)

const rapport = [];
for (const p of PAGES) {
  const r = await get(p); let nb = { page: p, http: r.status, scripts: 0, nombres: 0, sorties: 0 };
  if (r.status === 200) { const t = visible(r.texte); nb = { page: p, http: 200, scripts: scripts(t).length, nombres: nombres(t), sorties: sorties(r.texte) }; r.t = t; }
  rapport.push(nb);
  if (r.status !== 200) { ko(`${p} : HTTP ${r.status}${r.erreur ? ` (${r.erreur})` : ''}`); continue; }
  if (MIN_SCRIPTS[p] && nb.scripts < MIN_SCRIPTS[p]) ko(`${p} : ${nb.scripts} noms de scripts lisibles, il en faut au moins ${MIN_SCRIPTS[p]}`);
  if (p === '/chiffres-et-sources.html') {
    const commandes = (r.texte.match(/<p class="commande">/g) || []).length;
    if (nb.sorties < commandes) ko(`${p} : ${nb.sorties} lignes imprimées (blocs « sortie ») pour ${commandes} commandes`);
    for (const [nom, re] of CHIFFRES) if (!re.test(r.t)) ko(`${p} : le chiffre « ${nom} » n'est pas lisible`);
  }
  if (MIN_SORTIES[p] && nb.sorties < MIN_SORTIES[p]) ko(`${p} : ${nb.sorties} lignes imprimées dans les blocs « Vérifier », il en faut ${MIN_SORTIES[p]} (une par résultat cité)`);
  if (p === '/' || p === '/pour-les-agents.html' || p === '/chiffres-et-sources.html' || p === '/travaux.html' || p === '/unified-patterns.html') {
    for (const c of CLES) if (!r.texte.includes(`href="${SITE}${c}"`) && !r.texte.includes(`href='${SITE}${c}'`)) ko(`${p} : pas de lien absolu ${SITE}${c}`);
  }
}
// Le lexique du dépôt (prompt 335, 3 bis) : lu SANS JavaScript, chaque terme a son ancre, sa définition en texte visible, sa source en lien absolu, sa date, son auteur ; le bloc
// « Provenance et paternité » est présent ; le JSON-LD DefinedTermSet de la page est identique à /data/lexique.json ; llms.txt, la page pour les agents et le plan de site y mènent.
{
  const lex = await get('/lexique.html'), dj = await get('/data/lexique.json');
  if (lex.status === 200 && dj.status === 200) {
    const prop = lireJson('data/lexique-proposition.json').termes;
    const ancre = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    for (const x of prop) {
      const a = ancre(x.terme), i = lex.texte.indexOf(`id="${a}"`);
      if (i < 0) { ko(`/lexique.html : pas d'ancre #${a} (${x.terme})`); continue; }
      const sec = lex.texte.slice(i, lex.texte.indexOf('</section>', i));
      if (!/Statut : /.test(sec)) ko(`/lexique.html#${a} : pas de statut visible`);
      if (!/Source : /.test(sec)) ko(`/lexique.html#${a} : pas de source visible`);
      if (!/\d{4}-\d{2}-\d{2} · Anibal Amiot/.test(sec)) ko(`/lexique.html#${a} : ni date ni auteur sur la ligne de source`);
      for (const e of x.entrees) if (e.nature !== 'message' && !visible(sec).includes(e.citation.replace(/\s+/g, ' ').trim().slice(0, 60))) ko(`/lexique.html#${a} : citation absente du texte visible : « ${e.citation.slice(0, 50)} »`);
    }
    if (!lex.texte.includes('id="provenance"') || !/ne sont ni auteurs ni co-auteurs/.test(lex.texte)) ko('/lexique.html : le bloc « Provenance et paternité » manque');
    const m = lex.texte.match(/<script type="application\/ld\+json" id="lexique-depot-jsonld">([\s\S]*?)<\/script>/);
    if (!m) ko('/lexique.html : le JSON-LD DefinedTermSet du lexique du dépôt manque');
    else if (JSON.stringify(JSON.parse(m[1])) !== JSON.stringify(JSON.parse(dj.texte))) ko('/data/lexique.json diffère du JSON-LD de /lexique.html');
    else if (JSON.parse(dj.texte).hasDefinedTerm.some((n) => !n.author?.identifier?.includes('0009-0002-6414-9448') || !n.dateCreated || !n.url.includes('#'))) ko('/data/lexique.json : un terme sans auteur ORCID, sans dateCreated ou sans ancre');
  } else ko('/lexique.html ou /data/lexique.json : HTTP ' + lex.status + ' / ' + dj.status);
}
const decouverte = {};
for (const p of DECOUVERTE) { const r = await get(p); decouverte[p] = r; if (r.status !== 200) ko(`${p} : HTTP ${r.status}`); }
const llms = decouverte['/llms.txt'].texte, robots = decouverte['/robots.txt'].texte, plan = decouverte['/sitemap.xml'].texte;
for (const c of [...CLES, '/pour-les-agents.html']) if (!llms.includes(`${SITE}${c}`)) ko(`llms.txt : l'URL absolue ${SITE}${c} manque`);
for (const c of ['/lexique.html#lexique-du-depot', '/data/lexique.json']) if (!llms.includes(`${SITE}${c}`)) ko(`llms.txt : l'URL absolue ${SITE}${c} manque`);
if (!/^Sitemap:\s*https:\/\/anibal-amiot\.com\/sitemap\.xml/mi.test(robots)) ko('robots.txt : la ligne « Sitemap: » manque');
if (/^Disallow:\s*\/\s*$/mi.test(robots)) ko('robots.txt : « Disallow: / » interdit tout le site');
for (const p of ['/chiffres-et-sources.html', '/travaux.html', '/pour-les-agents.html', '/lexique.html']) if (!plan.includes(`<loc>${SITE}${p}</loc>`)) ko(`sitemap.xml : ${p} manque`);
// le pied de page de pages échantillonnées : les mêmes liens absolus
for (const p of ['/lexique.html', '/a-propos.html', '/unified-patterns.html']) {
  const r = await get(p); if (r.status !== 200) continue;
  const pied = r.texte.slice(r.texte.lastIndexOf('<footer') >= 0 ? r.texte.lastIndexOf('<footer') : Math.max(0, r.texte.length - 6000));
  for (const c of CLES) if (!pied.includes(`${SITE}${c}`)) ko(`${p} : le pied de page ne lie pas ${SITE}${c}`);
}

// (prompt 331, E) : le périmètre — nombre d'URL du sitemap et HTTP 200 sur toutes (--sitemap ; en ligne, 1 500 requêtes : quelques minutes)
let sitemapRapport = null;
if (args.includes('--sitemap')) {
  const locs = [...plan.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  const chemins = locs.map((u) => (u.startsWith(SITE) ? u.slice(SITE.length) || '/' : null));
  const hors = chemins.filter((c) => c === null).length, mauvais = [];
  const file = chemins.filter((c) => c !== null); let i = 0;
  await Promise.all(Array.from({ length: 12 }, async () => { while (i < file.length) { const c = file[i++]; const r = await get(c); if (r.status !== 200) mauvais.push(`${c} : HTTP ${r.status}`); } }));
  sitemapRapport = { urls: locs.length, hors_du_site: hors, http_200: file.length - mauvais.length, pas_200: mauvais.slice(0, 10) };
  if (mauvais.length) ko(`sitemap.xml : ${mauvais.length} URL qui ne répondent pas 200 (${mauvais.slice(0, 3).join(' ; ')})`);
}

if (essai) {
  // une page privée de ses scripts et de ses lignes imprimées doit être refusée
  const r = await get('/a-propos.html'); const t = visible(r.texte);
  const refus = scripts(t).length < MIN_SCRIPTS['/chiffres-et-sources.html'] && sorties(r.texte) < 1;
  if (serveur) serveur.fermer();
  if (!refus) { console.error('ÉCHEC --essai : une page sans scripts ni lignes imprimées aurait dû être refusée'); process.exit(1); }
  console.log('OK --essai : une page sans noms de scripts ni lignes imprimées est refusée'); process.exit(0);
}
if (serveur) serveur.fermer();
if (json) console.log(JSON.stringify({ base, rapport, sitemap: sitemapRapport, echecs }, null, 1));
else {
  console.log(`Lecteur sans JavaScript — ${base}`);
  console.log(`Seuils : Chiffres ${MIN_SCRIPTS['/chiffres-et-sources.html']} scripts ; Travaux ${MIN_SCRIPTS['/travaux.html']} scripts, ${MIN_SORTIES['/travaux.html']} lignes. Résultats « affirmés », sans ligne imprimée : ${AFFIRMES.join(', ')}.`);
  console.log('page'.padEnd(30), 'HTTP', 'scripts', 'nombres', 'lignes imprimées');
  for (const r of rapport) console.log(r.page.padEnd(30), String(r.http).padEnd(4), String(r.scripts).padStart(7), String(r.nombres).padStart(7), String(r.sorties).padStart(16));
  if (sitemapRapport) console.log(`sitemap.xml : ${sitemapRapport.urls} URL, ${sitemapRapport.http_200} en HTTP 200`);
  if (echecs.length) { for (const m of echecs) console.error(`ÉCHEC ${m}`); console.error(`${echecs.length} écart(s).`); }
  else console.log('Conforme.');
}
process.exit(echecs.length ? 1 : 0);
