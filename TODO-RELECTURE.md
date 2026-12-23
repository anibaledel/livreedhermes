# À relire — chinois simplifié, russe et portugais

La règle d'Anibal : **une version avec des erreurs plutôt que rien.** Aucune page
n'a été retenue en attendant une relecture. Elles sont publiées, et voici, page
par page, ce dont on doute, pour qu'un relecteur natif sache où regarder.

Ce qui est garanti sans relecture, par des contrôles qui tournent en CI
(`.github/workflows/check-langues.yml`) :

- les termes du système ont **une seule** traduction par langue
  (`docs/terminologie-fr-en-es-th.md`, colonnes ZH et RU ;
  `tools/check_glossaire.mjs`). Un relecteur qui change un terme le change
  **dans le glossaire d'abord**, et ajoute l'ancien aux variantes refusées ;
- « La Livrée d'Hermès » et « Anibal Edelberto Amiot » ne sont ni traduits ni
  translittérés (une glose entre parenthèses peut suivre l'original) ;
- les DOI et les licences n'ont pas bougé (`tools/check_doi_licences.mjs`).

Où corriger : le lexique et la liste des travaux se corrigent dans les données
(`data/lexiques_traduits.json`, `data/travaux.json`) puis se régénèrent
(`node scripts/build-lexiques.js`, `node scripts/build-travaux.js`) ; la phrase
des langues dans `scripts/build-couverture.js` ; les pieds de page dans
`includes/footer-zh.html`, `includes/footer-ru.html` et `includes/footer-pt.html` ; les autres pages
directement dans `zh/`, `ru/` et `pt/`. Après toute correction chinoise, relancer
`python3 tools/police_zh.py` (la police est réduite aux caractères employés ;
`tools/check_police_zh.mjs` le rappelle en CI).

## Prompt 209 (2026-11-20) : le corpus binaire des animations (64 · 128 · 256)

Huit textes nouveaux dans les **onze langues** de la galerie des animations (`data/galerie-animations.json`, clés `corpusTitre`, `corpusTexte`, `corpusLegende`, `corpusN64`, `corpusN128`, `corpusN256`, `corpusMeta`, `corpusEtat`) : le titre et le texte de la section, la légende du groupe de choix, les trois libellés, la ligne « {n} tuiles · {s} s » et l'annonce du niveau (`aria-live`). Le français, l'anglais et l'espagnol sont de la main de l'assistant (l'anglais et l'espagnol à relire par Anibal) ; **le thaï, le chinois simplifié, le russe, le portugais, l'hindi, l'allemand, l'italien et le japonais sont traduits depuis le français, sans source — thaï et japonais d'abord.**

- **Mots à confirmer** : « tuile » (rendu par *tiles* / *teselas* / แผ่น / 块 / плиток / ladrilhos / टाइल / Kacheln / tessere / タイル : le mot change selon la langue, comme « figure » dans « Voir sa musique ») ; « négatif » (ภาพกลับ, 负片, негатив, negativo, नेगेटिव, Negativ, negativo, ネガ) ; « à translation près » (ไม่นับการเลื่อน, 平移意义下, с точностью до сдвига, a menos de translação, स्थानांतरण के अंतर्गत, modulo Verschiebung, a meno di traslazione, 平行移動を除いた). « motif » suit le glossaire (`docs/terminologie-fr-en-es-th.md`) : ลวดลาย, 图案, узор, padrão, पैटर्न, Muster, motivo, 紋様.
- **Le japonais** : « 二進 » (二進コーパス, 二進法) plutôt que « バイナリ » ; la police japonaise n'a pas été régénérée pour cette page (`check_police_pages.mjs` le dirait).
- **Choix faits seuls** (à confirmer ou changer) : la transition du niveau 128 est le **fondu** existant (le motif se fond dans son négatif, la paire = deux tuiles qui se suivent) ; la section du corpus est sur la page d'entrée seulement ; le niveau 64 range ses représentants dans l'ordre du corpus (paire de familles, puis numéro du site de la première famille de la paire).
- **Écart relevé, non corrigé** : les 256 pages `motifs/` sont toutes dans le corpus, mais elles ne couvrent que 224 grilles (32 grilles sont portées par deux pages) ; 32 grilles du corpus n'ont pas de page. Le tableau : `docs/corpus-256-comparaison-pages.md`. Rien n'a été changé côté pages ni registre Pinterest : attente de l'accord d'Anibal.

## Prompt 208 (2026-11-19) : galerie des Patterns Unifiés, outil de tirage, chapitre VIII

Textes nouveaux. Le français, l'anglais et l'espagnol sont de la main de l'assistant (l'anglais et l'espagnol à relire par Anibal) ; **le thaï, l'allemand, l'italien et le japonais sont traduits depuis le français, sans source — thaï et japonais d'abord.** La galerie n'existe qu'en fr, en, es, th.

- **Galerie des Patterns Unifiés** (`galerie-patterns-unifies.html`, `en/three-colour-gallery/`, `es/galeria-tricolor/`, `th/three-colour-gallery/`, table `data/outils-langues/galerie-patterns-unifies.json`) :
  - les **deux réponses de la FAQ** sur la sélection (« Quelles sont les contraintes de création… », « Comment les Unified Patterns sont-ils identifiés… ») disent maintenant le critère du demi-décalage ; l'ancienne formulation (« teinte unique sur les deux moitiés de 6 niveaux » qui « isole 8 des 15 familles ») ne dit plus que ce qu'elle est : une propriété des grilles équilibrées, qui ne décide pas du choix. **Rien ne la montre comme une étape du filtre** : `tools/filtre_unified.py` n'a qu'un test (d = s, case par case) sur 1 920 candidats. La phrase « associer une seule et même teinte… produit une grille équilibrée » est conservée telle que le site l'écrivait ; elle n'a pas de source dans le dépôt (la note « A Half-Shift Criterion… » n'y est pas) : à confirmer par Anibal ;
  - le **bloc « Le critère exact »** (h2, trois paragraphes) et la **liste des comptes** (quatre lignes) étaient restés en français dans les pages traduites (lot 2, voir plus bas) : traduits ici ;
  - la **légende et l'alt de la figure** « avant / après la translation » (`assets/figures/demi-decalage-patterns-unifies.svg`, engendrée par `tools/figure_demi_decalage.py`) : famille BASE-YANG, teintes yang et yang_mut, hexagramme n° 0 ; ce que dit l'alt (les cases violettes et magenta s'échangent) est lu dans le SVG par `tools/check_galerie_unifies_texte.mjs` ;
  - **`unified-patterns.html`** (et ses traductions) porte encore l'ancienne FAQ (« couleur unique sur les deux matrices de 6 »), avec d'autres mots : **non modifiée**, hors du périmètre demandé.
- **Outil de tirage** : le résultat affiche le numéro King Wen en gros titre, puis « n° N du site — ordre chronologique » (clés `sitePre` et `sitePost`, nouvelles dans les sept langues ; thaï, allemand, italien et japonais à relire : « ลำดับที่ N ของเว็บไซต์ », « Nr. N der Seite », « n. N del sito », « サイトの番号 N »). La phrase du paragraphe d'introduction sur les commentaires de traits est corrigée dans les sept langues (seuls les traits mutants ont leur commentaire dans l'outil). Le champ « Copier le lien » reçoit un nom accessible (clé `linkFieldLabel` : « Adresse de ce résultat », « Address of this result », « Dirección de este resultado », « ที่อยู่ของผลลัพธ์นี้ », « Adresse dieses Ergebnisses », « Indirizzo di questo risultato », « この結果のアドレス »). La section « Comment lire un tirage » du 207 dit l'ordre du 208 (King Wen d'abord).
- **Chapitre VIII — Mesure / Le Jeu** : **aucun texte écrit**. La concordance (`data/livre/concordance.json`) apparie des pages, pas des titres : la page 093 de l'ancienne édition (« CHAPITRE VIII — MESURE », sa seule page) est appariée à la page 111C de la nouvelle avec une ressemblance de 0,482. « Le Jeu » est le titre du dépôt Zenodo des 360 plaques, publié à part ; la description Zenodo du livre v3 appelle aussi « Chapitre VIII — Mesure » sa nouvelle dernière page. Rien n'établit « Mesure = ancienne édition, Le Jeu = nouvelle » : le choix reste celui d'Anibal (voir « CI — à faire plus tard »).

## Page du tirage du Yi King : « Comment lire un tirage » (prompt 207, 2026-11-19)

Une section de texte statique (titre, sept sous-titres, 350 à 400 mots ou 1 646 caractères en thaï, 827 en japonais) écrite dans le HTML des **sept pages du tirage** (fr, en, es, th, de, it, ja) depuis une source unique, `data/tirage-lire-textes.json` (`node scripts/build-outils-langues.js && node scripts/build-tirage-texte.js`). Le français, l'anglais et l'espagnol sont de la main de l'assistant (l'anglais et l'espagnol à relire par Anibal) ; **le thaï, l'allemand, l'italien et le japonais sont traduits depuis le français, sans source** — **japonais et thaï d'abord**.

- **Japonais** : la police japonaise réduite a été régénérée (`tools/police_ja.py` : 1 211 caractères, 擬 et 歴 ajoutés). Termes de l'outil repris : 本卦 / 之卦 (hexagramme antérieur / postérieur), 変爻, 卦辞, 象, 魔方陣 (glossaire), « 八卦 » pour les deux trigrammes (glossaire), 敷き詰め pour le pavage. À relire : 擬似乱数生成器 (Math.random), le ton (です・ます), et si « 二つの八卦 » est la bonne façon de dire « ses deux trigrammes ».
- **Thaï** : termes du glossaire (ฉักลักษณ์, จัตุรัสกล, ตรีลักษณ์, อี้จิง, สัญญาอนุญาต) et du tableau de l'outil (เส้นกลายพันธุ์, คำตัดสิน, ภาพลักษณ์, การปูลาย, ชุดสี). À relire : « ตัวสร้างเลขสุ่มเทียม » (générateur pseudo-aléatoire), les probabilités « 1 ใน 8 », et le registre (le texte tutoie avec « คุณ »).
- **Allemand et italien** : vouvoiement en allemand (« Ihrem Browser »), tutoiement en italien (« nel tuo browser », comme la page). Termes de l'outil : wandelnde Linie, Ausgangs- et Folgehexagramm, Parkettierung ; linea mutevole, esagramma anteriore / posteriore, pavimentazione.
- **Ce que les textes affirment** (tout vient du code de `tirage-livree-hermes.html`, rien d'inventé) : trois pièces par trait valant 2 ou 3 (`Math.random() < 0.5`), somme 6 à 9, impair = yang, 6 et 9 mutants ; chances 1/8, 3/8, 3/8, 1/8 (calculées, pas écrites dans le code) ; le premier lancer fait le trait du bas ; hexagramme antérieur et postérieur ; **le commentaire d'un trait n'est affiché par l'outil que pour les traits mutants** (les six commentaires sont sur la page de l'hexagramme) ; aucun historique de tirages ; `localStorage` ne garde que la langue et la palette ; le résultat s'écrit dans l'adresse (`?tire=…`).
- **L'ordre des numéros** : au 207, l'outil affichait le numéro du site avant King Wen et le texte le disait ; depuis le 208, l'outil met King Wen d'abord (comme les pages d'hexagrammes du 205) et le texte aussi.
- **Le lien « à propos »** : vers `en/about/` en anglais ; dans les autres langues, vers la page française, avec l'annonce « (francés) », « (auf Französisch) »… posée par `scripts/langues.js`.

## « Voir sa musique » : le texte dans le HTML (prompt 202, 2026-11-18)

Nouveaux textes (12 clés, onze langues) écrits dans le HTML de chaque page à la construction : la section **« Comment ça marche »** (titre, six paragraphes, lien vers l'auteur), la **légende et l'alt de l'image d'exemple**, le **message sans JavaScript**, le nom accessible du canvas. Le français, l'anglais et l'espagnol sont de la main de l'assistant (l'anglais et l'espagnol à relire par Anibal, `docs/relecture-langues/en-es.md`) ; les huit autres sont traduits **depuis le français par l'IA, sans relecture native**. **Japonais et thaï d'abord**, puis hindi, chinois, russe, portugais, allemand, italien. Le tableau clé / français / traduction est dans `docs/relecture-langues/<langue>.md` (engendré : corriger `data/musique-chladni/traductions/<langue>.json`, puis `node scripts/build-musique-textes.mjs`).

- **Ce que les textes affirment** (tout vient de ce que la page et le site disent déjà ; rien d'inventé) : la page mesure l'énergie du son aux fréquences des cercles de modes d'une plaque carrée ; une figure de Chladni est le dessin du sable sur une plaque qui vibre, rangé le long des lignes qui ne bougent pas ; « ressembler » = deux spectres proches (la phrase « un motif n'« exprime » pas un morceau » est reprise telle quelle de l'introduction) ; rien ne quitte le navigateur (le texte « discrétion » existant, suivi de : les images et vidéos enregistrées se font dans le navigateur et se téléchargent sur l'appareil) ; licence CC BY-NC 4.0 pour les contenus, AGPL v3 pour le code (licence commerciale sur demande), comme le pied de page du site.
- **« Ressembler »** : « Ici, « ressembler » veut dire que deux spectres sont proches : l'énergie se répartit de la même façon entre les fréquences » — reformulation de l'introduction (« la façon dont son énergie se répartit entre les fréquences ») ; à relire dans chaque langue.
- **Légende de l'image d'exemple** (`refLegende`, variables {s}, {m}, {i}, {n}) : les chiffres (8 secondes, morceau 3, motif 192 sur 512) sont **mesurés** par `tools/figure_exemple_musique.mjs`, pas écrits à la main ; « le motif n° 192 sur 512 est celui dont le spectre ressemble le plus » : aucun score n'est annoncé (le score d'appariement n'a pas de définition publique).
- **Alt de l'image** : « un damier de grands losanges noirs et crème, avec de petites formes rondes aux croisements » — description de l'image réelle ; à relire pour le vocabulaire (losange, damier) dans chaque langue.
- **Espagnol** : tutoiement (comme le reste de la page) ; les textes du prompt 201 y ont été alignés.
- **Lien vers l'auteur** : en anglais, vers `en/about/` ; dans les autres langues, vers la page française, avec l'annonce « (francés) », « (auf Französisch)»… posée par `scripts/langues.js` (pas d'équivalent traduit de « À propos » hors de l'anglais).

## « Voir sa musique » : démarrage simple, partage, appareil (prompt 201, 2026-11-18)

Nouveaux textes (26 clés : bouton « Écouter », « Plus d'options », image, partage, lien, informations sur l'appareil, nouvelle introduction de trois phrases) dans les **onze langues**. Le français, l'anglais et l'espagnol sont de la main de l'assistant (l'anglais et l'espagnol à relire par Anibal, `docs/relecture-langues/en-es.md`) ; les huit autres sont traduits **depuis le français par l'IA, sans relecture native**. **Thaï et japonais d'abord**, puis hindi, chinois, russe, portugais, allemand, italien. Le tableau clé / français / traduction de chaque langue est dans `docs/relecture-langues/<langue>.md` (engendré : corriger le JSON `data/musique-chladni/traductions/<langue>.json`, puis `node scripts/build-musique-textes.mjs`).

- **Le verbe du bouton** : « Écouter » est rendu par ฟัง (th), 聴く (ja), सुनें (hi), 聆听 (zh), Слушать (ru), Ouvir (pt), Anhören (de), Ascolta (it) — l'ancien « Lecture » (เล่น, 再生…) disparaît aussi des messages de départ et de micro refusé. À vérifier : le registre (« Écoutez » / « Écouter ») et, en japonais, 聴く plutôt que 聞く.
- **« Animer la figure » / « Figer la figure »** (réduction des mouvements demandée) : 图形、図形、आकृति, ภาพ — le mot « figure » varie selon la langue ; c'est le même que celui de « figure de Chladni » dans l'introduction.
- **Informations sur l'appareil** : phrase d'aide (« rien n'est envoyé : c'est vous qui la copiez ») à relire pour le ton. Les noms techniques de la ligne copiée (`navigateur`, `audioContext`, `MediaRecorder`…) restent en français/anglais : la ligne est destinée à l'auteur.
- **Introduction raccourcie** (trois phrases) : elle ne mentionne plus « les cercles de modes d'une plaque carrée » ; la phrase « un motif n'« exprime » pas un morceau » est conservée dans chaque langue.
- **Police japonaise** : `tools/police_ja.py` relancé (1 205 caractères, « 情 » ajouté pour デバイス情報).
- **Avertissement de scintillement** (clé `flash`, 18 novembre) : « dans Plus d'options » (le réglage « réduire les changements rapides » est dans l'Avancé) ; la tournure change selon la langue (« In “More options”, … », « Unter „Mehr Optionen“ … », 「オプションを増やす」の中の…). À relire avec le reste.

## Allemand, italien, japonais : tirage et hexagrammes (prompts 197 et 199, 2026-11-17)

Traductions faites par l'IA depuis le texte français du site — aucune relecture native. **Japonais d'abord**, puis allemand, italien.

- **Les 64 hexagrammes** (`data/hexagrammes_traduits.json`, clés `de`, `it`, `ja`) : titre, jugement et image de chaque hexagramme (traduits du français du site, pas de texte classique repris de mémoire), les 12 commentaires de traits, les 8 trigrammes. Noms : en allemand ceux de Wilhelm (« Das Schöpferische »…), en italien les noms usuels (« Il Creativo »…), en japonais les noms classiques en kanji (乾, 坤, 屯…) — à confirmer. Un défaut du texte français source (« mindful » resté en anglais au n° 54) est traduit au sens.
- **Pages d'hexagrammes** (`scripts/generate-hexagram-pages-traduites.js`, dictionnaires `L.de`, `L.it`, `L.ja`) : libellés, introduction de la liste, description (« le sens d'abord »).
- **Tirage** (`data/outils-langues/tirage.json`, `data/outils-langues.json`) : les 100 textes de l'outil (de, it, ja), le paragraphe sous l'outil, titre et description (« I-Ging-Orakel kostenlos », « I Ching online gratis », 易経占い) — requêtes vérifiées dans les résultats de recherche seulement, sans volumes.
- **Police japonaise** : relancer `python3 tools/police_ja.py` après toute correction (Noto Sans JP réduite aux caractères employés).
- **Non fait** : les 13 autres outils (création de motifs, galeries, fonds d'écran, 360 calques, encodeur, téléchargements, chiffres et sources, profil, contact, Chladni) restent à traduire pour de, it, ja.

## Search Console : hexagrammes, tirage, aritmogeometría (prompt 196, 2026-11-16)

Textes écrits par l'IA, à faire relire (thaï d'abord — le thaï est la langue du meilleur pays du site) :

- **Thaï** : la section « ฉักลักษณ์ คืออะไร » et l'introduction de `th/hexagrams/` ; le paragraphe sous le tirage
  (`th/yi-king-draw/`, `data/outils-langues/tirage.json`, clé `tirageResultat`) ; le titre et la description du
  tirage (« ทอยอี้จิงฟรี… », `data/outils-langues.json`) ; le titre, la description et les en-têtes de colonnes du
  listing des hexagrammes ; la phrase de sens des 64 descriptions (première proposition du jugement, sans point final) ;
  « สิทธิบัตรฝรั่งเศส 2 ฉบับ » dans la description du profil. Vérifier que « ฉักลักษณ์ » reste le terme courant.
- **Espagnol** : `es/que-es-la-aritmogeometria/` (page entière), l'introduction et la table de `es/hexagramas/`, le
  paragraphe et le titre du tirage (« Tirada del I Ching gratis ») ; « aritmogeometría » (avec « h » en français et
  en anglais seulement) ; « dos patentes francesas » (profil).
- **Anglais** : le paragraphe et le titre du tirage (« Free I Ching reading online »), l'introduction de `en/hexagrams/`.
- Les requêtes locales ont été vérifiées dans les résultats de recherche (pas de volumes) : « ทอยอี้จิง ออนไลน์ ฟรี »,
  « tirada del I Ching online gratis », « I Ging Orakel online kostenlos » ; à confirmer avec la Search Console dans 4 semaines.

## Japonais, allemand, italien (ja, de, it — ajoutés le 2026-11-15, prompt 192)

Traductions faites par l'IA, **aucune relecture native**. Les trois langues sont
déclarées avec quatorze pages (accueil, livre, lexique, travaux, outils,
soutien, animations, voir sa musique…) ; l'édition PDF est « en préparation »
tant que le fichier n'est pas déposé. **À relire en premier : le japonais.**

### Japonais (ja) — d'abord
- le titre du livre « ヘルメスの制服 » (glose de « La Livrée d'Hermès », dont le
  titre d'origine reste en bordure des PDF) : « 制服 » (uniforme) pour livrée, à confirmer ;
- le registre (です・ます) et les termes du système (colonne JA de
  `docs/terminologie-fr-en-es-th.md`) : demi-décalage, gnomon, carton Jacquard ;
- la phrase des licences ; les textes de `data/musique-chladni/traductions/ja.json`
  et de `assets/trois-portes.js` ;
- la police : Noto Sans JP LDH pour les kana et les kanji absents de Noto Sans SC
  (`python3 tools/police_ja.py`) — à relancer après toute correction.

### Allemand (de) et italien (it)
- « Die Livree des Hermes » et « La Livrea di Ermes » (glose du titre) ;
- les termes du glossaire (colonnes DE et IT) ; la phrase des licences ;
- `data/musique-chladni/traductions/{de,it}.json`, `assets/trois-portes.js`.

- `data/travaux.json` : les **descriptions des dépôts** n'existent pas encore en
  de, it, ja (la page les omet plutôt que d'en inventer, comme pour ru/pt/hi) ;
  seuls les titres de section et les renvois sont traduits ;
- les pages `de|it|ja/works/` : l'introduction (« Chaque dépôt est daté… ») ;

Où corriger : `data/lexiques_traduits.json`, `data/travaux.json`,
`scripts/build-couverture.js`, `scripts/langues.js`, `includes/footer-{de,it,ja}.html`,
puis `node scripts/build-lexiques.js && node scripts/build-travaux.js && node scripts/build-langues.js`.

## Portugais (pt-PT, ajouté le 2026-10-04)

Portugais du Portugal (choix d'Anibal) : « ecrã », « descarregar »,
« ficheiro », « registo ». Pages : `pt/`, `pt/book/`, `pt/lexicon/`
(`data/lexiques_traduits.json`), `pt/works/` (`data/travaux.json`), `pt/tools/`,
`pt/support/`, `includes/footer-pt.html`, la colonne PT du glossaire, les
textes `pt` de `scripts/build-couverture.js`, `scripts/build-travaux.js` et de
`scripts/langues.js` (carte de l'édition, boutons du livre, accueil). Doutes :

- « Libré de Hermes » pour la glose du titre (`livrée` → `libré`, le terme
  du glossaire) : à confirmer ;
- « meio-deslocamento » (demi-décalage) et « gnómon » (graphie européenne) ;
- « picagem de cartões Jacquard » pour le perçage des cartons ;
- la phrase des licences de `pt/works/`, comme pour le chinois et le russe.

## En premier : la phrase des licences (texte juridique)

En tête de chaque liste des dépôts, engendrée par `scripts/build-travaux.js`
(comptes calculés depuis `data/travaux.json`). C'est ce qu'un relecteur natif
doit voir avant tout le reste :

- **zh** (zh/works/) : 本网站采用 CC BY-NC 4.0 许可。以下每个存档保留其发布时的许可，并在各条目中注明：7 个为 CC BY 4.0，3 个为 AGPL v3，1 个为 CC BY-NC 4.0。
- **ru** (ru/works/) : Этот сайт распространяется по лицензии CC BY-NC 4.0. Каждая публикация ниже сохраняет лицензию, под которой она была опубликована; лицензия указана у каждой: CC BY 4.0 — 7, AGPL v3 — 3, CC BY-NC 4.0 — 1.

Le sens à garder (français) : « Ce site est sous licence CC BY-NC 4.0. Chaque
dépôt ci-dessous garde la licence sous laquelle il a été publié, indiquée pour
chacun : CC BY 4.0 pour 7, AGPL v3 pour 3 et CC BY-NC 4.0 pour 1. » Les noms
de licence ne se traduisent pas. En russe, les dépôts s'appellent
« публикации » (glossaire) ; « депозит » est refusé.

## Commun aux deux langues

- **Les termes du glossaire choisis pour ZH et RU** n'ont été validés par aucun
  natif. Les plus incertains : 安卡十字 et « крест с петлёй » (croix ansée),
  太阳方阵 (carré solaire), 半周期平移 et « полусдвиг » (demi-décalage),
  数形学 (arithmogéométrie), 图层 (calque), « таблица » (planche), 号衣 et
  « ливрея » (livrée, nom commun).
- **« natures »** : `outils.html` dit « les 60 natures du Yi King » là où le
  lexique dit « 60 images (15 familles d'axes × 4 natures) ». Le français
  emploie le mot dans deux sens ; les traductions ont suivi chaque page
  (RU « образы » / « природы » ; ZH 60 种性质). À trancher en français d'abord.
- **La phrase des langues** (`scripts/build-couverture.js`) : ses textes
  chinois, russe, espagnol et thaï sont de Claude ; ses contenus sont calculés.
- **Les libellés de `scripts/build-travaux.js`** (types de dépôts, « toutes
  versions, à citer », dates) et les intitulés de `scripts/langues.js`
  (« 其他语言： », « Другие языки: ») : idem.
- **Le bouton PDF des accueils zh et ru** propose le PDF anglais faute
  d'édition chinoise ou russe ; le français serait peut-être préférable.
- **Les gloses du titre** : le lexique chinois porte « （赫尔墨斯的号衣） » et le
  russe « (Ливрея Гермеса) », une fois, juste après *La Livrée d'Hermès*, comme
  la glose anglaise. Permises par la règle ; à retirer si on n'en veut aucune.

## Chinois simplifié (zh-Hans)

Traduction faite sans relecteur natif. Les points ci-dessous sont ceux où un
relecteur doit regarder en priorité.

### Général (toutes les pages)

- **Tiret** : j'ai employé le tiret chinois pleine chasse « —— » sans espace,
  y compris collé au titre latin (« La Livrée d'Hermès——在线阅读 »). Le mélange
  latin + « —— » peut sembler lourd ; alternative : « La Livrée d'Hermès：… ».
  Exception : le crédit garde « Anibal Edelberto Amiot — CC BY-NC 4.0 » (formule
  de licence, identique aux autres langues) et « © … CC BY-NC 4.0 — creativecommons… ».
- **Titre non mis entre 《》** : j'ai laissé « La Livrée d'Hermès » nu dans le texte
  (ou en italique *…* / <i>), comme les autres langues. Un lecteur chinois attendrait
  peut-être 《La Livrée d'Hermès》. À trancher une fois pour tout le site.
- **« 论著 »** pour « traité » (et « 著作 » pour « livre/ouvrage ») : correct mais
  un peu soutenu ; « 专著 » serait une alternative.
- **« 研究存档 »** pour « travaux / dépôts de recherche » (Zenodo deposits). Le nom
  est aussi celui que scripts/build-travaux.js met dans le JSON-LD (« 研究存档 — … »).
  « 存档 » évoque l'archivage ; « 研究成果存档 » ou « 学术存档 » sont possibles.
- **« 铺排 »** pour « pavage / tiling » : pas un terme du glossaire. « 平铺 » ou
  « 密铺 » (terme mathématique de la tessellation) seraient peut-être meilleurs ;
  « 密铺 » est le plus technique. À fixer dans le glossaire.
- **« 单元 »** pour « cellule (12×12) » du motif : à distinguer de « 格 » (case,
  glossaire). Vérifier que la distinction est claire.
- **« 双色 »** pour « bicolore » et **« 色调混合 »** pour « mélange de teintes » : sûrs
  mais non fixés dans le glossaire.
- **Libellés de langue** : « （法文）» / « （英文）» pour signaler une page dans une autre
  langue ; « 法文页面 » en fin de description des cartes d'outils. « 法语 / 英语 » serait
  aussi correct (langue parlée vs écrite) ; j'ai pris « 文 » (langue écrite).

### zh/index.html (accueil)

- Bouton secondaire : « 下载英文版 PDF（16 MB）» — il n'y a pas de PDF chinois ;
  j'ai proposé le PDF anglais (16 MB, chiffre repris de en/index.html). Choix
  éditorial à confirmer (on pourrait préférer le français, langue originale).
- « 每一个数都被安放为一个图形，由安卡十字推导而来 » (each number is laid down as a
  figure, derived from the ansate cross) : traduction littérale, un peu raide.
- « 转写为提花织物 » (transcribes into Jacquard weave) : « 织物 » = étoffe ; alternative
  « 提花织造 ».
- Carte hexagrammes : « 卦辞、象、六爻、三爻卦 » pour « jugement, image, six traits,
  trigrammes » — « 象 » seul pour « image » est le terme traditionnel (大象/象辞) mais
  peut sembler elliptique.
- Carte motifs : « 换色 » pour « recolourings » : à vérifier.
- Carte travaux : « 模 n 倍乘 » (doubling modulo n), « 恰好高度的二叉树 » (binary trees
  of exact height) — formulations mathématiques à faire vérifier.
- Note de relecture : « 本页译文尚待审校——如发现错误，敬请告知。»

### zh/book/index.html (le traité)

- Fil d'Ariane, dernier élément : « 简体中文页面 » (et non « 简体中文版 », puisque
  l'édition chinoise n'existe pas encore). À vérifier que ce n'est pas trompeur.
- « 本书的简体中文版正在准备中，由作者亲自翻译。» — « 亲自 » (en personne) ajoute une
  nuance ; la consigne dit seulement « Anibal la traduit ».
- « 带领读者从幻方一路走到织机本身 » : rendu libre de « carries the reader from the
  magic square to the loom itself ».
- Le lien « La Livrée d'Hermès » du fil d'Ariane porte hreflang="fr" (page française).

### zh/works/index.html (dépôts)

- « 能输出其中所述数字的脚本 » pour « scripts that print the numbers it states » :
  « 输出 » (output) plutôt que « 打印 » (print sur papier). À vérifier.
- « 「所有版本」的 DOI » : guillemets 「」, cohérent avec la chaîne de build-travaux.js
  (« 所有版本，引用请用此 DOI »).
- Titres des articles soumis laissés en anglais (titres d'œuvre), marqués lang="en".

### zh/tools/index.html (outils)

- **« 60 种性质 »** pour « les 60 natures du Yi King » : le mot « nature » est propre
  au livre ; je ne sais pas s'il recouvre un concept chinois établi. Doute fort.
- **« 音流学 »** pour « Cymatique » (cymatics) : traduction courante en chinois, mais
  on trouve aussi « 声学图形学 ». Le glossaire n'a pas d'entrée.
- « Unified Patterns » laissé en anglais comme nom propre d'outil (comme en français).
- **« 图库 »** pour « Galerie » : alternative « 画廊 ».
- « 抽取并下载可直接付印的打印图层 » pour « Tirez et téléchargez les calques
  d'impression » : « tirez » est ambigu (tirage au sort à la manière du Yi King,
  ou tirage papier ?). J'ai pris le sens du tirage au sort (« 抽取 »). À vérifier.
- « 对角线的第二种切分（YA/AY）：角、元素、半周期平移的各种状态 » : « angles, éléments,
  statuts » rendus littéralement ; le sens technique m'échappe en partie.
- « 双重参照 » pour « double référent » ; « 几何隐写编码 » pour « encodage
  stéganographique géométrique ».
- « 按笔画组合分为 4 类 » pour « 4 catégories de combinaisons de traits » : « 笔画 »
  (traits de pinceau) — « 线条 » serait une alternative ; mais attention, « 爻 » est le
  trait d'hexagramme, et le français « trait » est peut-être celui-là ici.
- Les noms d'outils dans le JSON-LD sont traduits (« 创作图案 », etc.) avec
  inLanguage "fr" pour la cible : à vérifier que c'est souhaité.

### zh/support/index.html (soutien)

- Bouton « 前往法文页面付款 » (aller payer sur la page française), lien vers
  soutenir.html hreflang="fr". J'ai ajouté « 付款页面为法文。» dans la note.
- « 金额自定，捐助自愿 » pour « Montant libre, don facultatif » : correct, un peu
  administratif.
- « 纺织方面的工作 » pour « le volet textile » : approximatif.
- La phrase française « documentation en quatre langues » est devenue « 目前有法文、
  英文、西班牙文和泰文版本，中文版与俄文版正在翻译中 » (langues nommées, consigne).

### i18n-zh.json — lexique

- Définition « La Livrée d'Hermès » : glose « （赫尔墨斯的号衣）» placée UNE fois, juste
  après *La Livrée d'Hermès*, comme la glose anglaise « (The Livery of Hermes) ».
  « 号衣 » est le terme du glossaire pour « livrée » ; le check autorise la glose à
  cet endroit. Si on préfère aucune glose en chinois, la supprimer.
- « 数字命理学 » pour « numerology » : courant (« 命理数字学 » existe aussi).
- « 可行的着色 » pour « admissible colourings » : « 容许的着色 » serait plus proche du
  vocabulaire mathématique.
- « 15 个轴族 × 4 种性质 » (15 axis families × 4 natures) : même doute que « 性质 »
  ci-dessus ; « 轴族 » est un composé de 轴 + 族 (famille, glossaire).
- « 纹板穿孔 » / « 纹板 » pour « card-cutting » / « punched card » Jacquard : terme
  textile chinois usuel (纹板 = carte Jacquard), mais à vérifier.
- « 对角基（YANG 或 YANG mutant）» : la consigne dit que les noms de familles restent
  en latin ; ici « yang / yang-mutant » qualifie la base diagonale, j'ai gardé le
  latin par prudence, puis « 对角轴属于阳型 » (type yang) avec 阳 du glossaire.
  Incohérence possible entre les deux à arbitrer.
- « 对称轨道 » (symmetry orbits), « 平面铺排 » (tilings of the plane) — voir « 铺排 ».
- « 彼此互为映像 » pour « each the image of the other » : « 映像 » suggère le miroir ;
  le texte français dit « une antinomie plutôt qu'un simple reflet en miroir » —
  peut-être « 互为对方的像 » est plus juste. Doute.
- « 起卦功能 » pour « a drawing » (le tirage) : terme de divination, adapté au Yi King.
- « 除此之外不作任何主张 » (claims nothing beyond that) : un peu juridique.
- « 幻和为 870 » (magic constant 870) : terme standard « 幻和 ».
- Nav : « 64 卦（英文）» pointe vers /en/hexagrams/ ; « 图案（英文）» vers /motifs/ ;
  « 数字与来源（法文）», « 联系（法文）» ; libellés courts pour 390 px.
- Crédit : « 与 Claude 合作完成 ».

### i18n-zh.json — travaux

- Section « rapports » (Comptes rendus / Reports) : « 进展报告 » (rapport d'avancement),
  choisi parce que le seul dépôt de la section est un « Progress report ». Plus
  général : « 报告 ».
- « 2 进同步 / 2 进提升 » pour « 2-adic synchronization / lifting » : « 2-adic » se dit
  « 2 进 » (2 进数 = nombres 2-adiques) ; à vérifier par un mathématicien.
- « 严格对数凹 » (strictly log-concave) : terme standard.
- « 在倍乘下封闭 » (closed under doubling), « 取负 » (negation), « 逆倍乘 » (inverse
  doubling) : à vérifier.
- « 方形板本征模态的等值线 » (level sets of a square-plate eigenmode) : « 等值线 »
  pour level sets ; le glossaire n'a que « 等幅线 » (iso-amplitude) — différent ?
- « 莫尔纹理论 » (theory of moiré) : terme courant « 莫尔条纹 / 莫尔纹 ».
- Description du livre : « 依据磬折形法则 » (by the law of the gnomon) — 磬折形 du
  glossaire ; « 法则 » pour « loi ».
- « anterieurs » : vide ({}), aucun dépôt antérieur dans travaux-a-traduire.json.

## Russe (ru)

Traduction faite sans relecteur natif. Points à vérifier, page par page.

### Général

- **« Публикации » / « Научные публикации »** pour « travaux / Research deposits ». Un dépôt Zenodo n'est pas toujours une « publication » au sens strict ; « депозит » est employé dans le texte courant (works) mais sonne comme un calque de l'anglais (le mot russe usuel est « депонирование » / « депонированная работа »). À trancher par un natif ; le libellé de navigation reste court (« Публикации »).
- **« по свободной цене »** pour « prix libre / pay-what-you-want ». Usage courant mais pas figé ; alternative « плати сколько хочешь ».
- **« Главная »** dans les fils d'Ariane : lien vers /ru/ (le modèle thaï garde « Accueil » vers la page française). Choix délibéré, à confirmer.
- Le nom **Anibal Edelberto Amiot** est laissé en latin, non décliné (« предложен Anibal Edelberto Amiot »). Grammaticalement acceptable pour un nom étranger non translittéré, mais un peu raide ; un natif pourrait préférer « автором Anibal Edelberto Amiot ».
- Le titre *La Livrée d'Hermès* reste en latin, sans déclinaison, souvent précédé de « книга » / « трактат » pour porter le cas.

### ru/index.html

- Bouton secondaire « PDF на английском (16 МБ) » : il n'y a pas de PDF russe ; j'ai pointé vers le PDF anglais (taille reprise de en/index.html, « 16 MB »). On pourrait préférer un lien vers /ru/book/ qui propose les quatre PDF.
- « выведенная из креста с петлёй » (« derived from the ansate cross ») et « жаккардовое переплетение » (« Jacquard weave ») : « переплетение » est le terme technique textile (armure), à vérifier dans ce contexte.
- « 256 унифицированных узоров » : conforme au glossaire, mais « унифицированный » est lourd ; c'est le terme imposé.
- Carte « Инструменты » : énumération (« создание узоров, галереи, киматика, обои, печать, кодировщик ») rédigée par moi d'après outils.html, pas traduite d'une carte existante.
- Note de relecture : « Перевод ещё не проверен носителем языка — если вы заметили ошибку, пожалуйста, сообщите нам. » Formulation libre.

### ru/book/index.html

- Breadcrumb « На русском » pour la 3e étape (l'équivalent de « English edition »), alors que l'édition russe n'existe pas encore : « Русское издание » aurait été trompeur. À valider.
- « Русское издание готовится: Anibal Amiot сейчас переводит книгу. » — ton correct ? (« Anibal la traduit »).
- Boutons « Читать (FR) → » etc. : sigles latins FR/EN/ES/TH plutôt que noms russes, pour tenir à 390 px.
- Le bouton principal est le français (original) ; peut-être l'anglais serait plus utile pour un lecteur russe.
- JSON-LD : WebPage (inLanguage ru) qui décrit le Book (inLanguage fr/en/es/th), pas de « translationOfWork » puisque l'édition ru n'existe pas.

### ru/works/index.html

- « Цитируйте каждый депозит по его DOI «всех версий» (all versions) » — calque de l'anglais ; « концепт-DOI » est le terme Zenodo technique, peu connu.
- « Поданы, на рецензировании » pour « Submitted, under review ».
- « никакой результат не объявляется до рецензирования » (« no result announced before review ») — sens à vérifier.
- J'ai ajouté une phrase « Названия депозитов даны на языке оригинала » (les titres restent en anglais/français) : ce n'est pas dans le modèle anglais ; à supprimer si jugé superflu.
- og:image : j'ai mis title-logo-footer-og.png (consigne) alors que en/works utilise og_image_anibal_amiot.png.

### ru/tools/index.html

- **« 60 образов И цзин »** pour « 60 natures du Yi King ». Le lexique emploie « 4 natures » (traduit « 4 природы ») ; « natures » ici est peut-être le même mot technique. Incohérence possible entre « образ » (outil) et « природа » (lexique) — à trancher par l'auteur.
- « Двухцветные узоры v2 … Второе разбиение диагоналей (YA/AY): углы, элементы, статусы полусдвига » — sens technique incertain (« découpe », « statuts »).
- « Узоры SVG … в 4 категориях сочетаний черт » : « traits » = « черты » (comme pour les hexagrammes), mais ici il s'agit peut-être de traits graphiques (« линии »).
- « Печать — Создавайте и скачивайте слои для печати » : « Tirez » (tirer = tirage au sort ? impression ?) est ambigu ; j'ai évité « гадание ». À vérifier.
- « Киматика » (cymatique) : terme russe établi, mais aussi « киматика/циматика » ; « киматика » est le plus courant.
- « жаккардом » (instrumental de « жаккард », le tissu/le procédé) dans la carte Encodeur — usage familier ; peut-être « жаккардовым ткачеством ».
- Libellé « Открыть (на французском) → » ajouté à chaque carte (avec une petite classe CSS .tool-lang) pour dire que l'outil est en français.

### ru/support/index.html

- Bouton « Оплатить на французской странице » (consigne : « payer sur la page française »).
- « текстильное направление » pour « le volet textile ».
- « Платёж защищён Stripe » : courant, mais « Оплата защищена Stripe » est peut-être plus naturel.
- La phrase des langues (« документацию на французском, английском, испанском и тайском, а также готовящиеся китайское и русское издания ») remplace « en quatre langues » ; la seconde moitié parle d'éditions et non de documentation : à reformuler si l'auteur veut rester strict.

### i18n-ru.json — lexique

- Glose **«Ливрея Гермеса»** placée une fois, entre parenthèses, juste après *La Livrée d'Hermès* dans la définition (comme « The Livery of Hermes » en anglais). Autorisé par la consigne ; à retirer si l'on préfère aucune glose.
- « Арифмогеометрия … каждую фигуру книги можно проверить вычислением » : « figure » ambigu (fr. « chaque figure du livre ») ; gardé « фигура ».
- « центрально-симметричной конфигурации черт » : « traits/strokes » rendu par « черты » ; possible « штрихов ».
- « 15 семейств осей × 4 природы » : « natures » → « природы » (pluriel peu naturel) ; voir le doute de la page outils.
- « набивка жаккардовых карт » pour « mise en carte / card-cutting » : terme technique textile à vérifier (« пробивка карт », « насечка карт », « патронирование » sont des candidats ; « патрон » = mise en carte en russe textile).
- « ровно одна диагональная основа, ян или мутантный ян » — traduit de l'anglais (« exactly one diagonal base, yang or yang-mutant ») ; le français dit « un axe diagonal ». Ici ян/мутантный ян en minuscules cyrilliques suivent le glossaire (yang = ян, mutant = мутантный) ; mais s'il s'agit des noms de familles (YANG, YANG mutant), ils devraient rester en latin. À vérifier.
- Critère de demi-décalage : le texte évite « сдвиг на половину » (variante refusée) en disant « полусдвиг — перенос на полпериода ».
- « строго логарифмически вогнут на всей своей внутренности » (travaux) : « intérieur » d'une suite — « во всех внутренних точках » serait peut-être plus idiomatique.
- « Сайт предлагает гадание » pour « a drawing / un tirage » : « гадание » (divination) correspond au tirage du Yi King mais peut sembler trop ésotérique ; « жеребьёвка » serait trop neutre.
- « замощение тогда несёт один мотив вместо двух чередующихся » : « мотив » (et non « узор ») pour éviter un double sens avec le terme du glossaire ; à vérifier.
- Nav : « (англ.) », « (фр.) » abrégés pour la largeur.
- credit : « Создано в сотрудничестве с Claude ».

### i18n-ru.json — travaux

- « Отчёты » pour « Comptes rendus / Reports ».
- « 2-адический подъём » pour « lifting » (terme standard « подъём Гензеля » ; « подъём » seul paraît correct).
- « замкнутых относительно смены знака и удвоения » pour « closed under negation and doubling ».
- « anterieurs » laissé vide : travaux-a-traduire.json n'en contient aucun.

## Thaï — pages existantes modifiées par ce lot

Ce lot a touché du texte thaï déjà publié. Rien n'y a été traduit : ce sont des
**restaurations** (le titre et le nom ne se traduisent pas) et deux
**alignements** de terme. Un lecteur thaï tranche chacun en quelques secondes.

### Le nom de l'auteur (3 occurrences, th/book/index.html)

La translittération « อนิบัล อามิโอต์ » a été remplacée par le nom original,
dans les trois méta-descriptions (description, og:description,
twitter:description) — même phrase aux trois endroits :

- **avant** : `อ่านหนังสือ เสื้อคลุมของเฮอร์เมส โดยอนิบัล อามิโอต์ ออนไลน์ ทีละหน้า พร้อมดาวน์โหลด PDF ฟรี`
- **après** : `อ่านหนังสือ La Livrée d'Hermès โดย Anibal Edelberto Amiot ออนไลน์ ทีละหน้า พร้อมดาวน์โหลด PDF ฟรี`

À vérifier : l'espace entre « โดย » et le nom latin (choisi pour suivre
th/index.html, qui écrit déjà « โดย Anibal Edelberto Amiot »).

### Le titre (22 occurrences thaïes)

« เสื้อคลุมของเฮอร์เมส » → « La Livrée d'Hermès » : th/index.html (10),
th/book/index.html (9), th/search/index.html (1), 360-calques.html (1, le
dictionnaire d'interface thaï), la-livree-d-hermes.html (1, carte de l'édition
thaïe : « อ่าน La Livrée d'Hermès ออนไลน์ ทีละหน้า พร้อมดาวน์โหลด PDF ฟรี »).
L'`alternateName` « เสื้อคลุมของเฮอร์เมส » du JSON-LD de th/index.html est
gardé : il dit ce que le titre veut dire sans remplacer le titre.

À vérifier : les espaces posées autour du titre latin dans la phrase thaïe.

### Deux termes alignés sur la forme majoritaire

« Majoritaire » est un argument de fréquence, pas de justesse :

- **carré magique** : « ตารางเวทมนตร์ » (2 pages : th/index.html, 4 fois dont
  3 méta-descriptions ; th/book/index.html, 1 fois) → « จัตุรัสกล », la forme
  des 66 autres pages thaïes ;
- **hexagramme** : « เฮกซะแกรม » (1 bouton de navigation, th/book/index.html) →
  « ฉักลักษณ์ », la forme des 68 autres pages.

Si le lecteur natif préfère l'autre forme, la changer **dans le glossaire
d'abord** (docs/terminologie-fr-en-es-th.md) et déplacer l'ancienne vers les
variantes refusées : tools/check_glossaire.mjs fera le reste.

## Articles en français seulement — traduction anglaise à faire

Les articles existent en français et en anglais (`en/articles/`). Celui-ci n'a
pas encore sa version anglaise ; il ne porte donc aucun hreflang et n'entre pas
dans la liste anglaise.

- **`articles/le-fil-et-le-carre.html`** — « Le fil et le carré — ce que la
  tradition indienne a construit avant nous » (2026-10-04). Traduction anglaise
  à faire. Quand elle existe : la page dans `en/articles/`, une ligne dans
  `ARTICLES_TRADUITS` (`scripts/langues.js`), puis `node scripts/build-articles.js`
  et `node scripts/build-header.js`. La partie terminologique attend d'abord
  l'avis d'un sanskritiste (l'article le dit lui-même) : traduire après.
  Les termes sanskrits restent en translittération savante (IAST), sans
  simplification (« Nārāyaṇa Paṇḍita », pas « Narayana Pandita »).

## Visionneuse du livre — interface dans les sept langues (2026-10-04, audit A09)

`scripts/langues.js`, champ `lecteur` de chaque langue : titre (« Le Livre —
visualiseur »), « Page {code} — {i} / {n} », « Aller à », « ex. 042 », « Voir »,
les deux aides (clavier, tactile), les noms des flèches et de l'image pour les
lecteurs d'écran, « Télécharger le PDF », le nom de la rangée de langues.
Rédigés par Claude, à relire en espagnol, thaï, chinois, russe et portugais.
Points de doute :

- **th** : « โปรแกรมอ่าน » (visionneuse) — terme courant, mais un relecteur
  préférera peut-être « ตัวอ่าน » ;
- **zh** : « 阅读器 » pour visionneuse ; « 跳至 » / « 查看 » pour le saut de page ;
- **ru** : « Книга — просмотр » ; l'aide clavier « ← → — листать » ;
- **pt** : « visualizador » ; « Descarregar o PDF » (pt-PT, comme les pages du livre).

## Hindi (hi, ajouté le 2026-10-04)

Le livre est celui déposé par Anibal (« हर्मीस की पोशाक »), intact. Les textes
DU SITE en hindi sont de Claude, à relire par un lecteur natif : `hi/` (accueil,
livre, outils, soutien, travaux), le lexique (`data/lexiques_traduits.json`,
entrée `hi`), les descriptions des dépôts (`data/travaux.json`, champ `hi`), la
colonne HI du glossaire, la phrase des langues (`scripts/build-couverture.js`,
table `T.hi`), la visionneuse (`scripts/langues.js`, `lecteur`), le pied
(`includes/footer-hi.html`). Points de doute :

- **termes** : « अंख क्रॉस » (croix ansée), « चित्रफलक » (planche),
  « अंकज्यामिति » (arithmogéométrie), « अर्ध-विस्थापन » (demi-décalage),
  « जमा » (dépôt Zenodo), « प्रगति-विवरण » (compte rendu) ;
- **registre** : un hindi standard, sans ourdou ni anglicismes évitables ; les
  termes techniques sans équivalent établi sont translittérés (हेक्साग्राम,
  पैटर्न, आइगेन-मोड) ;
- **la phrase des langues** : la tournure « में उपलब्ध हैं » est répétée par
  clause, à vérifier à l'oreille.

## Page des 360 calques — thaï (2026-10-04)

- **Terme refusé par le glossaire, laissé tel quel.** Le dictionnaire thaï de
  `360-calques.html` (ex-`impression.html`, objet `UI.th`) emploie
  « เฮกซะแกรม » pour « hexagramme », 5 fois (cartes des quatre catégories et
  textes de navigation) ; le glossaire impose « ฉักลักษณ์ » et classe
  « เฮกซะแกรม » en variante refusée. `tools/check_glossaire.mjs` ne le voit
  pas : il ignore les dictionnaires d'interface des scripts. Décision : un
  défaut de contenu, consigné ici pour un lecteur natif, **pas** de
  remplacement automatique. Le même dictionnaire emploie « ชั้นลาย » pour
  « calque » là où le glossaire dit « แผ่นลาย ».
- **Textes nouveaux, sans relecture native** (thaï et espagnol) : la phrase
  qui relie les 360 calques aux tirages (`calquesRelation`) et les cartes des
  quatre catégories (« ชุด » / « juego » pour un jeu de 24 calques,
  « การทำนาย » / « tirada » pour un tirage). « ธรรมชาติ » et « naturaleza »
  pour « nature » n'ont pas de ligne au glossaire.

## Galerie d'animations — sept pages dans les huit langues (2026-10-05, lot 7)

Les textes de la galerie (titres, groupes, boutons, messages) sont **sans
source humaine** dans les sept langues autres que le français, anglais compris :
écrits pour ce lot, publiés sans attendre (règle d'Anibal). Ils se corrigent
dans `data/galerie-animations.json` (« textes » et, par groupe, « nom » et
« texte »), puis `node scripts/build-galerie-animations.js && node scripts/build-header.js`.
Pages : `galerie-animations.html` et `animations/`, `en/animations/`,
`es/animaciones/`, `th/`, `zh/`, `ru/`, `pt/`, `hi/animations/`. Doutes :

- le nom des six groupes, surtout « Fonds de quantité » et « Polygones —
  orientation », repris de l'outil des fonds (`assets/selecteur-fonds.js`,
  français et anglais seulement) et traduits ici pour les six autres langues ;
- « témoin » (l'animation qui représente un groupe sur l'entrée) : « sample »,
  « muestra », « 样例 », « образец », « amostra », « ตัวอย่าง », « उदाहरण » ;
- le **nom de chaque fond** sur les cartes n'existe qu'en français et en
  anglais : les six autres langues affichent le nom anglais ;
- hindi : « पैटर्न » pour motif (le terme du glossaire ; « नमूना » y est refusé).

## Outils traduits — cymatique, 360 calques, tirage (2026-10-06, étape 1 des outils en langues)

Sept pages nouvelles, écrites par `scripts/build-outils-langues.js` depuis la page
française : `en/cymatics/`, `es/cimatica/`, `th/cymatics/`, `en/360-layers/`,
`es/360-capas/`, `th/360-layers/`, `en/yi-king-draw/`. Leur corps vient du
dictionnaire que chaque page portait déjà (`UI.en`, `UI.es`, `UI.th`) : rien n'y a été
traduit par ce lot, il est seulement devenu visible. La mention de relecture que
cymatique affichait déjà en espagnol et en thaï reste en place.

Où corriger : le corps dans le dictionnaire `UI` de la page française
(`cymatique.html`, `360-calques.html`, `tirage-livree-hermes.html`) ; la tête
(titre, description, données structurées) et le fil d'Ariane dans
`data/outils-langues.json`. Puis `node scripts/build-outils-langues.js`.

**Sans source humaine** (écrits pour ce lot ; « adapté » = repris d'un texte du
site puis complété) :

- `en/cymatics/` (en) :
  - « The tiling whose spatial frequency comes closest to the sound you make. Its figures are the level lines of an exact eigenmode of a plate — not measured. » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la 2e
  - « A listening tool and a result: the sixteen families of axes are the level lines of cos(πx/3), an exact eigenmode of a square plate with guided edges and of a… » — SANS SOURCE
  - « The sixteen families of axes are the level lines of an exact eigenmode of a square plate with guided edges. No measurement has been made. » — SANS SOURCE
  - « The tiling whose spatial frequency comes closest to the sound you make. Three of these patterns coincide, checked triangle by triangle, with eigenmodes of a … » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la suite
- `es/cimatica/` (es) :
  - « El teselado cuya frecuencia espacial se acerca más al sonido que usted emite. Sus figuras son las líneas de nivel de un modo propio exacto de placa — no medido. » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la 2e
  - « Una herramienta de escucha y un resultado: las dieciséis familias de ejes son las líneas de nivel de cos(πx/3), modo propio exacto de una placa cuadrada de b… » — SANS SOURCE
  - « Las dieciséis familias de ejes son las líneas de nivel de un modo propio exacto de una placa cuadrada de bordes guiados. No se ha hecho ninguna medición. » — SANS SOURCE
  - « El teselado cuya frecuencia espacial se acerca más al sonido que usted emite. Tres de estos motivos coinciden, verificado triángulo por triángulo, con modos … » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la suite
- `th/cymatics/` (th) :
  - « การปูลายที่มีความถี่เชิงพื้นที่ใกล้เคียงกับเสียงที่คุณเปล่งออกมามากที่สุด รูปทรงของมันคือเส้นระดับของโหมดเฉพาะที่แม่นตรงของแผ่นเพลต — ยังไม่ได้วัด » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la 2e
  - « เครื่องมือสำหรับการฟังและผลลัพธ์หนึ่ง: ตระกูลแกนทั้งสิบหกคือเส้นระดับของ cos(πx/3) ซึ่งเป็นโหมดเฉพาะที่แม่นตรงของแผ่นเพลตสี่เหลี่ยมจัตุรัสที่มีขอบแบบนำทางและ… » — SANS SOURCE
  - « ตระกูลแกนทั้งสิบหกคือเส้นระดับของโหมดเฉพาะที่แม่นตรงของแผ่นเพลตสี่เหลี่ยมจัตุรัสที่มีขอบแบบนำทาง ยังไม่มีการวัดใด ๆ » — SANS SOURCE
  - « การปูลายที่มีความถี่เชิงพื้นที่ใกล้เคียงกับเสียงที่คุณเปล่งออกมามากที่สุด ลวดลายสามแบบในนี้ตรงกับโหมดเฉพาะของแผ่นเพลตสี่เหลี่ยมจัตุรัส ตรวจสอบทีละสามเหลี่ยม … » — nav-tiles (cymatique) pour la 1re phrase ; SANS SOURCE pour la suite
- `en/360-layers/` (en) :
  - « Draw and download the print layers of La Livrée d'Hermès, in 4 categories of trait combinations, as print-ready SVG. » — adapté de nav-tiles (impression, motifs-svg) ; description, og, twitter, données structurées
- `es/360-capas/` (es) :
  - « Realice la tirada y descargue las capas de impresión de La Livrée d'Hermès, en 4 categorías de combinaciones de trazos, en formato SVG listo para imprimir. » — adapté de nav-tiles (impression, motifs-svg) ; description, og, twitter, données structurées
- `th/360-layers/` (th) :
  - « ทำการทำนายและดาวน์โหลดแผ่นลายสำหรับพิมพ์ของ La Livrée d'Hermès ใน 4 หมวดของการผสมเส้น เป็นไฟล์ SVG ที่พร้อมพิมพ์ » — adapté de nav-tiles (impression, motifs-svg) ; description, og, twitter, données structurées
- `en/yi-king-draw/` (en) :
  - « <title>Yi King draw and chessboard of the 64 hexagrams — La Livrée d'Hermès</title> » — adapté de nav-tiles (tirage, en)
  - « Draw a hexagram at random and discover its square: the Yi King as an oracle, and the chessboard of the 64 changes in binary order 00 → 63. La Livrée d'Hermès… » — nav-tiles (tirage, en) pour la 1re phrase ; SANS SOURCE pour la suite
  - « arithmogeometry, magic squares, solar squares, ansate cross, EGO ALTER, Yi King, Jacquard, verticality, Pythagoras, Plato, anamnesis, ceremonial fabric, live… » — SANS SOURCE (mots-clés)
  - « "Arithmogeometry",         "Magic squares",         "Jacquard weaving",         "Chladni figures",         "Finite geometry" » — SANS SOURCE (données structurées, knowsAbout)
  - « A treatise on arithmogeometry in 111 plates: magic squares built geometrically, from the ansate cross to Jacquard weaving. » — adapté de en/index.html (description)
  - « "name": "Verification scripts for La Livrée d'Hermès" » — SANS SOURCE

Correction de glossaire posée par le générateur : en thaï, le dictionnaire
`UI.th` de `360-calques.html` dit encore « เฮกซะแกรม » (variante refusée) ;
`th/360-layers/` porte « ฉักลักษณ์ », le terme du glossaire. La page française n'a
pas été touchée : à corriger dans son dictionnaire à la prochaine retouche.

## Outils traduits, étape 2 — les galeries (2026-10-06)

Neuf pages nouvelles, en anglais, espagnol et thaï. Ces pages n'avaient **aucun** dictionnaire : leur texte est traduit pour ce lot,
ligne par ligne, dans une table par page (`data/outils-langues/<page>.json`). Chaque ligne y porte sa provenance ; « SANS SOURCE » marque
ce que j'ai écrit. Les termes suivent le glossaire (grain de lecture, figure, parité, demi-décalage, calque, hexagramme).

Où corriger : dans la table de la page, puis `node scripts/build-outils-langues.js`.

- `bicolore.html` → en/two-colour-patterns/, es/motivos-bicolores/, th/two-colour-patterns/ : 39 textes, dont **28 sans source** ; les autres reprennent les tuiles, le dictionnaire de 360 calques ou de cymatique, ou le glossaire.
- `galerie-patterns-unifies.html` → en/three-colour-gallery/, es/galeria-tricolor/, th/three-colour-gallery/ : 41 textes, dont **31 sans source** ; les autres reprennent les tuiles, le dictionnaire de 360 calques ou de cymatique, ou le glossaire.
- `galerie-bicolore.html` → en/two-colour-gallery/, es/galeria-bicolor/, th/two-colour-gallery/ : 65 textes, dont **33 sans source** ; les autres reprennent les tuiles, le dictionnaire de 360 calques ou de cymatique, ou le glossaire.

Reste en français sur ces pages, et pourquoi :
- les noms de familles et de fonds du **fond d'écran fixe** de la galerie bicolore, et la phrase sous son aperçu : ils viennent du module partagé
  `assets/vue-fond-ecran.js`, qui n'a pas encore de langue (chantier de `fonds-ecran.html`) ;
- les infobulles des drapeaux du livre (« bientôt ») : zones engendrées par `scripts/build-langues.js`, communes à toutes les pages.

## Outils traduits, étape 3 — contact, profil, chiffres et sources (2026-10-06)

Neuf pages nouvelles, en anglais, espagnol et thaï, sur le modèle de l'étape 2 (une table par page, `data/outils-langues/<page>.json`,
chaque ligne avec sa provenance ; « SANS SOURCE » marque ce que j'ai écrit). Termes du glossaire : croix ansée, carré solaire, calque,
planche, demi-décalage, grain de lecture, case, accord, système de bandes, région de référence, Carter, licence.

Où corriger : dans la table de la page, puis `node scripts/build-outils-langues.js`.

- `contact.html` → en/contact/, es/contacto/, th/contact/ : 20 textes, dont **17 sans source** ; les autres reprennent les tuiles.
- `profil.html` → en/documentary-profile/, es/perfil-documental/, th/profile/ : 33 textes, dont **29 sans source** pour l'espagnol et
  le thaï. L'anglais reprend la formulation d'en/about/ partout où elle existe. Les titres officiels des deux brevets restent en français,
  avec une glose dans la langue, comme sur en/about/.
- `chiffres-et-sources.html` → en/figures-and-sources/, es/cifras-y-fuentes/, th/figures-and-sources/ : 49 textes, dont **42 sans source** ;
  les autres reprennent les tuiles et le dictionnaire de 360 calques.

Reste en français sur ces pages, et pourquoi :
- les commandes et ce qu'elles impriment (`<p class="commande">`, `<pre class="sortie">`) : c'est la sortie des scripts, telle qu'on
  l'obtient ; l'introduction le dit (« les scripts impriment en français »), une phrase ajoutée à la traduction ;
- les titres officiels des brevets (glosés), et les noms de fichiers.

Laissées sans traduction à cette étape, et pourquoi :
- `telechargements.html` : la page se dit elle-même provisoire (« Le contenu de cette page n'est pas encore défini ») ; la traduire
  maintenant, c'est la retraduire quand elle existera ;
- `la-livree-d-hermes.html` : son rôle est déjà tenu dans chaque langue par la présentation du traité (en/book/, es/libro/, th/book/…),
  et son corps présente déjà chaque édition dans sa langue ;
- `unified-patterns.html` : son panneau porte les 64 textes de Jugement des hexagrammes, qui relèvent du livre — même raison que
  `creation-motifs-yi-king.html`, à faire ensemble ;
- `carter-demo.html` : satellite de l'encodeur, à faire avec lui (CSP stricte, service worker).

## Outils traduits, étape 4 — Unified Patterns (2026-10-06)

Trois pages nouvelles : en/unified-patterns/, es/motivos-unificados/, th/unified-patterns/. Table des textes :
`data/outils-langues/unified-patterns.json` (30 textes, dont **22 sans source** ; les autres reprennent la barre du livre de 360 calques,
les libellés du tirage et des pages d'hexagrammes, le glossaire).

Les textes des 64 hexagrammes du panneau (nom, mot-clé, Jugement, Image) ne sont **pas** retraduits : `scripts/build-outils-langues.js`
les lit à leur source — les tableaux anglais de `tirage-livree-hermes.html` (HEX_KW_EN, IMAGE_EN), et `data/hexagrammes_traduits.json`
pour l'espagnol et le thaï (en relecture, voir plus haut). Une correction faite là passe ici à la prochaine génération.

Reste en français, et pourquoi :
- le nom de fichier du PNG téléchargé (`motif-unifie-NN-<nom>.png`), tiré du nom de l'hexagramme en lettres latines : en thaï, le nom
  disparaît du fichier (`motif-unifie-01-.png`) ;
- les infobulles des drapeaux du livre (« bientôt ») : zones engendrées par `scripts/build-langues.js`.

## Outils traduits, étape 4 — Créer un motif (2026-10-06)

Trois pages nouvelles : en/create-a-pattern/, es/crear-un-motivo/, th/create-a-pattern/.

- Interface : `data/outils-langues/creation-motifs-yi-king.json`, 71 textes, dont **62 sans source** (les autres : tuiles, glossaire,
  pages d'hexagrammes).
- Noms, Images et Jugements des 64 hexagrammes : lus dans leurs traductions existantes, comme pour Unified Patterns. Deux écarts
  connus avec le français de cet outil : son Jugement du n° 1 est au pluriel (« Les traits pleins s'élancent seuls… ») là où la
  traduction suit le singulier du tirage ; et 32 de ses mots-clés diffèrent de ceux du tirage — ceux-là sont traduits à part.
- **Tout SANS SOURCE**, dans `data/outils-langues/creation-motifs-yi-king-textes.json` : les 32 mots-clés propres à l'outil, les
  32 jugements de paires (PAIRS_FR, environ 860 mots), les 32 idées médianes (PAIRES_32, environ 1 430 mots), et les termes des
  étiquettes des 60 images (Yang fixe → Fixed yang / Yang fijo / หยางคงที่ ; mutant suivant le glossaire). Chaque texte garde son
  français : s'il change dans la page, la génération échoue au lieu de laisser la traduction dériver. Ces textes sont d'Anibal et
  touchent au livre : c'est la partie à relire en premier.

Reste en français, et pourquoi :
- le texte des 32 paires à télécharger (`32-paires-chrono-FR.pdf`) : le bouton le dit (« en français ») ;
- les noms de fichiers (`grille.png`, `grille.json`, le SVG) ;
- les infobulles des drapeaux du livre (« bientôt ») : zones engendrées par `scripts/build-langues.js`.

## Galerie d'animations — libellés des cartes d'assemblage (2026-10-06)

Les dix cartes `+…` nomment désormais le fond **et** la figure (« aplat + étoile à 95 % »),
composés par `scripts/build-galerie-animations.js` depuis `data/fonds/collection-v1.json`
(forme, échelle) et le glossaire (nom de la forme). Le français et l'anglais viennent du
prompt d'Anibal ; le reste est **SANS SOURCE**, à relire :

- les cinq formes (étoile, rond, carré, croix, losange) en ES, TH, ZH, RU, PT, HI —
  glossaire, lignes « (forme de superposition) » ;
- le gabarit `assemblage` (« {fond} + {forme} à {p} % ») et `altAssemblage` en ES, TH, ZH,
  RU, PT, HI — `data/galerie-animations.json`. TH « มาตราส่วน », ZH « 比例 », RU « масштаб »,
  HI « पैमाना » disent « échelle » : à confirmer.

Défaut connu, non corrigé dans ce lot : dans les six langues autres que FR et EN, le **nom
du fond** reste en anglais (« solid + disco al 45 % ») — `nomDuFond` d'
`assets/selecteur-fonds.js` n'existe qu'en français et en anglais.

## Lecteur — avis de repli au changement de langue (2026-10-07)

`scripts/langues.js`, `lecteur.repliPage` : quand la page lue n'existe pas dans l'édition
choisie, le lecteur va à la plus proche et le dit. FR et EN écrits ici ; ES, TH, ZH, RU, PT,
HI **SANS SOURCE**, à relire. Aujourd'hui les huit éditions ont les mêmes 111 pages : l'avis
ne s'affiche pas encore, il attend une édition plus courte.

Lexique thaï : « ตัวเลขและแหล่งที่มา (FR) » perd « (FR) » — la page existe désormais en thaï
(`th/figures-and-sources/`), et le bouton y mène.

## Annonce de la langue d'un lien (2026-10-07)

`scripts/langues.js`, `ANNONCES` : la langue en clair après un lien vers une page restée en
français ou en anglais (« Tools (French) », « Motivos (inglés) »). Les formes reprennent celles
que les pieds de page employaient déjà ; « (en anglais) » (FR) et « (на французском) » appliqué
aux tuiles sont à relire avec le reste.
## Fil d'Ariane des pages du livre EN, ES, TH (2026-10-07)

`en/book/`, `es/libro/`, `th/book/` : le fil d'Ariane était en français (« Accueil », « Fil
d'Ariane ») sur des pages anglaise, espagnole et thaïe. « Home », « Inicio », « หน้าแรก » viennent
des lexiques traduits ; « Breadcrumb » de tools/livre_html.py. **SANS SOURCE** : « Ruta de
navegación » (ES) et « เส้นทางนำทาง » (TH), le nom du fil pour les lecteurs d'écran.

## Noms des navigations, validation HTML (2026-10-07)

`data/galerie-animations.json`, clés `ariane` et `navSuite` : le nom, pour les lecteurs d'écran,
du fil d'Ariane et de la navigation « groupe précédent / suivant » des pages d'animations
(deux navigations sans nom distinct, relevées par html-validate). FR et EN écrits ici ;
**SANS SOURCE**, à relire : ES « Ruta de navegación » / « Grupo anterior o siguiente »,
TH « เส้นทางนำทาง » / « กลุ่มก่อนหน้าหรือถัดไป », ZH « 面包屑导航 » / « 上一组或下一组 »,
RU « Навигационная цепочка » / « Предыдущая или следующая группа »,
PT « Trilho de navegação » / « Grupo anterior ou seguinte », HI « ब्रेडक्रंब » / « पिछला या अगला समूह ».
Aussi `tools/livre_html.py` : « Chapitres (bas de page) » / « Chapters (end of page) » ;
`scripts/nav-tiles.js` : « Draws &amp; prints » ; `encodeur.html` : « Parties de l'encodeur ».

## Registre des dépôts : Chapitre VIII (2026-10-07)

`data/travaux.json`, entrée « Chapitre VIII — Le Jeu » (10.5281/zenodo.23189275) : seule la
description française existe, recopiée de la première phrase de la fiche Zenodo d'Anibal. Les
descriptions en, zh, ru, pt, hi sont **absentes**, pas traduites : rien ne parle en son nom sans sa
relecture. La page Travaux omet la description dans ces langues jusqu'à ce qu'Anibal les écrive ou
relise des propositions.

## Chiffres et sources — la phrase qui renvoie à resultats-etablis.json (2026-10-07)

Sous le tableau de `chiffres-et-sources.html`, une phrase renvoie à
`data/resultats-etablis.json`. Sa traduction anglaise, espagnole et thaïe est écrite
pour ce lot, **sans source** (`data/outils-langues/chiffres-et-sources.json`, dernière
entrée) : à relire dans les trois langues.

## Article « Les formes et les figures : une transcription » (2026-10-08)

`articles/formes-et-figures-transcription.html` : le corps est la révision 46 de l'artefact
Claude Docs d'Anibal, recopiée mot pour mot (contrôle : mêmes mots que l'export Markdown).
Ce qui n'est **pas** de sa main, à relire :

- la section **« Vérifier »** en tête (trois phrases) et les **commandes** posées sous les
  énoncés chiffrés (`python tools/…`), demandées par `PROMPT-integration.md` ;
- les deux **formules**, réécrites en HTML (le site ne rend pas le LaTeX), et un retour à
  la ligne avant « dans chaque **colonne** » que l'export avait perdu ;
- la **meta description** et l'**extrait** de la liste des articles (l'extrait est une phrase
  de l'article) ; les catégories Géométrie, Livrée, Divination ;
- ~~la figure `formes-colonne.png`~~ : remplacée le 2026-10-08 par l'originale d'Anibal
  (mêmes cases que la version recalculée ; seules les étiquettes différaient).

## Échelle, rosaces et croix ansées (2026-10-08)

Versés depuis les envois d'Anibal : `tools/verify_echelle.py` (version « rosace », avec le
point 6 « la rosace lit le trigramme ») et `data/elements-052.json` (corrigé de sa main :
« rosace », renvoi à `croix_ansee.py`). Reportés sur les scripts du dépôt, sans défaire
`lldh_commun.py`, et à sortie identique ligne pour ligne : `pavage_miroirs.py`,
`verify_invariants.py`, `transcription.py`, et le `--json` qui n'écrase plus de
`transcription.py` et `verify_quadricolore.py`. Décisions confirmées par Anibal : en-tête
signé de `croix_ansee.py` gardé, second `verify_echelle.py` (« soixante-six ») non versé,
« six points » gardé dans `verify_quadricolore.py`.

L'article `articles/formes-et-figures-transcription.html` est à la **révision 82** (lue
dans l'artefact Claude Docs, construite sur le docx de la 81 ; mêmes mots). « neuf
scripts » : le tableau « Vérification » porte `transcription.py` et `croix_ansee.py`, et
`tools/verifier_formes_figures.py` relance les mêmes neuf — décision d'Anibal : chacun
couvre un énoncé de l'article que l'autre ne couvre pas. Le tableau des rosaces liste
leurs propriétés de position (révision 81).

Ce qui n'est pas de sa main, à relire :

- les **commandes** ajoutées sous les nouveaux énoncés : `verify_echelle.py` sous « Seul le
  décalage diagonal », « Chaque classe pose exactement quatre cases », « Les trois bascules
  de la forme de colonne », « Et trois cases suffisent », « Les quatre colonnes de la page
  053 » ; `croix_ansee.py` et `verify_echelle.py` sous « Appelons rosace » ;
- « **Neuf** scripts le vérifient » (meta description) et « Les **neuf** vérificateurs » dans
  la section « Vérifier » et dans `llms.txt`.
- ~~`verify_echelle.py` : point 6 écrit avant le point 5 dans l'en-tête~~ — corrigé par
  Anibal (2026-10-08), code et sortie inchangés.

Le contrôle des énoncés (`tools/check_resultats_etablis.mjs`) compare maintenant au texte
seul — balisage retiré, entités décodées, espaces réduits —, pour qu'un mot en gras dans la
page ne fasse pas échouer la comparaison. Un essai de plus vérifie qu'un mot changé est
toujours refusé.

## Dérivation et troisième condition du protocole (2026-10-08)

Versés depuis les envois d'Anibal : `tools/derivation.py` (H1 « les voisins sont des
miroirs », et ce qui s'en déduit) et la troisième condition de `tools/protocole_general.py`
(bijection : chaque bloc de *n* valeurs partagé exactement par les lignes *k* et
*n*−1−*k*). La correction de `protocole_general.py` est reportée sur la version du dépôt,
qui importe `lldh_commun.py` ; sortie identique ligne pour ligne à celle du fichier envoyé.
Les deux scripts sont lancés en CI et cités dans `data/resultats-etablis.json`. À relire :

- **`protocole_general.py`, témoin d'indépendance** : `doublons = len(g * 0) == 0 and …` —
  la première moitié est toujours vraie (`g * 0` est une liste vide) ; le test réel est la
  seconde moitié. Sans effet sur le résultat, laissé tel quel.
- **`derivation.py`, recherche d'une relation entre blocs voisins** : seuls les voisins en
  ligne (C et C + 1) sont comparés, sous cinq opérations à une permutation de couleurs
  près ; l'en-tête dit « entre blocs voisins » sans préciser le sens.
- ~~**`derivation.py`, « Il en reste quatre »**~~ — repris par Anibal dans la révision 87
  de l'article (sous-section « Ce qui se démontre, et ce qui s'observe »), versée par ce
  lot avec deux commandes `python tools/derivation.py` (sous « 128 sur 128 dans chaque
  sens » et « Ce qui ne s'en déduit pas ») ; `tools/verifier_formes_figures.py` relance
  dix scripts, comme le tableau « Vérification » ; « Dix scripts le vérifient » (meta) et
  « Les dix vérificateurs » (section « Vérifier », `llms.txt`) sont de moi.

## Les comptes du papier « Un protocole ponctuel » (2026-10-08)

Le papier reste hors du site (décision d'Anibal) ; seul le script qui en imprime les
chiffres est versé. `tools/pavage_miroirs.py` reprend l'envoi d'Anibal
(`pavage_miroirs_3.py`) sur la version du dépôt qui importe `lldh_commun.py` — sortie
identique ligne pour ligne, avec et sans `--echantillons` : le sous-groupe des seize à
l'ordre 12, la forme « h par colonne, v par ligne », et les deux tirages à graine fixée
(70 magiques sur 4 000 motifs à l'ordre 18, dont 1 de la forme ; 369 étiquetages conformes
aux deux conditions d'effectifs sur 400 000 à l'ordre 6, 0 aux ordres 10 et 14). La CI le
lance avec `--echantillons` (≈ 70 s). À relire :

- **`echantillon_graines`** ne tire que des étiquetages conformes aux deux conditions
  d'effectifs (la ligne par construction, la colonne testée) ; la condition de bijection
  n'est pas testée. Le papier dit « tiré au hasard parmi ceux qui les respectent » juste
  après « les trois réunies » : les chiffres qui suivent portent sur les deux conditions
  d'effectifs seulement (le papier le dit ensuite en toutes lettres).
- **`forme_annoncee`** vérifie la forme sur 8 graines, non sur les 256 ; à l'ordre 18,
  les 256 coûteraient environ 3 s de plus.
- ~~**Un compte exhaustif, fait pour contrôle et non versé**~~ — repris par Anibal
  (`pavage_miroirs_4.py`) : la règle des miroirs h(i, j) = h(m−1−i, j),
  v(i, j) = v(i, m−1−j), et `--exhaustif` énumère les 262 144 motifs de l'ordre 18 sur
  deux graines (4 096, tous conformes à la règle). Les six équations trouvées pour
  contrôle en sont le cas m = 3.
- **La règle « à tout ordre »** : elle est exhaustive aux ordres 12 et 18 seulement ; aux
  ordres 24 et 30, le script tire 64 motifs conformes (tous magiques) et 200 motifs au
  hasard hors règle (aucun magique). L'en-tête dit « une seule règle le décrit à tout
  ordre » : c'est démontré à 12 et 18, échantillonné au-delà.

## Livraison 13 : étiquetages magiques, graines, portée de la règle (2026-10-08)

Les cinq scripts sont versés tels quels ; toutes les valeurs de `LIVRAISON.md` sont
reproduites dans le conteneur (journaux dans `docs/journaux/2026-10-08/`). Le papier
(révision 35) reste hors du site. De moi, à relire :

- **Cinq entrées** dans `data/resultats-etablis.json` (`etiquetages-magiques-comptes`,
  `etiquetages-ordre6-pavables`, `etiquetage-ordre-2-absent`, `graines-ordres-4-a-34`,
  `regle-miroirs-portee`) : intitulés, notes et choix des lignes citées. Les énoncés sont
  copiés de `LIVRAISON.md`, versée dans `docs/sources/2026-10-08/livraison13/`.
- **Le workflow `check-etiquetages.yml`** : `enum6.py` (il sort en erreur de lui-même) et
  `graine_sat.py --ordre 2` (il ne sort pas en erreur ; `check_sorties_ci.mjs` exige la
  ligne « AUCUN … »), avec `ortools==9.15.6755`. Job à part, parce que
  `check_sorties_ci.mjs` relance chaque script cité.
- **`/tools/pavables6.json` dans `.gitignore`** : le cache d'`enum6.py` (1,6 Mo).
- **« Quatre scripts »** : `LIVRAISON.md` dit quatre fichiers, l'archive en contient cinq
  (`miroirs_graine.py` en plus). Et « les quatre autres n'utilisent que la bibliothèque
  standard » : `portee_miroirs.py` importe `graine_sat`, donc `ortools`, sans condition ;
  `miroirs_graine.py` aussi dans son `main`.
- **La graine d'ordre 10 ou 14** sort de CP-SAT à 8 processus : trois relances de
  `portee_miroirs.py` donnent le même bilan (8/16, 0/16), mais rien ne garantit la même
  graine. « À l'ordre 10 la graine pave avec huit motifs » porte sur une graine.
- **« Nécessaire partout »** : testé sur le corpus, 200 + 200 graines d'ordre 6, une graine
  d'ordre 10, une d'ordre 14. Les 10 240 non pavables ne sont testées que sur 200.
- **`portee_miroirs.py` en assertion** : question d'Anibal, en attente de sa réponse ;
  pour l'instant journal local seulement.

## Livraison 14.10 : la croix ansée à l'ordre n (2026-10-08)

Les neuf scripts sont versés tels quels (14.8, puis `compte_croix.py` de la 14.10). Les
valeurs de `LIVRAISON.md` sont reproduites dans le conteneur, journaux dans
`docs/journaux/2026-10-08/`. Les papiers (révisions 66 et 73, `.docx` et `.md`) restent hors
du dépôt. De moi, à relire :

- **Dix entrées** dans `data/resultats-etablis.json` (`croix-…`, `suite-croix-figures-6-8`,
  `parite-suit-de-I`, `ligne-egalite-centre`, `profils-ordre-6`) : intitulés, notes, lignes
  citées. Énoncés copiés de `LIVRAISON.md` (14.10).
- **CI `check-etiquetages.yml`** : `croix_auto` (après `enum6`), `compte_figures`,
  `compte_croix --ordre 6`, `croix_existence --ordres 6,8,12`,
  `ligne_necessaire --ordres 6,10,14,18`, `profils --ordre 6`. `profils.py` ne sort pas en
  erreur : ce sont les lignes citées qui le tiennent.
- **Ordre 18, traits par ligne** : `croix_existence.py` imprime ici [1, 3, 5, 7], la table
  « Existence par ordre » dit 1, 3, 5. Le solveur rend un autre carré ; la colonne « traits
  par ligne » de cette table décrit un carré, pas l'ordre.
- **« Retrouve 2 à l'ordre 6 et 0 à l'ordre 8 par un chemin indépendant »** (tableau des
  fichiers, ligne `compte_croix.py`) : vrai avec `--sans-pretest` seulement ; sans le
  drapeau, l'ordre 8 est conclu par le pré-test. L'en-tête 14.10 le dit, la ligne du tableau
  non.
- **L'ordre 12** n'est compté que par le pré-test (modèle complet INFEASIBLE), pas figure
  par figure.
- **`profils.py` à l'ordre 10** : 15 profils sur 26 « non tranché » en 60 s chacun dans le
  conteneur.
- **`suite_croix.py` à l'ordre 10** s'arrête au plafond (200 figures, « fin = PLAFOND ») :
  non exhaustif, non cité.
- **`check_no_donnees_en_dur.py`** : `('compte_figures.py', 'ATTENDU')` ajouté à la liste blanche, avec sa raison (table de valeurs attendues d'une assertion).

## Dépôt 15.11 : témoins, parité de n/2, écarts (2026-10-09)

Neuf scripts neufs versés tels quels ; `compte_etiquetages.py`, `enum6.py` repris tels
quels ; changements de texte de `pavage_miroirs.py` et `protocole_general.py` reportés sur
les versions `lldh_commun` (sorties identiques à celles d'Anibal). `data/temoins.json` et
`data/*.txt` versés. Le papier (révision 116) reste hors du dépôt. De moi, à relire :

- **`tools/verifie_portee.py`** — l'assertion de `portee_miroirs.py` demandée par Anibal,
  sur le patron de `verifie_temoins.py` : corpus, échantillons d'ordre 6 (cache d'`enum6`),
  et les 27 témoins magiques de `data/temoins.json`, sans solveur. **Il sort en erreur** :
  la graine d'ordre 4 (VJJV / BRRB / BRRB / VJJV) est invariante par les deux miroirs, ses
  256 motifs sont magiques, 16 seulement conformes. La nécessité tient sur les 26 autres.
  Rien n'est corrigé ; le script n'est pas en CI tant que la portée n'est pas décidée
  (ordre ≥ 6 ? graines non invariantes ?).
- **Le bilan à l'ordre 10 dépend de la graine** : 8/16 pour la graine, 16/16 pour la croix
  ansée, 0/16 pour les témoins de ligne et de parité. À l'ordre 14 : 0/16 ou 4/16.
- **`statut_depot`** : champ nouveau dans `data/resultats-etablis.json`, au vocabulaire des six
  statuts de `DEPOT.md`, posé sur les entrées du dépôt 15.11 et sur
  `croix-ansee-absente-8-12` et `-16` (passées à « 1. démontré », l'ancien statut dans
  `statut_depot_anterieur`). Le contrôle ne le lit pas.
- **CI `check-etiquetages.yml`** : `verifie_temoins`, `identite`, `exhaustif6`,
  `reseau --ordres 8,12,16,20 --fenetre 0`, `parite`.
- **Énoncés modifiés** : `protocole-quatre-classes-256` (nouvelle phrase finale, l'ancienne
  dans `enonce_anterieur`) ; `pavage-miroirs-ordre-6m` (« deux équilibrages » dans trois
  lignes citées).
- **Les deux écarts textuels de la 14.10** (colonne « traits par ligne », ligne
  `compte_croix.py` sans `--sans-pretest`) sont dans la copie de `LIVRAISON.md` de la 14.10,
  qui reste telle quelle : la correction est dans le papier et `DEPOT.md`.
- **Durées** : balayage de `congruences` 6 s ici (~20 min annoncées), `ecarts --direction`
  29 s (~3 min).

## Dépôt 15.14 : portée de la règle des miroirs (2026-10-09)

Décision d'Anibal : la nécessité vaut « pour toute graine non invariante par les miroirs »
(« aux ordres ≥ 6 » est réfuté : graines invariantes aux ordres 8, 12, 16). Son
`verifie_portee.py` remplace le mien et entre en CI. Le papier (révision 130) reste hors du
dépôt. De moi, à relire :

- **Trois entrées** : `portee-necessite-non-invariantes`, `miroirs-hors-portee`,
  `reciproque-locale-m-impair`.
- **`paire0-ordres-4-26`** : l'énoncé du 15.11 (0, 2, 0, 8, …) comptait des états
  fusionnés ; remplacé par celui du 15.14 (multiplicités), l'ancien dans `enonce_anterieur`,
  l'ancienne preuve dans `preuves_anterieures`.
- **`temoins-29-sans-solveur`** : la ligne citée passe à « les 31 témoins passent. » ; l'id
  garde 29.
- **Tableau d'existence des graines invariantes** (4, 8, 12, 16 oui ; 6, 10, 14 non) : refait
  par CP-SAT dans la session, concordant, non versé.
- **Écart de nombre** : le message parlait de la révision 128 et de « deux nouveaux
  scripts » ; l'archive porte la révision 130 et aucun script neuf (`verifie_portee.py`
  remplace le mien, `parite.py` gagne la réciproque).

## Outils traduits, étape 2 — Fonds d'écran (2026-10-09)

`fonds-ecran.html` → en/wallpapers/, es/fondos-de-pantalla/, th/wallpapers/. Deux endroits à relire :

- **la page** : `data/outils-langues/fonds-ecran.json`, 23 textes, dont **11 sans source** ; les autres reprennent les tuiles
  (`scripts/nav-tiles-libelles.js`, entrée « fonds-ecran », pour es et th — l'anglais y est SANS SOURCE) ou la table de la
  galerie bicolore. L'introduction du livre et les boutons de téléchargement viennent des textes communs, déjà relus ailleurs.
  Où corriger : dans la table, puis `node scripts/build-outils-langues.js`.
- **l'outil lui-même** (cartes, aide en neuf points, barre de l'écran plein, messages d'erreur, texte de pause) :
  `assets/outil-fond-ecran.js`, dictionnaire `TEXTES` en tête du module, 53 clés en anglais, espagnol et thaï, **toutes sans
  source**. Le module lit la langue dans `<html lang>` ; le français est le repli, et la page française rend exactement le même
  texte qu'avant (vérifié en comparant son DOM avec l'ancien module, et par `check_outils_langues.mjs local --depuis origin/main`).
  Choix à relire : « Ground » pour « Fond » (bit 0) et « Figure » pour « Figure » (bit 1), comme dans la galerie bicolore ;
  « Full Reactive » / « Full Reactivo » gardent l'anglais du nom de mode ; « Draw page » / « página Tirada » pour la page Tirage.

Reste en français sur ces pages, et pourquoi :
- les **32 textes de paires** affichés à la pause (`PAIRS32`) : c'est déjà le cas sur 360 calques en/es/th ; à traduire une seule fois
  pour les deux pages, dans un lot à part ;
- la phrase du **sélecteur de fond** (« quantité · contraste à distance », « échelle ») : module partagé `assets/vue-fond-ecran.js`,
  sans langue ;
- les liens du **script** (« Figer », lien du fond fixe) mènent à la galerie bicolore française : ils portent l'état du motif dans
  l'adresse, que la page traduite lit de la même façon, mais je ne les ai pas basculés sans le vérifier.

Ailleurs sur le site, pour que les liens visent la page dans la langue du visiteur :
- l'introduction de la galerie d'animations en/es/th (`data/galerie-animations.json`, clé `fondsEcran`) perd « (in French) » ;
- le bouton « Wallpaper » des pages du livre en/es/th (pages écrites à la main) ;
- l'essai de `tools/check_langue_des_liens.mjs` prenait `fonds-ecran.html` comme exemple de page restée en français : il prend
  désormais `encodeur.html`.

## Outils traduits, étape 2 — Encodeur (2026-10-09)

`encodeur.html` → en/encoder/, es/codificador/, th/encoder/. Une seule table, `data/outils-langues/encodeur.json` :
210 textes, **tous sans source** sauf le fil d'Ariane (« Encoder », « Codificador », « ตัวเข้ารหัส », repris des tuiles).
Elle couvre la page et le module de l'outil, qui est en ligne dans la page : messages d'erreur, résultats, infobulles
des référents. Où corriger : dans la table, puis `node scripts/build-outils-langues.js`. Aucune traduction ne porte de
guillemet droit ' ou " (ces textes vivent aussi dans des chaînes JavaScript) : en écrire un casserait le module.

Choix à relire :
- les termes que le français laisse en anglais restent en anglais : offer, fingerprint, vault, Exchange, passphrase,
  forward secrecy, manifest, tag, Nonce ;
- en anglais, le vocabulaire suit l'article *The encoder: hiding is not protecting* (grid, block, grammar, noise) ;
- en espagnol, « grille » est « cuadrícula », comme dans la tuile espagnole de la démo Carter Random (scripts/nav-tiles-libelles.js) ; « sel » est « sal » ;
- **en thaï, « Carter » est resté en latin** (Carter-256, Carter-Random, « Passphrase Carter »), alors que le glossaire
  (`docs/terminologie-fr-en-es-th.md`, ligne « Carter (l'encodeur) ») donne « คาร์เตอร์ ». Je l'ai gardé en latin parce
  que ce sont des noms de variantes, écrits tels quels dans le sélecteur et les fichiers ; à trancher.

Ce qui diffère des autres outils traduits :
- **la CSP** : l'encodeur n'exécute ses scripts en ligne que par leur empreinte SHA-256. Le générateur recalcule la balise
  des pages traduites ; `tools/check_csp.mjs` les vérifie aussi, par son propre calcul ;
- **pas de service worker sur les pages traduites** : `encodeur-sw.js` met en cache la page française, et sa portée
  (`./encodeur`) ne couvre pas en/es/th. Le mode hors ligne reste celui de la page française. Le faire marcher dans les
  trois langues demanderait de changer le service worker (ses adresses en cache, sa portée), donc une décision ;
- `CACHE_VERSION` du service worker est recalculée (`check_encodeur_sw.mjs --ecrit`) : la page française a pris son
  bloc hreflang ;
- les noms des fichiers téléchargés restent français (grille_carter.csv, grille_steganographique.csv), comme le texte qui
  les cite.

Ailleurs : le lien « Open the encoder (in French) » de l'article anglais sur l'encodeur, et le bouton « Encoder » des
pages du livre en/es/th, visent la page de leur langue ; l'essai de `check_langue_des_liens.mjs` prend désormais
`carter-demo.html` comme page restée en français.
## Les 32 textes de paires en anglais, espagnol et thaï (2026-10-09)

Les textes d'Anibal (mot-clé et paragraphe) affichés à la pause des fonds d'écran et sous chaque hexagramme de
360 calques étaient restés en français sur les pages en/es/th (section « Fonds d’écran » ci-dessus). Ils sont traduits
**une fois** pour les deux pages, dans `data/outils-langues/paires-32.json`, **tous sans source**. Le générateur les lit
par le mot-clé français et échoue si le texte français d'une page change sans la table.

Choix à relire :
- **citations du Yi King** (« ») : en anglais Wilhelm/Baynes, entre “ ” — “sublime success” pour le Créateur et le
  Réceptif (paire 1), “supreme success” ailleurs, “without error” pour le Retour (paire 2, « sans erreur »), “without
  blame” pour « sans faute » (paire 26) ; en espagnol Wilhelm/Vogelmann, « elevado éxito », « sin falla » (paire 2),
  « como el sol al mediodía » ; en thaï, traduites pour ce lot (le site n'a pas de Jugement canonique en thaï) ;
- **mots-clés anglais** : « Bascule » → Tipping point, « Prestance » → Presence (« Bearing » sert déjà à « Tenue »),
  « Dépouillement » → Divestment ;
- **espagnol** : « rasgo » pour trait et « juicio » pour jugement, comme les autres pages espagnoles ; noms
  d'hexagrammes du site en minuscules dans la phrase (« el influjo », « la merma ») ; « Délivrance et famille » →
  « Liberación y clan » (nom du site « El Clan ») ; « jeune ignorant » → « el joven necio » (Vogelmann) ;
- **thaï** : les incises « dit l'un », « dit l'autre » sont placées après la proposition, un peu raides ;
  « Renouvellement » → การเริ่มใหม่ ; « sans feu ni lieu » gardé littéral (ไร้เตาไฟไร้ที่พำนัก), pour garder le feu du
  Voyageur.

Le générateur lit désormais aussi un tableau (`const X = [ … ]`), pour le `PAIRS_32` de 360 calques.
## Tirage du Yi King en espagnol et en thaï (2026-10-09)

`tirage-livree-hermes.html` → es/tirada-del-yi-king/, th/yi-king-draw/ (l'anglais existait). La page française ne
porte que les langues fr et en : elle ne change pas. Ce qui vient d'ailleurs :
- **noms, Jugements et Images des 64 hexagrammes** : `data/hexagrammes_traduits.json`, déjà publié sur les pages
  es/hexagramas/ et th/hexagrams/ ;
- **commentaires des traits mutants et trigrammes** : repris tels quels du même fichier ;
- **interface** (99 libellés) et **en-tête** (titre, description, données structurées) : `data/outils-langues/tirage.json`
  et les « remplacements » de `data/outils-langues.json`, **sans source**.

Choix à relire :
- espagnol : « rasgo » et « teselado » (comme es/hexagramas/) alors que es/360-capas dit « línea mutante » et
  « pavimentación » ; « tablero » pour l'échiquier ; « Léxico » comme le menu espagnol ;
- thaï : « mutant » = กลายพันธุ์ (glossaire) alors que th/360-layers dit เส้นแปรเปลี่ยน ; Image et Jugement =
  ภาพลักษณ์ / คำตัดสิน (pages des hexagrammes) alors que th/360-layers dit ภาพ / คำพิพากษา ; « carrés magiques » =
  จัตุรัสกล (glossaire) ;
- le bouton PDF dit « 16 MB » pour l'espagnol et le thaï (taille réelle des fichiers) ; l'accueil thaï annonce
  « 13 MB » — écart à trancher, non corrigé ici ;
- le lien « en savoir plus » d'un hexagramme mène à la page hexagramme **française**, comme déjà sur la page anglaise :
  le script compose l'adresse française (`hexagramPageUrl`) ; le faire viser la page de la langue est un lot à part ;

Ailleurs : la carte « Tirada » / « การทำนาย » des accueils espagnol et thaï visait la page anglaise (« Se abre en
inglés. », « เปิดเป็นภาษาอังกฤษ ») ; elle vise la page de sa langue et perd cette phrase (`check_accueils.mjs` l'exigeait ;
son essai reconnaît les deux adresses). Le bouton « Tirada » des pages du livre es/th aussi.

Le générateur sait désormais compléter le dictionnaire d'une page traduite (`cfg.dictionnaire`) et remplacer des
données par langue (`cfg.donnees`, forme « dictionnaire »).

## Téléchargements des motifs en anglais, espagnol et thaï (2026-10-09)

`telechargements.html` → en/downloads/, es/descargas/, th/downloads/. Une table, `data/outils-langues/telechargements.json` :
- **« textes »** : titre, description, fil d'Ariane, trois paragraphes, **sans source** (le fil d'Ariane reprend les tuiles) ;
- **« zone »** : les libellés de la liste des fichiers. Cette liste n'est pas traduite à la main : `scripts/build-telechargements.js`
  la rend dans chaque langue depuis les fichiers publiés (poids, date, empreinte lus dans les fichiers), avec ces libellés,
  les mois de la langue et son séparateur décimal (calendrier grégorien en thaï). La page française reste écrite à
  l'identique.

Choix à relire : « cells / tilings », « celdas / teselados », « เซลล์ / การปูลาย » (usage des pages traduites du site) ;
« fingerprint », « huella », « ค่าแฮช » pour « empreinte ».

À savoir pour une réexportation des fichiers : relancer `node scripts/build-telechargements.js` **puis**
`node scripts/build-outils-langues.js` ; sinon `build-outils-langues.js --verifie` (CI) échoue sur les trois pages
traduites, dont la liste ne correspond plus aux fichiers.

Ailleurs : le bouton « SVG Patterns » des pages du livre en/es/th vise la page de sa langue.
## Tirage traduit : le lien vers la page de l'hexagramme (2026-10-09)

Sur les pages traduites du tirage, « More about this hexagram → » menait à la page hexagramme **française** : le script
compose l'adresse française (`hexagramPageUrl`). Le générateur remplace désormais cette fonction, dans les pages
traduites seulement, par la table des 64 adresses de la langue (`scripts/hexagrammes-adresses.js`, la source des
générateurs de pages hexagrammes) et échoue si une de ces pages manque. La page française ne change pas. Rien à relire
côté texte. S'applique aux trois langues du tirage : en/yi-king-draw, es/tirada-del-yi-king, th/yi-king-draw — ce qui règle
le point « en savoir plus » laissé ouvert dans la section du tirage en espagnol et en thaï.
## Dépôt 15.34 : théorème positif, classification, recollement (2026-10-09)

Deux scripts neufs versés tels quels (`construction.py`, `recollement.py`) ; dix scripts
repris tels quels (`compte_croix`, `croix_existence`, `miroirs_graine`, `portee_miroirs`,
`reseau`, `parite`, `temoins`, `exhaustif6`, `verifie_portee`, `verifie_temoins`) ;
changements de texte de `pavage_miroirs.py` et `protocole_general.py` reportés sur les
versions du dépôt (sorties identiques à celles d'Anibal). `data/temoins.json` (34 témoins)
et `data/*.txt` versés, `DEPOT.md`, `README.md` et `requirements.txt` copiés dans
`docs/sources/2026-10-09/depot-15.34/`. Le papier (rev194) reste hors du dépôt. De moi, à
relire :

- **ÉCART 284 → 286.** Avec les 34 témoins du dépôt, `verifie_portee.py` teste **286**
  graines et en écarte **4** (le témoin 33 du script, d'ordre 20, `existence_doublement_paire`,
  est invariant par les deux miroirs). `DEPOT.md` (sections 2 et 6) et le journal
  `data/portee-assertion.txt` du dépôt disent **284** et **3** : ils ont été produits avant
  l'ajout des témoins 31 à 33. Rien n'est corrigé : l'énoncé cité garde 284, la ligne
  relue en CI dit 286 (`portee-necessite-non-invariantes`, valeurs `graines` et
  `graines_selon_l_enonce`). À Anibal de relancer son journal et d'ajuster le texte.
- **Numérotation des témoins** : `verifie_portee.py` compte depuis 0, `DEPOT.md` depuis 1 —
  le « témoin 34 (ordre 20) » de `DEPOT.md` est le « témoin 33 » de la sortie.
- **Sept entrées nouvelles** dans `data/resultats-etablis.json` :
  `existence-tout-ordre-pair` (CI), `croix-ansee-theoreme-positif`, `table-locale-139-orbites`,
  `centre-du-quotient`, `paires-sans-obstruction-locale` (journal),
  `recollement-8192-ordre-6`, `miroirs-ensembles-ordre-12` (CI) ; plus
  `recollement-ordre-10` (journal local, deux ordres de recollement).
  `check_sorties_ci.mjs` ne relit que la **première** commande d'un script dans le workflow :
  les lignes de `construction.py --ordres/--toutes/--echantillon` et de
  `recollement.py --table/--construit/--geometrie` sont donc prouvées par journal, la CI
  ne vérifiant que leur code de retour.
- **Journaux périmés** (scripts changés) : `regle-miroirs-portee`, `croix-ansee-absente-16`,
  `croix-comptes-exacts`, `paire0-ordres-4-26` relancés, mêmes lignes ; les anciens journaux
  dans `preuves_anterieures`.
- **`temoins-29-sans-solveur`** : 34 témoins, ligne « les 34 témoins passent. ».
- **`pavage-miroirs-ordre-6m`** : la sortie de `pavage_miroirs.py --exhaustif` restreint sa
  conclusion à l'ordre 18 (« pour les deux graines contrôlées — exhaustif sur l’espace des
  motifs, non sur celui des graines ») ; ligne citée mise à jour, l'ancienne preuve dans
  `preuves_anterieures`.
- **`etiquetage-ordre-2-absent`** : `statut_depot` « 4. obtenu par solveur » (contrôle
  historique, redondant) ; l'absence démontrée est portée par `existence-tout-ordre-pair`.
- **CI** : huit commandes de plus dans `check-etiquetages.yml` (`construction.py` ×4,
  `recollement.py` ×4, ~40 s en tout). Hors CI : `--apports` et `--par-colonne` (~95 s
  chacun, journal `table-locale-depot-15.34.log`), l'ordre 10.
- **Contrôle `check_resultats_etablis.mjs`** : il retirait le « balisage » des copies
  `.md` comme des pages HTML ; dans `DEPOT.md`, `m² < n(n−1)` … `>` effaçait tout le texte
  intermédiaire et aucun énoncé de la section 1 ne se relisait. Le balisage n'est
  désormais retiré que des copies HTML.
- **Durées ici** : `exhaustif6` 17 s (26–27 s annoncées), `construction --toutes` 29 s,
  `croix_existence --ordres 16` 296 s, `compte_croix --ordre 10` 79 s. Ordre 10 du
  recollement : 257 s et 251 s, même entier 583 454 127 292 416 par les deux ordres ; mémoire
  de pointe (`ru_maxrss`) environ 0,1 Go, contre « 5 Go » annoncés (le journal d'Anibal
  lance `--profils` en plus) — écart de mesure à signaler, pas de résultat.

## Pages « Carrés magiques d'ordre pair » et « Carré magique d'ordre 6 » (FR, EN) (2026-10-09)

Quatre pages livrées (`pages-carres-magiques.zip`, `pages-ordre-6.zip`), posées aux
emplacements de `OU-LES-POSER.md` et `OU-LES-POSER-ORDRE-6.md` :
`carres-magiques-ordre-pair.html`, `en/even-order-magic-square-construction/`,
`carre-magique-ordre-6.html`, `en/order-6-magic-square/`. Les blocs engendrés sont
repassés au générateur : hreflang dans la zone `@hreflang`, et le menu ne marque plus
« Travaux » comme page courante (la catégorie s'ouvre, comme pour une page de dépôt).

**À NE PAS LAISSER PASSER — 4 096 par figure.** Les deux pages d'ordre 6 (corps et
JSON-LD de la FAQ) affirment que les 8 192 étiquetages se répartissent exactement 4 096
par figure. Le nombre est juste : Anibal l'a calculé, et je l'ai recalculé ici
(`figure()` et `criteres()` de `tools/croix_auto.py` sur le cache d'`enum6.py` : deux
figures, 4 096 et 4 096). Mais **aucun script du dépôt ne l'imprime et il n'est pas
dans `data/resultats-etablis.json`** : aucun contrôle ne le relit. À porter par le
dépôt 15.35 (script, journal, entrée) ; d'ici là, c'est un nombre du site sans preuve
dans le dépôt.

Corrections d'Anibal (9 octobre, message) :
- « Est-ce une méthode nouvelle ? » (FR, EN) : « À notre connaissance » ajouté en tête
  de la réponse — la nouveauté s'argumente par l'absence, comme dans la section « Place
  dans la littérature » du papier (Chia et Kok 2024 ; Ibrahim, Jibril et Umar 2013 ;
  Chen et Grigorescu 2019).
- « vingt-huit scripts » retiré (FR, EN) : c'était le compte de l'archive, pas du
  GitHub lié. Quand l'archive aura son DOI : « L'archive du dépôt contient vingt-huit
  scripts en Python nu, sans dépendance », avec le lien vers le DOI Zenodo.
- Pas de tuile de menu pour ces pages (décision d'Anibal) : les liens depuis Travaux et
  le lexique suffisent.

Sources pointées :
- « elle n'est documentée que pour les ordres doublement pairs » (méthode des motifs,
  pages d'ordre pair et d'ordre 6) : Chen et Grigorescu, *A simple formula and lower
  bound for doubly even normal magic squares*, 2019 — la référence de la section
  « Place dans la littérature » du papier, qui porte la phrase. Elle n'est pas citée
  sur la page.

De moi, à relire :
- **Groupes de traduction** `carres-magiques-ordre-pair` et `carre-magique-ordre-6`
  dans `scripts/langues.js` (fr, en ; x-default anglais) : hreflang, rangée « Autres
  langues », sitemap. Les pages ouvrent la catégorie de Travaux (`parenteDe`,
  `scripts/nav-tiles.js`).
- **SANS SOURCE — lexique** (`lexique.html`, entrée « croix ansée » de la FAQ et son
  JSON-LD) : « L'ordre 6 est un cas particulier : à tout ordre n = 2m ≥ 6 avec m impair,
  il existe exactement 2^(m²−3m+1) figures de croix ansée, toutes réalisables — 2 048 à
  l'ordre 10 —, et aucune quand m est pair. » et des liens vers les deux pages. Anglais :
  la même phrase dans `data/lexiques_traduits.json` (le lexique anglais en est
  engendré), sans lien — le générateur n'en pose pas dans une réponse.
- **SANS SOURCE — Travaux** (`travaux.html`, `en/works/`) : une ligne sous
  l'introduction, « Ce que ces dépôts établissent sur les carrés magiques, exposé sans
  le code : … », avec les liens vers les deux pages.
- **Balisage, sans toucher au texte** : `scope` sur les `<th>` du tableau des figures
  (validation HTML, wcag/h63) ; couleur des liens du corps et des sources (le bleu par
  défaut sur fond noir échouait au contraste) ; `tabindex="0"` sur le bloc de commandes
  de la page d'ordre 6 (région défilante) ; la page d'ordre 6 française portait une
  rangée « Autres langues » écrite à la main en plus de la zone engendrée — retirée.
- **Vérifié depuis les pages** : le carré affiché (formules de classe case par case,
  bijection 1…36, lignes, colonnes, diagonales à 111, non associatif) ; les deux SVG
  sont exactement les deux figures calculées, points gris sur les douze cases
  diagonales ; les figures sont complémentaires case par case ; un trait horizontal par
  ligne et un vertical par colonne ; 18 432 / 8 192 / égalité des trois ensembles
  (`croix_auto.py --ordre 6`) ; nombres de la page d'ordre pair contre
  `data/resultats-etablis.json`.
- **« planche 047 »** : `data/referents.json` dit « l'échiquier de la page 047 ».
- **Dépendance** : les pages citent `construction.py` et les résultats du dépôt 15.34 —
  la PR attend la fusion de #292.
- **Non fait** : traductions es/th/zh/ru/pt/hi (le hreflang ne les déclare pas).

## Dépôt Zenodo « Pointwise protocol for even-order magic squares » — archive 15.37 (2026-10-09)

Publié par Anibal : DOI « toutes versions » 10.5281/zenodo.23269974, version 1.0
10.5281/zenodo.23269975 (9 octobre 2026), version 1.1 10.5281/zenodo.23270595.
L'archive reçue (`depot-zenodo-protocole-ponctuel_4.zip`, MD5 7873501358509ccfea10abf8f8d71d7d)
contient `depot-15.37.zip` (MD5 3c6a809f38c6ca49e3f6a75b2d1b421e), la fiche à remplir
(fr, en) et la description. De moi, à relire :

- **Le 4 096 par figure est maintenant porté** : `tools/fibres.py` (neuf, versé tel
  quel) l'imprime, et l'entrée `fibres-projection-figure` de
  `data/resultats-etablis.json` le relit en CI (`fibres.py --ordres 6,10`, 66 s) avec
  les trois tailles de l'ordre 10. L'avertissement « à ne pas laisser passer » de la
  section des pages d'ordre 6 est levé par ce lot ; il reste écrit plus haut, comme
  trace.
- **Les deux pages d'ordre pair** (fr, en) : « L'archive du dépôt contient vingt-neuf
  scripts en Python nu, sans dépendance », le lien « archive du dépôt » visant le DOI
  « toutes versions » — la phrase dictée par Anibal (avec vingt-huit), le nombre
  corrigé par sa fiche de dépôt (vingt-neuf, vérifié : 29 fichiers `tools/*.py` dans
  l'archive). **À relire** : « sans dépendance » — la description Zenodo dit « sans
  dépendance pour la plus grande part » (dix scripts importent ortools : `compte_croix`,
  `congruences`, `croix_existence`, `ecarts`, `graine_sat`, `ligne_necessaire`, `localise`,
  `parite_suit`, `profils`, `suite_croix`).
- **Pas dans `data/travaux.json`, pas sur Travaux** : `check_zenodo_registre.mjs` (CI)
  refuse un DOI au registre qu'aucune fiche de l'instantané `data/zenodo/` ne porte, et
  zenodo.org est refusé au conteneur. Il faut un instantané neuf, depuis le conteneur
  d'Anibal (comme le précédent) ; l'entrée se fait ensuite.
- **Version 1.1** (10.5281/zenodo.23270595) : son contenu n'est pas dans l'envoi ; on ne
  sait pas ce qui la distingue de la 1.0. L'archive versée ici est celle de la 1.0.
- **Écart 284 → 286 toujours là** : `DEPOT.md` 15.37 et `data/portee-assertion.txt`
  (identique au 15.34) disent encore 284 graines et 3 hors portée ; la CI imprime 286 et 4.
- **`fibres.py --ordres 6`** imprime aussi la conclusion sur l'ordre 10 (« à l'ordre 10
  elle ne l'est pas… ») sans avoir calculé l'ordre 10 : la phrase finale est écrite en
  dur. Relevé, non corrigé (script d'Anibal) ; la CI lance les deux ordres.
- **Sources copiées** dans `docs/sources/2026-10-09/depot-15.37/` : `DEPOT.md`,
  `README.md`, `README.en.md`, `requirements.txt`. Le papier (rev199) reste hors du dépôt.
- **Après publication, côté Anibal** (fiche de dépôt) : DOI de concept dans le papier ;
  élément Wikidata du dépôt.

## Page « Cymatique » → « Chladni » (envoi 61, 2026-10-10)

Spécification d'Anibal (`envoi61-page-chladni.md`) appliquée :
- **Renommage** : `cymatique.html` → `chladni.html`, `en/cymatics/` → `en/chladni/`,
  `es/cimatica/` → `es/chladni/`, `th/cymatics/` → `th/chladni/` (`git mv`, l'historique
  suit). Chaque ancienne adresse porte une page de redirection (canonical, refresh 0,
  `location.replace` qui garde paramètres et ancre, `noindex`), sur le modèle
  d'`impression.html` ; elles sont hors du périmètre de `build-header.js` et hors du
  sitemap. Liens réécrits partout où ils sont engendrés ou écrits (tuiles des ~990
  pages, accueil, hexagrammes, motifs, articles, scripts, contrôles, workflow,
  `data/outils-langues.json`).
- **Titre, description, h1, `pageTitle`** fr et en : à la lettre de l'envoi. La page
  s'appelle « Chladni » aussi dans le JSON-LD et le fil d'Ariane, dans toutes les langues.
- **Section `sectionClassif`** insérée entre « Deux systèmes exacts, deux lois » et
  « Écoute » ; clés fr et en à la lettre, es et th reçoivent le texte anglais (comme
  demandé, en attendant une relecture). « Ce qui n'est pas établi » inchangée.
- **Lien « Le détail, avec la vérification → »** : vers le DOI de concept
  10.5281/zenodo.22965031 (il visait l'article `articles/axes-lignes-nodales.html`, que la
  page ne lie donc plus).

**À NE PAS LAISSER PASSER — la section de classification n'a aucune preuve dans le
dépôt.** Quatre impossibles sur quinze, R(N) = (8a + 3)·τ(M), 38 figures sur 16 383 à
la période 12, la correction 35 → 38, la recherche jusqu'à l'indice 72 : aucun script du
dépôt ne l'imprime, rien dans `data/resultats-etablis.json`, et la dernière version de
10.5281/zenodo.22965031 dans l'instantané `data/zenodo/` (V.3, 2 octobre) ne porte pas
« les quatre scripts » dont parle la section. Contrôle de cohérence seulement, fait ici :
R(12) = (8·2 + 3)·τ(3) = 19 × 2 = 38 ; 16 383 = 2¹⁴ − 1 (sept niveaux lus deux fois) ;
15 = 2⁴ − 1. Les « onze sur quinze » étaient déjà sur la page (encadré, et
`tools/verify_modes_de_famille.mjs` : « 15 familles, 11 avec un mode dans la table »).
Il faut : les quatre scripts, leurs journaux, la version du dépôt qui les porte.

De moi, à relire :
- **SANS SOURCE** — description anglaise (`data/outils-langues.json`) : « The Chladni
  figures of the pattern system: level lines of an exact plate eigenmode, a complete
  classification of the realisable figures, and the link with cymatics. No measurement. »
- **es, th** : titre = l'ancien titre avec « Chladni » pour seul changement (« Chladni —
  escalas y frecuencias », « Chladni — บันไดเสียงและความถี่ ») ; description = la
  traduction de l'ancienne description, gardée (toujours juste), à refaire sur la neuve.
- **Non touché, à décider** : le libellé de la tuile du menu (« Cymatique », « Cymatics »,
  « Cimática »… dans `scripts/nav-tiles-libelles.js`, 8 langues ; c'est aussi le lien de
  l'accueil) — elle mène à la page Chladni sous l'ancien nom. Le nom des contrôles
  (`check_cymatique_outils.mjs`, `verify_cymatique_plate_modes.mjs`), la clé de stockage
  `lldh-cymatique-echelle`, l'image `plate-40-cymatique.avif`, et les mentions de
  provenance dans `assets/`, `docs/`, `data/outils-langues/*.json` (« source :
  cymatique.html ») restent : ce sont des noms internes ou des traces.

## CI — à faire plus tard

- Mettre à jour les actions vers les versions Node 24 ; vérifier les workflows sous Ubuntu 26. (Les journaux signalent `actions/checkout@v4`, `setup-node@v4` et `setup-python@v5` sur Node.js 20, obsolète, et le passage de `ubuntu-latest` à Ubuntu 26. Sans effet pour l'instant.)
- Choisir entre *Mesure* et *Le Jeu* pour le chapitre VIII. (Le lecteur du livre, `data/livre/chapitres.json`, et la page 093 du PDF disent « Chapitre VIII — Mesure » ; le dépôt Zenodo des 360 plaques (10.5281/zenodo.23189275) s'intitule « Chapitre VIII — Le Jeu » et la dernière page du livre annonce « le jeu ». Tant que ce n'est pas tranché, aucune page du site ne doit nommer ce chapitre là où les deux noms se contredisent.)

## Audit de lecture — lot 1 (2026-11-06)

- **En attente du choix entre *Mesure* et *Le Jeu*** (chapitre VIII) : deux pages disent encore ce que le lot 1 évite ailleurs, et n'ont pas été modifiées.
  - `travaux/chapitre-viii-le-jeu/` recopie la fiche Zenodo 23189275 : « La Livrée d'Hermès compte sept chapitres en 111 pages ; sa dernière page annonce le huitième, le jeu » et le titre « Chapitre VIII — Le Jeu » (aussi dans la liste de `travaux.html`, le tableau des versions et `/research/`, qui recopient le titre du dépôt). Une fiche Zenodo ne se modifie pas d'ici.
  - `en/about/index.html:234` : « its eighth chapter offers a series of 360 layers ».
- **Traductions du lot 2** — textes nouveaux écrits en français seulement, qui s'affichent en français dans les pages traduites : galerie des motifs unifiés (liste « ce qui est compté » et encadré du critère exact, `galerie-patterns-unifies.html`, id `comptes-unifies` et `critere-exact`) ; Contact (« Collaborations scientifiques », « Commandes textiles », « Brevets, dessins et modèles ») pour `en/contact/`, `es/contacto/`, `th/contact/`.
- **À relire** — libellés du tableau « Versions de référence » en chinois, russe, portugais et hindi (`scripts/build-travaux.js`, `VERSIONS_REF`) ; phrases « Ce qu'on observe » de `chladni.html` en anglais, espagnol et thaï (`obsHeading`, `obs1` à `obs3`) ; ligne « 256 » de `chiffres-et-sources.html` en anglais, espagnol et thaï.
- **Définition de « les coins font écho au centre »** : tirée de `tools/filtre_unified.py` (Théorème 2 de la note du demi-décalage) : une construction est retenue si la grille décalée de 6 cases en ligne et en colonne (tore 12 × 12) est égale, case par case, à la grille aux deux teintes échangées. La formulation « font écho au centre » reste dans les FAQ et le JSON-LD de la galerie (`galerie-patterns-unifies.html`, `unified-patterns.html`), comme intuition ; `unified-patterns.html` n'a pas reçu l'encadré.
- **CSP des pages de l'encodeur** : `en/encoder/`, `es/codificador/`, `th/encoder/` (comme `encodeur.html`, `soutenir.html`, `soutien-succes.html`) portent la politique imposée par `tools/check_csp.mjs`, qui n'autorise ni `static.cloudflareinsights.com` ni `cloudflareinsights.com`. Le job « site » de « Fonds des cases » signale 33 lignes (3 pages × 11 essais) parce que Cloudflare y injecte sa balise d'analyse. Aucune page du site n'autorise ces hôtes ; les pages qui chargent la balise n'ont pas de CSP. Rien n'a été changé : l'ajouter exige de modifier `check_csp.mjs` et `scripts/build-outils-langues.js`, et d'ouvrir une page de chiffrement à un script tiers.
- **Langues, premier bloc (prompt 185, 14 nov. 2026)** — « Voir sa musique » en 7 langues (en, es, th, zh, ru, pt, hi), les pages « Outils » et « Soutenir » en anglais, espagnol et thaï, la carte « Voir sa musique » des huit pages « Outils », la barre « Trois portes » et la tuile de navigation, **traduits par IA**. Les tableaux clé / français / traduction sont dans `docs/relecture-langues/` : `th.md`, `zh.md`, `ru.md`, `pt.md`, `hi.md` pour des lecteurs natifs, `en-es.md` pour Anibal. On corrige dans `data/musique-chladni/traductions/<langue>.json` (et `statique.json`, `data/outils-langues/outils-support.json`, `assets/trois-portes.js`, `scripts/nav-tiles-libelles.js`), puis `node scripts/build-musique-textes.mjs`, `node scripts/build-outils-langues.js`, `node scripts/build-outils-support-langues.js` et `node scripts/build-header.js` ; après un texte chinois, `python3 tools/police_zh.py`.

## Prompt 203 — titres de page allongés (19 nov. 2026)

- **Titres à relire (traductions faites par IA)** : les titres allongés des pages es, de, it, pt et ru ci-dessous (balise `<title>` ; `og:title` et JSON-LD reprennent le même texte quand la page le recopie). Les titres en français et en anglais sont de la main de l'auteur du site ou une reprise de la description de la page. Règle : 45 à 60 caractères, nom du site à la fin. Avant / après : `docs/titres-courts-proposes.md`.

  - **espagnol**
    - `es/360-capas/index.html` : « 360 capas: SVG listo para imprimir — La Livrée d'Hermès » (avant : « La Livrée d'Hermès — 360 capas »)
    - `es/apoyar/index.html` : « Apoyar a precio libre, sitio gratuito — La Livrée d'Hermès » (avant : « Apoyar — La Livrée d'Hermès »)
    - `es/chladni/index.html` : « Chladni: figuras, escalas, frecuencias — La Livrée d'Hermès » (avant : « Chladni — escalas y frecuencias »)
    - `es/cifras-y-fuentes/index.html` : « Cifras y fuentes de cada número — La Livrée d'Hermès » (avant : « Cifras y fuentes — La Livrée d'Hermès »)
    - `es/fondos-de-pantalla/index.html` : « Fondos textiles reactivos al sonido — La Livrée d'Hermès » (avant : « La Livrée d'Hermès — Fondos de pantalla »)
    - `es/galeria-bicolor/index.html` : « 142 motivos bicolores, SVG, bordado — La Livrée d'Hermès » (avant : « Galería bicolor — La Livrée d'Hermès »)
    - `es/herramientas/index.html` : « Herramientas: componer e imprimir — La Livrée d'Hermès » (avant : « Herramientas — La Livrée d'Hermès »)
    - `es/motivos-bicolores/index.html` : « Componer una celda bicolor de 12×12 — La Livrée d'Hermès » (avant : « Motivos bicolores — La Livrée d'Hermès »)
    - `es/ver-tu-musica/index.html` : « Ver tu música: figura de Chladni — La Livrée d'Hermès » (avant : « Ver tu música — La Livrée d'Hermès »)
  - **allemand**
    - `de/lexicon/index.html` : « Lexikon: die zentralen Begriffe — La Livrée d'Hermès » (avant : « Lexikon — La Livrée d'Hermès verstehen »)
    - `de/support/index.html` : « Unterstützen zum Wunschpreis — La Livrée d'Hermès » (avant : « Unterstützen — La Livrée d'Hermès »)
    - `de/tools/index.html` : « Werkzeuge: komponieren, drucken — La Livrée d'Hermès » (avant : « Werkzeuge — La Livrée d'Hermès »)
    - `de/works/index.html` : « Forschungsarbeiten: Zenodo und Code — Anibal Amiot » (avant : « Forschungsarbeiten — Anibal Amiot »)
  - **italien**
    - `it/lexicon/index.html` : « Lessico: le nozioni chiave spiegate — La Livrée d'Hermès » (avant : « Lessico — Capire La Livrée d'Hermès »)
    - `it/support/index.html` : « Sostieni a un prezzo a tua scelta — La Livrée d'Hermès » (avant : « Sostieni — La Livrée d'Hermès »)
    - `it/tools/index.html` : « Strumenti: comporre, stampare, cifrare — La Livrée d'Hermès » (avant : « Strumenti — La Livrée d'Hermès »)
    - `it/works/index.html` : « Lavori di ricerca: depositi e codice — Anibal Amiot » (avant : « Lavori di ricerca — Anibal Amiot »)
  - **portugais**
    - `pt/book/index.html` : « Ler o livro online e baixar o PDF — La Livrée d'Hermès » (avant : « La Livrée d'Hermès — ler o livro online »)
    - `pt/lexicon/index.html` : « Léxico: as noções-chave explicadas — La Livrée d'Hermès » (avant : « Léxico — Compreender La Livrée d'Hermès »)
    - `pt/see-your-music/index.html` : « Ver a sua música: figura de Chladni — La Livrée d'Hermès » (avant : « Ver a sua música — La Livrée d'Hermès »)
    - `pt/support/index.html` : « Apoiar a preço livre, site gratuito — La Livrée d'Hermès » (avant : « Apoiar — La Livrée d'Hermès »)
    - `pt/tools/index.html` : « Ferramentas: compor e imprimir — La Livrée d'Hermès » (avant : « Ferramentas — La Livrée d'Hermès »)
  - **russe**
    - `ru/animations/index.html` : « Анимации коллекций фонов, MP4 — La Livrée d'Hermès » (avant : « Анимации коллекций — La Livrée d'Hermès »)
    - `ru/lexicon/index.html` : « Глоссарий: ключевые понятия — La Livrée d'Hermès » (avant : « Глоссарий — La Livrée d'Hermès »)
    - `ru/support/index.html` : « Поддержать по свободной цене — La Livrée d'Hermès » (avant : « Поддержать — La Livrée d'Hermès »)
    - `ru/tools/index.html` : « Инструменты: составлять, печатать — La Livrée d'Hermès » (avant : « Инструменты — La Livrée d'Hermès »)
    - `ru/works/index.html` : « Научные публикации: Zenodo и код — Anibal Amiot » (avant : « Научные публикации — Anibal Amiot »)
- Titres de motifs : les 512 titres sont composés par `scripts/generate-motif-pages.js` à partir du nom de l'hexagramme (déjà traduit) ; aucun texte nouveau à relire, mais « pattern » (en) et « motif » (fr) y sont accolés au libellé de famille.

## Prompt 205 — pages d'hexagrammes : le numéro King Wen d'abord (19 nov. 2026)

- **Libellés nouveaux à relire** (`scripts/hexagram-titres.js`) : le « numéro du site » écrit après le numéro King Wen dans le titre, le `<h1>`, `og:title`, la description et les liens « Voir aussi » des 64 pages de chaque langue. Thaï et japonais d'abord.
  - **thaï** : « ฉักลักษณ์ที่ 12 — Pi, … (เลขของเว็บไซต์ 56) » — `เลขของเว็บไซต์` (« numéro du site ») est tiré de la colonne « เลข (เว็บไซต์) » de la table des 64 ; à confirmer par un lecteur thaï.
  - **japonais** : « 卦 12 — Pi、否（サイトの番号 56） » — `サイトの番号` (« numéro du site ») est tiré de la colonne « 番号（サイト） » de la table ; à confirmer par un lecteur japonais.
  - **allemand** : « Hexagramm 12 — Pi, Die Stockung (Nr. 56 der Website) » — `Nr. … der Website`, de la colonne « Nr. (Website) ».
  - **italien** : « Esagramma 12 — Pi, La Stagnazione (n. 56 del sito) » — `n. … del sito`, de la colonne « N. (sito) ».
  - espagnol (`n.º … del sitio`), anglais (`no. … on this site`) et français (`n° … du site`) : formes de l'énoncé du prompt.
- Les langues zh, ru, pt et hi n'ont pas de pages d'hexagrammes : rien à relire pour elles.

## Prompt 182 — DOI du corpus de 256 grilles (Zenodo)

À relire (anglais et espagnol de la main de CC, thaï traduit depuis le français ; pages à 4 langues seulement : fr, en, es, th — les sept autres éditions n'ont pas ces pages) :
- la ligne « Corpus citable : DOI … » (galerie des Patterns Unifiés — `en/three-colour-gallery/`, `es/galeria-tricolor/`, `th/three-colour-gallery/` —, et Unified Patterns) ;
- le nom et la description du JSON-LD Dataset (galerie et chiffres et sources) ;
- la phrase « Déposé sur Zenodo… » ajoutée à la ligne « 256 / 128 / 64 » de chiffres et sources.
Mot à confirmer en thaï : « คลังตาราง » pour « corpus » (la page de chiffres emploie « คลังอ้างอิง »).

## Prompt 211 — « Pavane — Voir sa musique », interface (bloc 1)

`assets/pavane-textes.js` : 39 libellés × 11 langues. Français, anglais, espagnol : de la main de CC. **À relire** : thaï et japonais d'abord, puis chinois, russe, portugais, hindi, allemand, italien (traduits depuis le français).
Mots à confirmer : « Défilé » (th ขบวน, ja パレード), « Entre-deux » (th ระหว่างกลาง, ja 中間), « Spectre » ; la phrase des sources sonores (« au prochain bloc ») est provisoire, elle est remplacée au bloc 2 ; « Hexagramme {kw} · n° {n} du site » (King Wen d'abord).

## Prompt 211 — Pavane, bloc 2 (sources du son, enregistrement)

`assets/pavane-textes.js` : 24 libellés de plus × 11 langues (la clé « sources » devient le titre du groupe « Source du son » ; le texte provisoire « au prochain bloc » est retiré). Fr, en, es de CC ; les huit autres à relire, thaï et japonais d'abord.
Mots à confirmer : « Morceau fourni », « Note pure », « Enregistrer 15 s de vidéo » ; la mention « Morceaux originaux composés avec l'aide de l'IA » (même sens que celle de « La semaine »).

## Prompt 211 — Pavane, bloc 3 (les pages)

À relire : le titre de l'interface dans chaque langue (clé `titreApp` de `assets/pavane-textes.js`, repris de la clé `h1` de « Voir sa musique » de chaque langue) ; le lien discret « Essayer la nouvelle interface » (fonds-ecran.html et ses traductions, chladni.html et ses traductions : fr, en, es de CC ; th à relire).
Règle du nom (Anibal) : « Voir sa musique » partout ; « Pavane » seulement en sous-titre rendu par l'interface, jamais dans un titre de page, une méta, un JSON-LD, le sitemap ni aucun HTML statique (contrôlé par tools/check_pavane_pages.mjs). La recherche d'antériorité sur « Pavane » n'est pas faite.

## Prompt 220 §5 — plus de « Pavane »

Décision d'Anibal : l'application s'appelle « Voir sa musique », rien d'autre. Le sous-titre « Pavane » est retiré de l'interface (titre, lanceur compact, signature de la vidéo) ; `SOUS_TITRE` n'existe plus dans `assets/pavane-nom.js`. Les fichiers `assets/pavane-*.js` gardent leur nom (renommage reporté), les clés d'adresse ne changent pas. Contrôle : `tools/check_pavane_pages.mjs` (aucun HTML, sitemap ni index machine ne dit Pavane ; texte rendu et libellés d'accessibilité propres aux trois langues testées). À relire : rien de nouveau à traduire.

## Prompt 220 §3 — trois fonds nommés dans « Voir sa musique »

À relire (10 langues) : les clés `fondNoms.P` / `fondNoms.B2Dx` / `fondNoms.B11211Dx` (Aplat, Triangles, Bandes ; mêmes mots que la nouvelle interface, `assets/pavane-textes.js`), `fondAide` (« chacun est dessiné avec le fond choisi, ou avec ses deux couleurs échangées ») et `bandeManque` (« le fond « {id} » manque… »), dans `data/musique-chladni/traductions/<langue>.json`. Le fond par défaut est Aplat ; B2, B3, B4, B121, B11211D et B12m restent dans le moteur et les tests mais ne sont plus proposés ; l'interface actuelle lit la même liste que la nouvelle (`data/fonds/demi-periode.json`). Décision : le « fond » dans l'interface actuelle se dessine en mode échange (l'état 0 est le même fond aux couleurs échangées), comme dans la nouvelle ; les états 90° des anciennes bandes ne servent plus qu'aux tests du moteur.

## Prompt 220 §1 — le micro par défaut

À relire (10 langues, `data/musique-chladni/traductions/<langue>.json`) : `microRepliRefuse`, `microRepliAbsent`, `microRepliAutre` (le message quand le micro, source de départ, est refusé ou absent : « voici un morceau d'exemple à la place ») ; `etatDepart` et `comment5` (réécrits : Écouter demande le micro, jamais avant ; sans micro, un morceau d'exemple). Nouvelle interface (`assets/pavane-textes.js`, 11 langues) : la clé `microRepli`. Décisions : (1) le repli sur le morceau n'a lieu que si le micro est encore la source de DÉPART ; un micro choisi à la main puis refusé garde l'ancien message (pas de surprise) ; (2) un lien `?piste=j4` sans `source` donne le morceau (il garde le dessus sur le micro), et l'adresse écrit `source=` dès qu'elle écrit une piste ; (3) `CONFIG.entrees.sourceParDefaut` ('mic' ou 'morceau') règle le départ de l'interface actuelle.

## Prompt 220 §4 — l'ordre de la page « Voir sa musique »

Nouvel ordre (11 pages, engendrées) : titre, portes, nouvelle interface, introduction, démarrage ; Attention puis « Rien ne quitte votre navigateur » (et la mention de l'IA, juste dessous) ; message, fenêtres, boutons et options, puis les panneaux (Réglages, La scène, Enregistrer, Pour comprendre, Lecture en clés, Raccourcis, Informations sur l'appareil) ; La semaine ; Comment ça marche ; Voir aussi. À relire (10 langues) : `comment4`, réduit à sa seconde phrase (« Les images et les vidéos enregistrées sont faites dans votre navigateur… ») ; l'ancienne première phrase ne se dit plus qu'une fois, sous « Attention » (`discretion`). Décision : la mention « Musique composée avec l'IA par MC Claude. » suit la phrase de discrétion (elle accompagne le son). Contrôle statique : `tools/check_musique_statique.mjs` vérifie l'ordre dans les 11 pages et que `comment4` ne répète pas la discrétion. Caractère chinois « 才 » évité (absent de la police hébergée) : `zh.json` reformulé.

## Prompt 219 — page « Les gammes »

À relire : `data/gammes.json`, textes français et anglais (intro, légendes, « Comment lire une affiche », « Bientôt », licence) ; les trois traductions (en, es, th) du lien « Les gammes : les 64 motifs de base, lus de six manières » sur les galeries bicolore et tricolore (`data/outils-langues/galerie-bicolore.json` et `galerie-patterns-unifies.json`, « SANS SOURCE »). Décisions : (1) images PROVISOIREMENT dans `assets/gammes/` (la session ne peut pas écrire dans `motifs-pins`) : passer à `motifs-pins` = déposer `gammes/` et changer `images.base` ; (2) le nom de l'application est « Voir sa musique » (plus de « Pavane », prompt 220), et les deux fonds retenus sont nommés comme dans l'application : Ellipses = « Bandes », Chevrons = « Triangles » (aucun code visible) ; (3) pas de tuile de navigation (elle changerait 1 250 pages) : la page est au sitemap et liée depuis les deux galeries ; (4) les titres font plus de 40 caractères (plancher de `check_titres`).

## Prompt 223 — avertissement photosensible et mouvement réduit

À relire (toutes les langues autres que le français, faites par IA ; **thaï et chinois en priorité**, comme demandé) : dans `assets/pavane-textes.js`, les clés `avert` (le texte médical, à faire valider par un natif ; le français est celui d'Anibal mot pour mot), `avertOk`, `avertLien`, `reduitCase`, `reduitSysteme` en th, zh, ru, pt, hi, de, it, ja ; en et es de la main de CC. Mesure : au pire cas simulé le Défilé change au plus 3 fois dans une fenêtre d'une seconde (minuteur au rythme le plus rapide, 0,5 s : 2 par seconde ; pulsation : intervalle d'attaque de 0,45 s : 2,2 par seconde), donc la limite WCAG 2.3.1 est tenue sans mouvement réduit ; en mouvement réduit : 1 changement au plus par 3 s. Décision gardée : la période minimale en mouvement réduit reste de 3 s (plus stricte que les 3 images par seconde de WCAG).

## Prompt 224 — politique de confidentialité de « Voir sa musique »

Pages : `confidentialite-voir-sa-musique.html` et `en/privacy-see-your-music/` (source : `data/confidentialite.json`, `scripts/build-confidentialite.js`). Le français est le texte d'Anibal, mot pour mot, avec UN ajout signalé : dans « Réseau », la phrase sur le bloc « La semaine » (vidéos YouTube et TikTok, chargées seulement après un clic) — le code les charge, la politique ne pouvait pas dire « aucune donnée partagée avec des tiers » sans le mentionner ; à retirer si l'application de Google Play n'embarque pas ce bloc. L'anglais est une traduction de CC, à relire. À mettre à jour si une mesure d'audience (includes/analytics.json) ou Play Billing est ajouté : `tools/check_confidentialite.mjs` échoue alors.

## Prompt 225 — « Bandes » et ses sous-choix

À relire (10 langues, `data/musique-chladni/traductions/<langue>.json` clés `fondGroupes.*`, `fondVariantes.*`, et `assets/pavane-textes.js` clés `fond_aplat`, `fond_triangles`, `fond_bandes`, `fondV_B3x`, `fondV_B121x`, `fondV_B11211Dx` ; **thaï et chinois en priorité**) : « Trois bandes » (trois bandes égales), « Bande centrale » (bande du milieu double), « Bandes obliques » (cinq bandes à 45°) — noms choisis à l'image (planche relue), jamais de code. Ils ne s'affichent que si plusieurs fonds de bandes sont PROPOSÉS : aujourd'hui seul B11211Dx l'est, donc l'interface montre « Aplat · Triangles · Bandes » sans sous-choix.

## Prompt 226 — photosensibilité des trois modes, pause avant acquittement

Aucun texte nouveau (le bouton « Reprendre » inactif et l'état « En pause » existent déjà dans les 11 langues). Mesure : `tools/check_pavane_photosensible.mjs` (sortie en tableau). Décision d'Anibal attendue : le Spectre sans mouvement réduit dépasse 3 changements d'image par seconde (voir le rapport du prompt 226 : cause et correction proposée) ; rien n'a été modifié dans le moteur.

## Prompt 226 (suite) — plancher de 0,5 s et marge du Spectre

Décision d'Anibal : au moins 0,5 s entre deux changements de motif dans les quatre cas (Défilé minuteur et pulsation, Spectre, Entre-deux), soit 2 par seconde au plus ; le Spectre garde en plus son motif courant tant qu'un autre n'est pas meilleur de 0,05 (cosinus centré). Constantes `TENUE_MIN_S` et `MARGE_SPECTRE` dans `assets/pavane-moteur.js`. Mesure : 2 changements par seconde au plus dans les quatre cas ; flashs WCAG ≤ 3 (comptage prudent : 3 pour la pulsation et l'Entre-deux au pire cas, bruit blanc, palette crème/encre, fondu de 0,8 s compris — à la limite).

## Prompt 242 — vocabulaire : 4 bases (et non « natures »)

« 4 natures » devient « 4 bases » dans `360-calques.html` (fr, en, es, th : `× 4 bases ×`, thaï « ฐาน ») et dans la définition du lexique (`lexique.html` et `data/lexiques_traduits.json`, 10 langues). À relire par un natif : thaï (ฐาน), chinois (基底), russe (базы), hindi (आधार), japonais (基底), allemand (Basen), italien (basi). « Nature » reste dans les citations du livre.

## Prompt 242 — les 8 familles unifiées marquées

Marque « (une seule base yang) » à côté du nom de la famille dans la galerie tricolore (fr, en, es, th : `data/outils-langues/galerie-patterns-unifies.json`, thaï « ฐานหยางเพียงฐานเดียว » à relire) et dans le sélecteur de famille de l'outil bicolore des fonds d'écran (français, comme ses autres libellés). La règle est écrite une fois (`assets/familles-unifiees.js`) et comparée aux données par `tools/check_familles_unifiees.mjs`. Les sélecteurs du tirage et des 360 calques (dés 1 à 6, images de la page de création) ne nomment pas de famille : rien à marquer. À décider avec Anibal : le point 3 du prompt 242 (voir le rapport).

## Prompts 242 (point 3) et 251 — le complément dans le tirage

Le tirage affiche le complément (n → 63 − n) : « Complément (les six traits changés) : King Wen n° … — nom ». Il ne dit PAS « deux teintes échangées » : ce tirage mélange (yang, yin), et la phrase n'est exacte que pour les couples (fixe, mut) et croisés (prompt 251). À relire : clé `complementLabel` (en, et es, th, de, it, ja dans `data/outils-langues/tirage.json` ; thaï et japonais en priorité). Les pavages de `creation-motifs-yi-king.html` (antipode) n'ont rien reçu ; la phrase « deux teintes échangées » et « = décalé d'une demi-période » n'est écrite nulle part tant que la galerie unifiée n'affiche pas le complément (prompt 250, point 4).

## Prompt 250 (4) — fiche de chaque motif dans la galerie tricolore

La galerie affiche, pour le motif choisi : l'hexagramme (les deux numéros), le complément (« le même motif, deux teintes échangées, c'est-à-dire décalé d'une demi-période » : exact pour ces patterns, couples (fixe, mut) des 8 familles unifiées), le code à 9 bits et la forme (/128), et propose la lecture inverse (code → motif). Textes en fr, en, es, th (`data/outils-langues/galerie-patterns-unifies.json`, « SANS SOURCE » ; thaï à relire). Les noms d'hexagrammes restent en français dans les pages traduites (comme le reste des données de la galerie).

## Prompt 250 (4) — fiche du motif dans « Voir sa musique »

La ligne d'état du motif affiché ajoute « complément : hexagramme … (n° …) · code … » (clé `fiche` de `assets/pavane-textes.js`, 11 langues ; thaï et chinois en priorité). Le moteur de reconnaissance n'est pas touché ; le complément est le partenaire du demi-décalage du corpus, le code (9 bits) se lit sur les champs du corpus, et un test le compare aux fiches calculées.

## Prompt 250 (points 3 et 5) — fiches de formes et convention des six traits

- `scripts/generate-fiches-formes.js` : textes FR et EN des 258 pages de fiche (forms/, fr/formes/) écrits ici même, à relire (gabarit unique, `T.fr` / `T.en`). Le bloc « attribution déclarée » est vide et masqué : `data/attributions-declarees.json`, à remplir par Anibal (clé = numéro de forme, valeur = `{ "fr": …, "en": … }`).
- `data/outils-langues/chiffres-et-sources.json` : la ligne de la convention des six traits en en/es/th (SANS SOURCE) ; th à faire relire en priorité.
- `docs/convention-six-traits.md` : le pendant de « la note », dont le texte n'est pas dans ce dépôt.

## Prompt 259 — fonds-ecran.html, entrée du Défilé

À faire relire (en, es, th ; les autres langues n'ont pas cette page) : dans `data/outils-langues/fonds-ecran.json`, le titre, la description, le `<h1>` « Défilé et fonds d'écran », la phrase d'introduction du Défilé et la phrase de sécurité photosensible (« Animation lente… ») ; dans `scripts/nav-tiles-libelles.js`, la tuile `defile` en 9 langues (es, th, zh, ru, pt, hi, de, it, ja : le mot « Défilé » est celui de `assets/pavane-textes.js`). Thaï et chinois en priorité.

## Prompts 243 et 257 — le jeu unifié (96 plaques) dans 360-calques.html

À faire relire : les clés `ju…` du dictionnaire `UI` de `360-calques.html` (fr de référence ; en, es, th faites par l'IA, th en priorité) — protocole du dé, de la pièce et des six lancers, libellés « fixe / mut », phrases du complément (« même motif, deux teintes échangées », « décalé d'une demi-période »), liens Zenodo. Noms des hexagrammes : ceux du site (`data/jeu-unifie-noms.json`, écrit par `tools/jeu_unifie_noms.mjs`). Les autres langues (zh, ru, pt, hi, de, it, ja) n'ont pas cette page.
Le protocole A4 (`assets/jeu-unifie/Protocole-jeu-unifie-A4.pdf`) est celui du zip 258, tel quel (français seulement).

## Option « Formes étendues » de Voir sa musique (articles parallèle, 27 novembre 2026)

À faire relire : dans `assets/pavane-textes.js`, les clés `etendu`, `motifEtendu` et `ficheEtendue` dans les 11 langues (faites par l'IA ; th et zh en priorité). L'option est décochée par défaut (`?etendu=1` l'active).
## Prompt 260 — descriptions de l'accueil et des pages de redirection

À faire relire : la `<meta name="description">` des 11 accueils (index.html et {en,es,th,zh,ru,pt,hi,de,it,ja}/index.html) — le français et l'anglais sont de référence, les neuf autres sont faites par l'IA (th et zh en priorité) ; les descriptions des pages de redirection (cymatique.html, en/cymatics, es/cimatica, th/cymatics, galerie-768/884, impression, pages, pro, pro-contenu), en français sauf les trois pages de langue.

## Prompt 273 — Voir sa musique, nouvelle interface : rendus Signes et Lignes nodales, « Plus d'options »

`assets/pavane-rendu.js` : 22 libellés (le titre « Rendu », les rendus Signes / Lignes nodales / Cases, « Plus d'options » / « Moins d'options », les sept réglages de l'analyse du son et leurs aides, la remise à zéro) en français et en anglais, de la main de CC. **Les neuf autres langues retombent sur le français** : à traduire puis à relire (thaï et japonais d'abord). Dans `assets/pavane-textes.js`, les libellés du mode « Spectre » deviennent « Image » (clés `spectre` et `spectreP`, français et anglais seulement ; les neuf autres langues gardent « Spectre » : à aligner).

## Prompt 277 — Voir sa musique, nouvelle interface : départ sur le micro et musique d'essai

`assets/pavane-rendu.js` : 5 libellés de plus en français et en anglais, de la main de CC (`srcEssai`, `essaiProposer`, `microRefuse`, `microAbsent`, `microIndispo`) : « Musique d'essai », « Essayer avec la musique d'essai », et les trois messages d'une ligne qui disent pourquoi le micro ne marche pas. **Les neuf autres langues retombent sur le français** : à traduire puis à relire (thaï et japonais d'abord). Le message `microRepli` (« un morceau d'exemple joue à la place ») n'est plus affiché : le repli automatique est retiré.

## 14 décembre 2026 : champ de recherche de l'accueil, couverture, chiffres-et-sources

Textes nouveaux, traduction automatique, **à relire par un lecteur natif** :

- **Thaï, « ฉักลักษณ์ »** : le terme du glossaire pour « hexagramme » (`docs/terminologie-fr-en-es-th.md`) est employé dans le libellé du champ de recherche de `th/index.html` (« ค้นหาในเว็บไซต์ (ตำราหลัก ฉักลักษณ์ ลวดลาย อภิธานศัพท์ บทความ) »). À relire par un lecteur natif, y compris le reste de la phrase.
- **Accueils en, es, th** : lien « Travaux » et champ de recherche (libellé, texte d'invite, bouton).
- **Phrase de couverture** (`scripts/build-couverture.js`) : « déposé publiquement » dans es, th, zh, ru, pt, hi, de, it, ja (le dépôt Zenodo ne se dit pas « publié » ; « publié en revue » est réservé à un article accepté et paru).
- **`chiffres-et-sources`** (es, th) : « huit PDF déposés (111 pages) ».
- **Rapport de septembre** (`data/travaux.json`, zh, ru, pt, hi) : phrase datée « en septembre 2026 … à cette date ».

Tâche suivante (décision du 14 décembre 2026) : le champ de recherche de l'accueil n'est pas encore posé sur les accueils zh, ru, pt, hi, de, it et ja.

## 16 décembre 2026 : accueils des dix langues, pages Outils en quatre catégories

Textes nouveaux, traduction automatique, **à relire par un lecteur natif** (thaï et japonais d'abord) :

- **Accueils en, es, th, zh, ru, pt, hi, de, it, ja** (`scripts/build-accueil-applications.js`, table `TEXTES`) : le bouton « Lancer les applications » et la phrase « Toutes les applications : la page … ».
- **Pages Outils traduites** (`scripts/build-outils-categories.js`) : les quatre noms de catégories (Son et animations ; Création ; Galeries et téléchargements ; Encodage) dans chaque langue.
- Les cartes reprennent les libellés des tuiles de navigation (par exemple « Parade » pour le Défilé), déjà traduits ; les cibles non traduites pointent vers la page française, avec `hreflang="fr"`.

## 18 décembre 2026 : portugais (pt-PT), hexagrammes et tirage

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- **Les 64 hexagrammes en portugais** (`data/hexagrammes_traduits.json`, clé `pt` : noms, titres et textes des jugements et des images, 12 commentaires de traits, 8 trigrammes) et les pages `pt/hexagramas/` (`scripts/generate-hexagram-pages-traduites.js`, bloc `pt`).
- **Variantes de termes** pour les mots-clés et les données structurées (`data/synonymes.json`, clé `pt`).
- **Tirage du Yi King en portugais** (`data/outils-langues/tirage.json` clé `pt` ; `data/outils-langues.json` entrée `pt` du tirage ; `data/tirage-lire-textes.json` clé `pt`) : l'interface (101 libellés), le bloc éditorial et la section « Como ler uma tiragem ».
- Le glossaire retenu : I Ching, hexagrama, trigrama, quadrado mágico, camada (calque), padrão (motif), Julgamento, Imagem, Os seis traços.

## 18 décembre 2026 : chinois simplifié (zh-Hans), hexagrammes et tirage

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- **Les 64 hexagrammes en chinois** (`data/hexagrammes_traduits.json`, clé `zh` : noms en hanzi simplifiés d'après les noms traditionnels, titres, jugements et images, 12 commentaires de traits, 8 trigrammes) et les pages `zh/hexagrams/` (`scripts/generate-hexagram-pages-traduites.js`, bloc `zh`).
- **Variantes de termes** pour les mots-clés et les données structurées (`data/synonymes.json`, clé `zh`).
- **Tirage du Yi King en chinois** (`data/outils-langues/tirage.json` clé `zh` ; `data/outils-langues.json` entrée `zh` du tirage ; `data/tirage-lire-textes.json` clé `zh`) : l'interface (101 libellés), le bloc éditorial et la section « 如何阅读一次易经起卦 ».
- Glossaire respecté : 幻方 (carré magique), 数形学 (arithmogéométrie), 半周期平移 (demi-décalage).

## 18 décembre 2026 : russe, hexagrammes et tirage

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- **Les 64 hexagrammes en russe** (`data/hexagrammes_traduits.json`, clé `ru` : noms traduits du français, titres, jugements et images, 12 commentaires de traits, 8 trigrammes) et les pages `ru/hexagrams/` (`scripts/generate-hexagram-pages-traduites.js`, bloc `ru`).
- **Variantes de termes** pour les mots-clés et les données structurées (`data/synonymes.json`, clé `ru`).
- **Tirage du Yi King en russe** (`data/outils-langues/tirage.json` clé `ru` ; `data/outils-langues.json` entrée `ru` du tirage ; `data/tirage-lire-textes.json` clé `ru`) : l'interface (101 libellés), le bloc éditorial et la section « Как читать расклад И цзин ».
- Glossaire respecté : магический квадрат, И цзин, слой, узор, арифмогеометрия, полусдвиг.

## 18 décembre 2026 : hindi, hexagrammes et tirage

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- **Les 64 hexagrammes en hindi** (`data/hexagrammes_traduits.json`, clé `hi` : noms traduits du français, titres, jugements et images, 12 commentaires de traits, 8 trigrammes) et les pages `hi/hexagrams/` (`scripts/generate-hexagram-pages-traduites.js`, bloc `hi`).
- **Variantes de termes** pour les mots-clés et les données structurées (`data/synonymes.json`, clé `hi`).
- **Tirage du Yi King en hindi** (`data/outils-langues/tirage.json` clé `hi` ; `data/outils-langues.json` entrée `hi` du tirage ; `data/tirage-lire-textes.json` clé `hi`) : l'interface (101 libellés), le bloc éditorial et la section « ई चिंग की निकासी कैसे पढ़ें ».
- Glossaire respecté : हेक्साग्राम, त्रिग्राम, जादुई वर्ग, ई चिंग, परत, पैटर्न, अंख क्रॉस, अर्ध-विस्थापन, अंकज्यामिति.

## 18 décembre 2026 : portugais (pt-PT), les 13 outils (lot 2a)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en portugais : Cimática (`pt/chladni/`), 360 camadas (`pt/360-camadas/`), Padrões bicolores, Galeria tricolor, Galeria bicolor, Papéis de parede (le Desfile), Descarregamentos, Codificador, Contacto, Perfil documental, Números e fontes, Unified Patterns (`pt/padroes-unificados/`), Criar um padrão (`pt/criar-um-padrao/`).
- Sources : `data/outils-langues/*.json` (clé `pt` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `pt`), `data/outils-langues.json` (entrées `pt`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.pt` de `chladni.html` et `360-calques.html`.
- Le courriel de l'auteur figure, comme dans les pages fr, en, es et th, dans la page du Codificador (onglet « Sobre » et licence commerciale) : à retirer de toutes les langues à la fois si Anibal le décide.

## 18 décembre 2026 : chinois simplifié (zh-Hans), les 13 outils (lot 2b)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en chinois : `zh/chladni/`, `zh/360-layers/`, `zh/two-colour-patterns/`, `zh/three-colour-gallery/`, `zh/two-colour-gallery/`, `zh/wallpapers/`, `zh/downloads/`, `zh/encoder/`, `zh/contact/`, `zh/documentary-profile/`, `zh/figures-and-sources/`, `zh/unified-patterns/`, `zh/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `zh` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `zh`), `data/outils-langues.json` (entrées `zh`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.zh` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : 幻方, 数形学, 半周期平移, 图层, 图案, 铺排, 色调, 层级, 族 ; les noms d'applications sont ceux des tuiles de navigation (游行, 壁纸, 数字与出处, 文献档案…).
- Le courriel de l'auteur figure, comme dans les pages fr, en, es, th et pt, dans la page du Codificador : à retirer de toutes les langues à la fois si Anibal le décide.

## 19 décembre 2026 : russe, les 13 outils (lot 2c)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en russe : `ru/chladni/`, `ru/360-layers/`, `ru/two-colour-patterns/`, `ru/three-colour-gallery/`, `ru/two-colour-gallery/`, `ru/wallpapers/`, `ru/downloads/`, `ru/encoder/`, `ru/contact/`, `ru/documentary-profile/`, `ru/figures-and-sources/`, `ru/unified-patterns/`, `ru/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `ru` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `ru`), `data/outils-langues.json` (entrées `ru`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.ru` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : магический квадрат, арифмогеометрия, полусдвиг, слой, узор, замощение, оттенок, уровень, семейство ; les noms d'applications sont ceux des tuiles de navigation (Шествие, Обои, Числа и источники, Документальный профиль…).
- Le courriel de l'auteur figure, comme dans les pages fr, en, es, th, pt et zh, dans la page du Codificador : à retirer de toutes les langues à la fois si Anibal le décide.

## 19 décembre 2026 : hindi, les 13 outils (lot 2d)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en hindi : `hi/chladni/`, `hi/360-layers/`, `hi/two-colour-patterns/`, `hi/three-colour-gallery/`, `hi/two-colour-gallery/`, `hi/wallpapers/`, `hi/downloads/`, `hi/encoder/`, `hi/contact/`, `hi/documentary-profile/`, `hi/figures-and-sources/`, `hi/unified-patterns/`, `hi/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `hi` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `hi`), `data/outils-langues.json` (entrées `hi`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.hi` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : जादुई वर्ग, अंकज्यामिति, अर्ध-विस्थापन, परत, पैटर्न, टाइलिंग, रंगत, स्तर, परिवार ; les noms d'applications sont ceux des tuiles de navigation (जुलूस, वॉलपेपर, आँकड़े और स्रोत, दस्तावेज़ी परिचय…).
- Le courriel de l'auteur figure, comme dans les pages fr, en, es, th, pt, zh et ru, dans la page du Codificador : à retirer de toutes les langues à la fois si Anibal le décide.

## 19 décembre 2026 : allemand, les 13 outils (lot 2e)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en allemand : `de/chladni/`, `de/360-layers/`, `de/two-colour-patterns/`, `de/three-colour-gallery/`, `de/two-colour-gallery/`, `de/wallpapers/`, `de/downloads/`, `de/encoder/`, `de/contact/`, `de/documentary-profile/`, `de/figures-and-sources/`, `de/unified-patterns/`, `de/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `de` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `de`), `data/outils-langues.json` (entrées `de`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.de` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : magisches Quadrat, Arithmogeometrie, Halbverschiebung, Schicht, Muster, Parkettierung, Farbton, Ebene, Familie, Henkelkreuz ; les noms d'applications sont ceux des tuiles de navigation (Umzug, Hintergrundbild, Zahlen und Quellen, Dokumentationsprofil…). La page tirage (lot 1) emploie « 360 Schablonen » pour le lien vers les 360 calques : à harmoniser en « 360 Schichten » à la relecture.
- Le courriel de l'auteur figure, comme dans les pages fr, en, es, th, pt, zh, ru et hi, dans la page du Codificador : à retirer de toutes les langues à la fois si Anibal le décide.
- **Correction** (balise manquante, découverte pendant ce lot) : dans `data/outils-langues/telechargements.json`, le premier texte (titre) des langues zh, ru et hi n'avait pas sa balise `<title>…</title>` ; les pages `zh/downloads/`, `ru/downloads/` et `hi/downloads/` n'avaient donc pas de balise `<title>`. Corrigé ici (les trois langues) ; pour zh, déjà fusionnée dans `main`, la correction arrive avec ce lot. Aucun contrôle ne l'avait signalé : à ajouter aux contrôles si Anibal le souhaite.

## 19 décembre 2026 : italien, les 13 outils (lot 2f)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en italien : `it/chladni/`, `it/360-layers/`, `it/two-colour-patterns/`, `it/three-colour-gallery/`, `it/two-colour-gallery/`, `it/wallpapers/`, `it/downloads/`, `it/encoder/`, `it/contact/`, `it/documentary-profile/`, `it/figures-and-sources/`, `it/unified-patterns/`, `it/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `it` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `it`), `data/outils-langues.json` (entrées `it`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.it` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : quadrato magico, aritmogeometria, semi-spostamento, strato, motivo, pavimentazione, tinta, livello, famiglia, croce ansata ; les noms d'applications sont ceux des tuiles de navigation (Sfilata, Sfondo, Cifre e fonti, Profilo documentale, Cimatica…). La page tirage (lot 1) emploie « 360 lucidi » pour le lien vers les 360 calques : à harmoniser en « 360 strati » à la relecture.
- Le courriel de l'auteur figure, comme dans les pages des autres langues, dans la page du Codificatore : à retirer de toutes les langues à la fois si Anibal le décide.

## 19 décembre 2026 : japonais, les 13 outils (lot 2g)

Textes nouveaux, traduction automatique du français, **à relire par un lecteur natif** :

- Les 13 outils à quatre langues, en japonais : `ja/chladni/`, `ja/360-layers/`, `ja/two-colour-patterns/`, `ja/three-colour-gallery/`, `ja/two-colour-gallery/`, `ja/wallpapers/`, `ja/downloads/`, `ja/encoder/`, `ja/contact/`, `ja/documentary-profile/`, `ja/figures-and-sources/`, `ja/unified-patterns/`, `ja/create-a-pattern/`.
- Sources : `data/outils-langues/*.json` (clé `ja` de chaque texte, dont `paires-32.json`, `creation-motifs-yi-king-textes.json`, `telechargements.json` zone `ja`), `data/outils-langues.json` (entrées `ja`, blocs éditoriaux, fil d'Ariane `communs`), dictionnaires `UI.ja` de `chladni.html` et `360-calques.html`.
- Glossaire retenu : 魔方陣, 太陽方陣, 取っ手付き十字, 半周期ずらし, 層, 紋様, 敷き詰め, 色合い, 階層, 族, グリッド ; les noms d'applications sont ceux des tuiles de navigation (パレード, 壁紙, 数値と出典, 資料プロフィール, キマティクス…). La page tirage (lot 1) emploie « 360のトレース » pour le lien vers les 360 calques : à harmoniser en « 360 層 » à la relecture. Les 32 mots-clés et les noms de hexagrammes cités dans les textes des paires (咸, 損, 夬, 剝…) sont des choix de traduction à vérifier.
- Le courriel de l'auteur figure, comme dans les pages des autres langues, dans la page du 符号化器 : à retirer de toutes les langues à la fois si Anibal le décide.

## 21 décembre 2026 : portugais, les petites pages (lot 3a)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses que les pages anglaises) : `pt/about/` (sobre), `pt/arithmogeometry/`, `pt/order-6-magic-square/`, `pt/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `pt/pattern-scales/` (`data/gammes.json`, clé `pt`), `pt/privacy-see-your-music/` (`data/confidentialite.json`, clé `pt`) ; `pt/search/` (page de recherche, interface Pagefind).
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en portugais.
- Glossaire retenu : quadrado mágico, aritmogeometria, cruz ansata, camada, padrão, grelha, pavimentação, ordem. Les noms des classes (B, R, V, J) et des scripts restent en français.
- La page de confidentialité affiche, comme ses versions fr et en, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : chinois, les petites pages (lot 3b)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `zh/about/`, `zh/arithmogeometry/`, `zh/order-6-magic-square/`, `zh/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `zh/pattern-scales/` (`data/gammes.json`, clé `zh`), `zh/privacy-see-your-music/` (`data/confidentialite.json`, clé `zh`) ; `zh/search/` (page de recherche, interface Pagefind).
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en chinois.
- Glossaire retenu (docs/terminologie-fr-en-es-th.md) : 数形学 (arithmogéométrie), 安卡十字 (croix ansée), 图案 (motif), 幻方, 太阳方阵 (carré solaire) ; le titre « La Livrée d'Hermès » reste en français. Les noms des classes (B, R, V, J) et des scripts restent en français.
- La page de confidentialité affiche, comme ses versions fr, en et pt, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : russe, les petites pages (lot 3c)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `ru/about/`, `ru/arithmogeometry/`, `ru/order-6-magic-square/`, `ru/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `ru/pattern-scales/` (`data/gammes.json`, clé `ru`), `ru/privacy-see-your-music/` (`data/confidentialite.json`, clé `ru`) ; `ru/search/` (page de recherche, interface Pagefind).
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en russe.
- Glossaire retenu (docs/terminologie-fr-en-es-th.md) : магический квадрат, солнечный квадрат, крест с петлёй, арифмогеометрия, слой, узор, жаккардовый станок, И цзин ; le titre « La Livrée d'Hermès » reste en français. « Strachey » est rendu « Стрейчи » dans les questions du JSON-LD et reste « Strachey » dans les titres de section.
- La page de confidentialité affiche, comme ses versions fr, en, pt et zh, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : hindi, les petites pages (lot 3d)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `hi/about/`, `hi/arithmogeometry/`, `hi/order-6-magic-square/`, `hi/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `hi/pattern-scales/` (`data/gammes.json`, clé `hi`), `hi/privacy-see-your-music/` (`data/confidentialite.json`, clé `hi`) ; `hi/search/` (page de recherche, interface Pagefind).
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en hindi.
- Glossaire retenu (docs/terminologie-fr-en-es-th.md) : जादुई वर्ग, सौर वर्ग, अंख क्रॉस, पैटर्न, अंकज्यामिति, अर्ध-विस्थापन, परत, ई चिंग ; le titre « La Livrée d'Hermès » reste en français.
- La page de confidentialité affiche, comme ses versions fr, en, pt, zh et ru, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : allemand, les petites pages (lot 3e)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `de/about/`, `de/arithmogeometry/`, `de/order-6-magic-square/`, `de/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `de/pattern-scales/` (`data/gammes.json`, clé `de`), `de/privacy-see-your-music/` (`data/confidentialite.json`, clé `de`) ; `de/search/` (page de recherche).
- `de/arithmogeometry/` montre la planche 031 de l'édition **anglaise** (`book-viewer/pages/de/031.webp` n'existe pas) ; légende et texte alternatif le disent.
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en allemand.
- Glossaire retenu : magisches Quadrat, Sonnenquadrat, Henkelkreuz, Halbverschiebung, Arithmogeometrie, Schicht, Muster, Ablage ; le titre « La Livrée d'Hermès » reste en français.
- La page de confidentialité affiche, comme ses versions fr, en, pt, zh, ru et hi, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : italien, les petites pages (lot 3f)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `it/about/`, `it/arithmogeometry/`, `it/order-6-magic-square/`, `it/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `it/pattern-scales/` (`data/gammes.json`, clé `it`), `it/privacy-see-your-music/` (`data/confidentialite.json`, clé `it`) ; `it/search/` (page de recherche).
- `it/arithmogeometry/` montre la planche 031 de l'édition **anglaise** (`book-viewer/pages/it/031.webp` n'existe pas) ; légende et texte alternatif le disent.
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en italien.
- Glossaire retenu : quadrato magico, croce ansata, aritmogeometria, strati, motivo, deposito ; le titre « La Livrée d'Hermès » reste en français.
- La page de confidentialité affiche, comme ses versions fr, en, pt, zh, ru, hi et de, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 22 décembre 2026 : japonais, les petites pages (lot 3g)

Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** :

- Pages écrites à la main depuis les pages anglaises (mêmes adresses) : `ja/about/`, `ja/arithmogeometry/`, `ja/order-6-magic-square/`, `ja/even-order-magic-square-construction/`.
- Pages engendrées depuis leurs données : `ja/pattern-scales/` (`data/gammes.json`, clé `ja`), `ja/privacy-see-your-music/` (`data/confidentialite.json`, clé `ja`) ; `ja/search/` (page de recherche).
- `ja/arithmogeometry/` montre la planche 031 de l'édition **anglaise** (`book-viewer/pages/ja/031.webp` n'existe pas) ; légende et texte alternatif le disent.
- La police japonaise du site (`assets/fonts/noto-sans-jp/noto-sans-jp-ldh.woff2`) a été régénérée avec `tools/police_ja.py` (Noto Sans JP 5.3.0) pour couvrir les kanji nouveaux : 1 495 caractères.
- Pas encore : la liste des articles (`articles.html`), faute d'article traduit en japonais.
- Glossaire retenu (docs/terminologie-fr-en-es-th.md) : 数形学, 取っ手付き十字, 魔方陣, 層, 紋様, 寄託 ; le titre « La Livrée d'Hermès » reste en français.
- Le titre de la page de confidentialité a été allongé pour atteindre le plancher de 40 caractères de `tools/check_confidentialite.mjs` (même chose qu'en chinois).
- La page de confidentialité affiche, comme ses versions fr, en, pt, zh, ru, hi, de et it, le courriel de l'auteur (champ `contact` de `data/confidentialite.json`) : à retirer de toutes les langues à la fois si Anibal le décide.

## 23 décembre 2026 : la galerie bicolore UP en sept langues (lot 4a)

Point 4 de la demande 492, premier groupe traité : la galerie bicolore UP (`galerie-bicolore-up.html`), qui existait en fr, en, es, th, existe maintenant aussi en pt, zh, ru, hi, de, it, ja.

- Textes nouveaux, traduction automatique du français et de l'anglais, **à relire par un lecteur natif** : `data/galerie-bicolore-up.json`, clé `textes.<langue>`, 54 champs par langue.
- Pages engendrées par `scripts/build-galerie-bicolore-up.js` : `<langue>/bicolour-up-gallery/` (même slug que en et th). Aucune page écrite à la main.
- Les liens « Les gammes » et « lexique » des nouvelles langues pointent vers leurs pages natives (`<langue>/pattern-scales/`, `<langue>/lexicon/`), contrairement à es et th qui renvoient au français pour les gammes.
- Le texte de règle (`reglesCourt`) garde la forme « Titre : phrase » avec deux-points ASCII, car le générateur coupe sur « : » pour fabriquer le titre de section (donc aussi en chinois et en japonais).
- Les noms de lecture « bicolore / tricolore / unifié » du lexique du dépôt restent en français, comme en es et th.
- La police japonaise du site a été régénérée par `tools/police_ja.py` (1 496 caractères, un kanji de plus) ; les polices d'étiquettes `assets/fonts/libelles/libelles-{hi,ja,ru,th,zh}.woff2` ont été régénérées par la chaîne habituelle.
- Reste du point 4 : la galerie bicolore demi-décalage (français seul), 9 articles, 8 chapitres, 14 pages de questions (avec l'anglais) et la liste des articles.

Note sur le contrôle `tools/check_galerie_bicolore_up.mjs` (lot 4a) : il exigeait `<html lang="<code>">`, donc `pt` et `zh`, alors que toutes les pages portugaises et chinoises du site déclarent `pt-PT` et `zh-Hans`. Il lit maintenant la langue déclarée dans les textes (`T.lang || l`), comme `check_gammes` et `check_confidentialite` ; la page n'a pas été modifiée. Les cases de cette galerie en es et th n'en sont pas affectées.
