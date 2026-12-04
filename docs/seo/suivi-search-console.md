# Suivi Search Console — base de départ du 4 décembre 2026 (prompt 371 §5)

Données de l'auteur (Search Console, 3 mois). Les exports hebdomadaires sont à fournir par l'auteur ; ce tableau se complète à la main, une ligne par semaine et par groupe de pages. Les métadonnées aident les moteurs à comprendre le contenu ; elles ne garantissent ni un meilleur rang ni l'apparition de « gratuit » dans l'extrait.

## Base de départ (4 déc. 2026)
| Groupe de pages | Clics | Impressions | CTR | Position / note |
|---|---|---|---|---|
| Ensemble du site (3 mois) | 107 | 4 230 | 2,5 % | — |
| 213 pages d'hexagrammes | 27 | 2 378 | ≈ 1,1 % | — |
| 30 pages de travaux | 7 | 460 | ≈ 1,5 % | — |
| Thaïlande | 43 | — | — | position 5 |
| Espagne, Argentine, Colombie, Chili, Mexique | 8 | ≈ 1 300 | ≈ 0,6 % | — |

(CTR des groupes : calculé d'après les clics et impressions donnés, pas relevé dans la Search Console.)

## Changements mis en ligne (à dater au déploiement)
- Prompts 371 à 373 : « gratuit / free / gratis / ฟรี » dans les titres et descriptions des accueils, hexagrammes, tirage, livre, Chladni ; ligne d'accès libre en tête de chaque page ; `licences.html` et `licence-commerciale.html`. Date de déploiement : à compléter.

## Suivi hebdomadaire (à compléter)
| Semaine du | Groupe | Clics | Impressions | CTR | Position | Remarque |
|---|---|---|---|---|---|---|
| | Accueils | | | | | |
| | Hexagrammes FR | | | | | |
| | Hexagrammes ES | | | | | |
| | Hexagrammes EN | | | | | |
| | Hexagrammes TH | | | | | |
| | Tirage | | | | | |
| | Livre | | | | | |
| | Travaux | | | | | |

## Requêtes à suivre
« yi king tirage gratuit » · « tirage yi king gratuit pdf » · « hexagramme 21 » · « hexagrama 40 » · « hexagrama 19 » · « ฉักลักษณ์ คือ » · « le carré de 6 » · « la livrée d'hermès livre gratuit ».

## Contrôles techniques du 4 déc. 2026 (site en ligne)
- `/`, `/robots.txt`, `/sitemap.xml` : 200 pour les User-Agent GPTBot, ClaudeBot, PerplexityBot, Googlebot et bingbot.
- `/travaux/` : 200 (déployé). `/licences.html` : 404 (branche `visibilite-gratuit` non fusionnée).
- `livree.pages.dev` : non joignable depuis la session ; l'hébergement de ce domaine n'est pas dans ce dépôt (GitHub Pages sert `anibal-amiot.com`, voir `CNAME`). Redirection et liste des pages encore indexées sous l'ancien domaine : à faire chez l'hébergeur de ce domaine et dans la Search Console.

## À faire à la main (auteur)
1. Envoyer `https://anibal-amiot.com/sitemap.xml` dans la Search Console après le déploiement.
2. Ouvrir Bing Webmaster Tools et y importer le site (import depuis la Search Console).
3. Inspecter les URL clés : `/`, `/hexagrammes/`, `/es/hexagramas/`, `/en/hexagrams/`, `/tirage-livree-hermes.html`, `/th/`, `/fr/livre/`, `/licences.html`.
4. Redirection de `livree.pages.dev` vers `anibal-amiot.com` chez l'hébergeur de ce domaine.
