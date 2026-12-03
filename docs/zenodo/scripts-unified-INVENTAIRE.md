# Dépôt « scripts et données » (prompt 347) — inventaire du 3 décembre 2026

**Statut au 3 décembre 2026 (mise à jour en fin de document) : plus aucun script cité n'est absent ; voir la mise à jour.** Texte initial, conservé :

Arrêt demandé par le prompt (§2) : écarts. Six des sept scripts cités par l'article v0.16 sont introuvables ; l'article v0.16 lui-même n'est ni dans le dépôt ni dans les fichiers joints. Rien n'a été copié, écrit ni corrigé ; la fiche (§5) et l'arborescence (§3) ne sont pas préparées. Recherche : `git ls-files` (main c8e752fd0), les 100 fichiers joints à la conversation (zips ouverts), le disque du conteneur. `ZENODO_TOKEN` est absent.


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

## Mise à jour du 3 décembre 2026 (dossiers JMA v0.13 et v0.14, articles v0.16 FR et EN, lettre d'accompagnement)

Les deux dossiers de relecture (`dossier-JMA-unified-patterns-v0.13-fr`, `…v0.14-fr`) contiennent trois des scripts cités, plus d'autres. **Zip 348 reçu : les quatre scripts restants sont là ; plus aucun script cité n'est absent.**

| Script | Statut après lecture des dossiers | Taille | SHA-256 | Exécution (copie hors dépôt, `python3 -I`) |
|---|---|---|---|---|
| `check_six_levels.py` | **trouvé** (identique en v0.13 et v0.14) | 1 299 o | `3a7c00905ddb4b56d81a49934383e0e3c83eef56de74f4cd0bbeb4d8a367ff69` | 0,18 s : `Paires 8 mots 512 grilles distinctes 512 equilibre 48/48/48 et demi-decalage par transposition : tous verifies` ; `Classes sous renommage global 128` |
| `verifier_type_motifs.py` | **trouvé** (idem) | 1 519 o | `a7234e28691857295c1f5991da7cfb515b8753d80dddc7d4735b5169530cf0e7` | 0,77 s : N = 6, 12, 18, 24, 30 vérifiés (100 champs chacun), 4 096 orientations distinctes ; journal identique à `verification-type-motifs.txt` du dossier ; graine 20261203 dans le script |
| `classify_code.py` | trouvé (non cité par l'article) | 3 397 o | `13245783883e219618602187c9dbae5b89c91e34b33a7589974723e6ce227c79` | 1,9 s ; `classification-code-historique.json` identique octet pour octet |
| `appartenance_historique.py` | trouvé (non cité) | 2 681 o | `89f283c6d6b066623edc4da1fa787ed6425bbf120a36ebcb666dece1587b26fc` | module importé par `figures_v014.py` |
| `figures_v014.py` | trouvé : figures 4 et 5 (graine 20261203) | 4 028 o | `a686f6b033b75799e8268b1f5eb58f7f4e2012d14cdf42ec16ff10446762b46a` | `planches-unified-patterns-v0.14.json` et le SVG des huit paramètres identiques octet pour octet ; l'export PNG exige `inkscape`, absent ici |
| `verify_quotients.py` | **trouvé** (zip 348, `article-v0.16/scripts/`) | 2 338 o | `ccf241a883624b013a8a50a1afc2021dae016c3553f339ece0579dd93ca0f1f4` | 0,27 s : grilles distinctes 512 ; classes sous sigma 256 ; sous renommage 128 ; sous Gamma 128 ; intersections de taille 4 × 128 |
| `audit_assemblage.py` | **trouvé** (zip 348) | 1 552 o | `9aac7ec073f8672fd2d684f9490e580006740899135dd4923ef1cc10519661c1` | 0,17 s : 64 classes à quatre phases (taille 4) ; 64 sources à couverture monochrome ; 64 assemblages unifiés ; 16 classes sélectionnées ; `OK : unifié <=> couverture monochrome sur les 256 sources` |
| `correspondance16.py` | **trouvé** (zip 348) | 1 570 o | `298a90a884b6b4469752c455b4227297d5d641e6da004e289781ad1c04a7959c` | 0,17 s : `16 / 16 conformes au tableau` ; mot trouvé = mot annoncé pour chacune des 16 sources (huit mots distincts : 15, 29, 3, 17, 26, 22, 4, 8) |
| `contre_exemple.py` | **trouvé** (zip 348) | 681 o | `0d0aefd20fd5552e9c69bbf7815bcdffa90ce961aa0d3a6cc52b697011d76b20` | 0,14 s : comptes 48/48/48 ; g(p) = V, g(σp) = M ; g(q) = V, g(σq) = V ; 0 permutation compatible sur 6 ; `OK : aucun témoin global` |
| `common.py` (zip 348) | trouvé, module commun des quatre | 1 164 o | `ef8c5e35453fbe718b504c37ddb146ca419b048462aebc3a833e53b21ed9b61b` | importé |

`upload/jeu-unifie-96.json` du dossier a le même contenu JSON que `data/jeu-unifie-96.json` du dépôt (octets différents : mise en forme).

Comparaison avec les nombres du texte (article v0.16), après relance de tous les scripts retrouvés — **aucun écart** :

| Nombre du texte | Script | Sortie |
|---|---|---|
| 8 paires, 512 mots, 512 grilles distinctes, 48/48/48 | `check_six_levels.py` | 8 ; 512 ; 512 ; vérifié |
| 256 classes sous σ | `verify_quotients.py` | 256 |
| 128 classes sous renommage | `check_six_levels.py`, `verify_quotients.py` | 128 ; 128 |
| 128 classes de 4 sous Γ | `verify_quotients.py` | 128 (intersections de taille 4 × 128) |
| 64 compositions de la planche 47, 64 sources à couverture monochrome, 16 classes | `audit_assemblage.py` | 64 ; 64 ; 16 |
| 16 représentants → famille D*, mot n, renommage, 144 cellules | `correspondance16.py` | 16 / 16 |
| source 2, cellules (0,1) et (2,2), six permutations | `contre_exemple.py` | 0 permutation sur 6 |
| N = 6, 12, 18, 24, 30 | `verifier_type_motifs.py` | vérifié |
| 256 sources reconstruites, sommes 111 | `audit_independent.py` | 256 |

Restent sans script identifié : les figures 1, 2, 3 et 6 (seuls les PNG sont dans les dossiers) ; l'export PNG des figures 4 et 5 (`inkscape`).

Dépôt : `article-v0.16/scripts/` contient les quatre scripts, `common.py` et `data/` (`referent_256_v3.json`, `jeu-unifie-96.json`, identiques aux fichiers du dépôt), tels que reçus, sans modification ; leur en-tête porte déjà l'auteur, la licence et la phrase sur l'IA. Les scripts des dossiers v0.14 ne sont pas encore copiés.
