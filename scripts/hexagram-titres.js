// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande
//
// hexagram-titres.js — le titre d'une page d'hexagramme : le numéro King Wen (le numéro TRADITIONNEL, celui que les gens cherchent) d'abord,
// le numéro du site ensuite (prompt 205 : la Search Console montre des impressions pour « hexagrama 56 », « 43 », « 42 »… alors que la page 56 du site est
// Pi, le n° 12 de King Wen). Partagé par generate-hexagram-pages.js (fr), generate-hexagram-pages-traduites.js (en, es, th, de, it, ja, pt, zh, ru, hi) et
// tools/check_hexagrammes_deux_numeros.mjs (les libellés du « numéro du site » y servent à lire l'ordre).
//
//   titre(lang, c, pinyin, nom, kw)      « Hexagrama 12 — Pi, El Estancamiento (n.º 56 del sitio) »        h1, fil d'Ariane, listes
//   nomCourt(lang, c, nom, kw)           « Hexagrama 12 — El Estancamiento (n.º 56 del sitio) »            fil d'Ariane, DefinedTerm
//   titreMeta(lang, …)                   le titre suivi de « | La Livrée d'Hermès » ; en écriture latine ou cyrillique, le nom du site est retiré
//                                        d'abord (jamais le numéro, jamais le nom de l'hexagramme) quand le tout dépasse 60 caractères
//   enTete(lang, c, pinyin, nom, kw)     « Hexagrama 12 (Pi, El Estancamiento ; n.º 56 del sitio) » : le début de la meta description
//   lien(lang, c, pinyin, nom, kw)       « 12 — Pi, El Estancamiento (n.º 56 del sitio) » : le texte d'un lien « Voir aussi »
'use strict';

const SITE_NOM = "La Livrée d'Hermès", MAX = 60;

// mot « hexagramme » et libellé « numéro du site » de chaque langue (ceux de leurs textes : colonnes « N° (site) » des tables, article-sub)
const L = {
  fr: { mot: 'Hexagramme', site: (c) => `n° ${c} du site`, latin: true },
  en: { mot: 'Hexagram', site: (c) => `no. ${c} on this site`, latin: true },
  es: { mot: 'Hexagrama', site: (c) => `n.º ${c} del sitio`, latin: true },
  de: { mot: 'Hexagramm', site: (c) => `Nr. ${c} der Website`, latin: true },
  it: { mot: 'Esagramma', site: (c) => `n. ${c} del sito`, latin: true },
  pt: { mot: 'Hexagrama', site: (c) => `n.º ${c} do site`, latin: true },
  th: { mot: 'ฉักลักษณ์ที่', site: (c) => `เลขของเว็บไซต์ ${c}`, latin: false },
  ja: { mot: '卦', site: (c) => `サイトの番号 ${c}`, latin: false, cjk: true },
  zh: { mot: '卦', site: (c) => `本站编号 ${c}`, latin: false, cjk: true },
  ru: { mot: 'Гексаграмма', site: (c) => `№ ${c} на сайте`, latin: true },
  hi: { mot: 'हेक्साग्राम', site: (c) => `साइट क्रमांक ${c}`, latin: false },
};

// « Gratuit » dans le titre et la description (prompt 371 §1, décision d'Anibal du 4 déc. 2026) : dans la langue de la page, du plus complet au plus court.
// `titre` remplace le nom du site en fin de <title> ; `desc` termine la meta description.
const LIBRE = {
  fr: { titre: ['gratuit, texte complet', 'gratuit'], desc: 'Gratuit, texte complet.' },
  en: { titre: ['free, full text', 'free'], desc: 'Free, full text.' },
  es: { titre: ['gratis, significado completo', 'gratis, significado', 'gratis'], desc: 'Gratis, significado completo.' },
  de: { titre: ['kostenlos, Volltext', 'kostenlos'], desc: 'Kostenlos, Volltext.' },
  it: { titre: ['gratis, testo completo', 'gratis'], desc: 'Gratis, testo completo.' },
  pt: { titre: ['grátis, texto completo', 'grátis'], desc: 'Grátis, texto completo.' },
  th: { titre: ['ฟรี ฉบับเต็ม'], desc: 'ฟรี ฉบับเต็ม' },
  ja: { titre: ['無料・全文'], desc: '無料、全文。' },
  zh: { titre: ['免费，全文', '免费'], desc: '免费，全文。' },
  ru: { titre: ['бесплатно, полный текст', 'бесплатно'], desc: 'Бесплатно, полный текст.' },
  hi: { titre: ['निःशुल्क, पूर्ण पाठ', 'निःशुल्क'], desc: 'निःशुल्क, पूर्ण पाठ।' },
};
const long = (s) => [...s].length;

function titre(lang, c, p, n, kw) {
  const l = L[lang];
  return l.cjk ? `${l.mot} ${kw} — ${p}、${n}（${l.site(c)}）` : `${l.mot} ${kw} — ${p}, ${n} (${l.site(c)})`;
}
function nomCourt(lang, c, n, kw) {
  const l = L[lang];
  return l.cjk ? `${l.mot} ${kw} — ${n}（${l.site(c)}）` : `${l.mot} ${kw} — ${n} (${l.site(c)})`;
}
function titreMeta(lang, c, p, n, kw) {
  const t = titre(lang, c, p, n, kw), l = LIBRE[lang].titre;
  // en écriture latine, la formule la plus complète qui tient dans MAX ; sinon le titre seul. Hors écriture latine, la formule la plus complète
  // (ces titres dépassaient déjà MAX avec le nom du site : la longueur y est comptée en caractères et non en largeur)
  if (!L[lang].latin) return `${t} | ${l[0]}`;
  const f = l.find((x) => long(`${t} | ${x}`) <= MAX);
  return f ? `${t} | ${f}` : t;
}
function enTete(lang, c, p, n, kw) {
  const l = L[lang];
  return l.cjk ? `${l.mot} ${kw}（${p}、${n}；${l.site(c)}）` : `${l.mot} ${kw} (${p}, ${n}${lang === 'fr' ? ' ;' : ';'} ${l.site(c)})`;
}
function lien(lang, c, p, n, kw) {
  const l = L[lang];
  return l.cjk ? `${kw} — ${p}、${n}（${l.site(c)}）` : `${kw} — ${p}, ${n} (${l.site(c)})`;
}
// « Vous cherchez l'hexagramme n° N ? » (prompt 465, 15 déc. 2026) : le numéro du site (chronologique) et le numéro King Wen ne coïncident presque jamais ;
// quelqu'un qui cherche « hexagramme 53 » veut le n° 53 de King Wen, pas la page 53 du site. Chaque page dont le numéro du site N n'est pas son numéro King Wen
// renvoie donc à la page dont le numéro King Wen est N. Textes : fr, en, es, de, it de l'auteur ou de CC ; th et ja par IA (à relire, TODO-RELECTURE.md).
const RENVOI = {
  fr: (c, a) => `Vous cherchez l'hexagramme n° ${c} (numérotation King Wen) ? C'est ${a}.`,
  en: (c, a) => `Looking for hexagram no. ${c} (King Wen numbering)? That is ${a}.`,
  es: (c, a) => `¿Busca el hexagrama n.º ${c} (numeración King Wen)? Es ${a}.`,
  de: (c, a) => `Sie suchen Hexagramm Nr. ${c} (King-Wen-Nummerierung)? Das ist ${a}.`,
  it: (c, a) => `Cerca l'esagramma n. ${c} (numerazione King Wen)? È ${a}.`,
  pt: (c, a) => `Procura o hexagrama n.º ${c} (numeração King Wen)? É ${a}.`,
  th: (c, a) => `กำลังมองหาฉักลักษณ์เลข ${c} (ตามเลขลำดับ King Wen) ใช่หรือไม่ คือ ${a}`,
  ja: (c, a) => `King Wen 番号 ${c} の卦をお探しですか。こちらです：${a}`,
  zh: (c, a) => `您要找的是 King Wen 编号 ${c} 的卦吗？就是 ${a}。`,
  ru: (c, a) => `Ищете гексаграмму № ${c} (нумерация King Wen)? Это ${a}.`,
  hi: (c, a) => `क्या आप हेक्साग्राम क्रमांक ${c} (King Wen क्रमांकन) खोज रहे हैं? वह है ${a}।`,
};
// Table « par numéro King Wen » des pages d'index (prompt 465, 15 déc. 2026) : les requêtes qui amènent du monde sont des numéros King Wen isolés
// (« hexagrama 53 »). Les 64 hexagrammes rangés par ce numéro, avec la page et le numéro du site. fr, en, es, de, it de CC ; th et ja par IA (à relire).
const KWTABLE = {
  fr: { h2: 'Par numéro King Wen', intro: "Le numéro traditionnel d'un hexagramme (de 1 à 64) est celui de la tradition King Wen ; ce site range les hexagrammes dans un autre ordre (n° du site). Cette table les range par numéro King Wen : la ligne portant le numéro cherché mène à la bonne page.", cap: 'Les 64 hexagrammes par numéro King Wen', cols: ['King Wen', 'Hexagramme', 'N° (site)'] },
  en: { h2: 'By King Wen number', intro: 'The traditional number of a hexagram (1 to 64) is its King Wen number; this site arranges the hexagrams in another order (site no.). This table lists them by King Wen number: the row with the number you are looking for leads to the right page.', cap: 'The 64 hexagrams by King Wen number', cols: ['King Wen', 'Hexagram', 'Site no.'] },
  es: { h2: 'Por número King Wen', intro: 'El número tradicional de un hexagrama (de 1 a 64) es el de la tradición King Wen; este sitio ordena los hexagramas de otra manera (n.º del sitio). Esta tabla los ordena por número King Wen: la fila con el número buscado lleva a la página correcta.', cap: 'Los 64 hexagramas por número King Wen', cols: ['King Wen', 'Hexagrama', 'N.º (sitio)'] },
  de: { h2: 'Nach King-Wen-Nummer', intro: 'Die traditionelle Nummer eines Hexagramms (1 bis 64) ist seine King-Wen-Nummer; diese Website ordnet die Hexagramme anders (Nr. der Website). Diese Tabelle ordnet sie nach King-Wen-Nummer: die Zeile mit der gesuchten Nummer führt zur richtigen Seite.', cap: 'Die 64 Hexagramme nach King-Wen-Nummer', cols: ['King Wen', 'Hexagramm', 'Nr. (Website)'] },
  it: { h2: 'Per numero King Wen', intro: "Il numero tradizionale di un esagramma (da 1 a 64) è il suo numero King Wen; questo sito dispone gli esagrammi in un altro ordine (n. del sito). Questa tabella li dispone per numero King Wen: la riga con il numero cercato porta alla pagina giusta.", cap: 'I 64 esagrammi per numero King Wen', cols: ['King Wen', 'Esagramma', 'N. (sito)'] },
  pt: { h2: 'Por número King Wen', intro: 'O número tradicional de um hexagrama (de 1 a 64) é o da tradição King Wen; este site ordena os hexagramas de outra maneira (n.º do site). Esta tabela ordena-os por número King Wen: a linha com o número procurado leva à página certa.', cap: 'Os 64 hexagramas por número King Wen', cols: ['King Wen', 'Hexagrama', 'N.º (site)'] },
  th: { h2: 'ตามเลขลำดับ King Wen', intro: 'เลขดั้งเดิมของฉักลักษณ์ (1 ถึง 64) คือเลขลำดับ King Wen ส่วนเว็บไซต์นี้เรียงฉักลักษณ์ในลำดับอื่น (เลขของเว็บไซต์) ตารางนี้เรียงตามเลข King Wen: แถวที่มีเลขที่ค้นหาจะนำไปสู่หน้าที่ถูกต้อง', cap: 'ฉักลักษณ์ทั้ง 64 เรียงตามเลข King Wen', cols: ['King Wen', 'ฉักลักษณ์', 'เลขของเว็บไซต์'] },
  ja: { h2: 'King Wen 番号順', intro: '卦の伝統的な番号（1〜64）は King Wen 番号です。このサイトは別の順序（サイトの番号）で卦を並べています。この表は King Wen 番号順です。探している番号の行が、正しいページへの入口です。', cap: '六十四卦（King Wen 番号順）', cols: ['King Wen', '卦', 'サイトの番号'] },
  zh: { h2: '按 King Wen 编号', intro: '卦的传统编号（1 至 64）是 King Wen 编号；本站按另一种顺序（本站编号）排列各卦。此表按 King Wen 编号排列：带有所找编号的那一行，通向正确的页面。', cap: '六十四卦（按 King Wen 编号）', cols: ['King Wen', '卦', '本站编号'] },
  ru: { h2: 'По номеру King Wen', intro: 'Традиционный номер гексаграммы (от 1 до 64) — её номер King Wen; этот сайт располагает гексаграммы в ином порядке (номер на сайте). Эта таблица располагает их по номеру King Wen: строка с искомым номером ведёт на нужную страницу.', cap: 'Все 64 гексаграммы по номеру King Wen', cols: ['King Wen', 'Гексаграмма', '№ (сайт)'] },
  hi: { h2: 'King Wen क्रमांक के अनुसार', intro: 'किसी हेक्साग्राम का परंपरागत क्रमांक (1 से 64) उसका King Wen क्रमांक है; यह साइट हेक्साग्रामों को दूसरे क्रम (साइट क्रमांक) में रखती है। यह तालिका उन्हें King Wen क्रमांक के अनुसार रखती है: खोजे गए क्रमांक वाली पंक्ति सही पृष्ठ तक ले जाती है।', cap: 'King Wen क्रमांक के अनुसार सभी 64 हेक्साग्राम', cols: ['King Wen', 'हेक्साग्राम', 'क्रमांक (साइट)'] },
};
const tableKingWen = (lang, lignes) => {
  const t = KWTABLE[lang];
  return `  <section class="hex-intro" id="par-numero-king-wen">
    <h2>${t.h2}</h2>
    <p>${t.intro}</p>
  </section>

  <div class="hex-table-wrap">
    <table class="hex-table">
      <caption>${t.cap}</caption>
      <thead><tr>${t.cols.map((c) => `<th scope="col">${c}</th>`).join('')}</tr></thead>
      <tbody>
${lignes.map((x) => `        <tr><th scope="row">${x.kw}</th><td><a href="${x.href}">${x.label}</a></td><td>${x.chrono}</td></tr>`).join('\n')}
      </tbody>
    </table>
  </div>
`;
};
const renvoiKingWen = (lang, c, lienHtml) => `<p class="article-sub kw-renvoi">${RENVOI[lang](c, lienHtml)}</p>`;
// pour le contrôle : le libellé du numéro du site, sous forme d'expression régulière à capturer (le numéro du site)
const motifSite = (lang) => {
  const marque = L[lang].site('\u0000').split('\u0000').map((s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  return new RegExp(`${marque[0]}(\\d{1,2})${marque[1]}`);
};

module.exports = { SITE_NOM, MAX, LIBRE, L, titre, nomCourt, titreMeta, enTete, lien, motifSite, renvoiKingWen, tableKingWen };
