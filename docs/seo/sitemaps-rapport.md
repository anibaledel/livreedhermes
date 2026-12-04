# Sitemaps : index, recouvrements, PDF (prompt 376, 5.2) — 4 déc. 2026

## Fichiers et recouvrements (relevés dans l'arbre)
| Fichier | URL | Recouvrement avec `sitemap.xml` |
|---|---|---|
| `sitemap.xml` | 1 303 | — |
| `sitemap-pdf.xml` | 6 PDF (es, th, zh, ru, pt, hi) | 0 |
| `sitemap-pages-utiles.xml` | 29 | 28 ; la seule absente est `recherche.html` |
| `sitemap-index.xml` (nouveau) | 3 fichiers référencés, avec `lastmod` (`scripts/build-sitemap-index.js`) | — |

- **`recherche.html`** est absente de `sitemap.xml` à raison : la page porte `noindex, follow` (page de résultats de la recherche interne). Je ne l'y ai donc pas mise. À vous de dire si vous voulez la rendre indexable.
- **`sitemap-pages-utiles.xml`** (doublon à 97 %) : créé le 1ᵉʳ déc. 2026 par le commit « Plan de site : fiches de formes retirées, plan des 29 pages utiles ajouté… (prompt 331, application) » — un plan des 29 pages utiles, pas un sitemap de remplacement. **Je ne le retire pas** ; je propose de le retirer de `robots.txt` et de l'index quand vous le déciderez, et de garder le fichier comme plan lisible.
- **`robots.txt`** : j'ai ajouté `Sitemap: https://anibal-amiot.com/sitemap-index.xml` en tête des lignes `Sitemap:`, sans retirer les trois autres (votre accord est nécessaire pour les retirer). Le reste du fichier est inchangé (liste explicite des robots d'IA).

## PDF du livre (11 langues)
- **Présents dans le dépôt** (`book-viewer/`) : fr, en, es, th, zh, ru, pt, hi (8). Les PDF fr et en sont aussi servis par `livre-medias` (autre hôte, 200 en ligne) : `sitemap-pdf.xml` ne liste que ceux qui sont des éditions parues « sur ce site » et sans hôte externe (6).
- **Absents** : de, it, ja (éditions en préparation : `pret: false` dans `scripts/livres.js`). Rien à ajouter tant qu'ils n'existent pas.
- **Concurrence PDF / page HTML canonique** : l'hébergeur est GitHub Pages, qui n'accepte ni `X-Robots-Tag` ni en-tête `Link: rel=canonical` personnalisé. Ce qui est possible : (1) garder les PDF dans `sitemap-pdf.xml` seul, avec leurs `xhtml:link` vers la page HTML (déjà fait) ; (2) lier chaque PDF depuis sa page HTML canonique avec le texte « PDF » (déjà le cas) ; (3) passer par un hébergeur ou une couche qui pose `X-Robots-Tag: noindex` sur les PDF si vous voulez qu'ils ne se classent jamais — c'est une décision d'hébergement, hors de ce dépôt.

## À faire de votre côté
Envoyer `sitemap-index.xml` dans la Search Console et dans Bing Webmaster Tools, après le déploiement.
