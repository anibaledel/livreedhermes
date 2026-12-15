// Galerie bicolore à demi-décalage : le sélecteur de style (triangles / aplat). © Anibal Edelberto Amiot 2026 — AGPL v3.
(() => {
  const page = document.getElementById('gb-page'), barre = document.getElementById('gb-style');
  if (!page || !barre) return;
  const choisir = (style) => { page.dataset.style = style; for (const b of barre.querySelectorAll('button')) b.setAttribute('aria-pressed', String(b.dataset.style === style)); };
  barre.addEventListener('click', (e) => { const b = e.target.closest('button[data-style]'); if (b) choisir(b.dataset.style); });
  choisir('tri');
})();
