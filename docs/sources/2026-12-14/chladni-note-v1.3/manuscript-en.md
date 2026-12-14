---
title: 'Complete-line sign patterns in square Laplace eigenspaces: a periodic Jacquard grammar'
author: 'Anibal Edelberto Amiot'
date: '14 December 2026'
fontsize: 11pt
geometry: margin=25mm
colorlinks: false
---

Independent researcher  
ORCID: 0009-0002-6414-9448  
Correspondence: anibaledel@gmail.com

## Abstract

A line grammar originating in Jacquard pattern design selects complete levels of a cosine carrier in orthogonal and diagonal coordinates and combines their sign boundaries by parity. We classify those sign figures that agree inside the square with a real eigenfunction in one Dirichlet or Neumann eigenspace. Agreement inside the square is equivalent to the existence of a representative matching the prescribed periodic signs on the whole plane, although a given interior representative need not have that continuation. Complete-line rigidity, two periods of observed line positions and a half-period transport of crossings give a constructive criterion. The first four generators yield eleven realizable chords out of fifteen; for all complete levels of an even period $N$, the count is $3\tau(N)+5\tau(N/2)$. At inverse-doubling depth $q$, it is $8q+3$. For the 38 realizable chords at $N=12$, we determine the admissible eigenvalue for each boundary condition and hence the minimum $K$: eighteen admit only Dirichlet data, seventeen only Neumann data and three admit both. Green's identity on nodal cells excludes the other boundary condition in the remaining cases. Exact Fourier and rational-geometry checks accompany the proofs. Physical models are discussed separately; no experiment is reported.

Keywords: nodal sets; square eigenfunctions; parity patterns; Chebyshev polynomials; Jacquard; Chladni figures.

# 1. Question and scope

The starting point is a vocabulary of straight axes developed for the woven and printed patterns of *La Livrée d’Hermès* [1,2]. The question here is spectral: which parity combinations of those lines can occur as the complete sign boundaries of a square Laplace eigenfunction inside the square? This is a classification of a prescribed line grammar, not a classification of all square eigenfunctions or all Chladni figures.

The term “Jacquard line grammar” names the author’s construction vocabulary, with its parity convention documented in the online lexicon [9]. Section 2 defines the particular complete-level grammar studied here.

Our contribution is an elementary classification within that grammar: a constructive realizability test and exact counts, an equivalence between square-only and periodic realizability, and a boundary-condition classification of the 38 period-12 chords. The divisor calculation is the final counting step; its prerequisites are the complete-line lemma and the crossing closure. We do not claim a general advance in spectral theory.

The passage from a geometric grammar to an explicit realizability test uses classical ingredients. The elementary cosine and sine modes are classical. Colwell's work on diagonal symmetry supplies historical context for degenerate square modes [3]. The local equal-angle property of nodal branches is classical [4,5]. Neither those modes nor the equal-angle principle is claimed as new. We apply them to the specified grammar, prove its parallel-line restriction and count the allowable combinations.

The smallest case consists of four factors and fifteen non-empty products. Eleven products lie in one separated eigenspace; four have an impossible local crossing. For the larger grammars, a product with more than one spectral shell is not by itself a non-realizability proof: another eigenfunction might have the same sign pattern. Our necessity argument therefore uses the geometry of every complete nodal line, not only the Fourier support of a chosen product.

The source construction of magic squares, the half-shift criterion for three-colour grids and the finite Unified Patterns corpus are separate subjects. Their numerical labels and colour counts are not hypotheses of the present theorems. Here the author’s pattern vocabulary [1,2] motivates the line systems; the mathematical definitions below are self-contained. Corpus spectra, numerical source lifts, regional balance and larger magic-square assemblies are outside this article.

# 2. Objects, coordinates and sign conventions

We work on $Q=(0,\pi)^2$, with coordinates $X,Y$, and write $s=X+Y$ and $t=Y-X$. A square of physical side $L$ is recovered by $X=\pi x/L$, $Y=\pi y/L$. A complete line means the whole intersection of its supporting line with $Q$, provided that intersection has positive length. Boundary edges and isolated corner contacts are not interior lines.

For an even integer $N\geq2$, put

$$c_j=\cos(2\pi j/N),\qquad 0\leq j\leq N/2.$$

The **orthogonal reading** $O_j$ consists of the complete vertical and horizontal lines satisfying $\cos(4X)=c_j$ or $\cos(4Y)=c_j$. The **diagonal reading** $D_j$ consists of the two diagonal line families satisfying $\cos(2s)=c_j$ or $\cos(2t)=c_j$. We take lines as sets, with multiplicity one. In particular, the extrema $c_j=\pm1$ are reduced boundaries: the even multiplicity of a zero of $\cos u-1$ does not suppress the sign change assigned to its supporting line.

Explicit real analytic factors with these simple sign boundaries are

$$o_0=\sin(2X)\sin(2Y),\quad o_{N/2}=\cos(2X)\cos(2Y),$$
$$o_j=(\cos(4X)-c_j)(\cos(4Y)-c_j),\quad 0<j<N/2,$$
$$d_0=\sin s\sin t,\quad d_{N/2}=\cos s\cos t,$$
$$d_j=(\cos(2s)-c_j)(\cos(2t)-c_j),\quad 0<j<N/2.$$

**Terminology (this note, 14 December 2026).** A **chord** selects some of these factors and takes the sign of their product on the complement of its zero lines. Every selected line changes the sign across a regular point. Two sign figures are identified only by a global reversal of their signs, not by translation, rotation or dilation. A non-empty chord selects at least one generator. The term is used for this complete-level grammar; the source parity vocabulary is recorded in [9].

**Proposition 1 (independence).** The $N+2$ generators are independent as sign figures modulo a global sign. Thus there are $2^{N+2}-1$ non-empty chords.

*Proof.* Distinct levels have disjoint supporting lines within one reading, because a cosine takes only one value at a point of its one-dimensional argument. The two readings have different directions. Every generator has at least one complete line in the interior of $Q$. On such a line choose a point avoiding its finitely many intersections with all other generators. Crossing there changes the sign precisely when that generator is selected. A non-empty symmetric difference of two selections therefore cannot have constant sign. This proves both independence and injectivity. $\square$

| Object | Meaning | Number at $N=12$ |
|:--|:--|--:|
| Complete amplitude level | One value $c_j$, including both extrema | 7 |
| Complete-level generator | One level in one of the two readings | 14 |
| Non-empty complete-level chord | A non-empty subset of these generators | 16,383 |
| First-depth generator | One of $A,B,C,D$ in Section 3 | 4 |
| Non-empty first-depth chord | A non-empty subset of those four | 15 |

The historical inventory of sixteen named families and the legacy fifteen-generator search use different cuts of levels [2]. Neither inventory defines the complete-level grammar counted here. In particular, a named historical family, a complete level and a chord are not interchangeable counting units.

**Realizability in the square and periodic realizability.** For $K>0$, write

$$E_K^{\mathrm{N}}=\operatorname{span}\{\cos(mX)\cos(nY):m,n\geq0,\ m^2+n^2=K\},$$
$$E_K^{\mathrm{D}}=\operatorname{span}\{\sin(mX)\sin(nY):m,n\geq1,\ m^2+n^2=K\}.$$

A chord is **square-realizable** if its signs in $Q$, up to one global reversal, agree with a nonzero real function from one such eigenspace. It is **periodically realizable** if a representative has the prescribed signs on the whole plane after trigonometric continuation. In either definition, agreement is required everywhere off the prescribed lines, not only at sampled points. Extra nodal branches in the domain of agreement are forbidden, since regular nodal branches change sign. Lines on the edges of the displayed square are not tested by square-only agreement.

The two notions concern existence. Theorem 9 proves that they select the same chords in this complete-level grammar; it does not assert that every square representative has the same periodic continuation.

# 3. The four-generator classification

At the first depth choose

$$A=\cos(2Y)-\cos(2X),\quad B=\cos(2Y)+\cos(2X),$$
$$C=\sin(2X)\sin(2Y),\quad D=\cos(2X)\cos(2Y).$$

The identities $A=2\sin s\sin t$ and $B=2\cos s\cos t$ identify the two diagonal generators; $C,D$ are the two orthogonal generators. Hence Proposition 1 applies. The parity operation is multiplication of signs, since $(-1)^{a\mathbin\oplus b}=(-1)^a(-1)^b$.

Write

$$G_{mn}^{\pm}=\cos(mX)\cos(nY)\pm\cos(nX)\cos(mY),$$
$$S_{mn}^{\pm}=\sin(mX)\sin(nY)\pm\sin(nX)\sin(mY).$$

**Theorem 2 (first depth).** Exactly eleven of the fifteen non-empty chords are square-realizable, and the same eleven are periodically realizable. The four excluded chords are $AD,BD,ACD,BCD$.

*Proof of sufficiency.* Product-to-sum gives the exact identities in the table. Each representative belongs to the indicated single eigenspace. The table gives representatives dictated by these factors, not minimum eigenvalues or unique realizations.

| Product | Exact representative | $K$ |
|:--|:--|--:|
| $A$ | $G^-_{02}$ | 4 |
| $B$ | $G^+_{02}$ | 4 |
| $C$ | $S^+_{22}/2$ | 8 |
| $D$ | $G^+_{22}/2$ | 8 |
| $AB$ | $G^-_{04}/2$ | 16 |
| $AC$ | $S^-_{24}/2$ | 20 |
| $BC$ | $S^+_{24}/2$ | 20 |
| $CD$ | $S^+_{44}/8$ | 32 |
| $ABC$ | $S^-_{26}/4$ | 40 |
| $ABD$ | $G^-_{26}/4$ | 40 |
| $ABCD$ | $S^-_{48}/16$ | 80 |

*Proof of necessity.* At $(X,Y)=(\pi/4,\pi/4)$, $C\ne0$, whereas $D$ supplies the horizontal and vertical lines, $A$ the line $Y=X$ and $B$ the other diagonal through the point. Each excluded chord therefore has exactly three lines through this interior point, with successive sector angles $\pi/4,\pi/4,\pi/2$, repeated opposite the point. A planar Laplace eigenfunction vanishing to order $r$ has leading term

$$\rho^r(a\cos r\theta+b\sin r\theta),$$

so its $2r$ nodal rays are equiangular [4,5]. Additional rays cannot be hidden inside a prescribed monochrome sector: they would split it into sectors of opposite signs. The three prescribed lines are not equiangular, which excludes all four chords. $\square$

![Figure 1. First-depth examples and the local obstruction. The first two panels show chord sign figures; the last shows the unequal sector angles required by an excluded chord.](figures/first-depth.png){width=5.9in}

The exclusion is local and applies to every planar Laplace eigenfunction near that crossing. This stronger scope is specific to this argument; the general classification below also uses the boundary conditions of the square.

# 4. Complete-line rigidity

**Lemma 3 (parallel complete nodal lines).** For a nonzero function in one $E_K^{\mathrm{D}}$ or $E_K^{\mathrm{N}}$, extend the separated trigonometric expression to the plane. In each of the four directions of the grammar, the set of supporting coordinates of complete nodal lines is either empty or one equally spaced coset. A line segment in $Q$ is sufficient to imply a complete nodal line of this analytic extension.

*Proof: continuation.* The restriction of a finite trigonometric sum to a straight line is real analytic. If it vanishes on a nontrivial interval, it vanishes on the whole supporting line. Thus full lines of the extension may be tested instead of finite segments.

*Orthogonal directions.* Write a Dirichlet eigenfunction as

$$u(X,Y)=\sum_{m^2+n^2=K}a_{mn}\sin(mX)\sin(nY).$$

For a fixed nonnegative $n$, the circle determines at most one positive $m$. Linear independence of the active functions $\sin(nY)$ therefore makes a vertical line $X=X_0$ nodal exactly when $\sin(mX_0)=0$ for every active $m$. If $g$ is their greatest common divisor, their common zeros are $X_0\in(\pi/g)\mathbb Z$, by Bézout's identity.

For Neumann data use the independent $\cos(nY)$ channels. An active $m=0$ contributes a nonzero constant channel and forbids a vertical nodal line. Otherwise let $g=\gcd(m)$ and write $m=gq_m$. Common zeros exist exactly when all $q_m$ are odd, and are then

$$X_0\in\frac{\pi}{2g}+\frac{\pi}{g}\mathbb Z.$$

Indeed, $\cos(mX_0)=0$ means $m(2X_0/\pi)$ is an odd integer for every active $m$. An integer Bézout combination shows $g(2X_0/\pi)$ is an integer; the individual conditions force it and all $q_m$ to be odd. The converse follows by substitution. Horizontal lines are identical with the coordinates exchanged.

*Diagonal directions.* In the complex exponential expansion, set $s=X+Y$, $t=Y-X$. A plane wave of frequency $(m,n)$ becomes

$$\exp\bigl(i\lambda s+i\mu t\bigr),\qquad \lambda=(m+n)/2,\quad \mu=(n-m)/2.$$

Here $\lambda,\mu$ are half-integers and $\lambda^2+\mu^2=K/2$. Group the finite expansion by $\mu$. On a fixed circle, the $s$-coefficient in a nonzero channel has the form

$$f_\mu(s)=a_\mu e^{i\lambda_\mu s}+b_\mu e^{-i\lambda_\mu s},\qquad \lambda_\mu\geq0.$$

There are at most two terms because fixing $\mu$ fixes $|\lambda|$. If a nonzero channel has $\lambda=0$, or has a single exponential, there is no common zero. Otherwise its real zeros are either empty or $s_\mu+(\pi/\lambda_\mu)\mathbb Z$: the equation requires $|a_\mu|=|b_\mu|$, after which it fixes the exponential phase modulo $2\pi$. Independence of $e^{i\mu t}$ makes $s=s_0$ a nodal line exactly when all nonzero channels vanish there.

If a common point $s_0$ exists, the intersection of their zero sets is

$$s_0+\bigcap_\mu\frac{2\pi}{k_\mu}\mathbb Z
=s_0+\frac{2\pi}{\gcd_\mu k_\mu}\mathbb Z,\qquad k_\mu=2\lambda_\mu\in\mathbb N.$$

Thus it is one coset; if no common point exists it is empty. The argument for $t$ is the same. This treats arbitrary channel phases, constant channels and possible cancellations. $\square$

**Existence versus a particular continuation.** The functions $\sin(2X)\sin(2Y)$ and $\cos X\cos Y$ have the same signs in $Q$ but different complete nodal sets after continuation. Thus square-only agreement does not determine the continuation of a given function. Section 5.5 instead proves that the prescribed chord has some periodic representative whenever it has a square representative.

# 5. Lattices, crossings and the general count

The orthogonal positions $X/\pi$ form a finite subset of the circle $\mathbb R/\mathbb Z$ with mesh $1/(2N)$; each selected complete level contributes its reflected positions and their half-period translates. The diagonal positions $s/\pi$ have mesh $1/N$. Their sets are invariant under negation. If either set is a coset of an equally spaced subgroup, negation invariance allows only phase zero or half a lattice step.

It follows that the non-empty admissible orthogonal masks are precisely

$$\sin(2hX)\sin(2hY),\quad h\mid N,$$
$$\cos(2hX)\cos(2hY),\quad h\mid N/2.$$

For the diagonal reading they are

$$\sin(hs)\sin(ht),\quad h\mid N,$$
$$\cos(hs)\cos(ht),\quad h\mid N/2.$$

**Proposition 4 (complete levels and lattice masks).** In the normalized coordinate $x=X/\pi$, a finite position set is a union of orthogonal complete levels if and only if it is a subset of $(1/(2N))\mathbb Z/\mathbb Z$ invariant under $x\mapsto-x$ and $x\mapsto x+1/2$. In the normalized diagonal coordinate, it is a union of diagonal complete levels if and only if it is a subset of $(1/N)\mathbb Z/\mathbb Z$ invariant under negation. The non-empty cosets among these unions are exactly the four families displayed above.

*Proof.* Orthogonal level $j$ has positions

$$\{j,-j,j+N,-j+N\}/(2N)\pmod1,$$

and diagonal level $j$ has positions $\{j,-j\}/N\pmod1$. These are precisely the orbits of the stated maps. A set is invariant under those maps exactly when it is a union of their orbits, including the smaller orbits at the extrema.

For a non-empty equally spaced coset $C=\alpha+H_p$, where $H_p=(1/p)\mathbb Z/\mathbb Z$ has $p$ points, negation invariance is equivalent to $2\alpha\in H_p$. Thus $\alpha=0$ or $1/(2p)$ modulo $1/p$; there is no other phase. Orthogonally, half-period invariance gives $1/2\in H_p$, so $p$ is even. In phase zero, containment in the mesh is equivalent to $p\mid2N$; hence $p=2h$ with $h\mid N$. In half-step phase, containment additionally requires $1/(2p)$ to be a mesh point, or $p\mid N$; hence $h\mid N/2$. Conversely these divisibilities put every point of the coset in the mesh and give both invariances. For diagonal positions, with cardinality $d$, the two mesh tests are $d\mid N$ and $2d\mid N$. These are exactly the sine and cosine cases stated above. Lemma 3 makes the coset requirement necessary; the orbit argument makes each listed mask a legitimate complete-level chord. $\square$

## 5.1 Compatibility at a mixed crossing

Write $H_p=\{k/p:k\in\mathbb Z\}$ modulo one and set

$$O=\alpha+H_p,\qquad D=\beta+H_d,$$

where $p=2h$ is the actual orthogonal sine/cosine frequency, $d$ is the actual diagonal frequency, and $\alpha\in\{0,1/(2p)\}$, $\beta\in\{0,1/(2d)\}$. At an orthogonal/diagonal intersection, unequal angles are avoided only if the other horizontal and diagonal lines are present as well. With $x=X/\pi$, $y=Y/\pi$, the conditions are

$$D-O\subseteq O,\qquad D-2O\subseteq D.$$

Indeed, $x\in O$ and $x+y\in D$ require $y\in O$ and $y-x\in D$. The complete list of possibilities at a crossing of a vertical line and an ascending diagonal is given below. Angles are listed in cyclic order modulo $\pi$; the opposite half-plane repeats them.

| Horizontal? | Other diagonal? | Gaps modulo $\pi$ | Local compatibility |
|:--|:--|:--|:--|
| No | No | $\pi/4,3\pi/4$ | Excluded |
| Yes | No | $\pi/4,\pi/4,\pi/2$ | Excluded |
| No | Yes | $\pi/4,\pi/4,\pi/2$ | Excluded |
| Yes | Yes | Four gaps of $\pi/4$ | Compatible |

The equal-angle theorem excludes the first three rows. A further branch cannot repair one of these rows without adding a prescribed line direction: every regular branch changes sign, so any branch inside a prescribed sign sector contradicts sign agreement. Thus both missing lines must be present at every mixed crossing. The last row is a necessary local condition, not on its own a sufficiency theorem; sufficiency will follow from the explicit eigenfunction representatives. Interchanging the two diagonals or the two orthogonal directions gives the same table. The periodic-realizability convention in Section 2 requires these conditions on the whole continued configuration, including crossings outside the displayed square.

The subgroup conditions are $H_d\subseteq H_p$ and $2H_p\subseteq H_d$. Since $p$ is even they say $d\mid p$ and $p\mid2d$, so $d=p$ or $d=p/2$. The phases further satisfy $\beta-2\alpha\in H_p$ and $2\alpha\in H_d$. Substituting the two available phases gives exactly four possibilities:

| Frequencies | Orthogonal type | Diagonal type | Representative up to nonzero scale |
|:--|:--|:--|:--|
| $d=p/2$ | sine | sine | $S^-_{p,2p}$ |
| $d=p/2$ | sine | cosine | $S^+_{p,2p}$ |
| $d=p$ | sine | sine | $S^-_{p,3p}$ |
| $d=p$ | cosine | sine | $G^-_{p,3p}$ |

Product-to-sum proves sufficiency, not just the crossing test. The first two products are nonzero scalar multiples of representatives of eigenvalue $5p^2$; the last two have eigenvalue $10p^2$. Pure orthogonal masks have eigenvalue $2p^2$ and pure diagonal masks eigenvalue $4d^2$. No spatial quotient is used in counting these masks.

## 5.2 A constructive decision rule

Given a non-empty selection of complete levels, form its two finite position sets $O,D$ by Proposition 4. This gives the following necessary and sufficient procedure under the periodic-sign definition of Section 2.

1. **Test regular spacing.** Every non-empty position set must have equal cyclic gaps. Otherwise reject the chord by Lemma 3. The cardinality gives its frequency: $p=\lvert O\rvert$ and $d=\lvert D\rvert$.
2. **Read the phase.** A set containing zero is of sine type; otherwise it must have half-step phase and is of cosine type. Proposition 4 gives the permitted divisibilities. If only one reading is selected, accept and use the pure representative below.
3. **Test a mixed pair.** If both readings are selected, accept exactly the four frequency/type combinations in the table in Section 5.1. Equivalently test $D-O\subseteq O$ and $D-2O\subseteq D$ directly.
4. **Construct the eigenfunction.** For a pure orthogonal mask use $\sin(pX)\sin(pY)$ or $\cos(pX)\cos(pY)$, with $K=2p^2$. For a pure diagonal mask use $\sin(ds)\sin(dt)$ or $\cos(ds)\cos(dt)$, with $K=4d^2$. For a mixed mask use the corresponding $S$ or $G$ representative in Section 5.1.

All representatives have exactly the selected sign boundaries, up to global reversal. For the pure cases this follows directly from the factor zeros; for mixed cases the product-to-sum identities supply the representative. Thus the procedure outputs a periodic eigenfunction as well as a yes/no decision. The first-depth table gives exact normalizations when needed. These constructed $K$ values need not be minimal for square-only agreement; Section 6 determines the minima for $N=12$.

## 5.3 All complete levels

**Theorem 5 (complete-level classification under periodic-sign agreement).** For even $N\geq2$, exactly

$$R(N)=3\tau(N)+5\tau(N/2)$$

of the $2^{N+2}-1$ complete-level chords are periodically realizable in one Dirichlet or Neumann eigenspace. If $N=2^aM$ with $M$ odd, then

$$R(N)=(8a+3)\tau(M).$$

*Proof.* Each pure reading has $\tau(N)$ sine masks and $\tau(N/2)$ cosine masks. For $d=p=2h$, both orthogonal phases and the diagonal sine phase are available exactly when $h\mid N/2$, giving $2\tau(N/2)$ mixed masks. For $d=p/2=h$, the orthogonal sine/diagonal sine case is available for $h\mid N$, and the diagonal cosine case for $h\mid N/2$, giving $\tau(N)+\tau(N/2)$. Adding these disjoint cases gives the formula. The necessity follows from Lemma 3 and crossing closure; the representatives above prove sufficiency. Finally $\tau(N)=(a+1)\tau(M)$ and $\tau(N/2)=a\tau(M)$. $\square$

| $N$ | Levels | Generators | Orthog. | Diag. | Mixed | Total |
|--:|--:|--:|--:|--:|--:|--:|
| 2 | 2 | 4 | 3 | 3 | 5 | 11 |
| 4 | 3 | 6 | 5 | 5 | 9 | 19 |
| 8 | 5 | 10 | 7 | 7 | 13 | 27 |
| 10 | 6 | 12 | 6 | 6 | 10 | 22 |
| 12 | 7 | 14 | 10 | 10 | 18 | 38 |
| 18 | 10 | 20 | 9 | 9 | 15 | 33 |

At $N=12$, $\tau(12)=6$ and $\tau(6)=4$, so the count is $3\cdot6+5\cdot4=38$.


**Reading the case $N=12$.** There are ten pure masks in each reading and eighteen mixed masks, giving 38 chords without identifying translations or rotations. Figure 2 shows six of these chords and two failures of the decision rule. Write $O_{\mathrm{s}}(p)=\sin(pX)\sin(pY)$, $O_{\mathrm{c}}(p)=\cos(pX)\cos(pY)$, $D_{\mathrm{s}}(d)=\sin(ds)\sin(dt)$ and $D_{\mathrm{c}}(d)=\cos(ds)\cos(dt)$ for the factors used in that figure. The displayed $K$ is that of the constructed representative.

![Figure 2. Six admissible complete-level chords at period 12 (a–f) and two excluded chords (g–h). Panel g selects orthogonal level j=2: its successive position gaps are 1/3, 1/6, 1/3, 1/6. Panel h combines the cosine orthogonal mask at p=2 and the sine diagonal mask at d=1, producing an unequal-angle crossing. Grey and white denote the two signs, up to global reversal. Curves are exact prescribed straight lines; the raster fill only illustrates their signs.](figures/period12-examples.png){width=5.9in}

## 5.4 Inverse-doubling depth

The depth-$q$ zero-root levels are $\cos(\pi j/2^{q-1})$, $0\leq j\leq2^{q-1}$: they are exactly the complete levels for $N=2^q$. Thus there are $2^q+2$ independent generators.

**Corollary 6.** At depth $q\geq1$, exactly $8q+3$ of the $2^{2^q+2}-1$ chords are periodically realizable. The pure/pure/mixed partition is $(2q+1)+(2q+1)+(4q+1)$. The realizable figures form an increasing chain with eight new figures at each depth.

*Proof.* Apply Theorem 5 with $N=2^q$. The level sets are nested under inverse doubling. The lattice and crossing conditions do not change when an additional shell is introduced; the allowable old masks remain allowable. The count increases by eight. $\square$

## 5.5 Agreement inside the square is sufficient

**Lemma 7 (two observed periods).** Let $E$ be a non-empty discrete $T$-periodic set with finitely many points per period. If $E\cap(0,2T)$ is the intersection of an equally spaced affine lattice with that interval, then $E$ is itself an equally spaced affine lattice.

*Proof.* With one point per period the assertion is immediate. With at least two, every cyclic gap of one period occurs between consecutive points in $(0,2T)$. For a starting point in $(0,T)$ use its next point; for a starting point at zero use its copy at $T$ and its successor, which is strictly before $2T$. Since all the observed gaps belong to one lattice intersection, they are equal. Hence all cyclic gaps are equal. $\square$

For orthogonal positions the prescribed set has period $T=1/2$ in $x=X/\pi$, and $Q$ observes $(0,1)=(0,2T)$. For diagonal positions, use $s/\pi$: the period is $T=1$ and the observed interval is $(0,2)$. Every supporting coordinate in this latter open interval gives a positive-length segment in $Q$. By Lemma 3 and square sign agreement, the prescribed positions in each observed interval coincide with the intersection of the representative's complete-line lattice and that interval. Thus Lemma 7 forces exactly the lattice masks of Proposition 4, even without exterior sign agreement.

**Lemma 8 (an incompatible crossing has an interior witness).** Suppose $O+1/2=O$. If $x\in O$, $x+y\in D$ violates either $y\in O$ or $y-x\in D$, the violation has a representative in $(0,1)^2$.

*Proof.* Take coordinates modulo one. The map

$$T(x,y)=(x+1/2,y-1/2)\pmod1$$

preserves the sum and difference modulo one, and the membership of each coordinate in $O$. Hence it preserves incompatibility. If neither $(x,y)$ nor $T(x,y)$ is interior, they must be $(0,1/2)$ and $(1/2,0)$. But either case has both coordinates in $O$, because $x\in O$ and $O+1/2=O$; moreover $y-x\equiv x+y\equiv1/2\pmod1$. Such a crossing is compatible. Therefore every actual violation has an interior witness. $\square$

**Theorem 9 (square and periodic existence).** For every even $N\geq2$, a complete-level chord is square-realizable if and only if it satisfies the constructive criterion of Section 5.2, if and only if it is periodically realizable. Consequently the square-only count is also $3\tau(N)+5\tau(N/2)$.

*Proof.* Square realizability and Lemmas 3 and 7 give the admissible pure masks. Lemma 8 and the unequal-angle crossing obstruction give the same mixed compatibility conditions as in Section 5.1. These establish the constructive criterion. Its explicit representatives give periodic realizability. Restriction to $Q$ gives the reverse implication. $\square$

The conclusion changes the scope of the count, not the continuation of each representative. In particular, the 38 period-12 chords are unchanged, while some admit smaller $K$ or a second boundary condition inside $Q$.

# 6. Boundary conditions and minimum K at period 12

**Proposition 10 (nodal cells and boundary conditions).** For a fixed square sign figure, there is at most one admissible $K$ for each of Dirichlet and Neumann data. If the figure has a nodal cell with no open exterior edge, it cannot admit both conditions.

*Proof.* On a nodal cell $\Omega$, orient two representatives $u,v$ positively. Green's identity gives

$$(K_u-K_v)\int_\Omega uv
=\int_{\partial\Omega}(u\partial_n v-v\partial_n u).$$

With the same square boundary condition, the right-hand side vanishes: both functions vanish on internal nodal edges, and their exterior boundary terms cancel. Since $\int_\Omega uv>0$, their $K$ values agree.

Now compare a Dirichlet representative $u_{\mathrm D}$ with a Neumann representative $v_{\mathrm N}$. A cell with no open exterior edge gives $K_{\mathrm D}=K_{\mathrm N}$. On a cell whose exterior boundary portion $\Gamma$ contains an open edge, however,

$$(K_{\mathrm D}-K_{\mathrm N})\int_\Omega u_{\mathrm D}v_{\mathrm N}
=-\int_\Gamma v_{\mathrm N}\partial_nu_{\mathrm D}>0.$$

Indeed, on the interior of such an edge $v_{\mathrm N}>0$ and $\partial_nu_{\mathrm D}<0$. Here these boundary facts follow from reflection and the same local nodal expansion used in Theorem 2: a positive Dirichlet function has a simple boundary zero, since higher order would introduce an interior ray; a positive Neumann function cannot have a boundary zero, since its even reflection would likewise introduce an interior ray. Corner points are handled by limits and contribute no boundary length. Thus the two cells give a contradiction. A cell with an exterior edge exists for every finite line arrangement here. $\square$

**Theorem 11 (the 38 boundary classifications).** At $N=12$, eighteen of the 38 square-realizable chords admit only Dirichlet data, seventeen admit only Neumann data, and precisely $A,C,AC$ admit both. Their two values are:

| Chord | $K_{\mathrm D}$ | $K_{\mathrm N}$ | Minimum in $Q$ |
|:--|--:|--:|--:|
| $A$ | 10 | 4 | 4 |
| $C$ | 8 | 2 | 2 |
| $AC$ | 20 | 10 | 10 |

*Proof.* For the 35 other chords, the explicit cells in Supplement S8 have no open exterior edge. Proposition 10 excludes the opposite condition to that of the constructed representative. For the three exceptions, the existing representatives and the identities

$$C=4\sin X\sin Y\,\cos X\cos Y,$$
$$\sin X\sin Y\,A=\tfrac12S^-_{1,3},\qquad AC=2\sin X\sin Y\,G^-_{1,3}$$

give both conditions because $\sin X\sin Y>0$ in $Q$. Proposition 10 fixes the $K$ value for each condition. The full list in S8 has eighteen Dirichlet-only and seventeen Neumann-only chords. $\square$

Only $C$ and $AC$ have a minimum lower than the $K$ supplied by the periodic construction: respectively $8\to2$ and $20\to10$. The remaining 36 constructed values are already minimal for square agreement. These are dimensionless Laplace eigenvalues, not measured sound frequencies. The full 38-row table and exact certificates are supplied in S8 and `checks/minima12.json`.

# 7. Chebyshev organization of the levels

The operation that doubles a line's angular offset becomes $T_2(z)=2z^2-1$ on amplitudes, since $T_2(\cos\theta)=\cos2\theta$. On the finite levels, $T_2(c_j)=c_{2j}$ with the index read modulo $N$ and modulo sign.

For $N=2^aM$, $M$ odd,

$$T_{2^a}(c_j)=\cos(2\pi j/M).$$

This separates a power-of-two transient from an odd core. The fibre over $1$ has $2^{a-1}+1$ distinct levels; each other odd-core level has $2^a$. To count, use the residue classes $j\equiv0$ or $j\equiv\pm r\pmod M$ in $0\leq j\leq N/2$. For $N=12$, the two fibres are $\{-1,0,1\}$ and $\{\pm1/2,\pm\sqrt3/2\}$. This algebraic description explains the two towers of the original vocabulary without interpreting their nonzero amplitudes as nodal lines.

The dynamical decomposition remembers more than the divisor count. For odd $d>1$, primitive levels have doubling cycles of length

$$r(d)=\min\{r\geq1:2^r\equiv\pm1\pmod d\},$$

and there are $\varphi(d)/(2r(d))$ such cycles. An equally spaced sine lattice instead takes all levels whose orders divide $d$. Individual cycles are therefore joined before this divisor closure. For example, $d=17$ has two four-cycles. Their distinction is dynamical; it does not create an extra line lattice in Theorem 5. Supplement S1 supplies the elementary cycle calculation and its limited role here.

# 8. Physical scope

The classification is for square Laplace eigenspaces. Theorem 9 concerns existence of representatives; Proposition 10 and Theorem 11 distinguish their boundary conditions and eigenvalues.

The same separated functions have interpretations for specified ideal guided or simply supported plate models and for rigid-walled acoustic cavities. A free-edge Chladni plate has different boundary conditions: free-beam products are trial functions rather than general exact plate eigenmodes [6], and point-driven cosine models involve additional assumptions [7]. Consequently our Laplace exclusions do not exclude arbitrary free-edge plate modes. No experiment is reported. Supplement S5 gives the frequency laws and the proposed optical amplitude-level observation, including its calibration assumptions [8].

# 9. Verification, provenance and conclusions

The accompanying `checks/verify.py` uses exact sparse Fourier arithmetic for the eleven first-depth identities, checks the four mixed product identities, and enumerates complete-level masks as finite sets of rational circle positions. It detects cosets from equal cyclic gaps, without supplying a divisor list, then tests crossing closure. It compares the resulting partitions with Theorem 5 for even $2\leq N\leq30$. For every accepted mask it reconstructs the phase and frequency, rebuilds the prescribed position sets, and verifies the constructed representative by exact Fourier arithmetic. It also checks the four local angle configurations of Section 5.1. The period-12 certificates identify the selected levels, types, frequencies, representatives and $K$ values. This checks the finite combinatorial reduction; it is not an independent proof of Lemma 3. The analytic classification is in Sections 4 and 5. The scripts `checks/check_square.py`, `checks/check_cells.py` and `checks/compute_minima.py` additionally test the two-period reduction, crossing transport, rational nodal polygons and the exact witness identities. The boundary impossibilities and eigenvalue minimality rely on Proposition 10 and the proof in S8, not on an exhaustive frequency search.

The legacy search over fifteen historically cut generators is a separate finite experiment. It is not used to prove the number of complete-level chords or the independence of their fourteen generators. Reproducing its mode-index cutoff requires the original generator data [2], which are not needed by the standalone checks supplied here.

The following three spectral objects must remain distinct:

| Object | Meaning | Role here |
|:--|:--|:--|
| One Laplace eigenspace | Only indices with $m^2+n^2=K$ | Object classified |
| Finite DCT interpolation | A prescribed continuous extension of sampled cells | Outside the classification |
| Three-indicator DFT power | Spectrum of a periodic three-colour grid | Outside the classification |

The working note's 96 weighted DCT signatures and 285 three-indicator spectra therefore do not count realizable chords. They and the higher-order numerical-source results are reserved for a separate corpus study. No result in this article relies on those numerical comparisons.

The original axis vocabulary is documented in [1,2]. This article reorganizes the analytic part of working version 2.17 into a self-contained statement of its hypotheses, objects and proof. The submission package includes the editable source, figures, exact checks and the actual verification output. 

The classification makes two restrictions explicit: complete straight lines and one separated Dirichlet or Neumann eigenspace. Parallel-line rigidity and equiangular crossings turn realizability into a lattice calculation. The two-period and crossing-transport lemmas show that the same count holds for square-only agreement. Nodal-cell comparison then determines the boundary condition and minimum $K$ for each of the 38 period-12 chords.

## Declarations

**Author contribution.** Anibal Edelberto Amiot conceived the pattern construction and research questions and is responsible for the manuscript, mathematical claims, data and code.

**AI assistance.** Claude (Anthropic) and GPT-6.2 Sol (OpenAI) were used for drafting, enumerations, proof checking and scripts; the author is responsible for the content. No tool is an author or co-author.

**Competing interests and funding.** No competing interests are declared. No external funding is declared.

**Availability and licence.** The standalone checks and their output accompany this submission. The source vocabulary is available through [1,2]. Text and new figures: CC BY-NC 4.0. Accompanying code: AGPL-3.0-only. No new DOI or acceptance by a journal is asserted for this version.

# References

[1] A. E. Amiot, *La Livrée d’Hermès*, 2026. https://doi.org/10.5281/zenodo.22722485.

[2] A. E. Amiot, *Axes and Level Sets of a Jacquard Pattern System — two companion notes*, Zenodo, 2026. Concept record: https://doi.org/10.5281/zenodo.22965031. Historical source for this revision: *Chladni expanded note*, working version 2.17, 4 December 2026, supplied separately by the author.

[3] R. C. Colwell, Diagonal symmetry in Chladni plates, *Journal of the Franklin Institute* **215** (1933), 169–177. https://doi.org/10.1016/S0016-0032(33)91235-1.

[4] L. Bers, Local behavior of solutions of general linear elliptic equations, *Communications on Pure and Applied Mathematics* **8** (1955), 473–496. https://doi.org/10.1002/cpa.3160080404.

[5] S.-Y. Cheng, Eigenfunctions and nodal sets, *Commentarii Mathematici Helvetici* **51** (1976), 43–55. https://doi.org/10.1007/BF02568142.

[6] A. W. Leissa, The free vibration of rectangular plates, *Journal of Sound and Vibration* **31** (1973), 257–293. https://doi.org/10.1016/S0022-460X(73)80371-2.

[7] P. H. Tuan, J. C. Tung, H. C. Liang, P. Y. Chiang, K. F. Huang and Y. F. Chen, Point-driven modern Chladni figures with symmetry breaking, *Scientific Reports* **8** (2018), 10844. https://doi.org/10.1038/s41598-018-29244-6.

[8] R. L. Powell and K. A. Stetson, Interferometric vibration analysis by wavefront reconstruction, *Journal of the Optical Society of America* **55** (1965), 1593–1598. https://doi.org/10.1364/JOSA.55.001593.

[9] A. E. Amiot, *Lexique — La Livrée d’Hermès*, entries on parity and the author’s construction vocabulary. https://anibal-amiot.com/lexique.html (accessed 14 December 2026). The complete-level definitions and the term “chord” used here are fixed in Section 2 of this note, dated 14 December 2026.
