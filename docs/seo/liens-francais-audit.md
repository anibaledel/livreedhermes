# Liens vers des pages françaises depuis les pages non françaises (prompt 376 §5.1) — 4 déc. 2026

Audit de 1 505 pages (523 françaises). Méthode : tout `<a href>` d'une page non française qui vise une page française, hors sélecteurs de langue (`lang="fr"`) et hors liens déjà marqués `hreflang="fr"`.

**Résultat : 67 liens, tous annotés dans le texte visible** (« French version of this page », « Glossaire (FR) »…), répartis en :
- 64 liens « version française de cette page » sur les pages d'hexagrammes traduites (un par page) ;
- 3 liens « Glossaire (FR) » vers `lexique.html` (`en/lexicon/` et deux autres pages) ;
Aucune page localisée n'existe pour `pour-les-agents.html`, `travaux.html`, `chiffres-et-sources.html`, `lexique.html` (hors les groupes déjà déclarés dans `scripts/langues.js`) : les liens de pied de page vers ces pages portent déjà `hreflang="fr"` et une annotation dans la langue de la page (mécanisme `annonceVers`, `scripts/langues.js`).

**Corrigé une seule fois, dans les gabarits** : les liens de la ligne des agents des pieds de page non français (`includes/footer-<langue>.html`) portaient « (fr) » en minuscules ; ils portent « (FR) », comme le demande le 376.

**Pages localisées à créer (à vous de décider)** : `pour-les-agents.html` (en, es, th…), `chiffres-et-sources.html` (déjà traduite : groupe `outil-chiffres-et-sources`), `travaux.html` (les 10 langues ont `/<langue>/works/`), `lexique.html` (les langues ont leur lexique). Les pages restantes sans équivalent sont `pour-les-agents.html`, `llms.txt`/`llms-full.txt` (fichiers pour agents, déjà bilingues) et les pages de travaux `/travaux/<id>.html` et `/code/<script>.html` (français et anglais dans la même page).
