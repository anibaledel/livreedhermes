# Pages courtes du sitemap : paragraphes proposés (prompt 376, 5.3) — 4 déc. 2026

**Rien n'est inséré dans les pages.** Je valide avec vous avant ; les paragraphes validés iront dans les sources JSON des pages, jamais dans les pages générées. Contrôle : `python3 tools/pages_courtes.py` (liste) ; `--verifie` échoue si une page de `data/pages-courtes-validees.json` a moins de 80 mots de texte propre.

## Méthode et limites
Texte propre = contenu de `<main>` sans en-tête, navigation, pied de page, scripts, légendes d'images. Décompte approximatif (thaï et CJK comptés par suite de caractères). Sur les 1 303 pages du sitemap, **14 ont moins de 80 mots** ; les pages d'outils nommées dans le prompt (encodeur, couches SVG, Chladni, cymatique, voir sa musique, galeries d'animations, gammes, motifs, hexagrammes) dépassent toutes 80 mots.

## Tableau des pages courtes (relancé avec `tools/pages_courtes.py`)
| Mots | Page | Type |
|---|---|---|
| 31 / 36 / 41 | `en/create-a-pattern/`, `th/create-a-pattern/`, `es/crear-un-motivo/` | outil |
| 41 | `bicolore.html` | outil / galerie |
| 43 / 45 | `en/two-colour-patterns/`, `th/two-colour-patterns/` | outil |
| 47 | `es/motivos-bicolores/` | galerie |
| 62 | `creation-bicolore-v2.html` | outil |
| 38 / 44 / 68 | `zh/book/`, `ja/book/`, `ru/book/` | livre (accueil de langue) |
| 42 / 43 / 60 | `zh/support/`, `ja/support/`, `th/support/` | soutien |

Les pages `zh/tools/` et `ja/tools/` (71 et 74 mots) frôlent le seuil mais ne le franchissent pas par le bas dans le décompte corrigé. Les pages d'outils `create-a-pattern` ont un texte statique présent sans JavaScript, mais court (une trentaine de mots).

## Paragraphes proposés (FR puis EN ; les autres langues suivent par le circuit de traduction, avec la mention « traduction à relire »)

### `bicolore.html` — Motifs bicolores v1
**FR (112 mots).** Cette page compose une cellule 12 × 12 en deux teintes à partir de deux hexagrammes superposés, six niveaux chacun : on choisit l'hexagramme, on clique un trait pour le régler, et la combinaison des calques (ou-exclusif) donne la cellule, qu'on peut répéter en trame. Les teintes A et B se règlent librement, et l'adresse de la page garde la composition pour la partager. Elle sert à explorer les motifs bicolores du livre et à les comparer au demi-décalage (voir <a>demi-décalage</a> au lexique). Les images produites sont libres de téléchargement, pour un usage non commercial (CC BY-NC 4.0) ; l'usage commercial se demande à l'auteur. Anibal Edelberto Amiot, 2026.
**EN (≈ 105 words).** This page builds a two-tint 12 × 12 cell from two stacked hexagrams of six levels each: choose the hexagram, click a line to set it, and the exclusive-or of the layers gives the cell, which can be tiled. Tints A and B are free, and the page address keeps the composition so it can be shared. It is meant for exploring the two-colour patterns of the book and comparing them with the half-shift (see *half-shift* in the lexicon). The images are free to download for non-commercial use (CC BY-NC 4.0); commercial use is by request to the author. Anibal Edelberto Amiot, 2026.

### `creation-bicolore-v2.html` — Générateur bicolore v2
**FR (≈ 105 mots).** Le générateur v2 reprend les motifs bicolores avec une seconde découpe des diagonales et les huit familles orthogonales, renommées selon la même règle. On compose un accord d'éléments, on change de grain (C8, C1, C4), on le mute, et la page lit son statut au demi-décalage. Il sert à fabriquer des cellules et à voir immédiatement si elles tiennent le critère. Le résultat se télécharge en SVG ; l'outil d'origine (T0–T3, hexagrammes) reste disponible sous « Motifs bicolores v1 ». Images libres pour un usage non commercial (CC BY-NC 4.0), usage commercial sur demande. Anibal Edelberto Amiot, 2026.
**EN (≈ 100 words).** Generator v2 extends the two-colour patterns with a second cut of the diagonals and the eight orthogonal families, renamed by the same rule. You compose a chord of elements, change the grain (C8, C1, C4), mutate it, and the page reads its half-shift status. It is used to make cells and see at once whether they meet the criterion. The result downloads as SVG; the original tool (T0–T3, hexagrams) stays available as "Two-colour patterns v1". Images are free for non-commercial use (CC BY-NC 4.0); commercial use on request. Anibal Edelberto Amiot, 2026.

### `en/create-a-pattern/` (et ses versions es, th) — Pattern creation
**FR (≈ 95 mots).** Cette page permet de créer un motif du Yi King parmi 60 images, six niveaux et 360 calques, en couleurs, avec une palette et un réglage de teinte réinitialisables. Elle renvoie vers les 256 pages de motifs individuels, vers le livre et vers les téléchargements (le texte des 32 paires, le PDF du livre en onze langues, la traduction du Yi King). Les motifs téléchargés sont libres pour un usage non commercial (CC BY-NC 4.0) ; l'usage commercial se demande à l'auteur.
**EN (≈ 90 words).** This page creates a Yi King pattern from 60 images, six levels and 360 layers, in colour, with a palette and a hue setting that can each be reset. It links to the 256 individual pattern pages, to the book and to the downloads (the text of the 32 pairs, the book's PDF in eleven languages, the Yi King translation). Downloaded patterns are free for non-commercial use (CC BY-NC 4.0); commercial use is by request to the author.
*Réserve :* les nombres (60 images, 360 calques, 256 pages) sont ceux déjà affichés sur la page ; je ne les ai pas recalculés.

### Pages d'accueil de langue (`zh/book`, `ja/book`, `ru/book`, `zh/support`, `ja/support`, `th/support`, `zh/tools`, `ja/tools`)
Ce sont des traductions fidèles de pages françaises plus longues ; leur texte est court parce que la traduction l'est. Je propose de ne rien écrire de nouveau ici, mais de reprendre dans chaque langue la ligne d'accès libre et de licence (déjà posée par le gabarit) et de lier la page française longue avec « (FR) ». À votre décision.

## À compléter par l'auteur
- Validation (ou réécriture) des paragraphes ci-dessus ; ajout des pages validées à `data/pages-courtes-validees.json`.
- Liste des pages d'outils dont vous voulez un paragraphe plus long (non demandées : elles dépassent 80 mots).
