# La Livrée d'Hermès — site d'Anibal Amiot

**Site :** https://anibal-amiot.com/ — **Chiffres, scripts et sorties :** https://anibal-amiot.com/chiffres-et-sources.html — **Lecteurs automatiques :** https://anibal-amiot.com/pour-les-agents.html

Site de **La Livrée d'Hermès**, le travail d'Anibal Edelberto Amiot autour du
Yi King, des motifs textiles génératifs et de la stéganographie géométrique.
Site statique servi tel quel — pas d'étape de compilation, pas de framework :
chaque page est un fichier HTML autonome que l'on peut ouvrir depuis le disque.

Les pages lourdes (galerie des 768 motifs, encodeur, impression) embarquent leur
JavaScript en ligne. Ce qui est partagé entre plusieurs pages vit dans
`assets/*.js` et se charge par une balise `<script src>`.

## Ce que contient le dépôt

```
/
├── index.html                       tirage Yi King (page d'accueil)
├── tirage-livree-hermes.html        tirage et numérotation binaire
├── creation-motifs-yi-king.html     création de motifs
├── 360-calques.html                  impression 360
├── galerie-768-patterns-unifies.html galerie des 768 motifs unifiés
├── unified-patterns.html            présentation des motifs unifiés
├── fonds-ecran.html                 fonds d'écran
├── articles.html + articles/        neuf articles de fond
├── hexagrammes/                     index + 64 pages, une par hexagramme (générées)
├── lexique.html, a-propos.html, profil.html, contact.html
├── soutenir.html, soutien-succes.html   soutien à prix libre (un don) et retour de paiement
├── pro.html, pro-contenu.html        redirections conservées (l'ancien palier Pro n'existe plus)
├── encodeur.html                    SecuBox : stéganographie et chiffrement
├── book-viewer/                     liseuse du livre + PDF, une édition par langue (scripts/livres.js)
├── fr/livre/, en/book/, … pt/book/ pages du livre, une par langue (scripts/langues.js ; docs/ajouter-une-langue.md)
├── assets/                          images, motifs, polices (assets/fonts/), JS partagé
├── data/                            référents géométriques 256 et 360
├── scripts/                         génération hors ligne (Node)
├── worker/                          backend Cloudflare Worker (Stripe)
├── stegano/, secubox/, disk/        implémentations Python de SecuBox
└── sitemap.xml, robots.txt, .htaccess
```

`motifs (4).html` et `pages.html` ne sont que des redirections conservées pour
les anciens liens.

## JavaScript partagé (`assets/`)

| Fichier | Rôle |
|---|---|
| `calque-engine.js` | moteur de composition des motifs : reconstruit la grille de calques pour chaque nature de trait (Yang, Yang mutant, Yin, Yin mutant) |
| `articles-data.js` | source unique des métadonnées d'articles, lue par `articles.html` et par chaque page d'article |
| `soutien-gate.js` | soutien à prix libre : fenêtre de paiement, et bandeau de licence après le premier téléchargement de la session — ne verrouille rien |
| `share-widget.js` | bloc « Partager cette page » |

Tout est en libre téléchargement sous licence CC BY-NC 4.0 (décision du
2026-10-01) : le traité, les motifs (SVG, PDF, Pinterest) et les exports des
outils. Le soutien à prix libre est un don, il ne débloque rien ; l'usage
commercial passe par une licence commerciale demandée par courriel.

Les polices (Barlow Semi Condensed, et IBM Plex pour `carter-demo.html`) sont
hébergées dans `assets/fonts/`, sans appel à Google Fonts.

## Modifier le contenu

Le texte est **dans les pages HTML**. Pour changer un paragraphe, éditer le
fichier de la page concernée.

Deux exceptions, où il ne faut pas toucher au HTML :

- **Métadonnées d'articles** (titre, catégorie, date, ordre) →
  `assets/articles-data.js`. La grille de `articles.html` et la navigation
  précédent/suivant de chaque article en découlent.
- **Pages d'hexagrammes** → elles sont générées, voir ci-dessous. Une
  modification faite à la main dans `hexagrammes/` sera écrasée à la
  prochaine génération.

## Génération hors ligne (`scripts/`)

Ces scripts ne tournent **pas** dans le navigateur : ils produisent des fichiers
que l'on commite ensuite. `cd scripts && npm install` avant la première
utilisation (dépendances : `@napi-rs/canvas`, `pdfkit`, `archiver`).

| Script | Produit |
|---|---|
| `extract-hexagram-data.js` | extrait les tables d'hexagrammes depuis `index.html` |
| `generate-hexagram-assets.js` | un PNG de carré/pavage par hexagramme → `assets/hexagrammes/` |
| `generate-hexagram-pages.js` | les 64 pages `hexagrammes/<n>-<pinyin>-<nom>.html` |
| `generate-hexagram-pages-traduites.js` | leurs jumelles `en/hexagrams/`, `es/hexagramas/`, `th/hexagrams/` (textes ES/TH : `data/hexagrammes_traduits.json`) |
| `export-galerie-batch.js` | SVG + JPEG Pinterest + métadonnées + archive ZIP |
| `export-galerie-hires.js` | PNG 4096×4096 (Pinterest, Adobe Stock) |
| `export-galerie-pinterest.js` | PNG au format Pinterest, pour publication programmée |
| `export-galerie-vector.js` | 1024 SVG par combinaison (cellules/pavages × tricolore/monochrome) |
| `generate-sitemap.js` | `sitemap.xml` |
| `build-header.js` | recopie l'en-tête partagé de `includes/` et les alternates de `langues.js` |

La chaîne des hexagrammes s'exécute dans l'ordre du tableau : les données
d'abord, puis les images, puis les pages qui les référencent.

## En-tête partagé

L'en-tête — logo, emplacement du traducteur — et les icônes du site ne sont
recopiés dans aucune page : ils viennent des fragments de
[`includes/`](includes/README.md), posés entre marqueurs par
`scripts/build-header.js`. Le générateur des pages d'hexagrammes lit les mêmes
fragments.

- **Manuel** : `node scripts/build-header.js` depuis la racine.
- **Vérification** : `node scripts/build-header.js --verifie` n'écrit rien et
  liste les pages qui ont divergé. C'est ce que lance la CI
  (`.github/workflows/check-header-sync.yml`).

`tools/check_pages_console.mjs` vérifie en plus, sur chaque page chargée, que
l'en-tête est présent et complet : logo effectivement chargé et dimensionné,
emplacement du traducteur, `<h1>`.

## Page 404

`404.html` est servie par GitHub Pages pour toute adresse inconnue, **à
n'importe quelle profondeur**. Sur `/articles/inexistant`, le navigateur
résout les chemins relatifs contre `/articles/` — un chemin `assets/…` y
pointerait vers `/articles/assets/…` et ne chargerait pas.

Tous ses chemins sont donc **absolus depuis la racine**, et
`scripts/build-header.js` lui donne le préfixe `/` au lieu du préfixe relatif
calculé pour les autres pages. C'est la seule exception du script, et elle est
commentée sur place.

`tools/check_pages_console.mjs` la vérifie **à une adresse imbriquée**
(`articles/adresse-qui-n-existe-pas`) et non à `/404.html` : à la racine, la
page fonctionne avec n'importe quel préfixe, et le contrôle validerait le seul
cas où elle ne peut pas échouer. Il vérifie que `style.css` est appliqué (un
token résolu le prouve), que le logo a chargé, et qu'aucune icône n'est en
chemin relatif.

## Groupes de traduction

Un **groupe** réunit des pages qui se traduisent mutuellement : une entrée par
langue, jamais deux. C'est la règle du un-pour-un d'un bloc `hreflang` écrite
dans la forme des données — une page française ne peut pas avoir deux
équivalents anglais, parce qu'un groupe ne peut pas porter deux fois `en`.

Les groupes (le livre, les accueils, les lexiques…) sont tirés des pages que
chaque langue déclare dans `scripts/langues.js` ; ajouter une langue :
`docs/ajouter-une-langue.md`. Les pages hors groupe n'existent qu'en français et ne
portent aucun `hreflang` — déclarer un équivalent qui n'existe pas est une
affirmation fausse. Ce n'est pas une consigne mais une propriété du
générateur : `build-header.js` retire tout `hreflang` de chaque page du
périmètre avant d'en reposer sur les seules pages déclarées.

La liste vit dans [`scripts/langues.js`](scripts/langues.js), lue par deux
consommateurs qui n'en gardent aucune copie :

| Consommateur | Produit |
|---|---|
| `scripts/generate-sitemap.js` | les `<xhtml:link rel="alternate">` du sitemap |
| `scripts/build-header.js` | les `<link rel="alternate">` du `<head>` |

Les deux doivent dire la même chose : un sitemap et un `<head>` qui se
contredisent sur les alternates, c'est une erreur que Google signale. Une seule
liste rend la contradiction impossible.

### La langue par défaut

`x-default` désigne la version servie au visiteur dont la langue n'est aucune
des nôtres. C'est **l'anglais**, déclaré une fois dans `LANGUE_PAR_DEFAUT` et
nulle part ailleurs, et le même pour tous les groupes — sinon un visiteur
étranger atterrirait en anglais sur une page et en français sur une autre.

Il n'est **pas** déduit de l'ordre des listes. La version précédente prenait la
première entrée : le couplage se vérifiait bien, mais quelqu'un qui réordonne
un groupe pour une raison sans rapport aurait changé la langue par défaut du
site sans le vouloir.

### Quatre garde-fous

| Ce qui est vérifié | Où | Quand |
|---|---|---|
| aucune langue deux fois dans un groupe | `langues.js` | au chargement |
| chaque groupe a une entrée pour la langue par défaut | `langues.js` | au chargement |
| aucune page dans deux groupes | `langues.js` | au chargement |
| chaque fichier déclaré existe | `build-header.js --verifie` | CI |
| aucune adresse deux fois dans le sitemap | `generate-sitemap.js` | à la génération |

Les trois premiers empêchent le module de se charger plutôt que de laisser
passer un groupe malformé. Le quatrième est ce qui permet d'ajouter les
traductions **une par une** : déclarer une page avant de l'avoir écrite fait
échouer la CI, pas la production.

## Date de modification des pages d'hexagrammes

`dateModified` ne suit pas le jour de régénération mais le **texte éditorial**.
Chaque page porte en tête de `<head>` l'empreinte SHA-256 des champs qui font
son contenu — jugement, image, commentaires des six traits, trigrammes, nom,
pinyin, hanzi, lien d'article, source citée. Si l'empreinte recalculée est
identique, la date est conservée.

L'en-tête, les icônes, le CSS et la mise en page n'entrent pas dans
l'empreinte : un changement de gabarit ne déplace aucune date. Seule une
modification du texte en déplace une, et seulement celle de la page concernée —
sauf pour une donnée partagée comme la source citée, qui les déplace toutes,
ce qui est le comportement voulu.

Le fichier de sortie sert de registre : aucun état à committer à côté, rien à
resynchroniser. Une page sans empreinte est adoptée — sa date en place est
conservée et l'empreinte enregistrée.

Ajouter un champ à l'empreinte, c'est décider qu'en changer la valeur redate la
page ; la liste est en commentaire dans `scripts/generate-hexagram-pages.js`.

`<lastmod>` du sitemap reste calculé depuis la date du dernier commit Git : les
deux champs ne disent pas la même chose. `<lastmod>` parle de la fraîcheur du
**fichier** pour le crawl, `dateModified` d'une affirmation sur le **contenu**,
reprise telle quelle par les moteurs et les assistants.

## Sitemap

`sitemap.xml` n'est pas maintenu à la main. `scripts/generate-sitemap.js` liste
automatiquement `articles/` et `hexagrammes/`, y ajoute les pages fixes
déclarées dans `STATIC_PAGES` en tête du script, et calcule chaque `<lastmod>`
depuis la date du dernier commit Git du fichier.

- **Automatique** : `.github/workflows/update-sitemap.yml` relance le script à
  chaque push sur `main` et recommite `sitemap.xml` s'il a changé.
- **Manuel** : `node scripts/generate-sitemap.js` depuis la racine.
- Une page qui n'est ni un article ni un hexagramme doit être ajoutée à
  `STATIC_PAGES` pour apparaître.

`sitemap-pdf.xml` a été retiré (2026-12) avec le téléchargement des PDF du livre.

## Backend (`worker/`)

Cloudflare Worker qui gère les paiements Stripe du soutien à prix libre. Ses
routes de jeton (`/claim-token`, `/verify-access`) ne servent plus à débloquer
quoi que ce soit ; seule la page de retour de paiement s'en sert encore pour
confirmer le paiement. Le site statique n'est pas modifié par ce Worker : il est
seulement appelé en `fetch()` depuis le navigateur, à
`livreedhermes-soutien.anibalamiot.workers.dev`.

Voir `worker/README.md` pour la mise en place (Stripe, KV, `wrangler deploy`).

## SecuBox — stéganographie et chiffrement

Deux implémentations parallèles, l'une en Python et l'autre en JavaScript, de
constructions géométriques originales (référents 256 et 360 dans `data/`) :

| Emplacement | Contenu |
|---|---|
| `stegano/stegano_lib.py` | dissimulation géométrique, grilles Carter 256 / 360 / Mix |
| `stegano/carter.py` | grille Carter autonome (256 / 360 / Mix / Random / 18 / Hybrid) |
| `secubox/secu_box.py` | identités X25519, échange de clés authentifié, déni plausible |
| `secubox/vault_lib.py` | vault de fichiers chiffré (Argon2id + ChaCha20-Poly1305 à nonce étendu par HKDF) |
| `secubox/secu_box_cli.py` | CLI `secu-box` |
| `disk/disk_lib.py` | chiffrement de fichiers (diversification géométrique + ChaCha20-Poly1305) |
| `encodeur.html`, `carter-demo.html` | portage navigateur — stéganographie Carter via `js/carter-core.js` (voir ci-dessous) ; vault, échange de clés et chiffrement de fichiers via Web Crypto (AES-256-GCM, X25519, PBKDF2) |

Dépendances Python : `cryptography`, `argon2-cffi`.

### JavaScript core (`js/carter-core.js`)

Port JS pur (sans dépendance) de la stéganographie Carter (`stegano/carter.py`,
`stegano/carter_random.py`) : ChaCha20, HChaCha20, Poly1305, XChaCha20-Poly1305
et HKDF-SHA256 (via `crypto.subtle` quand disponible), jusqu'aux fonctions
`encode_carter`/`decode_carter` (Carter-256) et
`encode_carter_random`/`decode_carter_random` (Carter-Random, mode individuel
— le mode méta concentrique n'est pas encore porté). `encodeur.html` et
`carter-demo.html` s'appuient dessus pour ces deux variantes ; les six autres
variantes du système (Deniable, Carter-360, Carter-Mix, Carter-18,
Carter-Hybrid, Classic) restent Python uniquement pour l'instant.

**L'interopérabilité avec Python est vérifiée par `vectors/carter_v3.json`** :
chaque étape intermédiaire de la dérivation (clés, grammaire, positions,
masques, symboles) et la grille entière sont comparées octet pour octet aux
valeurs produites par le code Python.

Lancer les tests : `node --test js/test/*.test.mjs` (Node 22+, sans
framework — 27 tests couvrant les vecteurs Carter-256 et Carter-Random, les
primitives XChaCha20-Poly1305/HKDF contre leurs vecteurs de référence, et un
test négatif par altération).

`stegano/legacy/grid_90.py` (grille 90×90 à trois niveaux) est sorti du
chemin de production le 2026-09-12 : son rôle d'origine — banc d'essai pour
l'implantation des deux référents et bruit structurel dans le code — est
désormais couvert par les blocs pure/structured de Carter, vérifiés par des
preuves formelles. Conservé à titre de référence historique, avec ses
propres tests (`stegano/legacy/test_grid_90.py`), sur l'ancien schéma de
référent.

**Les deux implémentations ne sont pas entièrement interchangeables.** La
stéganographie Carter (`js/carter-core.js`, voir ci-dessus) utilise le même
XChaCha20-Poly1305 que le Python et est vérifiée contre ses vecteurs — pas de
substitution sur ce composant. Le Vault et le chiffrement de fichiers du
navigateur restent sur PBKDF2/AES-256-GCM (Argon2id et la construction
ChaCha20-Poly1305 à nonce étendu par HKDF utilisée côté Python n'ont pas
d'équivalent Web Crypto natif) ; pour un usage sensible sur ces deux
composants, préférer la CLI Python. L'échange de clés (X25519, triple DH)
est en revanche identique des deux côtés — une session dérivée dans le
navigateur et une session dérivée par `secu-box exchange` aboutissent à la
même clé. L'onglet « À propos » de `encodeur.html` détaille chaque écart
restant.

La couche cryptographique repose sur des primitives standard ; la couche
géométrique est **en cours d'évaluation formelle** et n'est pas revendiquée
comme un chiffrement autonome. Un audit cryptologique a été mené le 2026-09-10
(voir l'historique Git). Mesures de performance sur matériel arm64 réel
(MOCHAbin) : voir [`BENCHMARKS_ARM64.md`](BENCHMARKS_ARM64.md).

## Déploiement

Site statique servi depuis la racine du dépôt, sur `anibal-amiot.com`.

`.htaccess` prend en charge la redirection HTTPS et les redirections des
anciennes URL — il n'est lu que par Apache, et resterait sans effet sur un
hébergement qui l'ignore (GitHub Pages, par exemple). Le dépôt ne contient pas
de fichier `CNAME`.

## Licences

Code : AGPL v3 (`LICENSE`) ; licence commerciale sur demande
(`LICENSE-COMMERCIAL`), pour qui ne veut pas des obligations de l'AGPL. Voir `NOTICE` pour les
attributions et le brevet FR2865054.

**Exception — sources du livre.** Les planches et fichiers sources de
*La Livrée d'Hermès* dans `data/referent_256_src/` et
`data/referent_360_src/` ne relèvent pas de l'AGPL v3 : ils sont diffusés
par l'auteur sous licence **Creative Commons Attribution - Pas d'Utilisation
Commerciale 4.0 International (CC BY-NC 4.0)**. Le code qui les lit
(`tools/`) et les référents JSON qu'il en dérive
(`data/referent_256_v3.json`, `data/referent_360_v3.json`, les référents
pseudo-aléatoires et leurs empreintes) restent sous AGPL v3. Détails :
[`data/referent_256_src/LICENSE.md`](data/referent_256_src/LICENSE.md),
[`data/referent_360_src/LICENSE.md`](data/referent_360_src/LICENSE.md).
