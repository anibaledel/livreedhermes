# Application sur la fiche 23184828 (La Livrée d'Hermès 3.0) — 4 déc. 2026

Sur la décision écrite de l'auteur : retirer l'entrée « dates » vide qui faisait refuser la mise à jour par Zenodo (« metadata.dates : Invalid date provided »), puis rejouer le lien vers la page du site. DOI inchangé (10.5281/zenodo.23184828), aucune nouvelle version, huit PDF inchangés.

## Avant (relevé juste avant l'écriture)
- `dates` : une entrée sans date (`type: available`, `description: édition multilingue en ligne`) ;
- 4 relations : `isDocumentedBy` vers la racine du site, `isSupplementedBy` vers le dépôt GitHub, `isContinuedBy` vers 10.5281/zenodo.23189275, `isDocumentedBy` vers `/travaux/la-livree-d-hermes/`. Aucune relation Wikidata.
- La description cite déjà une page du site : elle n'est pas modifiée.

## Écriture
Ouverture en modification, retrait de `dates`, ajout de `isDocumentedBy` (schéma `url`, type `other`) vers `/travaux/livree-hermes.html`, publication. Réponses : edit 201, put 200, publish 202.

## Relecture par l'API publique
- titre, version, date de publication, langue, mots-clés, auteur, description, licence (CC BY-NC 4.0) : identiques ;
- fichiers : les huit PDF, mêmes tailles ;
- `dates` : absente (retrait voulu) ;
- relations : 4 avant, 5 après ; **aucune perdue** ; ajoutée : `isDocumentedBy` vers la page du site ; relation Wikidata : absente avant et après.
