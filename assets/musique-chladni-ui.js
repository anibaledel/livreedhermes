// musique-chladni-ui.js — La Livrée d'Hermès
// © Anibal Edelberto Amiot 2026 — AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
//
// L'interface de « Voir sa musique » (musique-chladni.html), d'après la maquette validée par
// l'auteur : deux fenêtres (Validé / Essai) alimentées par UNE seule analyse du son, six en-têtes
// dont chaque clic déroule un panneau de choix (survol = aperçu dans l'essai), pavage 2 × 2 par
// translation. Elle relie le moteur (musique-chladni-moteur.js, sans DOM) au navigateur : sources
// audio, canevas, enregistrement, plein écran, fenêtre de projection.
// Aucune phrase ici (tout est dans musique-chladni-textes.js), aucun réglage de fonctionnalité
// (tout est dans musique-chladni-config.js), aucune couleur recopiée (assets/couleurs.js).
// La page n'envoie RIEN : fichier, micro et audio capturé restent dans le navigateur.
import * as M from './musique-chladni-moteur.js?v=95dd5bd27c';
import { CONFIG } from './musique-chladni-config.js?v=a6669de28c';
import { texte as T } from './musique-chladni-textes.js?v=28da570783';
import { PALETTES, ENCRE, CREME, GRIS } from './couleurs.js?v=cb5c62137d';
import { chargerCollection, rasteriser, APLAT } from './bicolore-fonds.js?v=c2addde38c';
import { fondsAffiches } from './fonds-affiches.js';
import { groupesDe } from './fonds-groupes.js';
import { monterSemaine } from './musique-chladni-semaine.js?v=630f824c20';

const $ = (id) => document.getElementById(id);
const el = (tag, attrs = {}, ...enfants) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) { if (k === 'class') e.className = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v); }
  for (const c of enfants.flat()) if (c != null) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
};
const RACINE = new URL('../', import.meta.url); // la page peut vivre dans un sous-dossier (en/see-your-music/) : les fichiers se lisent depuis la racine du site
const lJson = (u) => fetch(new URL(u, RACINE)).then((r) => { if (!r.ok) throw new Error(`${u} : ${r.status}`); return r.json(); });
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const hex = (a) => '#' + a.map((v) => Math.round(v).toString(16).padStart(2, '0')).join('');
const MQ_CALME = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
const lsLire = (k) => { try { return localStorage.getItem(k); } catch { return null; } }; // stockage absent ou refusé : la page marche sans
const lsEcrire = (k, v) => { try { localStorage.setItem(k, v); } catch { /* sans stockage */ } };
const C = CONFIG.moteur;

// ---------- l'état ----------
const S = {
  donnees: null, fondsProposes: ['P'], groupes: [{ groupe: 'aplat', codes: ['P'], defaut: 'P' }], fondsDef: new Map([['P', APLAT]]), blocs: new Map(), jb: {}, charges: {}, defs: null, tailles: {}, profils: new Map(), constructions: 0, coll: null, bandes: new Map(),
  tSim: 0, teinte: 200, acc: 0, fps: 0, source: null, etat: '',
  seuil: C.seuilAttaques, intervalle: C.intervalleMinSecondes, lissage: C.lissage, pente: C.penteDesGraves,
  calmeUtil: lsLire('vm-calme') === '1', figure: 'motif', gainMicroDb: 0, gainAuto: true, reactivite: 0.5, hysteresis: C.hysteresis, tenueMin: C.tenueMinImages, fondu: C.fonduSecondes, vj: false, seuilSilence: M.SEUIL_ENERGIE, niveau: 0, nbAttaques: 0, tAttaqueMs: -1e9, cc: null, loi: M.LOIS.RACINE, cPlaque: C.cPlaque, pulsation: M.PULSATIONS.ATTAQUE, pause: false, signature: CONFIG.enregistrement.signature,
  perso: { ink: rgb(ENCRE), bg: rgb(CREME) }, tuileEssai: C.tuileFenetre, lent: 0, resReduite: false, ia: false,
  mode: 'simple', enPause: false, pauseCache: false, figureFixe: MQ_CALME.matches, animer: MQ_CALME.matches && lsLire('vm-animer') === '1', // « Animer la figure » : un clic explicite, mémorisé
};
const DIR = 'data/musique-chladni/';
const estTri = (col) => col === 'tri' || col === 'q4'; // les collections tricolores : « tri » (512 grilles du corpus) et « q4 » (256 formes à quatre axes) ; les autres sont bicolores
const FMT_DE = {}; for (const o of CONFIG.ordres) for (const c of o.collections) FMT_DE[c] = o.ordre;
const ordresProposes = () => CONFIG.ordres.filter((o) => CONFIG.ordresProposes.includes(o.ordre)); // l'interface ne propose que ceux-là (voir CONFIG.ordresProposes)
const colDefaut = (fmt) => CONFIG.ordres.find((o) => o.ordre === fmt).collections.find((c) => CONFIG.collections[c]);
const CFG0 = { mode: 'image', fmt: 12, col: 'tri', view: 'signes', fond: 'P', pal: 'creme' }; // le fond par défaut : Aplat (prompt 220)
const bloc = (c) => S.blocs.get(c.col) || null;
const profilDe = (b) => { if (!S.profils.has(b.profil)) S.profils.set(b.profil, { shells: b.shells, fref: b.fref, lisse: new Float64Array(b.NS) }); return S.profils.get(b.profil); };
let valCfg = { ...CFG0 }, esel = { ...CFG0 };
const A = { auto: M.creerGainAuto(), couche: M.creerCoucheContinue(), gainAnalyse: null, ctx: null, an8: null, an2: null, entree: null, sortie: null, dest: null, el: null, srcEl: null, srcNode: null, flux: null, essai: null, wake: null, url: null };
// Le mode « réduire les changements rapides » : seul le choix de l'utilisateur (case cochée) le met ; la préférence du système fige la figure jusqu'au clic « Animer »,
// et après ce clic la figure bouge à vitesse normale. Ni l'un ni l'autre ne coche la case à la place de l'utilisateur.
const calmeEffectif = () => S.calmeUtil || (MQ_CALME.matches && !S.animer);
const plafondChangements = () => (S.vj && (enPleinEcran || (projection && !projection.win.closed)) ? M.REGLAGES_VJ.maxChangementsParSeconde : Infinity); // sécurité photosensible du mode VJ
let detecteur = null, valide = null, essaiF = null, rec = null, projection = null, enPleinEcran = false, minuteurScene = 0, dernierMs = 0, dernierInfo = -1;
const f8 = new Float32Array(4096), f2 = new Float32Array(1024);

// ---------- couleurs ----------
const hsl = (h, s, l) => { h /= 360; const f = (n) => { const k = (n + h * 12) % 12, a = s * Math.min(l, 1 - l); return l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)); }; return [f(0), f(8), f(4)].map((x) => Math.round(x * 255)); };
const PALETTES_PAGE = ['creme', 'monochrome', ...(CONFIG.couleursPerso ? ['perso'] : []), ...(CONFIG.teinteSuitLeSon ? ['son'] : [])];
function couleurs(c) { // [encre, fond, milieu?] en RGB
  if (c.pal === 'perso') return [S.perso.ink, S.perso.bg];
  if (c.pal === 'son') { const h = Math.round(S.teinte / 3) * 3; return [hsl(h, 0.6, 0.22), hsl(h, 0.4, 0.9)]; }
  const p = PALETTES[c.pal]; return c.pal === 'creme' ? [rgb(p[1]), rgb(p[0]), rgb(GRIS)] : [rgb(p[1]), rgb(p[0])]; // clair = bit 0 = fond ; encre = bit 1
}
const paletteCle = (c) => couleurs(c).map((x) => (x ? x.join(',') : '')).join('|');

// ---------- les données ----------
function construire(col) { // un bloc de structure : spectres du fichier, voisins et chaîne calculés dans la collection
  const o = FMT_DE[col], def = M.definirCollections(o, S.defs).find((d) => d.id === col);
  const b = M.preparerBlocStructure(S.jb[o], { id: col, indices: def.indices }); S.constructions++;
  const e = M.controlerBloc(b); if (e.length) throw new Error(e.join(' ; '));
  S.blocs.set(col, b); return b;
}
function chargerOrdre(o) { // 18 et 30 : à la demande, au premier choix du format
  if (!S.charges[o]) S.charges[o] = S.jb[o] ? Promise.resolve() : lJson(`${DIR}bloc-${o}-structure.json`).then((j) => { S.jb[o] = j; });
  return S.charges[o];
}
async function assurer(c) { if (S.blocs.has(c.col)) return; const o = FMT_DE[c.col]; if (!S.jb[o]) { message(T('chargementOrdre', { n: o })); await chargerOrdre(o); message(''); } if (!S.blocs.has(c.col)) construire(c.col); }
async function charger() {
  const [donnees, jColl, jCalc, jb12, c1830, sym12, centrale12, exclus12, jDemi, jEchange, jQ4, jCorpus] = await Promise.all([lJson('data/musique-chladni-12.json'), lJson('data/fonds/collection-v1.json'), lJson('data/fonds/collection-v1.calculs.json'), lJson(`${DIR}bloc-12-structure.json`), lJson(`${DIR}collections-18-30.json`), lJson(`${DIR}sym12-indices.json`), lJson(`${DIR}centrale12-indices.json`), lJson(`${DIR}exclus-demi-decalage-12.json`), lJson('data/fonds/demi-periode.json'), lJson('data/fonds/fonds-echange.json'), lJson('data/formes-quatre-axes-288.json'), lJson('data/corpus-256.json')]);
  // la table des numéros du Livre des Mutations (King Wen) par mot de six bits n : une fonction de n seul (contrôlé sur les 256 entrées du corpus, aucun conflit)
  S.kw = new Map(); for (const e of jCorpus.entrees) for (const f of e.familles) S.kw.set(e.n_site_par_famille[f], e.kingwen_par_famille[f]);
  // les fonds PROPOSÉS : ceux que lit aussi la nouvelle interface (data/fonds/demi-periode.json, « proposes », puis « hors_critere » : Trois bandes et Bande centrale, marquées) ; les autres codes restent dans le moteur et les tests, jamais offerts
  S.fondsProposes = fondsAffiches(jDemi); S.fondsDef = new Map([['P', APLAT], ...jEchange.fonds.map((f) => [f.id, f])]);
  S.groupes = groupesDe(S.fondsProposes, jEchange.fonds); // Aplat, Triangles, Bandes ; « Bandes » offre plusieurs variantes quand plusieurs sont proposées (prompt 225)
  for (const id of S.fondsProposes) if (!S.fondsDef.has(id)) throw new Error(T('bandeManque', { id: nomFond(id) }));
  S.donnees = donnees; S.coll = chargerCollection(jColl, { calculs: jCalc }); S.jb[12] = jb12; S.defs = { collections1830: c1830, sym12, centrale12, exclus12 }; S.charges[12] = Promise.resolve();
  const tri = M.preparerBloc(donnees, 'tri'), e = M.controlerBloc(tri); if (e.length) throw new Error(e.join(' ; '));
  S.blocs.set('tri', tri);
  S.triParGrille = new Map(); for (let j = 0; j < tri.n; j++) { let g = ''; for (let i = 0; i < 144; i++) g += 'MOV'[tri.cls[j * 144 + i]]; S.triParGrille.set(g, j); } // la grille (V, O, M) de chaque ligne tricolore
  for (const col of ['bi', 'ce']) construire(col);
  // « Formes à quatre axes » : les 256 formes de data/formes-quatre-axes-288.json qui ne sont pas dans le corpus, un bloc tricolore calculé ici (spectre à trois teintes), voisins et chaîne compris
  const q4 = M.blocDeGrilles('q4', 'q4', jQ4.formes.filter((f) => !f.corpus)), eq4 = M.controlerBloc(q4); if (eq4.length) throw new Error(eq4.join(' ; '));
  S.blocs.set('q4', q4); S.tailles.q4 = q4.n;
  for (const o of CONFIG.ordres) for (const d of M.definirCollections(o.ordre, S.defs)) S.tailles[d.id] = d.indices.length;
  S.tailles.tri = tri.n;
}
// le nom visible d'un fond : celui de son groupe, suivi de sa variante quand le groupe en offre plusieurs (« Bandes · Bande centrale ») ; jamais le code
function nomFond(id) {
  const g = S.groupes.find((x) => x.codes.includes(id)) || S.groupes[0], nom = T('fondGroupes')[g.groupe];
  return g.codes.length > 1 ? `${nom} · ${T('fondVariantes')[id]}` : nom;
}
function etats(id) { // les deux états d'une case : le fond proposé, et le même fond aux couleurs échangées (mode « échange » : c'est ce qui lui fait tenir la demi-période)
  if (!S.bandes.has(id)) {
    const f = S.fondsDef.get(id), encre = (v) => Uint8Array.from(rasteriser(f, v, 60), (x) => (x === 1 ? 1 : 0));
    S.bandes.set(id, { R: 60, a1: encre(0), a0: encre(1) });
  }
  return S.bandes.get(id);
}

// ---------- les tuiles (un motif, une vue, des couleurs) ----------
const cacheTuiles = new Map();
function tuile(col, j, vue, fond, c, T) {
  const bl = S.blocs.get(col), pal = couleurs(c), pr = profilDe(bl), sonCle = S.figure !== 'motif' && vue !== 'pavage' ? `|${S.figure}:${pr.sonCle || ''}` : ''; // option « figure du son » : jamais en pavage
  const cle = `${T}|${col}|${j}|${vue}|${vue === 'pavage' && !estTri(col) ? fond : ''}|${paletteCle(c)}${sonCle}`;
  let t = cacheTuiles.get(cle); if (t) { cacheTuiles.delete(cle); cacheTuiles.set(cle, t); return t; } // LRU
  const A8 = new Uint8Array(T * T);
  if (vue === 'pavage') { if (estTri(col)) M.masqueTricolore(bl, j, T, A8); else M.masqueBicolore(bl, j, etats(fond), T, A8); }
  else if (!sonCle) M.figure(M.champ(bl, j), bl.grid, T, vue, A8);
  else { // « du son » : la somme des ondes de chaque cercle, pondérées par le vecteur du son ; « écart » : où elle diffère de la figure du motif
    M.figureDuSon(pr.sonV, bl.shells, bl.grid, T, vue, A8);
    if (S.figure === 'ecart') { const m = new Uint8Array(T * T); M.figure(M.champ(bl, j), bl.grid, T, vue, m); M.ecartDeFigures(m, A8, A8); }
  }
  t = document.createElement('canvas'); t.width = t.height = T;
  const x = t.getContext('2d'), im = x.createImageData(T, T), d = im.data, [ink, bg, mid] = pal, tri3 = estTri(col) && vue === 'pavage' && mid;
  for (let i = 0; i < T * T; i++) {
    let r, g, b; const a = A8[i];
    if (tri3) { const q = a === 255 ? ink : a === 128 ? mid : bg; [r, g, b] = q; }
    else { const k = a / 255; r = bg[0] + (ink[0] - bg[0]) * k; g = bg[1] + (ink[1] - bg[1]) * k; b = bg[2] + (ink[2] - bg[2]) * k; }
    d[i * 4] = r; d[i * 4 + 1] = g; d[i * 4 + 2] = b; d[i * 4 + 3] = 255;
  }
  x.putImageData(im, 0, 0); cacheTuiles.set(cle, t); if (cacheTuiles.size > 120) cacheTuiles.delete(cacheTuiles.keys().next().value);
  return t;
}
// Combien de tuiles par côté dans une fenêtre : la fenêtre montre 2 × l'ordre cases de large (équilibre
// « 4 blocs de 12, de 18, de 30 » voulu par l'auteur) — 24 cases à l'ordre 12 (2 × 2 tuiles de 12 × 12),
// 36 à l'ordre 18 et 60 à l'ordre 30 (UNE tuile de 36 × 36, de 60 × 60 : un décalage de 18 ou de 30 cases
// donne l'image inversée, ce ne sont pas quatre copies).
const tuilesParCote = (fmt) => Math.max(1, (CONFIG.pavage * fmt) / M.GRILLE[fmt]);
// Le pavage par translation (jamais de miroir) : tuiles de `s` points (par défaut le cadre / le nombre de tuiles), centré, qui remplit tout le cadre.
function pavage(ctx, W, H, t, alpha, fmt = 12, s = Math.min(W, H) / tuilesParCote(fmt)) {
  const ox = (W - s * Math.ceil(W / s)) / 2, oy = (H - s * Math.ceil(H / s)) / 2;
  ctx.globalAlpha = alpha; for (let y = oy; y < H - 0.01; y += s) for (let x = ox; x < W - 0.01; x += s) ctx.drawImage(t, x, y, s, s); ctx.globalAlpha = 1;
}

// ---------- une fenêtre : sa configuration, son pilote, son rendu ----------
class Fenetre {
  constructor(cv, cap) { this.cv = cv; this.ctx = cv.getContext('2d'); this.cap = cap; this.cfg = null; this.p = null; this.dernier = { motif: 0, ancien: -1, fondu: 1, score: 0 }; }
  options() { return { mode: this.cfg.mode, hysteresis: S.hysteresis, tenueMin: S.tenueMin, fondu: S.fondu, calme: calmeEffectif(), maxChangementsParSeconde: plafondChangements(), pulsation: S.pulsation, facteurOctave: S.loi === M.LOIS.PLAQUE ? 2 : 4, fenetreImage: C.fenetreImageSecondes }; }
  setCfg(c) {
    const ancienne = this.cfg; this.cfg = { ...c };
    if (!this.p || !ancienne || ancienne.col !== c.col) { this.p = M.creerPilote(S.blocs.get(c.col), this.options()); this.dernier = { motif: 0, ancien: -1, fondu: 1, score: 0 }; }
    else this.p.reglages(this.options());
    const colInfo = T('collections')[c.col], vue = T('vues')[c.view][0], variante = !estTri(c.col) && c.view === 'pavage' ? ` · ${nomFond(c.fond)}` : '';
    this.cap.textContent = T('legendeFenetre', { mode: T('modes')[c.mode][0], collection: colInfo[0], vue, fond: variante, palette: T('palettes')[c.pal][0] });
  }
  reglages() { if (this.p) this.p.reglages(this.options()); }
  pas(attaque) { if (!S.pause) this.dernier = this.p.pas({ v: profilDe(S.blocs.get(this.cfg.col)).lisse, attaque, t: S.tSim, seuil: S.seuilSilence }); }
  peindre(ctx = this.ctx, W = this.cv.width, H = this.cv.height, T = C.tuileFenetre, s) {
    const c = this.cfg, pal = couleurs(c), d = this.dernier, cc = S.vj && S.source && !calmeEffectif() ? S.cc : null; // la couche continue du mode VJ (échelle, rotation, teinte, luminosité)
    ctx.fillStyle = hex(pal[1]); ctx.fillRect(0, 0, W, H);
    if (cc) { ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(cc.rotation); const e = 1.08 * cc.echelle; ctx.scale(e, e); ctx.translate(-W / 2, -H / 2); if (ctx.filter !== undefined) ctx.filter = `hue-rotate(${Math.round(cc.teinte)}deg)`; } // 1,08 : la rotation ne laisse pas de coin vide
    if (d.fondu < 1 && d.ancien >= 0) { pavage(ctx, W, H, tuile(c.col, d.ancien, c.view, c.fond, c, T), 1, c.fmt, s); pavage(ctx, W, H, tuile(c.col, d.motif, c.view, c.fond, c, T), d.fondu, c.fmt, s); }
    else pavage(ctx, W, H, tuile(c.col, d.motif, c.view, c.fond, c, T), 1, c.fmt, s);
    if (cc) { ctx.restore(); if (cc.luminosite > 0.005) { ctx.fillStyle = `rgba(255,255,255,${cc.luminosite.toFixed(3)})`; ctx.fillRect(0, 0, W, H); } } // impulsion de luminosité : 3 par seconde au plus, jamais plus de 20 % d'opacité
  }
}

// ---------- l'analyse du son : UNE seule, pour les deux fenêtres ----------
/** Le vecteur du son de l'option « figure du son » : normalisé, arrondi à 16 niveaux (la clé du cache des tuiles ne change que si la figure change). */
function vecteurDuSon(pr) {
  let mx = 0; for (const x of pr.lisse) if (x > mx) mx = x;
  pr.sonT = S.tSim; pr.sonV = Float64Array.from(pr.lisse, (x) => (mx > 1e-9 ? Math.round(x / mx * 15) / 15 : 0)); pr.sonCle = mx > 1e-9 ? pr.sonV.join(',') : 'silence';
}
function analyser() {
  A.an8.getFloatFrequencyData(f8); A.an2.getFloatFrequencyData(f2);
  const sr = A.ctx.sampleRate, vus = new Set(); let premier = null;
  for (const f of [valide, essaiF]) { // une analyse du son, un vecteur par profil de coquilles (fref et cercles K) utilisé par une fenêtre
    const pr = profilDe(S.blocs.get(f.cfg.col)); if (vus.has(pr)) continue; vus.add(pr);
    const brut = M.bandesDuSon(f8, sr, { fref: pr.fref, pente: S.pente, shells: pr.shells, loi: S.loi, c: S.cPlaque });
    if (!premier) premier = { brut, pr };
    for (let k = 0; k < pr.lisse.length; k++) pr.lisse[k] = (1 - S.lissage) * pr.lisse[k] + S.lissage * brut[k];
    if (S.figure !== 'motif' && S.tSim - (pr.sonT ?? -1) >= 0.1) vecteurDuSon(pr); // l'option « figure du son » : 10 figures par seconde au plus
  }
  if (valCfg.pal === 'son' || esel.pal === 'son') S.teinte = M.suivreTeinte(f8, sr, S.teinte);
  niveauEntree(premier);
  if (S.vj && premier) S.cc = A.couche.pas(premier.pr.lisse, S.tSim);
  const att = detecteur.traiter(f2, sr, S.tSim).attaque;
  if (att) { S.nbAttaques++; S.tAttaqueMs = performance.now(); }
  return att;
}
// Le niveau d'entrée (prompt 328) : la norme des bandes lissées (celle que compare le seuil de silence), le gain logiciel avant l'analyse (curseur « Gain du micro » et gain
// automatique : micro et périphériques seulement, jamais les morceaux ni les fichiers) et le seuil de silence, relatif au bruit de fond appris quand le gain automatique est actif.
function niveauEntree(p) {
  const micro = S.source === 'micro' || S.source === 'entree', auto = micro && S.gainAuto;
  if (p) { S.niveau = M.normeDuSon(p.pr.lisse); if (auto) A.auto.observer(p.brut); }
  S.seuilSilence = auto ? A.auto.seuil() : M.SEUIL_ENERGIE;
  const g = (micro ? Math.pow(10, S.gainMicroDb / 20) : 1) * (auto ? A.auto.gain() : 1);
  if (A.gainAnalyse) A.gainAnalyse.gain.setTargetAtTime(g, A.ctx.currentTime, 0.02);
}

// ---------- la boucle ----------
function boucle(ms) {
  requestAnimationFrame(boucle);
  const dt = Math.min(100, ms - dernierMs); dernierMs = ms;
  S.acc = Math.min(100, S.acc + dt); // borné : un onglet resté en arrière-plan ne rejoue pas des secondes
  const fige = S.figureFixe && !S.animer; // « réduire les animations » : la figure reste fixe tant que l'utilisateur ne la lance pas
  const actif = A.ctx && S.source && A.ctx.state === 'running' && !document.hidden && !S.enPause && !fige;
  if (actif) { let pas = 0; while (S.acc >= 33 && pas < 3) { S.acc -= 33; pas++; S.tSim += 0.033; const att = analyser(); valide.pas(att); essaiF.pas(att); } }
  else S.acc = 0;
  if (valide.dernier.fondu < 1) { valide.dernier.fondu = Math.min(1, valide.dernier.fondu + dt / 1000 / (S.fondu * (calmeEffectif() ? 3 : 1))); }
  if (essaiF.dernier.fondu < 1) { essaiF.dernier.fondu = Math.min(1, essaiF.dernier.fondu + dt / 1000 / (S.fondu * (calmeEffectif() ? 3 : 1))); }
  S.fps = S.fps ? S.fps * 0.92 + (1000 / Math.max(1, dt)) * 0.08 : 1000 / Math.max(1, dt);
  valide.peindre(); essaiF.peindre(undefined, undefined, undefined, S.tuileEssai);
  if (enPleinEcran) { const pc = $('vmPleinToile'); valide.peindre(pc.getContext('2d'), pc.width, pc.height, C.tuilePleinEcran, tuilePleinEcran(pc)); }
  if (projection && !projection.win.closed) { const c = projection.canvas; if (c.width !== 720) c.width = c.height = 720; valide.peindre(c.getContext('2d'), 720, 720, C.tuileFenetre); }
  if (rec) composer();
  clignotementAttaque();
  if (Math.floor(ms / 500) !== dernierInfo) { dernierInfo = Math.floor(ms / 500); valide.reglages(); essaiF.reglages(); majInfo(); majEtat(); adapter(); if (esel.pal === 'son' || valCfg.pal === 'son') dessinerMiniatures(); }
}
function adapter() { // 30 images/s d'abord : on baisse la résolution de l'essai, pas la cadence
  const lent = S.source && S.fps < C.imagesParSeconde * 0.8; S.lent = lent ? S.lent + 1 : 0;
  if (S.lent >= 6 && S.tuileEssai > 180) { S.tuileEssai = Math.max(180, Math.round(S.tuileEssai * 0.75)); S.resReduite = true; S.lent = 0; }
}
// ---------- la lecture en clés (option, ordre 12) : un panneau replié, affichage seul ----------
let clesModule = null, clesAffiche = '';
async function majCles() {
  const d = $('vmCles'); if (!d || !CONFIG.options.lectureEnCles) return;
  d.hidden = valCfg.fmt !== 12; if (d.hidden || !d.open) return;
  const j = valide.dernier.motif, cle = `${valCfg.col}|${j}`; if (cle === clesAffiche) return; clesAffiche = cle;
  clesModule ||= await import('./cles-axes.js?v=93c542646f');
  const b = S.blocs.get(valCfg.col), l = clesModule.lectureEnCles(b, j), nom = (c) => `${T('clesNatures')[c.nature]} ${c.e > 0 ? '+' : ''}${String(c.e).replace('.', ',').replace('-', '−')}`;
  $('vmClesCorps').replaceChildren(el('p', { class: 'vm-aide' }, T('clesAide')), el('p', { class: 'vm-aide' }, T('clesMotif', { i: j + 1, n: b.n, collection: T('collections')[valCfg.col][0] })),
    ...l.figures.map((f) => el('div', { class: 'vm-ligne' }, el('b', {}, T('clesFigure')[f.nom]), ' : ', f.cles ? (f.cles.length ? T('clesActives', { n: f.cles.length, liste: f.cles.map(nom).join(' ; ') }) + (f.complement ? T('clesComplement') : '') : T('clesAucune')) : T('clesHors'))));
}
// ---------- « Pour comprendre » (option) : deux vues pédagogiques, aucun lien avec le son ----------
let comprendreMonte = false;
function peindrePM(cv, F, { signes = false } = {}) { // F : champ de −1 à 1 (Float32Array ou Int8Array), T × T
  const T = cv.width, x = cv.getContext('2d'), im = x.createImageData(T, T), [ink, bg] = couleurs(valCfg), d = im.data;
  for (let i = 0; i < T * T; i++) {
    const v = F[i], k = signes ? (v > 0 ? 1 : 0) : Math.abs(v) < 0.07 ? 1 : 0, o = i * 4, c = signes ? (k ? ink : bg) : (k ? ink : bg);
    d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
  }
  x.putImageData(im, 0, 0);
}
function monterComprendre() {
  if (comprendreMonte) return; comprendreMonte = true;
  const toile = (id, alt, t = 240) => el('canvas', { id, width: t, height: t, role: 'img', 'aria-label': alt, style: 'max-width:100%;height:auto;border:1px solid currentColor' });
  const paire = () => { const s = Number($('vmPaireS').value), F = M.pairesDegenerees(240, s, 4); // signes en aplat, ligne nodale par-dessus
    const cv = $('vmPaireToile'), x = cv.getContext('2d'), im = x.createImageData(240, 240), [ink, bg] = couleurs(valCfg), d = im.data;
    for (let i = 0; i < 240 * 240; i++) { const v = F[i], nod = Math.abs(v) < 0.07, c = nod ? ink : v > 0 ? [Math.round((ink[0] + bg[0] * 3) / 4), Math.round((ink[1] + bg[1] * 3) / 4), Math.round((ink[2] + bg[2] * 3) / 4)] : bg, o = i * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255; }
    x.putImageData(im, 0, 0); $('vmPaireVal').textContent = s.toFixed(2); };
  const moire = () => { const ang = Number($('vmMoireAngle').value), per = Number($('vmMoirePer').value) / 100, T = 240, P = 20;
    const A = M.reseauPM(T, P, 0), B = M.reseauPM(T, P * per, ang * Math.PI / 180);
    peindrePM($('vmMoireA'), A, { signes: true }); peindrePM($('vmMoireB'), B, { signes: true }); peindrePM($('vmMoireP'), M.produitXnor(A, B), { signes: true });
    $('vmMoireAngleVal').textContent = ang.toFixed(1); $('vmMoirePerVal').textContent = Math.round(per * 100); };
  const rg = (id, min, max, pas, v, f) => el('input', { type: 'range', id, min, max, step: pas, value: v, oninput: f });
  $('vmComprendreCorps').replaceChildren(
    el('p', { class: 'vm-aide' }, T('comprendreAide')),
    el('h3', {}, T('paireTitre')), el('p', { class: 'vm-aide' }, T('paireAide')),
    el('div', { class: 'vm-ligne' }, el('label', { for: 'vmPaireS' }, T('paireMelange')), rg('vmPaireS', -1, 1, 0.05, 1, paire), el('output', { id: 'vmPaireVal', for: 'vmPaireS' }, '1.00')),
    toile('vmPaireToile', T('paireAlt')),
    el('h3', {}, T('moireTitre')), el('p', { class: 'vm-aide' }, T('moireAide')),
    el('div', { class: 'vm-ligne' }, el('label', { for: 'vmMoireAngle' }, T('moireAngle')), rg('vmMoireAngle', 0, 20, 0.5, 4, moire), el('output', { id: 'vmMoireAngleVal', for: 'vmMoireAngle' }, '4.0')),
    el('div', { class: 'vm-ligne' }, el('label', { for: 'vmMoirePer' }, T('moirePeriode')), rg('vmMoirePer', 90, 115, 1, 100, moire), el('output', { id: 'vmMoirePerVal', for: 'vmMoirePer' }, '100')),
    el('div', { class: 'vm-ligne', style: 'display:flex;gap:.6rem;flex-wrap:wrap' }, el('figure', { style: 'margin:0' }, toile('vmMoireA', T('moireA'), 240), el('figcaption', {}, T('moireA'))), el('figure', { style: 'margin:0' }, toile('vmMoireB', T('moireB'), 240), el('figcaption', {}, T('moireB'))), el('figure', { style: 'margin:0' }, toile('vmMoireP', T('moireAlt'), 240), el('figcaption', {}, T('moireProduit')))));
  paire(); moire();
}
/**
 * La fiche calculée du motif (comme la nouvelle interface, prompt 250) : son complément (le partenaire du demi-décalage : n → 63 − n, même forme) et son code à 9 bits
 * [phase du yang | yin présent | couple (0 : D, 1 : P) | n sur six bits]. Tout vient de la ligne du motif dans data/musique-chladni-12.json (« meta » : famille, couple, n) et de la
 * table King Wen du corpus ; une collection bicolore lit la ligne de sa grille tricolore (« triIndex »). Les formes à quatre axes n'ont pas de mot de six bits : leur fiche le dit. Ailleurs : rien.
 */
function chargerRef12() { // 150 Ko, lus au premier besoin : la grille de chacun des 272 motifs lisibles, pour retrouver sa ligne tricolore
  if (S.ref12) return; S.ref12 = 'en cours';
  lJson(`${DIR}reference-12-lecture-3-octobre.json`).then((r) => { S.ref12 = r; majInfo(); }).catch(() => { S.ref12 = null; });
}
function triDe(col, j) { // l'indice de la ligne tricolore du motif j de la collection `col`
  if (col === 'tri') return j;
  const bloc = S.blocs.get(col); if (!bloc || !bloc.source || bloc.ordre !== 12) return null;
  if (!Array.isArray(S.ref12)) { chargerRef12(); return null; }
  return S.triParGrille.get(S.ref12[bloc.source[j]].grid) ?? null;
}
function ficheDe(col, j) {
  if (col === 'q4') return T('ficheEtendue');
  const bloc = S.blocs.get(col), t = triDe(col, j);
  if (t == null || !(bloc && bloc.ordre === 12)) return '';
  const [fam, a, , n] = S.donnees.collections.find((c) => c.id === 'tri').meta[t], nc = 63 - n;
  const code = `${/yang_mut$/.test(fam) ? 1 : 0}${/^par/.test(fam) ? 1 : 0}${a === 'yin' ? 1 : 0}${n.toString(2).padStart(6, '0')}`;
  return T('fiche', { kwc: S.kw.get(nc), nc, code });
}
function majInfo() {
  const j = valide.dernier.motif, n = S.blocs.get(valCfg.col).n, p = [S.etat || T('etatDepart')];
  if (S.source) { p.push(T('infoMotif', { i: j + 1, n })); p.push(T('infoImages', { fps: S.fps.toFixed(0) })); }
  if (S.resReduite) p.push(T('infoResolution'));
  $('vmInfo').textContent = p.join(' · ');
  const libelleMotif = `${T('collections')[valCfg.col][0]} · ${T('infoMotif', { i: j + 1, n })}`, nom = $('vmNomMotif'), fiche = ficheDe(valCfg.col, j);
  if (nom) nom.textContent = `${libelleMotif}${fiche ? ` · ${fiche}` : ''}${S.figureFixe && !S.animer ? ` · ${T('figureFixeAide')}` : ''}`;
  // le canvas est une image pour les technologies d'assistance : son nom suit le motif retenu
  const cv = $('vmValideToile'), aria = T('figureAria', { nom: libelleMotif }); if (cv && cv.getAttribute('aria-label') !== aria) cv.setAttribute('aria-label', aria);
  majCles();
  const pu = valide.p.pulsation(), sel = $('vmPulsation'), aide = $('vmAidePulsation');
  if (sel) for (const o of sel.options) o.disabled = o.value !== M.PULSATIONS.ATTAQUE && !pu.regulier;
  if (!pu.regulier && S.pulsation !== M.PULSATIONS.ATTAQUE) { S.pulsation = M.PULSATIONS.ATTAQUE; if (sel) sel.value = S.pulsation; valide.reglages(); essaiF.reglages(); }
  if (aide) aide.textContent = `${T('pulsationAide')} ${pu.regulier ? T('pulsationDetectee', { bpm: Math.round(pu.bpm) }) : T('pulsationAucune')}`;
}
function message(t, bon = false) { const e = $('vmMessage'); e.textContent = t || ''; e.dataset.etat = t ? (bon ? 'ok' : 'erreur') : ''; delete e.dataset.audio; }
function messageAudio(t) { message(t); if (t) $('vmMessage').dataset.audio = '1'; } // un message sur l'état du son : il s'efface quand le son revient
// Le grand bouton : « Écouter » à l'arrêt ou en pause (et quand le système a interrompu le son), « Pause » pendant la lecture.
// Le texte change (pas d'aria-pressed en plus : « Pause, enfoncé » dirait deux fois la même chose).
function majBouton() {
  const b = $('vmLecture'); if (!b) return;
  const joue = S.source && !S.enPause && !(A.ctx && A.ctx.state !== 'running');
  b.textContent = T(joue ? 'pause' : 'ecouter');
}

// ---------- l'audio ----------
async function audioPret() {
  if (A.ctx) { await A.ctx.resume(); return; }
  A.ctx = new (window.AudioContext || window.webkitAudioContext)();
  A.an8 = A.ctx.createAnalyser(); A.an8.fftSize = 8192; A.an8.smoothingTimeConstant = 0; A.an8.minDecibels = -110;
  A.an2 = A.ctx.createAnalyser(); A.an2.fftSize = 2048; A.an2.smoothingTimeConstant = 0; A.an2.minDecibels = -110;
  A.entree = A.ctx.createGain(); A.sortie = A.ctx.createGain(); A.dest = A.ctx.createMediaStreamDestination();
  A.gainAnalyse = A.ctx.createGain(); A.entree.connect(A.gainAnalyse); A.gainAnalyse.connect(A.an8); A.gainAnalyse.connect(A.an2); // le gain de l'analyse (micro) n'agit pas sur ce qu'on entend ni sur l'enregistrement
  A.entree.connect(A.dest); A.entree.connect(A.sortie); A.sortie.connect(A.ctx.destination);
  // Safari/iOS suspend (« suspended ») ou interrompent (« interrupted » : appel, autre application) le contexte : on le dit, et le bouton redevient « Écouter »
  A.ctx.addEventListener('statechange', () => {
    majBouton(); majAppareil();
    if (S.source && A.ctx.state !== 'running' && A.ctx.state !== 'closed') messageAudio(T('audioInterrompu'));
    else if (A.ctx.state === 'running' && $('vmMessage').dataset.audio) message('');
  });
  await A.ctx.resume();
}
function arreterSource() {
  if (A.el) A.el.pause();
  if (A.srcNode) { try { A.srcNode.disconnect(); } catch { /* déjà détaché */ } A.srcNode = null; }
  if (A.flux) { A.flux.getTracks().forEach((p) => p.stop()); A.flux = null; } // un nouvel appel du micro arrête la piste précédente
  if (A.essai) { clearInterval(A.essai.timer); A.essai.noeuds.forEach((n) => { try { n.stop(); n.disconnect(); } catch { /* déjà arrêté */ } }); A.essai = null; }
  if (A.wake) { A.wake.release().catch(() => {}); A.wake = null; }
  S.source = null; S.ia = false; A.auto.reinitialiser(); A.couche.reinitialiser(); S.niveau = 0; S.seuilSilence = M.SEUIL_ENERGIE; if (A.gainAnalyse) A.gainAnalyse.gain.value = 1; for (const pr of S.profils.values()) pr.lisse.fill(0); detecteur.reinitialiser(); valide.p.reinitialiser(); essaiF.p.reinitialiser();
  valide.dernier = { motif: 0, ancien: -1, fondu: 1, score: 0 }; essaiF.dernier = { motif: 0, ancien: -1, fondu: 1, score: 0 };
  S.enPause = false; S.pauseCache = false; majBouton();
}
async function demarrer(source, etat, audible, ia = false) {
  message(''); await audioPret();
  S.source = source; S.etat = etat; S.ia = ia; S.tSim = 0; S.nbAttaques = 0; A.auto.reinitialiser(); A.couche.reinitialiser(); A.sortie.gain.value = audible ? 1 : 0; detecteur.reinitialiser();
  S.enPause = false; S.pauseCache = false; majBouton();
  if (CONFIG.scene.veilleEmpechee && navigator.wakeLock) navigator.wakeLock.request('screen').then((w) => { A.wake = w; }).catch(() => {});
}
function elementAudio() {
  if (!A.el) { A.el = new Audio(); A.el.loop = true; A.el.addEventListener('ended', () => { if (S.source === 'fichier' || S.source === 'morceau') arreterSource(); }); A.el.addEventListener('error', () => { if (A.el.src) { message(T('erreurFichier')); arreterSource(); } }); }
  return A.el;
}
async function lireElement(url, source, etat, ia) {
  // La lecture et la reprise du contexte partent TOUT DE SUITE, dans le geste de l'utilisateur : Safari/iOS refuse un play() lancé après des attentes.
  arreterSource(); const pret = audioPret(), e = elementAudio(); e.src = url;
  const jeu = e.play();
  await pret;
  if (!A.srcEl) A.srcEl = A.ctx.createMediaElementSource(e);
  A.srcNode = A.srcEl; A.srcEl.connect(A.entree);
  await demarrer(source, etat, true, ia);
  try { await jeu; } catch (err) { message(T('erreurAudio', { message: err.message })); arreterSource(); }
}
async function depuisFlux(flux, source, etat) {
  arreterSource(); await audioPret(); A.flux = flux; A.srcNode = A.ctx.createMediaStreamSource(flux); A.srcNode.connect(A.entree);
  flux.getAudioTracks().forEach((p) => p.addEventListener('ended', () => { if (A.flux === flux) { message(T('microCoupe')); arreterSource(); } }));
  await demarrer(source, etat, false);
}
let entrees = [];
async function listerEntrees() {
  if (!CONFIG.entrees.peripheriques || !navigator.mediaDevices || !navigator.mediaDevices.enumerateDevices) return;
  entrees = (await navigator.mediaDevices.enumerateDevices()).filter((d) => d.kind === 'audioinput');
  const s = $('vmEntree'); if (!s) return; const v = s.value;
  s.replaceChildren(el('option', { value: '' }, T('entreeDefaut')), ...entrees.map((d, i) => el('option', { value: d.deviceId }, d.label || `${T('entree')} ${i + 1}`))); s.value = v;
}
// Le micro n'est demandé qu'ici, au geste « Écouter » (jamais au chargement de la page : le navigateur l'interdit sans geste et ce serait une
// surprise). Source préselectionnée (prompt 220) : si le micro est refusé ou impossible, la page retombe sur le premier morceau d'exemple en le disant.
async function ouvrirMicro({ repli = false } = {}) {
  const id = $('vmEntree') ? $('vmEntree').value : '';
  let cle = null, detail = '';
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) cle = 'Absent';
  else {
    try {
      const flux = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false, ...(id ? { deviceId: { exact: id } } : {}) } });
      await depuisFlux(flux, id ? 'entree' : 'micro', id ? T('etatEntree', { nom: (entrees.find((x) => x.deviceId === id) || {}).label || id }) : T('etatMicro')); await listerEntrees();
      return;
    } catch (err) { cle = err && (err.name === 'NotAllowedError' || err.name === 'SecurityError') ? 'Refuse' : err && err.name === 'NotFoundError' ? 'Absent' : 'Autre'; detail = (err && err.message) || ''; }
  }
  if (!repli) return message(cle === 'Refuse' ? T('erreurMicroRefuse') : cle === 'Absent' ? T('erreurMicroAbsent') : T('erreurMicro', { message: detail }));
  const m = CONFIG.morceaux[0]; $('vmSource').value = m.id; S.microParDefaut = false; // le morceau d'exemple prend la place du micro, dans le sélecteur aussi
  await lireElement(new URL(m.fichier, RACINE).href, 'morceau', T('etatMorceau'), true);
  if (S.source === 'morceau') message(T('microRepli' + cle, { message: detail }));
}
async function capturerOnglet() {
  if (!navigator.mediaDevices || !navigator.mediaDevices.getDisplayMedia) return message(T('erreurOnglet'));
  try {
    const flux = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: true }); flux.getVideoTracks().forEach((p) => p.stop());
    if (!flux.getAudioTracks().length) return message(T('erreurOngletSansSon'));
    await depuisFlux(new MediaStream(flux.getAudioTracks()), 'onglet', T('etatOnglet'));
  } catch (err) { message(err && err.name === 'NotAllowedError' ? T('erreurOnglet') : T('erreurAudio', { message: err && err.message })); }
}
function musiqueEssai() { // les accords de la page test de l'auteur, sur l'ancrage de la page
  arreterSource();
  demarrer('essai', T('etatEssai'), true).then(() => {
    const noeuds = [], note = (f, t, dur, g) => { const o = A.ctx.createOscillator(), e = A.ctx.createGain(); o.type = 'triangle'; o.frequency.value = f; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(g, t + 0.03); e.gain.exponentialRampToValueAtTime(0.0005, t + dur); o.connect(e); e.connect(A.entree); o.start(t); o.stop(t + dur + 0.05); noeuds.push(o); };
    const accords = [[0, 4, 7, 12], [5, 9, 12, 17], [7, 11, 14, 19], [2, 5, 9, 14]]; let pas = 0;
    const jouer = () => { const c = accords[Math.floor(pas / 4) % 4], n = c[pas % 4], f = C.fref * Math.pow(2, (n + (pas % 3) * 12) / 12); note(f, A.ctx.currentTime + 0.02, 0.9, 0.18); note(f * Math.sqrt(2.3), A.ctx.currentTime + 0.02, 0.6, 0.05); pas++; };
    A.essai = { noeuds, timer: setInterval(jouer, 260) }; jouer();
  }).catch((err) => message(T('erreurAudio', { message: err.message })));
}
function mettreEnPause() { if (A.el) A.el.pause(); S.enPause = true; majBouton(); }
async function reprendre() { // sortie de pause, ou retour sur l'onglet : le contexte, puis l'élément audio
  S.enPause = false; S.pauseCache = false; majBouton();
  try { await A.ctx.resume(); if (A.el && A.el.paused && (S.source === 'morceau' || S.source === 'fichier')) await A.el.play(); message(''); }
  catch (err) { S.enPause = true; majBouton(); messageAudio(T('audioInterrompu')); }
}
async function lecture() {
  if (S.source) {
    if (S.enPause || (A.ctx && A.ctx.state !== 'running')) return reprendre();
    if (S.source === 'morceau' || S.source === 'fichier') return mettreEnPause(); // un morceau se met en pause ; le micro, l'audio d'un onglet et la musique d'essai s'arrêtent
    return arreterSource();
  }
  const v = $('vmSource').value;
  if (v === 'mic') return ouvrirMicro({ repli: S.microParDefaut });
  if (v === 'onglet') return capturerOnglet();
  if (v === 'essai') return musiqueEssai();
  if (v === 'file') { if (!A.fichierUrl) return $('vmFichier').click(); return lireElement(A.fichierUrl, 'fichier', T('etatFichier', { nom: A.fichierNom }), false); }
  const m = CONFIG.morceaux.find((x) => x.id === v); if (m) return lireElement(new URL(m.fichier, RACINE).href, 'morceau', T('etatMorceau'), true);
}

// ---------- l'enregistrement (comme assets/outil-fond-ecran.js) : les signes en plein cadre, le bandeau, rien d'autre ----------
const FORMATS_VIDEO = ['video/mp4;codecs="avc1.640028,mp4a.40.2"', 'video/mp4;codecs="avc1.42E01E,mp4a.40.2"', 'video/mp4;codecs="avc1,mp4a.40.2"', 'video/mp4;codecs="h264,aac"', 'video/mp4;codecs="avc1.42E01E,opus"', 'video/mp4;codecs=avc1.640028', 'video/mp4;codecs=avc1.42E01E', 'video/mp4;codecs=avc1', 'video/webm;codecs=vp9,opus', 'video/webm;codecs=vp8,opus', 'video/webm'];
const dimensions = (f) => (f === '916' ? [1080, 1920] : f === '45' ? [1080, 1350] : [1080, 1080]);
// L'AAC (H.264 + AAC dans un MP4) est essayé EN PREMIER ; l'Opus n'est qu'un repli, annoncé à l'écran (iPhone, QuickTime et certaines applications de publication le lisent mal).
const typeVideo = () => FORMATS_VIDEO.find((t) => MediaRecorder.isTypeSupported(t)) || '';
const avecAac = (t) => /mp4a|aac/.test(t);
// L'incrustation est écrite dans la langue de la page (la mention de l'IA : le même texte que le bloc « La semaine »). La police nomme celles de assets/fonts.css
// (chinois, thaï, devanagari, cyrillique) avant celle du système : un canevas ne charge pas une police tout seul, lancerEnregistrement() la demande avant de filmer.
const POLICE_INCRUSTATION = '600 30px "Noto Sans SC LDH", "Noto Sans Thai LDH", "Noto Sans Devanagari LDH", "Roboto Condensed LDH", system-ui, sans-serif';
const lignesIncrustation = () => [CONFIG.enregistrement.signatureTexte, ...(S.ia ? [T('semaineMention')] : [])];
function composer() {
  const { c, W, H } = rec;
  valide.peindre(c, W, H, C.tuilePleinEcran);
  if (S.signature) {
    const lignes = lignesIncrustation();
    const haut = 30 + lignes.length * 40, e = rgb(ENCRE);
    c.fillStyle = `rgba(${e[0]},${e[1]},${e[2]},0.55)`; c.fillRect(0, H - haut, W, haut);
    c.fillStyle = CREME; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = POLICE_INCRUSTATION;
    lignes.forEach((l, i) => c.fillText(l, W / 2, H - haut + 28 + i * 40 + 12));
  }
}
async function lancerEnregistrement() {
  if (rec) return arreterEnregistrement();
  if (!window.MediaRecorder) return message(T('enregIndispo'));
  if (!S.source) return message(T('enregSansSource'));
  if (document.fonts && document.fonts.load) await Promise.all(lignesIncrustation().map((t) => document.fonts.load(POLICE_INCRUSTATION, t).catch(() => {}))); // la police des signes de la langue, chargée avant de filmer
  if (rec) return; // un second clic pendant le chargement de la police
  const format = $('vmFormatVideo').value, [W, H] = dimensions(format), cible = document.createElement('canvas'); cible.width = W; cible.height = H;
  if (!cible.captureStream) return message(T('enregIndispo'));
  const flux = new MediaStream(); cible.captureStream(30).getVideoTracks().forEach((p) => flux.addTrack(p)); A.dest.stream.getAudioTracks().forEach((p) => flux.addTrack(p.clone())); // des CLONES : onstop arrête les pistes du flux, et la piste de A.dest sert aux enregistrements suivants
  const mime = typeVideo(); let mr;
  try { mr = mime ? new MediaRecorder(flux, { mimeType: mime }) : new MediaRecorder(flux); } catch (err) { return message(T('enregErreur', { message: err.message })); }
  const morceaux = []; rec = { c: cible.getContext('2d'), W, H, mr, debut: performance.now(), minuteur: null };
  mr.ondataavailable = (e) => { if (e.data && e.data.size) morceaux.push(e.data); };
  mr.onstop = () => {
    clearInterval(rec.minuteur); flux.getTracks().forEach((p) => p.stop());
    const type = mr.mimeType || mime || 'video/webm', mp4 = /mp4/.test(type), blob = new Blob(morceaux, { type });
    const a = el('a', { href: URL.createObjectURL(blob), download: `voir-sa-musique-${valCfg.col}-${valCfg.view}-${W}x${H}-${Date.now()}.${mp4 ? 'mp4' : 'webm'}` });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); fichierAPartager(blob, a.download);
    message(mp4 ? (avecAac(type) ? T('enregPret') : `${T('enregPret')} ${T('enregOpus')}`) : `${T('enregPret')} ${T('enregWebm')}`, true);
    window.__derniereVideo = { type, aac: avecAac(type), octets: blob.size, largeur: W, hauteur: H }; rec = null; $('vmEnreg').textContent = T('enreg'); $('vmEnreg').setAttribute('aria-pressed', 'false');
  };
  mr.start(); $('vmEnreg').setAttribute('aria-pressed', 'true');
  rec.minuteur = setInterval(() => { const s = Math.ceil(CONFIG.enregistrement.dureesSecondes[0] - (performance.now() - rec.debut) / 1000); $('vmEnreg').textContent = T('enregEnCours', { s: Math.max(0, s) }); if (s <= 0) arreterEnregistrement(); }, 250);
}
function arreterEnregistrement() { if (rec && rec.mr.state !== 'inactive') rec.mr.stop(); }

// ---------- le mode (Simple par défaut, Avancé) et les paramètres d'adresse ----------
const MODE_CLE = 'vm-mode';
const lireMode = () => { try { const v = localStorage.getItem(MODE_CLE); return v === 'avance' || v === 'simple' ? v : null; } catch { return null; } };
const ecrireMode = (m) => { try { localStorage.setItem(MODE_CLE, m); } catch { /* stockage absent ou refusé : la page marche sans */ } };
const slugMorceau = (m) => m.fichier.split('/').pop().replace(/\.mp3$/, ''); // j3-re : la valeur de ?morceau=
/** UNIQUEMENT `morceau` (une valeur parmi les 7 exemples) et `mode` (simple | avance). Tout autre paramètre, toute autre valeur, est ignoré : la page ne lit jamais une adresse arbitraire. */
function parametres() {
  const q = new URLSearchParams(location.search), r = {}, m = q.get('morceau'), mode = q.get('mode');
  const x = CONFIG.morceaux.find((c) => slugMorceau(c) === m); if (x) r.morceau = x.id;
  if (mode === 'simple' || mode === 'avance') r.mode = mode;
  return r;
}
function appliquerMode(m, memoriser = true) {
  S.mode = m; $('vmPage').classList.toggle('vm-simple', m === 'simple');
  if (memoriser) ecrireMode(m);
  if (m === 'simple' && (S.source === 'essai' || S.source === 'onglet')) arreterSource(); // ces deux sources ne sont proposées qu'en « Avancé »
  remplirSource(); fermerTout();
  const b = $('vmPlus'); b.textContent = T(m === 'simple' ? 'plusOptions' : 'moinsOptions'); b.setAttribute('aria-expanded', String(m === 'avance'));
  majAppareil();
}
function majAnimer() { // « réduire les animations » : une image fixe, et un bouton explicite pour lancer l'animation
  const b = $('vmAnimer'); if (!b) return;
  b.hidden = !S.figureFixe; b.textContent = T(S.animer ? 'figerFigure' : 'animerFigure'); b.setAttribute('aria-pressed', String(S.animer)); b.classList.toggle('vm-animer-visible', S.figureFixe && !S.animer); // bien visible tant que la figure est arrêtée
}

// ---------- enregistrer l'image, partager, copier le lien ----------
const dateLocale = () => { const d = new Date(), p = (n) => String(n).padStart(2, '0'); return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`; };
function nomDuMorceau() { const m = CONFIG.morceaux.find((x) => x.id === $('vmSource').value); return m ? slugMorceau(m) : (S.source || 'figure'); }
function telecharger(blob, nom) { const a = el('a', { href: URL.createObjectURL(blob), download: nom }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }
function majPartage() { // le bouton « Partager » n'existe que si le navigateur sait partager CE fichier (Web Share API, niveau 2)
  const b = $('vmPartager'); if (!b) return;
  let ok = false; try { ok = Boolean(A.partage && navigator.canShare && navigator.canShare({ files: [A.partage] })); } catch { ok = false; }
  b.hidden = !ok;
}
function fichierAPartager(blob, nom) { A.partage = new File([blob], nom, { type: String(blob.type).split(';')[0] }); majPartage(); }
function enregistrerImage() { // la figure affichée, au format du canvas, sans la page autour ; aucun filigrane ; aucun envoi
  const c = $('vmValideToile');
  c.toBlob((blob) => {
    if (!blob) return message(T('imageErreur'));
    const nom = `voir-sa-musique-${nomDuMorceau()}-${dateLocale()}.png`;
    telecharger(blob, nom); fichierAPartager(blob, nom);
    window.__derniereImage = { nom, type: blob.type, octets: blob.size, largeur: c.width, hauteur: c.height };
    message(T('imagePrete'), true);
  }, 'image/png');
}
async function partager() {
  if (!A.partage) return;
  try { await navigator.share({ files: [A.partage], title: T('titrePage') }); }
  catch (err) { if (!err || err.name !== 'AbortError') message(T('partageErreur', { message: err && err.message })); }
}
async function copierTexte(texte) { // presse-papiers ; repli : sélection d'un champ, pour les navigateurs sans l'API asynchrone
  try { await navigator.clipboard.writeText(texte); return true; } catch { /* repli ci-dessous */ }
  const ta = el('textarea', { readonly: true, style: 'position:fixed;left:-9999px;top:0' }); ta.value = texte; document.body.append(ta); ta.select();
  let ok = false; try { ok = document.execCommand('copy'); } catch { ok = false; }
  ta.remove(); return ok;
}
/** Le lien vers CETTE page (donc dans la langue de la page) : ?morceau=<un des 7 exemples>, et &mode=avance si utile. */
function lienDirect() {
  const u = new URL(location.pathname, location.origin), m = CONFIG.morceaux.find((x) => x.id === $('vmSource').value);
  if (m) u.searchParams.set('morceau', slugMorceau(m));
  if (S.mode === 'avance') u.searchParams.set('mode', 'avance');
  return u.href;
}
async function copierLien() { const l = lienDirect(); message((await copierTexte(l)) ? T('lienCopie', { lien: l }) : T('lienManuel', { lien: l }), true); }

// ---------- « Informations sur l'appareil » : une ligne à renvoyer à l'auteur, rien n'est envoyé ----------
function navigateurEtSysteme() { // famille et version seulement : ni identifiant, ni adresse
  const u = navigator.userAgent, v = (re) => { const m = re.exec(u); return m ? m[1].split('.').slice(0, 2).join('.') : ''; };
  let nav = 'unknown', os = 'unknown';
  if (/Edg\//.test(u)) nav = `Edge ${v(/Edg\/([\d.]+)/)}`; else if (/OPR\//.test(u)) nav = `Opera ${v(/OPR\/([\d.]+)/)}`; else if (/SamsungBrowser\//.test(u)) nav = `Samsung ${v(/SamsungBrowser\/([\d.]+)/)}`;
  else if (/FxiOS\//.test(u)) nav = `Firefox-iOS ${v(/FxiOS\/([\d.]+)/)}`; else if (/CriOS\//.test(u)) nav = `Chrome-iOS ${v(/CriOS\/([\d.]+)/)}`; else if (/Firefox\//.test(u)) nav = `Firefox ${v(/Firefox\/([\d.]+)/)}`;
  else if (/Chrome\//.test(u)) nav = `Chrome ${v(/Chrome\/([\d.]+)/)}`; else if (/Safari\//.test(u) && /Version\//.test(u)) nav = `Safari ${v(/Version\/([\d.]+)/)}`;
  if (/iPhone|iPad|iPod/.test(u)) os = `iOS ${v(/OS (\d+[_.]\d+)/).replace('_', '.')}`; else if (/Android/.test(u)) os = `Android ${v(/Android ([\d.]+)/)}`;
  else if (/Windows/.test(u)) os = 'Windows'; else if (/Mac OS X|Macintosh/.test(u)) os = navigator.maxTouchPoints > 1 ? 'iPadOS' : 'macOS'; else if (/CrOS/.test(u)) os = 'ChromeOS'; else if (/Linux/.test(u)) os = 'Linux';
  return { nav, os };
}
function infosAppareil() {
  const oui = T('oui'), non = T('non'), b = (x) => (x ? oui : non), { nav, os } = navigateurEtSysteme();
  let partageFichiers = false; try { partageFichiers = Boolean(navigator.canShare && navigator.canShare({ files: [new File(['x'], 'a.png', { type: 'image/png' })] })); } catch { partageFichiers = false; }
  const types = window.MediaRecorder ? FORMATS_VIDEO.map((x) => `${x} = ${b(MediaRecorder.isTypeSupported(x))}`).join(' | ') : T('appareilSansEnregistreur');
  return [`navigateur: ${nav}`, `systeme: ${os}`, `audioContext: ${A.ctx ? A.ctx.state : T('appareilSansContexte')}`, `MediaRecorder: ${b(window.MediaRecorder)}`,
    `getUserMedia: ${b(navigator.mediaDevices && navigator.mediaDevices.getUserMedia)}`, `share: ${b(navigator.share)}`, `canShare(files): ${b(partageFichiers)}`,
    `ecran: ${screen.width}x${screen.height}`, `dpr: ${window.devicePixelRatio || 1}`, `video: ${types}`].join(' ; ');
}
function majAppareil() { const a = $('vmAppareilTexte'); if (a && $('vmAppareil') && $('vmAppareil').open) a.value = infosAppareil(); }

// ---------- plein écran (toujours la fenêtre validée) et projection ----------
// Le plein écran. Cause de l'ancien défaut : le canvas était dimensionné à l'écran (largeur × hauteur) mais la
// feuille de style lui imposait `aspect-ratio: 1` et `max-width/max-height` — le bitmap 16:9 était affiché dans
// une boîte carrée, donc étiré, et la scène ne couvrait pas l'écran. Maintenant : l'élément de la scène passe en
// plein écran par l'API Fullscreen (préfixe webkit en repli) ; sans elle (iPhone), la scène est en position fixe
// sur toute la fenêtre ; le canvas fait exactement la taille CSS de la scène × la densité de pixels (plafonnée),
// sans aucun étirement ; il est redessiné au changement de taille ou d'orientation.
let pleinNatif = false;
const pleinDemandeNatif = () => document.fullscreenElement || document.webkitFullscreenElement;
function calerPlein() {
  const f = $('vmPlein'), c = $('vmPleinToile'), cw = f.clientWidth || innerWidth, ch = f.clientHeight || innerHeight;
  let k = Math.min(window.devicePixelRatio || 1, 2); const px = cw * ch * k * k, PLAFOND = 4.2e6; if (px > PLAFOND) k *= Math.sqrt(PLAFOND / px); // la cadence d'abord
  const w = Math.max(2, Math.round(cw * k)), h = Math.max(2, Math.round(ch * k));
  if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
  c.dataset.echelle = String(w / cw); // points du canvas par pixel CSS
}
// La taille d'une tuile en plein écran : l'échelle de case de la fenêtre validée (tuile de `grille` cases), en points du canvas.
function tuilePleinEcran(c) {
  const fmt = valCfg.fmt, g = M.GRILLE[fmt], cvF = $('vmValideToile'), cssFenetre = (cvF && cvF.getBoundingClientRect().width) || 260, caseCss = cssFenetre / (CONFIG.pavage * fmt);
  return caseCss * g * (Number(c.dataset.echelle) || 1);
}
function pleinEcran() {
  const f = $('vmPlein'), natif = f.requestFullscreen || f.webkitRequestFullscreen;
  f.hidden = false; enPleinEcran = true; f.classList.remove('vm-masque'); calerPlein(); veilleScene();
  const repli = () => { pleinNatif = false; message(T('pleinEcranRepli'), true); calerPlein(); }; // scène fixe sur toute la fenêtre
  if (!natif) return repli();
  pleinNatif = true;
  try { const p = natif.call(f); if (p && p.catch) p.catch(repli); } catch { repli(); }
}
function sortiePleinEcran() { const f = $('vmPlein'); f.hidden = true; enPleinEcran = false; pleinNatif = false; f.classList.remove('vm-masque'); }
function quitterPlein() { if (pleinDemandeNatif()) { (document.exitFullscreen || document.webkitExitFullscreen).call(document); } sortiePleinEcran(); }
function veilleScene() { const f = $('vmPlein'); f.classList.remove('vm-masque'); clearTimeout(minuteurScene); if (enPleinEcran) minuteurScene = setTimeout(() => f.classList.add('vm-masque'), CONFIG.scene.masquerApresMs); }
function ouvrirProjection() {
  const w = window.open('', 'voir-sa-musique-projection', 'popup,width=960,height=540');
  if (!w) return message(T('projectionBloquee'));
  w.document.title = T('titrePage'); w.document.body.style.cssText = 'margin:0;background:#000;display:flex;align-items:center;justify-content:center;height:100vh';
  const c = w.document.createElement('canvas'); c.width = c.height = 720; c.style.cssText = 'max-width:100%;max-height:100vh;aspect-ratio:1'; w.document.body.append(c);
  projection = { win: w, canvas: c }; w.addEventListener('pagehide', () => { projection = null; });
}

// ---------- les six en-têtes et leurs panneaux ----------
const miniatures = [];
let cible = null;
function appliquer(cle, valeur) {
  const n = { ...esel, [cle]: valeur };
  if (cle === 'fmt') { n.col = colDefaut(valeur); n.view = 'pavage'; } // le format bascule sur « Cellules » et sur sa collection par défaut
  if (cle === 'col') n.fmt = FMT_DE[valeur];
  if (cle === 'fond') n.fond = S.fondsProposes.includes(valeur) ? valeur : CFG0.fond; // un code qui n'est pas proposé retombe sur Aplat
  return n;
}
/** Montre une configuration dans l'essai ; l'ordre 18 ou 30 se charge d'abord, au premier choix. */
function viser(cfg) {
  cible = cfg; if (bloc(cfg)) { essaiF.setCfg(cfg); return; }
  assurer(cfg).then(() => { if (cible === cfg) essaiF.setCfg(cfg); rafraichir(); }).catch((err) => message(T('ordreIndisponible', { n: cfg.fmt, message: err.message })));
}
function option(groupe, cle, valeur, titre, detail, miniature, desactive = false) {
  const b = el('button', { type: 'button', class: 'vm-o', id: `vm-o-${groupe}-${valeur}`, 'data-g': groupe, 'data-k': valeur, 'aria-pressed': 'false', disabled: desactive || null, title: detail || '' },
    miniature ? el('canvas', { width: miniature === 'double' ? 136 : 68, height: 68, 'aria-hidden': 'true' }) : null, el('div', {}, el('b', {}, titre), detail ? el('small', {}, detail) : null));
  if (miniature) miniatures.push([b.querySelector('canvas'), cle, valeur]);
  const num = (v) => (isNaN(+v) ? v : +v);
  if (!desactive) {
    b.addEventListener('mouseenter', () => { viser(appliquer(cle, num(valeur))); });
    b.addEventListener('focus', () => { viser(appliquer(cle, num(valeur))); });
    b.addEventListener('click', () => { esel = appliquer(cle, num(valeur)); viser(esel); rafraichir(); });
  }
  return b;
}
function groupe(id, cle, titre, options) {
  const g = $(id), btn = el('button', { type: 'button', id: `${id}-btn`, 'aria-expanded': 'false', 'aria-controls': `${id}-pan` }, titre), pan = el('div', { class: 'vm-pan', id: `${id}-pan`, role: 'group', 'aria-label': titre }, options);
  g.replaceChildren(el('div', { class: 'vm-grp-titre' }, btn), pan);
  btn.addEventListener('click', (ev) => { ev.stopPropagation(); const ouvrir = !g.classList.contains('open'); fermerTout(); if (ouvrir) { g.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); } });
  g.addEventListener('mouseleave', () => viser(esel));
  g.addEventListener('focusout', (e) => { if (!g.contains(e.relatedTarget)) viser(esel); });
}
function fermerTout() { for (const g of document.querySelectorAll('.vm-opts .vm-grp.open')) { g.classList.remove('open'); g.querySelector('button').setAttribute('aria-expanded', 'false'); } }
function construireGroupes() {
  miniatures.length = 0;
  const G = T('groupes');
  groupe('vm-g-mode', 'mode', G.mode, Object.keys(CONFIG.pilotage).filter((m) => CONFIG.pilotage[m]).map((m) => option('mode', 'mode', m, T('modes')[m][0], T('modes')[m][1])));
  // Un seul ordre proposé (12) : il n'y a rien à choisir, le groupe « Format » n'existe pas (prompt 220). Rouvrir les ordres 18 et 30 (CONFIG.ordresProposes) le fait réapparaître.
  if (ordresProposes().length < 2) $('vm-g-fmt').remove();
  else groupe('vm-g-fmt', 'fmt', G.fmt, ordresProposes().map((o) => option('fmt', 'fmt', String(o.ordre), o.actif ? T('format').titre.replace('{n}', o.ordre) : T('format').bientot.replace('{n}', o.ordre), o.actif ? T('format').detail.replace(/\{g\}/g, M.GRILLE[o.ordre]) : '', o.actif ? 'simple' : null, !o.actif)));
  groupe('vm-g-col', 'col', G.col, ordresProposes().flatMap((o) => o.collections.filter((c) => CONFIG.collections[c]).map((c) => { const b = option('col', 'col', c, T('collections')[c][0], T('collections')[c][1].replace('{n}', S.tailles[c]), 'simple'); b.dataset.fmt = String(o.ordre); return b; })));
  groupe('vm-g-view', 'view', G.view, Object.keys(CONFIG.vues).filter((v) => CONFIG.vues[v]).map((v) => option('view', 'view', v, T('vues')[v][0], T('vues')[v][1])));
  if (CONFIG.variantesDeCase) groupe('vm-g-fond', 'fond', G.fond, [el('p', { class: 'vm-aide' }, T('fondAide')), ...S.groupes.flatMap((g) => (g.codes.length === 1 ? [option('fond', 'fond', g.codes[0], T('fondGroupes')[g.groupe], '', 'double')] : [el('p', { class: 'vm-aide vm-sous-titre' }, T('fondGroupes')[g.groupe]), ...g.codes.map((id) => { const b = option('fond', 'fond', id, T('fondVariantes')[id], '', 'double'); b.classList.add('vm-sous'); return b; })]))]);
  else $('vm-g-fond').remove();
  const pers = el('div', { id: 'vmPerso', class: 'vm-aide', hidden: true }, el('label', {}, T('persoMotif'), ' ', el('input', { type: 'color', id: 'vmPi', value: hex(S.perso.ink) })), ' ', el('label', {}, T('persoFond'), ' ', el('input', { type: 'color', id: 'vmPb', value: hex(S.perso.bg) })));
  groupe('vm-g-pal', 'pal', G.pal, [...PALETTES_PAGE.map((k) => option('pal', 'pal', k, T('palettes')[k][0], T('palettes')[k][1], 'simple')), pers, el('p', { class: 'vm-aide' }, T('tricoloreAide'))]);
  const persoChange = () => { S.perso = { ink: rgb($('vmPi').value), bg: rgb($('vmPb').value) }; esel = { ...esel, pal: 'perso' }; cacheTuiles.clear(); viser(esel); rafraichir(); };
  $('vmPi').addEventListener('input', persoChange); $('vmPb').addEventListener('input', persoChange);
}
function dessinerMiniatures() {
  const pal = couleurs(esel);
  for (const [cv, cle, valeur] of miniatures) {
    const x = cv.getContext('2d');
    if (cle === 'pal') {
      if (valeur === 'son') { const g = x.createLinearGradient(0, 0, 68, 68); for (let i = 0; i <= 6; i++) g.addColorStop(i / 6, hex(hsl(i * 50, 0.6, 0.4))); x.fillStyle = g; x.fillRect(0, 0, 68, 68); }
      else { const p = couleurs({ pal: valeur }); x.fillStyle = hex(p[1]); x.fillRect(0, 0, 68, 68); x.fillStyle = hex(p[0]); x.beginPath(); x.moveTo(68, 0); x.lineTo(68, 68); x.lineTo(0, 56); x.closePath(); x.fill(); }
    } else if (cle === 'fond') { // une seule case, de chaque côté : l'état 1, puis l'état 0 (le même fond aux couleurs échangées)
      const e = etats(valeur), im = x.createImageData(136, 68);
      for (let i = 0; i < 2; i++) for (let py = 0; py < 68; py++) for (let px = 0; px < 68; px++) { const on = (i ? e.a0 : e.a1)[Math.floor(py * e.R / 68) * e.R + Math.floor(px * e.R / 68)], c = on ? pal[0] : pal[1], o = (py * 136 + i * 68 + px) * 4; im.data[o] = c[0]; im.data[o + 1] = c[1]; im.data[o + 2] = c[2]; im.data[o + 3] = 255; }
      x.putImageData(im, 0, 0);
    } else { // format, collection : le motif lui-même (vue Cellules), jamais une figure « signes »
      const col = cle === 'col' ? valeur : colDefaut(+valeur);
      x.fillStyle = hex(pal[1]); x.fillRect(0, 0, 68, 68);
      if (S.blocs.has(col)) pavage(x, 68, 68, tuile(col, 0, 'pavage', esel.fond, { ...esel, col }, 360), 1, FMT_DE[col]); // la même fenêtre que les deux grandes : 2 × l'ordre cases de large
    }
  }
}
function rafraichir() {
  const marque = (g, vrai, val) => { for (const b of document.querySelectorAll(`.vm-o[data-g="${g}"]`)) { b.setAttribute('aria-pressed', String(vrai(b.dataset.k))); b.classList.toggle('val', val(b.dataset.k)); } };
  marque('mode', (k) => esel.mode === k, (k) => valCfg.mode === k); marque('fmt', (k) => esel.fmt === +k, (k) => valCfg.fmt === +k); marque('col', (k) => esel.col === k, (k) => valCfg.col === k);
  marque('view', (k) => esel.view === k, (k) => valCfg.view === k); marque('fond', (k) => esel.fond === k, (k) => valCfg.fond === k); marque('pal', (k) => esel.pal === k, (k) => valCfg.pal === k);
  for (const b of document.querySelectorAll('.vm-o[data-g="col"]')) b.hidden = Number(b.dataset.fmt) !== esel.fmt;
  const g = $('vm-g-fond'); if (g) g.hidden = estTri(esel.col); // la variante de case : collections bicolores, aux trois ordres
  $('vmPerso').hidden = esel.pal !== 'perso'; dessinerMiniatures();
  // en mode « image », les attaques ne servent qu'au suivi du rythme : les curseurs d'attaque sont grisés, avec leur phrase d'aide
  const imageSeul = valCfg.mode === 'image' && esel.mode === 'image';
  for (const id of ['vmSeuil', 'vmIntervalle']) { const c = $(id); if (c) { c.disabled = imageSeul; const a = c.parentNode.querySelector('.vm-aide'); if (a) { a.dataset.base = a.dataset.base || a.textContent; a.textContent = imageSeul ? T('attaqueImageAide') : a.dataset.base; } } }
}
function valider() { if (!bloc(esel)) return; valCfg = { ...esel }; valide.setCfg(valCfg); valide.p = M.creerPilote(bloc(valCfg), valide.options()); valide.p.copier(essaiF.p); valide.dernier = { ...essaiF.dernier }; rafraichir(); }
function annuler() { esel = { ...valCfg }; viser(esel); rafraichir(); }


// ---------- réactivité, état d'écoute et mode VJ (prompt 328) ----------
function appliquerReglages() { // pousse les réglages courants vers le détecteur et les pilotes
  detecteur.intervalle(S.intervalle * (calmeEffectif() ? 3 : 1));
  valide.reglages(); essaiF.reglages();
}
function valeurCurseur(id, v) { const c = $(id); if (!c) return; c.value = v; const o = c.parentNode.querySelector('output'); if (o) o.textContent = String(c.value); }
function appliquerReactivite(r) { // UN réglage pour l'hystérésis, la tenue minimale et le lissage du mode image
  S.reactivite = r; const g = M.reglagesDeReactivite(r); S.hysteresis = g.hysteresis; S.tenueMin = g.tenueMin; S.lissage = g.lissage;
  valeurCurseur('vmLissage', g.lissage); appliquerReglages();
}
let avantVJ = null;
function activerVJ(oui) { // le mode VJ : des réglages plus vifs et la couche continue ; il ne s'active que par ce choix explicite
  const V = M.REGLAGES_VJ;
  if (oui) {
    avantVJ = { intervalle: S.intervalle, hysteresis: S.hysteresis, tenueMin: S.tenueMin, fondu: S.fondu, lissage: S.lissage };
    S.vj = true; S.intervalle = V.intervalleMin; S.hysteresis = V.hysteresis; S.tenueMin = V.tenueMin; S.fondu = V.fondu; S.lissage = V.lissage; A.couche.reinitialiser();
  } else if (avantVJ) { Object.assign(S, avantVJ, { vj: false, cc: null }); avantVJ = null; }
  const si = $('vmIntervalle'); if (si) si.min = oui ? V.intervalleMin : 0.2; // l'intervalle entre deux attaques descend jusqu'à 0,12 s
  valeurCurseur('vmIntervalle', S.intervalle); valeurCurseur('vmLissage', S.lissage);
  const r = $('vmReactivite'); if (r) r.disabled = S.vj; // en mode VJ, les réglages sont ceux du mode
  appliquerReglages();
}
function groupeVJ() {
  const VJ_CLE = 'vm-vj-avert-lu';
  const caseVJ = el('input', { type: 'checkbox', id: 'vmVj', onchange: (e) => {
    if (!e.target.checked) return activerVJ(false);
    if (lsLire(VJ_CLE) !== '1') { e.target.checked = false; $('vmVjAvert').hidden = false; $('vmVjAvertOk').focus(); return; } // premier lancement : l'avertissement d'abord
    activerVJ(true);
  } });
  const ok = el('button', { type: 'button', id: 'vmVjAvertOk', onclick: () => { lsEcrire(VJ_CLE, '1'); $('vmVjAvert').hidden = true; caseVJ.checked = true; activerVJ(true); } }, T('vjAvertOk'));
  const avert = el('div', { id: 'vmVjAvert', class: 'vm-flash', role: 'alert', hidden: true }, el('span', {}, T('vjAvert')), ' ', ok);
  return [el('label', { class: 'vm-case' }, caseVJ, T('vj')), el('small', { class: 'vm-aide', id: 'vmVjAide' }, T('vjAide')), avert];
}
function majVJ() { // le mode VJ ne se contourne pas en silence : tant que le système demande moins de mouvement et que la figure est arrêtée, il est inactif
  const c = $('vmVj'), bloque = MQ_CALME.matches && !S.animer; if (!c) return;
  c.disabled = bloque; if (bloque && S.vj) { c.checked = false; activerVJ(false); }
  const a = $('vmVjAide'); if (a) a.textContent = `${T('vjAide')}${bloque ? ` ${T('vjBloque')}` : ''}`;
}
function monterEtat() { // la ligne d'état, toujours visible (repliable) : un testeur voit tout de suite pourquoi rien ne bouge
  const apres = $('vmNomMotif'); if (!apres || $('vmEtat')) return;
  apres.after(el('details', { class: 'vm-etat', id: 'vmEtat', open: true },
    el('summary', { id: 'vmEtatTitre' }, T('etatTitre')),
    el('ul', { class: 'vm-etat-liste' },
      el('li', { id: 'vmEtatSource' }), el('li', { id: 'vmEtatAudio' }), el('li', { id: 'vmEtatPage' }),
      el('li', {}, el('span', { id: 'vmEtatNiveauTexte' }), ' ', el('meter', { id: 'vmNiveau', min: -100, max: -20, low: -80, value: -100, 'aria-labelledby': 'vmEtatNiveauTexte' })),
      el('li', {}, el('span', { id: 'vmEtatAttaquesTexte' }), ' ', el('span', { id: 'vmAttaque', class: 'vm-attaque', 'aria-hidden': 'true' })),
      el('li', { id: 'vmEtatAnim', hidden: true })),
    el('p', { id: 'vmEtatAlerte', class: 'vm-etat-alerte', role: 'status' })));
}
function majEtat() {
  if (!$('vmEtat')) return;
  const src = { micro: T('sourceMicro'), entree: T('sourceMicro'), fichier: T('sourceFichier'), morceau: T('etatMorceau'), onglet: T('sourceOnglet'), essai: T('sourceEssai') };
  $('vmEtatSource').textContent = T('etatSource', { nom: S.source ? (src[S.source] || S.source) : T('etatAucune') });
  const e = A.ctx ? A.ctx.state : null;
  $('vmEtatAudio').textContent = T('etatAudio', { etat: T('etatsAudio')[e || 'absent'] || e });
  $('vmEtatPage').textContent = T('etatPage', { etat: document.hidden ? T('etatPageMasquee') : T('etatPageVisible') });
  const db = M.niveauDb(S.niveau), actif = !!S.source;
  $('vmEtatNiveauTexte').textContent = T('etatNiveau', { db: actif ? db.toFixed(0) : '—' });
  const m = $('vmNiveau'); m.value = actif ? Math.max(-100, Math.min(-20, db)) : -100;
  $('vmEtatAttaquesTexte').textContent = T('etatAttaques', { n: S.nbAttaques });
  const faible = actif && !S.enPause && S.niveau < S.seuilSilence;
  $('vmEtatAlerte').textContent = faible ? T('etatTropFaible') : '';
  const anim = $('vmEtatAnim'), arrete = S.figureFixe && !S.animer; anim.hidden = !arrete; if (arrete) anim.textContent = T('etatAnimationArretee');
  majVJ();
}
let attaqueAffichee = false;
function clignotementAttaque() { // un petit point qui s'allume à chaque attaque ; avec « réduire les changements rapides » il ne clignote pas (le compteur suffit)
  const p = $('vmAttaque'); if (!p) return;
  const on = !calmeEffectif() && performance.now() - S.tAttaqueMs < 120;
  if (on !== attaqueAffichee) { attaqueAffichee = on; p.dataset.on = on ? '1' : '0'; }
}

// ---------- la page ----------
function reglagesAvances() {
  const curseur = (id, libelle, min, max, pas, v, f, aide) => { const o = el('output', { for: id }, String(v)); return el('div', { class: 'vm-ligne' }, el('label', { for: id }, libelle), el('input', { type: 'range', id, min, max, step: pas, value: v, oninput: (e) => { o.textContent = e.target.value; f(Number(e.target.value)); } }), o, aide ? el('small', { class: 'vm-aide' }, aide) : null); };
  const conteneur = $('vmReglages'); conteneur.replaceChildren(
    curseur('vmSeuil', T('sensibilite'), 0.15, 1, 0.05, S.seuil, (v) => { S.seuil = v; detecteur.seuil(v); }, T('sensibiliteAide')),
    curseur('vmIntervalle', T('intervalle'), 0.2, 1, 0.05, S.intervalle, (v) => { S.intervalle = v; detecteur.intervalle(v * (calmeEffectif() ? 3 : 1)); }, T('intervalleAide')),
    curseur('vmLissage', T('lissage'), 0.05, 1, 0.05, S.lissage, (v) => { S.lissage = v; }),
    curseur('vmGain', T('gainMicro'), -20, 40, 1, S.gainMicroDb, (v) => { S.gainMicroDb = v; }, T('gainMicroAide')),
    el('label', { class: 'vm-case' }, el('input', { type: 'checkbox', id: 'vmGainAuto', checked: S.gainAuto || null, onchange: (e) => { S.gainAuto = e.target.checked; A.auto.reinitialiser(); } }), T('gainAuto')), el('small', { class: 'vm-aide' }, T('gainAutoAide')),
    el('div', { class: 'vm-ligne' }, el('label', { for: 'vmPrereglage' }, T('prereglage')), el('select', { id: 'vmPrereglage', onchange: (e) => { const r = M.PRESETS_REACTIVITE[e.target.value]; if (r != null) { valeurCurseur('vmReactivite', r); appliquerReactivite(r); } } }, Object.keys(M.PRESETS_REACTIVITE).map((k) => el('option', { value: k }, T('prereglages')[k])))),
    curseur('vmReactivite', T('reactivite'), 0, 1, 0.05, S.reactivite, (v) => { appliquerReactivite(v); const s = $('vmPrereglage'); if (s) s.value = Object.keys(M.PRESETS_REACTIVITE).find((k) => M.PRESETS_REACTIVITE[k] === v) || s.value; }, T('reactiviteAide')),
    ...groupeVJ(),
    CONFIG.pulsation ? el('div', { class: 'vm-ligne' }, el('label', { for: 'vmPulsation' }, T('pulsationTitre')), el('select', { id: 'vmPulsation', onchange: (e) => { S.pulsation = e.target.value; valide.reglages(); essaiF.reglages(); } }, Object.keys(T('pulsations')).map((k) => el('option', { value: k }, T('pulsations')[k]))), el('small', { class: 'vm-aide', id: 'vmAidePulsation' }, T('pulsationAide'))) : null,
    el('label', { class: 'vm-case' }, el('input', { type: 'checkbox', id: 'vmCalme', checked: S.calmeUtil || null, onchange: (e) => { S.calmeUtil = e.target.checked; lsEcrire('vm-calme', S.calmeUtil ? '1' : '0'); appliquerReglages(); } }), T('calme')), el('small', { class: 'vm-aide' }, T('calmeAide')),
    el('label', { class: 'vm-case' }, el('input', { type: 'checkbox', id: 'vmPente', checked: S.pente || null, onchange: (e) => { S.pente = e.target.checked; } }), T('pente')),
    ...(CONFIG.options.loiDeFrequence ? [el('div', { class: 'vm-ligne' }, el('label', { for: 'vmLoi' }, T('loiTitre')), el('select', { id: 'vmLoi', onchange: (e) => { S.loi = e.target.value; valide.reglages(); essaiF.reglages(); $('vmC').disabled = S.loi !== M.LOIS.PLAQUE; for (const pr of S.profils.values()) pr.lisse.fill(0); } }, Object.keys(T('loiChoix')).map((k) => el('option', { value: k, selected: S.loi === k || null }, T('loiChoix')[k]))), el('small', { class: 'vm-aide' }, T('loiAide'))),
      curseur('vmC', T('loiC'), 10, 100, 0.05, S.cPlaque, (v) => { S.cPlaque = v; })] : []),
    ...(CONFIG.options.figureDuSon ? [el('div', { class: 'vm-ligne' }, el('label', { for: 'vmFigure' }, T('figureTitre')), el('select', { id: 'vmFigure', onchange: (e) => { S.figure = e.target.value; for (const pr of S.profils.values()) { pr.sonT = undefined; pr.sonCle = ''; } if (S.figure !== 'motif') for (const pr of S.profils.values()) vecteurDuSon(pr); } }, Object.keys(T('figureChoix')).map((k) => el('option', { value: k, selected: S.figure === k || null }, T('figureChoix')[k]))), el('small', { class: 'vm-aide' }, T('figureAide')))] : []),
    el('button', { type: 'button', id: 'vmPause', 'aria-pressed': 'false', onclick: (e) => { S.pause = !S.pause; e.currentTarget.setAttribute('aria-pressed', String(S.pause)); } }, T('pauseImage')));
  if (CONFIG.options.loiDeFrequence) $('vmC').disabled = S.loi !== M.LOIS.PLAQUE; // c ne sert qu'à la loi de la plaque
}
function commandesScene() {
  const c = $('vmScene'); c.replaceChildren();
  if (CONFIG.scene.fenetreProjection) c.append(el('button', { type: 'button', id: 'vmProjection', onclick: ouvrirProjection }, T('projection')));
  c.append(el('p', { class: 'vm-aide' }, `${T('sceneAide')} ${CONFIG.scene.veilleEmpechee ? T('veille') : ''}`));
  const e = $('vmEnregistrement'); e.replaceChildren();
  if (CONFIG.enregistrement.actif) e.append(
    el('div', { class: 'vm-ligne' }, el('label', { for: 'vmFormatVideo' }, T('formatVideo')), el('select', { id: 'vmFormatVideo' }, CONFIG.enregistrement.formats.map((f) => el('option', { value: f }, T('format' + f))))),
    el('label', { class: 'vm-case' }, el('input', { type: 'checkbox', id: 'vmSignature', checked: S.signature || null, onchange: (ev) => { S.signature = ev.target.checked; } }), T('signature', { texte: CONFIG.enregistrement.signatureTexte })),
    window.MediaRecorder ? el('p', { class: 'vm-aide', id: 'vmAideAudio' }, avecAac(typeVideo()) ? T('enregAac') : /mp4/.test(typeVideo()) ? T('enregOpusAvant') : T('enregWebm')) : null,
    el('button', { type: 'button', id: 'vmEnreg', 'aria-pressed': 'false', onclick: lancerEnregistrement }, T('enreg')));
  e.append(el('div', { class: 'vm-fen-btns' }, el('button', { type: 'button', id: 'vmImage', onclick: enregistrerImage }, T('image')), el('button', { type: 'button', id: 'vmPartager', hidden: true, onclick: partager }, T('partager')), el('button', { type: 'button', id: 'vmLien', onclick: copierLien }, T('copierLien'))));
  $('vmRaccourcis').replaceChildren(...T('raccourcis').flatMap(([k, v]) => [el('dt', {}, el('kbd', {}, k)), el('dd', {}, v)]));
}
// Les options du sélecteur : en « Simple », les 7 morceaux, « un fichier » et « le micro » ; en « Avancé », aussi la musique d'essai et l'audio d'un onglet.
function remplirSource() {
  const src = $('vmSource'), v = src.value, avance = S.mode === 'avance';
  src.replaceChildren(
    ...(CONFIG.entrees.morceaux ? CONFIG.morceaux.map((m, i) => el('option', { value: m.id }, T('morceau', { n: i + 1, note: T('notes')[m.id] }))) : []),
    CONFIG.entrees.fichier ? el('option', { value: 'file' }, T('sourceFichier')) : null, CONFIG.entrees.micro ? el('option', { value: 'mic' }, T('sourceMicro')) : null,
    avance && CONFIG.entrees.musiqueEssai ? el('option', { value: 'essai' }, T('sourceEssai')) : null, avance && CONFIG.entrees.captureOnglet ? el('option', { value: 'onglet' }, T('sourceOnglet')) : null);
  if ([...src.options].some((o) => o.value === v)) src.value = v;
}
function construireSon() {
  const src = $('vmSource'); remplirSource();
  // la source de départ : le micro (CONFIG.entrees.sourceParDefaut), seulement sélectionné ; il ne s'ouvre qu'au geste « Écouter »
  if (CONFIG.entrees.micro && CONFIG.entrees.sourceParDefaut === 'mic' && [...src.options].some((o) => o.value === 'mic')) { src.value = 'mic'; S.microParDefaut = true; }
  let precedent = src.value;
  src.addEventListener('change', () => { S.microParDefaut = false; if (S.source) arreterSource(); if (src.value === 'file') { $('vmFichier').click(); } else precedent = src.value; });
  const f = $('vmFichier');
  f.addEventListener('change', (e) => { const fi = e.target.files[0]; if (!fi) { src.value = precedent; return; } if (A.fichierUrl) URL.revokeObjectURL(A.fichierUrl); A.fichierUrl = URL.createObjectURL(fi); A.fichierNom = fi.name; precedent = 'file'; if (S.source) arreterSource(); S.etat = T('etatFichier', { nom: fi.name }); });
  f.addEventListener('cancel', () => { src.value = precedent; }); // le choix de fichier annulé
  $('vmLecture').addEventListener('click', lecture); majBouton();
  $('vmEntreeLigne').hidden = !CONFIG.entrees.peripheriques;
  $('vmEntree').replaceChildren(el('option', { value: '' }, T('entreeDefaut')));
}
function habiller() {
  // les textes du HTML statique (intro, avertissement…) : déjà écrits à la construction (scripts/build-musique-textes.mjs), on ne les réécrit que s'ils diffèrent ;
  // la section « Comment ça marche » (légende à variables comprise) n'est jamais touchée
  for (const e of document.querySelectorAll('[data-t]')) if (!e.closest('.vm-comment') && e.textContent !== T(e.dataset.t)) e.textContent = T(e.dataset.t);
  document.title = T('titrePage');
  $('vmVoirAussi').replaceChildren(...T('voirAussi').map((c) => el('a', { class: 'vm-carte', href: c.href }, el('b', {}, c.titre), el('span', {}, c.texte))));
  $('vmValideTitre').replaceChildren(T('valide'), ' ', el('span', { class: 'vm-tag' }, T('valideTag')));
  $('vmEssaiTitre').replaceChildren(T('essai'), ' ', el('span', { class: 'vm-tag e' }, T('essaiTag')));
  $('vmValider').textContent = T('validerEssai'); $('vmAnnuler').textContent = T('annuler'); $('vmPleinBtn').textContent = T('pleinEcran'); $('vmQuitter').textContent = T('quitterPleinEcran');
  $('vmFenAide').textContent = T('fenetresAide'); $('vmMentionIA').textContent = T('mentionIA'); $('vmEntreeAide').textContent = T('entreeAide');
  $('vmTitreAppareil').textContent = T('appareilTitre'); $('vmAppareilAide').textContent = T('appareilAide'); $('vmAppareilLabel').textContent = T('appareilLigne'); $('vmAppareilCopier').textContent = T('appareilCopier'); $('vmPlus').textContent = T('plusOptions'); majBouton(); majAnimer();
  $('vmValideToile').setAttribute('aria-label', T('fenetreValide')); $('vmEssaiToile').setAttribute('aria-label', T('fenetreEssai'));
  $('vmBasculeValide').textContent = T('basculeValide'); $('vmBasculeEssai').textContent = T('basculeEssai'); $('vmEntreeLabel').textContent = T('entree');
  $('vmSonLabel').textContent = T('sonChoix'); $('vmTitreReglages').textContent = T('reglagesTitre'); $('vmTitreScene').textContent = T('sceneTitre'); $('vmTitreEnreg').textContent = T('enregTitre'); $('vmTitreRacc').textContent = T('raccourcisTitre'); $('vmTitreCles').textContent = T('clesTitre'); $('vmTitreComprendre').textContent = T('comprendreTitre');
}
function clavier(e) {
  if (e.target.closest && e.target.closest('input,select,textarea')) return;
  const k = e.key.toLowerCase(), vues = Object.keys(CONFIG.vues).filter((v) => CONFIG.vues[v]);
  if (e.key === 'Escape') { if (enPleinEcran) quitterPlein(); fermerTout(); return; }
  if (S.mode === 'simple') { if (k === 'f') pleinEcran(); return; } // les autres raccourcis pilotent les réglages de l'« Avancé »
  if (/^[1-3]$/.test(k) && vues[Number(k) - 1]) { esel = { ...esel, view: vues[Number(k) - 1] }; viser(esel); rafraichir(); }
  else if (k === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); const ms = Object.keys(CONFIG.pilotage).filter((m) => CONFIG.pilotage[m] && m !== M.MODES.OCTAVES); esel = { ...esel, mode: ms[(ms.indexOf(esel.mode) + 1) % ms.length] }; viser(esel); rafraichir(); }
  else if (k === 'p') { S.pause = !S.pause; $('vmPause').setAttribute('aria-pressed', String(S.pause)); }
  else if (k === 'v') valider(); else if (k === 'f') pleinEcran(); else if (k === 'r') lancerEnregistrement();
}

// L'avertissement photosensible, comme dans la nouvelle interface (prompts 223 et 226) : au premier lancement le texte complet est déplié, avec « J'ai compris » ; ensuite il reste un lien
// « Avertissement » qui le rouvre. L'acquittement est mémorisé dans localStorage (dans un try/catch : sans stockage, il revient à chaque ouverture) ; le geste « Écouter » vaut acquittement.
// Rien ne bloque le son : ici les images ne changent qu'au son que l'on lance, et la note courte reste toujours visible. Tout est dans la note existante (.vm-flash), qui reste à sa place dans la grille.
// Le texte se montre et se cache par `display` (un style en ligne l'emporterait sur l'attribut hidden) ; l'attribut suit, pour les technologies d'assistance et les tests.
function monterAvertissement() {
  const note = document.querySelector('.vm-flash'); if (!note) return;
  const CLE = 'vm-avertissement-lu', lu = () => { try { return localStorage.getItem(CLE) === '1'; } catch { return false; } };
  const texte = el('span', { id: 'vmAvert' }, T('avert'), ' ');
  const ok = el('button', { type: 'button', id: 'vmAvertOk', style: 'margin-left:.4rem' }, T('avertOk'));
  texte.append(ok);
  const lien = el('button', { type: 'button', id: 'vmAvertLien', 'aria-controls': 'vmAvert', style: 'display:block;margin-top:.4rem' }, T('avertLien'));
  const montrer = (v) => { texte.hidden = !v; texte.style.display = v ? 'block' : 'none'; texte.style.marginTop = '.5rem'; lien.setAttribute('aria-expanded', String(v)); };
  montrer(!lu());
  note.append(texte, lien);
  // sans stockage (absent ou refusé), l'avertissement reviendra à l'ouverture suivante
  const acquitter = () => { try { localStorage.setItem(CLE, '1'); } catch { /* sans stockage */ } montrer(false); };
  ok.addEventListener('click', () => { acquitter(); lien.focus(); });
  lien.addEventListener('click', () => montrer(texte.hidden));
  const ecouter = document.getElementById('vmLecture'); if (ecouter) ecouter.addEventListener('click', acquitter);
}

export async function monter() {
  habiller();
  monterAvertissement();
  monterSemaine(); // le bloc « La semaine » : indépendant des données de l'outil, masqué si son fichier manque
  try { await charger(); } catch (err) { message(T('erreurDonnees', { message: err.message })); return; }
  detecteur = M.creerDetecteurAttaques({ intervalleMin: S.intervalle * (calmeEffectif() ? 3 : 1), sigma: S.seuil });
  valide = new Fenetre($('vmValideToile'), $('vmValideCap')); essaiF = new Fenetre($('vmEssaiToile'), $('vmEssaiCap'));
  valide.setCfg(valCfg); essaiF.setCfg(esel);
  const param = parametres(); S.mode = param.mode || lireMode() || 'simple'; // le mode demandé par l'adresse vaut pour cette visite et n'est pas mémorisé
  construireSon(); construireGroupes(); reglagesAvances(); commandesScene(); monterEtat(); rafraichir(); majEtat();
  if (param.morceau) { $('vmSource').value = param.morceau; S.microParDefaut = false; } // un lien partagé garde le dessus sur le micro par défaut ; le morceau choisi par l'adresse : sélectionné, jamais lancé (les navigateurs interdisent la lecture sans geste)
  appliquerMode(S.mode, false);
  $('vmPlus').addEventListener('click', () => appliquerMode(S.mode === 'simple' ? 'avance' : 'simple'));
  $('vmAnimer').addEventListener('click', () => { S.animer = !S.animer; lsEcrire('vm-animer', S.animer ? '1' : '0'); appliquerReglages(); majAnimer(); majEtat(); });
  if (MQ_CALME.addEventListener) MQ_CALME.addEventListener('change', (e) => { S.figureFixe = e.matches; S.animer = false; lsEcrire('vm-animer', '0'); appliquerReglages(); majAnimer(); majEtat(); });
  majAnimer();
  $('vmAppareil').addEventListener('toggle', majAppareil); $('vmAppareilCopier').addEventListener('click', async () => { majAppareil(); message((await copierTexte($('vmAppareilTexte').value)) ? T('appareilCopie') : T('appareilManuel'), true); });
  if (CONFIG.options.pourComprendre) { const d = $('vmComprendre'); d.hidden = false; d.addEventListener('toggle', () => { if (d.open) monterComprendre(); }); }
  $('vmValider').addEventListener('click', valider); $('vmAnnuler').addEventListener('click', annuler); $('vmPleinBtn').addEventListener('click', pleinEcran);
  $('vmQuitter').addEventListener('click', quitterPlein);
  $('vmBasculeValide').addEventListener('click', () => document.body.classList.remove('vm-essai-seul'));
  $('vmBasculeEssai').addEventListener('click', () => document.body.classList.add('vm-essai-seul'));
  document.addEventListener('click', (e) => { if (!e.target.closest('.vm-opts')) fermerTout(); });
  document.addEventListener('keydown', clavier);
  const changePlein = () => { if (!enPleinEcran) return; if (!pleinDemandeNatif() && pleinNatif) sortiePleinEcran(); else calerPlein(); }; // sorti par Échap, ou redimensionné
  for (const ev of ['fullscreenchange', 'webkitfullscreenchange']) document.addEventListener(ev, changePlein);
  for (const ev of ['resize', 'orientationchange']) window.addEventListener(ev, () => { if (enPleinEcran) calerPlein(); });
  for (const ev of ['mousemove', 'pointerdown', 'keydown', 'touchstart']) document.addEventListener(ev, veilleScene);
  document.addEventListener('visibilitychange', () => {
    S.acc = 0;
    if (document.hidden) { // onglet caché : la figure ne se calcule plus (boucle), le morceau se met en pause
      if ((S.source === 'morceau' || S.source === 'fichier') && !S.enPause && A.el && !A.el.paused) { A.el.pause(); S.pauseCache = true; }
    } else if (S.pauseCache) reprendre(); // retour sur l'onglet : le contexte et le morceau reprennent (sinon le bouton redit « Écouter »)
    else if (S.source && A.ctx && A.ctx.state !== 'running') reprendre();
  });
  window.addEventListener('pageshow', (e) => { if (e.persisted && S.source && A.ctx && A.ctx.state !== 'running') reprendre(); });
  if (navigator.mediaDevices && navigator.mediaDevices.addEventListener) navigator.mediaDevices.addEventListener('devicechange', listerEntrees);
  window.addEventListener('pagehide', () => { arreterSource(); if (A.fichierUrl) URL.revokeObjectURL(A.fichierUrl); });
  requestAnimationFrame(boucle);
  window.__voirSaMusique = { S, M, fiche: ficheDe, etat: () => ({ source: S.source, motif: valide.dernier.motif, motifEssai: essaiF.dernier.motif, fondu: Math.min(valide.dernier.fondu, essaiF.dernier.fondu), valide: { ...valCfg }, essai: { ...esel }, fps: S.fps, tuileEssai: S.tuileEssai, teinte: S.teinte, constructions: S.constructions, blocs: [...S.blocs.keys()], n: valide.dernier && S.blocs.get(valCfg.col).n, msVoisins: Object.fromEntries([...S.blocs].map(([k, b]) => [k, b.msVoisins || 0])), memoireJs: performance.memory ? performance.memory.usedJSHeapSize : null }), arreterSource, lireElement, tuile, tuilesParCote, infosAppareil, lienDirect, parametres, appliquerMode, contexte: () => A.ctx, elementAudio: () => A.el, caseAttendue: () => tuilePleinEcran($('vmPleinToile')) / M.GRILLE[valCfg.fmt] };
}
