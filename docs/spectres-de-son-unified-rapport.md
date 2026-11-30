# Spectres de son et critère « unified » (prompt 327)

Branche `claude/triskele-cubes` : rien sur `main`, rien de publié ni déposé. Aucun fichier son d'Anibal n'a été utilisé ni inventé ; aucun sens n'est attribué aux sons ni aux motifs. Script : `tools/spectres_de_son_unified.py` (`--verifie` recompare à `docs/spectres-de-son-unified-sortie.txt`, 201 lignes, environ 95 s). Il réutilise `tools/spectre_d_abord.py` (326) pour les spectres de référence.

## Le passage son → coques (écrit avant tout calcul)
- **Loi** (note Chladni v2.16, §4.4, §4.17, §4.26) : f_K = 128·√K Hz (acoustique), variante f_K = 64·K Hz (plaque) ; K = m² + n² de la DCT-II 12×12, donc 1 ≤ K ≤ 242 (de 128 à 1 991 Hz en acoustique, de 64 à 15 488 Hz en plaque).
- **Règle** : un partiel (f, énergie p) est ramené à la coque K* qui minimise l'écart en cents |1200·log₂(f / f_K*)| parmi les entiers voisins de K_f = (f/128)² (resp. f/64), si cet écart est **≤ τ = ±25 cents**. Sinon l'énergie est comptée à part : « hors grille » (en dessous de f₁ ou au-dessus de f₂₄₂ sans coque à ±τ) ou « hors tolérance » (dans la plage, loin de toute coque). Rien n'est jeté. Un spectre de signal = les bins de la FFT (Hann, sans le continu), p = |X|².
- **Pourquoi 25 cents** : un quart de ton ; couvre l'écart entre tempérament égal et justesse pour la quinte (2 cents) et les tierces (14 et 16 cents), pas la septième harmonique (31 cents) ; au-dessus de la sensibilité de hauteur (5 à 10 cents).
- **Limite, dite d'emblée** : l'écart entre deux coques voisines est 865/K cents. Il passe sous 2τ à K ≥ 18 et sous τ à K ≥ 35 : au-delà, toute fréquence trouve une coque à ±25 cents et l'affectation n'est plus sélective. D'où un **contrôle nul** : le même spectre transposé par les 23 rapports 2^((2j+1)/48), j = 0..22, avec la même règle. (La transposition d'un demi-octave exact, √2, envoie K sur 2K et conserve les classes : elle est écartée ; mon premier contrôle l'avait gardée et rendait « 100 % » à tort.) Un taux n'est dit sélectif que s'il dépasse le maximum du contrôle d'au moins 10 points.
- **Critère « unified » côté son** (prompt 326) : partie fixe sur K ≡ 0 (mod 8), partie contraste sur K ≡ 2 ou 4 (mod 8), sans coque commune. **Taux** = énergie sur K ≡ 0, 2, 4 (mod 8) / énergie ramenée aux coques ou hors tolérance dans la plage de la grille ; l'énergie hors grille est donnée à part. **Seuil net : taux ≥ 95 %.** Les fuites spectrales de la fenêtre (< 0,1 % de l'énergie ramenée) ne sont pas des coques.
- **Passage existant du site** : `bandesDuSon` (`assets/musique-chladni-moteur.js`, `fref = 220`, f = fref·√K/2) n'est pas repris tel quel : ses cercles sont les K du **tore** (DFT, K_dct = 4·K_DFT, ancre 220 Hz à K_DFT = 4), il prend le maximum de trois cases en amplitude avec une compensation de pente et un seuil de silence, et il perd les coques K ≡ 2 (mod 8) (K_DFT non entier). Pour les sons du site, j'ai ajouté la loi « site220 » : f_K = 110·√K Hz.

## Sources utilisées (liste exacte)
(a) les dix sonifications additives de la note (§4.26, classes 9, 24, 36, 68, 72 en modèles acoustique et plaque), copiées de `preuves/etude56/audio/` du dépôt 10.5281/zenodo.24631961 dans `data/chladni-v2.16/audio56/` (empreintes du PCM conformes au manifeste, 10 sur 10) ; FFT d'une seconde. (b) 29 accords synthétiques sur f0 = 256 Hz (K = 4, ancre de la loi), puis sur f0 = 220 Hz : l'unisson, 14 dyades p/q (1 < p/q ≤ 2, p ≤ 9, q ≤ 8), 8 triades, 6 tétrades, harmoniques entières n·f d'amplitude 1/n jusqu'à 16 kHz. (c) les sept MP3 du site (`assets/musiques-chladni/j1…j7`, 60 s, mono 32 kHz, FFT du fichier entier). (d) instruments synthétiques calculés : corde idéale (n·f0, 1/n), corde raide (f_n = n·f0·√(1+B·n²), B = 4·10⁻⁴), cloche idéale à tierce mineure (0,5 ; 1 ; 1,2 ; 1,5 ; 2 ; 2,5 ; 3 ; 4)·f0. (e) contrôles négatifs : un sinus de 1 000 Hz, un bruit blanc de 3 s (graine 327).

## Étape 2 — lesquels sont des unified patterns
**18 spectres passent 95 %** (10 sonifications avec leur loi, l'unisson, l'octave, la corde idéale et la corde raide, chacun dans les deux lois), dont **16 nettement au-dessus du contrôle nul** :
- **Les dix sonifications de la note, avec leur loi** : taux 100 %, tout sur la partie **contraste** (K ≡ 2, 4 mod 8), aucune partie fixe. Contrôle nul maximum 58,9 à 76,2 %, sauf la classe 68 (96,6 % et 97,8 %, cinq partiels seulement) : **sélectif pour 8 sur 10**. Avec l'autre loi, les sonifications acoustique lues en plaque donnent 9 % à 41 % ; les sonifications plaque lues en acoustique donnent 100 % pour les classes 36, 72 et 68 mais avec 88 à 98 % de l'énergie hors grille (au-dessus de 1 991 Hz), donc sans valeur, et 0 % pour les classes 9 et 24.
- **Les séries harmoniques de 256 Hz** : l'unisson (n·256 Hz, K = 4n² : n pair → K ≡ 0, partie fixe ; n impair → K ≡ 4, contraste), l'octave 2/1, la corde idéale : 100 % dans les deux lois ; la corde raide 97,4 % (acoustique) et 95,8 % (plaque). Taux sélectifs (contrôle nul maximum 80,2 % en acoustique, 29,1 % en plaque).
- **Ne passent pas** : les 27 autres accords à f0 = 256 Hz (le meilleur : la dyade 8/5, 91,5 % en acoustique ; puis 7/4, 87,7 % ; 7/5, 85,8 %) ; **aucun des 29 accords à f0 = 220 Hz** ; la cloche (21 % acoustique, 88,6 % plaque) ; **les sept MP3** (0,2 à 27,5 % selon la loi, dont 3 à 27 % pour la loi du site) ; le sinus de 1 000 Hz (0 %) ; le bruit blanc (34 % et 36 %, ce qu'on attend des classes admises sur les K au hasard : 3/8).
- La condition est donc **l'accord sur le réseau des K** (f0 = 256 Hz ancre la loi) bien plus qu'un « tri musical » : à 220 Hz, aucun accord ne tombe sur le réseau.

## Étape 3 — comparaison au corpus (spectres qui passent)
- **(i) Partie fixe.** Elle n'existe que pour les séries harmoniques ; elle est K = 16, 64, 144 (acoustique, n pair) ou K = 8, 16, 24, … (plaque). **Ce n'est pas l'accord du corpus** (K = 32 et 128, poids 0,5 chacun, soit l'octave 724/1 448 Hz de la loi acoustique) : distance L2 au spectre fixe du corpus 0,95 à 1,05 ; aux 5 signatures des 288 : 0,63 à 0,73 ; aux 15 des 3 200 : 0,54 à 0,79. Les sonifications de la note n'ont pas de partie fixe.
- **(ii) Contraste.** Les contrastes des dix sonifications **sont des spectres du corpus** (distance 0 pour les classes 36, 72, 68, 24 ; 0,0003 pour la classe 9, fuite de la FFT) ; les classes 36, 72 et 68 sont aussi des contrastes des 288 formes (distance 0), pas des 3 200 (0,43 et 0,46) ; les classes 9 et 24 non (0,55 et 0,52 ; aux 3 200 : 0,43 et 0,34). Pour les séries harmoniques : distance au contraste le plus proche 0,44 à 0,49 (corpus), 0,23 à 0,27 (288), 0,21 à 0,26 (3 200) : **aucune n'est un contraste du corpus**.
- **(iii) Grille portant à la fois cette partie fixe et ce contraste.** Pour les séries harmoniques : aucune ; la plus proche est BASE-YANG-MUT (yang/yang_mut), n = 0, non habillable, à la distance combinée 1,04 à 1,16. Pour les dix sonifications (sans partie fixe) : la grille est celle de la note (classes du corpus), sans test de la partie fixe.

## Étape 4 — sens inverse (les 96 spectres du corpus)
Synthèse (f_K avec amplitude √W_K, phases nulles, 3 s à 48 kHz) puis passage : pour la teinte fixe, la teinte mobile et le contraste, dans les deux lois, **100,00 % de l'énergie tombe sur K ≡ 0, 2, 4 (mod 8) pour les 96 spectres**. Répartition de l'énergie de la teinte mobile (poids W_K) : K ≡ 0 : 25 %, K ≡ 2, 4 : 75 %, autres : 0 %. Le critère tient dans le sens inverse ; il n'a pas d'échec à signaler.

## Verdicts
| Énoncé | Verdict |
|:---|:---|
| Le spectre synthétisé d'un spectre du corpus tombe à 100 % sur K ≡ 0, 2, 4 (mod 8) | vérifié pour tous (96 sur 96, deux lois, trois champs) |
| Les sonifications de la note sont des spectres de type unified (contraste) | vérifié pour tous les dix (100 %), sélectif pour 8 (classe 68 : contrôle nul à 97 %) |
| Leur contraste est l'un des 96 spectres pondérés du corpus | vérifié pour tous les dix |
| Un accord musical simple est un spectre unified (≥ 95 %) | pour certains : 2 sur 29 à 256 Hz (unisson, octave) ; 0 sur 29 à 220 Hz |
| Les séries harmoniques de 256 Hz sont des spectres unified | vérifié (unisson, octave, corde idéale ; corde raide ≥ 95 %) |
| Leur partie fixe est l'accord du corpus (K = 32, 128) | réfuté (distance ≥ 0,95) |
| Leur contraste est un spectre du corpus | réfuté (distance 0,44 à 0,49) |
| Une grille du corpus porte la partie fixe et le contraste d'une série harmonique | réfuté (distance combinée ≥ 1,04) |
| Les sons du site (7 MP3) sont des spectres unified | réfuté (0,2 à 27,5 %) |
| La cloche synthétique est un spectre unified | réfuté en acoustique (21 %) ; 88,6 % en plaque, sous le seuil |
| Le taux dépend du fondamental choisi | vérifié (256 Hz : 2 accords ; 220 Hz : 0) : le réseau des K est absolu |

## Points laissés à Anibal
- Le **fondamental** des accords synthétiques n'est pas fixé par le prompt : j'ai pris 256 Hz (K = 4) et, en contrôle, 220 Hz (moteur du site).
- La **loi** : 128√K (prompt) ; la loi du site (110√K, ancre 220 Hz à K = 4) est donnée pour les MP3 seulement.
- La **tolérance** ±25 cents est mon choix ; elle n'est sélective que pour K < 35, ce que le contrôle nul quantifie.
- Aucun son n'est écrit ni joué.

## Image
`docs/triskele-cubes/planche-sons-et-corpus.png` : pour les spectres qui ont une partie fixe et un contraste, le spectre fixe, le spectre de contraste (barres sur K), et la grille du corpus la plus proche.
