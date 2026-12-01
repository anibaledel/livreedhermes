# Voir sa musique — réactivité (prompt 328) : textes à relire et à traduire

Les 26 clés ci-dessous ont été ajoutées à `assets/musique-chladni-textes.js` (après `calmeAide`) dans sept langues : fr, en, es, th, zh, ru, pt. Les traductions sont de Claude et **n'ont pas été relues par un locuteur**. Hindi, allemand, italien et japonais n'ont que la clé `vj` (« VJ mode (bêta) » traduit, à faire relire aussi) ; pour le reste, le texte français s'affiche (comportement de `texte()` : une clé absente retombe sur le français, jamais sur une clé nue).

Priorité de relecture : **thaï** (`th`), puis **espagnol** (`es`) ; ensuite zh, ru, pt, en.

## Clés

`etatTitre`, `etatSource`, `etatAucune`, `etatAudio`, `etatsAudio` (running, suspended, interrupted, closed, absent), `etatPage`, `etatPageVisible`, `etatPageMasquee`, `etatNiveau`, `etatAttaques`, `etatTropFaible`, `etatAnimationArretee`, `gainMicro`, `gainMicroAide`, `gainAuto`, `gainAutoAide`, `prereglage`, `prereglages` (normal, micro), `reactivite`, `reactiviteAide`, `attaqueImageAide`, `vj`, `vjAide`, `vjBloque`, `vjAvert`, `vjAvertOk`.

## Points de vocabulaire à vérifier

- « attaque » (début d'une note) : les langues déjà présentes de la page emploient leur propre mot (`sensibilite`, `intervalle`) ; les nouvelles clés (`etatAttaques`, `attaqueImageAide`) suivent ces mots.
- « tenue minimale », « hystérésis », « lissage » (réactivité) : termes techniques ; `lissage` existe déjà dans la page, les deux autres sont nouveaux.
- « mode VJ » : l'abréviation est gardée telle quelle dans toutes les langues.
- `vjAvert` est un avertissement de photosensibilité : à faire relire avec soin (le sens « n'activez pas si vous êtes sensible aux images clignotantes » ne doit pas s'affaiblir).
- Thaï : `etatsAudio.suspended` et `.interrupted` (ระงับ, ขัดจังหวะ), `gainAutoAide` (une phrase longue), `reactiviteAide` (hystérésis : ฮิสเทอรีซิส).
