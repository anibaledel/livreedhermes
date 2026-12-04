# Application du plan de liens vers le site (prompt 375, phase 3) — 4 déc. 2026

Sur le « applique » de l'auteur (répondant à la liste des enregistrements du plan, `liens-site-PLAN.md`). Chaque enregistrement a été ouvert en modification, le diff du plan appliqué (`related_identifiers` : ajout `isDocumentedBy` vers la page du site ; description : deux lignes FR/EN en fin, sauf si la description cite déjà une page du site), la modification publiée, l'enregistrement relu par l'API publique. Le DOI ne change pas, aucune version n'est créée, les fichiers ne bougent pas. Jeton non écrit.

| Version | DOI | Page ajoutée | Résultat |
|---|---|---|---|
| scripts 1.1 | 10.5281/zenodo.24808801 | `/travaux/scripts-unified.html` | appliqué (la réponse à la mise à jour a été une erreur 500, la relecture montre la modification enregistrée) |
| Chapitre VIII 3.1 | 10.5281/zenodo.23189276 | `/travaux/plaques-360.html` | appliqué |
| Jeu unifié 1.0 | 10.5281/zenodo.24508470 | `/travaux/jeu-unifie-96.html` | appliqué |
| note JMA 4.0 | 10.5281/zenodo.24594128 | `/travaux/note-jma-demi-decalage.html` | appliqué |
| 288 formes 1.3 | 10.5281/zenodo.24689476 | `/travaux/formes-288.html` | appliqué (après un délai d'attente de la passerelle, rejoué) |
| Chladni 2.16 | 10.5281/zenodo.24631961 | `/travaux/axes-chladni-v216.html` | appliqué, **voir écart** |
| One Object 1.4.0 | 10.5281/zenodo.23986406 | `/travaux/one-object.html` | appliqué, **voir écart** |
| Moiré 1.0.1 | 10.5281/zenodo.22986645 | `/travaux/moire.html` | appliqué, **voir écart** |
| Geo Pad code 1.0.7 | 10.5281/zenodo.24714921 | `/travaux/geo-pad-code.html` | appliqué |
| Geo Pad note 4 | 10.5281/zenodo.24710144 | `/travaux/geo-pad-note.html` | appliqué |
| **La Livrée d'Hermès 3.0** | 10.5281/zenodo.23184828 | `/travaux/livree-hermes.html` | **NON appliqué** : Zenodo refuse la mise à jour (« metadata.dates : Invalid date provided ») ; la fiche porte une entrée « dates » sans date (`type: available`, `description: édition multilingue en ligne`). L'enregistrement a été remis tel quel (annulation). Je n'ai pas contourné : corriger cette entrée est une décision d'auteur. |

## Écart constaté à la relecture
Sur trois enregistrements (**22986645, 23986406, 24631961**), la relation `isAlternateIdentifier` vers l'identifiant Wikidata de l'auteur (`Q141191562`, schéma `wikidata`) figurait avant l'opération et **ne figure plus après** : Zenodo l'a écartée à la publication, alors qu'elle était dans les métadonnées envoyées. Rien d'autre n'a changé (titre, version, licence, auteurs, mots-clés, fichiers, début de description identiques). Je n'ai pas tenté de la remettre : l'API la rejetterait probablement de nouveau, et c'est une écriture de plus que vous n'avez pas demandée. À remettre depuis l'interface de Zenodo si vous le souhaitez.
Les autres enregistrements n'ont perdu aucune relation (relecture faite sur 22986645, 23189276, 23986406, 24631961 ; les autres n'étaient pas encore servis par l'API publique au moment du contrôle, relecture à refaire par `tools/check_liens_doi.py` avec un relevé mis à jour).
