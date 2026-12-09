// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE
// galerie-bicolore-up.js — la bascule bicolore / tricolore, les deux onglets (ordre 6, ordre 12), la bascule 12 / 24 classes, le filtre des 314 classes
// et l'image en grand avec téléchargement PNG / SVG. La page se lit sans ce script (tout est dans le HTML) ; il ne fait aucune requête.
(function () {
  'use strict';
  var page = document.getElementById('gb-page');
  if (!page) return;
  document.documentElement.classList.add('gb-js');
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function pressed(groupe, attr, valeur) {
    $$('button', groupe).forEach(function (b) { if (b.hasAttribute(attr)) b.setAttribute('aria-pressed', String(b.getAttribute(attr) === valeur)); });
  }
  // Lecture
  var lect = $('#gb-lecture');
  lect.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-lecture]'); if (!b) return;
    page.classList.toggle('gb-lecture-tri', b.getAttribute('data-lecture') === 'tri');
    pressed(lect, 'data-lecture', b.getAttribute('data-lecture'));
  });
  // Onglets
  var onglets = $('#gb-onglets');
  function onglet(id) {
    $$('[data-panneau]').forEach(function (p) { p.hidden = p.getAttribute('data-panneau') !== id; });
    $$('button[data-onglet]', onglets).forEach(function (b) { b.setAttribute('aria-selected', String(b.getAttribute('data-onglet') === id)); });
  }
  onglets.addEventListener('click', function (e) { var b = e.target.closest('button[data-onglet]'); if (b) onglet(b.getAttribute('data-onglet')); });
  // 12 / 24 classes
  var bas = $('#gb-bascule6');
  function sous(id) {
    $$('.gb-sous').forEach(function (s) { s.hidden = s.getAttribute('data-sous') !== id; });
    pressed(bas, 'data-sous', id);
  }
  bas.addEventListener('click', function (e) { var b = e.target.closest('button[data-sous]'); if (b) sous(b.getAttribute('data-sous')); });
  // Filtre des 314 classes
  var fil = $('#gb-filtres');
  fil.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-filtre]'); if (!b) return;
    var f = b.getAttribute('data-filtre');
    $$('#gb-grille12 .gb-fig').forEach(function (g) {
      var o = g.getAttribute('data-origine'), pic = g.getAttribute('data-pic');
      g.hidden = !(f === 'tous' || f === o || (f === 'pic44' && o === 'N' && pic === '4,4'));
    });
    pressed(fil, 'data-filtre', f);
  });
  onglet('ordre6'); sous('ordre6-isometries-12');
  // Image en grand
  var dlg = $('#gb-dialog');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  page.addEventListener('click', function (e) {
    var a = e.target.closest('a.gb-zoom'); if (!a) return;
    e.preventDefault();
    var f = a.closest('.gb-fig'), tri = page.classList.contains('gb-lecture-tri');
    var src = f.getAttribute(tri ? 'data-tri' : 'data-bi');
    $('#gb-grand').src = src; $('#gb-grand').alt = $('img.' + (tri ? 'gb-tri' : 'gb-bi'), f).alt;
    $('#gb-nom').textContent = f.getAttribute('data-nom'); $('#gb-orig').textContent = f.getAttribute('data-orig');
    var png = $('#gb-png'); png.href = src; png.setAttribute('download', src.split('/').pop());
    var svg = $('#gb-svg'), s = !tri && f.getAttribute('data-svg');
    svg.hidden = !s; if (s) { svg.href = s; svg.setAttribute('download', s.split('/').pop()); }
    dlg.showModal();
  });
  $('#gb-fermer').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
})();
