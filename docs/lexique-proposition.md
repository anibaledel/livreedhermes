# Lexique proposé depuis le dépôt (prompt 335) — rien n'est publié

Produit par `tools/lexique_depuis_depot.py --ecrire` ; chaque citation est retrouvée mot pour mot dans sa source par `--verifie`. Auteur de chaque ligne : Anibal Amiot. Date : celle du dernier commit du fichier source. Aucune définition n'est écrite par moi : ce sont des citations.

## Rapport

- Termes inventoriés (data/lexique-termes.json) : **61**.
- Termes avec une entrée sourcée ci-dessous : **35** — 19 définis par l'auteur, 4 définis dans le code ou les données, 6 sans définition formelle, 6 avec deux définitions ou plus (contradiction ou emplois différents).
- Termes inventoriés sans entrée (à définir avec l'auteur) : **11**.

## Tableau

| Terme | Statut | Définition citée | Source | Date | Auteur |
|:---|:---|:---|:---|:---|:---|
| niveau | défini par l'auteur | « un carré de 12 × 12 cases est partagé en six niveaux de 24 cases » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Chaque niveau de l’image est associé à un trait de l’hexagramme. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88` | 2026-10-04 | Anibal Amiot |
|  |  | « Le poids du niveau i est 2^(i−1). » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
| image (« 60 images du Yi King ») | défini par l'auteur | « chaque niveau reçoit l'une des 60 images (15 familles d'axes × 4 bases) » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « L’ensemble des images à trois teintes se compose comme les hexagrammes de six niveaux. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88` | 2026-10-04 | Anibal Amiot |
|  |  | « on choisit deux des 60 images du Yi King » | `creation-motifs-yi-king.html` | 2026-12-01 | Anibal Amiot |
| calque | deux définitions | « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « le mélange de ces 12 niveaux ou calques engendre un échequier d’images » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88` | 2026-10-04 | Anibal Amiot |
|  |  | « Les 360 calques — 15 familles d'axes × 4 bases × 6 niveaux — forment 15 jeux de 24. » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
| couche | deux définitions | « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Une famille combine des bases ; chaque couche fournit six niveaux. » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
|  |  | « chaque famille porte une couche par base (les « teintes » du référent) » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
| famille | deux définitions | « 15 familles d'axes × 4 bases » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Lancez le dé à quatre faces : il choisit la famille. » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
|  |  | « les seize familles d'axes » | `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md` | 2026-10-01 | Anibal Amiot |
|  |  | « Une FAMILLE est l'ensemble des grilles d'un cube que les 64 mots joignent entre elles (64 grilles). » | `tools/codage_six_traits_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| bases YANG, YANG-MUT, YIN, YIN-MUT | défini par l'auteur | « Les bases : YANG (X), YANG-MUT (losange), YIN (grille), YIN-MUT (carré à croix). » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
|  |  | « D = YANG, D* = YANG-MUT, P = YIN, P* = YIN-MUT » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
|  |  | « Comparée à sa forme fixe, la forme mut conserve la couleur des cases diagonales ou osature. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 90` | 2026-10-04 | Anibal Amiot |
| mut (mutant) | deux définitions | « MUT = décalée d'une demi-période (6 cases sur 12) » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
|  |  | « Le système distingue chaque famille d'axes de sa mutante : une même figure décalée d'un quart de période, soit trois unités sur douze. » | `articles/axes-lignes-nodales.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Comparée à sa forme fixe, la forme mut conserve la couleur des cases diagonales ou osature. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 90` | 2026-10-04 | Anibal Amiot |
| monochrome | défini par l'auteur | « Monochrome — une teinte » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Une teinte, lue en clair et en foncé — un nivellement de luminance, pas trois couleurs dont deux grisées. » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « en niveaux de gris (Monochrome Black) » | `telechargements.html` | 2026-12-01 | Anibal Amiot |
| bicolore | sans définition formelle | « Le système de motifs bicolores repose sur des axes : des droites tracées sur une grille de douze cases de côté, dont la position est donnée par un écart au centre. » | `articles/axes-lignes-nodales.html` | 2026-12-01 | Anibal Amiot |
|  |  | « bicolore (136 grilles à deux miroirs que lecture-binaire.js sait lire, règle du 3 octobre ; aucun repli) » | `data/musique-chladni-12.json` | 2026-11-07 | Anibal Amiot |
| tricolore | défini dans le code ou les données | « Tricolore — trois couleurs indépendantes » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Les trois classes de couleur du motif, réglées indépendamment — changer l'une ne déplace pas les deux autres. » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « 256 grilles tricolores (V, M, O) du couple yang / yang_mut » | `data/corpus-256.json` | 2026-11-20 | Anibal Amiot |
| quadricolore | sans définition formelle | « Les 64 assemblages occupent un damier 8 × 8 ; c'est la galerie Magic quadricolore, et ce sont les pages 053 à 058. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Les 64 motifs de Magic quadricolore rangés comme l'échiquier de la planche 047 » | `data/quadricolore-planche047.json` | 2026-10-08 | Anibal Amiot |
| unifié / pattern unifié | deux définitions | « Un motif de 12 × 12 est dit unifié si le translater d'une demi-période — six cases dans les deux directions — revient à échanger ses deux images génératrices. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « le motif qui apparaît au centre et celui qui apparaît aux quatre coins, une fois le carré pavé, sont rigoureusement le même dessin — à un simple échange de teinte près. C'est cette propriété qu'on appelle ici pattern unifié » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Un seul critère décide : le critère du demi-décalage. » | `unified-patterns.html` | 2026-12-01 | Anibal Amiot |
|  |  | « « Les coins font écho au centre » en est l'intuition, pas la définition. » | `unified-patterns.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Un assemblage est un unified pattern quand il garde sa forme en se décalant d'une demi-période en ligne et en colonne, à une transposition de teinte près. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
| demi-décalage / demi-période | défini par l'auteur | « Un motif de 12 × 12 est dit unifié si le translater d'une demi-période — six cases dans les deux directions — revient à échanger ses deux images génératrices. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Ce pour quoi je n'ai pas de terme attesté , et qui demande l'avis d'un sanskritiste plutôt qu'une trouvaille de ma part » | `articles/le-fil-et-le-carre.html` | 2026-12-01 | Anibal Amiot |
| loi du tiers / harmonisation par tiers | sans définition formelle | « Sur les 256 du corpus, le partage est par tiers exact » | `docs/sources/2026-10-08/livraison-14.10/LIVRAISON.md` | 2026-10-08 | Anibal Amiot |
| quatre miroirs | défini par l'auteur | « Les grilles unifiées invariantes par les quatre miroirs du carré forment 288 formes quand les axes passent entre les cases et 3 200 quand ils passent par les centres » | `unified-patterns.html` | 2026-12-01 | Anibal Amiot |
| grammaire à six niveaux | défini dans le code ou les données | « Un cube (même teinte fixe, même socle : tools/orbites_produits_quatre_axes.py) PORTE la grammaire s'il existe une carte de six niveaux » | `tools/grammaire_six_niveaux_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| code à six traits | défini dans le code ou les données | « Un mot de six traits dit quels blocs sont basculés ; basculer les six = le demi-décalage (6, 6). » | `tools/codage_six_traits_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| cubes affines | sans définition formelle | « (cubes affines, lecture binaire, code à six traits, grammaire à six niveaux) » | `tools/zenodo_formes_quatre_axes_v13.py` | 2026-11-30 | Anibal Amiot |
|  |  | « Le cube : un couple {A, B = π∘A} et une CARTE de six niveaux (six ensembles de 24 cases, unions d'orbites des quatre axes, invariants par σ) donnent 64 grilles Φ(n, A, B) » | `tools/fermeture_quatre_axes_cube.py` | 2026-11-28 | Anibal Amiot |
| parité | défini dans le code ou les données | « La parité d'une figure est définie à une région de référence près. » | `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md` | 2026-10-01 | Anibal Amiot |
|  |  | « Le pied de la colonne est la parité de C , celui de la ligne la parité de R » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
| bloc de 3 × 3 | défini par l'auteur | « L'unité du pavage n'est d'ailleurs pas le carré d'ordre 6 mais le bloc de 3 × 3 — les quatre sous-ensembles de la page 034. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
|  |  | « DISPOSITION DES QUATRE SOUS-ENSEMBLES D’UN ORDRE 6 » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 48` | 2026-10-04 | Anibal Amiot |
| « × 25 » | sans définition formelle | « Ci-dessous les sous-ensemble sont remplacés par une couleur, remarquez l’équilibre particulier à cet assemblage. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 48` | 2026-10-04 | Anibal Amiot |
| croix ansée | défini par l'auteur | « Une figure de traits à symétrie centrale sur la grille 6 × 6, qui relie deux à deux les cases complémentaires d'un carré magique d'ordre 6. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Le dispositif géométrique central du livre : une construction à symétrie centrale, en forme de croix à anses, qui permet d'engendrer un carré magique d'ordre 6 de façon systématique. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « Cette forme à symétrie centrale se définit par les critères suivants. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 56` | 2026-10-04 | Anibal Amiot |
| EGO / ALTER | sans définition formelle | « 128 par chiralité EGO/ALTER » | `encodeur.html` | 2026-12-01 | Anibal Amiot |
|  |  | « PRINCIPE D'ENCODAGE EGO » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 58` | 2026-10-04 | Anibal Amiot |
| jeu unifié | défini par l'auteur | « Un sous-ensemble des 360 calques qui ne produit que des motifs unifiés : 96 plaques, 512 grilles, 256 pavages. » | `360-calques.html` | 2026-12-01 | Anibal Amiot |
| référent 256 / 360 | défini par l'auteur | « Le Référent 256 vient de la croix ansée d'ordre 6 : les deux cent cinquante-six carrés magiques que la construction du livre engendre, cent vingt-huit de chaque chiralité. » | `articles/encodeur-cacher-n-est-pas-proteger.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Le Référent 360 vient du métier Jacquard à trois cent soixante calques : six niveaux de vingt-quatre cases, et soixante calques disponibles à chaque niveau. » | `articles/encodeur-cacher-n-est-pas-proteger.html` | 2026-12-03 | Anibal Amiot |
|  |  | « PARAMÈTRE d'exécution, lu par le code, jamais une valeur supposée à » | `docs/REFERENT_FORMAT_V3.md` | 2026-09-21 | Anibal Amiot |
| carré solaire | défini par l'auteur | « Un carré solaire est un carré magique d'ordre 6 construit directement à partir d'un coloriage de ses 36 cases en quatre couleurs, sans carré auxiliaire. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| carré magique | défini par l'auteur | « Une grille de nombres où chaque ligne, chaque colonne et chaque diagonale additionnée donne toujours le même total. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| arithmogéométrie | deux définitions | « L'arithmogéométrie est un mélange d'arithmétique et de géométrie, où l'une valide l'autre. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
|  |  | « L'arithmogéométrie est l'étude des nombres par leur disposition dans l'espace : un nombre est un arrangement de points, une somme est une figure. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| tirage | défini par l'auteur | « Un tirage consiste à piocher un calque pour chacune des six positions d'un motif, exactement comme on tire un hexagramme au Yi-King. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Yi-King / hexagramme | défini par l'auteur | « Le Livre des Mutations chinois, fondé sur 64 figures à six traits (les hexagrammes), chacune combinant lignes pleines (Yang) et brisées (Yin). » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Tissage Jacquard | défini par l'auteur | « L'aboutissement technique du livre : un métier à tisser capable de reproduire mécaniquement, fil à fil, les motifs engendrés par les carrés magiques. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Carter | défini par l'auteur | « Carter est un encodage stéganographique qui écrit un message chiffré dans une grille de symboles, aux positions désignées par un référent public — les carrés solaires ou les 360 calques. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Livrée | défini par l'auteur | « Au sens ancien du terme : l'habit distinctif porté en signe d'appartenance » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Verticalité | défini par l'auteur | « La notion philosophique qui traverse tout l'ouvrage : une élévation par paliers, où chaque forme géométrique se déploie à partir de la précédente. » | `lexique.html` | 2026-12-01 | Anibal Amiot |
| Maïeutique | défini par l'auteur | « La méthode socratique par laquelle le livre transmet son savoir » | `lexique.html` | 2026-12-01 | Anibal Amiot |

## Contradictions et définitions multiples (je ne tranche pas)

### calque

- « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise. » — `lexique.html`
- « le mélange de ces 12 niveaux ou calques engendre un échequier d’images » — `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88`
- « Les 360 calques — 15 familles d'axes × 4 bases × 6 niveaux — forment 15 jeux de 24. » — `360-calques.html`

CONTRADICTION À MONTRER : le lexique fait correspondre un calque à une LIGNE d'hexagramme dans un état (Yin/Yang, fixe/mutant) ; le livre appelle « niveaux ou calques » les 12 niveaux (6 yang + 6 yin) d'une image ; la page des calques le compte comme famille × base × niveau (360 = 60 images × 6 niveaux). Je ne tranche pas.

### couche

- « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise. » — `lexique.html`
- « Une famille combine des bases ; chaque couche fournit six niveaux. » — `360-calques.html`
- « chaque famille porte une couche par base (les « teintes » du référent) » — `tools/check_note_v6.py`

Le mot est toujours employé : synonyme de calque dans le lexique, synonyme de base dans la page des calques et dans check_note_v6.py. Le prompt le croyait abandonné dans ce sens.

### famille

- « 15 familles d'axes × 4 bases » — `lexique.html`
- « Lancez le dé à quatre faces : il choisit la famille. » — `360-calques.html`
- « les seize familles d'axes » — `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md`
- « Une FAMILLE est l'ensemble des grilles d'un cube que les 64 mots joignent entre elles (64 grilles). » — `tools/codage_six_traits_quatre_axes.py`

Au moins quatre sens et deux comptes : (1) famille d'axes — quinze dans le lexique, SEIZE dans l'archive des axes (README v1.1 : à vérifier laquelle fait foi) ; (2) l'une des 4 familles du jeu unifié ({YANG}, {YANG-MUT}, {YIN, YANG}, {YIN, YANG-MUT}) ; (3) l'ensemble des 64 grilles que joignent les 64 mots d'un cube (109 familles de 64 grilles, soit 109 familles de 32 formes). À séparer dans le lexique.

### mut (mutant)

- « MUT = décalée d'une demi-période (6 cases sur 12) » — `tools/check_note_v6.py`
- « Le système distingue chaque famille d'axes de sa mutante : une même figure décalée d'un quart de période, soit trois unités sur douze. » — `articles/axes-lignes-nodales.html`
- « Comparée à sa forme fixe, la forme mut conserve la couleur des cases diagonales ou osature. » — `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 90`

CONTRADICTION À MONTRER : le code de la note dit « mut = décalée d'une demi-période (6 cases sur 12) » ; l'article des lignes nodales dit « décalée d'un quart de période, soit trois unités sur douze ». Les deux ne peuvent pas décrire la même opération. Je ne tranche pas.

### unifié / pattern unifié

- « Un motif de 12 × 12 est dit unifié si le translater d'une demi-période — six cases dans les deux directions — revient à échanger ses deux images génératrices. » — `lexique.html`
- « le motif qui apparaît au centre et celui qui apparaît aux quatre coins, une fois le carré pavé, sont rigoureusement le même dessin — à un simple échange de teinte près. C'est cette propriété qu'on appelle ici pattern unifié » — `lexique.html`
- « Un seul critère décide : le critère du demi-décalage. » — `unified-patterns.html`
- « « Les coins font écho au centre » en est l'intuition, pas la définition. » — `unified-patterns.html`
- « Un assemblage est un unified pattern quand il garde sa forme en se décalant d'une demi-période en ligne et en colonne, à une transposition de teinte près. » — `articles/formes-et-figures-transcription.html`

DEUX FORMULATIONS dans le lexique : (a) centre et quatre coins (propriété), (b) translation d'une demi-période = échange des deux images génératrices (critère). La page Unified Patterns tranche elle-même : seul le critère du demi-décalage décide, « les coins font écho au centre » en est l'intuition.

### arithmogéométrie

- « L'arithmogéométrie est un mélange d'arithmétique et de géométrie, où l'une valide l'autre. » — `lexique.html`
- « L'arithmogéométrie est l'étude des nombres par leur disposition dans l'espace : un nombre est un arrangement de points, une somme est une figure. » — `lexique.html`

Deux formulations dans le lexique (FAQ et « définitions de référence ») : pas contradictoires, mais différentes.

## Notes sur les autres termes

- **niveau** (défini par l'auteur) : Trois formulations compatibles : six niveaux de 24 cases (lexique), un niveau par trait de l'hexagramme (livre), un poids binaire par niveau (page des calques).
- **image (« 60 images du Yi King »)** (défini par l'auteur) : « Image » nomme à la fois une des 60 combinaisons (famille d'axes × base) et, dans le livre, une figure à trois teintes. Les deux emplois ne sont pas distingués par le site.
- **bases YANG, YANG-MUT, YIN, YIN-MUT** (défini par l'auteur) : D / D* = diagonal ; P / P* = orthogonal : le code les note ainsi, la page des calques donne la forme (X, losange, grille, carré à croix).
- **monochrome** (défini par l'auteur) : Aucune trace d'une « loi du tiers » dans la définition du monochrome : le site le décrit comme une lecture en une teinte, en clair et en foncé.
- **bicolore** (sans définition formelle) : Employé et décrit (système à axes ; collection de 136 grilles lisibles), jamais défini comme tel.
- **quadricolore** (sans définition formelle) : Nom d'une galerie (Magic quadricolore), jamais défini comme système.
- **demi-décalage / demi-période** (défini par l'auteur) : Défini par le critère du lexique ; l'article « Le fil et le carré » dit que l'auteur n'a pas de terme attesté (sanskrit) pour le demi-décalage, la parité d'une case et la mutabilité d'un trait.
- **loi du tiers / harmonisation par tiers** (sans définition formelle) : Aucun des deux termes (« loi du tiers », « harmonisation par tiers ») n'existe dans le dépôt : zéro occurrence. Seul le « partage par tiers exact » du corpus est cité (trois teintes à 48 cases chacune). La définition « monochrome = trois classes, loi du tiers » n'a donc aucune source ici.
- **cubes affines** (sans définition formelle) : « Cube » est défini dans le code ; « affine » n'est défini nulle part, il nomme une propriété de la lecture binaire.
- **parité** (défini dans le code ou les données) : Plusieurs usages (parité d'une figure, d'une case, d'un trait) ; l'auteur note lui-même n'avoir pas de terme attesté pour « la parité comme fonction d'une case ».
- **bloc de 3 × 3** (défini par l'auteur) : Page 034 = numéro imprimé ; c'est la page 48 du PDF.
- **« × 25 »** (sans définition formelle) : Le livre affiche « = x 25 » quatre fois (page 034, ordres 18 et 30) sans l'expliquer. Aucune autre source du dépôt ne le définit.
- **croix ansée** (défini par l'auteur) : Trois formulations compatibles.
- **EGO / ALTER** (sans définition formelle) : Noms des deux chiralités (les deux croix) ; employés, jamais définis.

## À définir avec l'auteur (inventoriés, sans entrée sourcée)

- trigramme — 583 occurrence(s), 102 page(s)
- stéganographie — 285 occurrence(s), 103 page(s)
- tessellation / pavage — 569 occurrence(s), 171 page(s)
- cellule — 286 occurrence(s), 116 page(s)
- gamme — 121 occurrence(s), 34 page(s)
- grille parfaite — 35 occurrence(s), 17 page(s)
- lecture binaire — 65 occurrence(s), 40 page(s)
- teinte — 456 occurrence(s), 132 page(s)
- plaque — 267 occurrence(s), 48 page(s)
- Chladni — 463 occurrence(s), 69 page(s)
- cymatique — 101 occurrence(s), 37 page(s)

## Limites

- Le livre (`book-viewer/…-fr.pdf`) est lu par `pdftotext` ; sa mise en page en colonnes peut couper une phrase : seules les citations retrouvées mot pour mot sont retenues.
- Les pages engendrées de motifs, formes et hexagrammes sont représentées par UNE page de chaque gabarit.
- Pas de calcul nouveau, pas de chiffre nouveau : les nombres renvoient aux scripts existants (Chiffres et sources).
- Les calculs d'autres conversations (par exemple 76 038 144 grilles à l'ordre 18) ne sont pas repris : aucun script du dépôt ne les a reproduits.
