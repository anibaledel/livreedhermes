# Lexique proposé depuis le dépôt (prompt 335) — rien n'est publié

Produit par `tools/lexique_depuis_depot.py --ecrire` ; chaque citation est retrouvée mot pour mot dans sa source par `--verifie`. Auteur de chaque ligne : Anibal Amiot. Date : celle du dernier commit du fichier source. Aucune définition n'est écrite par moi : ce sont des citations.

## Rapport

- Termes inventoriés (data/lexique-termes.json) : **61**.
- Termes avec une entrée sourcée ci-dessous : **39** — 29 définis par l'auteur (dont les décisions du 3 déc. 2026), 4 définis dans le code ou les données, 6 sans définition formelle, 0 avec plusieurs définitions non tranchées.
- Termes inventoriés sans entrée (à définir avec l'auteur) : **11**.

## Tableau

| Terme | Statut | Définition citée | Source | Date | Auteur |
|:---|:---|:---|:---|:---|:---|
| niveau | défini par l'auteur | « un carré de 12 × 12 cases est partagé en six niveaux de 24 cases » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Chaque niveau de l’image est associé à un trait de l’hexagramme. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88` | 2026-10-04 | Anibal Amiot |
|  |  | « Le poids du niveau i est 2^(i−1). » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
| image (« 60 images du Yi King ») | défini par l'auteur | « chaque niveau reçoit l'une des 60 images (15 familles d'axes × 4 bases) » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « L’ensemble des images à trois teintes se compose comme les hexagrammes de six niveaux. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 88` | 2026-10-04 | Anibal Amiot |
|  |  | « on choisit deux des 60 images du Yi King » | `creation-motifs-yi-king.html` | 2026-12-03 | Anibal Amiot |
| bases YANG, YANG-MUT, YIN, YIN-MUT | défini par l'auteur | « Les bases : YANG (X), YANG-MUT (losange), YIN (grille), YIN-MUT (carré à croix). » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
|  |  | « D = YANG, D* = YANG-MUT, P = YIN, P* = YIN-MUT » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
|  |  | « Comparée à sa forme fixe, la forme mut conserve la couleur des cases diagonales ou osature. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 90` | 2026-10-04 | Anibal Amiot |
| bicolore | sans définition formelle | « Le système de motifs bicolores repose sur des axes : des droites tracées sur une grille de douze cases de côté, dont la position est donnée par un écart au centre. » | `articles/axes-lignes-nodales.html` | 2026-12-03 | Anibal Amiot |
|  |  | « bicolore (136 grilles à deux miroirs que lecture-binaire.js sait lire, règle du 3 octobre ; aucun repli) » | `data/musique-chladni-12.json` | 2026-11-07 | Anibal Amiot |
| tricolore | défini dans le code ou les données | « Tricolore — trois couleurs indépendantes » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Les trois classes de couleur du motif, réglées indépendamment — changer l'une ne déplace pas les deux autres. » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « 256 grilles tricolores (V, M, O) du couple yang / yang_mut » | `data/corpus-256.json` | 2026-11-20 | Anibal Amiot |
| quadricolore | sans définition formelle | « Les 64 assemblages occupent un damier 8 × 8 ; c'est la galerie Magic quadricolore, et ce sont les pages 053 à 058. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Les 64 motifs de Magic quadricolore rangés comme l'échiquier de la planche 047 » | `data/quadricolore-planche047.json` | 2026-10-08 | Anibal Amiot |
| demi-décalage / demi-période | défini par l'auteur | « Un motif de 12 × 12 est dit unifié si le translater d'une demi-période — six cases dans les deux directions — revient à échanger ses deux images génératrices. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Ce pour quoi je n'ai pas de terme attesté , et qui demande l'avis d'un sanskritiste plutôt qu'une trouvaille de ma part » | `articles/le-fil-et-le-carre.html` | 2026-12-03 | Anibal Amiot |
| quatre miroirs | défini par l'auteur | « Les grilles unifiées invariantes par les quatre miroirs du carré forment 288 formes quand les axes passent entre les cases et 3 200 quand ils passent par les centres » | `unified-patterns.html` | 2026-12-03 | Anibal Amiot |
| grammaire à six niveaux | défini dans le code ou les données | « Un cube (même teinte fixe, même socle : tools/orbites_produits_quatre_axes.py) PORTE la grammaire s'il existe une carte de six niveaux » | `tools/grammaire_six_niveaux_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| code à six traits | défini dans le code ou les données | « Un mot de six traits dit quels blocs sont basculés ; basculer les six = le demi-décalage (6, 6). » | `tools/codage_six_traits_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| cubes affines | sans définition formelle | « (cubes affines, lecture binaire, code à six traits, grammaire à six niveaux) » | `tools/zenodo_formes_quatre_axes_v13.py` | 2026-11-30 | Anibal Amiot |
|  |  | « Le cube : un couple {A, B = π∘A} et une CARTE de six niveaux (six ensembles de 24 cases, unions d'orbites des quatre axes, invariants par σ) donnent 64 grilles Φ(n, A, B) » | `tools/fermeture_quatre_axes_cube.py` | 2026-11-28 | Anibal Amiot |
| parité | défini dans le code ou les données | « La parité d'une figure est définie à une région de référence près. » | `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md` | 2026-10-01 | Anibal Amiot |
|  |  | « Le pied de la colonne est la parité de C , celui de la ligne la parité de R » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
| bloc de 3 × 3 | défini par l'auteur | « L'unité du pavage n'est d'ailleurs pas le carré d'ordre 6 mais le bloc de 3 × 3 — les quatre sous-ensembles de la page 034. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
|  |  | « DISPOSITION DES QUATRE SOUS-ENSEMBLES D’UN ORDRE 6 » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 48` | 2026-10-04 | Anibal Amiot |
| « × 25 » | sans définition formelle | « Ci-dessous les sous-ensemble sont remplacés par une couleur, remarquez l’équilibre particulier à cet assemblage. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 48` | 2026-10-04 | Anibal Amiot |
| croix ansée | défini par l'auteur | « Une figure de traits à symétrie centrale sur la grille 6 × 6, qui relie deux à deux les cases complémentaires d'un carré magique d'ordre 6. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Le dispositif géométrique central du livre : une construction à symétrie centrale, en forme de croix à anses, qui permet d'engendrer un carré magique d'ordre 6 de façon systématique. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Cette forme à symétrie centrale se définit par les critères suivants. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 56` | 2026-10-04 | Anibal Amiot |
| EGO / ALTER | sans définition formelle | « 128 par chiralité EGO/ALTER » | `encodeur.html` | 2026-12-03 | Anibal Amiot |
|  |  | « PRINCIPE D'ENCODAGE EGO » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 58` | 2026-10-04 | Anibal Amiot |
| jeu unifié | défini par l'auteur | « Un sous-ensemble des 360 calques qui ne produit que des motifs unifiés : 96 plaques, 512 grilles, 256 pavages. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
| référent 256 / 360 | défini par l'auteur | « Le Référent 256 vient de la croix ansée d'ordre 6 : les deux cent cinquante-six carrés magiques que la construction du livre engendre, cent vingt-huit de chaque chiralité. » | `articles/encodeur-cacher-n-est-pas-proteger.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Le Référent 360 vient du métier Jacquard à trois cent soixante calques : six niveaux de vingt-quatre cases, et soixante calques disponibles à chaque niveau. » | `articles/encodeur-cacher-n-est-pas-proteger.html` | 2026-12-03 | Anibal Amiot |
|  |  | « PARAMÈTRE d'exécution, lu par le code, jamais une valeur supposée à » | `docs/REFERENT_FORMAT_V3.md` | 2026-09-21 | Anibal Amiot |
| carré solaire | défini par l'auteur | « Un carré solaire est un carré magique d'ordre 6 construit directement à partir d'un coloriage de ses 36 cases en quatre couleurs, sans carré auxiliaire. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| carré magique | défini par l'auteur | « Une grille de nombres où chaque ligne, chaque colonne et chaque diagonale additionnée donne toujours le même total. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| tirage | défini par l'auteur | « Un tirage consiste à piocher un calque pour chacune des six positions d'un motif, exactement comme on tire un hexagramme au Yi-King. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Yi-King / hexagramme | défini par l'auteur | « Le Livre des Mutations chinois, fondé sur 64 figures à six traits (les hexagrammes), chacune combinant lignes pleines (Yang) et brisées (Yin). » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Tissage Jacquard | défini par l'auteur | « L'aboutissement technique du livre : un métier à tisser capable de reproduire mécaniquement, fil à fil, les motifs engendrés par les carrés magiques. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Carter | défini par l'auteur | « Carter est un encodage stéganographique qui écrit un message chiffré dans une grille de symboles, aux positions désignées par un référent public — les carrés solaires ou les 360 calques. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Livrée | défini par l'auteur | « Au sens ancien du terme : l'habit distinctif porté en signe d'appartenance » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Verticalité | défini par l'auteur | « La notion philosophique qui traverse tout l'ouvrage : une élévation par paliers, où chaque forme géométrique se déploie à partir de la précédente. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| Maïeutique | défini par l'auteur | « La méthode socratique par laquelle le livre transmet son savoir » | `lexique.html` | 2026-12-03 | Anibal Amiot |
| monochrome | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Monochrome — une teinte » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Une teinte, lue en clair et en foncé — un nivellement de luminance, pas trois couleurs dont deux grisées. » | `fr/motifs/bases-yang-h0.html` | 2026-12-03 | Anibal Amiot |
|  |  | « en niveaux de gris (Monochrome Black) » | `telechargements.html` | 2026-12-03 | Anibal Amiot |
| arithmogéométrie | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Arithmogéométrie : la combinaison de la géométrie et de l'arithmétique. Notion sans définition classique unique, dont la source remonte aux pythagoriciens (nombres figurés, gnomons, tétraktys). À ne pas confondre avec la géométrie arithmétique de la théorie des nombres. » | `message de l'auteur (prompt 335, 3 décembre 2026)` | non commité | Anibal Amiot |
|  |  | « Elle n'a pas de définition classique unique ; son origine est pythagoricienne (nombres figurés, gnomons, tétraktys). » | `arithmogeometrie.html` | 2026-12-03 | Anibal Amiot |
|  |  | « L'arithmogéométrie est la combinaison de la géométrie et de l'arithmétique, où l'une valide l'autre. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « L'arithmogéométrie est la combinaison de la géométrie et de l'arithmétique. Elle n'a pas de définition classique unique ; son origine est pythagoricienne. Elle étudie les nombres par leur disposition dans l'espace : un nombre est un arrangement de points, une somme est une figure. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « L'arithmogéométrie est une branche des mathématiques qui étudie les relations entre l'arithmétique et la géométrie. » | `https://lalanguefrancaise.com/dictionnaire/definition/arithmogeometrie` | non commité | Anibal Amiot |
|  |  | « Britannica, article « Pythagoreanism », section « Metaphysics and number theory » : nombres carrés par gnomons impairs, nombres oblongs, nombres triangulaires, tétraktys. Source pour l'origine pythagoricienne seulement, pas pour le mot. » | `https://www.britannica.com/topic/Pythagoreanism` | non commité | Anibal Amiot |
| loi du tiers | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « mon expression d'un principe pour le choix du 6/6/12/12 dans un carré de six et aboutir à mes 8 ou 16 carrés magiques unified patterns, qui généralise et un critère des unified patterns » | `message de l'auteur (prompt 335, 3 décembre 2026)` | non commité | Anibal Amiot |
|  |  | « Les 256 carrés de data/referent_256_v3.json ont 6 rouges, 6 bleus, 12 verts (« gris » dans le texte de l'auteur) et 12 jaunes ; rouge et bleu fusionnés donnent 12 / 12 / 12, trois classes égales. » | `data/referent_256_v3.json` | 2026-09-12 | Anibal Amiot |
|  |  | « Le système d'encodage a été étudié et vérifié pour l'harmonie 12/12/6/6 (quatre matrices de remplissage réparties en deux paires de 12 et deux paires de 6 éléments). » | `unified-patterns.html` | 2026-12-03 | Anibal Amiot |
|  |  | « carrés d'ordre 6 : rouge 6, bleu 6, vert 12, jaune 12 — 256/256 » | `data/resultats-etablis.json` | 2026-12-01 | Anibal Amiot |
| calque | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « chaque niveau reçoit l'une des 60 images (15 familles d'axes × 4 bases), soit 360 calques en tout » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Les 360 calques — 15 familles d'axes × 4 bases × 6 niveaux — forment 15 jeux de 24. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
| couche (sens abandonné) | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Une famille combine des bases ; chaque couche fournit six niveaux. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
|  |  | « chaque famille porte une couche par base (les « teintes » du référent) » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
| mut (mutant) | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « MUT = décalée d'une demi-période (6 cases sur 12) » | `tools/check_note_v6.py` | 2026-11-24 | Anibal Amiot |
|  |  | « Comparée à sa forme fixe, la forme mut conserve la couleur des cases diagonales ou osature. » | `book-viewer/la-livree-d-hermes-anibal-amiot-fr.pdf p. 90` | 2026-10-04 | Anibal Amiot |
| unifié / pattern unifié | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Un motif de 12 × 12 est dit unifié si le translater d'une demi-période — six cases dans les deux directions — revient à échanger ses deux images génératrices. » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Un seul critère décide : le critère du demi-décalage. » | `unified-patterns.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Un assemblage est un unified pattern quand il garde sa forme en se décalant d'une demi-période en ligne et en colonne, à une transposition de teinte près. » | `articles/formes-et-figures-transcription.html` | 2026-12-03 | Anibal Amiot |
| famille d'axes | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « 15 familles d'axes × 4 bases » | `lexique.html` | 2026-12-03 | Anibal Amiot |
|  |  | « les seize familles d'axes » | `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md` | 2026-10-01 | Anibal Amiot |
| famille du jeu unifié | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Lancez le dé à quatre faces : il choisit la famille. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
|  |  | « Une famille combine des bases ; chaque couche fournit six niveaux. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
|  |  | « 1 : {YANG} ; 2 : {YANG-MUT} ; 3 : {YIN, YANG} ; 4 : {YIN, YANG-MUT}. » | `360-calques.html` | 2026-12-03 | Anibal Amiot |
| famille d'un cube (64 grilles) | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « Une FAMILLE est l'ensemble des grilles d'un cube que les 64 mots joignent entre elles (64 grilles). » | `tools/codage_six_traits_quatre_axes.py` | 2026-11-28 | Anibal Amiot |
| famille de 32 formes | défini par l'auteur, Anibal Amiot, 3 déc. 2026 | « rangées par le code à six traits en 100 familles de 32 formes » | `research/index.html` | 2026-12-03 | Anibal Amiot |

## Contradictions et définitions multiples (je ne tranche pas)

### famille d'axes

- « 15 familles d'axes × 4 bases » — `lexique.html`
- « les seize familles d'axes » — `docs/sources/2026-10-01/axes-niveaux-archive-v1.1/README.md`

Entrée 1 sur 4. COMPTE À VÉRIFIER : quinze dans le lexique et le livre (15 natures, p. 88), seize dans le README de l'archive des axes v1.1. Je ne tranche pas.

## Décisions de l'auteur appliquées (3 décembre 2026)

- **monochrome** : Décision : le monochrome est la version en une seule teinte, déclinée du tricolore, lue en clair et foncé. Cette formulation figure déjà sur le site (page d'un motif : « une teinte, lue en clair et en foncé »). Aucune « loi du tiers » dans cette définition.
- **arithmogéométrie** : Définition de l'auteur, 3 décembre 2026, alignée dans arithmogeometrie.html et dans les deux formulations du lexique (réponse de la FAQ et « définitions de référence »). La 3e formulation du lexique (section « Arithmogéométrie » des dix notions : « faire apparaître des vérités mathématiques par l'observation de formes géométriques… ») n'est pas modifiée : à décider. Citation secondaire : La langue française (ni date ni étymologie, indication de l'auteur). À ne pas confondre avec la géométrie arithmétique de la théorie des nombres.
- **loi du tiers** : Définition de l'auteur, 3 décembre 2026 : « mon expression d'un principe pour le choix du 6/6/12/12 dans un carré de six et aboutir à mes 8 ou 16 carrés magiques unified patterns, qui généralise et un critère des unified patterns ». Vérification refaite à chaque --verifie sur data/referent_256_v3.json : 256 formes sur 256 à 6 / 6 / 12 / 12 ; la troisième couleur s'appelle « vert » dans les données (« gris » dans le texte de l'auteur et dans le livre p. 58 : « une grise à une bleue ») : à harmoniser par l'auteur. À distinguer des « tiers sectoriels » (entrée suivante).
- **tiers sectoriels (Unified Patterns v2.19)** : Terme cité par l'auteur (3 décembre 2026) comme distinct de la loi du tiers : « tiers sectoriels » d'Unified Patterns v2.19. AUCUNE occurrence dans le dépôt (« sector » / « sectoriel » : zéro) et Unified Patterns v2.19 n'est pas dans l'instantané des dépôts Zenodo du registre : définition et source à fournir par l'auteur. Je ne l'écris pas.
- **calque** : Décision : un calque est l'un des 360 (60 images × 6 niveaux). Formulations à reprendre pour s'y conformer (non modifiées) : lexique.html « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise » ; livre p. 88 « le mélange de ces 12 niveaux ou calques engendre un échequier d’images » (texte du livre : à signaler, non modifiable).
- **couche (sens abandonné)** : Décision : « couche » est abandonné dans ce sens (calque, base). Tri des occurrences en code / pages du site / notes publiées, avec remplacement proposé pour les deux premières catégories : docs/lexique-couche-tri.md (rien n'est appliqué ; les notes publiées, dont la note JMA qui dit « layer », ne changent pas sans nouvelle version).
- **mut (mutant)** : Décision : mut = décalage d'une demi-période. À reprendre (non modifié) : les occurrences de « quart de période / trois unités sur douze » (articles/axes-lignes-nodales.html lignes 315 et 319 ; en/articles/axes-are-nodal-lines.html lignes 319 et 323), listées avec fichier et ligne dans docs/lexique-a-reprendre.md.
- **unifié / pattern unifié** : Décision : la définition de la note JMA fait foi (translation d'une demi-période = échange des deux images génératrices). Le texte de la note JMA n'est pas dans le dépôt (voir figures-note-octet-pour-octet) : la formulation citée est celle du lexique, qui la reprend ; à comparer à la note. La formulation « centre et quatre coins » (lexique, « Carré d'ordre 12 et pattern unifié » ; unified-patterns.html : « Les coins font écho au centre ») est une intuition : à reprendre comme telle.
- **famille d'axes** : Entrée 1 sur 4. COMPTE À VÉRIFIER : quinze dans le lexique et le livre (15 natures, p. 88), seize dans le README de l'archive des axes v1.1. Je ne tranche pas.
- **famille du jeu unifié** : Entrée 2 sur 4 : quatre familles de bases dans le jeu unifié.
- **famille d'un cube (64 grilles)** : Entrée 3 sur 4 : 109 familles de 64 grilles.
- **famille de 32 formes** : Entrée 4 sur 4 : les 64 grilles d'une famille de cube donnent 32 formes ; 109 familles de 32 formes (9 entre les cases + 100 sur le milieu des cases, d'après le README des scripts de l'archive v1.3).

## Notes sur les autres termes

- **niveau** (défini par l'auteur) : Trois formulations compatibles : six niveaux de 24 cases (lexique), un niveau par trait de l'hexagramme (livre), un poids binaire par niveau (page des calques).
- **image (« 60 images du Yi King »)** (défini par l'auteur) : « Image » nomme à la fois une des 60 combinaisons (famille d'axes × base) et, dans le livre, une figure à trois teintes. Les deux emplois ne sont pas distingués par le site.
- **bases YANG, YANG-MUT, YIN, YIN-MUT** (défini par l'auteur) : D / D* = diagonal ; P / P* = orthogonal : le code les note ainsi, la page des calques donne la forme (X, losange, grille, carré à croix).
- **bicolore** (sans définition formelle) : Employé et décrit (système à axes ; collection de 136 grilles lisibles), jamais défini comme tel.
- **quadricolore** (sans définition formelle) : Nom d'une galerie (Magic quadricolore), jamais défini comme système.
- **demi-décalage / demi-période** (défini par l'auteur) : Défini par le critère du lexique ; l'article « Le fil et le carré » dit que l'auteur n'a pas de terme attesté (sanskrit) pour le demi-décalage, la parité d'une case et la mutabilité d'un trait.
- **cubes affines** (sans définition formelle) : « Cube » est défini dans le code ; « affine » n'est défini nulle part, il nomme une propriété de la lecture binaire.
- **parité** (défini dans le code ou les données) : Plusieurs usages (parité d'une figure, d'une case, d'un trait) ; l'auteur note lui-même n'avoir pas de terme attesté pour « la parité comme fonction d'une case ».
- **bloc de 3 × 3** (défini par l'auteur) : Page 034 = numéro imprimé ; c'est la page 48 du PDF.
- **« × 25 »** (sans définition formelle) : Le livre affiche « = x 25 » quatre fois (page 034, ordres 18 et 30) sans l'expliquer. Aucune autre source du dépôt ne le définit.
- **croix ansée** (défini par l'auteur) : Trois formulations compatibles.
- **EGO / ALTER** (sans définition formelle) : Noms des deux chiralités (les deux croix) ; employés, jamais définis.
- **monochrome** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Décision : le monochrome est la version en une seule teinte, déclinée du tricolore, lue en clair et foncé. Cette formulation figure déjà sur le site (page d'un motif : « une teinte, lue en clair et en foncé »). Aucune « loi du tiers » dans cette définition.
- **arithmogéométrie** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Définition de l'auteur, 3 décembre 2026, alignée dans arithmogeometrie.html et dans les deux formulations du lexique (réponse de la FAQ et « définitions de référence »). La 3e formulation du lexique (section « Arithmogéométrie » des dix notions : « faire apparaître des vérités mathématiques par l'observation de formes géométriques… ») n'est pas modifiée : à décider. Citation secondaire : La langue française (ni date ni étymologie, indication de l'auteur). À ne pas confondre avec la géométrie arithmétique de la théorie des nombres.
- **loi du tiers** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Définition de l'auteur, 3 décembre 2026 : « mon expression d'un principe pour le choix du 6/6/12/12 dans un carré de six et aboutir à mes 8 ou 16 carrés magiques unified patterns, qui généralise et un critère des unified patterns ». Vérification refaite à chaque --verifie sur data/referent_256_v3.json : 256 formes sur 256 à 6 / 6 / 12 / 12 ; la troisième couleur s'appelle « vert » dans les données (« gris » dans le texte de l'auteur et dans le livre p. 58 : « une grise à une bleue ») : à harmoniser par l'auteur. À distinguer des « tiers sectoriels » (entrée suivante).
- **tiers sectoriels (Unified Patterns v2.19)** (sans définition formelle) : Terme cité par l'auteur (3 décembre 2026) comme distinct de la loi du tiers : « tiers sectoriels » d'Unified Patterns v2.19. AUCUNE occurrence dans le dépôt (« sector » / « sectoriel » : zéro) et Unified Patterns v2.19 n'est pas dans l'instantané des dépôts Zenodo du registre : définition et source à fournir par l'auteur. Je ne l'écris pas.
- **calque** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Décision : un calque est l'un des 360 (60 images × 6 niveaux). Formulations à reprendre pour s'y conformer (non modifiées) : lexique.html « Chaque ligne d'un hexagramme (Yin fixe, Yin mutant, Yang fixe, Yang mutant) correspond à un calque — une couche visuelle précise » ; livre p. 88 « le mélange de ces 12 niveaux ou calques engendre un échequier d’images » (texte du livre : à signaler, non modifiable).
- **couche (sens abandonné)** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Décision : « couche » est abandonné dans ce sens (calque, base). Tri des occurrences en code / pages du site / notes publiées, avec remplacement proposé pour les deux premières catégories : docs/lexique-couche-tri.md (rien n'est appliqué ; les notes publiées, dont la note JMA qui dit « layer », ne changent pas sans nouvelle version).
- **mut (mutant)** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Décision : mut = décalage d'une demi-période. À reprendre (non modifié) : les occurrences de « quart de période / trois unités sur douze » (articles/axes-lignes-nodales.html lignes 315 et 319 ; en/articles/axes-are-nodal-lines.html lignes 319 et 323), listées avec fichier et ligne dans docs/lexique-a-reprendre.md.
- **unifié / pattern unifié** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Décision : la définition de la note JMA fait foi (translation d'une demi-période = échange des deux images génératrices). Le texte de la note JMA n'est pas dans le dépôt (voir figures-note-octet-pour-octet) : la formulation citée est celle du lexique, qui la reprend ; à comparer à la note. La formulation « centre et quatre coins » (lexique, « Carré d'ordre 12 et pattern unifié » ; unified-patterns.html : « Les coins font écho au centre ») est une intuition : à reprendre comme telle.
- **famille du jeu unifié** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Entrée 2 sur 4 : quatre familles de bases dans le jeu unifié.
- **famille d'un cube (64 grilles)** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Entrée 3 sur 4 : 109 familles de 64 grilles.
- **famille de 32 formes** (défini par l'auteur, Anibal Amiot, 3 déc. 2026) : Entrée 4 sur 4 : les 64 grilles d'une famille de cube donnent 32 formes ; 109 familles de 32 formes (9 entre les cases + 100 sur le milieu des cases, d'après le README des scripts de l'archive v1.3).

## À définir avec l'auteur (inventoriés, sans entrée sourcée)

- trigramme — 602 occurrence(s), 103 page(s)
- stéganographie — 342 occurrence(s), 106 page(s)
- tessellation / pavage — 614 occurrence(s), 174 page(s)
- cellule — 309 occurrence(s), 119 page(s)
- gamme — 128 occurrence(s), 37 page(s)
- grille parfaite — 59 occurrence(s), 20 page(s)
- lecture binaire — 102 occurrence(s), 44 page(s)
- teinte — 550 occurrence(s), 135 page(s)
- plaque — 337 occurrence(s), 51 page(s)
- Chladni — 487 occurrence(s), 74 page(s)
- cymatique — 101 occurrence(s), 37 page(s)

## Limites

- Le livre (`book-viewer/…-fr.pdf`) est lu par `pdftotext` ; sa mise en page en colonnes peut couper une phrase : seules les citations retrouvées mot pour mot sont retenues.
- Les pages engendrées de motifs, formes et hexagrammes sont représentées par UNE page de chaque gabarit.
- Pas de calcul nouveau, pas de chiffre nouveau : les nombres renvoient aux scripts existants (Chiffres et sources).
- Les calculs d'autres conversations (par exemple 76 038 144 grilles à l'ordre 18) ne sont pas repris : aucun script du dépôt ne les a reproduits.
