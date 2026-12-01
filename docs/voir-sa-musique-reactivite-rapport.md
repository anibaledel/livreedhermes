# « Voir sa musique » : rendre la page lisible quand l'image bouge peu (prompt 328)

*Branche `reactivite-voir-sa-musique`, locale, non poussée, rien de publié ni déposé. Aucun sens n'est attribué aux motifs. Le passage son → coques de la note (K ≡ 2 mod 8) n'est pas touché.*

## Ce qui a changé

| Pièce | Ce qui change |
|:---|:---|
| `tools/voir_sa_musique_simulation.mjs` | Les scripts du diagnostic du 1er décembre (`sim.mjs`, `att.mjs`, `chain.mjs`) réunis en un module : les sept morceaux décodés par ffmpeg (30 s, mono, 44 100 Hz), le moteur rejoué sans navigateur. |
| `tools/check_reactivite_voir_sa_musique.mjs`, `data/voir-sa-musique-reactivite.json` | Test de non-régression : sur chaque morceau à 0, −30, −50 et −60 dB, au moins la moitié (arrondie à l'entier inférieur) des changements de motif mesurés en 30 s ; le silence réel reste du silence ; les fonctions nouvelles du moteur. `--ecrit` remesure, `--essai` vérifie qu'un moteur faussé est refusé. Ajouté à `check-musique-chladni.yml` (job « moteur »). |
| `assets/musique-chladni-moteur.js` | Seuil de silence relatif (jamais sous `SEUIL_ENERGIE` = 1e-4), gain automatique `creerGainAuto`, réactivité `reglagesDeReactivite`, mode VJ (`REGLAGES_VJ`, `creerLimiteur`, `creerCoucheContinue`), plafond de changements par seconde du pilote. Les réglages d'origine restent ceux par défaut. |
| `assets/musique-chladni-ui.js` | Ligne d'état toujours visible ; gain du micro et gain automatique (branche d'analyse seulement) ; curseur « Réactivité » et préréglage « Micro » ; curseurs d'attaque grisés en mode image ; « Animer la figure » sans le ×3 et mémorisé ; mode VJ avec avertissement. |
| `assets/musique-chladni-textes.js` | 26 textes nouveaux en fr, en, es, th, zh, ru, pt. Hindi, allemand, italien et japonais retombent sur le français (circuit habituel). |
| `tools/mesure_latence_voir_sa_musique.mjs` | Délai entre le début d'une note et la décision du moteur (voir plus bas, avec ses limites). |
| `scripts/build-versions-modules.mjs` | Relancé : les `?v=` des imports et des 11 pages suivent le contenu des modules. |

## Reproduire (étape 1) et un écart avec le diagnostic

Avec les sept morceaux, le mode image change de motif 50 à 79 fois en 30 s à niveau normal : le moteur est réactif, comme le disait le diagnostic.
Le script du diagnostic normalisait « pleine échelle = 0 dB » avec une fenêtre de Hann ; l'analyseur WebAudio applique une fenêtre de Blackman et divise par N, ce qui place un sinus de pleine échelle vers −13,5 dB. `tools/voir_sa_musique_simulation.mjs` suit WebAudio. **Conséquence : le seuil de silence absolu 1e-4 ne fige pas l'image à −70 dB mais dès −60 dB d'atténuation du morceau** (mesuré : normal à 0 et −30 dB, 3 à 36 changements à −50 dB, aucun à −60 dB). Le constat du diagnostic (cause b) est confirmé, avec ce décalage de niveau de 13 dB.

## Mesures avant / après (étapes 1 et 3)

Changements de motif **par minute** (le double des 30 s mesurées), mode image. « Avant » : l'entrée directe, comme aujourd'hui (gain 1, seuil absolu). « Après » : le micro avec le gain automatique et le seuil relatif au bruit de fond (c'est ce que l'on active pour un micro ; les fichiers et les morceaux gardent le gain 1).

| Morceau | 0 dB avant | 0 dB après | −30 dB avant | −30 dB après | −50 dB avant | −50 dB après | −60 dB avant | −60 dB après |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| j1 | 144 | 144 | 144 | 144 | 52 | 138 | **0** | 130 |
| j2 | 102 | 102 | 102 | 102 | 40 | 98 | **0** | 94 |
| j3 | 114 | 114 | 112 | 112 | 72 | 108 | **0** | 102 |
| j4 | 124 | 124 | 124 | 124 | 52 | 116 | **0** | 108 |
| j5 | 100 | 100 | 100 | 98 | 6 | 92 | **0** | 88 |
| j6 | 158 | 158 | 158 | 158 | 62 | 148 | **0** | 144 |
| j7 | 118 | 118 | 118 | 118 | 34 | 100 | **0** | 102 |

Le silence réel reste du silence : un bruit blanc de −90, −80, −70 et −60 dBFS ne fait changer le motif **aucune fois** en 30 s, avec le gain automatique (sans lui non plus). Un bruit à −50 dBFS, qui change 69 fois le motif sans gain automatique, est appris comme bruit de fond (5 changements en 30 s, tous avant la fin de l'apprentissage). Trois secondes de bruit à −90 dBFS puis j1 à −60 dB : 63 changements avec le gain automatique, 0 sans.

## Latence (étape 6a), avec ses limites

`tools/mesure_latence_voir_sa_musique.mjs` : un signal synthétique (silence numérique puis un accord de deux modes à −20 dBFS, début connu) traverse les mêmes étapes que la page. **Mesure du moteur seul, sans navigateur** : le délai rendu est celui de l'analyse, plus une image d'écran (16,7 ms à 60 Hz) estimée jusqu'au premier pixel. La latence d'entrée de la carte son et du navigateur n'est pas mesurée ici (de 10 à plus de 100 ms selon l'appareil) ; la mesure de bout en bout reste à faire sur l'appareil visé.

| Cas | Décision du moteur | Premier pixel (estimé) |
|:---|---:|---:|
| image, réglages du site | 38 ms | ≈ 55 ms |
| image, mode VJ | 38 ms | ≈ 55 ms |
| rythme (à chaque attaque), réglages du site | 104 ms | ≈ 121 ms |
| rythme, mode VJ | 104 ms | ≈ 121 ms |
| couche continue du mode VJ | 5 ms | ≈ 22 ms |

L'objectif du prompt (sous 100 ms) est atteint par le mode image et par la couche continue ; **les modes à attaque restent à environ 104 ms de décision (≈ 121 ms jusqu'au pixel)** : l'attaque est annoncée deux images (66 ms) après son pic, sur un analyseur de 2 048 points. Le raccourcir demanderait d'annoncer l'attaque sans attendre le maximum local à ±2 images, ce qui ajoute des fausses attaques : non fait, à décider.

## L'affichage d'état (étape 2)

Une ligne repliable, ouverte par défaut, sous le nom du motif : source active ou non, contexte audio (en marche, suspendu, interrompu, fermé, pas encore créé), page visible ou masquée, niveau d'entrée (barre en dB, de −100 à −20), « son trop faible, rapprochez le micro » sous le seuil, attaques détectées (compteur et point qui s'allume 120 ms ; le point ne clignote pas sous « réduire les changements rapides » ni sous `prefers-reduced-motion`), « animation arrêtée » avec le bouton « Animer la figure » entouré d'un cadre doré tant que la figure est arrêtée.

## Le niveau d'entrée (étape 3)

- Le curseur « Gain du micro » (−20 à +40 dB) et le gain automatique agissent sur une branche d'analyse ajoutée dans le graphe WebAudio (`gainAnalyse`, entre l'entrée et les deux analyseurs) : ce que l'on entend et ce que l'on enregistre ne changent pas. Ils ne s'appliquent qu'au micro et aux entrées audio.
- Le gain automatique apprend le bruit de fond sur les deux premières secondes **s'il est stationnaire** (coefficient de variation < 0,12 : 0,05 à 0,10 mesuré sur un bruit blanc ou un ronflement, 0,14 à 0,31 sur les sept morceaux) **et faible** (norme native < 1e-3). Un son fort et continu, ou la musique, n'est jamais pris pour du bruit. Le seuil de silence devient 3 fois ce bruit de fond (après gain) ; il ne descend jamais sous 1e-4. Le gain monte de 5 % par image au plus, jusqu'à +60 dB, et ne bouge pas pendant l'apprentissage.
- Limite : un son très faible et parfaitement stationnaire (un bourdonnement sous −50 dBFS environ) est pris pour du bruit de fond. Une musique jouée dès la première seconde dans un micro très faible est apprise comme du son (pas de bruit de fond) : seul le plancher absolu s'applique, avec le gain.

## « Animer la figure » (étape 4)

Après un clic explicite, la figure bouge à vitesse normale : le ×3 du fondu et de la tenue ne vient plus que de la case « Réduire les changements rapides » **cochée par l'utilisateur**. Avant, `S.calme` valait la préférence du système et le ×3 restait après le clic. La case n'est jamais cochée à la place de l'utilisateur (elle l'était par défaut sous `prefers-reduced-motion`). Le clic (`vm-animer`) et la case (`vm-calme`) sont mémorisés dans `localStorage`, avec `try/catch` : sans stockage, la page marche et le choix ne se garde pas. La préférence du système reste respectée par défaut : la figure est fixe tant que l'utilisateur n'a pas cliqué.

## Réactivité et curseur d'attaque (étape 5)

- En mode image, les curseurs « Seuil des attaques » et « Intervalle minimal » sont grisés avec la phrase « Sert aux modes rythme, chemin, octaves ». Cela confirme la cause (c) : à 0,45 puis 0,15 le curseur change peu (44–52 puis 47–55 attaques en 30 s, mesuré par le diagnostic) et n'agit pas sur le mode image.
- « Réactivité » (0 à 1) règle ensemble l'hystérésis (0,12 → 0,07 → 0,02), la tenue minimale (14 → 8 → 3 images) et le lissage (0,3 → 0,45 → 0,7) ; 0,5 est le réglage d'origine. Préréglages : « Normal » (0,5) et « Micro » (0,8).

## Le mode VJ (étape 6)

- **En bêta (prompt 329).** Tant que les flashs de luminance (WCAG) ne sont pas mesurés sur le rendu complet et que WebKit n'est pas testé, le libellé du mode porte « bêta » dans les onze langues de l'appli (`vj` : « Mode VJ (bêta) », « VJ mode (beta) », etc. ; hindi, allemand, italien et japonais ont cette seule clé en plus). `check_musique_webkit.mjs` n'a pas pu tourner ici : le WebKit de Playwright n'est pas installé dans cette session.
- **Choix explicite seulement.** Il n'est jamais actif par défaut. À la première activation, un avertissement photosensible s'affiche d'abord (et reste mémorisé une fois « J'ai compris » cliqué).
- **Préférence du système.** Tant que le système demande moins de mouvement et que la figure est arrêtée, la case est désactivée avec sa raison ; elle ne contourne jamais la préférence en silence. Si la préférence apparaît pendant le mode VJ, il s'arrête.
- **Réglages** (`REGLAGES_VJ`) : intervalle minimal entre attaques 0,12 s (le curseur descend jusqu'à 0,12 s), hystérésis 0,03, tenue 3 images, fondu 0,12 s, lissage 0,7. La fenêtre des attaques est déjà de 2 048 points dans la page ; rien à changer.
- **Couche continue** : à chaque image, échelle (1 à 1,06), rotation (±0,06 rad), teinte et luminosité qui suivent les graves et les aigus ; l'image est agrandie de 8 % pour que la rotation ne laisse pas de coin vide. L'impulsion de luminosité vient des graves, plafonnée à 20 % d'opacité et à 3 impulsions par seconde. La teinte utilise `ctx.filter` quand le navigateur le propose (pas Safari : la teinte n'y bouge pas, les autres grandeurs oui).
- **Plafond photosensible** : en plein écran et en projection, au plus 3 changements de motif par seconde (plafond appliqué au pilote) et 3 impulsions de luminosité par seconde. Hors plein écran, les changements suivent l'intervalle minimal choisi (au plus ~8 par seconde à 0,12 s). Les trois flashs par seconde sont une règle de WCAG sur les flashs généraux ; je n'ai pas mesuré les flashs de luminance relatifs du rendu complet (voir « Ce qui reste »).

## Ce qui reste à faire ou à décider

1. **Latence de bout en bout** sur l'appareil visé (carte son, navigateur, écran) : non mesurable ici.
2. **Attaques sous 100 ms** : à environ 104 ms de décision aujourd'hui (voir plus haut).
3. **Mesure photosensible du mode VJ** : `tools/check_pavane_photosensible.mjs` est celui du site pour les trois modes ; le mode VJ et sa couche continue n'y sont pas, je n'ai pas fait la mesure WCAG des flashs de luminance sur le rendu.
4. **Contrôles qui ouvrent un navigateur** : voir la section « Contrôles » ci-dessous pour ce qui a tourné.
5. **Hindi, allemand, italien, japonais** : les 26 textes nouveaux retombent sur le français tant qu'ils ne sont pas traduits.

## Textes à faire relire

Voir `docs/i18n/i18n_todo_voir-sa-musique-reactivite.md` : **thaï** et **espagnol** en priorité (les traductions des 26 textes sont de moi, non relues) ; chinois, russe, portugais et anglais à relire aussi ; hindi, allemand, italien, japonais à faire.

## Contrôles

Passent sur la branche : `check_musique_chladni.mjs local` (la page dans Chromium, vrai morceau et faux micro : exit 0), `check_reactivite_voir_sa_musique.mjs` et `--essai`, `verify_musique_chladni.mjs`, `check_pavane_moteur.mjs`, `check_pavane_photosensible.mjs` (63 contrôles), `check_musique_statique.mjs` (11 pages), `build-versions-modules.mjs --verifie`, `build-header.js --verifie`, `check_jsonld.mjs`, `check_descriptions_pages.mjs`, `check_liens.mjs`, `check_csp.mjs`, `check_accueils.mjs`, `check_doi_licences.mjs`, `index_codes.mjs --verifie`, `build-travaux.js --verifie`, `check_doi_perimes.mjs`.

Deux contrôles existants ont dû être adaptés :
- **`tools/check_musique_chladni.mjs`** : l'ordre de tabulation attendu en mode Simple (`vmSource, vmAvertLien, vmPleinBtn, vmPlus`) a échoué, parce que la ligne d'état demandée à l'étape 2 (repliable, toujours visible) ajoute un arrêt, son titre `vmEtatTitre`, entre le nom du motif et « Plein écran ». L'écart est voulu ; l'attendu est devenu `vmSource, vmAvertLien, vmEtatTitre, vmPleinBtn, vmPlus` (5 Tab au lieu de 4). À confirmer par Anibal : la page Simple compte maintenant un arrêt de plus.
- **`tools/registre.json`** : trois entrées ajoutées pour les trois outils nouveaux (`tools/registre_outils.mjs --verifie` échoue sinon). Ce contrôle échoue déjà avant la branche (48 écarts, dont `ortools` absent et `tools/zenodo_instantane.py`) ; la branche n'en ajoute aucun.

`data/codes.json` a été régénéré par `tools/index_codes.mjs` (scripts nouveaux et fichiers de CI modifiés). Les 11 pages `*/see-your-music/` et `musique-chladni.html` ne changent que par leur `?v=` (une ligne chacune) et, pour `musique-chladni.html`, la feuille de style de la ligne d'état.

Non lancés ici : `check_musique_webkit.mjs` (WebKit) et les contrôles qui demandent un navigateur autre que Chromium.
