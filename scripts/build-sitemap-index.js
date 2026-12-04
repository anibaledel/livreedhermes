#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande
//
// build-sitemap-index.js — engendre sitemap-index.xml (prompt 376, 5.2) : l'index des fichiers sitemap retenus, chacun avec son `lastmod`
// (la date du dernier commit qui a touché le fichier). sitemap-pages-utiles.xml y reste tant que l'auteur n'a pas décidé de le retirer.
// Usage : node scripts/build-sitemap-index.js [--verifie]
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://anibal-amiot.com';
const FICHIERS = ['sitemap.xml', 'sitemap-pdf.xml', 'sitemap-pages-utiles.xml'];
const date = (f) => { try { return execFileSync('git', ['log', '-1', '--format=%cs', '--', f], { cwd: ROOT, encoding: 'utf8' }).trim() || new Date().toISOString().slice(0, 10); } catch { return new Date().toISOString().slice(0, 10); } };
const xml = `<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${FICHIERS.map((f) => `  <sitemap>\n    <loc>${SITE}/${f}</loc>\n    <lastmod>${date(f)}</lastmod>\n  </sitemap>`).join('\n')}
</sitemapindex>
`;
const cible = path.join(ROOT, 'sitemap-index.xml');
if (process.argv.includes('--verifie')) {
  const sansDates = (s) => s.replace(/<lastmod>[^<]*<\/lastmod>/g, '');
  if (!fs.existsSync(cible) || sansDates(fs.readFileSync(cible, 'utf8')) !== sansDates(xml)) { console.error('PÉRIMÉ sitemap-index.xml'); process.exit(1); }
  console.log('OK    sitemap-index.xml');
} else { fs.writeFileSync(cible, xml); console.log('ÉCRIT sitemap-index.xml'); }
