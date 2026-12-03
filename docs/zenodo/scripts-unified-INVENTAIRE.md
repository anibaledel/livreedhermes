# Dépôt « scripts et données » (prompt 347) — inventaire du 3 décembre 2026

**Arrêt demandé par le prompt (§2) : écarts.** Six des sept scripts cités par l'article v0.16 sont introuvables ; l'article v0.16 lui-même n'est ni dans le dépôt ni dans les fichiers joints. Rien n'a été copié, écrit ni corrigé ; la fiche (§5) et l'arborescence (§3) ne sont pas préparées. Recherche : `git ls-files` (main c8e752fd0), les 100 fichiers joints à la conversation (zips ouverts), le disque du conteneur. `ZENODO_TOKEN` est absent.

## Scripts cités par l'article v0.16

| Script cité | Statut | Où |
|---|---|---|
| `check_six_levels.py` | **absent** | — |
| `verify_quotients.py` | **absent** | — |
| `audit_independent.py` | trouvé, hors dépôt | `Ansate-Cross-rev223-fr/verification/` du dossier de relecture joint (a5f9d752…zip) |
| `audit_assemblage.py` | **absent** | — |
| `correspondance16.py` | **absent** | — |
| `contre_exemple.py` | **absent** | — |
| `verifier_type_motifs.py` | **absent** | — |
| scripts des figures 1 à 6 (graine 20261203) | **non identifiés** | `make_figures.py`, `make_figures_fr.py`, `make_apercu.py` du même dossier sont ceux de la « révision 221 » de la croix ansée ; aucun ne contient la graine 20261203 ; ils demandent matplotlib (absent ici). Je ne les ai pas pris pour ceux de l'article v0.16. |
| `jeu-unifie-96.json` | trouvé | `data/jeu-unifie-96.json` |
| `referent_256_v3.json` | trouvé | `data/referent_256_v3.json` (identique octet pour octet à celui du dossier de relecture) |
| CSV/JSON de correspondance (six bits et empreinte de chaque grille) | **non identifié** | `data/corpus-256.json` (256 grilles) existe mais n'est pas dit être celui de l'article |
| `assets/lecture-binaire.js` | trouvé | dépôt |
| `corpus_256.mjs` | trouvé, **relancé sans erreur** | `tools/corpus_256.mjs` |

Pour `corpus_256.mjs` : il s'est relancé ici. Son fichier auxiliaire de numérotation des hexagrammes est `scripts/extract-hexagram-data.js` (`KINGWEN_BY_CHRONO`), dans le dépôt ; il lit aussi `data/referent_360_v3.json`. Il faut garder `tools/` à côté de `data/`, `scripts/` et `assets/`.

Scripts voisins qui existent dans `tools/` sans porter les noms cités (non substitués, à vous de dire s'ils en tiennent lieu) : `verify_six_formes.mjs`, `filtre_unified.py`, `correspondance_motifs.mjs`, `check_jeu_unifie.py`.

## Fichiers trouvés

| Chemin | Taille | Date | SHA-256 | S'exécute |
|---|---|---|---|---|
| `tools/corpus_256.mjs` | 17 535 o | 2026-11-26 | `f2d1b7e31828d4d2db7eb8fecc34c7e6757716d7fa16922bf2566a8f6008b495` | oui |
| `assets/lecture-binaire.js` | 7 852 o | 2026-10-02 | `b64e12e99aee2a75505aa4441c68ea0f48d569ee81c746ac19d234ed8c3a28ba` | (lu par `corpus_256.mjs`) |
| `scripts/extract-hexagram-data.js` | 2 482 o | 2026-10-04 | `ac690566373ced219fbb993f4b05bc956a716f2ef8168af019a55fcbea82ffc6` | (lu par `corpus_256.mjs`) |
| `data/jeu-unifie-96.json` | 153 381 o | 2026-11-24 | `617768c18f7fa07f1ae243975f040100a758cee948e6dd14dd890ac539065878` | donnée |
| `data/referent_256_v3.json` | 483 841 o | 2026-09-12 | `a4e2c53d116d4e951204066c2cbf8d3c9539c244c3c825a093eb5c4d9bd8c6c2` | donnée |
| `data/corpus-256.json` | 423 068 o | 2026-11-20 | `61fc8864de64403710da17b33500b90c872da3872882df0da79e844388ed97aa` | donnée |
| `audit_independent.py` (dossier de relecture) | 8 312 o | — | `b145f63ca1d55e2a94706602a4708713e75397b2dc4f921a91973bcfe4784bbd` | oui |

## Sorties

`node tools/corpus_256.mjs --verifie` :
```
OK    corpus : 256 grilles (4 paires de familles × 64 hexagrammes), 128 paires {motif, négatif}, 64 classes à translation torique près ; 72 sombres / 72 clairs et lecture inversée par le décalage (6, 6) sur 256 …
      SHA-256 61fc8864de64403710da17b33500b90c872da3872882df0da79e844388ed97aa
```
`python3 -I audit_independent.py --reference referent_256_v3.json` (10,7 s, numpy 2.5.3) : `exact_reference_match 256`, `mirror_classes 64`, `mirror_complement_classes 32`, `monochrome_support_sources 64`, ordres de transport vérifiés 6, 18, 30, 42, 54, 66 ; ordre 18 : 524 288 figures, 524 288 témoins, 17 984 régulières, 2 653 profils de degrés, 23 tailles de fibre, Z3 = 992. Comparaison avec `audit-results.json` déposé dans le même dossier : tous les nombres sont identiques ; seule différence, le fichier déposé porte en plus une clé `nonregular_witness` (une figure témoin) que la sortie actuelle du script n'écrit pas.

## Comparaison avec les nombres du texte

Les nombres du prompt (8 paires, 512 mots, 512 grilles distinctes, 48/48/48, 256 classes sous σ, 128 sous renommage, 128 classes de 4 sous Γ, 64 compositions, 16 classes) viennent des scripts absents. Les deux scripts relancés n'en recomptent aucun tel quel : 256 sources en accord avec le référent et 64 classes de miroir (audit), 256 grilles / 128 paires / 64 classes (corpus). Aucune comparaison n'est donc faite ; elle ne peut pas l'être sans les six scripts.

## Scripts des comptes de Unified Patterns v2.19

172 à l'ordre 18 ; 379 920 = 16 × 23 745 à l'ordre 30 ; 3t² − 1 bits libres ; 858 familles de 256 ; certificats : **aucun script du dépôt** (voir `unified-patterns-v2-19/LISEZMOI_statut.md`, branche `depot-unified-v2-19`). Les certificats ne sont pas dans les fichiers joints.
