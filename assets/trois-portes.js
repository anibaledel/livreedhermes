// trois-portes.js — La Livrée d'Hermès
// © Anibal Edelberto Amiot 2026 — AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
//
// La barre « Trois portes » : un bouton par page sonore, avec sa ligne de rôle.
//   Cymatique ........ « Explorer les figures »    (chladni.html)
//   Voir sa musique .. « Visualiser une musique »  (musique-chladni.html)
//   Fond d'écran ..... « Animer un pavage »        (fonds-ecran.html)   (sous-titres du 14 décembre 2026, prompt 459)
// Elle vit dans ces trois pages seulement (ce n'est PAS un élément de la navigation engendrée par nav-tiles.js) :
// chaque page porte <nav class="trois-portes" data-page="chladni|musique|fonds"></nav> sous son titre, et ce module la remplit.
// La langue est celle de <html lang> et suit ses changements (chladni.html la change sans recharger). Une langue sans texte, ou un texte
// manquant, retombe sur le français. Les huit langues sont rédigées (fr, en ; es, th, zh, ru, pt, hi, de, it, ja par IA : docs/i18n/i18n_todo_trois-portes.md). Les adresses sont absolues
// depuis la racine du site ; une langue sans page traduite renvoie vers la page française.
const PORTES = ['chladni', 'musique', 'fonds'];
const ADRESSES = {
  fr: { chladni: '/chladni.html', musique: '/musique-chladni.html', fonds: '/fonds-ecran.html' },
  en: { chladni: '/en/chladni/', musique: '/en/see-your-music/', fonds: '/en/wallpapers/' },
  es: { chladni: '/es/chladni/', musique: '/es/ver-tu-musica/', fonds: '/es/fondos-de-pantalla/' },
  th: { chladni: '/th/chladni/', musique: '/th/see-your-music/', fonds: '/th/wallpapers/' },
  zh: { musique: '/zh/see-your-music/' }, // Cymatique et Fond d'écran n'existent pas encore dans ces quatre langues : la page française
  ru: { musique: '/ru/see-your-music/' },
  pt: { musique: '/pt/see-your-music/' },
  hi: { musique: '/hi/see-your-music/' },
  de: { musique: '/de/see-your-music/' },
  it: { musique: '/it/see-your-music/' },
  ja: { musique: '/ja/see-your-music/' },
};
export const TEXTES = {
  fr: { titre: 'Les trois pages sonores', chladni: ['Cymatique', 'Explorer les figures'], musique: ['Voir sa musique', 'Visualiser une musique'], fonds: ['Fond d\'écran', 'Animer un pavage'] },
  en: { titre: 'The three sound pages', chladni: ['Cymatics', 'Explore the figures'], musique: ['See your music', 'Visualise a piece of music'], fonds: ['Wallpaper', 'Animate a tiling'] },
  es: { titre: 'Las tres páginas sonoras', chladni: ['Cimática', 'Explorar las figuras'], musique: ['Ver tu música', 'Visualizar una música'], fonds: ['Fondo de pantalla', 'Animar un teselado'] },
  th: { titre: 'สามหน้าแห่งเสียง', chladni: ['ไซมาติกส์', 'สำรวจรูปทรง'], musique: ['มองเห็นดนตรีของคุณ', 'มองเห็นดนตรีเป็นภาพ'], fonds: ['วอลเปเปอร์', 'ทำให้ลายปูต่อเนื่องเคลื่อนไหว'] },
  zh: { titre: '三个声音页面', chladni: ['音流学', '探索图形'], musique: ['看见你的音乐', '将音乐可视化'], fonds: ['壁纸', '让拼贴动起来'] },
  ru: { titre: 'Три страницы о звуке', chladni: ['Киматика', 'Исследовать фигуры'], musique: ['Увидеть свою музыку', 'Визуализировать музыку'], fonds: ['Обои', 'Оживить мозаику'] },
  pt: { titre: 'As três páginas sonoras', chladni: ['Cimática', 'Explorar as figuras'], musique: ['Ver a sua música', 'Visualizar uma música'], fonds: ['Fundos de ecrã', 'Animar um ladrilhamento'] },
  de: { titre: 'Die drei Klangseiten', chladni: ['Kymatik', 'Die Figuren erkunden'], musique: ['Die eigene Musik sehen', 'Musik sichtbar machen'], fonds: ['Hintergrundbild', 'Ein Parkett animieren'] },
  it: { titre: 'Le tre pagine sonore', chladni: ['Cimatica', 'Esplorare le figure'], musique: ['Vedere la propria musica', 'Visualizzare una musica'], fonds: ['Sfondo', 'Animare una pavimentazione'] },
  ja: { titre: '音の3つのページ', chladni: ['キマティクス', '図形を探る'], musique: ['自分の音楽を見る', '音楽を可視化する'], fonds: ['壁紙', '敷き詰めを動かす'] },
  hi: { titre: 'ध्वनि के तीन पृष्ठ', chladni: ['साइमैटिक्स', 'आकृतियाँ देखें'], musique: ['अपने संगीत को देखें', 'संगीत को दृश्य बनाएँ'], fonds: ['वॉलपेपर', 'टाइलिंग को चलायमान करें'] },
};
export const texte = (cle, langue) => (TEXTES[langue] && TEXTES[langue][cle]) || TEXTES.fr[cle];
export const adresse = (porte, langue) => (ADRESSES[langue] && ADRESSES[langue][porte]) || ADRESSES.fr[porte];

function dessiner(nav) {
  const langue = (document.documentElement.lang || 'fr').slice(0, 2).toLowerCase(), courante = nav.dataset.page;
  nav.setAttribute('aria-label', texte('titre', langue)); nav.replaceChildren();
  for (const p of PORTES) {
    const [libelle, role] = texte(p, langue), a = document.createElement('a');
    a.className = 'trois-portes-btn'; a.href = adresse(p, langue);
    if (p === courante) a.setAttribute('aria-current', 'page');
    const l = document.createElement('span'), r = document.createElement('span');
    l.className = 'trois-portes-libelle'; l.textContent = libelle; r.className = 'trois-portes-role'; r.textContent = role;
    a.append(l, r); nav.append(a);
  }
}
function demarrer() {
  const barres = [...document.querySelectorAll('nav.trois-portes[data-page]')]; if (!barres.length) return;
  barres.forEach(dessiner);
  new MutationObserver(() => barres.forEach(dessiner)).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
}
if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer); else demarrer(); }
