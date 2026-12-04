#!/bin/bash
# SPDX-License-Identifier: AGPL-3.0-only
# © Anibal Edelberto Amiot — 3 déc. 2026 (version 1.0) ; 4 déc. 2026 (version 1.1 : calculs de article-v0.20/calculs)
# Écrit à la demande de l'auteur ; l'IA n'est ni auteur ni co-auteur.
#
# run_all.sh — relance tous les scripts du dépôt et compare leur sortie aux nombres de l'article v0.16.
# Chaque ligne affiche OK, ÉCART (le nombre attendu n'est pas sorti) ou NON RELANCÉ (une pièce manque : dite).
# Les scripts tournent dans une copie jetable : rien n'est écrit dans ce dossier.
# Usage : bash run_all.sh [dossier des données de Chladni v2.16]   (pour classify_code.py ; DOI 10.5281/zenodo.24631961)
# Exige : python3 avec numpy ; node 18 ou plus. Sans `inkscape`, l'export PNG des figures 4 et 5 n'est pas fait (dit plus bas).
set -u
ICI="$(cd "$(dirname "$0")" && pwd)"
T="$(mktemp -d)"; cp -r "$ICI/article-v0.16" "$T/"; cp -r "$ICI/article-v0.20" "$T/"; cd "$T/article-v0.16"
CHLADNI="${1:-}"
ok=0; ecart=0; non=0
verifie() {  # verifie "nom" "sortie" "attendu 1" "attendu 2" ...
  local nom="$1" sortie="$2"; shift 2; local manque=""
  for a in "$@"; do grep -qF -- "$a" <<<"$sortie" || manque="$manque [$a]"; done
  if [ -z "$manque" ]; then echo "OK        $nom"; ok=$((ok+1)); else echo "ÉCART     $nom : attendu absent :$manque"; ecart=$((ecart+1)); fi
}
identique() {  # identique "nom" fichier_obtenu fichier_livré
  if cmp -s "$2" "$3"; then echo "OK        $1 (octet pour octet)"; ok=$((ok+1)); else echo "ÉCART     $1 : diffère du fichier livré"; ecart=$((ecart+1)); fi
}
cd scripts
verifie "verify_quotients.py : 512 grilles, 256 classes sous σ, 128 sous renommage, 128 sous Γ" "$(python3 verify_quotients.py 2>&1)" "grilles distinctes 512" "classes sous sigma 256" "classes sous renommage 128" "classes sous Gamma 128" "tailles des intersections [4] x 128"
verifie "audit_assemblage.py : 64 classes à quatre phases, 64 sources monochromes, 16 classes" "$(python3 audit_assemblage.py 2>&1)" "classes à quatre phases 64" "sources à couverture monochrome 64" "classes sélectionnées 16" "OK : unifié <=> couverture monochrome"
verifie "correspondance16.py : 16 représentants" "$(python3 correspondance16.py 2>&1)" "16 / 16 conformes au tableau"
verifie "contre_exemple.py : source 2, aucune permutation globale" "$(python3 contre_exemple.py 2>&1)" "permutations compatibles (sur 6) : 0" "OK : aucun témoin global"
cd ../dossier-v0.14
verifie "check_six_levels.py : 8 paires, 512 mots, 512 grilles, 48/48/48, 128 classes" "$(python3 check_six_levels.py 2>&1)" "Paires 8 mots 512 grilles distinctes 512 equilibre 48/48/48" "Classes sous renommage global 128"
cp verification-type-motifs.txt /tmp/vtm_livre.$$; rm verification-type-motifs.txt
python3 verifier_type_motifs.py >/dev/null 2>&1; identique "verifier_type_motifs.py : N = 6, 12, 18, 24, 30 (graine 20261203)" verification-type-motifs.txt /tmp/vtm_livre.$$; rm -f /tmp/vtm_livre.$$
if [ -n "$CHLADNI" ] && [ -f "$CHLADNI/axes-chladni-v2.16/supplement-quatre-axes/verification/rb/four_axes_all.json" ]; then
  mkdir -p chladni216; cp -r "$CHLADNI/axes-chladni-v2.16" chladni216/
  cp classification-code-historique.json /tmp/cch_livre.$$; rm classification-code-historique.json
  python3 classify_code.py >/dev/null 2>&1; identique "classify_code.py : classification du corpus historique" classification-code-historique.json /tmp/cch_livre.$$; rm -f /tmp/cch_livre.$$
else
  echo "NON RELANCÉ classify_code.py : exige les données de Chladni v2.16 (argument 1 ; DOI 10.5281/zenodo.24631961)"; non=$((non+1))
fi
mkdir -p shim; printf '#!/bin/sh\nexit 0\n' > shim/inkscape; chmod +x shim/inkscape
for f in planches-unified-patterns-v0.14.json figure-comparaison-trois-motifs.svg figure-huit-parametres.svg; do cp $f /tmp/liv_$f.$$; rm $f; done
if command -v inkscape >/dev/null 2>&1; then python3 figures_v014.py >/dev/null 2>&1; else PATH="$PWD/shim:$PATH" python3 figures_v014.py >/dev/null 2>&1; fi
for f in planches-unified-patterns-v0.14.json figure-comparaison-trois-motifs.svg figure-huit-parametres.svg; do identique "figures_v014.py : $f" $f /tmp/liv_$f.$$; rm -f /tmp/liv_$f.$$; done
command -v inkscape >/dev/null 2>&1 || { echo "NON RELANCÉ figures_v014.py : export PNG des figures 4 et 5 (inkscape absent) ; SVG et JSON reproduits ci-dessus"; non=$((non+1)); }
cd ../audit_independent
verifie "audit_independent.py : 256 sources, 64 classes de miroir, ordre 18" "$(python3 audit_independent.py --reference referent_256_v3.json 2>&1)" '"exact_reference_match": 256' '"mirror_classes": 64' '"monochrome_support_sources": 64' '"witnesses_checked": 524288'
cd ../corpus_256
if command -v node >/dev/null 2>&1; then verifie "corpus_256.mjs --verifie : 256 grilles, 128 paires, 64 classes" "$(node tools/corpus_256.mjs --verifie 2>&1)" "OK    corpus : 256 grilles" "128 paires" "64 classes"; else echo "NON RELANCÉ corpus_256.mjs : node absent"; non=$((non+1)); fi
cd ../../article-v0.20/calculs
verifie "burnside_translations.py : N = 6 et N = 12, classes à translation près, rang du corpus" "$(python3 burnside_translations.py ../../article-v0.16/dossier-v0.14 2>&1)" "N=6 : classes à translation près, pour une teinte fixe : 2112528" "N=12 : classes à translation près, pour une teinte fixe : 15540275806806461722528378006720" "classes de translation occupées par teinte fixe : {2: 64, 1: 64} ; au total 128"
if command -v gcc >/dev/null 2>&1; then
  gcc -O2 -fopenmp -o "$T/enumerer_N6" enumerer_N6_translations.c 2>/dev/null || gcc -O2 -o "$T/enumerer_N6" enumerer_N6_translations.c
  verifie "enumerer_N6_translations.c : 76 038 144 champs, classes sous les 36 translations" "$("$T/enumerer_N6" 2>&1)" "énumérés (teinte fixe 2) : 76038144" "classes sous les 36 translations : 2112528"
else echo "NON RELANCÉ enumerer_N6_translations.c : exige gcc"; non=$((non+1)); fi
verifie "distances_champs.py : distance de Hamming au plus proche des 512 grilles (graine 359, numpy 2)" "$(python3 distances_champs.py ../../article-v0.16/dossier-v0.14 2>&1)" "support S, teinte fixe 1 : n = 100000, min 12, médiane 30, max 44" "support S, teinte fixe 2 : n = 100000, min 12, médiane 30, max 44" "support aléatoire (teinte fixe 1 ou 2) : n = 100000, min 50, médiane 82, max 91"
verifie "quatre_miroirs.py : champs invariants par H, V, D, A" "$(python3 quatre_miroirs.py ../../article-v0.16/dossier-v0.14 2>&1)" "H+V+D+A  champs invariants : 64  (6 composantes)  ; grilles du corpus invariantes : 128 sur 512" "H        champs invariants : 16777216  (24 composantes)  ; grilles du corpus invariantes : 256 sur 512"
if command -v node >/dev/null 2>&1; then
  RB="$T/article-v0.16/dossier-v0.14/chladni216/axes-chladni-v2.16/supplement-quatre-axes/verification/rb"
  if [ -n "$CHLADNI" ] && [ -f "$RB/perfect_flags.json" ]; then
    verifie "indicateurs_bicolores.mjs : candidats et indicateurs régénérés, comparés à Chladni v2.16" "$(node indicateurs_bicolores.mjs "$RB" 2>&1)" "between : 7104 candidats" "parfaites : 576" "centre : 69888 candidats" "parfaites : 6400" "OK : candidats et indicateurs identiques"
  else
    verifie "indicateurs_bicolores.mjs : candidats et indicateurs régénérés (sans comparaison)" "$(node indicateurs_bicolores.mjs 2>&1)" "between : 7104 candidats" "parfaites : 576" "centre : 69888 candidats" "parfaites : 6400"
    echo "NON RELANCÉ comparaison de indicateurs_bicolores.mjs : exige les données de Chladni v2.16 (argument 1)"; non=$((non+1))
  fi
else echo "NON RELANCÉ indicateurs_bicolores.mjs : exige node"; non=$((non+1)); fi
echo
echo "Comptes sans script (voir LISEZMOI_statut.md) : 172 ; 379 920 = 16 × 23 745 ; 3t² − 1 ; 858 familles de 256 ; certificats ; figures 1, 2, 3 et 6."
echo "Résultat : $ok OK, $ecart ÉCART, $non NON RELANCÉ."
rm -rf "$T"
[ "$ecart" -eq 0 ] && echo "OK : tout ce qui a été relancé concorde avec le texte." || { echo "ÉCART : voir les lignes ÉCART ci-dessus."; exit 1; }
