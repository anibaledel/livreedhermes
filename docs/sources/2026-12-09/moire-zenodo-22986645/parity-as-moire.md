---
title: "Parity Figures as Moiré: What Is Exact and What Is Not"
author: "Anibal Edelberto Amiot"
date: "September 2026 — v1.0.1"
---

# Abstract

The figures of the axis construction [A] are obtained by a parity rule over
periodic band systems. We record here, in one page, how that rule sits in
the theory of moiré, and we separate three statements that are usually run
together. The parity figure of a union of band systems *is* the multiplicative
moiré of gratings of transmittance $\pm1$, exactly, in the model of Amidror
[1]. Two printed transparencies laid on one another do *not* produce it: they
produce the conjunction of two $\{0,1\}$ gratings, which differs from the
parity on three cells in four for every pair of $T_0$ families. Two gratings
of polariser strips at $0^\circ$ and $90^\circ$ do produce it, complemented,
exactly. And the doubling homothety of [A] is the second harmonic of the
cosine *carrier*, not of the square-wave figures, which have odd harmonics
only. Every claim is checked by a script on the published data.

---

# 1. Parity is a product of signs

Let $s_k:\,P\to\{\pm1\}$ be the sign function of the band system $k$ — the
periodic square wave that is $+1$ on one side of each of its lines and $-1$
on the other — and let $f_k=(1-s_k)/2\in\{0,1\}$ be its indicator. The
parity figure of a set $K$ of band systems is

$$
\Pi(K)\;=\;\bigoplus_{k\in K} f_k\;=\;\frac{1-\prod_{k\in K}s_k}{2},
$$

because exclusive-or on $\{0,1\}$ is multiplication on $\{\pm1\}$ under
$f\mapsto1-2f$. This is an identity, not an observation; the script confirms
it on the sixteen pairs of $T_0$ families as a control of the
implementation.

A product of square-wave gratings is the **multiplicative moiré** of those
gratings in the sense of Amidror's theory [1], where the superposition of
layers of transmittance $t_k(x,y)$ is modelled by $\prod_k t_k$ and the moiré
is read in the spectrum of the product. With $t_k=s_k$ the product is the
parity figure. So every figure of [A], and by Theorem 1 of [O] the parity part
of every image of the loom, is the multiplicative moiré of two, three or
four square gratings of signed transmittance. That is the exact statement.

# 2. What two transparencies do

A transparency has transmittance in $\{0,1\}$, not $\{\pm1\}$. Laying two
of them on one another multiplies indicators: the light passes where both
are clear,

$$
f\cdot g \;=\; f\wedge g, \qquad\text{whereas}\qquad f\oplus g \;=\; f+g-2fg .
$$

The two agree only where at most one grating is dark. On the six pairs of
$T_0$ families the conjunction has $36$ dark cells of $144$ against $72$ for
the parity, and the two differ on $108$ cells of $144$ — three in four, for
every pair. The additive moiré of projection, $f+g$, takes the values
$0,1,2$, and the parity is its middle level; it can be isolated by a
threshold, but it is not what the eye sees. So the familiar demonstration —
two printed grids slid over each other — does not produce the figures of
[A], and a note that said otherwise would be refuted at the first attempt.

# 3. What two polariser gratings do

Cut each band of a grating from a linear polariser, alternating the
orientation $0^\circ$ / $90^\circ$ from band to band, so that the grating
is the sign function $s_k$ read as an orientation. Superpose two such
gratings between no other optics: by Malus's law the transmission is full
where the two orientations are parallel and null where they are crossed,
that is

$$
T \;=\; \tfrac12\,(1+s_1 s_2)\;=\;1-(f_1\oplus f_2).
$$

This is the parity figure, complemented, exactly — the script checks the
identity $\mathrm{XNOR}=1-\mathrm{XOR}$ on the data. Three or four gratings
compose in the same way only pairwise; for a chord of three or four
families the product of signs is realised by cascading the operation, or by
a single grating whose orientation encodes the running parity. Polarisation
moiré is an established technique [2]; what the construction adds is a
catalogue of the gratings to cut.

# 4. Harmonics: carrier and figure

The doubling homothety $e\mapsto2e$ of [A] sends the level set of the carrier
$\varphi(x)=\cos(\pi x/3)$ at level $\cos\theta$ to its level set at
$\cos2\theta$; on the carrier this is $\varphi(x)\mapsto\varphi(2x)$, the
passage from a sinusoidal grating to its second harmonic, and the product
$\varphi(x)\varphi(2x)$ has, as expected, the sum and difference frequencies
$1$ and $3$ and nothing else. On the *figures* the statement is false: a
square wave contains odd harmonics only, in the ratios $1,\ 0,\ \tfrac13,\ 0,
\ \tfrac15,\dots$ (verified numerically), so the square grating of period
$P/2$ is not a harmonic of the square grating of period $P$, and the
doubling is not a harmonic relation between parity figures. The correct
sentence is: *the doubling is the second harmonic of the carrier whose level
sets are the axes*, and the moiré theory of the figures is that of square
gratings, whose spectra are the odd-harmonic combs of Amidror's Chapter 4.

# 5. What this note does not do

It proves nothing new. It places one construction inside one established
theory, says which of its statements are identities (§1, §3), which are
false as commonly phrased (§2, the second half of §4), and stops. No grating
was printed and no polariser cut. The measurement suggested by §3 — two
polariser gratings cut from the $T_0$ families, viewed against a light box —
costs a sheet of polarising film and an afternoon, and would show the
fifteen images of the loom, minus their tints, one pair at a time.

# References

[1] I. Amidror, *The Theory of the Moiré Phenomenon*, Kluwer, 2000 (2nd ed.
Springer, 2009), vol. I, ch. 2–4.

[2] O. Kafri, I. Glatt, *The Physics of Moiré Metrology*, Wiley, 1990.

[A] A. E. Amiot, *A Vocabulary of Axes Generated by an Inverse Doubling, and
the Parity Construction It Supports*, 2026; in *Axes and Level Sets of a
Jacquard Pattern System — two companion notes*, Zenodo,
doi:10.5281/zenodo.22965031 (all versions).

[O] A. E. Amiot, *One Object, Three Descriptions: Axes, Images and Grids of a
Jacquard Pattern System*, Zenodo, 2026, doi:10.5281/zenodo.22966838 (all versions).

*Script:* `moire.py` prints the checks of §1–§4 from `catalogue-axes.json`.
Text and figures: CC BY 4.0. Code: AGPL v3.
