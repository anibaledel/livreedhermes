Version 1.0.7-rév.10 : révision du 3 décembre 2026, sans changement des résultats ni des protocoles. Les cinq scripts d'ordre 18 (`verify_order18_tricolor.py`, `construction_order18_halfshift.py`, `construction_order18_blocs3.py`, `verify_order18_code.py`, `verify_order18_parite.py`) enregistrent leur résultat dans `data/resultats-etablis.json` : les quatorze contrôles de `run_all.py` écrivent maintenant le leur ; `controles/run-review.log` régénéré depuis cette révision ; doublon `NOTE-18-30.md` retiré (même empreinte que `notes/assemblages-dossier47.md`, qui reste) ; `LICENSE` remplacé par le texte intégral de la GNU AGPL-3.0 et `NOTICE.md` ; en-têtes SPDX sur `geo_large.py`, `verify_large.py`, `verify_order18_parite.py`, `dossier47/parites3.py` et `dossier47/verify_general.py` ; message explicite de `parites3.py` quand `table-solutions.csv` manque ; adresse électronique retirée de ce fichier. Détail : `CHANGES-rev10.md`.

Version 1.0.7-rév.9 : dossier du 1er décembre 2026 (trois notes dans `notes/`, `controles/run-review.log`). Le détail des changements de cette révision n'a pas été consigné ici au moment de la livraison : à compléter par l'auteur.

Version 1.0.7-rév.8 : distinction entre distance sur les paires et distance en cases.

Version 1.0.7-rév.7 : notes renommées et débarrassées des mentions d'attribution ; LISEZMOI précise le lien avec le dossier 47 ; preuve du passage au quotient explicite. Version 1.0.7-rév.6 : clarification de la garantie et témoins hors rayon.

Version 1.0.7-rév.5 : décodeur exact à parité paire par programmation dynamique, intégré à run_all.py.

Version 1.0.7-rév.4 : ajout de `verify_order18_parite.py` (code à parité paire sur les 12 orientations A/B, distance minimale 4b² : 36 pour l'ordre 18, 100 pour l'ordre 30) ; la révision rév.3 reste pour la version à distance 18 sans parité. Version 1.0.7-rév.3 : ajout de `verify_order18_tricolor.py` (ordre 18, réduction tricolore gris | jaune | rouge+bleu, 108 + 108 + 108) et de `construction_order18_halfshift.py` (construction 18×18 qui conserve le demi-décalage (9, 9) avec échange gris/jaune, rouge+bleu fixe) et de `construction_order18_blocs3.py` (même demi-décalage, avec blocs 3×3 monochromes, inspiré de la page 34 du livre, qui emploie des blocs de 6 et de 3) et de `verify_order18_code.py` (distance minimale 18 entre classes, décodage exact à rayon 7 et 8) ; en-têtes de licence corrigés (AGPL-3.0-only).

# Geometric pad protocol — code de vérification (v1.0.7-rév.10)

Scripts Python qui vérifient les résultats de la note sur le masque à usage unique
(GF(2), codes de parité, HMAC-SHA-256 avec étiquette v2) et testent le protocole
(sauvegarde et rechargement contrôlés, rejet des rejeux, rotation de clé).

Lancer la suite complète, depuis ce dossier :

    python3 run_all.py

Ce dossier ne contient ni le texte de la note ni les figures.

Licence : AGPL-3.0-only (texte intégral dans `LICENSE`, voir `NOTICE.md`). Licence commerciale sur demande, par le site.
Auteur : Anibal Edelberto Amiot — ORCID 0009-0002-6414-9448 — anibal-amiot.com

### Demi-décalage et reprise après interruption

Le récepteur compare la grille reçue et son demi-décalage au codebook
canonique. Il authentifie le représentant retrouvé. La distance entre
deux formes est le minimum des distances avec et sans demi-décalage.
Comme le code de parité complet est stable par complémentation et de
distance minimale 16, deux formes distinctes restent à distance au
moins 16. La correction de sept cases est garantie pour l'une ou l'autre
phase. Elle suppose une grille 12×12 déjà repérée.

Pour un nouveau jeu de masques et une nouvelle clé, créer le registre
avec `DurableIndices(path, create=True)` puis le passer comme
`registry=` à `Sender` et `Receiver`. Lors d'une reprise, rouvrir le
même fichier avec `DurableIndices(path)` et reprendre exactement la
même clé et la même réserve de masques. Sans registre, le mode historique
reste en mémoire. Ne pas basculer un pool déjà utilisé en mémoire vers
un registre vierge.

Le registre transactionnel SQLite valide la réservation avant de
retourner le chiffré, et valide la consommation après authentification
avant de remettre le clair. Une interruption entre validation et retour
peut perdre le message et consomme les indices concernés. Les tests
tuent le processus à ces deux points précis. Ils ne simulent pas une
panne électrique ni la restauration d'une ancienne base. Si le registre
est perdu ou restauré, retirer la clé et sa réserve de masques.

### Vecteur de référence et concurrence

`data/reference-vector.json` documente deux mots, leurs masques publics
de test, les grilles chiffrées, le tag et une grille décalée puis
altérée sur sept cases. Les grilles sont des octets en hexadécimal
dans l’ordre des lignes. Le test compare le vecteur au résultat
recalculé et lance deux émetteurs puis deux récepteurs synchronisés,
avec des connexions distinctes au même registre SQLite.

### Trames multi-cubes de 128 bits

`geo_multicube.py` réunit les codes de parité des vingt cubes et indexe
les 1 024 premières formes. L'ordre public est celui de l'énumération
de `audit297.py` pour a=11 puis a=0, ordre croissant des mots canoniques
dans chaque cube. Le SHA-256 de la concaténation des 1 024 grilles
identifie précisément cet alphabet et fait partie des métadonnées
authentifiées.

Créer une clé MAC et une réserve de masques dédiées à ce format avec
`MaskPool(list(range(1024)), taille, key.key_id)`. Passer la même clé,
la même réserve prépartagée et un registre persistant à chaque extrémité
(comme décrit ci-dessus). `MultiCubeSender.send` attend exactement
16 octets et `MultiCubeReceiver.receive` récupère ces 16 octets si le
paquet est accepté. Un ancien jeu de masques par cube ne doit pas être
réutilisé pour ce mode.

Deux bits de bourrage nuls donnent 13 mots de 10 bits, soit 13 grilles
et 130 bits de masque par trame, auxquels s'ajoutent un tag de 32 octets
et les métadonnées. Les deux phases et la correction de sept cases
restent prises en charge. Les trames portent des grilles dont les
teintes et l'orientation sont déjà repérées.

### Décodage équilibré du tore 18×18 en blocs 3×3

On choisit exactement six paires C selon leur surcoût par rapport à la
meilleure orientation AB/BA. Ce choix minimise le coût total sous la
contrainte 108/108/108. Deux mots distincts diffèrent sur au moins une
paire, soit 18 cases. Le retournement AB/BA d’une paire mobile atteint
18 même après quotient par demi-décalage, ce qui garantit la correction
de huit substitutions. Le test inclut une entrée uniforme hors rayon.

### Décodeur des blocs à parité paire

`python verify_order18_parite.py --verifie` vérifie les deux tailles.
On peut également donner `3` ou `5` pour choisir la taille du bloc.
Pour chaque paire, on calcule les trois coûts de Hamming (AB, BA, CC).
Après chaque paire, le programme conserve un chemin de coût minimal
pour chaque couple (nombre de paires CC, parité des orientations BA).
L'état final (6, 0) fournit une grille optimale, y compris en dehors
du rayon de décodage unique. Les tests appliquent le demi-décalage,
puis concentrent ou dispersent les erreurs jusqu'au rayon garanti.
Le rayon porte sur les substitutions de teinte après repérage des cases.

### Preuve du rayon et comportement hors rayon

Dans un support donné, toute différence non nulle modulo demi-décalage
a un poids pair sur les douze orientations, donc au moins deux paires
modifiées. Entre deux supports distincts, tous deux de taille six, la
différence symétrique contient au moins deux paires. Chaque paire
modifiée coûte deux blocs de b² cases. Retourner deux orientations
dans un même support atteint la borne, même modulo demi-décalage.
Pour expliciter le passage au quotient, notons H la distance de Hamming
sur les 18 options CC, AB et BA. Le demi-décalage fixe CC et échange
AB et BA. Il conserve l'admissibilité, car il retourne les douze
orientations mobiles et préserve leur parité. Pour deux formes distinctes,
H(x, y) et H(x, π(y)) valent donc chacun au moins deux. En effet, une
seule paire modifiée changerait soit le nombre de paires CC, soit la
parité du nombre de paires BA. Deux options différentes changent les
deux blocs d'une paire. La distance en cases entre les formes vaut donc
2b² min(H(x, y), H(x, π(y))) et est au moins 4b².
Ainsi d = 4b² et le rayon de décodage unique est ⌊(d−1)/2⌋.
Les 100 tirages par taille testent l’implémentation dans ce rayon.

Hors rayon le décodeur renvoie une forme de coût minimal. Une égalité
est tranchée de façon déterministe, et la distance retournée mesure le
coût jusqu’à la forme choisie. Elle ne mesure pas le nombre d’erreurs
réel. Les témoins placent la grille reçue à mi-chemin de deux formes,
puis changent une seule case supplémentaire vers la seconde forme.

Les témoins hors rayon sont des exemples déterministes. Ils ne constituent pas une vérification exhaustive ni une mesure du taux de réussite. La page 34 du livre inspire le principe de la construction monochrome présentée ici. Son assemblage n’est pas reproduit.
