# Références [7]–[13] et [S1]–[S2] de l'article : formes à citer (prompt 359, partie C — proposition, rien n'est modifié)

Sources : l'API publique de Zenodo (relevé du 4 déc. 2026, rapport 357) et le manuscrit v0.18b du dossier de soumission 356. Règle générale : un DOI **de version** désigne un état précis (c'est lui qui contient les fichiers cités) ; un DOI **de concept** désigne « toutes les versions » et se résout vers la dernière, qui peut ne pas contenir ce qu'on cite (une version Zenodo n'hérite jamais des fichiers de la précédente). Quand le texte cite des fichiers précis, citer la version, et ajouter le concept en « all versions ».

| Réf. | Forme proposée | Raison |
|---|---|---|
| [7] La croix ansée (texte) | rév. 223, 5 nov. 2026 : 10.5281/zenodo.23978781 ; toutes versions : 10.5281/zenodo.23269974. Code et données : toutes versions 10.5281/zenodo.22866061 (« all versions ») | Le texte cité est la rév. 223 ; la dernière version du concept est 223.1 (1er déc., 24706412) : citer 223.1 seulement si l'article s'appuie sur ses changements. Le concept du code 22866061 mène à la v4.0.1 (23983584), qui est la version voulue |
| [8] Livre | toutes versions 10.5281/zenodo.22722485 (dernière : v3.0, 23184828) | Un seul état du livre en 111 pages ; le concept suffit |
| [8] Chapitre VIII | version 3.1 : 10.5281/zenodo.23189276 ; concept 10.5281/zenodo.23189275 | Une seule version ; celle de l'article est déjà le DOI de version |
| [9] Unified Patterns | **version 2.20, 6 nov. 2026 : 10.5281/zenodo.23991050** ; toutes versions 10.5281/zenodo.22862110 | Seule cette version contient `manuscrit/` FR et EN, `complement-C1-C6/` et `certificats/`. Le concept a pour dernière version la 4.0 (données de la note JMA), qui n'a aucun de ces dossiers. Titre : la fiche Zenodo porte « Data and verification scripts for “A Half-Shift Criterion…” » ; l'article cite « From Ansate Cross Colourings to Unified Patterns and Sound Forms » (titre du manuscrit du `README.md` de la 2.20) : l'écrire ainsi, avec « Zenodo record title » si besoin |
| [10] Jeu unifié | version 1.0 : 10.5281/zenodo.24508470 ; toutes versions 10.5281/zenodo.24508469 | Une seule version. Le titre de l'article (« The unified game: 96 plates, 512 grids, 256 tilings ») n'est pas celui de la fiche : « La Livrée d'Hermès — Jeu unifié de 96 plaques » |
| [11] 288 formes | version 1.3 : 10.5281/zenodo.24689476 ; toutes versions 10.5281/zenodo.24594284 | Déjà correct ; la 1.3 est la dernière et contient `lecture-binaire.js` et `corpus_256.mjs` (sous `repro/` et `scripts-article/`) |
| [12] Note JMA, scripts et données | **version 4.0 : 10.5281/zenodo.24594128** ; toutes versions 10.5281/zenodo.22862110 | Aujourd'hui 22862110 pointe vers la v4.0 ; le DOI de version fige ce que la note cite |
| [13] Lexique | https://anibal-amiot.com/lexique.html (ajouter la date de consultation) | Page du site ; pas de DOI |
| [S1] Chladni v2.16 | version 2.16 : 10.5281/zenodo.24631961 ; toutes versions 10.5281/zenodo.22965031 | Déjà correct ; contient `enum4.py`, `cover2.py`, `four_axes_all.json`, `perfect_flags.json` |
| [S2] Unified Patterns, suppléments C1–C6 et certificats | **version 2.20 : 10.5281/zenodo.23991050** (et non le concept seul) | Cité pour `complement-C1-C6/` et `certificats/`, présents dans la seule 2.20 |
| Disponibilité des données | scripts, version 1.0 : 10.5281/zenodo.24789029 ; toutes versions 10.5281/zenodo.24789028 | La v1.0 est publiée et inchangée (SHA-256 de l'archive relu le 4 déc.). Si la v1.1 est publiée, citer le concept 24789028 ou le DOI de la v1.1 |

## 24594128 contre 22862110 : lequel citer dans la lettre à l'éditeur
- **22862110 est le concept (toutes versions)** de l'enregistrement. Il regroupe six versions : V1.0 (20 sept., données de la note), V.3.1 et V.3.2 (7 oct.), un état sans numéro (25 sept.), la **2.20 du 6 nov.** (l'article compagnon Unified Patterns, 182 Mo : manuscrit, suppléments, certificats, audit) et la **4.0 du 27 nov.**
- **24594128 est la version 4.0** (27 nov., `half-shift-cube-v4.zip`, 204 Ko, AGPL-3.0, README et CHANGES) : « les données et les scripts derrière chaque nombre de la note » soumise à JMA, avec ses figures et ses journaux. Son README dit qu'elle est complète à elle seule et que l'article compagnon n'en fait pas partie.
- **Pour la lettre à l'éditeur** : si l'on parle des données et scripts de la note, citer **24594128** (la version 4.0), en ajoutant « toutes versions : 22862110 » ; si l'on parle de l'article compagnon Unified Patterns 2.20, citer **23991050**. Citer le seul concept 22862110 pour l'un ou l'autre est ambigu : il se résout vers la 4.0, qui ne contient pas le compagnon.

## À corriger si l'auteur suit ces propositions
[9] et [S2] : DOI 23991050 à la place du concept ; [12] : DOI 24594128 ; [7] : DOI de version de la rév. 223 ; [10] : titre de la fiche. Rien d'autre à changer.
