# A pointwise protocol for even-order magic squares — record updated with the current Ansate Cross text

Author: Anibal Edelberto Amiot (ORCID 0009-0002-6414-9448). All versions: https://doi.org/10.5281/zenodo.23269974

The protocol assigns one of four classes to each cell of an even-order grid. The value of a cell then follows from its coordinates and its class alone:

    B(r,c) = n·r + c + 1,  V(r,c) = n·r + (n−1−c) + 1,  R = n²+1−B,  J = n²+1−V.

The first version of this record (1.0, doi:10.5281/zenodo.23269975) held the paper *Un protocole ponctuel pour les carrés magiques d'ordre pair* with its twenty-nine scripts. Their notes are kept in `historique-depot-15.37/`, with `DEPOT.md` (six levels of status, from proved to conjectured) and the English guide `README.en.md`. The scripts are in `tools/`.

Since then the protocol has become the common framework of the Ansate Cross article. It covers the common realisation theorem for even orders, the strict case I as a special case, gnomons, and the balanced symmetric families. This version adds the current text of that article:

- `manuscrit/rev223/`: revision 223 (5 November 2026), in English and French (Markdown, Word, PDF, figures);
- `manuscrit/`: the French revision 220;
- `preuves/`: proof folders 39–56 with data and logs;
- `data/`: reference data;
- `Journal-des-modifications-a-integrer-fr.md`: the shared change journal (J01–J45).

The independent audit of the Ansate Cross results is in the companion code record https://doi.org/10.5281/zenodo.22866061.

Quick check, with no solver needed: `python3 tools/verifie_temoins.py`, `python3 tools/construction.py`, `python3 tools/fibres.py`.

Licences: code under AGPL v3, with a commercial licence on request; article texts under CC BY 4.0; data and generated files under CC BY-NC 4.0. Contact: anibaledel@gmail.com.
