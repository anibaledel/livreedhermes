// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 9 décembre 2026
//
// citation-zenodo.js — la date de dépôt, la version et le bloc « Citer ce travail », tirés de l'instantané des fiches Zenodo
// (data/zenodo/depots.json). Lu par scripts/build-resumes.js (pages /travaux/<id>.html) et scripts/build-citer-galeries.js (galeries).
// Rien n'est inventé : un DOI absent de l'instantané n'a ni date ni version ici, et le bloc le dit.
'use strict';
const fs = require('fs');
const path = require('path');
const ZEN = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'zenodo', 'depots.json'), 'utf8'));
const PAR_ID = new Map(ZEN.depots.map((d) => [String(d.id_version), d]));
const RELEVE = String(ZEN.recupere_le_utc || '').slice(0, 10);
const LICENCES = { 'cc-by-4.0': 'CC BY 4.0', 'cc-by-nc-4.0': 'CC BY-NC 4.0', 'agpl-v3': 'AGPL-3.0', 'agpl-3.0': 'AGPL-3.0', 'apgl-v3': "AGPL-3.0 (la fiche Zenodo écrit « apgl-v3 »)" };
const MOIS = { es: ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'], th: ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'], en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'] };
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const dateLongue = (iso, l) => { const [y, m, d] = iso.split('-').map(Number); if (l === 'fr') return `${d === 1 ? '1er' : d} ${MOIS.fr[m - 1]} ${y}`; if (l === 'es') return `${d} de ${MOIS.es[m - 1]} de ${y}`; if (l === 'th') return `${d} ${MOIS.th[m - 1]} ${y}`; return `${MOIS.en[m - 1]} ${d}, ${y}`; };

function fiche(doiVersion) {
  if (!doiVersion) return null;
  const d = PAR_ID.get(String(doiVersion).replace(/^.*zenodo\./, ''));
  if (!d) return null;
  // un PDF direct de la fiche, seulement s'il est unique ou s'il s'appelle manuscript*.pdf : jamais un PDF choisi au hasard parmi plusieurs
  const pdfs = (d.fichiers || []).filter((f) => /\.pdf$/i.test(f.nom));
  const pdf = pdfs.length === 1 ? pdfs[0] : (pdfs.find((f) => /^manuscript.*\.pdf$/i.test(f.nom)) || null);
  return { doi: `10.5281/zenodo.${d.id_version}`, titre: d.titre, version: d.version, date: d.publication_date, licence: LICENCES[d.licence] || d.licence || null,
    pdf: pdf ? `https://zenodo.org/records/${d.id_version}/files/${encodeURIComponent(pdf.nom)}` : null };
}

// la ligne « version et date de dépôt » des pages de travail
function ligneVersionDate(doiVersion, l) {
  const f = fiche(doiVersion);
  if (!f) return doiVersion ? (l === 'fr' ? "fiche Zenodo absente de l'instantané : version et date non relevées" : 'Zenodo record absent from the snapshot: version and date not retrieved') : (l === 'fr' ? 'pas de dépôt Zenodo' : 'no Zenodo deposit');
  return l === 'fr' ? `${f.version ? `version ${esc(f.version)}, ` : 'pas de numéro de version sur la fiche, '}déposée le ${dateLongue(f.date, 'fr')} (fiche Zenodo relevée le ${dateLongue(RELEVE, 'fr')})` : `${f.version ? `version ${esc(f.version)}, ` : 'no version number on the record, '}deposited on ${dateLongue(f.date, 'en')} (Zenodo record retrieved on ${dateLongue(RELEVE, 'en')})`;
}


// BibTeX et RIS de la fiche (mêmes champs que la ligne de citation ; rien n'est ajouté qui ne soit sur la fiche)
function exportCitation(f, l) {
  const an = f.date.slice(0, 4), [, m] = f.date.split('-');
  const cle = `amiot${an}_zenodo${f.doi.replace(/^.*zenodo\./, '')}`;
  const bib = ['@misc{' + cle + ',', '  author = {Amiot, Anibal Edelberto},', `  title = {{${f.titre}}},`, `  year = {${an}},`, `  month = {${Number(m)}},`]
    .concat(f.version ? [`  version = {${f.version}},`] : [])
    .concat(['  publisher = {Zenodo},', `  doi = {${f.doi}},`, `  url = {https://doi.org/${f.doi}}`, '}']).join('\n');
  const ris = ['TY  - GEN', 'AU  - Amiot, Anibal Edelberto', `TI  - ${f.titre}`, `PY  - ${an}`, `DA  - ${f.date.replace(/-/g, '/')}`]
    .concat(f.version ? [`ET  - ${f.version}`] : [])
    .concat(['PB  - Zenodo', `DO  - ${f.doi}`, `UR  - https://doi.org/${f.doi}`, 'ER  - ']).join('\n');
  const S = { fr: 'Exporter la citation (BibTeX, RIS)', en: 'Export the citation (BibTeX, RIS)', es: 'Exportar la cita (BibTeX, RIS)', th: 'ส่งออกการอ้างอิง (BibTeX, RIS)' }[l];
  return `<details class="rs-export"><summary>${S}</summary>\n<pre class="rs-bibtex" lang="en">${esc(bib)}</pre>\n<pre class="rs-ris" lang="en">${esc(ris)}</pre>\n</details>\n`;
}

// Les autres versions d'un même concept, lues dans les réponses brutes du dernier instantané (rec-*.json, champ conceptrecid) :
// une version qui n'y figure pas n'est pas listée, rien n'est reconstitué.
const BRUT = (() => {
  const base = path.join(__dirname, '..', 'data', 'zenodo', 'brut');
  const dossiers = fs.readdirSync(base).filter((n) => /^\d{4}-\d{2}-\d{2}$/.test(n)).sort();
  const dossier = path.join(base, dossiers[dossiers.length - 1]);
  const parConcept = new Map();
  for (const f of fs.readdirSync(dossier).filter((n) => /^rec-\d+\.json$/.test(n))) {
    const r = JSON.parse(fs.readFileSync(path.join(dossier, f), 'utf8'));
    const c = String(r.conceptrecid || '');
    if (!c || !r.metadata || String(r.id) === c) continue; // la fiche portant l'identifiant du concept est un alias de la dernière version, pas une version
    if (!parConcept.has(c)) parConcept.set(c, []);
    if (parConcept.get(c).some((x) => x.id === String(r.id))) continue; // une même fiche ne compte qu'une fois
    parConcept.get(c).push({ id: String(r.id), version: r.metadata.version || null, date: r.metadata.publication_date, licence: (r.metadata.license && r.metadata.license.id) || null });
  }
  return parConcept;
})();

function blocAnterieures(doiConcept, doiVersion, l, opts = {}) {
  if (!doiConcept || !doiVersion) return '';
  const toutes = BRUT.get(String(doiConcept).replace(/^.*zenodo\./, '')) || [];
  const courant = String(doiVersion).replace(/^.*zenodo\./, '');
  const cur = toutes.find((v) => v.id === courant);
  if (!cur) return '';
  const T = {
    fr: { ant: 'Versions antérieures', plus: 'Version plus récente', sans: 'sans numéro de version', v: 'version', note: "Versions présentes dans l'instantané des fiches Zenodo ; une version absente de l'instantané n'est pas listée." },
    en: { ant: 'Earlier versions', plus: 'Newer version', sans: 'no version number', v: 'version', note: 'Versions present in the Zenodo records snapshot; a version missing from the snapshot is not listed.' },
    es: { ant: 'Versiones anteriores', plus: 'Versión más reciente', sans: 'sin número de versión', v: 'versión', note: 'Versiones presentes en la instantánea de las fichas de Zenodo; una versión ausente no se lista. (traducción para revisar)' },
    th: { ant: 'เวอร์ชันก่อนหน้า', plus: 'เวอร์ชันที่ใหม่กว่า', sans: 'ไม่มีหมายเลขเวอร์ชัน', v: 'เวอร์ชัน', note: 'เวอร์ชันที่มีอยู่ในสำเนาหน้า Zenodo ที่บันทึกไว้ เวอร์ชันที่ไม่อยู่ในสำเนาจะไม่แสดง (แปลรอการตรวจทาน)' },
  }[l];
  const ordre = (a, b) => (b.date + b.id).localeCompare(a.date + a.id);
  const ligne = (v) => `<li>${v.version ? `${T.v} ${esc(v.version)}` : T.sans}, <time datetime="${v.date}">${dateLongue(v.date, l)}</time> — <a href="https://doi.org/10.5281/zenodo.${v.id}">doi:10.5281/zenodo.${v.id}</a></li>`; // la licence d'une ancienne version n'est plus affichée (2026-12, prompt 494) : la licence courante est dans la ligne « Licence » de la page
  const avant = toutes.filter((v) => v.id !== courant && (v.date + v.id) < (cur.date + cur.id)).sort(ordre);
  const apres = toutes.filter((v) => v.id !== courant && (v.date + v.id) > (cur.date + cur.id)).sort(ordre);
  let out = '';
  if (apres.length) out += `<p class="rs-meta">${T.plus} : ${apres.map((v) => `<a href="https://doi.org/10.5281/zenodo.${v.id}">doi:10.5281/zenodo.${v.id}</a> (${v.version ? esc(v.version) : T.sans}, ${dateLongue(v.date, l)})`).join(' ; ')}</p>\n`;
  if (avant.length) out += `<details class="rs-anterieures"><summary>${T.ant} (${avant.length})</summary>\n<ul class="rs-liste">\n${avant.map(ligne).join('\n')}\n</ul>\n<p class="rs-meta">${T.note}</p>\n</details>\n`;
  return out;
}

// le bloc « Citer ce travail » : auteur, titre, DOI de version, licence, date
function blocCiter(doiVersion, l, opts = {}) {
  const f = fiche(doiVersion);
  const TT = {
    fr: { h: 'Citer ce travail', auteur: 'Auteur', titre: 'Titre', version: 'Version', doi: 'DOI de la version', licence: 'Licence', date: 'Date de dépôt', non: "Pas de DOI : ce travail n'est pas déposé sur Zenodo ; ne pas le citer comme publié.", abs: "La fiche Zenodo de ce DOI n'est pas dans l'instantané : rien n'est affiché de la version ni de la date.", rel: `Données de la fiche Zenodo relevée le ${dateLongue(RELEVE, 'fr')}.` },
    en: { h: 'Cite this work', auteur: 'Author', titre: 'Title', version: 'Version', doi: 'Version DOI', licence: 'Licence', date: 'Deposit date', non: 'No DOI: this work is not deposited on Zenodo; do not cite it as published.', abs: 'The Zenodo record for this DOI is not in the snapshot: nothing is shown for version or date.', rel: `Data from the Zenodo record retrieved on ${dateLongue(RELEVE, 'en')}.` },
    es: { h: 'Citar este trabajo', auteur: 'Autor', titre: 'Título', version: 'Versión', doi: 'DOI de la versión', licence: 'Licencia', date: 'Fecha de depósito', non: 'Sin DOI: este trabajo no está depositado en Zenodo; no se cita como publicado.', abs: 'La ficha de Zenodo de este DOI no está en la instantánea: no se muestra ni la versión ni la fecha.', rel: `Datos de la ficha de Zenodo consultada el ${dateLongue(RELEVE, 'es')}. (traducción para revisar)` },
    th: { h: 'อ้างอิงผลงานนี้', auteur: 'ผู้เขียน', titre: 'ชื่อเรื่อง', version: 'เวอร์ชัน', doi: 'DOI ของเวอร์ชัน', licence: 'สัญญาอนุญาต', date: 'วันที่ฝากเก็บ', non: 'ไม่มี DOI: ผลงานนี้ไม่ได้ฝากไว้ที่ Zenodo อย่าอ้างอิงว่าเผยแพร่แล้ว', abs: 'ไม่พบข้อมูล Zenodo ของ DOI นี้ในสำเนาที่บันทึกไว้ จึงไม่แสดงเวอร์ชันและวันที่', rel: `ข้อมูลจากหน้า Zenodo ที่ดึงมาเมื่อ ${dateLongue(RELEVE, 'th')} (แปลรอการตรวจทาน)` },
  };
  const T = { ...TT[l], h: opts.titre || TT[l].h };
  const note = opts.note ? `<p class="rs-meta">${esc(opts.note[l])}</p>\n` : '';
  if (!doiVersion) return `<h2 id="citer${l === 'fr' ? '' : '-' + l}">${T.h}</h2>\n${note}<p>${T.non}</p>\n`;
  if (!f) return `<h2 id="citer${l === 'fr' ? '' : '-' + l}">${T.h}</h2>\n${note}<p>${T.abs} <a href="https://doi.org/${esc(doiVersion)}">doi:${esc(doiVersion)}</a></p>\n`;
  const an = f.date.slice(0, 4);
  const ligne = `Amiot, Anibal Edelberto (${an}). ${esc(f.titre)} ${f.version ? ` (${({ fr: 'version', en: 'version', es: 'versión', th: 'เวอร์ชัน' })[l]} ${esc(f.version)})` : ''}. Zenodo. https://doi.org/${f.doi}`;
  return `<h2 id="citer${l === 'fr' ? '' : '-' + l}">${T.h}</h2>\n${note}<p class="rs-citation">${ligne}</p>\n<dl class="rs-citer">\n<dt>${T.auteur}</dt><dd>Anibal Edelberto Amiot</dd>\n<dt>${T.titre}</dt><dd>${esc(f.titre)}</dd>\n<dt>${T.version}</dt><dd>${f.version ? esc(f.version) : '—'}</dd>\n<dt>${T.doi}</dt><dd><a href="https://doi.org/${f.doi}">doi:${f.doi}</a></dd>\n<dt>${T.licence}</dt><dd>${opts.licence ? esc(opts.licence[l] || opts.licence.fr) : f.licence ? esc(f.licence) : '—'}</dd>\n<dt>${T.date}</dt><dd><time datetime="${f.date}">${dateLongue(f.date, l)}</time></dd>\n</dl>\n${exportCitation(f, l)}<p class="rs-meta">${T.rel}</p>\n`;
}
module.exports = { fiche, ligneVersionDate, blocCiter, blocAnterieures, RELEVE, dateLongue };
