# Fiche Zenodo — « Scripts and data for “From Ansate Crosses to Unified Patterns” (v0.16) and Unified Patterns v2.19 » (prompt 347)

**Statut : brouillon créé le 3 déc. 2026, non publié au moment de cette ligne.** Brouillon Zenodo n° 24789029 (https://zenodo.org/deposit/24789029), DOI réservé 10.5281/zenodo.24789029, fichier `scripts-unified-v1.0.zip` (598 171 octets, MD5 Zenodo `4c2c1f8acfba8a344cd8bba2b7085e38`, SHA-256 ci-dessous), métadonnées relues par l'API et conformes à cette fiche (Zenodo remplace `<hr>` par un saut de ligne, met des guillemets droits dans le titre et affiche la licence AGPL-3.0 sous son ancien identifiant `apgl-v3`). Le jeton est un secret réseau de l'environnement, jamais écrit ici. Ce dépôt est indépendant du prompt 340 (dépôt des textes v2.19) et ne touche pas à son brouillon.

## Fichiers à téléverser
Le dossier `docs/zenodo/scripts-unified/` (43 fichiers : scripts, données, figures, `LISEZMOI.md`, `LISEZMOI_statut.md`, `requirements.txt`, `LICENSE`, `run_all.sh`, `SHA256SUMS.txt`), soit environ 3,4 Mo, en une archive unique : `scripts-unified-v1.0.zip` (598 171 octets, SHA-256 `363e380bf25dc88c56f6034de64b342aa4024a8f0ae4a384d2acd54bb974affb`, 43 fichiers sous `scripts-unified-v1.0/`, intégrité vérifiée, `SHA256SUMS.txt` et `run_all.sh` relancés après extraction). L'archive n'est pas dans le dépôt (binaire) ; elle se refait depuis ce dossier. Empreintes : `docs/zenodo/scripts-unified/SHA256SUMS.txt`. `run_all.sh` : 12 OK, 0 écart avec les données Chladni v2.16 (11 OK, 1 non relancé sans elles), relancé le 3 déc. 2026.

## Métadonnées
- **Type** : Logiciel (software).
- **Titre** : Scripts and data for “From Ansate Crosses to Unified Patterns” (v0.16) and Unified Patterns v2.19
- **Version** : 1.0 — **date** : jour du dépôt.
- **Auteur** : Amiot, Anibal Edelberto — ORCID 0009-0002-6414-9448 — affiliation : `indepedent researcher` (orthographe voulue).
- **Langues** : anglais, français.
- **Licence** : AGPL-3.0-only (code). Zenodo n'en accepte qu'une par dépôt : mettre AGPL-3.0-only et laisser la phrase de la description (données CC BY-NC 4.0, textes CC BY 4.0).
- **Mots-clés** : unified patterns ; half-shift ; colour symmetry ; ansate cross ; magic squares of order 6 ; three-colour 12×12 grids ; level sets ; reproducibility
- **Identifiants liés** (relation « references » pour tous ; à changer là où l'auteur le veut) :
  - 10.5281/zenodo.22722485 — le livre
  - 10.5281/zenodo.22862110 — note JMA, scripts
  - 10.5281/zenodo.24508469 — jeu unifié
  - 10.5281/zenodo.24594284 — 288 formes
  - 10.5281/zenodo.22866061 — croix ansée
  - 10.5281/zenodo.24631961 — Chladni v2.16 (données lues par `classify_code.py`)
  - 10.5281/zenodo.23189276 — chapitre VIII
- **« is supplement to » vers le DOI de Unified Patterns v2.19** : **champ laissé vide** — le dépôt du prompt 340 n'est pas publié, il n'y a pas de DOI. À ajouter après sa publication.

## Description (HTML à coller)
```html
<p><strong>English.</strong> Scripts and data that reproduce the counts quoted in the article &ldquo;From Ansate Crosses to Unified Patterns: Construction, half-shift criterion and six-level generation&rdquo; (v0.16) and in Unified Patterns v2.19: the 512 grids of the six-level grammar, their 256 classes under the half-shift, 128 under renaming of tints and 128 classes of four under the group &Gamma;; the 64 compositions, the 64 sources with monochrome antipodal cover and the 16 selected classes; the correspondence of the sixteen representatives; the counter-example of source 2; the motif types for N = 6 to 30; the 256 reference sources; the 256-grid reference corpus. <code>run_all.sh</code> reruns them and prints OK or the discrepancy.</p>
<p>The counts that no script reproduces are listed in LISEZMOI_statut.md (the counts of Unified Patterns v2.19 at orders 18 and 30, the certificates, and the PNG figures 1, 2, 3 and 6).</p>
<p><strong>Provenance.</strong> The definitions, objects and questions are those of Anibal Amiot.</p>
<p><strong>Use of AI (declaration of the author; the French wording is the reference).</strong> Claude (Anthropic) et GPT-6.2 Sol (OpenAI) ont été utilisés pour la rédaction, les énumérations, la vérification de preuves et les scripts ; l'auteur est responsable du contenu. Aucun outil n'est auteur ni co-auteur.<br>
<em>English translation:</em> Claude (Anthropic) and GPT-6.2 Sol (OpenAI) were used for drafting, enumerations, verification of proofs and scripts; the author is responsible for the content. No tool is an author or co-author.</p>
<p><strong>Licences.</strong> Code: AGPL-3.0-only. Data: CC BY-NC 4.0. Texts: CC BY 4.0. Zenodo records one licence per deposit; this one is recorded as AGPL-3.0-only.</p>
<hr>
<p><strong>Français.</strong> Scripts et données qui reproduisent les comptes cités par l'article &laquo; From Ansate Crosses to Unified Patterns &raquo; (v0.16) et par Unified Patterns v2.19 : les 512 grilles de la grammaire à six niveaux, leurs 256 classes sous le demi-décalage, 128 sous renommage des teintes et 128 classes de 4 sous le groupe &Gamma; ; les 64 compositions, les 64 sources à couverture antipodale monochrome et les 16 classes sélectionnées ; la correspondance des seize représentants ; le contre-exemple de la source 2 ; les types de motifs pour N = 6 à 30 ; les 256 sources de référence ; le corpus de référence de 256 grilles. <code>run_all.sh</code> les relance et affiche OK ou l'écart.</p>
<p>Les comptes non reproduits par un script sont listés dans LISEZMOI_statut.md (les comptes de Unified Patterns v2.19 aux ordres 18 et 30, les certificats, et les figures 1, 2, 3 et 6 en PNG).</p>
<p><strong>Provenance.</strong> Les définitions, objets et questions sont d'Anibal Amiot.</p>
<p><strong>Usage de l'IA.</strong> Claude (Anthropic) et GPT-6.2 Sol (OpenAI) ont été utilisés pour la rédaction, les énumérations, la vérification de preuves et les scripts ; l'auteur est responsable du contenu. Aucun outil n'est auteur ni co-auteur.</p>
<p><strong>Licences.</strong> Code : AGPL-3.0-only. Données : CC BY-NC 4.0. Textes : CC BY 4.0. Zenodo ne retient qu'une licence par dépôt ; celui-ci est enregistré en AGPL-3.0-only.</p>
<p><strong>Auteur.</strong> Anibal Edelberto Amiot &mdash; ORCID 0009-0002-6414-9448 &mdash; <a href="https://anibal-amiot.com/">anibal-amiot.com</a>.</p>
```

## Avant de publier (rien n'est fait tant que l'auteur n'a pas écrit « publie »)
1. Valider l'arborescence (`LISEZMOI.md`) et cette fiche.
2. Valider le diff de `CLAUDE.md` (exception limitée à la formule sur l'IA) : la formule ne figure que dans cette fiche.
3. Confirmer la correspondance numéro ↔ fichier des figures 1, 2, 3 et 6 (`LISEZMOI_statut.md`).
4. Après « publie » : DOI de version et de concept dans `data/travaux.json` et `docs/zenodo/scripts-unified-DEPOSE.md` ; page de provenance, `/pour-les-agents.html`, `llms.txt`, IndexNow ; DOI à insérer dans la référence [12] de l'article v0.16 (l'auteur met l'article à jour lui-même).
