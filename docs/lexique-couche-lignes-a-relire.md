# « Couche » : lignes non ambiguës à relire avant tout remplacement (prompt 335)

Décision de l'auteur (3 décembre 2026) : appliquer seulement les remplacements NON AMBIGUS sur les pages du site, après relecture de 20 lignes. Sont non ambigus : une seule occurrence de « couche » dans la ligne, sens déduit du contexte (calque ou base), texte visible ou donnée de page, ni identifiant de code, ni marque de substitution (`{couche}`), ni clé de données (`"couche"`, `couche:`). Il y en a **15** sur les pages du site (les 279 lignes de « couche » des pages du site se répartissent ainsi : les clés de `data/jeu-unifie-96.json` et les marques `{couche}` des dictionnaires de pages sont des identifiants, donc exclues). **Rien n'est appliqué.** Les voici toutes, avec le texte après remplacement : dites « ok », ou dites quelles lignes changer.

**1. `360-calques.html:438`** — sens retenu : **base**

- avant : <li data-i18n="juP2">Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première couche du couple est la fixe, la seconde la mut.</li>
- après : <li data-i18n="juP2">Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première base du couple est la fixe, la seconde la mut.</li>

**2. `360-calques.html:704`** — sens retenu : **base**

- avant : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première couche du couple est la fixe, la seconde la mut.",
- après : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première base du couple est la fixe, la seconde la mut.",

**3. `creation-motifs-yi-king.html:842`** — sens retenu : **base**

- avant : // la couche qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).
- après : // la base qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).

**4. `data/outils-langues.json:271`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**5. `data/outils-langues.json:351`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**6. `data/outils-langues.json:441`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**7. `data/outils-langues.json:531`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**8. `data/outils-langues.json:621`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**9. `data/outils-langues.json:711`** — sens retenu : **calque**

- avant : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 couches.",
- après : "fr": "Traité en 111 pages : méthode constructive originale pour les carrés magiques, de la croix ansée au tissu Jacquard. Carrés solaires, Pectoral, matrice des 360 calques.",

**10. `en/360-layers/index.html:645`** — sens retenu : **base**

- avant : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première couche du couple est la fixe, la seconde la mut.",
- après : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première base du couple est la fixe, la seconde la mut.",

**11. `en/create-a-pattern/index.html:784`** — sens retenu : **base**

- avant : // la couche qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).
- après : // la base qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).

**12. `es/360-capas/index.html:645`** — sens retenu : **base**

- avant : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première couche du couple est la fixe, la seconde la mut.",
- après : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première base du couple est la fixe, la seconde la mut.",

**13. `es/crear-un-motivo/index.html:784`** — sens retenu : **base**

- avant : // la couche qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).
- après : // la base qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).

**14. `th/360-layers/index.html:645`** — sens retenu : **base**

- avant : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première couche du couple est la fixe, la seconde la mut.",
- après : juP2:"Lancez la pièce pour le couple : face = YANG et YANG-MUT ; pile = YIN et YIN-MUT. La première base du couple est la fixe, la seconde la mut.",

**15. `th/create-a-pattern/index.html:784`** — sens retenu : **base**

- avant : // la couche qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).
- après : // la base qui joue le rôle de A (celle qui reçoit trait=1, ici gridYang/Créateur).
