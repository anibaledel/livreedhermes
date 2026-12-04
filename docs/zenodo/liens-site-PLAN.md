# Plan de modification des enregistrements Zenodo — liens vers les pages du site (prompt 375, phase 2)

**Aucune écriture n'a été faite.** Chaque enregistrement ne sera modifié qu'après un « applique » de l'auteur qui le nomme. Seuls `related_identifiers` et `description` changent ; titre, auteur, ORCID, affiliation, licence, fichiers, mots-clés, autres relations et déclaration d'usage de l'IA restent tels quels. Le DOI ne change pas et aucune version n'est créée.

Relation ajoutée : `isDocumentedBy` (schéma `url`, type `other`) vers la page du site ; si Zenodo la refuse, `isDescribedBy`. Les deux lignes de description (FR et EN) ne sont ajoutées que si la description ne cite pas déjà l'adresse d'une page de travail ou de code du site.

## La Livrée d'Hermès — version 3.0 (DOI 10.5281/zenodo.23184828, concept 22722485)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/livree-hermes.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## Chapitre VIII — Le Jeu : Les 360 plaques ajourées de La Livrée d'Hermès — version 3.1 (DOI 10.5281/zenodo.23189276, concept 23189275)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/plaques-360.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## La Livrée d'Hermès — Jeu unifié de 96 plaques — version 1.0 (DOI 10.5281/zenodo.24508470, concept 24508469)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/jeu-unifie-96.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` — ajout en fin :
```diff
+ <p>Page de présentation sur le site de l'auteur : <a href="https://anibal-amiot.com/travaux/jeu-unifie-96.html">https://anibal-amiot.com/travaux/jeu-unifie-96.html</a></p>
+ <p>Presentation page on the author's website: <a href="https://anibal-amiot.com/travaux/jeu-unifie-96.html">https://anibal-amiot.com/travaux/jeu-unifie-96.html</a></p>
```

## Data and verification scripts for the half-shift criterion on three-colour 12 × 12 grids ( — version 4.0 (DOI 10.5281/zenodo.24594128, concept 22862110)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/note-jma-demi-decalage.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## The 288 four-axis forms of three-colour 12×12 tilings — data, images and scripts — version 1.3 (DOI 10.5281/zenodo.24689476, concept 24594284)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/formes-288.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## Axes and Level Sets of a Jacquard Pattern System — two companion notes — version 2.16 (DOI 10.5281/zenodo.24631961, concept 22965031)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/axes-chladni-v216.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## One Object, Three Descriptions: Axes, Images and Grids of a Jacquard Pattern System — version 1.4.0 (DOI 10.5281/zenodo.23986406, concept 22986529)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/one-object.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## Parity Figures as Moiré: What Is Exact and What Is Not — version 1.0.1 (DOI 10.5281/zenodo.22986645, concept 22967584)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/moire.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` : inchangée (elle cite déjà une page du site).

## Geometric one-time pad protocol — verification code — version 1.0.7 (DOI 10.5281/zenodo.24714921, concept 24708069)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/geo-pad-code.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` — ajout en fin :
```diff
+ <p>Page de présentation sur le site de l'auteur : <a href="https://anibal-amiot.com/travaux/geo-pad-code.html">https://anibal-amiot.com/travaux/geo-pad-code.html</a></p>
+ <p>Presentation page on the author's website: <a href="https://anibal-amiot.com/travaux/geo-pad-code.html">https://anibal-amiot.com/travaux/geo-pad-code.html</a></p>
```

## Scripts and data for "From Ansate Crosses to Unified Patterns" (v0.16) and Unified Pattern — version 1.1 (DOI 10.5281/zenodo.24808801, concept 24789028)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/scripts-unified.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` — ajout en fin :
```diff
+ <p>Page de présentation sur le site de l'auteur : <a href="https://anibal-amiot.com/travaux/scripts-unified.html">https://anibal-amiot.com/travaux/scripts-unified.html</a></p>
+ <p>Presentation page on the author's website: <a href="https://anibal-amiot.com/travaux/scripts-unified.html">https://anibal-amiot.com/travaux/scripts-unified.html</a></p>
```

## A Geometric One-Time Pad on Unified Grids: Passive Secrecy, Key Management and Replay Reje — version 4 (DOI 10.5281/zenodo.24710144, concept 24708406)

`related_identifiers` — ajout :
```diff
+ {"identifier": "https://anibal-amiot.com/travaux/geo-pad-note.html", "relation": "isDocumentedBy", "scheme": "url", "resource_type": "other"}
```

`description` — ajout en fin :
```diff
+ <p>Page de présentation sur le site de l'auteur : <a href="https://anibal-amiot.com/travaux/geo-pad-note.html">https://anibal-amiot.com/travaux/geo-pad-note.html</a></p>
+ <p>Presentation page on the author's website: <a href="https://anibal-amiot.com/travaux/geo-pad-note.html">https://anibal-amiot.com/travaux/geo-pad-note.html</a></p>
```

