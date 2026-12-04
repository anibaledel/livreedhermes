# Gabarit de fiche Zenodo — ligne du lien vers la page du site (prompt 375, phase 2)

Toute fiche nouvelle ou nouvelle version, écrite dans `docs/zenodo/*-FICHE.md`, porte **avant la publication** :
- `related_identifiers` : `{identifier: "<page canonique du site>", relation: "isDocumentedBy", scheme: "url", resource_type: "other"}` (repli : `isDescribedBy` si Zenodo refuse la relation) ;
- en fin de description, sans rien retirer : « Page de présentation sur le site de l'auteur : <adresse> » et « Presentation page on the author's website: <adresse> » (omises si la description cite déjà l'adresse d'une page de travail ou de code du site).

Titre, auteur, ORCID, affiliation, licence, mots-clés, autres relations et déclaration d'usage de l'IA restent ceux de la fiche. Rien n'est écrit sur Zenodo avant le « publie » (nouvelle version) ou le « applique » (modification d'un enregistrement publié) de l'auteur.
