# Geometric pad protocol — code de vérification (v1.0.5)

Scripts Python qui vérifient les résultats de la note sur le masque à usage unique
(GF(2), codes de parité, HMAC-SHA-256 avec étiquette v2) et testent le protocole
(sauvegarde et rechargement contrôlés, rejet des rejeux, rotation de clé).

Lancer la suite complète, depuis ce dossier :

    python3 run_all.py

Ce dossier ne contient ni le texte de la note ni les figures.

Licence : AGPL-3.0-only (voir LICENSE). Licence commerciale sur demande.
Auteur : Anibal Edelberto Amiot — anibaledel@gmail.com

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
