# Modes géométriques d’ordres 18 et 30

Le paquet éditorial Ansate Cross v3.4 ne contient pas le générateur. Nous avons retrouvé le dossier 47 dans l’archive de vérification Ansate Cross v4.0. Le mode fixe la croix 1 et le groupe I, avec la normalisation du premier bit local à zéro. Le dictionnaire et les générateurs du dossier 47 accompagnent le code.

| Ordre source | Grille | Bits par grille | Grilles par trame de 128 bits | Bits de masque |
|---|---:|---:|---:|---:|
| 18 | 36 × 36 | 20 | 7 | 140 |
| 30 | 60 × 60 | 54 | 3 | 162 |

Chaque bit local modifie deux orbites transposées de quatre cases de la source. L’assemblage en quatre quadrants porte ce total à 32 cases. Les ensembles ainsi modifiés sont disjoints et couvrent toutes les cases mobiles. Pour q bits locaux et deux mots séparés par une distance binaire d, la distance en cases modulo demi-décalage est 32 min(d,q−d). La normalisation sélectionne une phase par forme. Un générateur de poids un existe aux deux ordres, ce qui donne une distance minimale exacte de 32.

Le décodeur vote sur les 32 cases de chaque bit. Avec au plus 15 substitutions de teinte, au moins 17 observations restent correctes pour chaque bit. Il normalise la phase, relit les coordonnées libres et recompose la grille pour contrôler le rayon. Le récepteur vérifie ensuite le tag sur les représentants canoniques. Le modèle suppose les grilles orientées et leurs cases localisées.

Dans le dossier de code, lancer `python verify_large.py --verifie` puis `python run_all.py --verifie`. Les modes ajoutés requièrent NumPy. Les 16 octets de charge utile, le tag HMAC de 32 octets et les métadonnées sont distincts. Chaque mode utilise une réserve dédiée de mots uniformes de sa largeur et un registre persistant. Le code demande les masques prépartagés à l’appelant, comme pour la v1.0.5. La démonstration en crée avec secrets.randbits.

L’interface `LargeFrame(order, key, pool, registry)` expose `send(payload)`
et `receive(packet)`. Initialiser le registre une seule fois pour une
nouvelle clé et rouvrir le même fichier en cas de reprise. Utiliser
7 masques de 20 bits ou 3 masques de 54 bits par trame. Ne pas mélanger
les réserves entre modes. Pour un exemple exécutable, voir
`verify_large.py`.
