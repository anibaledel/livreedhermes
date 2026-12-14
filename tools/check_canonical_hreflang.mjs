#!/usr/bin/env node
// SPDX-License-Identifier: AGPL-3.0-only
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
//
// check_canonical_hreflang.mjs — canonical et hreflang sur TOUT le site (prompt 456), lus dans le HTML des fichiers :
//   1. canonical : une seule balise, URL absolue https://anibal-amiot.com/…, qui pointe vers la page elle-même — sauf une page de redirection
//      (noindex + meta refresh), dont le canonical vise la page d'arrivée, qui existe ; une page noindex sans canonical est tolérée (404, merci) ;
//   2. hreflang : chaque cible existe dans le dépôt (donc répond 200 une fois déployée), le groupe contient la page elle-même, la réciprocité est complète
//      (si A déclare B, B déclare A), aucun doublon de langue, codes dans la liste du site ;
//   3. x-default : présent dès qu'il y a des hreflang, et il vise une page du groupe ;
//   4. sitemap.xml : chaque <loc> est une page indexable dont le canonical est cette adresse, et ses xhtml:link sont exactement les hreflang de la page.
// Option --live : en plus, une requête HEAD par adresse de hreflang (200 attendu) — réseau, lent.
// Usage : node tools/check_canonical_hreflang.mjs [--live]
import fs from 'node:fs';
import path from 'node:path';
const RACINE = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const SITE = 'https://anibal-amiot.com';
const EXC = new Set(['node_modules', '.git', 'pagefind', 'docs', 'data', 'assets', 'includes', 'tools', 'scripts', 'js', 'book-viewer', 'disk', 'worker', 'vectors', 'stegano']);
const CODES = new Set(['fr', 'en', 'es', 'th', 'de', 'it', 'ja', 'zh-Hans', 'ru', 'pt-PT', 'hi', 'x-default']);
const pages = [];
(function parcourir(dir, rel = '') {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const r = rel ? `${rel}/${e.name}` : e.name;
    if (e.isDirectory()) { if (!rel && EXC.has(e.name)) continue; if (r === 'code/raw') continue; parcourir(path.join(dir, e.name), r); }
    else if (e.name.endsWith('.html')) pages.push(r);
  }
})(RACINE);
const urlDe = (p) => p === 'index.html' ? `${SITE}/` : p.endsWith('/index.html') ? `${SITE}/${p.slice(0, -10)}` : `${SITE}/${p}`;
const parUrl = new Map();
const info = new Map();
for (const p of pages) {
  const s = fs.readFileSync(path.join(RACINE, p), 'utf8');
  const head = s.includes('</head>') ? s.slice(0, s.indexOf('</head>')) : s.slice(0, 20000);
  const liens = head.match(/<link\b[^>]*>/gi) || [];
  const at = (t, n) => { const m = new RegExp(`\\b${n}\\s*=\\s*"([^"]*)"`, 'i').exec(t); return m ? m[1] : null; };
  const can = liens.filter((t) => (at(t, 'rel') || '').toLowerCase() === 'canonical').map((t) => at(t, 'href'));
  const alts = liens.filter((t) => (at(t, 'rel') || '').toLowerCase() === 'alternate' && at(t, 'hreflang')).map((t) => [at(t, 'hreflang'), at(t, 'href')]);
  const robots = (/<meta[^>]*name="robots"[^>]*content="([^"]*)"/i.exec(head) || [])[1] || '';
  const refresh = /http-equiv=["']refresh["']/i.test(head);
  const u = urlDe(p);
  const o = { p, u, can, alts, noindex: /noindex/i.test(robots), refresh };
  info.set(u, o); parUrl.set(u, o);
  if (p.endsWith('/index.html')) parUrl.set(`${SITE}/${p.slice(0, -11)}/`.replace(/\/\/$/, '/'), o);
}
const ecarts = [];
const ko = (m) => ecarts.push(m);
for (const o of info.values()) {
  // 1. canonical
  if (o.can.length > 1) ko(`${o.p} : ${o.can.length} balises canonical`);
  else if (o.can.length === 0) { if (!o.noindex) ko(`${o.p} : pas de canonical`); }
  else {
    const c = o.can[0];
    if (!/^https:\/\/anibal-amiot\.com\//.test(c)) ko(`${o.p} : canonical non absolu ou hors du site : ${c}`);
    else if (c !== o.u) {
      if (!(o.noindex && o.refresh && (info.has(c) || parUrl.has(c)))) ko(`${o.p} : canonical ${c} différent de l'adresse de la page`);
    }
  }
  // 2 et 3. hreflang
  if (o.alts.length) {
    const langs = o.alts.map(([h]) => h);
    const dup = langs.find((h, i) => langs.indexOf(h) !== i); if (dup) ko(`${o.p} : hreflang « ${dup} » déclaré deux fois`);
    for (const [h, href] of o.alts) {
      if (!CODES.has(h)) ko(`${o.p} : code hreflang inconnu « ${h} »`);
      const t = parUrl.get(href);
      if (!t) ko(`${o.p} : hreflang ${h} vise une adresse sans page dans le dépôt : ${href}`);
      else if (h !== 'x-default' && !t.alts.some(([, b]) => b === o.u)) ko(`${o.p} : ${href} (${h}) ne déclare pas ${o.u} en retour`);
    }
    if (!o.alts.some(([h, href]) => h !== 'x-default' && href === o.u)) ko(`${o.p} : le groupe hreflang ne contient pas la page elle-même`);
    const xd = o.alts.filter(([h]) => h === 'x-default');
    if (xd.length !== 1) ko(`${o.p} : ${xd.length} x-default`);
    else if (!o.alts.some(([h, href]) => h !== 'x-default' && href === xd[0][1])) ko(`${o.p} : x-default hors du groupe : ${xd[0][1]}`);
  }
}
// 4. sitemap
const sm = fs.readFileSync(path.join(RACINE, 'sitemap.xml'), 'utf8');
let nLoc = 0;
for (const m of sm.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
  const loc = /<loc>([^<]+)<\/loc>/.exec(m[1])[1]; nLoc++;
  const o = parUrl.get(loc);
  if (!o) { ko(`sitemap : ${loc} n'a pas de page`); continue; }
  if (o.noindex) ko(`sitemap : ${loc} est noindex`);
  if (o.can[0] && o.can[0] !== loc && o.can[0] !== o.u) ko(`sitemap : ${loc} n'est pas son propre canonical (${o.can[0]})`);
  const smAlt = [...m[1].matchAll(/<xhtml:link[^>]*hreflang="([^"]+)"[^>]*href="([^"]+)"/g)].map((x) => `${x[1]}=${x[2]}`).sort().join('|');
  const pgAlt = o.alts.map(([h, href]) => `${h}=${href}`).sort().join('|');
  if (smAlt !== pgAlt) ko(`sitemap : ${loc} : les xhtml:link ne sont pas les hreflang de la page`);
}
if (process.argv.includes('--live')) {
  const cibles = new Set([...info.values()].flatMap((o) => o.alts.map(([, h]) => h)));
  for (const u of cibles) { const r = await fetch(u, { method: 'HEAD', redirect: 'manual' }).catch(() => null); if (!r || r.status !== 200) ko(`live : ${u} répond ${r ? r.status : 'rien'}`); }
}
if (ecarts.length) { for (const e of ecarts.slice(0, 80)) console.error(`ÉCART ${e}`); console.error(`\n${ecarts.length} écart(s) canonical / hreflang / sitemap.`); process.exit(1); }
console.log(`OK    canonical et hreflang : ${info.size} pages, ${nLoc} adresses au sitemap, canonical auto-référencé, hreflang réciproques, x-default par groupe, sitemap = hreflang des pages.`);
