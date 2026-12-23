#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// check_galerie_1056.mjs — les deux pages du corpus de 1 056 (galerie-1056-tri.html, galerie-1056-bi.html) : engendrées
// depuis leurs sources (data/galerie-1056.json, data/galerie-1056-images.json), seize échiquiers de 64 classes + 32
// classes réservées (1 056 figures par page), chaque image présente et munie d'un alt, mention d'auteur et de licence,
// chaque motif relié à sa lecture jumelle sur l'autre page, aucun DOI inventé pour ce corpus (pas encore déposé),
// aucun refus ni aucune soumission.
//
// Auteur des travaux : Anibal Edelberto Amiot, 23 décembre 2026. Il ÉCHOUE, il ne corrige pas : l'écart est l'information.
// Usage : node tools/check_galerie_1056.mjs
import { readFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const lire = (f) => readFileSync(path.join(ROOT, f), 'utf8');
const G = JSON.parse(lire('data/galerie-1056.json'));
const IM = JSON.parse(lire('data/galerie-1056-images.json'));
let echecs = 0, controles = 0;
const ok = (c, m) => { controles++; if (!c) { echecs++; console.error(`ÉCHEC ${m}`); } };

for (const [cmd, args] of [
  ['python3', ['-I', 'tools/generate_galerie_1056.py', '--verifie']],
  ['node', ['scripts/build-galerie-1056-tri.js', '--verifie']],
  ['node', ['scripts/build-galerie-1056-bi.js', '--verifie']],
]) {
  try { execFileSync(cmd, args, { cwd: ROOT, stdio: 'pipe' }); ok(true, ''); } catch (e) { ok(false, `${cmd} ${args.join(' ')} : ${(e.stderr || e.stdout || e.message).toString().trim().split('\n')[0]}`); }
}

ok(IM.sections.length === 17, 'seize échiquiers + les classes réservées (17 sections)');
const echiquiers = IM.sections.filter((s) => s.numero !== null);
ok(echiquiers.length === 16 && echiquiers.every((s) => s.classes.length === 64), 'seize échiquiers de 64 classes');
const reservees = IM.sections.find((s) => s.id === 'reservees');
ok(reservees && reservees.classes.length === 32, '32 classes réservées');
ok(IM.sections.reduce((n, s) => n + s.classes.length, 0) === 1056, '1 056 motifs au total');
ok(G.zenodo.doi_corpus_1056 === null, 'aucun DOI propre inventé pour le corpus de 1 056 (dépôt non publié)');

for (const [l, A] of Object.entries(G.adresses)) {
  for (const [cle, autreCle] of [['tri', 'bi'], ['bi', 'tri']]) {
    const f = A[cle];
    ok(existsSync(path.join(ROOT, f)), `${l}/${cle} : ${f} absente`);
    if (!existsSync(path.join(ROOT, f))) continue;
    const h = lire(f), T = G.textes[l];
    ok(h.includes(`<link rel="canonical" href="https://anibal-amiot.com/${f}">`), `${l}/${cle} : canonique`);
    ok(new RegExp(`<html lang="${l}"`).test(h), `${l}/${cle} : attribut lang`);
    ok((h.match(/<figure class="gb-fig"/g) || []).length === 1056, `${l}/${cle} : 1 056 figures`);
    const figs = h.match(/<figure class="gb-fig"[\s\S]*?<\/figure>/g) || [];
    ok(figs.every((x) => / alt="[^"]{10,}"/.test(x)), `${l}/${cle} : chaque figure porte un alt`);
    ok(figs.every((x) => new RegExp(`href="${A[autreCle]}#`).test(x)), `${l}/${cle} : chaque figure renvoie à sa lecture jumelle (${autreCle})`);
    // Contenu réellement distinct, pas un gabarit répété avec juste un numéro qui change (demande d'Anibal,
    // 23 décembre 2026) : chaque alt porte le nom réel de l'hexagramme (King Wen, scripts/extract-hexagram-data.js)
    // et des mots-clés tirés par scripts/synonymes.js — 1 056 alt distincts sur la page, et encore des centaines
    // de variantes distinctes une fois tous les chiffres retirés (un gabarit pur n'en laisserait qu'une seule).
    const alts = figs.map((x) => x.match(/ alt="([^"]*)"/)[1]);
    ok(new Set(alts).size === 1056, `${l}/${cle} : 1 056 alt distincts (aucun doublon)`);
    const sansChiffres = new Set(alts.map((a) => a.replace(/\d+/g, '')));
    ok(sansChiffres.size > 1000, `${l}/${cle} : plus de 1 000 variantes distinctes une fois les chiffres retirés (contenu réel, pas un gabarit numéroté) — ${sansChiffres.size} trouvées`);
    ok(figs.every((x) => /, [A-ZÀ-Ý][^—"]* — lecture/.test(x)), `${l}/${cle} : chaque alt commence par le nom réel de l'hexagramme (pinyin, nom français)`);
    if (cle === 'bi') {
      // Le volet géomancie (16 signes, bigrammes, deux phases, quatre classes de supports) n'a de sens que sur
      // l'échiquier 1 (demande d'Anibal, 23 décembre 2026) : ni sur les autres échiquiers, ni sur les réservées.
      const geomancie = /16 signes de géomancie|bigramme supérieur|bigramme inférieur|deux phases géométriques|quatre classes de supports bicolores/;
      const board1 = figs.filter((x) => /, échiquier 1,/.test(x));
      const horsBoard1 = figs.filter((x) => !/, échiquier 1,/.test(x));
      ok(board1.length === 64 && board1.every((x) => geomancie.test(x)), `${l}/${cle} : le volet géomancie figure sur les 64 motifs de l'échiquier 1`);
      ok(horsBoard1.every((x) => !geomancie.test(x)), `${l}/${cle} : le volet géomancie n'apparaît pas hors de l'échiquier 1`);
    }
    ok((h.match(/<details class="gb-echiquier"/g) || []).length === 17, `${l}/${cle} : dix-sept groupes (échiquiers + réservées)`);
    ok(h.includes(T.auteurLigne) && h.includes('CC BY-NC 4.0'), `${l}/${cle} : auteur, date et licence`);
    ok(!/zenodo\.\d+/.test(h) || (h.includes(G.zenodo.doi_livree_hermes) || h.includes(G.zenodo.doi_corpus_256_animation)), `${l}/${cle} : seuls les DOI antérieurs cités (aucun DOI propre)`);
    ok(h.includes(`href="${A.lexique}"`), `${l}/${cle} : renvoi au lexique`);
    const zoneCorps = (h.match(new RegExp(`<!-- @galerie-1056-${cle}:start[\\s\\S]*?<!-- @galerie-1056-${cle}:end -->`)) || [''])[0];
    ok(!/refus|soumis|soumission|ePrint|rejected|rejet|submitted|submission/i.test(zoneCorps.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ')), `${l}/${cle} : aucun refus ni aucune soumission`);
    ok(!/@|\b0[1-9]( ?\d{2}){4}\b/.test(zoneCorps.replace(/<[^>]+>/g, ' ')), `${l}/${cle} : ni adresse électronique ni téléphone`);
  }
}
if (echecs) { console.error(`\n${echecs} écart(s) sur ${controles} contrôles.`); process.exit(1); }
console.log(`OK    Galerie du corpus de 1 056 : ${controles} contrôles — ${Object.keys(G.adresses).join(', ')}, 16 échiquiers de 64 + 32 réservées, deux lectures jumelles, aucun DOI propre.`);
