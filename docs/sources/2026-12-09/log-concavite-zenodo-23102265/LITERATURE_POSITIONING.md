# Corpus context

Paper V studies the exact-height coefficient geometry of the bounded-height
binary-tree polynomial that arises as the forward-closed subset enumerator of
the universal 2-adic binary layer in Papers III-IV.  The external literature
comparison below concerns the analytic-combinatorics side of that refinement.

# Literature positioning

This note records the literature pass used for the referee-ready draft.

## Closest classical work

1. Philippe Flajolet and Andrew M. Odlyzko,
   *The average height of binary trees and other simple trees*,
   Journal of Computer and System Sciences 25 (1982), 171–213.
   DOI: 10.1016/0022-0000(82)90004-6.

2. Philippe Flajolet and Andrew M. Odlyzko,
   *Limit distributions for coefficients of iterates of polynomials with
   applications to combinatorial enumerations*,
   Mathematical Proceedings of the Cambridge Philosophical Society 96
   (1984), 237–253.
   DOI: 10.1017/S0305004100062149.

   This is especially close: it explicitly treats polynomial iterates arising
   from binary trees and obtains Gaussian coefficient laws near the peak by
   saddle-point methods.

3. N. G. de Bruijn, D. E. Knuth and S. O. Rice,
   *The average height of planted plane trees*,
   Graph Theory and Computing, Academic Press (1972), 15–22.
   DOI: 10.1016/B978-1-4832-3187-7.50007-6.

4. Philippe Flajolet and Robert Sedgewick,
   *Analytic Combinatorics*, Cambridge University Press, 2009.

## Log-concavity tools

5. András Prékopa,
   *On logarithmic concave measures and functions*,
   Acta Sci. Math. (Szeged) 34 (1973), 335–343.

6. Herm Jan Brascamp and Elliott H. Lieb,
   *On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems,
   including inequalities for log concave functions, and with an application
   to the diffusion equation*,
   J. Functional Analysis 22 (1976), 366–389.
   DOI: 10.1016/0022-1236(76)90004-5.

## Positioning of the present result

The classical literature gives bounded-height generating functions, height
distributions, and coefficient asymptotics (especially Gaussian behavior near
the coefficient peak).  The present manuscript addresses a different global
shape statement: strict log-concavity of the exact-height coefficient column
over its entire interior support.

The proof therefore has to pass through multiple scales that are not all
visible in a central-limit analysis: the left edge, critical h^2 scale,
quasi-pole corridor, h^3 crossover, supercritical parabolic exit, compact
bulk, and right edge.

A targeted web/literature search performed on 2026-10-01 did not identify a
prior theorem asserting this full-support eventual strict log-concavity for
these exact-height coefficients.  This is a positioning statement, not an
exhaustive novelty certification; a journal submission should still receive
the usual editor/referee literature check.
