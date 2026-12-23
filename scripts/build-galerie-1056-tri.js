#!/usr/bin/env node
/* ============================================================
   © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès — AGPL v3 / licence commerciale sur demande : voir LICENSE

   La page « Galerie du corpus de 1 056 — lecture tricolore » (galerie-1056-tri.html) : lecture tricolore des 1 056
   motifs du corpus centré (construction « Two Geomantic Phases », 23 décembre 2026). Remplace, dans la navigation
   principale, les trois galeries antérieures (256, 142 et 314 classes), qui restent en ligne par adresse directe et
   depuis le lexique. Voir scripts/lib-galerie-1056.js pour la logique commune aux deux pages (tricolore/bicolore).

   Usage : node scripts/build-galerie-1056-tri.js            écrit la page
           node scripts/build-galerie-1056-tri.js --verifie  échoue si elle est périmée
   ============================================================ */
'use strict';
require('./lib-galerie-1056.js').ecrire('tri');
