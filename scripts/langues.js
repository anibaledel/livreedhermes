/* ============================================================
   langues.js — source unique des groupes de traduction du site.

   Un GROUPE réunit des pages qui se traduisent mutuellement : une entrée
   par langue, jamais deux. C'est la règle du un-pour-un d'un bloc hreflang,
   écrite dans la forme des données plutôt que confiée à la vigilance — une
   page française ne peut pas avoir deux équivalents anglais, parce qu'un
   groupe ne peut pas porter deux fois 'en'.

   Les pages hors groupe — articles, outils — n'existent
   qu'en français et ne portent AUCUN hreflang : déclarer un équivalent qui
   n'existe pas est une affirmation fausse, que les moteurs traitent comme
   telle. Ce n'est pas une consigne mais une propriété du générateur :
   build-header.js retire tout hreflang de chaque page du périmètre avant d'en
   reposer sur les seules pages déclarées ici.

   Deux consommateurs lisent cette liste, et aucun n'en garde de copie :

     scripts/generate-sitemap.js  les <xhtml:link rel="alternate"> du sitemap
     scripts/build-header.js      les <link rel="alternate"> des <head>

   Les deux doivent dire la même chose : un sitemap et un <head> qui se
   contredisent sur les alternates, c'est le cas que Google signale comme
   erreur. Une seule liste rend la contradiction impossible.
   ============================================================ */
const SITE = 'https://anibal-amiot.com';

// Les fichiers lourds du livre (PDF et pages WebP) sont servis par le dépôt
// public anibaledel/livre-medias (GitHub Pages), pas par ce site (prompt 192,
// étape 2). UNE base, UN dossier de PDF, UN dossier de pages : si Anibal passe
// un jour à jsDelivr ou range les PDF dans un sous-dossier, c'est une ligne.
//   PDF    MEDIAS_PDF/la-livree-d-hermes-anibal-amiot-<code>.pdf  (à la racine)
//   pages  MEDIAS_PAGES/<code>/<page>.webp
// Aucune adresse de ces fichiers n'est écrite ailleurs à la main :
// tools/retarget_livre_medias.mjs réécrit les pages écrites à la main depuis
// ces constantes, tools/check_livre_medias.mjs échoue si une page en cite une
// autre.
const MEDIAS_BASE = 'https://anibaledel.github.io/livre-medias';
const MEDIAS_PDF = MEDIAS_BASE;
const MEDIAS_PAGES = `${MEDIAS_BASE}/pages`;
const NOM_PDF = (code) => `la-livree-d-hermes-anibal-amiot-${code}.pdf`;

// La langue servie au visiteur dont la langue n'est aucune des nôtres —
// le x-default de chaque groupe. Choix éditorial d'Anibal : l'anglais.
//
// Elle est déclarée ICI, explicitement, et surtout PAS déduite de l'ordre des
// listes. La version précédente prenait la première entrée de la liste : le
// couplage se vérifiait bien (réordonner déplaçait le x-default, ce qui
// prouvait la source unique) mais il était fragile — quelqu'un qui réordonne
// un groupe pour une raison sans rapport changerait la langue par défaut du
// site sans le vouloir, et sans que rien ne le signale.
//
// Une seule valeur pour TOUT le site : sinon un visiteur étranger atterrit en
// anglais sur une page et en français sur une autre.
const LANGUE_PAR_DEFAUT = 'en';

// Nom de chaque langue dans sa propre langue, et l'intitulé qui précède la
// rangée de liens. Les deux sont repris MOT POUR MOT des pages du livre, dont
// les traducteurs les ont écrits — « Autres langues : » avec l'espace insécable
// du français, « ภาษาอื่น: » sans. Rien n'est inventé ici.
//
// Le chinois et le russe (lot « six langues », 2026-10-03) : leurs intitulés
// ne viennent pas d'un traducteur du livre — le livre n'est pas encore paru
// dans ces deux langues — et sont à relire (TODO-RELECTURE.md). Le chinois
// suit sa typographie : ponctuation pleine chasse, pas d'espace avant.
//
// `hreflang` : la valeur posée dans l'attribut, quand elle diffère du code.
// Le code sert aux URL (/zh/, court comme /en/, /es/, /th/) ; l'attribut dit
// SIMPLIFIÉ, parce que « zh » seul laisse un moteur hésiter entre simplifié
// et traditionnel. Si le traditionnel arrive, il prendra zh-Hant sans rien
// casser. Le même `hreflang` est la valeur de <html lang> sur ces pages.
//
// Ce que chaque langue porte de plus (lot « portugais », 2026-10-04 : une
// langue s'ajoute ICI, et le reste s'en déduit — voir docs/ajouter-une-langue.md) :
//   drapeau  le drapeau des barres « Lire / PDF / Yi-King » (scripts/build-langues.js) ;
//   pages    ses pages, par groupe de traduction : l'adresse relative à la
//            racine du site ('' pour la racine, '…/' pour un dossier). Les
//            groupes ci-dessous en sont TIRÉS, dans l'ordre de cette table ;
//   hexagrammes  les 64 pages d'hexagramme existent dans cette langue ;
//   edition  la carte de son édition (la-livree-d-hermes.html), dans sa langue :
//            « lire » quand le livre se lit sur le site (PDF et pages déposés),
//            « preparation » sinon. Lequel des deux : calculé
//            (scripts/livres.js), jamais écrit à la main. boutonLire : le bouton de lecture de sa page du livre (le téléchargement du PDF a été retiré, 2026-12) ;
//   accueil  pour les accueils qui annoncent le livre (zh, ru, pt) : les
//            le bouton « lire » et la carte du traité, selon que l'édition est parue ou non ;
//   titreLivre  le titre du livre dans cette langue, s'il n'est pas
//            « La Livrée d'Hermès » (données structurées de la visionneuse) ;
//   evitement  le lien d'évitement « Aller au contenu » (scripts/build-header.js) ;
//   lecteur  l'interface de la visionneuse (book-viewer/) quand le livre s'y
//            lit dans cette langue : titre, « Page {code} — {i} / {n} », saut
//            de page, aides, noms des flèches et de l'image pour les lecteurs
//            d'écran, lien du PDF (audit A09). Une langue sans ces textes
//            garde l'interface française, et la visionneuse l'affiche comme
//            telle (« Interface en français ») — jamais un faux air traduit.
// Le portugais (pt) : celui du Portugal (pt-PT), le choix d'Anibal ; ses
// textes, comme ceux du chinois et du russe, sont à relire (TODO-RELECTURE.md).
// L'hindi (hi, 2026-10-04) : le livre déposé par Anibal, « हर्मीस की पोशाक » ;
// pages comme le portugais ; textes du site à relire (TODO-RELECTURE.md) ;
// devanagari servie par Noto Sans Devanagari LDH (assets/fonts.css).
const LANGUES = {
  fr: {
    nom: 'Français', autres: 'Autres langues :', drapeau: '🇫🇷', hexagrammes: true,
    pages: { livre: 'fr/livre/', accueil: '', lexique: 'lexique.html', 'a-propos': 'a-propos.html', travaux: 'travaux.html', recherche: 'recherche.html', outils: 'outils.html', soutien: 'soutenir.html', articles: 'articles.html' },
    accueil: { lire: 'Lire en ligne', carte: 'Le livre', pret: "Lisez La Livrée d'Hermès en ligne, page par page, chapitre par chapitre ; les sept autres éditions aussi.", preparation: '' },
    edition: { titre: 'Édition française', lire: "Lisez La Livrée d'Hermès en ligne, page par page.", boutonLire: 'Lire le livre en ligne →' },
    evitement: "Aller au contenu",
    lecteur: { titre: "Le Livre — visualiseur", titreDoc: "Le Livre en ligne, page par page — La Livrée d'Hermès", pageLabel: "Page {code} — {i} / {n}", alt: "Page {code}", allerA: "Aller à", exemple: "ex. 042", voir: "Voir", aideClavier: "← → pour naviguer · clic sur la page pour zoomer", aideTactile: "Balayer à gauche/à droite pour naviguer · toucher la page pour zoomer", prec: "Page précédente", suiv: "Page suivante", langues: "Langue du livre", repliPage: "La page {code} n'existe pas dans cette édition : page {proche}, la plus proche." },
  },
  en: {
    nom: 'English', autres: 'Other languages:', drapeau: '🇬🇧', hexagrammes: true,
    pages: { livre: 'en/book/', accueil: 'en/', lexique: 'en/lexicon/', 'a-propos': 'en/about/', travaux: 'en/works/', recherche: 'en/search/', articles: 'en/articles/', outils: 'en/tools/', soutien: 'en/support/' },
    edition: { titre: 'English edition', lire: "Read La Livrée d'Hermès online, page by page.", boutonLire: 'Read the book online →' },
    evitement: "Skip to content",
    lecteur: { titre: "The Book — viewer", titreDoc: "La Livrée d'Hermès — The Book", pageLabel: "Page {code} — {i} / {n}", alt: "Page {code}", allerA: "Go to", exemple: "e.g. 042", voir: "Go", aideClavier: "← → to turn pages · click the page to zoom", aideTactile: "Swipe left/right to turn pages · tap the page to zoom", prec: "Previous page", suiv: "Next page", langues: "Language of the book", repliPage: "Page {code} is not in this edition: showing page {proche}, the nearest." },
  },
  es: {
    nom: 'Español', autres: 'Otros idiomas:', drapeau: '🇪🇸', hexagrammes: true,
    pages: { livre: 'es/libro/', accueil: 'es/', lexique: 'es/lexico/', travaux: 'es/trabajos/', recherche: 'es/buscar/', outils: 'es/herramientas/', soutien: 'es/apoyar/' },
    edition: { titre: 'Edición española', lire: "Lea La Livrée d'Hermès en línea, página por página.", boutonLire: 'Leer el libro en línea →' },
    evitement: "Ir al contenido",
    lecteur: { titre: "El libro — visor", titreDoc: "La Livrée d'Hermès — El libro", pageLabel: "Página {code} — {i} / {n}", alt: "Página {code}", allerA: "Ir a", exemple: "p. ej. 042", voir: "Ver", aideClavier: "← → para pasar las páginas · clic en la página para ampliar", aideTactile: "Deslice a la izquierda/derecha para pasar las páginas · toque la página para ampliar", prec: "Página anterior", suiv: "Página siguiente", langues: "Idioma del libro", repliPage: "La página {code} no existe en esta edición: página {proche}, la más cercana." },
  },
  th: {
    nom: 'ไทย', autres: 'ภาษาอื่น:', drapeau: '🇹🇭', hexagrammes: true, titreLivre: 'ลิเวรีของเฮอร์มีส',
    pages: { livre: 'th/book/', accueil: 'th/', lexique: 'th/lexicon/', travaux: 'th/works/', recherche: 'th/search/', outils: 'th/tools/', soutien: 'th/support/' },
    edition: { titre: 'ฉบับภาษาไทย', lire: "อ่าน La Livrée d'Hermès ออนไลน์ ทีละหน้า", boutonLire: 'อ่านหนังสือออนไลน์ →' },
    evitement: "ข้ามไปยังเนื้อหา",
    lecteur: { titre: "หนังสือ — โปรแกรมอ่าน", titreDoc: "ลิเวรีของเฮอร์มีส — หนังสือ", pageLabel: "หน้า {code} — {i} / {n}", alt: "หน้า {code}", allerA: "ไปที่หน้า", exemple: "เช่น 042", voir: "ดู", aideClavier: "← → เพื่อเปลี่ยนหน้า · คลิกที่หน้าเพื่อขยาย", aideTactile: "ปัดซ้าย/ขวาเพื่อเปลี่ยนหน้า · แตะที่หน้าเพื่อขยาย", prec: "หน้าก่อนหน้า", suiv: "หน้าถัดไป", langues: "ภาษาของหนังสือ", repliPage: "ฉบับนี้ไม่มีหน้า {code} : แสดงหน้า {proche} ซึ่งใกล้ที่สุด" },
  },
  zh: {
    nom: '简体中文', hexagrammes: true, autres: '其他语言：', hreflang: 'zh-Hans', drapeau: '🇨🇳',
    pages: { livre: 'zh/book/', accueil: 'zh/', lexique: 'zh/lexicon/', travaux: 'zh/works/', outils: 'zh/tools/', soutien: 'zh/support/' },
    accueil: { lire: '在线阅读', carte: '论著', pret: "在线逐页阅读 La Livrée d'Hermès 简体中文版；其他语言版本亦可阅读。", preparation: '在线阅读其他语言版本。简体中文版正在准备中。' },
    edition: { titre: '简体中文版', lire: "在线逐页阅读 La Livrée d'Hermès。", preparation: '简体中文版正在准备中。可在线阅读其他语言版本。', boutonLire: '在线阅读本书 →' },
    evitement: "跳到正文",
    lecteur: { titre: "本书 — 阅读器", titreDoc: "La Livrée d'Hermès — 本书", pageLabel: "第 {code} 页 — {i} / {n}", alt: "第 {code} 页", allerA: "跳至", exemple: "例：042", voir: "查看", aideClavier: "← → 翻页 · 点击页面放大", aideTactile: "左右滑动翻页 · 轻触页面放大", prec: "上一页", suiv: "下一页", langues: "本书语言", repliPage: "此版本没有第 {code} 页：显示最接近的第 {proche} 页。" },
  },
  ru: {
    nom: 'Русский', hexagrammes: true, autres: 'Другие языки:', drapeau: '🇷🇺',
    pages: { livre: 'ru/book/', accueil: 'ru/', lexique: 'ru/lexicon/', travaux: 'ru/works/', outils: 'ru/tools/', soutien: 'ru/support/' },
    accueil: { lire: 'Читать онлайн', carte: 'Трактат', pret: "Книга <i>La Livrée d'Hermès</i> на русском: чтение онлайн по страницам. Доступны и другие языки.", preparation: "Книга <i>La Livrée d'Hermès</i>: чтение онлайн по страницам на других языках. Русское издание готовится." },
    edition: { titre: 'Русское издание', lire: "Читайте La Livrée d'Hermès онлайн, страница за страницей.", preparation: 'Русское издание готовится. Пока его можно читать онлайн на других языках.', boutonLire: 'Читать книгу онлайн →' },
    evitement: "Перейти к содержанию",
    lecteur: { titre: "Книга — просмотр", titreDoc: "La Livrée d'Hermès — Книга", pageLabel: "Страница {code} — {i} / {n}", alt: "Страница {code}", allerA: "Перейти к странице", exemple: "напр. 042", voir: "Открыть", aideClavier: "← → — листать · щелчок по странице — увеличить", aideTactile: "Листайте влево/вправо · коснитесь страницы, чтобы увеличить", prec: "Предыдущая страница", suiv: "Следующая страница", langues: "Язык книги", repliPage: "Страницы {code} нет в этом издании: открыта ближайшая, {proche}." },
  },
  pt: {
    nom: 'Português', autres: 'Outras línguas:', hexagrammes: true, hreflang: 'pt-PT', drapeau: '🇵🇹',
    pages: { livre: 'pt/book/', accueil: 'pt/', lexique: 'pt/lexicon/', travaux: 'pt/works/', outils: 'pt/tools/', soutien: 'pt/support/' },
    accueil: { lire: 'Ler online', carte: 'O tratado', pret: "O livro <i>La Livrée d'Hermès</i> em português: leitura online, página a página. Também disponível noutras línguas.", preparation: "O livro <i>La Livrée d'Hermès</i>: leitura online, página a página, noutras línguas. A edição portuguesa está em preparação." },
    edition: { titre: 'Edição portuguesa', lire: "Leia La Livrée d'Hermès online, página a página.", preparation: 'A edição portuguesa está em preparação. Entretanto, o livro pode ser lido online noutras línguas.', boutonLire: 'Ler o livro online →' },
    evitement: "Ir para o conteúdo",
    lecteur: { titre: "O livro — visualizador", titreDoc: "La Livrée d'Hermès — O livro", pageLabel: "Página {code} — {i} / {n}", alt: "Página {code}", allerA: "Ir para a página", exemple: "ex. 042", voir: "Ver", aideClavier: "← → para mudar de página · clique na página para ampliar", aideTactile: "Deslize para a esquerda/direita para mudar de página · toque na página para ampliar", prec: "Página anterior", suiv: "Página seguinte", langues: "Língua do livro", repliPage: "A página {code} não existe nesta edição: página {proche}, a mais próxima." },
  },
  hi: {
    nom: 'हिन्दी', hexagrammes: true, autres: 'अन्य भाषाएँ:', drapeau: '🇮🇳', titreLivre: 'हर्मीस की पोशाक',
    pages: { livre: 'hi/book/', accueil: 'hi/', lexique: 'hi/lexicon/', travaux: 'hi/works/', outils: 'hi/tools/', soutien: 'hi/support/' },
    accueil: { lire: 'ऑनलाइन पढ़ें', carte: 'ग्रंथ', pret: "<i>La Livrée d'Hermès</i> हिन्दी में: पृष्ठ-दर-पृष्ठ ऑनलाइन पठन। अन्य भाषाओं में भी उपलब्ध।", preparation: "<i>La Livrée d'Hermès</i>: अन्य भाषाओं में पृष्ठ-दर-पृष्ठ ऑनलाइन पठन। हिन्दी संस्करण तैयार हो रहा है।" },
    edition: { titre: 'हिन्दी संस्करण', lire: "La Livrée d'Hermès को ऑनलाइन, पृष्ठ-दर-पृष्ठ पढ़ें।", preparation: 'हिन्दी संस्करण तैयार हो रहा है। तब तक पुस्तक अन्य भाषाओं में ऑनलाइन पढ़ी जा सकती है।', boutonLire: 'पुस्तक ऑनलाइन पढ़ें →' },
    evitement: "सामग्री पर जाएँ",
    lecteur: { titre: "पुस्तक — दर्शक", titreDoc: "La Livrée d'Hermès — पुस्तक", pageLabel: "पृष्ठ {code} — {i} / {n}", alt: "पृष्ठ {code}", allerA: "पृष्ठ पर जाएँ", exemple: "उदा. 042", voir: "देखें", aideClavier: "← → पृष्ठ बदलने के लिए · बड़ा करने के लिए पृष्ठ पर क्लिक करें", aideTactile: "पृष्ठ बदलने के लिए बाएँ/दाएँ स्वाइप करें · बड़ा करने के लिए पृष्ठ को स्पर्श करें", prec: "पिछला पृष्ठ", suiv: "अगला पृष्ठ", langues: "पुस्तक की भाषा", repliPage: "इस संस्करण में पृष्ठ {code} नहीं है: निकटतम पृष्ठ {proche} दिखाया गया है।" },
  },
  de: {
    nom: 'Deutsch', autres: 'Andere Sprachen:', hexagrammes: true, hreflang: 'de', drapeau: '🇩🇪', titreLivre: 'Die Livree des Hermes',
    pages: { livre: 'de/book/', accueil: 'de/', lexique: 'de/lexicon/', travaux: 'de/works/', outils: 'de/tools/', soutien: 'de/support/' },
    accueil: { lire: 'Online lesen', carte: 'Die Abhandlung', pret: "Das Buch <i>La Livrée d'Hermès</i> auf Deutsch: online Seite für Seite lesen. Auch in anderen Sprachen verfügbar.", preparation: "Das Buch <i>La Livrée d'Hermès</i>: online Seite für Seite lesen, in anderen Sprachen. Die deutsche Ausgabe ist in Vorbereitung." },
    edition: { titre: 'Deutsche Ausgabe', lire: "Lesen Sie La Livrée d'Hermès online, Seite für Seite.", preparation: 'Die deutsche Ausgabe ist in Vorbereitung. Bis dahin kann das Buch online in anderen Sprachen gelesen werden.', boutonLire: 'Das Buch online lesen →' },
    evitement: "Zum Inhalt springen",
    lecteur: { titre: "Das Buch — Leseansicht", titreDoc: "La Livrée d'Hermès — Das Buch", pageLabel: "Seite {code} — {i} / {n}", alt: "Seite {code}", allerA: "Gehe zu", exemple: "z. B. 042", voir: "Anzeigen", aideClavier: "← → zum Blättern · Seite anklicken zum Vergrößern", aideTactile: "Nach links/rechts wischen zum Blättern · Seite antippen zum Vergrößern", prec: "Vorherige Seite", suiv: "Nächste Seite", langues: "Sprache des Buches", repliPage: "Seite {code} gibt es in dieser Ausgabe nicht: angezeigt wird die nächstliegende Seite {proche}." },
  },
  it: {
    nom: 'Italiano', autres: 'Altre lingue:', hexagrammes: true, hreflang: 'it', drapeau: '🇮🇹', titreLivre: 'La Livrea di Ermes',
    pages: { livre: 'it/book/', accueil: 'it/', lexique: 'it/lexicon/', travaux: 'it/works/', outils: 'it/tools/', soutien: 'it/support/' },
    accueil: { lire: 'Leggi online', carte: 'Il trattato', pret: "Il libro <i>La Livrée d'Hermès</i> in italiano: lettura online, pagina per pagina. Disponibile anche in altre lingue.", preparation: "Il libro <i>La Livrée d'Hermès</i>: lettura online, pagina per pagina, in altre lingue. L'edizione italiana è in preparazione." },
    edition: { titre: 'Edizione italiana', lire: "Leggi La Livrée d'Hermès online, pagina per pagina.", preparation: "L'edizione italiana è in preparazione. Nel frattempo il libro si può leggere online in altre lingue.", boutonLire: 'Leggi il libro online →' },
    evitement: "Vai al contenuto",
    lecteur: { titre: "Il libro — visualizzatore", titreDoc: "La Livrée d'Hermès — Il libro", pageLabel: "Pagina {code} — {i} / {n}", alt: "Pagina {code}", allerA: "Vai a", exemple: "es. 042", voir: "Vai", aideClavier: "← → per cambiare pagina · clicca sulla pagina per ingrandire", aideTactile: "Scorri a sinistra/destra per cambiare pagina · tocca la pagina per ingrandire", prec: "Pagina precedente", suiv: "Pagina successiva", langues: "Lingua del libro", repliPage: "La pagina {code} non esiste in questa edizione: mostrata la pagina {proche}, la più vicina." },
  },
  ja: {
    nom: '日本語', autres: '他の言語：', hexagrammes: true, hreflang: 'ja', drapeau: '🇯🇵', titreLivre: 'ヘルメスの制服',
    pages: { livre: 'ja/book/', accueil: 'ja/', lexique: 'ja/lexicon/', travaux: 'ja/works/', outils: 'ja/tools/', soutien: 'ja/support/' },
    accueil: { lire: 'オンラインで読む', carte: '論考', pret: "La Livrée d'Hermès 日本語版：オンラインで1ページずつ読めます。他の言語でもお読みいただけます。", preparation: 'La Livrée d\'Hermès：他の言語版をオンラインで1ページずつ読めます（無料の PDF あり）。日本語版は準備中です。' },
    edition: { titre: '日本語版', lire: "La Livrée d'Hermès をオンラインで1ページずつ読めます。", preparation: '日本語版は準備中です。それまでは、他の言語版をオンラインで読めます。', boutonLire: '本をオンラインで読む →' },
    evitement: "本文へ移動",
    lecteur: { titre: "本 — ビューア", titreDoc: "La Livrée d'Hermès — 本", pageLabel: "{code} ページ — {i} / {n}", alt: "{code} ページ", allerA: "移動", exemple: "例：042", voir: "表示", aideClavier: "← → でページ送り · ページをクリックで拡大", aideTactile: "左右にスワイプでページ送り · ページをタップで拡大", prec: "前のページ", suiv: "次のページ", langues: "本の言語", repliPage: "この版には {code} ページがありません：最も近い {proche} ページを表示します。" },
  },
};
// La galerie d'animations (lot 7, 2026-10-05) : l'entrée et ses six pages de
// groupe, dans chaque langue. Les adresses sont déclarées dans
// data/galerie-animations.json — la source que scripts/build-galerie-animations.js
// lit pour écrire les pages — et versées ici dans les « pages » de chaque
// langue, d'où les groupes de traduction ci-dessous les tirent comme les autres.
const GALERIE = require('../data/galerie-animations.json');
// La page « Les gammes » (prompt 219) : français et anglais seulement ; les adresses viennent de data/gammes.json
// (la source que scripts/build-gammes.js lit pour écrire les pages). Les autres langues n'ont pas de page : pas de hreflang vers elles.
const GAMMES = require('../data/gammes.json');
for (const [code, a] of Object.entries(GAMMES.adresses)) if (LANGUES[code]) LANGUES[code].pages.gammes = a.page;
// La page « Galerie bicolore UP » (9 décembre 2026) : français seulement pour l'instant ; adresses de data/galerie-bicolore-up.json (scripts/build-galerie-bicolore-up.js).
const GALERIE_UP = require('../data/galerie-bicolore-up.json');
for (const [code, a] of Object.entries(GALERIE_UP.adresses)) if (LANGUES[code]) LANGUES[code].pages['galerie-bicolore-up'] = a.page;
// La politique de confidentialité de « Voir sa musique » (prompt 224) : français et anglais ; adresses de data/confidentialite.json (scripts/build-confidentialite.js).
const CONFIDENTIALITE = require('../data/confidentialite.json');
for (const [code, a] of Object.entries(CONFIDENTIALITE.adresses)) if (LANGUES[code]) LANGUES[code].pages.confidentialite = a.page;
for (const [code, l] of Object.entries(LANGUES)) {
  const a = GALERIE.adresses[code];
  if (!a) continue;
  l.pages['galerie-animations'] = a.entree;
  for (const g of GALERIE.groupes) l.pages[`galerie-animations-${g.id}`] = a.groupe.replace('{slug}', g.slugs[a.slugs]);
}

// Les outils dont le texte était déjà traduit dans leur dictionnaire
// (prompt-cc-outils-langues.md, étape 1) : une page par langue, écrite par
// scripts/build-outils-langues.js depuis la page française. Les adresses
// sont déclarées dans data/outils-langues.json, versées ici comme celles
// de la galerie.
const OUTILS_TRADUITS = require('../data/outils-langues.json').pages
  .map((p) => ({ ...p, nom: `outil-${p.source.replace(/\.html$/, '')}` }));
for (const p of OUTILS_TRADUITS) {
  LANGUES.fr.pages[p.nom] = p.source;
  for (const [code, c] of Object.entries(p.langues)) LANGUES[code].pages[p.nom] = c.dossier;
}

// Les pages sur les carrés magiques d'ordre pair et d'ordre 6 (2026-10-09) : français et
// anglais seulement, les autres langues n'existent pas encore.
LANGUES.fr.pages['carres-magiques-ordre-pair'] = 'carres-magiques-ordre-pair.html';
LANGUES.en.pages['carres-magiques-ordre-pair'] = 'en/even-order-magic-square-construction/';
LANGUES.fr.pages['carre-magique-ordre-6'] = 'carre-magique-ordre-6.html';
LANGUES.en.pages['carre-magique-ordre-6'] = 'en/order-6-magic-square/';
LANGUES.fr.pages['arithmogeometrie'] = 'arithmogeometrie.html';
LANGUES.en.pages['arithmogeometrie'] = 'en/arithmogeometry/';
LANGUES.es.pages['arithmogeometrie'] = 'es/que-es-la-aritmogeometria/';

// Les petites pages en portugais (lot 3a, 2026-12-21) : à propos, comme les pages anglaises (mêmes slugs).
LANGUES.pt.pages['a-propos'] = 'pt/about/';
LANGUES.pt.pages['recherche'] = 'pt/search/';
LANGUES.pt.pages['arithmogeometrie'] = 'pt/arithmogeometry/';
LANGUES.pt.pages['carre-magique-ordre-6'] = 'pt/order-6-magic-square/';
LANGUES.pt.pages['carres-magiques-ordre-pair'] = 'pt/even-order-magic-square-construction/';

// Les petites pages en chinois (lot 3b, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.zh.pages['a-propos'] = 'zh/about/';
LANGUES.zh.pages['recherche'] = 'zh/search/';
LANGUES.zh.pages['arithmogeometrie'] = 'zh/arithmogeometry/';
LANGUES.zh.pages['carre-magique-ordre-6'] = 'zh/order-6-magic-square/';
LANGUES.zh.pages['carres-magiques-ordre-pair'] = 'zh/even-order-magic-square-construction/';

// Les petites pages en russe (lot 3c, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.ru.pages['a-propos'] = 'ru/about/';
LANGUES.ru.pages['recherche'] = 'ru/search/';
LANGUES.ru.pages['arithmogeometrie'] = 'ru/arithmogeometry/';
LANGUES.ru.pages['carre-magique-ordre-6'] = 'ru/order-6-magic-square/';
LANGUES.ru.pages['carres-magiques-ordre-pair'] = 'ru/even-order-magic-square-construction/';

// Les petites pages en hindi (lot 3d, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.hi.pages['a-propos'] = 'hi/about/';
LANGUES.hi.pages['recherche'] = 'hi/search/';
LANGUES.hi.pages['arithmogeometrie'] = 'hi/arithmogeometry/';
LANGUES.hi.pages['carre-magique-ordre-6'] = 'hi/order-6-magic-square/';
LANGUES.hi.pages['carres-magiques-ordre-pair'] = 'hi/even-order-magic-square-construction/';

// Les petites pages en allemand (lot 3e, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.de.pages['a-propos'] = 'de/about/';
LANGUES.de.pages['recherche'] = 'de/search/';
LANGUES.de.pages['arithmogeometrie'] = 'de/arithmogeometry/';
LANGUES.de.pages['carre-magique-ordre-6'] = 'de/order-6-magic-square/';
LANGUES.de.pages['carres-magiques-ordre-pair'] = 'de/even-order-magic-square-construction/';

// Les petites pages en italien (lot 3f, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.it.pages['a-propos'] = 'it/about/';
LANGUES.it.pages['recherche'] = 'it/search/';
LANGUES.it.pages['arithmogeometrie'] = 'it/arithmogeometry/';
LANGUES.it.pages['carre-magique-ordre-6'] = 'it/order-6-magic-square/';
LANGUES.it.pages['carres-magiques-ordre-pair'] = 'it/even-order-magic-square-construction/';

// Les petites pages en japonais (lot 3g, 2026-12-22) : mêmes slugs que les pages anglaises.
LANGUES.ja.pages['a-propos'] = 'ja/about/';
LANGUES.ja.pages['recherche'] = 'ja/search/';
LANGUES.ja.pages['arithmogeometrie'] = 'ja/arithmogeometry/';
LANGUES.ja.pages['carre-magique-ordre-6'] = 'ja/order-6-magic-square/';
LANGUES.ja.pages['carres-magiques-ordre-pair'] = 'ja/even-order-magic-square-construction/';

// La valeur hreflang (et <html lang>) d'un code de langue.
const hreflangDeCode = (lang) => LANGUES[lang].hreflang || lang;

// Un groupe : [code de langue, URL absolue, chemin du fichier dans le dépôt].
// « rangee » dit si ses pages portent une rangée de langues VISIBLE, engendrée
// depuis cette liste. Le hreflang parle aux moteurs ; la rangée parle aux gens,
// et rien ne garantissait jusqu'ici qu'ils disent la même chose.
// Une page d'une langue pour un groupe : [code, URL absolue, fichier du dépôt].
function pageDe(lang, groupe) {
  const p = LANGUES[lang].pages[groupe];
  if (p === undefined) return null;
  return [lang, `${SITE}/${p}`, p === '' || p.endsWith('/') ? `${p}index.html` : p];
}
// Les pages d'un groupe, tirées de LANGUES, dans l'ordre de la table.
const pagesDe = (groupe) => Object.keys(LANGUES).map((l) => pageDe(l, groupe)).filter(Boolean);

const GROUPES = [
  {
    nom: 'livre',
    changefreq: 'monthly',
    priority: '0.8',
    // Les pages du livre portent leur rangée « Autres langues » dans leur
    // corps (<p class="other-langs">) : elle est engendrée par
    // scripts/build-langues.js, depuis cette même table — pas par la région
    // des rangées de build-header.js.
    rangee: false,
    pages: pagesDe('livre'),
  },
  { nom: 'accueil', changefreq: 'monthly', priority: '1.0', rangee: true, pages: pagesDe('accueil') },
  { nom: 'lexique', changefreq: 'monthly', priority: '0.6', rangee: true, pages: pagesDe('lexique') },
];

// Articles traduits en anglais (en/articles/), un groupe par article.
// La liste anglaise (en/articles/) est engendrée depuis cette même liste
// par scripts/build-articles.js.
const ARTICLES_TRADUITS = [
  ['arlequin-trismegiste', 'thrice-great-harlequin'],
  ['axes-lignes-nodales', 'axes-are-nodal-lines'],
  ['cymatique-spectre-d-un-motif', 'cymatics-spectrum-of-a-pattern'],
  ['encodeur-cacher-n-est-pas-proteger', 'encoder-hiding-is-not-protecting'],
  ['foliage-bouffons-de-cour', 'foliage-court-jesters'],
  ['habit-du-grand-pretre', 'high-priests-garment'],
  ['hanuman-et-arlequin', 'hanuman-and-harlequin'],
  ['reminiscence-caillou-carre', 'reminiscence-pebble-square'],
  ['verticalite-damier-mosaique-echiquier', 'verticality-chequer-mosaic-chessboard'],
];
// La page sur l'auteur : à propos (français), about (anglais, qui reprend
// aussi brevets et dessins et modèles de profil.html).
GROUPES.push({ nom: 'a-propos', changefreq: 'monthly', priority: '0.6', rangee: true, pages: pagesDe('a-propos') });
// La liste des dépôts (data/travaux.json, scripts/build-travaux.js).
GROUPES.push({ nom: 'travaux', changefreq: 'weekly', priority: '0.6', rangee: true, pages: pagesDe('travaux') });
// Les outils et le soutien (lot « six langues ») : pages d'entrée en chinois
// et en russe vers les outils et la page de paiement, qui restent en
// français. Il n'en existe pas de version anglaise : ces deux groupes n'ont
// donc PAS de x-default (voir hreflangDe) — le x-default du site est
// l'anglais, et le déclarer vers une autre langue sur deux pages seulement
// ferait atterrir un visiteur étranger dans deux langues selon la page.
// Les quatre pages de recherche (scripts/build-recherche.mjs). Elles
// existaient en quatre langues sans aucun hreflang : rien ne vérifiait
// qu'une page traduite figure dans un groupe — tools/compte_hreflang.mjs le
// vérifie désormais. Ni chinois ni russe : il n'existe pas de page de
// recherche dans ces langues, et un hreflang vers une page absente promet
// une traduction pour livrer un 404.
GROUPES.push({
  nom: 'recherche',
  changefreq: 'monthly',
  priority: '0.4',
  rangee: true,
  // noindex : ces pages portent leurs hreflang mais n'entrent PAS au sitemap
  // — une URL soumise et marquée noindex est un signal contradictoire que
  // Search Console signale.
  sitemap: false,
  pages: pagesDe('recherche'),
});
GROUPES.push({ nom: 'gammes', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('gammes') });
GROUPES.push({ nom: 'galerie-bicolore-up', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('galerie-bicolore-up') });
// La galerie du corpus de 1 056 (construction centrée, « Two Geomantic Phases », 23 décembre 2026) : deux pages
// jumelles (tricolore, bicolore), français seulement pour l'instant ; remplace dans la navigation principale les
// galeries bicolore (142), tricolore (256) et bicolore UP (314), qui restent en ligne par adresse directe.
// Adresses : data/galerie-1056.json (scripts/build-galerie-1056-tri.js, scripts/build-galerie-1056-bi.js).
const GALERIE_1056 = require('../data/galerie-1056.json');
LANGUES.fr.pages['galerie-1056-tri'] = GALERIE_1056.adresses.fr.tri;
LANGUES.fr.pages['galerie-1056-bi'] = GALERIE_1056.adresses.fr.bi;
GROUPES.push({ nom: 'galerie-1056-tri', changefreq: 'monthly', priority: '0.7', rangee: true, xDefaut: 'fr', pages: pagesDe('galerie-1056-tri') });
GROUPES.push({ nom: 'galerie-1056-bi', changefreq: 'monthly', priority: '0.7', rangee: true, xDefaut: 'fr', pages: pagesDe('galerie-1056-bi') });
// La Galerie bicolore à demi-décalage (prompt 473, 15 déc. 2026) : brouillon en français, noindex, non liée, hors sitemap — sitemap: false.
GROUPES.push({ nom: 'galerie-bicolore-demi-decalage', changefreq: 'monthly', priority: '0.5', rangee: true, sitemap: false, xDefaut: 'fr', pages: [['fr', `${SITE}/galerie-bicolore-demi-decalage.html`, 'galerie-bicolore-demi-decalage.html']] });
GROUPES.push({ nom: 'confidentialite', changefreq: 'yearly', priority: '0.3', rangee: true, pages: pagesDe('confidentialite') });
GROUPES.push({ nom: 'galerie-animations', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('galerie-animations') });
for (const g of GALERIE.groupes) {
  GROUPES.push({ nom: `galerie-animations-${g.id}`, changefreq: 'monthly', priority: '0.6', rangee: true, pages: pagesDe(`galerie-animations-${g.id}`) });
}
for (const p of OUTILS_TRADUITS) {
  GROUPES.push({ nom: p.nom, changefreq: 'monthly', priority: p.priorite, rangee: false, pages: pagesDe(p.nom) });
}
// La notion, en une page (prompt 194, point 3) : français et anglais.
GROUPES.push({ nom: 'arithmogeometrie', changefreq: 'monthly', priority: '0.8', rangee: true, pages: pagesDe('arithmogeometrie') });
GROUPES.push({ nom: 'carre-magique-ordre-6', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('carre-magique-ordre-6') });
GROUPES.push({ nom: 'carres-magiques-ordre-pair', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('carres-magiques-ordre-pair') });
GROUPES.push({ nom: 'outils', changefreq: 'monthly', priority: '0.7', rangee: true, pages: pagesDe('outils') });
GROUPES.push({ nom: 'soutien', changefreq: 'monthly', priority: '0.6', rangee: true, pages: pagesDe('soutien') });
// La liste des articles elle-même : articles.html et sa jumelle anglaise.
GROUPES.push({ nom: 'articles', changefreq: 'weekly', priority: '0.7', rangee: true, pages: pagesDe('articles') });
for (const [fr, en] of ARTICLES_TRADUITS) {
  GROUPES.push({
    nom: `article-${fr}`,
    changefreq: 'monthly',
    priority: '0.6',
    rangee: true,
    pages: [
      ['fr', `${SITE}/articles/${fr}.html`, `articles/${fr}.html`],
      ['en', `${SITE}/en/articles/${en}.html`, `en/articles/${en}.html`],
    ],
  });
}

// Les 64 hexagrammes et leur index, en français et en anglais : 65 paires
// calculées depuis scripts/hexagrammes-adresses.js — la même source que les
// deux générateurs de pages — plutôt qu'une liste de 65 entrées à la main.
const ADRESSES_HEXAGRAMMES = require('./hexagrammes-adresses.js');
for (const chrono of [null, ...Array.from({ length: 64 }, (_, i) => i)]) {
  GROUPES.push({
    nom: chrono === null ? 'hexagrammes' : `hexagramme-${chrono}`,
    changefreq: chrono === null ? 'monthly' : 'yearly',
    priority: chrono === null ? '0.6' : '0.5',
    rangee: true,
    pages: Object.keys(LANGUES).filter((l) => LANGUES[l].hexagrammes).map((lang) => [lang, ADRESSES_HEXAGRAMMES.url(chrono, lang), ADRESSES_HEXAGRAMMES.fichier(chrono, lang)]),
  });
}

// Les chapitres du livre en HTML (tools/livre_html.py), un groupe par
// chapitre, tirés de data/livre/chapitres.json — la même source que le
// générateur des pages. Un chapitre encore sans page anglaise forme un groupe
// sans x-default (CHAPITRES_SANS_ANGLAIS), le temps que l'anglais soit publié.
const CHAPITRES_SANS_ANGLAIS = new Set();
for (const ch of require('../data/livre/chapitres.json').chapitres) {
  const pages = Object.keys(LANGUES).filter((l) => ch[l] && ch[l].chemin)
    .map((l) => [l, `${SITE}/${ch[l].chemin}`, `${ch[l].chemin}index.html`]);
  if (!pages.length) continue;
  const nom = `chapitre-${ch.n}`;
  if (!pages.some(([l]) => l === LANGUE_PAR_DEFAUT)) CHAPITRES_SANS_ANGLAIS.add(nom);
  GROUPES.push({ nom, changefreq: 'yearly', priority: '0.7', rangee: false, pages });
}

// Les pages de questions des travaux : travaux/<id>-questions.html (français) et ses traductions RÉELLES, es/preguntas/<id>.html et th/questions/<id>.html
// (engendrées par scripts/questions-langues.js seulement si TOUTES les questions du travail sont traduites). Un groupe par travail qui a au moins une
// traduction, avec les seules langues dont la page existe dans le dépôt. Pas de page anglaise : x-default → la page française (xDefaut, prompt 456).
{
  const fsq = require('fs');
  const pathq = require('path');
  const racineq = pathq.join(__dirname, '..');
  const ex = (rel) => fsq.existsSync(pathq.join(racineq, rel));
  const dirs = { es: 'es/preguntas', th: 'th/questions' };
  const ids = new Set();
  for (const d of Object.values(dirs)) {
    const abs = pathq.join(racineq, d);
    if (fsq.existsSync(abs)) for (const f of fsq.readdirSync(abs)) if (f.endsWith('.html') && f !== 'index.html') ids.add(f.slice(0, -5));
  }
  for (const id of [...ids].sort()) {
    if (!ex(`travaux/${id}-questions.html`)) continue;
    const pages = [['fr', `${SITE}/travaux/${id}-questions.html`, `travaux/${id}-questions.html`]];
    for (const l of ['es', 'th']) if (ex(`${dirs[l]}/${id}.html`)) pages.push([l, `${SITE}/${dirs[l]}/${id}.html`, `${dirs[l]}/${id}.html`]);
    if (pages.length > 1) GROUPES.push({ nom: `questions-${id}`, changefreq: 'monthly', priority: '0.5', rangee: false, xDefaut: 'fr', pages });
  }
}

// Un bloc liste TOUS les équivalents, y compris la page elle-même : les pages
// d'un même groupe portent donc exactement les mêmes lignes.
// Le code de langue devient sa valeur hreflang (zh -> zh-Hans). Un groupe
// sans page anglaise n'a pas de x-default plutôt qu'un autre défaut.
function hreflangDe(groupe) {
  const defaut = groupe.pages.find(([lang]) => lang === LANGUE_PAR_DEFAUT) || (groupe.xDefaut ? groupe.pages.find(([lang]) => lang === groupe.xDefaut) : undefined);
  return groupe.pages
    .map(([lang, href]) => [hreflangDeCode(lang), href])
    .concat(defaut ? [['x-default', defaut[1]]] : []);
}

// -------------------------------------------------------------------------
// Cohérence de la déclaration, vérifiée au chargement : le module refuse de
// se charger plutôt que de laisser passer un groupe malformé, ce qui protège
// les deux consommateurs d'un coup. L'existence des fichiers, elle, est
// vérifiée par build-header.js --verifie (il a le dépôt sous la main).
// -------------------------------------------------------------------------
const SANS_X_DEFAUT = new Set([]); // « outils » et « soutien » l'étaient tant qu'il n'y avait pas de page anglaise ; elles existent depuis le prompt 185
const vus = new Map();
for (const g of GROUPES) {
  const langues = g.pages.map(([lang]) => lang);

  const doublon = langues.find((l, i) => langues.indexOf(l) !== i);
  if (doublon) {
    throw new Error(
      `langues.js : le groupe « ${g.nom} » déclare deux fois la langue « ${doublon} ». ` +
      `Un bloc hreflang lie une page à UNE page par langue.`);
  }

  // Seuls les groupes déclarés SANS_X_DEFAUT peuvent manquer d'anglais : un
  // oubli ailleurs retirerait le x-default sans que rien ne le signale.
  if (g.xDefaut && !langues.includes(g.xDefaut)) throw new Error(`langues.js : le groupe « ${g.nom} » déclare xDefaut « ${g.xDefaut} », absent de ses pages.`);
  if (!langues.includes(LANGUE_PAR_DEFAUT) && !g.xDefaut && !SANS_X_DEFAUT.has(g.nom) && !CHAPITRES_SANS_ANGLAIS.has(g.nom)) {
    throw new Error(
      `langues.js : le groupe « ${g.nom} » n'a pas d'entrée « ${LANGUE_PAR_DEFAUT} », ` +
      `la langue par défaut. Son x-default pointerait vers une page inexistante.`);
  }

  for (const [lang] of g.pages) {
    if (!LANGUES[lang]) {
      throw new Error(
        `langues.js : le groupe « ${g.nom} » déclare la langue « ${lang} », ` +
        `qui n'a ni nom ni intitulé dans LANGUES. La rangée visible afficherait un trou.`);
    }
  }

  for (const [, , fichier] of g.pages) {
    if (vus.has(fichier)) {
      throw new Error(
        `langues.js : « ${fichier} » appartient à la fois au groupe « ${vus.get(fichier)} » ` +
        `et au groupe « ${g.nom} ». Une page ne peut être dans deux groupes.`);
    }
    vus.set(fichier, g.nom);
  }
}

// Vue pour build-header.js : fichier -> son bloc hreflang.
const BLOC_PAR_FICHIER = new Map(
  GROUPES.flatMap((g) => g.pages.map(([, , fichier]) => [fichier, hreflangDe(g)])));

// Toute page qui a au moins une jumelle porte la rangée « Autres langues » (décision d'Anibal, prompt 492, 17 décembre 2026) : elle liste les jumelles
// de son groupe, ni plus ni moins. Les pages qui ne portent pas encore le marqueur @langues le reçoivent de tools/poser_rangee_langues.py.
for (const g of GROUPES) if (g.pages.length > 1) g.rangee = true; // y compris les groupes qui la refusaient (outils, recherche, tirage, Voir sa musique, questions, chapitres)

// Vue pour build-header.js : fichier -> la rangée visible à poser, ou rien.
// Elle liste les AUTRES langues, comme les pages du livre : une page ne se
// propose pas elle-même. Le hreflang, lui, liste tout y compris la page —
// les deux règles diffèrent, et c'est voulu.
const RANGEE_PAR_FICHIER = new Map(
  GROUPES.filter((g) => g.rangee).flatMap((g) => g.pages.map(([lang, , fichier]) => [
    fichier,
    {
      libelle: LANGUES[lang].autres,
      liens: g.pages
        .filter(([autre]) => autre !== lang)
        .map(([autre, href]) => ({ href, nom: LANGUES[autre].nom, lang: hreflangDeCode(autre) })),
    },
  ])));

// Vue pour generate-sitemap.js : une entrée de sitemap par page traduite.
const PAGES_TRADUITES = GROUPES.filter((g) => g.sitemap !== false).flatMap((g) =>
  g.pages.map(([, loc, file]) => ({
    loc,
    file,
    changefreq: g.changefreq,
    priority: g.priority,
    hreflang: hreflangDe(g),
  })));

// -------------------------------------------------------------------------
// L'adresse d'une page dans une langue (audit du 7 octobre 2026 : le créateur
// français renvoyait à l'index anglais des motifs, alors que /fr/motifs/
// existe). Un lien se compose depuis la langue de la page qui le porte : on
// nomme la page visée par son fichier, la table dit où elle vit dans cette
// langue. Les groupes ci-dessus en sont la source ; s'y ajoutent les pages
// qui posent leur hreflang elles-mêmes, hors groupes.
// -------------------------------------------------------------------------
const EQUIVALENTS_HORS_GROUPES = [
  // scripts/generate-motif-pages.js écrit les deux index et leur hreflang
  { en: 'motifs/', fr: 'fr/motifs/' },
  // scripts/generate-fiches-formes.js : les index des 128 formes (prompt 250, point 3)
  { en: 'forms/', fr: 'fr/formes/' },
];
const fichierDe = (p) => (p === '' || p.endsWith('/') ? `${p}index.html` : p);
const EQUIVALENTS = new Map();
for (const g of GROUPES) {
  const table = Object.fromEntries(g.pages.map(([lang, , fichier]) => [lang, fichier]));
  for (const [, , fichier] of g.pages) EQUIVALENTS.set(fichier, table);
}
for (const e of EQUIVALENTS_HORS_GROUPES) {
  const table = Object.fromEntries(Object.entries(e).map(([lang, p]) => [lang, fichierDe(p)]));
  for (const f of Object.values(table)) EQUIVALENTS.set(f, table);
}
// Le chemin (depuis la racine) de la page `chemin` dans la langue `lang` :
// « contact.html », « en » → « en/contact/ ». Rend `chemin` inchangé si la
// page n'a pas d'équivalent dans cette langue, ou si elle y est déjà.
function adresseDans(chemin, lang) {
  const table = EQUIVALENTS.get(fichierDe(chemin));
  const cible = table && table[lang];
  if (!cible || cible === fichierDe(chemin)) return chemin;
  return cible.replace(/(^|\/)index\.html$/, '$1');
}

// La même chose pour une adresse absolue du site (« https://anibal-amiot.com/
// contact.html »). Une adresse qui porte une requête ou une ancre, ou qui
// sort du site, est rendue telle quelle.
function urlDans(url, lang) {
  if (!url.startsWith(`${SITE}/`) || /[?#]/.test(url)) return url;
  return `${SITE}/${adresseDans(url.slice(SITE.length + 1), lang)}`;
}

// -------------------------------------------------------------------------
// L'annonce d'un changement de langue (décision d'Anibal, 7 octobre 2026) :
// un lien vers une page qui n'existe pas dans la langue de la page le dit
// AVANT le clic — hreflang, et la langue en clair après le libellé, avec les
// mots que les pieds de page employaient déjà (« Tools (French) »,
// « Motivos (inglés) »). Par langue de la page, le nom de la langue visée.
// -------------------------------------------------------------------------
const ANNONCES = {
  fr: { en: '(en anglais)' },
  en: { fr: '(French)' },
  es: { fr: '(francés)', en: '(inglés)' },
  th: { fr: '(ภาษาฝรั่งเศส)', en: '(ภาษาอังกฤษ)' },
  zh: { fr: '（法文）', en: '（英文）' },
  ru: { fr: '(на французском)', en: '(на английском)' },
  pt: { fr: '(em francês)', en: '(em inglês)' },
  hi: { fr: '(फ़्रेंच में)', en: '(अंग्रेज़ी में)' },
  de: { fr: '(auf Französisch)', en: '(auf Englisch)' },
  it: { fr: '(in francese)', en: '(in inglese)' },
  ja: { fr: '（フランス語）', en: '（英語）' },
};
for (const l of Object.keys(LANGUES)) if (!ANNONCES[l]) throw new Error(`langues.js : pas d'annonce de langue pour « ${l} »`);
const LANGUE_DU_FICHIER = new Map();
// La langue (code de LANGUES) d'une page du dépôt, lue dans son <html lang>.
function langueDuFichier(chemin) {
  const f = fichierDe(chemin.split(/[?#]/)[0]);
  // la visionneuse change de langue avec ?read= : son <html lang> ne dit rien
  if (f.startsWith('book-viewer/')) return null;
  if (!LANGUE_DU_FICHIER.has(f)) {
    let code = null;
    try {
      const s = require('fs').readFileSync(require('path').join(__dirname, '..', f), 'utf8');
      const h = (/<html[^>]*\slang="([^"]+)"/i.exec(s) || [])[1];
      code = Object.keys(LANGUES).find((c) => hreflangDeCode(c) === h) || null;
    } catch { code = null; }
    LANGUE_DU_FICHIER.set(f, code);
  }
  return LANGUE_DU_FICHIER.get(f);
}
// Ce qu'un lien vers `chemin` doit annoncer sur une page en `lang` : rien si
// la page visée est dans cette langue (ou y a son équivalent, voir
// adresseDans), sinon { hreflang, texte }.
function annonceVers(chemin, lang) {
  const ici = adresseDans(chemin, lang);
  const cible = langueDuFichier(ici);
  if (!cible || cible === lang) return null;
  const texte = ANNONCES[lang] && ANNONCES[lang][cible];
  if (!texte) throw new Error(`langues.js : pas d'annonce « ${cible} » pour une page « ${lang} »`);
  return { hreflang: hreflangDeCode(cible), texte };
}

// Annonce, dans un morceau de HTML d'une page en `lang` (son fichier :
// `fichierPage`, pour lire les liens relatifs), chaque lien vers une page
// d'une autre langue sans équivalent : hreflang, et la langue en clair à la
// fin du libellé. Un lien qui porte déjà hreflang (une rangée de langues, un
// drapeau d'édition, une annonce écrite) n'est pas touché ; un lien sans
// texte (une image) non plus.
// L'espace avant l'annonce : aucun devant une parenthèse pleine chasse (chinois).
const espaceAvant = (texte) => (texte.startsWith('（') ? '' : ' ');
function annoncerLiens(html, lang, fichierPage) {
  const path = require('path');
  const dossier = path.posix.dirname(fichierPage);
  return html.replace(/<a\b([^>]*)>([\s\S]*?)<\/a>/g, (m, attrs, dedans) => {
    if (/\shreflang=/.test(attrs) || dedans.includes('lien-langue') || !dedans.replace(/<[^>]*>/g, '').trim()) return m;
    const href = (/\shref="([^"]*)"/.exec(attrs) || [])[1];
    if (!href || /^(#|mailto:|javascript:)/.test(href)) return m;
    let rel;
    if (href.startsWith(`${SITE}/`)) rel = href.slice(SITE.length + 1);
    else if (/^[a-z][a-z0-9+.-]*:|^\/\//i.test(href)) return m;
    // un lien « /page.html » part de la RACINE du site, pas du dossier de la page (la liste « Voir aussi » de « Voir sa musique » en porte, prompt 202)
    else if (href.startsWith('/')) rel = path.posix.normalize(href.slice(1));
    else rel = path.posix.normalize(path.posix.join(dossier, href));
    rel = rel.split(/[?#]/)[0].replace(/^\.\//, '');
    if (rel.startsWith('../')) return m;
    const a = annonceVers(rel === '.' ? '' : rel, lang);
    return a ? `<a${attrs} hreflang="${a.hreflang}">${dedans}${espaceAvant(a.texte)}<span class="lien-langue">${a.texte}</span></a>` : m;
  });
}

module.exports = {
  SITE, MEDIAS_BASE, MEDIAS_PDF, MEDIAS_PAGES, NOM_PDF, LANGUE_PAR_DEFAUT, LANGUES, GROUPES, hreflangDeCode, pageDe,
  BLOC_PAR_FICHIER, RANGEE_PAR_FICHIER, PAGES_TRADUITES, ARTICLES_TRADUITS,
  adresseDans, urlDans, annonceVers, ANNONCES, annoncerLiens, espaceAvant,
};
