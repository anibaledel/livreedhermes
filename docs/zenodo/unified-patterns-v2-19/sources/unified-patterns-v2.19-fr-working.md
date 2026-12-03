> Copie de travail harmonisée le 6 novembre 2026 ; ajout du §24.1. Les DOCX/PDF v2.19 restent inchangés.

---
title: "Des colorations des croix ansées aux motifs Unified Patterns et aux formes sonores"
lang: fr-FR
---

Anibal Edelberto Amiot

Version 2.19 — 5 novembre 2026

## Résumé

Les croix ansées équilibrées fournissent des colorations sources ; un
assemblage symétrique à demi-décalage en produit des Unified Patterns,
dont la loi des axes permet ensuite l'étude et la classification. Nous
organisons cette succession autour d'une question : quelles colorations
engendrent des motifs unifiés présentant les propriétés d'axes
recherchées ? Le passage de l'ordre six à la période douze fournit le
corpus de référence : les 256 sources se répartissent entre 64
compositions, dont les deux colonnes extrêmes de l'échiquier
sélectionnent seize motifs. L'identification de *One Object* le décrit
par un ensemble fixe de lignes, quatre générateurs binaires et des
permutations de teintes ; le demi-décalage devient une forme linéaire
qui sélectionne huit familles sur quinze. La classification analytique
11+4 distingue les figures bicolores réalisables comme signes de modes
propres et quatre obstructions locales. Pour les motifs unifiés
complets, quatre classes de réflexion déterminent des supports nodaux
persistants. À l'ordre source dix-huit, la construction par miroirs
conserve ces classes et permet un raccord exact aux graines magiques
initiales. À tout ordre $6t$, avec $t$ impair, la sélection sur les deux
croix constantes sur les blocs exige que le support antipodal entier
soit monochrome. À croix et groupe fixés, elle possède $3t^{2} - 1$ bits
libres. Les amplitudes spectrales sont linéaires en leurs signes
binaires et les poids sont des formes quadratiques. Les strates d'axes
des deux croix constantes sont gouvernées par les diviseurs de t ; le
support spectral retrouve certaines de ces strates. Un filtre
supplémentaire d'équilibre régional retient quatre des seize
représentations historiques, soit deux des huit classes graphiques. Les
correspondances sonores sont formulées dans des modèles explicites, avec
leurs lois de fréquence et leur choix d'accordage. Les résultats aux ordres dix-huit et trente établissent des ambiguïtés spectrales exactes. Des profils d’aire et des secteurs à tiers exacts sélectionnent 379 920 motifs à trente. Une sous-famille de 256 possède huit choix binaires libres, avec un certificat commun de dominance périphérique.

## 1 De la construction colorée à la classification

Le premier article \[C\] étudie la portée des croix ansées dans la
géométrie du pair impair. Il fournit des colorations de carrés magiques
normaux avec réflexion colorée et équilibre des aires et des paires
complémentaires. Nous prenons ces colorations comme sources. Le
vocabulaire binaire sert à coder, engendrer et classifier les
configurations : les deux états du Yi-King et ceux du codage
électronique constituent ici des références combinatoires. L'étape
suivante construit les assemblages symétriques sur lesquels portent les
tests d'unification et l'étude des axes.

Cette succession reprend la méthode historique de six à douze. Les
planches 31--33 de \[L\] construisent les assemblages par copies
conformes et miroirs ; la planche 47 organise les 256 sources en 64
compositions, dont les deux colonnes extrêmes sélectionnent seize
motifs. Les images ont été produites avant la formalisation de leur
vocabulaire d'axes ; *One Object* \[O, §1\] identifie ensuite les
descriptions par images, axes et grilles d'une même structure finie. Le
classement par axes apporte une lecture de formes déjà engendrées. Il ne
remplace pas leur construction.

La question directrice est donc : **quelles colorations issues des croix
ansées équilibrées donnent des motifs unifiés présentant les propriétés
d'axes recherchées ?** Nous suivons les objets successifs : coloration
source, champ à trois teintes, assemblage symétrique, motif unifié,
axes, puis spectre et réalisation sonore. À chaque passage, des
propriétés se conservent et d'autres doivent être vérifiées.

L'étude présente réunit les résultats connus à la période douze et ceux
du transport par miroirs vers trente-six. Elle fixe également les
conditions nécessaires pour aborder les nouvelles figures du théorème
périodique. Les fibres des deux croix historiques et leur sélection dans
l'assemblage étendu sont maintenant caractérisées. La sélection sur les
autres figures et l'appartenance des nouveaux motifs à la grammaire
historique à six niveaux restent distinctes.

## 2 Les sources équilibrées et leurs fibres de colorations

À l'ordre source $n = 6t$, avec $t$ impair, les lectures numériques sont

$$B = nr + c + 1,\quad R = n^{2} + 1 - B,\quad V = nr + n - c,\quad J = n^{2} + 1 - V.$$

Dans la classe compatible et réfléchie définie dans \[C\], les effectifs
équilibrés sont

$$\# B = \# R = 6t^{2},\quad\quad\# V = \# J = 12t^{2}.$$

La fusion $B,R \mapsto BR$ donne trois aires égales. Le théorème
d'interdépendance de \[C\] démontre, sous ses hypothèses, l'équivalence
de cette égalité avec $H = V = D = 6t^{2}$, où les lettres comptent les
paires complémentaires horizontales, verticales et antipodales.

Ce résultat prépare les échantillons ; il ne détermine pas leur
transcription en motifs unifiés. Une figure d'appariement possède une
fibre de colorations. Deux colorations valides peuvent avoir la même
figure et des champs à trois teintes différents. Il faut donc conserver
les colorations et les paramètres de leur assemblage pour étudier les
axes obtenus.

À six, les deux figures portent exactement les 256 colorations
structurées. La famille synchronisée par miroirs transporte ces graines
aux ordres supérieurs. À dix-huit, elle produit 2 048 colorations sur
deux figures. Le théorème périodique élargit le champ à $2^{19}$ figures
équilibrées de support $I_{6}$ ; une coloration témoin par figure a été
vérifiée. Ces témoins ne constituent pas toutes les colorations de ces
figures.

Le champ d'étude vise les colorations dont les motifs Unified Patterns
possèdent les axes équilibrés recherchés. Il faut établir le lien entre
cet équilibre final et les contraintes de la source, sans confondre les
paires complémentaires avec les axes graphiques.

## 3 Le centrage conforme miroir et les seize compositions sélectionnées

Les 64 compositions de la planche 47 de \[L\] sont un échantillon
sélectionné pour leur centrage et leur symétrie équilibrée. Elles ne
dénombrent pas tous les assemblages de sources. Cette sélection donne un
raccord explicite : les 256 champs d'ordre six figurent à droite, les 64
compositions d'ordre douze à gauche. Pour chaque composition, ses quatre
quadrants de six sont les quatre orientations par miroirs d'une même
source. Réunis sur les 64 compositions, les 256 quadrants sont
exactement les 256 champs sources. Les 64 compositions possèdent aussi
une lecture numérique normale magique à l'ordre douze, de somme 870,
contrôlée sur chaque champ reconstruit. Il s'agit d'une construction,
pas seulement d'une division des nombres.

Dans l'échiquier $8 \times 8$, les lignes organisent les permutations de
la couverture diagonale ; les colonnes extrêmes 1 et 8 ont une
couverture unie. Elles donnent $8 \times 2 = 16$ compositions, issues de
64 sources parmi les 256. Le contrôle cellule par cellule confirme ces
positions. La composition diagonale engendre donc le corpus équilibré ;
son unicité sélectionne les Unified Patterns dans cet assemblage. Les
notions de source numérique, d'orientation graphique et de composition
sont conservées à chaque passage. Les identifications supplémentaires
par renommage des teintes sont précisées en section 5.

![](figures/unified-fr/rId23.png){width="4.684444444444445in"
height="4.684444444444445in"}

Figure 1. Reconstruction de l'échiquier de la planche 47. Les 64
compositions ont chacune 12 par 12 cellules ; leurs quadrants retrouvent
exactement les 256 sources de six. Les deux colonnes extrêmes encadrées
portent les diagonales unies et sélectionnent seize compositions. Les
quatre étiquettes sont rendues en noir, gris foncé, gris clair et blanc.

Les planches 31--33 montrent comment les copies conformes et miroirs se
disposent autour d'un centre pour construire de nouveaux champs. La
planche 34 descend à l'échelle des quatre sous-blocs $3 \times 3$ d'une
graine : ses réalisations à dix-huit et trente, vérifiées dans \[C\],
constituent des sources équilibrées sur la seconde croix. Elles offrent
une famille de transport à comparer aux miroirs par blocs de six. La
proposition 6 de \[C\] définit séparément un transport canonique par
sous-blocs de trois pour chacune des 256 graines. Son injectivité et sa
commutation avec les miroirs conservent les dénombrements 256, 64 et 16
aux ordres six, dix-huit, trente et quarante-deux. La constante 256
caractérise cette sous-famille à huit bits ; libérer des réglages de
placement supplémentaires est un autre problème de dénombrement. Les 16
classes de sources ne sont pas, sans application de l'assemblage, des
motifs de période double. Leur normalité source ne suffit pas à prouver
leur sélection par le demi-décalage : ce filtre porte sur l'assemblage
et se vérifie séparément.

### La respiration entre les dispositions inspirée et expirée

La respiration désigne le changement de centrage par déplacement
demi-périodique, illustré en planche 52. Les champs des planches 48 et
54 vérifient, couple par couple à la même position de leurs tableaux,

$$G_{54}(r,c) = G_{48}(r + 6,c + 6),$$

avec indices périodiques. Les 64 couples correspondent exactement dans
les quatre couleurs, sans renommage. La planche 50 isole les couvertures
diagonales et rappelle les trois ensembles de 48 cellules après fusion
du rouge et du bleu. La respiration s'applique ainsi à tout
l'échantillon ; la propriété Unified Patterns exige en plus que le
déplacement se lise comme une transposition globale des trois teintes.
Les deux opérations ne doivent pas être confondues.

### Le demi décalage des teintes

Le corpus historique provient du procédé Jacquard : quinze familles,
quatre natures et six niveaux donnent les 360 calques de référence
\[G\]. Sa règle de sélection par niveaux est conservée dans les versions
antérieures du supplément. La présente extension est définie par les
symétries de l'assemblage ; l'appartenance à cette ancienne grammaire
n'est pas une condition supplémentaire.

Notons $\sigma_{N}$ la translation simultanée des deux coordonnées de
$N/2$ sur la grille périodique. Un couple d'images est unifié lorsque
$B = A \circ \sigma_{N}$. Pour les grilles retenues, cette relation se
lit comme

$$G \circ \sigma_{N} = \pi \circ G,$$

où $\pi$ est une transposition globale de teintes : une teinte reste
fixe, les deux autres s'échangent. La référence est $N = 12$ ; pour des
sources d'ordre $n$, l'assemblage étudié a pour période $N = 2n$.

Trois aires égales ne suffisent pas à établir cette relation. La
normalité magique de quatre sources ne garantit pas non plus celle de la
lecture numérique du carré assemblé. Ces deux tests répondent à des
questions différentes.

## 4 La loi des axes dans le corpus de référence

*One Object* \[O, théorème 1\] identifie les quinze familles publiées,
avec leurs quatre colorations, à une structure commune sur la grille
$12 \times 12$ : un ensemble fixe $L$ de 48 cellules, un champ de parité
sur les 96 autres cellules, et une permutation de teintes. Les quatre
générateurs de niveau $T_{0}$ sont les deux bases diagonales YANG, YANG
MUT et les deux bases orthogonales YIN, YIN MUT.

Leurs champs binaires engendrent un espace de dimension quatre sur
$\mathbb{F}_{2}$. La restriction aux 96 cellules hors de $L$ est
injective et n'identifie aucune figure avec son complément : les quinze
familles sont donc les quinze vecteurs non nuls. Cette identification
est vérifiée sur le corpus publié, cellule par cellule. Elle ne s'étend
pas automatiquement aux nouveaux champs des ordres supérieurs.

**Proposition 1.** Dans ce vocabulaire, le demi-décalage agit par

$$\Pi(F) \circ \sigma_{12} = \Pi(F) \oplus \varepsilon(F)\mathbf{1},\quad\quad\varepsilon(F) = F_{YANG} + F_{YANG\ MUT}.$$

Il sélectionne exactement huit familles admettant les couples unifiés.

*Preuve.* Les ensembles d'axes générateurs et $L$ sont invariants sous
le demi-décalage. Une figure de parité est déterminée, à complément
près, par ses frontières de changement de couleur. Il suffit donc
d'évaluer l'action sur les quatre bases : la translation complémente les
deux bases diagonales et conserve les deux bases orthogonales. La parité
est linéaire sous différence symétrique ; l'action sur toute combinaison
est la forme $\varepsilon$. Un couple base/mutante est échangé si et
seulement si $\varepsilon(F) = 1$. Le complément de son noyau compte
$2^{4} - 2^{3} = 8$ vecteurs ; les sept autres vecteurs non nuls sont
invariants. ∎

Cette démonstration explique la sélection du demi-décalage. Elle fournit
une règle pour classifier les images déjà engendrées. Une extension à un
nouveau vocabulaire exigera d'en déterminer les générateurs et l'action
de la translation.

La règle de parité produit ensuite des motifs bicolores : une région
change de signe à chaque axe franchi. Les axes s'étudient dès le champ à
trois teintes ; le passage bicolore en donne une autre lecture. Leur
extraction doit distinguer segments hérités, droites complètes et
supports nodaux du champ continu.

## 5 Les quotients et la continuité avec les 256

Les dénombrements du corpus Jacquard de référence dépendent de l'objet
identifié. Nous gardons les conventions de \[G\] et de la note
développée \[P\].

  -----------------------------------------------------------------------
  Objet à la période 12                              Effectif
  -------------------------------------------------- --------------------
  Constructions indexées par famille, couple et mot  1 024

  Grilles distinctes à teintes nommées               512

  Pavages après identification du demi-décalage      256

  Motifs après renommage global des teintes          128
  -----------------------------------------------------------------------

Les seize pavages unifiés de la sélection initiale représentent huit
motifs distincts après renommage global. Les comparaisons cohérentes
sont donc **16 sur 256**, ou **8 sur 128**. Ces huit motifs se trouvent
dans une même classe de réflexion, appelée groupe I ci-dessous.

Deux élargissements doivent être distingués : élargir la sélection
initiale au groupe I, puis comparer les quatre groupes. Les inclusions
portent sur les pavages Unified Patterns,

$$16 \subset 64 \subset 256,$$

et, après identification par renommage global des teintes, sur leurs
classes graphiques,

$$8 \subset 32 \subset 128.$$

Les nombres désignent ici les effectifs d'ensembles emboîtés. Les 128
classes donnent la diversité graphique sous cette équivalence précise ;
une identification supplémentaire par symétrie spatiale exige un autre
dénombrement. Les 256 carrés magiques sources restent, quant à eux,
distincts comme tableaux numériques. L'égalité de deux effectifs à 256
ne définit pas une bijection entre ces deux corpus.

Les 64 Unified Patterns du groupe I dans ces inclusions sont distincts
des 64 assemblages historiques de la section 3 : seuls seize de ces
derniers passent le critère unified. Dans l'échiquier historique, on
passe de 256 sources de côté six à 64 assemblages de côté douze, puis on
sélectionne seize représentations ; après renommage, ces 64 assemblages
ont 32 classes dont huit unifiées. Une égalité d'effectifs ne permet pas
d'identifier ces ensembles.

La recherche des sources numériques dans les quatre groupes sélectionne
un sous-ensemble précis des 256 colorations d'ordre six : les 64 dont
l'union des deux diagonales est monochrome, 32 en $V$ et 32 en $J$.
Chacun des quatre groupes utilise ce même ensemble de graines. La
réunion ne donne pas quatre sous-ensembles disjoints de 64.

Il faut distinguer ce raccord du dénombrement global des motifs : 256
colorations sources, 256 pavages Unified Patterns et une fréquence de
256 Hz ont trois significations distinctes. Les preuves doivent
conserver leurs unités et leurs quotients. La continuité scientifique se
trouve dans les transformations explicites et les propriétés conservées.

## 6 Du langage binaire aux modes propres

La transcription binaire possède une expression en champs de signes :

$$( - 1)^{p \oplus q} = ( - 1)^{p}( - 1)^{q}.$$

Les compositions par parité deviennent ainsi des produits de signes.
Pour les quatre bases $T_{0}$, poser $X = \pi x/L$, $Y = \pi y/L$ et
choisir

$$A = \cos 2Y - \cos 2X,\quad B = \cos 2Y + \cos 2X,$$

$$C = \sin 2X\sin 2Y,\quad\quad D = \cos 2X\cos 2Y.$$

Les quinze figures correspondent, à échange global du noir et du blanc
près, aux signes des produits $A^{a}B^{b}C^{c}D^{d}$ pour
$(a,b,c,d) \neq 0$. Ces lettres désignent les bases de signes ; elles ne
désignent ni les lectures numériques ni les types de paires du premier
article.

Un produit n'est pas nécessairement un mode propre unique. Pour établir
une correspondance modale exacte, il faut montrer qu'un représentant
appartient à un seul espace propre. Si $K = m^{2} + n^{2}$, les termes
d'un même cercle spectral sont des fonctions propres du Laplacien de
valeur propre $\pi^{2}K/L^{2}$. Les produits de sinus correspondent au
problème de Dirichlet ; ceux de cosinus au problème de Neumann. Les
fonctions séparées donnent aussi les lectures de plaque simplement
appuyée ou guidée précisées dans \[P\].

Cette étape donne un sens mathématique à la transcription : une règle
binaire peut reproduire le champ de signes d'un mode. Elle ne signifie
pas que toute image échantillonnée du système constitue un mode
monochromatique.

## 7 La classification analytique onze plus quatre

Pour écrire les identités, noter $G_{mn}^{\Sigma}$ et $G_{mn}^{\Delta}$
les sommes et différences de $\cos(mX)\cos(nY)$ et du terme transposé.
Les notations $S_{mn}^{\Sigma},S_{mn}^{\Delta}$ sont analogues avec des
sinus.

**Théorème 2.** Parmi les quinze figures non nulles des quatre bases,
onze sont les signes de modes exacts guidés ou simplement appuyés. Les
quatre autres ne peuvent être les figures de signes d'une fonction
propre du Laplacien au voisinage de leur croisement triple intérieur.

  ------------------------------------------------------------------------
  Produit       Représentant exact                             $K$
  ------------- ---------------------------------------------- -----------
  $A$           $G_{02}^{\Delta}$                              4

  $B$           $G_{02}^{\Sigma}$                              4

  $C$           $\frac{1}{2}S_{22}^{\Sigma}$                   8

  $D$           $\frac{1}{2}G_{22}^{\Sigma}$                   8

  $AB$          $\frac{1}{2}G_{04}^{\Delta}$                   16

  $AC$          $\frac{1}{2}S_{24}^{\Delta}$                   20

  $BC$          $\frac{1}{2}S_{24}^{\Sigma}$                   20

  $CD$          $\frac{1}{8}S_{44}^{\Sigma}$                   32

  $ABC$         $\frac{1}{4}S_{26}^{\Delta}$                   40

  $ABD$         $\frac{1}{4}G_{26}^{\Delta}$                   40

  $ABCD$        $\frac{1}{16}S_{48}^{\Delta}$                  80
  ------------------------------------------------------------------------

*Preuve.* Les formules produit-somme donnent exactement les onze
identités du tableau. Chaque ligne appartient à un seul cercle spectral
et possède le signe du produit correspondant. La liste n'impose pas
l'unicité du représentant : certaines figures ont aussi une réalisation
à plus basse fréquence.

Les produits restants sont $AD,BD,ACD,BCD$. Au point intérieur
$(L/4,L/4)$, $D$ s'annule sur les deux directions orthogonales, $A$ sur
une diagonale et $B$ sur l'autre, tandis que $C$ ne s'annule pas.
Chacune des quatre figures impose donc six rayons frontières, avec
angles successifs $45{^\circ},45{^\circ},90{^\circ}$, puis leur
répétition.

Au voisinage d'un zéro d'ordre $q$ d'une fonction propre non nulle du
Laplacien, le premier terme est un polynôme harmonique homogène
$r^{q}\left( \alpha\cos q\theta + \beta\sin q\theta \right)$. Ses $2q$
rayons nodaux délimitent des secteurs de signes alternés et d'angles
égaux \[Bers, Cheng\]. Les six rayons prescrits ne sont pas
équiangulaires. Ajouter des rayons introduirait des frontières de signes
dans des secteurs que la figure impose monochromes. Une réalisation
locale est donc impossible. ∎

Le résultat **11+4** est une classification analytique, pas le bilan
d'une recherche limitée de modes. Il concerne ces quinze figures de
signes et les modèles énoncés. Il ne porte pas sur les quinze familles
de tous les ordres sans identification préalable, et n'est pas étendu
ici aux modes exacts d'une plaque libre.

![](figures/unified-fr/rId32.png){width="5.511111111111111in"
height="1.9986778215223098in"}

Figure 2. Géométrie locale de l'obstruction. Un zéro d'une fonction
propre du Laplacien possède des branches équiangulaires ; les quatre
figures exclues imposent des secteurs de 45, 45 et 90 degrés.
Illustration conservée de la note développée.

## 8 Les quatre classes de motifs unifiés

Pour une grille unifiée, attribuer zéro à la teinte fixe de $\pi$ et
$+ 1, - 1$ aux deux teintes échangées. Le contraste $F$ ainsi défini est
déterminé à signe global près par $F\left( \pi(c) \right) = - F(c)$. Il
découle de l'involution de teintes ; l'attribution d'une hauteur
musicale est une décision ultérieure.

Interpoler les valeurs aux centres des cellules dans la base cosinus
finie de Neumann :

$$\Phi(x,y) = \sum_{m,n = 0}^{N - 1}C_{mn}b_{m}(x)b_{n}(y),$$

où $b_{m}$ est la base cosinus normalisée. Les coefficients sont ceux de
la transformée discrète en cosinus. L'interpolant est unique dans cette
base finie, pas parmi toutes les extensions continues des échantillons.
Une cellule de teinte zéro fixe la valeur en son centre, pas sur toute
sa surface.

Les 128 motifs de référence se répartissent exactement en quatre groupes
selon les signes $\epsilon$ des réflexions médianes et $\eta$ des
réflexions diagonales.

  --------------------------------------------------------------------------------
  Groupe   $\epsilon$   $\eta$   Motifs   Support nodal commun
  -------- ------------ -------- -------- ----------------------------------------
  I        $+$          $+$      32       Losange central

  II       $+$          $-$      32       Diagonales principales

  III      $-$          $+$      32       Croix médiane

  IV       $-$          $-$      32       Croix médiane et diagonales
  --------------------------------------------------------------------------------

**Proposition 3.** Pour tout ordre source $6t$ avec $t$ impair dans
l'assemblage défini, chaque composante spectrale de l'interpolant
contient séparément le support indiqué. Ce support persiste sous toute
pondération temporelle des composantes.

*Preuve.* Les réflexions préservent chaque cercle $K = m^{2} + n^{2}$ ;
les signes de symétrie valent donc cercle par cercle. Dans I et II,
$m = 2a,n = 2b$. Le demi-décalage impose $a + b$ impair. En posant
$U = \cos(2\pi x/L)$ et $V = \cos(2\pi y/L)$, chaque composante est un
polynôme $P$ tel que $P( - U, - V) = - P(U,V)$. Dans I, $P$ est
symétrique et s'annule pour $V = - U$ : le facteur $U + V$ donne le
losange. Dans II, l'antisymétrie donne le facteur $U - V$, donc les
diagonales.

Dans III et IV, les indices $m,n$ sont impairs. Avec $U = \cos(\pi x/L)$
et $V = \cos(\pi y/L)$, chaque composante s'écrit
$UVQ\left( U^{2},V^{2} \right)$ et contient la croix médiane. Dans IV,
l'antisymétrie diagonale rend $Q$ divisible par $U^{2} - V^{2}$ et
ajoute les diagonales. Une combinaison temporelle de champs nuls sur le
même support y reste nulle. ∎

Les supports communs ne sont pas les ensembles nodaux complets. Des
courbes supplémentaires peuvent apparaître ou évoluer. La classification
11+4 des figures de signes et cette classification des contrastes
interpolés répondent à deux questions complémentaires.

![](figures/unified-fr/rId36.png){width="6.544444444444444in"
height="3.7085181539807524in"}

Figure 3. Les quatre groupes de motifs unifiés et leurs interpolants.
Les lettres A à D de l'illustration correspondent ici aux groupes I à
IV. Les axes sont étudiés à partir du champ à trois teintes, puis dans
le contraste associé au demi-décalage.

## 9 Le passage de dix huit à trente six

La référence connue agrandit chacun des quatre blocs de six d'une grille
de période douze par neuf copies réfléchies, en conservant leur
arrangement en grands quadrants. Les miroirs sont réglés par

$$h = \begin{pmatrix}
0 & a & 0 \\
b & c & b \\
0 & a & 0
\end{pmatrix},\quad\quad v = h^{\mathsf{T}},\quad\quad(a,b,c) \in \{ 0,1\}^{3}.$$

Les mêmes paramètres sont utilisés dans les quatre quadrants. Il y a
huit réglages ancrés.

**Proposition 4.** Le transport conserve le demi-décalage avec son
involution de teintes, les trois aires égales et les signes de réflexion
des quatre groupes.

*Preuve.* L'application de retour $\phi$ conserve le grand quadrant et
ramène chaque copie réfléchie sur son bloc original. Chaque cellule
possède neuf préimages. Les invariances de $h$ sous renversements et la
relation $v = h^{\mathsf{T}}$ font commuter $\phi$ avec les réflexions
médianes et diagonales. Le décalage $(18,18)$ correspond au décalage
$(6,6)$ sur la référence. Toutes les relations colorées sont donc
conservées, ainsi que les aires par multiplicité neuf. ∎

La comparaison exacte des tableaux donne 1 024 motifs distincts à la
période trente-six, huit pour chacune des 128 références, soit 256 par
groupe. C'est le dénombrement de cette construction par miroirs. Il
n'énumère pas les sorties Jacquard de toutes les nouvelles figures
équilibrées de source dix-huit.

## 10 Le raccord numérique et la sélection des graines

Le calcul connu a également parcouru la relation dans le sens inverse :
pour chaque motif de référence, chercher quatre sources magiques
compatibles. Les six affectations des trois teintes aux rôles $BR,V,J$
sont testées, avec une même affectation dans les quatre grands
quadrants. Les choix rouge/bleu restants sont soumis à la bijection, aux
sommes et à la réflexion colorée des sources.

  ------------------------------------------------------------------------
  Groupe   Motifs à       Quatre sources   Motifs à       Quatre sources
           période 12     magiques à 6     période 36     magiques à 18
  -------- -------------- ---------------- -------------- ----------------
  I        32             8                256            64

  II       32             8                256            64

  III      32             8                256            64

  IV       32             8                256            64
  ------------------------------------------------------------------------

Les 32 classes de référence admises sont les mêmes aux deux échelles, et
leurs huit réglages survivent. L'union de leur ascendance est exactement
le sous-ensemble de 64 graines aux diagonales monochromes. À dix-huit,
les sources ont les effectifs 54/54/108/108, la somme 2 925 et 54 paires
de chaque type.

Ces résultats sont des contrôles finis exacts. Le cache contient 576
témoins positifs et 1 728 certificats négatifs de parité sur les
problèmes sources des deux ordres. Après le premier filtre de bijection,
un certificat négatif est une combinaison d'équations donnant $0 = 1$
modulo deux ; il se vérifie par XOR. Les témoins positifs sont vérifiés
directement en arithmétique entière.

Une seconde lecture, au nouvel ordre complet trente-six, donne un autre
résultat : les 64 motifs retenus de chacun des groupes I et II admettent
une lecture normale magique assemblée ; ceux de III et IV ne l'admettent
pas sous les rôles compatibles avec les quatre sources. Dans ces
derniers cas, les 648 classes complémentaires se répartissent en 216
absentes, 216 de multiplicité deux et 216 de multiplicité quatre. Le
choix rouge/bleu ne change pas une classe complémentaire et ne peut
rétablir la bijection.

Cette obstruction n'empêche pas l'étude graphique et sonore des groupes
III et IV. Elle distingue la normalité numérique du carré assemblé de
l'existence de ses quatre sources et de l'unification de son champ de
teintes.

## 11 Progression des réseaux et axes persistants

Dans le transport par miroirs à $n = 6t$, poser $q = (t + 1)/2$. Les
orientations diagonales héritées dépendent de
$\delta_{ij} = h_{ij} \oplus h_{ji}$, avec $\delta_{ii} = 0$. Un choix
libre par paire non ordonnée d'indices donne

$$A_{q} = 2^{\binom{q}{2}},\quad\quad A_{q + 1} = 2^{q}A_{q}.$$

Ces nombres sont $1,2,8,64,1024$ aux ordres sources $6,18,30,42,54$. Ils
comptent les réseaux diagonaux hérités de ce transport, pas toutes les
familles d'axes possibles. Les segments transportés doivent encore être
testés pour savoir s'ils se prolongent en droites entières.

Pour le choix régulier $\delta_{ij} = i + j\ (mod\ 2)$, le réseau
s'identifie exactement au lieu des zéros de

$$W_{t}(x,y) = \cos(2t\pi x/L) + \cos(2t\pi y/L).$$

En unités de cellules, $L = 12t$ et

$$W_{t} = 2\cos\frac{\pi(x + y)}{12}\cos\frac{\pi(x - y)}{12}.$$

Ses zéros sont les droites $x + y = 6 + 12k$ et $x - y = 6 + 12k$. Dans
chaque bloc de six, leur orientation alterne selon la parité des indices
du bloc, exactement comme $\delta$. C'est un mode de Neumann et un mode
de plaque guidée. Son existence est démontrée pour tout $t$ impair ;
l'unicité du réseau rectiligne parmi les transports n'est contrôlée que
jusqu'à $q = 5$ dans le calcul conservé.

Pour les 1 024 motifs de période trente-six, les droites persistantes de
l'interpolation donnent :

  -----------------------------------------------------------------------
  Groupe     Répartition sur ses 256 motifs
  ---------- ------------------------------------------------------------
  I          224 avec 4 droites ; 32 avec 12

  II         224 avec 2 droites ; 32 avec 10

  III        Tous avec 2 droites

  IV         Tous avec 4 droites
  -----------------------------------------------------------------------

Le compte retient les droites intérieures horizontales, verticales et à
45°, en omettant les contacts réduits à un coin. Il ne compte ni les
courbes mobiles ni les segments discontinus. Dans I et II, les axes
supplémentaires correspondent au réglage 5 de la convention binaire
déposée.

![](figures/unified-fr/rId42.png){width="6.544444444444444in"
height="3.8175918635170603in"}

Figure 4. Deux réglages de miroirs dans chacun des quatre groupes à la
période trente-six. Les droites sombres indiquent les axes nodaux
persistants ; les autres courbes peuvent évoluer. Ces exemples
appartiennent à la construction de référence, dont les relèvements
numériques sont vérifiés.

## 12 Les spectres et leur réalisation sonore

Pour l'interpolation fixée, une composante $\Phi_{K}$ est un mode
propre, mais la somme complète peut comporter plusieurs fréquences. Son
poids

$$w_{K} = \frac{\sum_{m^{2} + n^{2} = K}^{}C_{mn}^{2}}{\sum_{m,n}^{}C_{mn}^{2}}$$

mesure une fraction de la norme quadratique initiale. Il ne représente
pas une puissance acoustique mesurée.

À la période douze, les 128 motifs donnent 96 spectres pondérés
distincts : 32 sont partagés entre I et II, et 64 appartiennent à un
seul motif. Des poids égaux peuvent donc accompagner des axes
différents. À la période trente-six, chaque groupe a 256 spectres
distincts en son sein. Les contrastes comportent 5 à 67 fréquences pour
I et II, 138 pour III, 125 pour IV. Ce sont des résultats numériques
dans la base prescrite, avec seuil des coefficients à $10^{- 8}$,
arrondi des poids à $10^{- 10}$ et erreur de reconstruction inférieure à
$10^{- 11}$.

Une réalisation acoustique idéale à parois rigides donne

$$f_{K}^{ac} = \frac{c}{2L}\sqrt{K}.$$

Une plaque guidée de masse surfacique $\rho h$ et rigidité $\mathcal{D}$
donne, pour les mêmes formes cosinus,

$$f_{K}^{pl} = \frac{\pi}{2L^{2}}\sqrt{\frac{\mathcal{D}}{\rho h}}\, K.$$

Les deux modèles lisent les mêmes indices avec des lois différentes.
Pour le réseau régulier, $K = 4t^{2}$ : à taille physique fixée, les
rapports sont $t$ en acoustique et $t^{2}$ pour la plaque. On obtient
les harmoniques impaires $1,3,5,7,\ldots$ dans le premier cas, et les
carrés impairs $1,9,25,49,\ldots$ dans le second. À maille physique
fixée, la taille $L = 12t\ell$ augmente ; cette comparaison de
fréquences doit alors être recalculée.

Le choix $c/L = 256$ Hz donne $f_{K} = 128\sqrt{K}$ Hz et place la
branche régulière à $256t$ Hz. Le do de référence est fixé à 256 Hz pour
articuler la progression des octaves avec les puissances de deux du
vocabulaire binaire : les 256 carrés numériques sources sont paramétrés
par huit bits indépendants. Le nombre de configurations et la fréquence
ont des unités différentes ; leur rapprochement motive une convention
d'accordage, tandis que les correspondances entre formes reposent sur
les champs de signes et leurs spectres.

Ce choix prolonge celui de Joseph Sauveur, passé d'une référence de 100
vibrations par seconde à 256 pour exprimer les octaves par les
puissances de deux \[Sauveur\]. Avec une sixte majeure pythagoricienne,
le la associé au do de référence vaut exactement

$$f_{la} = \frac{27}{16}f_{do} = \frac{27}{16} \times 256 = 432\ Hz.$$

Le choix de 432 plutôt que 440 Hz exprime donc ici l'association d'un do
dyadique et d'un rapport pythagoricien. En tempérament égal, le même do
donnerait $256\, 2^{9/12} \simeq 430,54$ Hz : le tempérament doit être
déclaré. Les modes spectraux calculés gardent leurs fréquences propres ;
cette convention ne les transforme pas tous en notes de la gamme
pythagoricienne. Les fichiers sonores conservés évaluent le modèle en un
point fixé, avec enveloppe et normalisation : ce sont des réalisations
synthétiques, pas des mesures de plaque.

## 13 Au delà des miroirs sur les deux croix

Les deux figures historiques 1 et 3 portent chacune 1 024 colorations
dans la famille de miroirs à dix-huit. La recherche inverse dans les 1
024 motifs de référence de période trente-six sélectionne les mêmes 512
sources dans chacun des quatre groupes. Elles sont exactement les
sources dont **tout le support antipodal** est monochrome, y compris
hors des deux grandes diagonales. Elles fournissent 256 classes
graphiques à quatre sources magiques, soit 128 par croix et 64 par
groupe ; les renommages globaux des teintes sont identifiés. Pour chaque
croix, le groupe I compte 28 motifs avec quatre axes persistants et
quatre avec douze ; II compte 28 avec deux et quatre avec dix ; III en
compte 32 avec deux ; IV en compte 32 avec quatre.

Nous libérons maintenant les choix locaux des colorations en conservant
les deux figures. Le cadre d'assemblage est explicite : quatre sources
compatibles d'ordre $n = 6t$, avec $t$ impair, un demi-décalage avec
transposition $\pi$ des teintes, puis les deux signes de réflexion
$\epsilon,\eta$ des groupes I à IV. Il étend la construction par ses
contraintes ; il ne suppose pas que chaque nouvelle grille appartienne à
l'ancienne grammaire Jacquard à six niveaux.

**Théorème 5.** Dans ce cadre, une coloration des deux croix historiques
intervient comme source supérieure gauche si et seulement si son support
antipodal entier est monochrome. À croix et groupe fixés, les motifs
sont paramétrés par $3t^{2} - 1$ bits indépendants, après identification
du renommage global des teintes. Les deux croix et les quatre groupes
donnent $2^{3t^{2} + 2}$ classes dans cette famille.

*Preuve.* Notons $A$ la source fusionnée supérieure gauche. Les deux
réflexions médianes du contraste ont le même signe $\epsilon$, car la
réflexion diagonale transporte l'une sur l'autre. Leur composition
conserve le champ tricolore par demi-tour. Le demi-décalage impose que
le bloc opposé soit $\pi(A)$ ; ainsi

$$A^{180} = \pi(A).$$

Une orbite antipodale compatible est constante en $V$ ou en $J$. Sa
teinte est donc fixe sous $\pi$. Comme une transposition n'a qu'une
teinte fixe, tout ce support doit être monochrome. Il ne peut porter
$B \cup R$.

Pour la réciproque, normaliser cette teinte en $J$. Les $t$ orbites
antipodales de chaque ligne du quotient portent le signe $- 1$. Les $t$
orbites verticales portent donc toutes le signe $+ 1$ ; chacune conserve
les deux mots indépendants $BBVV$ et $VVBB$. Les partenaires horizontaux
sont imposés par réflexion. Le lemme de magie du premier article assure
les sommes, et le demi-tour de $A$ échange $X = B \cup R$ et $V$ en
fixant $J$. Avec $R_{h}$ le renversement des lignes, poser

$$e = \frac{1 - \epsilon}{2},\quad\quad C = \pi^{e}R_{h}A,\quad B = \pi C,\quad E = \pi A,\quad\quad G = \begin{pmatrix}
A & B \\
C & E
\end{pmatrix}.$$

Les quatre blocs ont des réalisations magiques compatibles. L'assemblage
possède le demi-décalage et le signe médian prescrits ; son signe
diagonal $\eta$ est fixé par la réflexion de la source. Ses trois aires
comptent $48t^{2}$ cellules chacune, soit 432 à dix-huit.

Les $q = 3t^{2}$ orbites verticales fournissent $q$ bits. Avec $J$ fixé,
le seul renommage restant est l'échange $X,V$, qui inverse tous les bits
simultanément. Fixer le premier bit à zéro donne $q - 1$ choix libres et
enlève exactement cette duplication. La figure est identifiable par les
égalités locales des teintes et les signes de réflexion sont déterminés
par le contraste non nul. Le paramétrage est injectif, d'où
$2 \cdot 4 \cdot 2^{3t^{2} - 1} = 2^{3t^{2} + 2}$. ∎

La permutation $(0,1,2,3,4,5) \mapsto (0,2,1,4,3,5)$, répétée par blocs
de six sur les lignes et colonnes, échange les deux croix et transporte
ces choix. Elle explique l'égalité des comptes ; elle ne permet pas de
conclure à l'identité des fréquences ou de chaque droite nodale.

La galerie \[E\] reconstruit exactement les 256 références et ajoute 128
motifs distincts, avec contrôle des quatre sources, des symétries, des
aires, des axes et des spectres. Le générateur explore les autres mots
du paramétrage sans énumérer les $2^{29}$ classes. Les 128 exemples
nouveaux possèdent des signatures spectrales pondérées absentes des
références au seuil indiqué ; ils gardent les supports persistants de
leurs groupes. L'égalité des aires et des paires des sources reste
distincte de la caractérisation plus fine recherchée sur la disposition
des axes. Sur toute autre figure de ce support, la monochromie impose au
moins $t$ orbites verticales par ligne pour compenser les signes
diagonaux. Leur moyenne étant $t$, toutes les lignes doivent en avoir
exactement $t$. Cette régularité est aussi suffisante par la même
construction. À dix-huit, les 17 984 figures régulières entrent donc
dans ce cadre ; les deux croix constantes sur les blocs en sont les
références historiques.

![](figures/unified-fr/rId47.png){width="6.544444444444444in"
height="3.6648884514435696in"}

Figure 5. Quatre groupes à la période trente-six. En haut, une référence
issue des miroirs ; en bas, une extension des choix locaux sur la
croix 1. Les trois teintes sont rendues en noir, gris et blanc. Les
droites indiquées sont les axes persistants calculés dans l'interpolant
cosinus ; les identifiants permettent de retrouver les signatures dans
la galerie.

À six, dix-huit, trente et quarante-deux, les bits libres par croix et
groupe sont respectivement 2, 26, 74 et 146. Ces comptes portent sur des
grilles indexées modulo renommage des teintes, sans quotient par
translations, rotations ou changement d'échelle. La période $12t$ n'est
pas exigée minimale. Les 32 classes à six réunissent quatre groupes ;
elles ne sont ni les 256 carrés numériques ni les seize pavages de la
sélection initiale.

La proposition 3 et sa preuve s'appliquent à tout $t$ impair : les
quatre groupes gardent leurs supports nodaux forcés, fréquence par
fréquence. Dans I et II, $K \equiv 4\ (mod\ 8)$ ; dans III et IV,
$K \equiv 2\ (mod\ 8)$. La classification des axes supplémentaires des
deux croix constantes est établie en section 16 ; la sélection régionale
est étudiée en section 18. Son extension aux autres figures reste
distincte.

**Proposition 6.** À figure et groupe fixés, les $q = 3t^{2}$ signes
$\sigma_{i} = ( - 1)^{b_{i}}$ donnent exactement

$$F = \sum_{i}^{}\sigma_{i}M_{i},\quad\quad \parallel F \parallel^{2} = 32q,\quad\quad W_{K} = \frac{\sigma^{\mathsf{T}}\Gamma_{K}\sigma}{32q},$$

où les $M_{i}$ ont des supports disjoints de 32 cellules et
$\left( \Gamma_{K} \right)_{ij} = \sum_{m^{2} + n^{2} = K}^{}{\widehat{M}}_{i}(m,n){\widehat{M}}_{j}(m,n)$.

*Preuve.* Une orbite verticale et son partenaire horizontal occupent
huit cellules sources ; leurs quatre copies dans l'assemblage en
occupent 32. Le choix binaire inverse exactement ces signes. La
transformée cosinus est linéaire ; la norme carrée de chaque projection
donne la forme quadratique. ∎

Cette formule relie directement le langage binaire à la réalisation
sonore : les bits commandent les annulations et renforcements des
amplitudes modales. À modèle et dimensions physiques fixés, ils
redistribuent les poids parmi les fréquences permises. L'inversion
simultanée des bits change le signe global du champ, sans changer les
poids.

Un contrôle reproductible compare des sources correspondantes par la
bijection des deux croix, dans les quatre groupes à dix-huit et à
trente. Les huit paires ont des spectres pondérés différents. L'écart
$\frac{1}{2}\sum_{K}^{}\left| W_{K} - W\prime_{K} \right|$ va de 0,434 à
0,595 à dix-huit et de 0,478 à 0,513 à trente. Ces témoins réfutent la
conservation systématique des spectres par cette bijection ; ils ne
classent pas les éventuelles coïncidences. Les seize sons joints
utilisent $f_{K} = 128\sqrt{K}$ Hz, les amplitudes $\sqrt{W_{K}}$ et des
phases nulles. Cette sonification par poids résume la signature ; elle
ne conserve pas les phases spatiales de chaque mode. Les supports nodaux
forcés communs restent présents, tandis que leurs poids et les axes
supplémentaires demandent une classification distincte.

La répartition diagonale mixte garde également un lien sonore avant
assemblage. Pour le contraste source BR=$+ 1$, V=$- 1$, J=$0$, si $u$
orbites diagonales sur $3t^{2}$ portent V, les champs
$F_{\pm} = \left( F \pm F^{180} \right)/2$ de la décomposition par
demi-tour vérifient $\parallel F_{+} \parallel^{2} = 6u$ et
$\parallel F_{-} \parallel^{2} = 24t^{2} - 6u$. Les poids sur K pair et
impair valent donc $u/\left( 4t^{2} \right)$ et
$1 - u/\left( 4t^{2} \right)$. À compensations fixées, les orientations
locales ne changent que $F_{-}$. Cette partie conserve une diagonale
nodale fréquence par fréquence, secondaire pour une source à réflexion
colorée principale, et réciproquement. La partie paire peut combler
cette ligne dans le champ total. La note 41 fournit la preuve et les
sons des sources ; ces parités ne sont pas celles du champ assemblé de
période double.

## 14 Des sources mélangées aux nouveaux motifs unifiés

Le mélange de deux graines de six de \[C, supplément S3.1\] conserve 32
768 sources à réflexion diagonale colorée commune sur les 65 536 couples
du schéma étudié. Parmi elles, 1 024 possèdent tout le support antipodal
uni. Le filtre du théorème 5 s'applique à ces figures régulières, y
compris lorsque leurs parties centrale et périphérique emploient des
croix différentes.

**Corollaire 7.** L'assemblage de ces 1 024 sources, avec les deux
signes médians, donne 512 classes de motifs modulo renommage global des
teintes : 128 dans chaque groupe I à IV.

*Preuve et contrôle.* Les deux figures sources sont indépendantes, la
teinte diagonale commune possède deux choix, l'axe commun deux choix, et
les deux graines possèdent chacune trois bits locaux. Ces paramètres
donnent $4 \times 2 \times 2 \times 2^{6} = 1\, 024$ sources. Le signe
médian double les assemblages. Normaliser la teinte diagonale puis
identifier l'inversion globale du contraste élimine un facteur quatre,
soit 512 classes. Les figures et les signes de réflexion se relisent
dans chaque champ. Le programme énumère ces classes et vérifie leurs
quatre sources numériques, les trois aires, les réflexions et le
demi-décalage. ∎

Le remplacement du demi-tour périphérique par la complémentation globale
préserve la magie et les nombres de paires, mais alterne les deux
couleurs du support antipodal. Les grandes diagonales seules peuvent
rester unies ; le filtre sur le support entier exclut alors cette
construction précise. Cela rend visible l'interdépendance entre le choix
d'antipode et l'unification.

Le supplément S3.2 de \[C\] fournit une autre sous-famille, dans laquelle
chaque bloc de trois appartient au dictionnaire des graines initiales. À
croix, axe principal et J fixés, ses $2t^{2} + t$ bits donnent notamment
$2^{21}$ sources à dix-huit. Leurs phases et triplets permettent de
nouvelles réalisations, dont un témoin ne se regroupe pas en neuf
graines de six du corpus initial. Ces sources à support uni sont admises
par le théorème 5. Les périodes et axes supplémentaires de cette
sous-famille sur les croix constantes sont classifiés en section 16. Les
coïncidences sonores générales restent à étudier.

Les règles de symétrie peuvent évoluer avec le mélange. L'axe coloré
commun est ici une classe définie et contrôlée ; d'autres placements
doivent être étudiés avec leur propre groupe de symétrie. La comparaison
sonore doit conserver cette information, en plus de la graine, des
phases et des opérations de respiration.

## 15 Les paramètres et leur information récupérable

Nous conservons la fiche commune : paramètres, figure, symétries,
respiration, axes, coefficients spectraux, information récupérable. Le
décodage du champ fusionné utilise les quatre cellules d'une orbite :
les égalités de teintes distinguent les types
$\mathsf{h},\mathsf{v},\mathsf{d}$ ; les réflexions déterminent le
groupe ; la première cellule de chaque mot vertical restitue son bit
après normalisation. Cette lecture vaut aussi pour les figures
régulières non constantes du support périodique. Les 17 984 figures
régulières à dix-huit ne se réduisent donc pas aux deux croix
constantes.

**Proposition 8.** Pour un même mot local, les partenaires I et II sont
reliés par une translation de $n = 6t$ lignes. Leurs coefficients
vérifient $C_{mn}^{II} = ( - 1)^{m/2}C_{mn}^{I}$ pour les indices pairs
; leurs modules et poids spectraux sont identiques. La translation
simultanée $(n,n)$ inverse plutôt le contraste et complète tous les
bits.

*Preuve.* Le renversement de la source qui change le signe diagonal
échange les deux grandes rangées de blocs de l'assemblage. Dans la base
cosinus à indices pairs, la translation de $N/2$ multiplie le facteur de
ligne par $( - 1)^{m/2}$. L'inversion simultanée est la transposition
des deux teintes définie par le demi-décalage. La transformée cosinus
orthonormale est inversible : ses coefficients signés et adressés
permettent donc de reconstruire le champ, puis de relire les paramètres.
Les poids regroupés par fréquence n'en conservent pas tous les signes ni
toutes les adresses. ∎

Les corpus des dossiers 46--47 contrôlent cet aller-retour à dix-huit et
trente, sur les deux croix et sur des figures régulières nouvelles.
Leurs tailles choisies ne définissent pas une suite de dénombrements
totaux. La famille des blocs de trois est le noyau binaire de rang
$t(t - 1)$ décrit dans \[C\] ; elle se combine aux équations des axes
par élimination sur $\mathbb{F}_{2}$.

## 16 Les strates organisées par les diviseurs impairs

Fixons une croix constante, J uniforme, un groupe I ou II et le premier
bit nul. Les rotations et translations ne sont pas identifiées. Deux
familles sont considérées : la famille libre, de dimension $3t^{2} - 1$,
et le dictionnaire des blocs de trois, de dimension $2t^{2} + t - 1$.
Nous appelons axes certifiés les droites H, V et à $\pm 45^{\circ}$ dont
la réflexion inverse l'extension paire périodique du contraste. Cette
définition ne prétend pas inventorier toutes les lignes nodales
accidentelles.

**Théorème 9.** La période entière minimale commune dans les deux
directions vaut $12d$, avec $d \mid t$. Dans le carré de côté $N = 12t$,
les nombres d'axes certifiés sont

$$a_{I}(t,d) = 4t/d,\quad\quad a_{II}(t,d) = 4t/d - 2.$$

Leurs positions sont $x - y = 6dj$ et $x + y = 6dj$ : j impair dans I,
pair dans II, en retenant les droites qui coupent l'intérieur du carré.

*Preuve.* La transposition échange les deux directions, donc leurs
périodes minimales sont égales. La période p divise N et conserve le
support nul $f(r) = f(c)$, dont les classes ont période minimale six.
Ainsi p=6h avec h divisant 2t. Si h était impair, n=6t serait une
période dans chaque direction, contrairement à l'inversion par $(n,n)$.
Donc p=12d et d divise t.

Une réflexion $x - y = a$ compose la transposition de signe $\eta$ avec
la translation $(a, - a)$. La conjugaison par une réflexion paire au
bord donne $(a,a)$ de même signe ; la composition impose que 2a soit une
période. Ainsi a=6dj. Le demi-décalage à la racine change le signe par
$( - 1)^{j}$, d'où la condition $\eta( - 1)^{j} = - 1$. Le même
raisonnement s'applique à x+y=s. Pour u=t/d impair, I possède 2u droites
de chaque orientation, II en possède 2u−1. Une réflexion horizontale
antisymétrique donnerait une anti-période p/2 ; sa transposée donnerait
la même anti-période verticale. Leur produit conserverait le champ sous
$(n,n)$, contradiction. Les orientations H et V sont donc absentes. ∎

**Proposition 10.** Si $P_{d}$ désigne les motifs ayant 12d pour
période, la restriction au carré de côté 12d et sa répétition impaire
sont inverses et conservent le dictionnaire des blocs de trois. Avec

$$A_{d}^{libre} = 2^{3d^{2} - 1},\quad\quad A_{d}^{(3)} = 2^{2d^{2} + d - 1},$$

on a $P_{d} \cap P_{e} = P_{\gcd(d,e)}$ et le nombre de motifs de
période minimale 12d est

$$B_{d} = \sum_{e \mid d}^{}\mu(d/e)A_{e}.$$

*Preuve.* Comme t/d est impair, la translation 6t se réduit à 6d modulo
12d. Les cellules réfléchies de la petite et de la grande source sont
congrues modulo 12d ; elles conservent les mêmes types d'orbites. Le
décodage local reconstruit donc une source de même croix et de même
groupe. Les bords sont des multiples de trois, et le dictionnaire est
fermé par les réflexions et la complémentation des bits ; la condition
locale est conservée dans les deux sens. Deux périodes entières
engendrent leur PGCD par combinaison des translations. Enfin
$A_{d} = \sum_{e \mid d}^{}B_{e}$ ; l'inversion de Möbius donne la
formule. ∎

Dans III et IV, l'extension paire a période minimale 2N : sa relation
sous demi-décalage contient le signe des deux demi-domaines ; une
période devrait conserver ce signe, donc être multiple de N, mais N est
une anti-période. Il reste exactement les deux médianes dans III,
auxquelles IV ajoute les deux diagonales principales. La preuve
détaillée et les systèmes affines indépendants sont conservés dans les
dossiers 48--49.

À dix-huit et trente, t=3 et 5 sont premiers : le noyau d=1 contient
quatre mots normalisés par croix et groupe dans chacune des deux
familles ; les autres ont d=t. À cinquante-quatre, t=9, les racines
1,3,9 donnent les nombres d'axes I 36,12,4 et II 34,10,2. La strate
intermédiaire compte $2^{26} - 4$ mots libres ou $2^{20} - 4$ mots du
dictionnaire. À t=15, les racines 1,3,5,15 fournissent deux étages
intermédiaires non emboîtés ; leur intersection est le noyau d=1. Neuf
désigne ici le multiplicateur impair, pas un carré source d'ordre neuf.

## 17 Ce que le spectre retrouve de la strate

Pour u=t/d, la répétition de la racine donne exactement

$$C_{ua,ub}^{(t)} = uC_{a,b}^{(d)},\quad\quad W_{u^{2}K}^{(t)} = W_{K}^{(d)},$$

avec coefficients nuls hors des indices transportés. Les indices impairs
sont déjà nuls dans I/II. Le facteur u vient de la normalisation
orthonormale en deux dimensions et disparaît des poids. À domaine
physique fixé, les fréquences sont multipliées par u en acoustique et
par u² dans le modèle de plaque. À maille physique fixée,
l'agrandissement du domaine compense ces facteurs.

**Théorème 11.** Si p est premier congru à 3 modulo 4 et divise t, les
poids non nuls déterminent la partie p-primaire de u par

$$v_{p}(u) = \min\left( v_{p}(t),\frac{1}{2}\min_{W_{K} > 0}v_{p}(K) \right).$$

Si tous les facteurs premiers de t sont de ce type, le support des poids
retrouve la strate d. Le bit distinguant I de II restitue alors la
configuration d'axes certifiés.

*Preuve.* Pour les indices pairs m=2a, n=2b, la période minimale se lit
dans le PGCD de N et de tous les indices réduits a,b non nuls. Pour p
congru à 3 modulo 4,
$v_{p}\left( a^{2} + b^{2} \right) = 2\min\left( v_{p}(a),v_{p}(b) \right)$
: après extraction de la puissance commune, une divisibilité
supplémentaire ferait de −1 un carré modulo p. Le facteur quatre de K ne
change pas ces valuations impaires. Le minimum sur le support spectral
donne donc la formule. Les termes $C_{mn}^{2}$ étant positifs, le
regroupement ne peut supprimer un indice présent. ∎

**Proposition 12.** Définissons $L_{u} = \sum_{u^{2} \nmid K}^{}W_{K}$
et la projection $\Pi_{u}$ par moyenne des $u^{2}$ copies périodiques de
côté N/u. Pour u impair composé seulement de premiers congrus à 3 modulo
4,

$$L_{u} = \frac{\parallel F - \Pi_{u}F \parallel^{2}}{\parallel F \parallel^{2}}.$$

Pour u impair quelconque, le membre gauche est seulement inférieur ou
égal au membre droit.

*Preuve.* La projection retient les indices divisibles par u. Pour les
premiers considérés, la somme de deux carrés est divisible par u²
exactement lorsque les deux indices sont divisibles par u. Parseval
donne l'égalité. Sans cette condition, la divisibilité des deux indices
suffit mais n'est plus nécessaire, d'où la borne. ∎

Les contrôles du dossier 50 portent sur 136 représentants spectraux à
t=9 et 200 à t=15, accompagnés de leurs partenaires I/II, et seize
contrôles à t=21. Pour le facteur 5, une inégalité stricte apparaît dans
128 cas sur les 200 testés ; cela ne démontre pas une collision de
strates. L'absence de coïncidence supplémentaire dans ces échantillons
ne prouve pas l'injectivité globale des poids.

## 18 Un filtre régional et son raccord aux motifs historiques

L'égalité globale des trois aires reste la contrainte de la source. Nous
proposons maintenant une sélection plus forte : demander trois aires
égales dans **chaque région** découpée par les axes certifiés. Elle
n'est pas une redéfinition des critères historiques. La mesure concerne
les aplats de cellules, avec demi-cellules aux frontières obliques ;
elle ne confond pas leurs aires avec celles des domaines nodaux de
l'interpolant continu.

**Théorème 13.** Dans les deux croix constantes, J uniforme et I/II,
soit d la racine primitive et

$$S_{d} = \sum_{(i,j):\,\mathsf{v},\ i < j}^{}( - 1)^{b_{ij}}.$$

Pour toute région Ω entre axes, on a

$$\frac{A_{J}(\Omega)}{A(\Omega)} = \frac{1}{3},\quad\quad\frac{\left| A_{X}(\Omega) - A_{V}(\Omega) \right|}{A(\Omega)} = \frac{2\left| S_{d} \right|}{9d^{2}}.$$

L'équilibre régional exact équivaut à S_d=0. Le nombre de signes est
$\left( 3d^{2} - 1 \right)/2$ dans la première croix, impair, et
$\left( 3d^{2} + 1 \right)/2$ dans la seconde, pair. La première croix
est donc exclue par ce filtre local ; la seconde admet des solutions,
sans différence entre leurs équilibres globaux.

*Preuve.* Dans la source de côté n=6d, prendre le triangle de coin
x+y\<n. Pour une position verticale (i,j), les deux cellules supérieures
gauches de l'orbite et de sa transposée apportent $2\sigma$. Les deux
autres coins apportent encore $2\sigma$ si i\<j, et $- 2\sigma$ si i\>j.
La contribution au triangle est donc $4\sigma$ ou zéro : son intégrale
de contraste vaut 4S_d. Son aire vaut 18d² ; la réflexion dans x+y=n
partage aussi le support J en deux parts, donc J y occupe un tiers.

L'extension paire transforme quatre copies de ce triangle en un losange
de la grille d'axes I, d'aire 72d² et d'intégrale 16S_d. Les réflexions
dans les axes relient les losanges voisins, inversent F et conservent J.
Les réflexions paires aux bords donnent les mêmes proportions dans les
moitiés et quarts. II est la translation de I de 6d dans une direction
et a les mêmes proportions absolues. Le quotient des intégrales et aires
donne la formule.

Découper le quotient en blocs de trois donne trois positions verticales
supérieures par paire de blocs distincts, soit $3d(d - 1)/2$. Les d
blocs diagonaux alternent les plis 012 et 210 ; ils apportent
$(3d - 1)/2$ positions dans la première croix et $(3d + 1)/2$ dans la
seconde. D'où les nombres de signes. Une somme impaire de signes ±1
n'est pas nulle. ∎

Avec u=t/d, I découpe le carré en $2u^{2} - 2u + 1$ losanges entiers,
$4(u - 1)$ demi-losanges et quatre quarts ; II en $2u(u - 1)$ losanges
et 4u moitiés. Leurs aires respectives sont 72d²,36d²,18d². La mesure
quadratique régionale vaut

$$\frac{\sum_{\Omega}^{}\left( A_{X} - A_{V} \right)^{2}/A(\Omega)}{\parallel F \parallel^{2}} = \frac{2S_{d}^{2}}{27d^{4}}.$$

**Corollaire 14.** Pour la seconde croix, poser a=(3d²+1)/2 et E=3d²
dans la famille libre, E=2d²+d dans les blocs de trois. À groupe fixé et
premier bit nul, le nombre de mots régionalement équilibrés est

$$A_{d}^{eq} = 2^{E - a - 1}\binom{a}{a/2},\quad\quad B_{d}^{eq} = \sum_{e \mid d}^{}\mu(d/e)A_{e}^{eq}$$

pour les mots de période minimale 12d dans la seconde formule.

*Preuve.* Dans le dictionnaire, les trois bits supérieurs de chaque
paire de blocs et sa phase sont libres ; les trois bits de chaque bloc
diagonal le sont aussi. La projection sur les a positions supérieures
est surjective et ses fibres ont $2^{E - a}$ éléments. Fixer le premier
bit à zéro laisse choisir a/2 uns parmi a−1 positions, soit la moitié du
coefficient central. Le filtre de poids constant n'est pas en général un
sous-espace binaire. Lors d'une répétition impaire, les carrés entiers
du triangle ont intégrale nulle et les demi-carrés de son bord apportent
alternativement $+ 4S_{e}, - 4S_{e},\ldots, + 4S_{e}$. Ainsi S_d=S_e ;
le filtre se conserve dans les deux sens et l'inversion de Möbius
s'applique. ∎

À dix-huit, les comptes sont 14 057 472 dans la famille libre et 219 648
dans les blocs de trois ; les nombres primitifs sont respectivement 14
057 470 et 219 646. Le parcours exhaustif des $2^{20}$ mots normalisés
du second code retrouve ce compte. À trente, les comptes sont
$2^{36}\binom{38}{19}$ et $2^{16}\binom{38}{19}$. Ces nombres concernent
une croix, un groupe et J fixés ; ils ne sont pas ceux des 256 sources
historiques.

Pour le raccord aux données historiques, la teinte fixée par la
respiration est repérée avant le renommage global : elle peut être jaune
ou verte. La comparaison normalise son rôle en J et laisse libre le
signe global du contraste, sans modifier les lectures numériques
sources.

Le raccord historique est exact : le filtre retient **quatre des seize
représentations**, soit **deux des huit classes** à permutation des
teintes près. Elles occupent les cases (5,1),(5,8),(6,1),(6,8) du
référent de l'échiquier, en numérotation commençant à un. Les seize
restent toutes unifiées et globalement équilibrées. Les deux classes
retenues, mots 010 et 011 dans la seconde croix, ont respectivement huit
et cinq fréquences. La sélection ne fixe donc pas un spectre unique.

![](figures/unified-fr/rId55.png){width="5.855555555555555in"
height="5.855555555555555in"}

Figure 6. Les seize représentations historiques. Les quatre cadres verts
passent le filtre régional ; les autres conservent l'équilibre global et
le demi-décalage historiques. Les coordonnées se rapportent au référent
numérique de l'échiquier.

Dans les 128 classes élargies, 32 correspondent aux deux croix
constantes dans I--IV. Seize sont dans I/II et couvertes par ce théorème
; quatre de ces seize passent le filtre. Cette portée initiale est
étendue à toutes les 128 classes en section 19 ; aucune de ces 112
classes n'est exclue par défaut. Les identifiants techniques des classes
retenues sont 36,40,68,72 ; les historiques sont 36 et 68, et leurs
partenaires II respectifs 72 et 40. Les positions de planche et les
numéros du corpus sont des repères différents.

Pour le masque χ_T des fractions de cellules dans le triangle de coin de
la racine, Parseval donne

$$4S_{d} = \langle F,\chi_{T}\rangle = \sum_{m,n}^{}C_{mn}Q_{mn},\quad\quad Q = DCT\left( \chi_{T} \right).$$

Les coefficients signés et adressés retrouvent ainsi le filtre par une
forme linéaire. La détermination de S_d² par les seuls poids W_K n'est
pas établie. Quatre paires primitives à dix-huit et trente montrent
qu'un seul bit peut modifier l'équilibre régional et les poids sans
changer les axes ; les grilles, coefficients et preuves détaillées sont
joints dans les dossiers 52--53.

## 19 Extension du filtre régional aux quatre groupes

Le filtre régional proposé en section 18 s'étend maintenant aux quatre
groupes du corpus historique. Il reste distinct de l'équilibre global
des sources et de la propriété unified. Le découpage exact par les axes
certifiés, avec fractions de cellules aux frontières, donne :

  -----------------------------------------------------------------------
  Groupe                          Classes examinées   Classes retenues
  ------------------------------- ------------------- -------------------
  I                               32                  10

  II                              32                  10

  III                             32                  32

  IV                              32                  10

  Total                           128                 62
  -----------------------------------------------------------------------

**Proposition 15.** Dans le cube historique des six signes, le filtre
régional est automatique dans III. Dans I, II et IV, il équivaut à trois
signes positifs et trois signes négatifs, avec les supports et signes de
référence du dossier 55. Il retient vingt mots sur soixante-quatre, soit
dix classes modulo inversion globale.

*Preuve.* Écrivons $F = \sum_{i = 1}^{6}\sigma_{i}M_{i}$, avec
$\sigma_{i} \in \{ - 1,1\}$. Les supports $M_{i}$ sont disjoints et le
calcul exact vérifie que les soixante-quatre mots décrivent tout le
groupe, avant inversion globale. Les six vecteurs de masses régionales
sont identiques : en unités de demi-cellule, $(4,4, - 16,4,4)$ dans I,
$(8, - 8, - 8,8)$ dans II et $(4, - 4, - 4,4,4, - 4, - 4,4)$ dans IV ;
ils sont nuls dans III. La teinte fixe occupe un tiers de chaque région.
L'égalité des deux autres aires équivaut donc à $\sum\sigma_{i} = 0$,
sauf dans III où elle est automatique. Le compte est
$\binom{6}{3}/2 = 10$. Les polygones et leurs intersections avec les
cellules sont calculés rationnellement dans le dossier 55. ∎

**Proposition 16.** Dans les deux croix constantes à tout ordre source
$6t$, $t$ impair, les colorations du groupe III sont régionalement
équilibrées dans les quatre quadrants. Dans IV, l'équilibre des huit
triangles délimités par les médianes et diagonales équivaut à
$S_{t} = 0$, avec le même défaut relatif
$2\left| S_{t} \right|/\left( 9t^{2} \right)$ que dans I et II.

*Preuve.* Chaque quadrant de III est une copie de la source globalement
équilibrée, avec réflexion et échange éventuel des deux teintes
variables. Dans IV, chaque triangle, d'aire $18t^{2}$, se ramène par
réflexion à un triangle de coin du calcul de la section 18 ; l'intégrale
de contraste vaut en valeur absolue $4\left| S_{t} \right|$ et la
troisième teinte occupe le tiers. Les huit triangles sont ainsi traités.
∎

La première croix a un nombre impair de signes dans $S_{t}$ et échoue au
filtre dans I, II et IV. La seconde a $a = \left( 3t^{2} + 1 \right)/2$
signes, en nombre pair. Avec $E = 3t^{2}$ dans la famille libre et
$E = 2t^{2} + t$ dans le code des blocs de trois, son nombre de
paramètres équilibrés normalisés par groupe est

$$A_{t} = 2^{E - a - 1}\binom{a}{a/2}.$$

Les deux croix et les quatre groupes réunis donnent $2^{E} + 3A_{t}$
paramètres équilibrés parmi $2^{E + 2}$, avant toute équivalence
supplémentaire entre constructions. À six, ce sous-ensemble compte 14
paramètres sur 32 ; il ne doit pas être confondu avec les 62 classes sur
128 du corpus historique élargi. À dix-huit, les comptes sont 176 390
144 sur 536 870 912 dans la famille libre et 2 756 096 sur 8 388 608
dans le code des blocs de trois. Les strates de périodes de I/II ne sont
pas transférées à III/IV.

## 20 Des classes retenues au son et à l'information récupérable

**Proposition 17, corpus fini à douze.** Les 128 classes historiques
donnent 96 spectres radiaux distincts. Les 62 classes régionalement
équilibrées en donnent 52. Toute collision est une paire I/II par
translation de six lignes, à inversion globale du contraste près. Aucun
spectre radial n'est partagé par une classe équilibrée et une classe
déséquilibrée.

Les 62 classes se répartissent en dix classes de I, dix de II,
trente-deux de III et dix de IV. Les dix spectres de I sont ceux de II ;
les autres sont distincts. Le spectre radial et, dans les paires
ambiguës, un bit I/II déterminent donc la classe graphique dans ce
corpus. Ils ne déterminent pas une source numérique unique. L'absence de
collisions supplémentaires n'est pas établie à dix-huit ou trente.

*Vérification exacte.* La DCT-II orthonormale est calculée dans
$\mathbb{Q}\left( \sqrt{2},\sqrt{3} \right)$. Chaque coefficient s'écrit
$\left( a + b\sqrt{2} + c\sqrt{3} + d\sqrt{6} \right)/96$, avec quatre
entiers. Les poids normalisés ont un dénominateur commun $96^{3}$,
l'énergie du contraste valant 96. Les égalités et les zéros sont
comparés sur ces entiers, sans seuil flottant. La comparaison exhaustive
avec les 128 grilles et la vérification directe des 32 paires par
translation sont jointes au dossier 56. ∎

Le support seul est insuffisant : les 32 motifs de III ont les mêmes
dix-neuf fréquences et des poids tous différents ; les 32 motifs de IV
ont les mêmes quatorze fréquences, dont dix distributions seulement
passent le filtre régional. La reconnaissance de l'équilibre démontrée
ici passe par le dictionnaire fini des poids ; la section 21 établit la limite d’une reconnaissance générale par les seuls poids.

Une sonification additive utilise les amplitudes $\sqrt{W_{K}}$ et une
phase nulle commune. Deux échelles sont fournies : $f_{K} = 128\sqrt{K}$
Hz dans le modèle acoustique et $f_{K} = 64K$ Hz suivant la loi de
plaque idéale. Elles placent $K = 4$ à 256 Hz. Dix WAV sont joints, cinq
classes selon chacune des deux lois ; I-36 et II-72 produisent
exactement les mêmes échantillons.

Le retour depuis les échantillons PCM estime les amplitudes, normalise
leurs carrés et retrouve les dix signatures dans le dictionnaire, avec
une erreur euclidienne maximale de $8,76 \times 10^{- 6}$. Le récepteur
connaît les fréquences, l'échelle et la synchronisation. La diffusion et
la mesure sur un dispositif physique restent à effectuer. La distance
minimale numérique entre les 52 signatures vaut environ 0,1544683 ; les
20 800 contrôles de perturbations directement sur les poids, jusqu'à une
norme de 0,07, sont correctement décodés. Ces normes ne sont pas des
niveaux de bruit acoustique.

Les sections 21 à 25 répondent maintenant à cette question dans le code des blocs de trois et ajoutent des filtres directionnels de remplissage.

## 21 Ambiguïtés spectrales aux ordres dix huit et trente

**Proposition 18.** Dans le code des blocs de trois à l'ordre source dix-huit, après identification des partenaires I/II, il existe exactement 128 paires supplémentaires de motifs ayant le même spectre radial. Les deux membres de chaque paire appartiennent au groupe I et à une même croix, avec 64 paires par croix. Leurs modules DCT-II coïncident coefficient par coefficient. Vingt-deux paires possèdent exactement un membre régionalement équilibré. Le filtre régional ne retient aucune paire complète. À l'ordre trente, il existe deux motifs distincts du groupe I sur la seconde croix, tous deux régionalement équilibrés et de période minimale soixante, ayant encore les mêmes modules DCT-II coefficient par coefficient.

*Vérification exacte.* Le parcours à dix-huit couvre les deux croix et les groupes I, III, IV, soit $6\times2^{20}$ représentants. L'égalité spectrale entraîne celle des empreintes dans un corps fini. Les 128 classes candidates sont toutes des paires et chacune est certifiée dans l'anneau cyclotomique d'ordre 144. À trente, la paire équilibrée est certifiée à l'ordre cyclotomique 240. Les étiquettes sources, les carrés numériques, les périodes et les aires sont vérifiés séparément. Les données et les programmes sont détaillés en complément C1. ∎

La reconstruction par spectre radial dans le corpus fini à douze, proposition 17, se prolonge donc différemment selon l'ordre. À dix-huit, le spectre distingue les membres du code déjà reconnus régionalement équilibrés, avec le bit I/II de la proposition 8. À trente, le spectre et les axes certifiés laissent subsister une ambiguïté dans ce même sous-ensemble. Dans la sonification additive à phase nulle fondée sur les poids, les deux motifs de la paire produisent le même signal.

Les paires déséquilibrées donnent une autre limite de la reconnaissance. Sur la seconde croix à trente, un motif de période soixante présente les aires $(600,600,600)$ dans le losange central, et un partenaire de mêmes modules les aires $(616,584,600)$. Sur la première croix, deux partenaires ont $(592,608,600)$ et $(624,576,600)$. Le contraste signé conserve l'information nécessaire à la forme linéaire de la section 18.

## 22 Gnomons et ordre des teintes du centre vers le bord

Dans le groupe I, centrer les coordonnées au centre du carré assemblé et poser $D_r=\{(x,y):|x|+|y|\le r\}$, avec $0\le r\le n$. Les aires concernent les cellules remplies et leurs fractions exactes aux frontières. Écrivons $A_c(r)$ pour l'aire de la teinte $c$ dans $D_r$.

**Proposition 19.** Sur les deux croix constantes, à tout ordre source $n=6t$ avec $t$ impair et couverture antipodale $J$ uniforme, on a

$$A_J(3k)=6k^2,\qquad A_J(3k)-A_J(3k-3)=6(2k-1),\qquad 1\le k\le2t.$$

*Preuve.* Dans un quadrant, le support est $f(i)=f(j)$, avec $f(i)=\min(i\bmod6,5-i\bmod6)$. Chaque bloc aligné de trois contient une cellule $J$ par ligne et colonne. Un bloc entier apporte trois cellules sur neuf. Sur le bord du triangle $x+y\le3k$, chaque demi-bloc de neuf cellules a une aire $9/2$. Selon les deux sens de pliage, les trois cellules $J$ sont disposées sur une diagonale ou sur l'autre. Le premier cas apporte une cellule entière et une demi-cellule, le second trois demi-cellules. Leur aire vaut toujours $3/2$. Le tiers est donc conservé dans le triangle puis dans ses quatre copies. Le losange a aire $2(3k)^2$ et la différence donne la couronne. ∎

Nous ajoutons un critère de remplissage spatial. Une orientation des teintes satisfait la **dominance périphérique** si

$$A_X(r)\le A_V(r)\quad\text{pour tout }r\in[0,n],\qquad A_X(n)=A_V(n),$$

avec une inégalité stricte pour au moins un rayon. Ainsi, à chaque seuil, le déficit intérieur de $X$ égale son excédent extérieur par rapport à $V$. Aux rayons multiples de trois, la proposition 19 identifie aussi ce déficit à l'écart au tiers. Cette compensation spatiale prolonge la motivation de remplissage par grands et petits termes. La magie des sources reste contrôlée par les équations de signes de [C].

Pour étudier la direction, nous découpons l'octant $0\le y\le x$, $x+y\le n$, par des rayons issus du centre, puis transportons les secteurs par les symétries du groupe I. Dans chaque secteur $T$, on peut comparer les fractions cumulées $A_X(T\cap D_r)/A_X(T)$ et $A_V(T\cap D_r)/A_V(T)$. Le filtre final exige les trois aires égales dans $T$ et la dominance périphérique non constante dans chaque secteur. Les positions des coupes font partie de la définition du corpus.

## 23 Corpus directionnels et comparaison aux blocs de six

La régularité ligne par ligne du quotient impose $t$ orbites de chaque type. Les deux croix constantes la satisfont déjà. Elle permet de conserver $H=V=D=6t^2$ lors de la sélection des remplissages.

**Proposition 20, dénombrements finis.** Sur la seconde croix, dans le groupe I et le code des blocs de trois, les comptes suivants sont exhaustifs. Les coordonnées restent fixées. L'échange global $X/V$ est identifié, et le sens centre-bord sélectionne son représentant.

| Filtre | Source 18 | Source 30 |
|---|---:|---:|
| Tiers régionaux dans le losange | 219 648 | 2 316 387 208 396 800 |
| Tiers et dominance périphérique dans le losange | 41 569 | Existence certifiée |
| Tiers dans chaque secteur et dominance dans chaque secteur | 172 | 379 920 |

À dix-huit, la coupe de l'octant passe par $(12,6)$, donc $y=x/2$. Les 172 motifs ont période minimale 36. À trente, les coupes passent par $(24,6)$, $(21,9)$ et $(18,12)$. Leurs quatre secteurs ont les aires $90,45,45,45$ et le support $J$ y occupe $30,15,15,15$. À six, la coupe $y=x/2$ laisse deux motifs aux tiers régionaux et à dominance globale, et zéro après le filtre sectoriel.

*Méthode de comptage.* Les groupes de blocs disjoints ont huit mots sur chaque bloc diagonal et seize sur chaque couple transposé. Le compteur parcourt ces domaines avec des bornes entières sur les sommes restantes. Les aires sont quadratiques par morceaux en rayon. Le test exact du sommet intérieur de chaque morceau vérifie l'inégalité pour tous les rayons. Deux ordres de parcours retrouvent $379\,920=16\times23\,745$. Le même compteur retrouve 172 à dix-huit. Les détails, échelles et conditions de non-nullité sont en C3. ∎

La divisibilité par seize est une propriété du cardinal de ce corpus. Une action géométrique libre de quatre bits sur l'ensemble reste à établir. Les découpages à dix-huit et trente sont différents et explicitement spécifiés. La coupe $y=x/2$ à trente échoue déjà sur le tiers de $J$, avec des aires $49{,}25$ et $25{,}75$ au lieu de 50 et 25 dans les deux secteurs.

La famille synchronisée par miroirs de blocs de six se compare dans le même périmètre.

| Filtre dans la seconde croix et le groupe I | Blocs de six à 18 | Blocs de six à 30 |
|---|---:|---:|
| Tous les motifs de cette famille | 32 | 1 024 |
| Tiers régionaux dans le losange | 16 | 512 |
| Avec dominance périphérique globale | 12 | 163 |
| Avec tous les filtres sectoriels retenus | 0 | 0 |

Chaque source reconstruite est magique et ses blocs de trois appartiennent au dictionnaire. Les corpus directionnels utilisent donc des variations internes plus fines que les miroirs synchronisés d'une même graine de six. Les nombres 2 048 et 65 536 comptent, quant à eux, toutes les colorations sources de cette famille à dix-huit et trente, avec les deux croix et les deux réflexions.

## 24 Compensations coordonnées et octet conditionnel

Le résultat principal de cette section est la partition explicite du corpus équilibré dans le losange entier en familles de 256, aux ordres 18, 30 et 42 (§24.5). Cette construction fournit le cadre de l’expérience sonore (§24.7).

Des miroirs de triplets peuvent compenser leurs contributions d'aire. Un témoin du corpus à trente admet les trois renversements coordonnés des couples $(0,2)/(2,0)$, $(0,3)/(3,0)$ et $(1,4)/(4,1)$, avec indices depuis zéro. Appliqués séparément, ils font échouer les contraintes. Leurs variations dans les trois premières équations d'aire normalisées sont $(-10,138,36)$, $(-2,42,0)$ et $(12,-180,-36)$, dont la somme est nulle. Le quatrième secteur et $S_5$ sont conservés. Les deux profils continus satisfont les inégalités. Les essais de miroirs sur au plus quatre groupes donnent des composantes de tailles variées, jusqu'à douze motifs.

**Théorème 21, octet conditionnel à trente.** Il existe dans le corpus de la proposition 20 une sous-famille librement paramétrée par huit bits, soit 256 motifs. Ses transformations sont huit involutions commutantes et indépendantes sur cette sous-famille. Les sources sont magiques avec $H=V=D=150$ et les motifs ont période minimale 60.

| Groupe de blocs du quotient | Nombre de choix locaux | Bits |
|---|---:|---:|
| $(0,2)/(2,0)$ | 2 | 1 |
| $(0,3)/(3,0)$ | 2 | 1 |
| $(0,4)/(4,0)$ | 4 | 2 |
| $(2,2)$ | 2 | 1 |
| $(3,3)$ | 2 | 1 |
| $(3,4)/(4,3)$ | 2 | 1 |
| $(4,4)$ | 2 | 1 |

*Preuve.* Les domaines locaux explicites de C5 forment un produit cartésien de cardinal $2\cdot2\cdot4\cdot2\cdot2\cdot2\cdot2=256$. Les deux bits du domaine à quatre choix agissent par inversions coordonnées de bits du code. Les groupes occupent des sites disjoints. Le codage est injectif et chaque transformation est une translation binaire indépendante. Chaque domaine appartient au dictionnaire et ses choix conservent les équations d'aire finales. Pour les profils intermédiaires, on majore chaque coefficient de Bernstein par la somme des maxima locaux. Les polynômes majorants sont non positifs sur tous les intervalles. Le seul coefficient central positif vaut 20 avec extrémités $-76,-140$, et $20^2\le(-76)(-140)$ certifie aussi cet intervalle. Les contrôles entiers reconstruisent indépendamment les 256 carrés et vérifient la période minimale. ∎

Ce théorème établit un octet local dans une famille à contraintes fortes. Les huit choix portent sur le remplissage interne de sept groupes. Leur identification avec les huit rôles historiques, croix, réflexion, couverture et choix locaux, reste à étudier. Douze familles affines de 256 ont été trouvées dans les grandes composantes examinées. Elles se recouvrent et leur réunion contient 1 920 motifs. L'action de cet octet est conditionnée par les autres blocs fixés et par les domaines de choix indiqués en C5.

## 24.1 Vérification XOR et obstruction aux remplacements locaux

Les §§24.1–24.4 documentent une recherche distincte sur le corpus sectoriel d’ordre 30. La divisibilité du dénombrement par seize est établie. Les actions locales, les obstructions et la couverture partielle laissent ouverte l’explication structurelle du facteur seize pour le corpus entier.

Dans le codage des indices d'options sur 55 bits, le stabilisateur par translations XOR du corpus directionnel C de 379 920 motifs est trivial : H(C)={0}. Le résultat, déjà conservé dans le certificat d'étude du comptage, a été reproduit avec un certificat exhaustif de rejet de tous les candidats non nuls. Il exclut une explication du facteur 16 par quatre translations XOR fixes de ce code, sans exclure d'autres actions géométriques ou conditionnelles. Le sous-espace V de rang huit de l'octet explicite découpe C en 20 599 intersections non vides avec des classes affines, dont exactement trois de taille 256 et cinquante de taille un. Il ne fournit donc pas une partition globale en orbites de seize, même en autorisant des déplacements conditionnels qui resteraient dans V. La raison structurelle générale de 379 920 = 16 × 23 745 demeure ouverte.

Pour le corpus directionnel fixé de 379 920 mots, soit G_k le graphe reliant deux mots qui ne diffèrent que sur au plus k des quinze groupes locaux d'options. Les composantes de G_4 sont au nombre de 33 ; quatre ont taille impaire : 177, 303, 1 095 et 363 035. La fermeture d'un témoin impair de 177 mots est certifiée séparément pour les 1 365 quadruples de groupes. Toute transformation obtenue par des enchaînements de ces déplacements conserve chaque composante. Une action libre d'ordre 16 par de telles transformations est donc impossible. Ce résultat exclut notamment les compositions de miroirs ou substitutions conditionnels qui changent chacun au plus quatre groupes dans le codage fixé. Il n'exclut pas les transformations coordonnées sur cinq groupes ou davantage. La divisibilité totale par seize reste certifiée, mais son explication structurelle générale reste ouverte.

## 24.2 Seuil de six groupes et familles de huit

Le graphe reliant les mots du corpus directionnel qui diffèrent sur au plus cinq groupes locaux a exactement deux composantes, de tailles 168 et 379 752, toutes deux congrues à 8 modulo 16. La première est caractérisée par l'option 14 du groupe (0,1)/(1,0). La distance minimale entre ces composantes est six ; 5 392 paires la réalisent, et le graphe à six groupes est connexe. Les changements sur cinq groupes au plus ne peuvent donc pas engendrer une action libre d'ordre seize ; le seuil six concerne l'accessibilité et ne construit pas une telle action. La composante de 168 mots possède un stabilisateur XOR de rang trois, engendré par les masques 51 539 607 552, 211 106 232 532 992 et 18 014 398 509 481 984. Elle se décompose en 21 orbites de huit mots. Ce résultat explique son facteur huit localement ; le stabilisateur XOR du complément est trivial. La raison structurelle générale du facteur seize du compte total reste ouverte.

## 24.3 Raccord conditionnel de 21 familles de seize

La composante exceptionnelle de 168 mots du graphe à cinq groupes peut être raccordée à 168 partenaires distincts de l'autre composante pour former 21 familles de seize. Soit q l'option du groupe (0,3)/(3,0). La quatrième involution applique le XOR 12 107 064 017 008 pour q=2, et le XOR 26 394 318 879 472 pour q=0 ou 7 ; les autres valeurs sont fixées. Elle commute avec les trois translations diagonales de masques 51 539 607 552, 211 106 232 532 992 et 18 014 398 509 481 984. Les quatre transformations agissent librement sur un domaine saturé de 336 mots, vérifié exhaustivement. Les deux nouvelles règles changent six groupes et correspondent à des inversions de signes sur des supports fixes, non à des miroirs spatiaux. Cette construction explique localement 336=21×16 ; elle ne fournit pas une action libre sur les 379 920 mots ni une explication du facteur seize du compte total.

## 24.4 Couverture partielle et obstruction de rang dix

Les 21 familles de seize du raccord conditionnel sont prolongées par 16 116 familles affines disjointes de taille seize. La couverture certifiée atteint ainsi 258 192 mots sur 379 920, laissant 121 728 mots. Chaque famille est donnée par un mot origine et quatre masques indépendants ; la sélection entre familles concurrentes est gloutonne, sans optimalité revendiquée. Dans le sous-espace W de rang dix engendré par les huit directions conditionnelles d'origine et les deux masques de raccord, les classes affines imposent au moins 111 872 mots non couverts : chaque classe doit conserver au minimum son résidu modulo seize. Cinquante classes sont des singletons dans le corpus entier. Une famille affine de dimension quatre passant par un de ces mots doit donc utiliser quatre directions indépendantes modulo W. La couverture ne fournit pas une explication structurelle du facteur seize du compte total.

## 24.5 Équilibre dans le losange entier aux ordres 18, 30 et 42

Dans la seconde croix, avec le groupe I, la teinte J fixée et le code des blocs de trois, posons $n=6d$ pour $d$ impair. Le code possède $E=2d^2+d$ bits. La projection sur les $a=(3d^2+1)/2$ bits qui contribuent au contraste d’aire est surjective. Chaque fibre est un translaté du noyau de cette projection et possède $2^{E-a}$ éléments. La teinte J occupe déjà un tiers du losange. Les deux autres aires sont égales exactement lorsque $a/2$ bits actifs valent 1.

Fixer à zéro le premier bit actif normalise l’échange global X/V. Il reste $a-1$ bits actifs dont $a/2$ valent 1. Le compte normalisé est donc

$$N_d=2^{E-a}\binom{a-1}{a/2}.$$

| Ordre source | Configurations actives normalisées | Bits libres par configuration | Motifs équilibrés | Familles de 256 |
|---:|---:|---:|---:|---:|
| 18 | $\binom{13}{7}$ | 7 | 219 648 | 858 |
| 30 | $\binom{37}{19}$ | 17 | 2 316 387 208 396 800 | 9 048 387 532 800 |
| 42 | $\binom{73}{37}$ | 31 | 1 874 893 417 091 884 634 727 218 413 568 | 7 323 802 410 515 174 354 403 196 928 |

Aux ordres 30 et 42, huit directions indépendantes du noyau engendrent une action libre dont les orbites ont taille 256. Plus généralement, $E-a=(d^2+2d-1)/2$ vaut au moins huit pour $d$ impair et $d\ge5$. Le choix des huit directions nécessite une base du noyau. Leur identification aux réglages historiques d’ordre 6 reste ouverte.

À l’ordre 18, une fibre donne 128 motifs. Pour construire des familles de 256, on choisit six paires parmi les treize positions actives restantes. On échange les deux bits de chaque paire. Si cette opération fixe le mot, le bit isolé vaut 1 et les six paires comprennent trois paires 00 et trois paires 11. On inverse alors les douze bits appariés. Cette règle est une involution sans point fixe sur les 1 716 mots de poids sept. Après choix d’une section de la projection, on conserve les sept coordonnées du noyau pendant le raccord. Les 858 paires de configurations donnent ainsi 858 familles de 256. Le script joint vérifie l’involution sur les 1 716 mots. L’appariement des positions actives est un choix de la construction.

Ces comptes admettent les répétitions. Aux ordres 18, 30 et 42, l’exigence de période minimale retranche les deux motifs hérités de l’ordre 6. Le compte vaut alors 254 modulo 256. Les 128 remplissages d’une fibre à l’ordre 18 se distinguent des 128 motifs isolés dans le corpus sectoriel de 172 mots.

## 24.6 Comparaison des corpus sectoriels aux ordres 6, 18 et 30

| Ordre source | Découpage de l’octant | Motifs retenus | Reste modulo 16 | Familles disjointes de seize |
|---:|---|---:|---:|---:|
| 6 | Coupe $y=x/2$ | 0 | 0 | 0 |
| 18 | Coupe $y=x/2$ | 172 | 12 | 5 au maximum dans la classe affine XOR |
| 30 | Coupes par $(24,6)$, $(21,9)$ et $(18,12)$ | 379 920 | 0 | 16 137 construites |

À l’ordre 18, le même compteur entier exporte 172 mots distincts sur 21 bits. Le stabilisateur par translation XOR est trivial. Une énumération exhaustive trouve 3 534 familles affines de huit, qui réunissent 170 mots, et 93 familles affines de seize, qui réunissent 128 mots. Elle ne trouve aucune famille affine de 32. Un problème d’empilement binaire sur les 93 familles donne un maximum de cinq familles disjointes, soit 80 motifs sur 172. Les cinq familles sont fournies et la borne d’optimalité est celle du solveur MILP à écart nul.

L’ordre 18 présente donc des familles locales de seize malgré un reste de 12 modulo 16. À l’ordre 30, le compte est divisible par seize et la couverture construite atteint 67,96 %. Les coupes diffèrent entre les deux ordres. Cette comparaison porte sur les corpus sectoriels explicitement définis, avec leurs filtres respectifs. Une comparaison à l’ordre 42 exige un découpage et un corpus sectoriel vérifiés.

## 24.7 De huit réglages géométriques à une expérience sonore

À l’ordre source 18, le corpus équilibré dans le losange entier se décompose en 858 familles de 256 motifs. Dans chaque famille, sept bits libres donnent 128 remplissages par configuration équilibrée. Un huitième réglage raccorde deux configurations actives. Cette organisation permet de comparer deux motifs en conservant les sept autres réglages et l’égalité des trois aires.

L’expérience pilote prend la première configuration équilibrée normalisée dans l’ordre lexicographique des sous-ensembles et sa partenaire. Le raccord échange deux bits actifs. Il préserve le poids sept des treize bits actifs non fixés. Les 128 comparaisons appariées portent sur les contrastes assemblés de côté 36. Les trois aires du losange valent chacune 216 pour les 256 motifs.

Chaque raccord est orienté du premier mot binaire au second dans l’ordre lexicographique. Dans les 128 paires du pilote, le poids de $K=788$ diminue de 1,05 à 4,38 points de pourcentage. Sur les 858 familles du partage retenu, l’effet est strictement de même sens dans 174 familles (79 hausses et 95 baisses), de sens variable dans 679, et de même sens avec des écarts nuls dans les cinq restantes. Pour $K=1044$, 826 familles ont un effet de sens variable au seuil numérique de $10^{-11}$ et 32 conservent exactement le poids. Ces décomptes dépendent de l’appariement des positions actives choisi pour construire les 858 familles.

Le clavier de la famille de 256 permet de reproduire la comparaison à hauteur fixée, puis de transposer le même spectre sur la gamme. [Jouer la famille de 256 sur la page Chladni](chladni.html#octet18).


## 25 Ce que les profils d'aire déterminent

**Proposition 22.** Dans le même code à trente, au plus deux motifs partagent exactement tous les profils d'aire des quatre secteurs. Dans le corpus de 379 920 motifs, les fibres sont exactement 255 832 singletons et 62 044 paires.

*Preuve.* Les coefficients entiers de tous les profils donnent une matrice à 75 colonnes, une par signe, de rang exact 73. Son noyau a dimension deux. Le dictionnaire exclut l'une des deux directions car elle changerait un seul signe dans un triplet d'un couple transposé en laissant les cinq autres fixes. La relation $y_j=x_{\rho(j)}\oplus p$ impose soit zéro soit trois changements dans le second triplet lorsque le premier est fixé. Une seule direction reste possible. Fixer un signe libre détermine donc le motif, ce qui borne les fibres par deux. La partition exacte vérifie $255\,832+2\times62\,044=379\,920$. La matrice et son noyau rationnel sont en C4. ∎

L'octet du théorème 21 modifie donc les profils intermédiaires tout en conservant leurs bornes. Les 256 colorations sources historiques, les octets conditionnels de remplissage et la divisibilité par seize du corpus directionnel sont trois résultats aux domaines précisés. La construction d'une action globale expliquant ce dernier facteur reste ouverte.

## 26 Généraliser en conservant les sous groupes

L'analyse du doublement modulo une période générale \[D\] fournit le
vocabulaire dynamique pour cette extension : le noyau impair organise
les cycles et la partie puissance de deux les arbres qui y aboutissent.
Les niveaux $\cos(2\pi j/N)$ transportent ce doublement vers la
dynamique de Chebyshev. Cette structure classe les niveaux disponibles ;
elle ne détermine pas les images que produisent les colorations sources.

La note développée \[P\] conserve les généralisations spectrales :
$8q + 3$ figures réalisables à profondeur dyadique $q$, et, pour le
vocabulaire complet de période paire $N = 2^{a}M$ avec $M$ impair,

$$R(N) = 3\tau(N) + 5\tau(N/2) = (8a + 3)\tau(M).$$

Ces résultats ont leurs hypothèses et leurs preuves propres, dans les
problèmes séparés de Dirichlet ou de Neumann considérés. Ils ne sont pas
des dénombrements de colorations ni de sorties Jacquard. Les
démonstrations complètes, le traitement des cycles et la condensation
cyclotomique restent dans le complément intégral ; le présent article en
fixe la place après la construction et la sélection des motifs.

La continuité recherchée est donc conservée : les 256 colorations
initiales fournissent une référence exacte ; les croix ansées
équilibrées élargissent les sources ; l'assemblage symétrique
sélectionne les motifs unifiés ; la loi des axes permet leur
classification ; les champs de signes et les spectres donnent la
comparaison aux formes sonores. La portée générale et les sous-groupes
particuliers sont étudiés ensemble, avec leurs unités de compte et leurs
contraintes respectives.

La lecture des paramètres comme partition constitue un prolongement
naturel : les choix de signes et de phases peuvent organiser des
événements et des amplitudes, tout en conservant leur correspondance
graphique. Pour la stéganographie et le chiffrement, il faudra définir
l'encodage, le décodage et les critères de robustesse. Le nombre de mots
disponibles mesure une capacité combinatoire dont les propriétés de
sécurité restent à établir.

La transmission visée porte sur une information représentée par lumière
ou son et sur la conversion entre ces représentations. Un protocole
devra fixer les coefficients, signes et phases transportés, la
synchronisation et le décodage. Les identités spectrales donnent déjà
des descriptions inversibles ou des invariants partiels ; elles ne
valident pas encore un canal bruité. Le terme employé par l'auteur ne
désigne pas ici une conductivité électrique des matériaux.

Le vocabulaire de pavé mosaïque, de tuilage et d'échiquier, rapproché
par l'auteur du tissage Jacquard lyonnais et d'une lecture maçonnique,
donne un contexte philosophique à cette continuité entre motifs, signes
et construction. Cette perspective accompagne le programme graphique,
mathématique et physique.

## 27 Reproductibilité et statut des résultats

L'identification des images, l'espace binaire et le critère de
demi-décalage sont reproduits par les scripts de \[O\]. La
classification 11+4 possède une preuve analytique et des contrôles
indépendants ; les preuves plus générales restent dans \[P\]. Les corpus
de 128 et 1 024 motifs, les remontées numériques et les axes persistants
sont accompagnés de tableaux, de témoins et de certificats.

Le théorème 5 caractérise l'assemblage étendu à tout ordre six fois
impair, sur les deux croix constantes sur les blocs et, sous la
condition de régularité, sur les autres figures de ce support. Les
propositions 3 et 6 établissent sa continuité nodale et spectrale. Les
preuves générales et les contrôles jusqu'à 66 sont conservés dans la
note 39 ; les comparaisons sonores dans les dossiers 40 et 41. Le
dossier 43 reconstruit les planches 34 et 47 ; le dossier 44 contrôle la
respiration des 64 couples des planches 48 et 54, les mélanges de deux
graines et les tables locales du dictionnaire de blocs de trois. Les
contrôles Python et JavaScript de la galerie coïncident sur les 384
exemples ; les classes sont comptées modulo renommage des teintes, sans
identifier les rotations ou translations. Aucune expérience matérielle
n'est rapportée ici ; les identifications modales sont exactes dans les
modèles énoncés et les sons sont des simulations de ces modèles. Ce
cadre permet une comparaison graphique, mathématique et physique dont
chaque étape peut être vérifiée.

Les résultats du 5 novembre sont reproduits dans le complément C1 à C6 [N]. Les domaines, coupes, unités de compte et certificats y sont explicités.

## Références

\[C\] A. E. Amiot. *La croix ansée : réalisation aux ordres pairs et symétrie colorée du pair impair*, révision 223, 2026. Construction initiale et vérifications https://doi.org/10.5281/zenodo.22866061.

\[O\] A. E. Amiot. One Object, Three Descriptions: Axes, Images and
Grids of a Jacquard Pattern System, v10, version de travail 1.4.0 jointe
; version déposée 1.2.1, 2026. https://doi.org/10.5281/zenodo.22986529.

\[G\] A. E. Amiot. *A Half-Shift Criterion on Three-Colour 12×12 Grids,
and Its Restriction on the Cube*. Données et scripts :
https://doi.org/10.5281/zenodo.22862110.

\[A\] A. E. Amiot. *Axes and Level Sets of a Jacquard Pattern System ---
two companion notes*, version 3, 2026.
https://doi.org/10.5281/zenodo.22965031.

\[P\] A. E. Amiot. From a Jacquard Axis Grammar to Eigenmodes: Chebyshev
Cycles, Cyclotomic Condensation, and a Complete Period-N Spectral
Classification, version 2.14, 2026. Texte développé, preuves, figures et
scripts conservés dans le complément de la présente version 2.19.

\[D\] A. E. Amiot. *Sign-Quotiented Doubling Modulo n: Cycle Structure,
2-Adic Synchronization, Lifting, and Forward-Closed Subsets --- Four
Working Papers*, version 1.1.1, 2026.
https://doi.org/10.5281/zenodo.23088601.

\[T\] A. E. Amiot. *Un théorème commun de réalisation et une
classification géométrique périodique*, dossier 30 ; audit et contrôles
indépendants, dossier 31, 31 octobre 2026. Sources jointes.

\[L\] A. E. Amiot. *La Livrée d'Hermès*, 2026.
https://doi.org/10.5281/zenodo.22722485.

\[Bers\] L. Bers. *Local behavior of solutions of general linear
elliptic equations*, Communications on Pure and Applied Mathematics 8
(1955), 473--496. https://doi.org/10.1002/cpa.3160080404.

\[Cheng\] S.-Y. Cheng. *Eigenfunctions and nodal sets*, Commentarii
Mathematici Helvetici 51 (1976), 43--55.
https://doi.org/10.1007/BF02568142.

\[Sauveur\] J. Sauveur. *Rapport des sons des cordes d'instruments de
musique aux flèches des cordes, et nouvelle détermination des sons
fixes*, Mémoires de l'Académie royale des sciences, année 1713,
§§64--71. Passage sur le choix de 256 et la progression des puissances
de deux reproduit dans *De l'origine du diapason scientifique et de la
détermination de la hauteur des sons*, Sonologie :
https://sonologie.ca/origine-diapason-scientifique/.

\[E\] A. E. Amiot. *Extension des deux croix à dix-huit et galerie des
solutions*, dossier 37, 2026. Preuve, 384 motifs, signatures
fréquentielles, données, générateurs Python et JavaScript joints au
présent dépôt. Dénombrement des fibres : dossier 35 ; raccord aux
références : dossier 36.

\[F\] A. E. Amiot. *Paramètres, périodes, axes, information spectrale et
équilibre régional*, dossiers de preuves 46--53, 2026. Données,
démonstrations détaillées, tableaux et programmes joints à cette
version.


\[N\] A. E. Amiot. *Complément sur les spectres et les remplissages directionnels*, C1 à C6, 5 novembre 2026. Preuves, données et certificats joints à la version 2.19.
