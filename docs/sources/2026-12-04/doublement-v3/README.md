# Sign-quotiented doubling — V3

## Central structural statement
Write
\[
n=2^s m,\qquad m	ext{ odd},\qquad s=v_2(n).
\]
The series is now organized around one structural theorem:

- the **odd part $m$ controls the arithmetic cycle core**;
- the **valuation $s=v_2(n)$ controls exclusively the geometry of the rooted trees** attached to that core.

More precisely,
\[
G_{2^s m}\cong \operatorname{Lift}_s(G_m),
\]
where the cycle core is exactly $G_m$, every nonzero cyclic vertex carries the
universal tree $\mathcal T_s$, and the zero component is $\mathcal Z_s$.

The polynomial factorization is the generating-function form of the same
separation:
\[
P_{2^s m}(x)
=(1+Z_s(x))
\prod_{d\mid m,\,d>1}
(1+T_s(x)^{r(d)})^{arphi(d)/(2r(d))}.
\]

## V3 pass — eight completed axes

1. **Formal lifting operator.** Article III now defines $\operatorname{Lift}_s$
as an actual functional-graph construction and proves a directed graph
isomorphism, not only an agreement of tree shapes.

2. **Additive-order lifting lemma.** The proof is phrased entirely in terms
of additive order and explicitly treats the endpoint and sign identification.
The exceptional singleton fiber at the half-modulus boundary is retained.

3. **Global structural theorem.** Article III states the arithmetic--geometric
separation as a theorem and repeats it in the conclusion in compact form.

4. **Polynomial proof engine.** Article IV derives the rooted-tree polynomial
recurrences from the general recursion
\[
F_R(x)=x\prod_j(1+F_{R_j}(x)).
\]
The zero component is treated separately.

5. **Prime-color arithmetic.** Article II emphasizes
\[
a(p)=v_2(\operatorname{ord}_p(2))
\]
and the monochromatic-divisor criterion for halving the quotient order.

6. **Reproducibility appendix.** Article IV documents the direct graph
algorithm, rooted-tree dynamic program, exact polynomial comparison, CSV
output, and the finite verification range $1\le n\le200$.

7. **Data layer.** Exact examples and selected values of $P_n(1)$ are retained;
the CSV gives the complete machine-readable range $1\le n\le200$.

8. **Conceptual bridge.** The decomposition is stated in a form ready to be
transported to the weaving application: an arithmetic cycle core plus a
universal $2$-adic ancestry. No claim of novelty beyond the reviewed literature
is made at this stage.

## Verification status
- structural graph verification: 200 graphs checked, 0 mismatches for $1\le n\le200$;
- polynomial verification: 200 checks, 0 coefficient mismatches;
- these are computational checks, not proofs.

## Files
- `01_cycle_structure.tex` — odd core and exact cycle signature;
- `02_2adic_synchronization.tex` — quotient order and prime colors;
- `03_2adic_lifting.tex` — graph lifting and universal trees;
- `04_closed_subset_polynomials.tex` — closed-subset generating polynomials;
- `references.bib` — current literature set;
- `verify_doublement_structure.py` — exact functional-graph structural verification;
- `verify_doublement_polynomials.py` — exact polynomial verification script;
- `doublement_polynomial_verification_n1_200.csv` — machine-readable checks.

## Status
Mathematical working V3. The next publication-oriented pass should focus on
broader literature coverage, notation polishing, and external review of the
novelty boundary before submission.
