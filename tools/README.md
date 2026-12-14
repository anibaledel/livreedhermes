# Outils : pièges de génération (à ne pas perdre)

Relevés le 14 décembre 2026.

## Ordre et effets de bord des générateurs

- `scripts/build-outils-langues.js` régénère les pages d'outils traduites (en, es, th…) **depuis la page française** et remet en français ce que la page française porte seule. Après lui, toujours : `node scripts/build-tirage-texte.js`, `node scripts/build-jsonld-pages.js`, puis la chaîne (`build-citer-galeries`, `build-resumes`, `build-header`, `build-couverture`…). Sans cela : `inLanguage: fr` et `datePublished` ramenés en arrière dans le JSON-LD, citations de galeries en français, noscript du tirage en français.
- Il réécrit aussi les pages bicolores traduites (`en/two-colour-patterns`, `es/motivos-bicolores`, `th/two-colour-patterns`) en y mettant un paragraphe en français : le paragraphe validé n'est pas dans le dictionnaire d'outils. **Restaurer ces trois pages** depuis `main` après chaque passage (ou compléter le dictionnaire).
- Un texte français du dictionnaire (`data/outils-langues.json`) qui ne se retrouve plus dans la page fait échouer le build (« la traduction a dérivé ») : c'est voulu ; corriger le dictionnaire, ne pas contourner. Les entrées retirées vont dans `remplacements_retires`.
- `scripts/build-resumes.js` lit le lexique : après un passage de `tools/lexique_depuis_depot.py`, annuler le bruit du lexique (`lexique.html`, `data/lexique.json`) avant de régénérer les pages de travaux, sinon elles divergent du lexique commité.
- Les modifications qui ne portent que sur `dateModified`, `datePublished`, `inLanguage` ou `generated_at_utc` sont du bruit de génération : les annuler.
- `tools/index_referents.mjs` et `tools/index_codes.mjs` se relancent après tout changement de pages ou de scripts (`--verifie` échoue sinon).
- `tools/check_hors_navigation.mjs` compare à `origin/main` : il échoue sur toute branche qui change le contenu et repasse au vert après la fusion.

## Alt des images

Décision de l'auteur (14 décembre 2026) : l'alt décrit l'image et rien d'autre. La queue « carré magique, stéganographie, cryptologie » n'est plus posée : `tools/ajouter_termes_images.py` la RETIRE, et `--verifie` échoue s'il en reste ; `scripts/queue-alt.js`, `tools/livre_html.py`, `scripts/build-outils-langues.js` et `scripts/build-galerie-animations.js` ne la reposent plus. Les alts des pages d'hexagrammes et de motifs portent encore une autre liste de mots (variantes de `scripts/synonymes.js`) : décision en attente.
