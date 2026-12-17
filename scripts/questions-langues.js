// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Anibal Edelberto Amiot
// Date des travaux : 9 décembre 2026
//
// questions-langues.js — les pages de questions en espagnol et en thaï : es/preguntas/<id>.html et th/questions/<id>.html.
// Les traductions vivent dans data/questions-es.json et data/questions-th.json (une entrée par travail, par question : q, r, s = renvoi à la section).
// Elles sont des traductions du français et de l'anglais, à relire : la page le dit. Une page n'est écrite que si TOUTES les questions du travail
// sont traduites ; le statut, la date et les scripts viennent des données du travail (data/resumes.json), jamais d'une traduction.
'use strict';
const fs = require('fs');
const path = require('path');
const CZ = require('./citation-zenodo.js');
const RACINE = path.join(__dirname, '..');
let C = null;
let Q = null;
const init = (ctx, q) => { C = ctx; Q = q; };

const DATA = {};
for (const l of ['es', 'th']) {
  const f = path.join(RACINE, 'data', `questions-${l}.json`);
  DATA[l] = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : { themes: {}, questions: {} };
}
const DIR = { es: 'es/preguntas', th: 'th/questions' };

const LB = {
  es: {
    statut: 'Estado', lien: 'enlace a esta pregunta', h1: (t) => `Preguntas sobre « ${t} »`, autor: 'Autor', trabajo: 'Trabajo', deposito: 'Depósito Zenodo (DOI)',
    aviso: 'Traducción del francés y del inglés, para revisar. El estado de cada respuesta es el de la versión francesa.', volver: 'Página del trabajo (en francés)', fr: 'Preguntas en francés e inglés (fr)',
    desc: (n, t, a, o) => `${n} preguntas sobre « ${t} » (${a}, ORCID ${o}): definiciones, recuentos, pruebas y límites, con su estado y su script. Traducción para revisar.`,
    sin: 'sin DOI', rel: 'relanzado el', reg: 'registro', por: 'por',
    ST: {
      article: 'enunciado del artículo', definition: 'definición del autor, fechada (léxico)', rappele: 'resultado recordado de otro trabajo, no recalculado aquí', rapporte: 'tomado del depósito, no recalculado', ouvert: 'abierto: no demostrado',
      script: 'reproducido por el script indicado, relanzado el 4 de diciembre de 2026 desde el paquete de scripts v1.1',
      soumission: 'comprobado de forma independiente el 4 de diciembre de 2026 con un script del paquete de envío; ese script se entrega con el envío y no está en la versión 1.1 publicada; publicación por confirmar',
      recompte: 'recontado el 4 de diciembre de 2026 sobre el archivo público del depósito, mediante una comprobación local no incluida en el depósito', reproduit: 'reproducido por', limite: 'límite declarado por el autor en su texto',
    },
  },
  th: {
    statut: 'สถานะ', lien: 'ลิงก์ไปยังคำถามนี้', h1: (t) => `คำถามเกี่ยวกับ « ${t} »`, autor: 'ผู้เขียน', trabajo: 'ผลงาน', deposito: 'การฝากที่ Zenodo (DOI)',
    aviso: 'แปลจากภาษาฝรั่งเศสและภาษาอังกฤษ รอการตรวจทาน สถานะของแต่ละคำตอบเป็นสถานะของฉบับภาษาฝรั่งเศส', volver: 'หน้าของผลงาน (ภาษาฝรั่งเศส)', fr: 'คำถามภาษาฝรั่งเศสและอังกฤษ (fr)',
    desc: (n, t, a, o) => `${n} คำถามเกี่ยวกับ « ${t} » (${a}, ORCID ${o}): นิยาม จำนวน การพิสูจน์ และข้อจำกัด พร้อมสถานะและสคริปต์ แปลรอการตรวจทาน`,
    sin: 'ไม่มี DOI', rel: 'รันซ้ำเมื่อ', reg: 'บันทึก', por: 'โดย',
    ST: {
      article: 'ข้อความจากบทความ', definition: 'นิยามของผู้เขียน ระบุวันที่ (พจนานุกรม)', rappele: 'ผลที่อ้างจากงานอื่น ไม่ได้คำนวณใหม่ที่นี่', rapporte: 'อ้างจากที่ฝากเก็บ ไม่ได้คำนวณใหม่', ouvert: 'ยังเปิดอยู่: ยังไม่ได้พิสูจน์',
      script: 'ทำซ้ำโดยสคริปต์ที่ระบุ รันซ้ำเมื่อ 4 ธันวาคม 2026 จากชุดสคริปต์ v1.1',
      soumission: 'ตรวจสอบอย่างอิสระเมื่อ 4 ธันวาคม 2026 ด้วยสคริปต์ของชุดที่ส่งตีพิมพ์ สคริปต์นี้ส่งไปพร้อมการส่งบทความและไม่อยู่ในเวอร์ชัน 1.1 ที่เผยแพร่ รอการยืนยันการเผยแพร่',
      recompte: 'นับใหม่เมื่อ 4 ธันวาคม 2026 บนไฟล์สาธารณะของที่ฝากเก็บ ด้วยการตรวจในเครื่องที่ไม่ได้เก็บไว้ในที่ฝากเก็บ', reproduit: 'ทำซ้ำโดย', limite: 'ข้อจำกัดที่ผู้เขียนระบุไว้ในข้อความ',
    },
  },
};

const trad = (t, l) => (DATA[l].questions || {})[t.id] || null;
const complet = (t, l) => { const x = trad(t, l); return !!x && (t.questions || []).length > 0 && t.questions.every((q) => x[q.id] && x[q.id].q && x[q.id].r); };
const urlQuestionsL = (t, l) => `${C.SITE}/${DIR[l]}/${t.id}.html`;

function statutL(t, q, l, x) {
  const L = LB[l];
  const c = q.statut.code;
  let base = L.ST[c];
  const sec = x[q.id].s;
  if (sec && (c === 'article' || c === 'limite')) base += `, ${sec}`;
  const sc = (q.scripts || []).map((s) => { const y = C.scrParId.get(s); return y ? `<a href="${C.urlScript(s)}" hreflang="fr">${C.esc(y.nom)}</a>` : ''; }).join(', ');
  const ss = (q.scripts_soumission || []).map((s) => `<code>${C.esc(s)}</code>`).join(', ');
  let rep = '';
  if (c === 'reproduit') {
    const lst = (q.depot_scripts || []).map((p) => `<code>${C.esc(p)}</code>`).join(', ');
    const jr = (q.journaux || []).map((j) => `<a href="${C.SITE}/${C.esc(j)}">${C.esc(path.basename(j))}</a>`).join(', ');
    rep = ` ${lst}, ${L.rel} ${CZ.dateLongue(q.statut.date, l)} (${L.reg} : ${jr})${sec ? ` · ${C.esc(sec)}` : ''}`;
  }
  return `${C.esc(base)}${sc ? ` : ${sc}` : ''}${ss ? ` : ${ss}` : ''}${rep}`;
}

function pageQuestionsL(t, l) {
  const L = LB[l];
  const x = trad(t, l);
  const th = DATA[l].themes[t.id] || {};
  const url = urlQuestionsL(t, l);
  const doi = t.doi_version || t.doi_concept;
  const titre = t.titre.en;
  const grupos = [];
  const m = new Map();
  for (const q of t.questions) { const k = q.theme.code; if (!m.has(k)) { m.set(k, { code: k, nom: th[k] || q.theme.en, qs: [] }); grupos.push(m.get(k)); } m.get(k).qs.push(q); }
  const cuerpo = grupos.map((g) => `<h2>${C.esc(g.nom)}</h2>\n${g.qs.map((q) => `<h3 id="${q.id}">${C.esc(x[q.id].q)}</h3>\n<p>${C.esc(x[q.id].r)}</p>\n<p class="rs-statut">${L.statut} : ${statutL(t, q, l, x)} · <a href="${url}#${q.id}">${L.lien}</a></p>`).join('\n')}`).join('\n');
  const ldObj = {
    '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url, url, name: L.h1(titre), inLanguage: l, author: C.auteurLd, about: C.urlTravail(t.id),
    ...(doi ? { identifier: C.doiUrl(doi) } : {}), isAccessibleForFree: true,
    mainEntity: t.questions.map((q) => ({ '@type': 'Question', name: x[q.id].q, answerCount: 1, acceptedAnswer: { '@type': 'Answer', text: x[q.id].r } })),
  };
  const head = C.DOCTYPE(`${L.h1(titre)} — Anibal Amiot`, L.desc(t.questions.length, titre, C.AUTEUR.nom, C.AUTEUR.orcid), url, '', true).replace('<html lang="fr">', `<html lang="${l}">`);
  return `${head}
<!-- @main:start -->
<main id="contenu">
<div class="profile-body"><div class="profile-section">
<h1>${C.esc(L.h1(titre))}</h1>
<!-- @langues:start — engendré depuis scripts/langues.js, ne pas éditer ici (voir scripts/build-header.js) -->
<!-- @langues:end -->
<p><strong>${L.autor}</strong> : ${C.esc(C.AUTEUR.nom)} (<a href="${C.ORCID_URL}">ORCID ${C.AUTEUR.orcid}</a>) · <strong>${L.trabajo}</strong> : <a href="${C.urlTravail(t.id)}" hreflang="fr">${C.esc(titre)} (fr)</a> · <strong>${L.deposito}</strong> : ${doi ? C.lienDoi(doi) : L.sin}</p>
<p class="rs-corpus">${L.aviso}</p>
${cuerpo}
<p><a href="${C.urlTravail(t.id)}" hreflang="fr">${L.volver}</a> · <a href="${Q.urlQuestions(t)}" hreflang="fr">${L.fr}</a></p>
</div></div>
</main>
<!-- @main:end -->
${C.ld(ldObj)}
${C.FIN}`;
}

// les pages écrites (chemin → HTML) et, pour chaque travail, les langues disponibles
function pages() {
  const out = new Map();
  for (const t of C.RES.travaux) for (const l of ['es', 'th']) if (complet(t, l)) out.set(`${DIR[l]}/${t.id}.html`, pageQuestionsL(t, l));
  return out;
}
const langues = (t) => ['es', 'th'].filter((l) => complet(t, l));

// données : une traduction pour une question absente, ou incomplète, est une erreur (une page à moitié traduite dirait faux)
function verifier() {
  for (const l of ['es', 'th']) {
    for (const [id, qs] of Object.entries(DATA[l].questions || {})) {
      const t = C.RES.travaux.find((x) => x.id === id);
      if (!t) { C.echec(`questions-${l}.json : travail inconnu « ${id} »`); continue; }
      const ids = new Set((t.questions || []).map((q) => q.id));
      for (const [qid, v] of Object.entries(qs)) {
        if (!ids.has(qid)) C.echec(`questions-${l}.json : ${id}/${qid} n'existe pas dans data/resumes.json`);
        if (!v.q || !v.r) C.echec(`questions-${l}.json : ${id}/${qid} sans q ou sans r`);
      }
    }
  }
}
module.exports = { init, pages, langues, verifier, urlQuestionsL, complet, DIR };
