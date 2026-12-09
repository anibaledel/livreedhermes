#!/usr/bin/env node
// check_research_synchro.mjs — /research/, /travaux.html et /travaux/ disent-ils ce que dit l'instantané Zenodo ?
//
// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 9 décembre 2026
//
// Il ÉCHOUE, il ne corrige pas : l'écart est l'information. Il compare research/status.json à l'instantané
// data/zenodo/depots.json et vérifie :
//   1. le DOI de version et le titre de chaque travail à DOI : ils sont ceux de l'instantané, à la lettre ;
//   2. la date « mis à jour » (updated) : elle n'est pas antérieure au dernier commit qui touche status.json ;
//   3. la légende des états : data/etats.json, reprise à l'identique sur /research/ (FR et EN), /travaux.html,
//      /en/works/ et /travaux/ ; chaque travail à état porte un état de la légende ;
//   4. chaque manuscrit non déposé porte ses trois états séparés (version publique, révision de travail,
//      version soumise) et un état de la légende.
//
// Usage : node tools/check_research_synchro.mjs           contrôle
//         node tools/check_research_synchro.mjs --essai   fausse trois choses et montre que le contrôle les refuse

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const RACINE = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const lire = (rel) => JSON.parse(fs.readFileSync(path.join(RACINE, rel), 'utf8'));
const texte = (rel) => fs.readFileSync(path.join(RACINE, rel), 'utf8');
const idZenodo = (d) => (d == null ? null : String(d).replace(/^.*zenodo\./, ''));
const dec = (s) => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&#x27;/g, "'");

function dernierCommit() {
  try {
    const d = execFileSync('git', ['log', '-1', '--format=%cs', '--', 'research/status.json'], { cwd: RACINE, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
    return d || null;
  } catch { return null; }
}

function legendeDe(html, langAttr) {
  // les <li><strong>état</strong> — définition</li> de la légende, dans l'ordre ; langAttr : 'fr' ou 'en' (section de /research/)
  let zone = html;
  if (langAttr) {
    const m = html.match(new RegExp(`<section[^>]*lang="${langAttr}"[\\s\\S]*?</section>`));
    if (!m) return null;
    zone = m[0];
  }
  const ul = zone.match(/<ul class="rs-legende">([\s\S]*?)<\/ul>/);
  if (!ul) return null;
  return [...ul[1].matchAll(/<li><strong>([^<]*)<\/strong> — ([^<]*)<\/li>/g)].map((x) => `${dec(x[1])} — ${dec(x[2])}`);
}

function controler(status, instantane, etats, dateCommit, pages) {
  const ecarts = [];
  const fiches = new Map(instantane.depots.filter((d) => d.conceptDoi).map((d) => [idZenodo(d.conceptDoi), d]));
  for (const w of status.works) {
    if (!w.doi) continue;
    const f = fiches.get(idZenodo(w.doi));
    if (!f) { ecarts.push(`${w.id} : le DOI ${w.doi} n'est pas dans l'instantané Zenodo`); continue; }
    if (!w.pending && f.versionDoi_reel && `10.5281/zenodo.${idZenodo(f.versionDoi_reel)}` !== w.version_doi) ecarts.push(`${w.id} : DOI de version ${w.version_doi} dans status.json, ${f.versionDoi_reel} dans l'instantané`);
    if (!w.pending && f.titre !== w.title) ecarts.push(`${w.id} : titre « ${w.title.slice(0, 60)} » dans status.json, « ${f.titre.slice(0, 60)} » dans l'instantané`);
  }
  if (dateCommit && status.updated < dateCommit) ecarts.push(`updated ${status.updated} est antérieur au dernier commit qui touche research/status.json (${dateCommit})`);
  const codes = new Set(etats.ordre);
  for (const w of status.works) if (w.etat != null && !codes.has(w.etat)) ecarts.push(`${w.id} : état « ${w.etat} » absent de data/etats.json`);
  for (const w of status.works) if (w.etat === undefined) ecarts.push(`${w.id} : champ etat absent (null si l'état n'est pas établi)`);
  for (const m of status.manuscripts || []) {
    if (m.etat != null && !codes.has(m.etat)) ecarts.push(`manuscrit ${m.id} : état « ${m.etat} » absent de la légende`);
    for (const k of ['public', 'travail', 'soumise']) for (const l of ['fr', 'en']) if (!m[k] || !m[k][l]) ecarts.push(`manuscrit ${m.id} : « ${k} » sans texte ${l} (trois états séparés exigés)`);
  }
  for (const l of ['fr', 'en']) {
    const attendu = etats.ordre.map((k) => `${etats.etats[k][l]} — ${etats.etats[k]['def_' + l]}`);
    for (const [nom, lec] of pages) {
      const [fichier, attr, lg] = nom;
      if (lg !== l) continue;
      const lu = legendeDe(texte(fichier), attr);
      if (!lu) { ecarts.push(`${fichier}${attr ? ` (${attr})` : ''} : légende des états absente`); continue; }
      if (JSON.stringify(lu) !== JSON.stringify(attendu)) ecarts.push(`${fichier}${attr ? ` (${attr})` : ''} : légende des états différente de data/etats.json`);
    }
  }
  return ecarts;
}

const PAGES = [[['research/index.html', 'fr', 'fr'], 1], [['research/index.html', 'en', 'en'], 1], [['travaux.html', null, 'fr'], 1], [['travaux/index.html', null, 'fr'], 1], [['en/works/index.html', null, 'en'], 1]];
const status = lire('research/status.json');
const instantane = lire('data/zenodo/depots.json');
const etats = lire('data/etats.json');

if (process.argv.includes('--essai')) {
  const faux = JSON.parse(JSON.stringify(status));
  const i = faux.works.findIndex((w) => w.doi && !w.pending);
  faux.works[i].title += ' (v0.16)';
  const j = faux.works.findIndex((w, k) => k !== i && w.doi && !w.pending);
  faux.works[j].version_doi = '10.5281/zenodo.1';
  faux.updated = '2000-01-01';
  const ecarts = controler(faux, instantane, etats, '2026-12-04', PAGES);
  const ok = ecarts.some((e) => e.includes('titre')) && ecarts.some((e) => e.includes('DOI de version')) && ecarts.some((e) => e.includes('antérieur au dernier commit'));
  for (const e of ecarts) console.log(`  relevé : ${e}`);
  if (!ok) { console.error("ÉCHEC de l'essai : un titre faussé, un DOI de version faussé et une date trop ancienne ne sont pas tous refusés."); process.exit(1); }
  console.log('Essai : le titre faussé, le DOI de version faussé et la date trop ancienne sont refusés.');
  process.exit(0);
}

const ecarts = controler(status, instantane, etats, dernierCommit(), PAGES);
console.log(`status.json mis à jour le ${status.updated} ; instantané Zenodo du ${instantane.recupere_le_utc} ; ${status.works.length} travaux, ${(status.manuscripts || []).length} manuscrits.`);
if (ecarts.length) {
  for (const e of ecarts) console.error(`ÉCART ${e}`);
  console.error(`\n${ecarts.length} écart(s) entre research/status.json, l'instantané Zenodo et les pages. Le registre ne se corrige pas d'ici : décider, puis corriger.`);
  process.exit(1);
}
console.log('research/status.json dit ce que dit Zenodo ; la légende des états est la même partout.');
