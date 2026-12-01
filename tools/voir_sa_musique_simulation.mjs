#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// voir_sa_musique_simulation.mjs — le moteur de « Voir sa musique » (assets/musique-chladni-moteur.js) rejoué SANS navigateur sur les sept morceaux
// du site, pour mesurer sa réactivité (prompt 328). Reprend les scripts de simulation du diagnostic du 1er décembre 2026 (sim.mjs, att.mjs, chain.mjs),
// réunis en un module : les morceaux sont décodés par ffmpeg (mono, 44 100 Hz, flottant 32 bits, 30 s, mis en cache dans le dossier temporaire).
//
// Ce que la simulation reproduit de la page : un pas de 33 ms ; l'analyseur de 8 192 points (bandes du son) et celui de 2 048 points (attaques) ; le
// lissage ; le détecteur d'attaques ; le pilote (mode image par défaut). Ce qu'elle approche : l'analyseur WebAudio applique une fenêtre de Blackman
// (α = 0,16) puis divise par N (spécification de AnalyserNode) ; c'est ce que fait `spectreDb` ici — un sinus de pleine échelle y vaut donc environ
// −13,5 dB, comme dans le navigateur. (Le script du diagnostic normalisait en « pleine échelle = 0 dB » avec une fenêtre de Hann : ses niveaux
// absolus étaient décalés d'environ 13 dB de ceux de la page ; ses comptes de changements à niveau normal sont les mêmes.)
//
// Usage : node tools/voir_sa_musique_simulation.mjs [--niveaux 0,-30,-50,-60] [--mode image|rythme|chemin] [--gain-auto] [--calme]
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import * as M from '../assets/musique-chladni-moteur.js';
import { CONFIG } from '../assets/musique-chladni-config.js';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const SR = 44100;
export const SECONDES = 30;
export const PAS = 0.033;
const HOP = Math.round(SR * PAS);

/** Les sept morceaux du site : { id, fichier }. */
export const MORCEAUX = CONFIG.morceaux.map((m) => ({ id: m.id, fichier: path.join(ROOT, m.fichier) }));

/** Décode un MP3 en Float32Array mono 44 100 Hz (30 s) avec ffmpeg ; mis en cache. Lève une erreur claire si ffmpeg manque. */
export function decoder(fichier) {
  const cache = path.join(os.tmpdir(), 'vsm-simulation'); fs.mkdirSync(cache, { recursive: true });
  const raw = path.join(cache, `${path.basename(fichier)}.${SR}.${SECONDES}.f32`);
  if (!fs.existsSync(raw)) {
    try { execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', fichier, '-t', String(SECONDES), '-ac', '1', '-ar', String(SR), '-f', 'f32le', raw]); }
    catch (e) { throw new Error(`ffmpeg est nécessaire pour décoder ${path.basename(fichier)} (${e.code || e.message}) : installer ffmpeg, ou fournir des fichiers .f32 dans ${cache}`); }
  }
  const b = fs.readFileSync(raw);
  return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length));
}

function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) {
    const a = -2 * Math.PI / len, wr = Math.cos(a), wi = Math.sin(a);
    for (let i = 0; i < n; i += len) { let cr = 1, ci = 0; for (let k = 0; k < len / 2; k++) { const u = i + k, v = i + k + len / 2; const tr = re[v] * cr - im[v] * ci, ti = re[v] * ci + im[v] * cr; re[v] = re[u] - tr; im[v] = im[u] - ti; re[u] += tr; im[u] += ti; const nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr; } }
  }
}
const fenetres = new Map();
const blackman = (N) => { if (!fenetres.has(N)) { const w = new Float64Array(N); for (let i = 0; i < N; i++) w[i] = 0.42 - 0.5 * Math.cos(2 * Math.PI * i / N) + 0.08 * Math.cos(4 * Math.PI * i / N); fenetres.set(N, w); } return fenetres.get(N); };

/** Le spectre en dB d'un bloc de N échantillons, comme `getFloatFrequencyData` (Blackman, division par N, pas de lissage temporel). */
export function spectreDb(x, debut, N, gain = 1) {
  const w = blackman(N), re = new Float64Array(N), im = new Float64Array(N);
  for (let i = 0; i < N; i++) re[i] = (x[debut + i] || 0) * gain * w[i];
  fft(re, im);
  const db = new Float32Array(N / 2);
  for (let i = 0; i < N / 2; i++) db[i] = 20 * Math.log10(Math.max(Math.hypot(re[i], im[i]) / N, 1e-12));
  return db;
}

let bloc12 = null;
/** Le bloc « tri » (corpus tricolore 12 × 12), préparé une fois. */
export function bloc() {
  if (!bloc12) bloc12 = M.preparerBloc(JSON.parse(fs.readFileSync(path.join(ROOT, 'data/musique-chladni-12.json'), 'utf8')), 'tri');
  return bloc12;
}

/**
 * Rejoue le moteur sur `x` (Float32Array) à un niveau donné.
 * @param {object} o  niveauDb (atténuation en dB, 0 = tel quel) ; mode ; calme ; lissage ; hysteresis ; tenueMin ; fondu ; sigma ; intervalleMin ;
 *                    gainAuto (booléen) : le gain automatique du moteur (M.creerGainAuto) ; gainDb : gain logiciel fixe ; vj : réglages du mode VJ
 * @returns {{changements:number, attaques:number, motifs:number, silence:number, images:number, temps:number}}
 */
export function simuler(x, o = {}) {
  const b = bloc(), C = CONFIG.moteur;
  const { niveauDb = 0, mode = 'image', calme = false, lissage = C.lissage, hysteresis = C.hysteresis, tenueMin = C.tenueMinImages, fondu = C.fonduSecondes,
    sigma = C.seuilAttaques, intervalleMin = C.intervalleMinSecondes, gainAuto = false, gainDb = 0, pulsation = 'attaque' } = o;
  const g0 = Math.pow(10, (niveauDb + gainDb) / 20);
  const pilote = M.creerPilote(b, { mode, hysteresis, tenueMin, fondu, calme, pulsation });
  const det = M.creerDetecteurAttaques({ sigma, intervalleMin: intervalleMin * (calme ? 3 : 1) });
  const auto = gainAuto && M.creerGainAuto ? M.creerGainAuto() : null;
  const lisse = new Float64Array(b.NS), motifs = new Set();
  let changements = 0, attaques = 0, silence = 0, images = 0, t = 0;
  for (let s = 0; s + 8192 <= x.length; s += HOP) {
    const g = auto ? g0 * auto.gain() : g0;
    const f8 = spectreDb(x, s, 8192, g), f2 = spectreDb(x, s + 8192 - 2048, 2048, g);
    const brut = M.bandesDuSon(f8, SR, { fref: b.fref, pente: true, shells: b.shells, loi: 'racine' });
    if (auto) auto.observer(brut, t);
    for (let k = 0; k < lisse.length; k++) lisse[k] = (1 - lissage) * lisse[k] + lissage * brut[k];
    t += PAS; images++;
    const att = det.traiter(f2, SR, t).attaque; if (att) attaques++;
    const seuil = auto && auto.seuil ? auto.seuil() : undefined;
    if (!M.vecteurAudio(lisse, b, seuil)) silence++;
    const r = pilote.pas({ v: lisse, attaque: att, t, seuil });
    if (r.change) changements++; motifs.add(r.motif);
  }
  return { changements, attaques, motifs: motifs.size, silence, images, temps: t };
}

// ---------- ligne de commande ----------
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const arg = (n, d) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : d; };
  const niveaux = arg('--niveaux', '0,-30,-50,-60').split(',').map(Number);
  const mode = arg('--mode', 'image'), gainAuto = process.argv.includes('--gain-auto'), calme = process.argv.includes('--calme');
  console.log(`mode ${mode}${gainAuto ? ', gain automatique' : ''}${calme ? ', calme' : ''} ; changements de motif / attaques en ${SECONDES} s`);
  console.log(['morceau', ...niveaux.map((n) => `${n} dB`)].join('\t'));
  for (const m of MORCEAUX) {
    const x = decoder(m.fichier);
    console.log([m.id, ...niveaux.map((n) => { const r = simuler(x, { niveauDb: n, mode, gainAuto, calme }); return `${r.changements}/${r.attaques}`; })].join('\t'));
  }
}
