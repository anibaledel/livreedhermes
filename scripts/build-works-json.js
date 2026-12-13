#!/usr/bin/env node
// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 13 décembre 2026
//
// works.json et travaux.json — l'index lisible par machine des travaux : une entrée par travail de data/resumes.json
// (titre, statut daté, DOI de version et de concept, licence, dates, résumé, adresse de la page, scripts, dépendances).
// Rien n'est ajouté qui ne soit dans data/resumes.json ; les deux fichiers ont le même contenu (le second, pour qui cherche en français).
// Usage : node scripts/build-works-json.js            écrit
//         node scripts/build-works-json.js --verifie  échoue si un fichier est périmé
'use strict';
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const RES = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'resumes.json'), 'utf8'));
const doi = (d) => (d ? `https://doi.org/${d}` : null);
const sortie = {
  '@context': 'https://schema.org',
  '@type': 'Dataset',
  name: "Travaux d'Anibal Edelberto Amiot — index lisible par machine / Works of Anibal Edelberto Amiot — machine-readable index",
  url: `${SITE}/works.json`,
  creator: { '@type': 'Person', name: 'Anibal Edelberto Amiot', identifier: 'https://orcid.org/0009-0002-6414-9448' },
  description: 'Une entrée par travail (data/resumes.json) : statut daté, DOI, licence, résumé, page, scripts. / One entry per work: dated status, DOI, licence, abstract, page, scripts.',
  works: RES.travaux.map((t) => ({
    id: t.id,
    url: `${SITE}/travaux/${t.id}.html`,
    type: t.type,
    title: t.titre,
    status: t.statut,
    state: t.etat || null,
    doi_version: doi(t.doi_version),
    doi_concept: doi(t.doi_concept),
    licence: t.licence || null,
    dates: t.dates || null,
    abstract: t.resume,
    scripts: (t.scripts || []).map((s) => `${SITE}/code/${s}.html`),
    depends_on: (t.depend_de || []).map((s) => `${SITE}/travaux/${s}.html`),
  })),
};
const texte = JSON.stringify(sortie, null, 2) + '\n';
let perime = 0;
for (const f of ['works.json', 'travaux.json']) {
  const abs = path.join(ROOT, f);
  const avant = fs.existsSync(abs) ? fs.readFileSync(abs, 'utf8') : null;
  if (avant === texte) { console.log(`OK    ${f}`); continue; }
  if (process.argv.includes('--verifie')) { perime++; console.error(`PÉRIMÉ ${f}`); continue; }
  fs.writeFileSync(abs, texte); console.log(`ÉCRIT ${f}`);
}
if (perime) process.exit(1);
