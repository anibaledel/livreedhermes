# La règle des « lignes nodales » de l'appli « Voir sa musique »

Code © Anibal Edelberto Amiot 2026 (en-tête de `assets/musique-chladni-moteur.js`). Relevé le 9 décembre 2026, sur `main`. Aucune modification de l'appli.

1. **Champ** : le champ 12 × 12 du motif, `champ()` (moteur, l. 213-218) : tricolore V = +1, O = 0, M = −1 ; bicolore, la moyenne des quatre triangles à ±1. Pour un motif lu par lettres : `champDuMotif()` (`assets/pavane-rendu.js`, l. 52-56).
2. **Spectre du champ** : `coefficients()` (l. 224-233), transformée de Fourier discrète g × g du champ, composante continue mise à zéro (l. 231).
3. **Interpolation** : aucune entre cases au sens d'un lissage local ; c'est la reconstruction trigonométrique par les g² coefficients, `valeurFourier()` (l. 237-244) et `figureDeCoefficients()` (l. 254-264), sur une tuile de T × T points (T = 240, `TUILE`, `pavane-rendu.js` l. 12) aux abscisses (p + 0,5)/T · g − 0,5 (l. 256) ; les fréquences de Nyquist pèsent 1/2 (l. 240, 261-262).
4. **Niveau** : le champ reconstruit `v` est divisé par son maximum en valeur absolue `mx` (l. 263, 266).
5. **Seuil** : une ligne nodale est l'ensemble des points où |v| / mx < 0,07 (l. 266). Ce n'est pas un passage de signe ni un niveau exactement nul : ce sont des bandes d'épaisseur variable. La vue « signes » est v > 0 (même ligne).
6. **Champ nul** (silence) : rien n'est dessiné (l. 265). Le résultat est un masque 0 / 255 (`figure()`, l. 252 ; appel de l'interface : `tuile()`, `musique-chladni-ui.js` l. 125 ; libellé : « Les lignes où la figure du motif s'annule », `musique-chladni-textes.js` l. 134).
7. **Torus et miroir** : le motif est périodique, le pavage se fait par translation, « pas de miroir, jamais » (commentaire l. 249-250).
8. **Demi-période et négatif** : le code ne l'impose pas ; c'est une propriété. Comme |−v| = |v|, un champ dont le décalage (6,6) est son négatif a les mêmes lignes ; `tools/rendus_demi_periode.mjs` (l. 4-7) la compte, collection par collection, pixel pour pixel.
9. **Données utilisées** : le champ 12 × 12 seul. Le spectre en cercles K (l. 78 et suivantes) sert à apparier le son et le motif, pas à tracer les lignes ; ni familles d'axes, ni mode propre, ni segments de cellule.
10. **Origine** : le seuil 0,07 et la reconstruction de Fourier ne sont écrits que dans le code et ses contrôles (`tools/verify_musique_chladni.mjs`, l. 15 et 115) ; je ne les ai trouvés dans aucune note déposée. La note « Axes and Level Sets of a Jacquard Pattern System » (version 2.16, DOI de concept 10.5281/zenodo.22965031, version 10.5281/zenodo.24631961) traite l'identification des axes avec les lignes de niveau d'un mode propre de plaque carrée : elle est voisine, je n'ai pas vérifié qu'elle fixe ce seuil.
