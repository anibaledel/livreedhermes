#!/usr/bin/env node
/* ============================================================
   Liste des dépôts (Zenodo) d'Anibal Amiot, depuis data/travaux.json.

   Une liste de dépôts se met à jour souvent — nouvelle version, nouveau
   DOI, licence changée — et elle était recopiée à la main dans quatre
   fichiers qui finissaient par se contredire (versions, licences, DOI
   d'une fiche remplacée). Ce script les écrit tous depuis la même source :

     travaux.html        la liste (zone @travaux) et le JSON-LD (zone @travaux-ld)
     en/works/index.html les mêmes, en anglais
     CITATION.cff        le bloc references: (tout dépôt sauf le livre,
                         déjà en preferred-citation)
     llms.txt            la section des dépôts (zone @travaux)

   Le JSON-LD décrit chaque dépôt par son DOI « toutes versions » (@id,
   identifier, sameAs) — celui qu'il faut citer — et sa dernière version
   connue en workExample, pour que moteurs et assistants relient les deux.

   Usage : node scripts/build-travaux.js            écrit les fichiers
           node scripts/build-travaux.js --verifie  échoue si l'un est périmé
   ============================================================ */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
// Registre fusionné : versions, DOI et statuts viennent de research/status.json (scripts/travaux-donnees.js).
const DONNEES = require('./travaux-donnees.js').charger();
const SITE = 'https://anibal-amiot.com';
const AUTEUR = `${SITE}/a-propos.html#anibal-amiot`;

const escapeHtml = (s) => String(s).replace(/[&<>"']/g, (c) =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const doiUrl = (doi) => `https://doi.org/${doi}`;

const TYPES = {
  book: { schema: 'Book', cff: 'book', fr: 'Livre', en: 'Book', zh: '书籍', ru: 'Книга', pt: 'Livro', hi: 'पुस्तक', de: 'Buch', it: 'Libro', ja: '書籍', es: 'Libro', th: 'หนังสือ' },
  preprint: { schema: 'ScholarlyArticle', cff: 'article', fr: 'Prépublication', en: 'Preprint', zh: '预印本', ru: 'Препринт', pt: 'Pré-publicação', hi: 'प्रीप्रिंट', de: 'Preprint', it: 'Preprint', ja: 'プレプリント', es: 'Preprint', th: 'พรีพรินต์' },
  article: { schema: 'ScholarlyArticle', cff: 'article', fr: 'Article', en: 'Article', zh: '论文', ru: 'Статья', pt: 'Artigo', hi: 'लेख', de: 'Artikel', it: 'Articolo', ja: '論文', es: 'Artículo', th: 'บทความ' },
  dataset: { schema: 'Dataset', cff: 'data', fr: 'Jeu de données', en: 'Dataset', zh: '数据集', ru: 'Набор данных', pt: 'Conjunto de dados', hi: 'डेटासेट', de: 'Datensatz', it: 'Dataset', ja: 'データセット', es: 'Conjunto de datos', th: 'ชุดข้อมูล' },
  software: { schema: 'SoftwareSourceCode', cff: 'software', fr: 'Code et données', en: 'Code and data', zh: '代码与数据', ru: 'Код и данные', pt: 'Código e dados', hi: 'कोड और डेटा', de: 'Code und Daten', it: 'Codice e dati', ja: 'コードとデータ', es: 'Código y datos', th: 'โค้ดและข้อมูล' },
  repository: { schema: 'SoftwareSourceCode', cff: 'software', fr: 'Dépôt de code', en: 'Code repository', zh: '代码仓库', ru: 'Репозиторий кода', pt: 'Repositório de código', hi: 'कोड रिपॉज़िटरी', de: 'Code-Repository', it: 'Repository di codice', ja: 'コードリポジトリ', es: 'Repositorio de código', th: 'คลังโค้ด' },
  report: { schema: 'Report', cff: 'report', fr: 'Compte rendu', en: 'Report', zh: '报告', ru: 'Отчёт', pt: 'Relatório', hi: 'प्रगति-विवरण', de: 'Bericht', it: 'Resoconto', ja: '報告', es: 'Informe', th: 'รายงาน' },
};
const LICENCES = {
  'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/',
  'CC BY-NC 4.0': 'https://creativecommons.org/licenses/by-nc/4.0/',
  'AGPL v3': 'https://www.gnu.org/licenses/agpl-3.0.html',
};
for (const d of DONNEES.depots) {
  if (!TYPES[d.type]) throw new Error(`data/travaux.json : type inconnu « ${d.type} » (${d.titre})`);
  if (d.licence && !LICENCES[d.licence]) throw new Error(`data/travaux.json : licence inconnue « ${d.licence} » (${d.titre})`);
  if (!DONNEES.sections.some((s) => s.id === d.section)) throw new Error(`data/travaux.json : section inconnue « ${d.section} » (${d.titre})`);
  if (!d.doi && !d.url && !d.research_id) throw new Error(`data/travaux.json : ni doi ni url (${d.titre})`);
}

const MOIS = {
  fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
  en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
  // le russe date au génitif : « 12 сентября 2026 г. »
  pt: ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'],
  hi: ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
  de: ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'],
  it: ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'],
  es: ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
  th: ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'],
  ru: ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'],
};
function dateLisible(iso, lang) {
  const [a, m, j] = iso.split('-').map(Number);
  if (lang === 'zh' || lang === 'ja') return `${a}年${m}月${j}日`;
  if (lang === 'de') return `${j}. ${MOIS.de[m - 1]} ${a}`;
  if (lang === 'it') return `${j === 1 ? '1º' : j} ${MOIS.it[m - 1]} ${a}`;
  if (lang === 'ru') return `${j} ${MOIS.ru[m - 1]} ${a} г.`;
  if (lang === 'es') return `${j === 1 ? '1.º' : j} de ${MOIS.es[m - 1]} de ${a}`;
  if (lang === 'th') return `${j} ${MOIS.th[m - 1]} ${a}`;
  if (lang === 'pt') return `${j} de ${MOIS.pt[m - 1]} de ${a}`;
  if (lang === 'hi') return `${j} ${MOIS.hi[m - 1]} ${a}`;
  return lang === 'fr' ? `${j === 1 ? '1er' : j} ${MOIS.fr[m - 1]} ${a}` : `${MOIS.en[m - 1]} ${j}, ${a}`;
}

const T = {
  fr: { statut: 'statut', toutes: 'toutes versions, à citer', version: 'version', cetteVersion: 'DOI de cette version', premiere: 'première version le', anterieur: 'voir aussi la' },
  en: { statut: 'status', toutes: 'all versions, to cite', version: 'version', cetteVersion: 'DOI of this version', premiere: 'first version', anterieur: 'see also the' },
  // Chinois et russe (lot « six langues »), portugais et hindi (2026-10-04) : à relire, voir TODO-RELECTURE.md.
  zh: { statut: '状态', toutes: '所有版本，引用请用此 DOI', version: '版本', cetteVersion: '本版本的 DOI', premiere: '首版于', anterieur: '另见' },
  pt: { statut: 'estado', toutes: 'todas as versões, a citar', version: 'versão', cetteVersion: 'DOI desta versão', premiere: 'primeira versão em', anterieur: 'ver também a' },
  hi: { statut: 'स्थिति', toutes: 'सभी संस्करण, उद्धरण के लिए', version: 'संस्करण', cetteVersion: 'इस संस्करण का DOI', premiere: 'पहला संस्करण', anterieur: 'यह भी देखें:' },
  de: { statut: 'Status', toutes: 'alle Versionen, zum Zitieren', version: 'Version', cetteVersion: 'DOI dieser Version', premiere: 'erste Version am', anterieur: 'siehe auch die' },
  it: { statut: 'stato', toutes: 'tutte le versioni, da citare', version: 'versione', cetteVersion: 'DOI di questa versione', premiere: 'prima versione il', anterieur: 'vedi anche la' },
  ja: { statut: '状態', toutes: '全バージョン、引用用', version: 'バージョン', cetteVersion: 'このバージョンの DOI', premiere: '初版：', anterieur: '関連：' },
  es: { statut: 'estado', toutes: 'todas las versiones, para citar', version: 'versión', cetteVersion: 'DOI de esta versión', premiere: 'primera versión el', anterieur: 'véase también la' },
  th: { statut: 'สถานะ', toutes: 'ทุกฉบับ ใช้อ้างอิงเลขนี้', version: 'ฉบับ', cetteVersion: 'DOI ของฉบับนี้', premiere: 'ฉบับแรกเมื่อ', anterieur: 'ดูเพิ่มที่' },
  ru: { statut: 'статус', toutes: 'все версии, для цитирования', version: 'версия', cetteVersion: 'DOI этой версии', premiere: 'первая версия —', anterieur: 'см. также' },
};
// Le tableau des versions de référence, en tête de chaque liste : les mêmes
// versions, DOI de version et dates que la liste, tirés de research/status.json
// (via travaux-donnees.js), avec la date de dernière mise à jour du fichier.
// Libellés zh/ru/pt/hi : à relire (TODO-RELECTURE.md).
const VERSIONS_REF = {
  fr: { titre: 'Versions de référence', col: ['Dépôt', 'Version', 'DOI de la version', 'Date'], maj: (d) => `Tableau tiré de research/status.json, mis à jour le ${d}.` },
  en: { titre: 'Reference versions', col: ['Deposit', 'Version', 'Version DOI', 'Date'], maj: (d) => `Table drawn from research/status.json, last updated ${d}.` },
  zh: { titre: '参考版本', col: ['存档', '版本', '版本 DOI', '日期'], maj: (d) => `本表取自 research/status.json，最后更新于 ${d}。` },
  de: { titre: 'Referenzversionen', col: ['Hinterlegung', 'Version', 'DOI der Version', 'Datum'], maj: (d) => `Tabelle aus research/status.json, zuletzt aktualisiert am ${d}.` },
  it: { titre: 'Versioni di riferimento', col: ['Deposito', 'Versione', 'DOI della versione', 'Data'], maj: (d) => `Tabella tratta da research/status.json, aggiornata il ${d}.` },
  ja: { titre: '参照バージョン', col: ['寄託', 'バージョン', 'バージョンの DOI', '日付'], maj: (d) => `この表は research/status.json から作成。最終更新：${d}。` },
  es: { titre: 'Versiones de referencia', col: ['Depósito', 'Versión', 'DOI de la versión', 'Fecha'], maj: (d) => `Tabla tomada de research/status.json, actualizada el ${d}.` },
  th: { titre: 'ฉบับอ้างอิง', col: ['คลัง', 'ฉบับ', 'DOI ของฉบับ', 'วันที่'], maj: (d) => `ตารางนี้ดึงจาก research/status.json อัปเดตล่าสุด ${d}` },
  ru: { titre: 'Актуальные версии', col: ['Публикация', 'Версия', 'DOI версии', 'Дата'], maj: (d) => `Таблица составлена по research/status.json, обновлено ${d}.` },
  pt: { titre: 'Versões de referência', col: ['Depósito', 'Versão', 'DOI da versão', 'Data'], maj: (d) => `Tabela tirada de research/status.json, atualizada em ${d}.` },
  hi: { titre: 'संदर्भ संस्करण', col: ['जमा', 'संस्करण', 'संस्करण का DOI', 'तिथि'], maj: (d) => `यह तालिका research/status.json से ली गई है, अंतिम अद्यतन ${d}।` },
};
const MISE_A_JOUR = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'research', 'status.json'), 'utf8')).updated;
function versionsHtml(lang) {
  const v = VERSIONS_REF[lang];
  const lignes = DONNEES.depots.filter((d) => d.version || d.versionDoi).map((d) => {
    const doi = d.versionDoi ? `<a href="${doiUrl(d.versionDoi)}">doi:${d.versionDoi}</a>` : '—';
    return `          <tr><td data-label="${v.col[0]}">${escapeHtml(d.titre)}</td><td data-label="${v.col[1]}">${d.version ? escapeHtml(libelleVersion(d.version)) : '—'}</td><td data-label="${v.col[2]}">${doi}</td><td data-label="${v.col[3]}">${d.date ? dateLisible(d.date, lang) : '—'}</td></tr>`;
  });
  return `    <div class="profile-section versions-ref" id="versions-reference">\n      <h2>${v.titre}</h2>\n      <table>\n        <thead><tr>${v.col.map((c) => `<th scope="col">${c}</th>`).join('')}</tr></thead>\n        <tbody>\n${lignes.join('\n')}\n        </tbody>\n      </table>\n      <p class="maj">${v.maj(dateLisible(MISE_A_JOUR, lang))}</p>\n    </div>\n\n`;
}

// Chaque titre de section et chaque renvoi doivent exister dans chaque langue :
// un texte manquant afficherait « undefined » sur la page, sans erreur. La
// description d'un dépôt, elle, peut manquer dans une langue : elle n'est pas
// encore écrite par Anibal ni relue (décision du 7 octobre 2026 — rien ne parle
// en son nom sans sa relecture) ; la page omet alors la description dans cette
// langue au lieu d'en inventer une. Voir TODO-RELECTURE.md.
for (const lang of ['fr', 'en', 'es', 'th', 'zh', 'ru', 'pt', 'hi', 'de', 'it', 'ja']) {
  for (const x of [...DONNEES.sections, ...DONNEES.depots.flatMap((d) => [d.anterieur, d.renvoi]).filter(Boolean)]) {
    if (!x[lang]) throw new Error(`data/travaux.json : texte « ${lang} » manquant (${x.titre || x.id || x.doi})`);
  }
}

// Le registre recopie le champ version de la fiche Zenodo tel quel (« version
// 3.0 ») ; l'affichage, qui le précède déjà du mot « version », ne le répète pas.
const libelleVersion = (v) => v.replace(/^version\s+/i, '');


// Bloc « Vérifier » (prompt 330) : statique, sans JavaScript. Pour chaque dépôt qui
// porte `verifier` (identifiants de data/resultats-etablis.json), le script, la
// commande exacte et la ligne imprimée, recopiés du résultat établi — rien n'est
// inventé : un dépôt sans résultat établi n'a pas de bloc, seulement son DOI.
const RESULTATS = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'data', 'resultats-etablis.json'), 'utf8')).resultats.map((r) => [r.id, r]));
const VERIFIER = { fr: 'Vérifier', en: 'Verify', zh: '验证', ru: 'Проверить', es: 'Verificar', th: 'ตรวจสอบ', pt: 'Verificar', hi: 'सत्यापित करें', de: 'Prüfen', it: 'Verificare', ja: '検証' };
const { adresseDans } = require('./langues.js');
const { etatLabel, legendeHtml } = require('./etats.js');
function lienChiffres(lang) {
  const eq = adresseDans('chiffres-et-sources.html', lang);
  const u = `https://anibal-amiot.com/${String(eq).replace(/^\//, '')}`;
  return eq === 'chiffres-et-sources.html' && lang !== 'fr'
    ? `<a href="${u}" hreflang="fr">chiffres-et-sources.html</a> (fr)` : `<a href="${u}">${escapeHtml(String(eq).replace(/^\//, ''))}</a>`;
}
function verifierHtml(d, lang) {
  if (!d.verifier || !d.verifier.length) return '';
  const lignes = d.verifier.map((id) => {
    const r = RESULTATS[id];
    if (!r) throw new Error(`data/travaux.json : verifier « ${id} » absent de data/resultats-etablis.json (${d.titre})`);
    const s = r.script.chemin;
    const cmd = `${/\.mjs$/.test(s) ? 'node' : 'python3'} ${s}`;
    const pr = (r.preuves || []).flatMap((q) => q.lignes || [])[0];
    if (!pr) throw new Error(`resultats-etablis.json : « ${id} » sans ligne imprimée`);
    return `            <li><a href="https://github.com/anibaledel/livreedhermes/blob/main/${s}">${escapeHtml(s)}</a> — <code>${escapeHtml(cmd)}</code><br><code class="sortie">${escapeHtml(pr.trim())}</code></li>`;
  });
  const doi = d.doi ? `<a href="${doiUrl(d.doi)}">doi:${d.doi}</a> · ` : '';
  return `          <div class="travaux-verifier"><strong>${VERIFIER[lang]}</strong> · ${doi}${lienChiffres(lang)}\n          <ul>\n${lignes.join('\n')}\n          </ul></div>`;
}

function itemHtml(d, lang) {
  const t = T[lang];
  const lignes = [`        <li>`, `          <cite>${escapeHtml(d.titre)}</cite>`];
  if (d[lang]) lignes.push(`          <p class="travaux-desc">${escapeHtml(d[lang])}</p>`);
  if (d.doi) lignes.push(`          <a href="${doiUrl(d.doi)}">doi:${d.doi}</a>${d.versionDoi ? ` <span class="travaux-toutes">(${t.toutes})</span>` : ''}`);
  else if (d.url) lignes.push(`          <a href="${escapeHtml(d.url)}">${escapeHtml(d.url.replace(/^https:\/\//, ''))}</a>`);
  const meta = [TYPES[d.type][lang]];
  if (d.etat) meta.push(`${lang === 'fr' ? 'état' : 'state'}${lang === 'fr' ? ' : ' : ': '}${lang !== 'fr' && lang !== 'en' ? `<span lang="en">${escapeHtml(etatLabel(d.etat, lang))}</span>` : escapeHtml(etatLabel(d.etat, lang))}`);
  if (d.statut) meta.push(`${t.statut}${lang === 'fr' ? ' : ' : lang === 'zh' || lang === 'ja' ? '：' : ': '}${escapeHtml(d.statut[lang] || d.statut.en)}`);
  if (d.version) meta.push(`${t.version} ${escapeHtml(libelleVersion(d.version))}${d.date ? `${lang === 'zh' || lang === 'ja' ? '，' : ', '}${dateLisible(d.date, lang)}` : ''}`);
  else if (d.date) meta.push(dateLisible(d.date, lang));
  if (d.premiere && d.premiere !== d.date) meta.push(`${t.premiere} ${dateLisible(d.premiere, lang)}`);
  if (d.versionDoi) meta.push(`<a href="${doiUrl(d.versionDoi)}">${t.cetteVersion}</a>`);
  // la page du dépôt (résumé recopié de la fiche, scripts/build-travaux-pages.js) :
  // en français seulement — les autres langues y viendront avec leurs pages
  if (d.page && lang === 'fr') meta.push(`<a href="https://anibal-amiot.com/travaux/${d.page}/">résumé et fiche</a>`);
  if (d.licence) meta.push(escapeHtml(d.licence));
  if (d.anterieur) meta.push(`${t.anterieur} <a href="${doiUrl(d.anterieur.doi)}">${escapeHtml(d.anterieur[lang])}</a>`);
  if (d.renvoi) meta.push(`${t.anterieur} <a href="${doiUrl(d.renvoi.doi)}">${escapeHtml(d.renvoi[lang])}</a>`);
  lignes.push(`          <span class="travaux-meta">${meta.join(' · ')}</span>`);
  const v = verifierHtml(d, lang);
  if (v) lignes.push(v);
  lignes.push(`        </li>`);
  return lignes.join('\n');
}

// La phrase des licences, en tête de chaque liste : la licence du SITE et
// celles des DÉPÔTS se lisent ensemble. Ces pages affichent CC BY 4.0 parce
// que des dépôts listés ont été publiés sous cette licence sur Zenodo — pas
// parce que le site l'est (voir tools/check_doi_licences.mjs). Les comptes
// sortent de data/travaux.json : tous les dépôts ne sont pas en CC BY 4.0
// (le livre est en CC BY-NC 4.0, le code en AGPL v3), et une phrase qui le
// dirait de tous serait fausse sur une page de licences.
// Chinois et russe : à relire (TODO-RELECTURE.md, en tête).
const LICENCE_SITE = 'CC BY-NC 4.0';
const PHRASE_LICENCES = {
  fr: (l) => `Ce site est sous licence ${LICENCE_SITE}. Chaque dépôt ci-dessous garde la licence sous laquelle il a été publié, indiquée pour chacun : ${et(l.map(([n, k]) => `${n} pour ${k}`), 'et')}.`,
  en: (l) => `This site is licensed under ${LICENCE_SITE}. Each deposit below keeps the licence under which it was published, shown with it: ${et(l.map(([n, k]) => `${n} for ${k}`), 'and')}.`,
  zh: (l) => `本网站采用 ${LICENCE_SITE} 许可。以下每个存档保留其发布时的许可，并在各条目中注明：${l.map(([n, k]) => `${k} 个为 ${n}`).join('，')}。`,
  de: (l) => `Diese Website steht unter der Lizenz ${LICENCE_SITE}. Jede unten aufgeführte Hinterlegung behält die Lizenz, unter der sie veröffentlicht wurde, jeweils angegeben: ${et(l.map(([n, k]) => `${n} für ${k}`), 'und')}.`,
  it: (l) => `Questo sito è sotto licenza ${LICENCE_SITE}. Ogni deposito qui sotto mantiene la licenza con cui è stato pubblicato, indicata per ciascuno: ${et(l.map(([n, k]) => `${n} per ${k}`), 'e')}.`,
  ja: (l) => `本サイトのライセンスは ${LICENCE_SITE} です。以下の各寄託は、公開時のライセンスを保持しており、各項目に明記しています：${l.map(([n, k]) => `${n} が ${k} 件`).join('、')}。`,
  pt: (l) => `Este site está sob licença ${LICENCE_SITE}. Cada depósito abaixo mantém a licença sob a qual foi publicado, indicada em cada um: ${et(l.map(([n, k]) => `${n} para ${k}`), 'e')}.`,
  hi: (l) => `यह साइट ${LICENCE_SITE} लाइसेंस के अंतर्गत है। नीचे का हर जमा उसी लाइसेंस को बनाए रखता है जिसके अंतर्गत वह प्रकाशित हुआ था, जो हर एक के साथ दिया गया है: ${l.map(([n, k]) => `${k} ${k > 1 ? 'जमाओं' : 'जमा'} के लिए ${n}`).join(', ')}।`,
  es: (l) => `Este sitio está bajo licencia ${LICENCE_SITE}. Cada depósito de abajo conserva la licencia con la que se publicó, indicada en cada uno: ${et(l.map(([n, k]) => `${n} para ${k}`), 'y')}.`,
  th: (l) => `เว็บไซต์นี้ใช้สัญญาอนุญาต ${LICENCE_SITE} แต่ละคลังด้านล่างคงสัญญาอนุญาตที่ใช้ตอนเผยแพร่ ซึ่งระบุไว้กับแต่ละรายการ: ${l.map(([n, k]) => `${n} จำนวน ${k} รายการ`).join(', ')}`,
  ru: (l) => `Этот сайт распространяется по лицензии ${LICENCE_SITE}. Каждая публикация ниже сохраняет лицензию, под которой она была опубликована; лицензия указана у каждой: ${l.map(([n, k]) => `${n} — ${k}`).join(', ')}.`,
};
function et(xs, mot) { return xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} ${mot} ${xs[xs.length - 1]}`; }
function phraseLicences(lang) {
  const n = new Map();
  for (const d of DONNEES.depots) if (d.licence) n.set(d.licence, (n.get(d.licence) || 0) + 1);
  const l = [...n].sort((a, b) => b[1] - a[1]);
  return PHRASE_LICENCES[lang](l);
}

function listeHtml(lang) {
  const blocs = DONNEES.sections.map((s) => {
    const items = DONNEES.depots.filter((d) => d.section === s.id);
    if (!items.length) return '';
    return `    <div class="profile-section">\n      <h2>${escapeHtml(s[lang])}</h2>\n      <ul class="travaux-list">\n`
      + items.map((d) => itemHtml(d, lang)).join('\n') + `\n      </ul>\n    </div>`;
  }).filter(Boolean);
  return `<!-- @travaux:start — engendré depuis data/travaux.json (scripts/build-travaux.js) -->\n`
    + `    <p class="profile-intro travaux-licences">${escapeHtml(phraseLicences(lang))}</p>\n\n`
    + legendeHtml(lang, '    ') + '\n'
    + versionsHtml(lang)
    + blocs.join('\n\n') + `\n    <!-- @travaux:end -->`;
}

// Les nœuds JSON-LD des dépôts viennent de scripts/dataset-jsonld.js (prompt 204 : une seule source, partagée avec les pages des dépôts et /research/).
const { noeudDepot, idDepot } = require('./dataset-jsonld.js');
const noeud = (d, lang) => noeudDepot(d, { lang, depots: DONNEES.depots });

function ldHtml(lang, url, nom) {
  const graphe = [
    { '@type': 'CollectionPage', '@id': `${url}#page`, url, name: nom, inLanguage: lang,
      author: { '@id': AUTEUR }, about: { '@id': AUTEUR },
      hasPart: DONNEES.depots.map((d) => ({ '@id': idDepot(d) })) },
    { '@type': 'Person', '@id': AUTEUR, name: 'Anibal Edelberto Amiot',
      sameAs: ['https://www.wikidata.org/wiki/Q141191562', 'https://orcid.org/0009-0002-6414-9448'] },
    ...DONNEES.depots.map((d) => noeud(d, lang)),
  ];
  return `<!-- @travaux-ld:start — engendré depuis data/travaux.json (scripts/build-travaux.js) -->\n`
    + `<script type="application/ld+json">\n${JSON.stringify({ '@context': 'https://schema.org', '@graph': graphe }, null, 2)}\n</script>\n`
    + `<!-- @travaux-ld:end -->`;
}

function citationCff() {
  const lignes = ['references:'];
  for (const d of DONNEES.depots) {
    if (d.type === 'book' || !d.doi) continue;
    if (d.ancienne_fiche_de) continue; // une ancienne fiche renvoie vers la fiche à citer : elle n'entre pas dans CITATION.cff
    lignes.push(`  - type: ${TYPES[d.type].cff}`, '    title: >-', `      ${d.titre}`,
      '    authors:', '      - family-names: Amiot', '        given-names: Anibal Edelberto',
      '        orcid: https://orcid.org/0009-0002-6414-9448',
      `    year: ${(d.premiere || d.date).slice(0, 4)}`, `    doi: ${d.doi}`);
    if (d.version) lignes.push(`    version: "${d.version}"`);
  }
  return lignes.join('\n') + '\n';
}

function llms() {
  const lignes = ['<!-- @travaux:start — engendré depuis data/travaux.json (scripts/build-travaux.js) -->',
    '## Dépôts de recherche / Research deposits', '',
    'Cite the DOI « all versions » below; every deposit is open and time-stamped on Zenodo.',
    'Full list, in French: https://anibal-amiot.com/travaux.html · in English:',
    'https://anibal-amiot.com/en/works/', ''];
  for (const d of DONNEES.depots) {
    if (!d.doi) continue;
    const v = d.version ? `, version ${libelleVersion(d.version)}` : '';
    lignes.push(`- ${d.titre} (${TYPES[d.type].en.toLowerCase()}${v}): https://doi.org/${d.doi}`);
    if (d.en) lignes.push(`  ${d.en}`);
    if (d.page) lignes.push(`  Abstract (verbatim from the Zenodo record) and metadata: https://anibal-amiot.com/travaux/${d.page}/`);
  }
  lignes.push('<!-- @travaux:end -->');
  return lignes.join('\n');
}

const verifie = process.argv.includes('--verifie');
let perimes = 0;
function ecrire(rel, transformer) {
  const abs = path.join(ROOT, rel);
  const avant = fs.readFileSync(abs, 'utf8');
  const apres = transformer(avant);
  if (avant === apres) { console.log(`OK    ${rel}`); return; }
  if (verifie) { perimes++; console.error(`PÉRIMÉ ${rel}`); return; }
  fs.writeFileSync(abs, apres);
  console.log(`ÉCRIT ${rel}`);
}
function zone(s, nom, contenu, rel) {
  const re = new RegExp(`<!-- @${nom}:start[\\s\\S]*?<!-- @${nom}:end -->`);
  if (!re.test(s)) throw new Error(`${rel} : zone @${nom} introuvable`);
  return s.replace(re, () => contenu);
}

for (const [rel, lang, url, nom] of [
  ['travaux.html', 'fr', `${SITE}/travaux.html`, 'Travaux — Anibal Edelberto Amiot'],
  ['en/works/index.html', 'en', `${SITE}/en/works/`, 'Research deposits — Anibal Edelberto Amiot'],
  ['es/trabajos/index.html', 'es', `${SITE}/es/trabajos/`, 'Trabajos de investigación — Anibal Edelberto Amiot'],
  ['th/works/index.html', 'th', `${SITE}/th/works/`, 'ผลงานวิจัย — Anibal Edelberto Amiot'],
  ['zh/works/index.html', 'zh-Hans', `${SITE}/zh/works/`, '研究存档 — Anibal Edelberto Amiot'],
  ['ru/works/index.html', 'ru', `${SITE}/ru/works/`, 'Научные публикации — Anibal Edelberto Amiot'],
  ['pt/works/index.html', 'pt-PT', `${SITE}/pt/works/`, 'Trabalhos de investigação — Anibal Edelberto Amiot'],
  ['hi/works/index.html', 'hi', `${SITE}/hi/works/`, 'शोध-कृतियाँ — Anibal Edelberto Amiot'],
  ['de/works/index.html', 'de', `${SITE}/de/works/`, 'Forschungsarbeiten — Anibal Edelberto Amiot'],
  ['it/works/index.html', 'it', `${SITE}/it/works/`, 'Lavori di ricerca — Anibal Edelberto Amiot'],
  ['ja/works/index.html', 'ja', `${SITE}/ja/works/`, '研究成果 — Anibal Edelberto Amiot'],
]) {
  const cle = lang.slice(0, 2); // zh-Hans -> zh : la clé des textes ; inLanguage garde zh-Hans
  ecrire(rel, (s) => zone(zone(s, 'travaux', listeHtml(cle), rel), 'travaux-ld', ldHtml(lang, url, nom), rel));
}
ecrire('CITATION.cff', (s) => {
  const i = s.indexOf('\nreferences:');
  if (i === -1) throw new Error('CITATION.cff : bloc references: introuvable');
  return s.slice(0, i + 1) + citationCff();
});
ecrire('llms.txt', (s) => zone(s, 'travaux', llms(), 'llms.txt'));

if (perimes) {
  console.error('Relancer : node scripts/build-travaux.js');
  process.exit(1);
}
