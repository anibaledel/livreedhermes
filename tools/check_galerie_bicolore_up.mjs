#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// check_galerie_bicolore_up.mjs — la page « Galerie bicolore UP » (fr, en, es, th) : engendrée depuis ses sources, 12 + 8 et 24 + 8 classes de l'ordre 6, 314 classes d'ordre 12 (22 historiques d'abord, 292 extérieures, 171 à pic dominant (4,4)), chaque image présente et munie d'un alt, mention d'auteur et de licence, DOI de concept du dépôt (jamais celui d'une version), aucun refus ni aucune soumission.
//
// Auteur des travaux : Anibal Edelberto Amiot, 9 décembre 2026. Il ÉCHOUE, il ne corrige pas : l'écart est l'information.
// Usage : node tools/check_galerie_bicolore_up.mjs
import { readFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const lire = (f) => readFileSync(path.join(ROOT, f), 'utf8');
const G = JSON.parse(lire('data/galerie-bicolore-up.json'));
const IM = JSON.parse(lire('data/galerie-bicolore-up-images.json'));
let echecs = 0, controles = 0;
const ok = (c, m) => { controles++; if (!c) { echecs++; console.error(`ÉCHEC ${m}`); } };

for (const [cmd, args] of [['python3', ['tools/generate_galerie_bicolore_up.py', '--verifie']], ['node', ['scripts/build-galerie-bicolore-up.js', '--verifie']]]) {
  try { execFileSync(cmd, args, { cwd: ROOT, stdio: 'pipe' }); ok(true, ''); } catch (e) { ok(false, `${cmd} ${args.join(' ')} : ${(e.stderr || e.stdout || e.message).toString().trim().split('\n')[0]}`); }
}
const par = Object.fromEntries(IM.sections.map((s) => [s.id, s.classes]));
ok(par['ordre6-isometries-12'].length === 20 && par['ordre6-isometries-12'].filter((c) => c.origine === 'H').length === 8, 'ordre 6, isométries : 8 historiques + 12 nouvelles');
ok(par['ordre6-translations-24'].length === 32 && par['ordre6-translations-24'].filter((c) => c.origine === 'H').length === 8, 'ordre 6, translations : 8 historiques + 24 nouvelles');
const c12 = par['ordre12-314'];
ok(c12.length === 314 && c12.slice(0, 22).every((c) => c.origine === 'H') && c12.slice(22).every((c) => c.origine === 'N'), 'ordre 12 : 314 classes, les 22 historiques d\'abord puis 292 extérieures');
ok(c12.filter((c) => c.origine === 'N' && c.pic.join() === '4,4').length === 171, 'ordre 12 : 171 classes extérieures à pic dominant (4,4)');
ok(/^10\.5281\/zenodo\.25011337$/.test(G.zenodo.doi_concept), 'le DOI du champ est le DOI de concept 10.5281/zenodo.25011337');

for (const [l, A] of Object.entries(G.adresses)) {
  const f = A.page.endsWith('/') ? `${A.page}index.html` : A.page; ok(existsSync(path.join(ROOT, f)), `${l} : ${f} absente`); if (!existsSync(path.join(ROOT, f))) continue;
  const h = lire(f), T = G.textes[l], zone = (h.match(/<!-- @galerie-up:start[\s\S]*?<!-- @galerie-up:end -->/) || [''])[0];
  ok(h.includes(`<link rel="canonical" href="https://anibal-amiot.com/${A.page}">`), `${l} : canonique`);
  ok(new RegExp(`<html lang="${T.lang || l}"`).test(h), `${l} : attribut lang`);
  ok((h.match(/<figure class="gb-fig"/g) || []).length === 20 + 32 + 314, `${l} : 366 figures`);
  const figs = h.match(/<figure class="gb-fig"[\s\S]*?<\/figure>/g) || [];
  ok(figs.every((x) => (x.match(/ alt="[^"]{10,}/g) || []).length === 2), `${l} : chaque figure porte deux alt`);
  ok(figs.every((x) => x.includes('<figcaption><b>') && (x.match(/data-orig="([^"]+)"/) || [])[1] && x.match(/<figcaption><b>([^<]+)<\/b>/)[1].includes(x.match(/data-orig="([^"]+)"/)[1])), `${l} : chaque légende porte le nom de classe et l'origine`);
  ok(h.includes(T.regle1) && h.includes(T.regle2.replace(/"/g, '&quot;')), `${l} : la règle en deux lignes`);
  ok(h.includes(T.auteurLigne) && h.includes('CC BY-NC 4.0'), `${l} : auteur, date et licence`);
  ok(h.includes('https://doi.org/10.5281/zenodo.25011337') && !/zenodo\.(25011338|25011490)/.test(h), `${l} : DOI de concept 25011337 seul`);
  ok(l === 'fr' ? (/lexique\.html#bicolore/.test(h) && /lexique\.html#tricolore/.test(h) && /lexique\.html#unifie-pattern-unifie/.test(h)) : h.includes(`href="${A.lexique}"`), `${l} : renvoi au lexique (fr : aux trois définitions ; autres langues : au lexique de la langue)`);
  ok(h.includes('data-filtre="pic44"') && h.includes('171'), `${l} : filtre du pic dominant (4,4)`);
  ok(!/refus|soumis|soumission|ePrint|rejected|rejet|submitted|submission/i.test(T.intro + T.regle1 + T.depotOrdre6 + T.depotOrdre12 + T.filtreNote + zone.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ')), `${l} : aucun refus ni aucune soumission (zone de la galerie ; l'en-tête du site est commun à toutes les pages)`);
  ok(!/@|\b0[1-9]( ?\d{2}){4}\b/.test(zone.replace(/<[^>]+>/g, ' ')), `${l} : ni adresse électronique ni téléphone`);
}
if (echecs) { console.error(`\n${echecs} écart(s) sur ${controles} contrôles.`); process.exit(1); }
console.log(`OK    Galerie bicolore UP : ${controles} contrôles — ${Object.keys(G.adresses).join(', ')}, 20 + 32 classes d'ordre 6, 314 classes d'ordre 12 (171 à pic (4,4)), DOI de concept 25011337.`);
