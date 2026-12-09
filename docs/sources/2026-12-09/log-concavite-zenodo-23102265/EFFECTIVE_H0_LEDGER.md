# Effective h0 ledger — 2026-10-02

Paper V no longer needs qualitative diagonal sequences in the sewing step.
The explicit windows are now fixed/polylogarithmic.  What remains before a
numerical value of h0 can be printed is the extraction of the finite constants
listed below from the already written local proofs.

## Global choices

Let the local relative-error constants in B, Q and D be `K_B`, `K_Q`, `K_D`.
Set

- `c_B = min(1/16, 1/(8 K_B))`,
- `C_Q = max(16, 8 K_Q)`,
- `L_h = (log h)^2`,
- choose fixed `Z_0 >= 2` with `K_D log(Z_0)/Z_0 <= 1/4`.

The explicit coverage is

1. A: `h+2 <= k <= h+1+log h`;
2. B: `h+log h <= k <= c_B h^2`;
3. C2: `(c_B/2) h^2 <= k <= 2 C_Q h^2`;
4. Q: `C_Q h^2 <= k <= h^3/(log h)^2`;
5. C3: `h^3/[2(log h)^2] <= k <= 2h^3(log h)^2`;
6. D: `h^3(log h)^2 <= k <= 2^h e^{-Z_0}`;
7. Bulk: `2^h e^{-2Z_0} <= k <= (7/4)2^h`;
8. E: `M_h-k <= 2^{h-1}`.

## Threshold ledger

### A — left edge
Needed: an explicit constant in the perturbation estimate
`Delta_ballot + O(h^-2)` on `1 <= m <= log h`.
Threshold condition: lower bound the ballot margin by twice the perturbation.
Status: proof is elementary; constants not yet tabulated.

### B — subcritical
Current bound:

`relative error <= K_B [1/(k-h) + k/h^2 + log(1/delta*)/h]`.

With the global choice of `c_B`, require

`K_B/log h + K_B log h/h <= 3/8`.

This gives an explicit `H_B(K_B)` by direct integer search once `K_B` is known.

### C2 — critical compact
Only the fixed compact

`I_C2 = [c_B/2, 2 C_Q]`

is required.  Extract quantitative constants from:
- reciprocal entrance/Euler estimate;
- compact holomorphic convergence;
- Fourier tail `exp(-c sqrt|u|)`;
- high-frequency contraction.

Target: a computable `epsilon_C2(h; I_C2)` satisfying
`h^4 Delta >= lambda_min(I_C2) - epsilon_C2`,
then solve `epsilon_C2 <= lambda_min/2`.

Status: this is the first major constant-extraction task.

### Q — quasi-pole
Current bound:

`relative error <= K_Q [h^2/k + (k/h^3)(1+log(h/L_h))]`.

With `C_Q >= 8K_Q` and `L_h=(log h)^2`, require

`K_Q (1+log h)/(log h)^2 <= 3/8`.

This gives explicit `H_Q(K_Q)`.

### C3 — crossover
Required polylog window:

`1/[2(log h)^2] <= rho <= 2(log h)^2`.

The symbolic normal form can be taken to fixed order N.  To make the threshold
numerical, extract constants in the Fatou-window remainder, CriticalBridge and
Catalan Fourier tail.  A practical target is a bound

`|h^6 Delta - lambda(rho)| <= E_C3(h,rho)`

with `E_C3 <= (1/2) lambda(rho)` on the above window.

Status: second major constant-extraction task.

### D — supercritical
Current relative error:

`K_D [log L/L + L^3/k]`.

At the right endpoint `k=2^h e^{-Z_0}` require

`K_D Z_0^3 e^{Z_0}/2^h <= 1/4`,

i.e.

`h >= ceil(log_2(4 K_D Z_0^3 e^{Z_0}))`.

At the left endpoint `k=h^3(log h)^2`, `L^3/k = O(1/(log h)^2)`;
the explicit comparison constant should be retained to obtain `H_D,left`.

### Bulk
Only the fixed compact

`I_bulk = [e^{-2Z_0}, 7/4]`

is needed.  Extract:
- `m_bulk = min_{I_bulk} 1/F''(t(alpha)) > 0` (or the equivalent positive
  curvature lower bound);
- explicit saddle remainder `C_bulk/n^2`.

Solve `C_bulk/n^2 <= (1/2) m_bulk/n`, i.e.
`2^h >= 2 C_bulk/m_bulk`.

Status: fixed-compact numerical evaluation is feasible once Z_0 is chosen.

### E — right edge
Use fixed compact `d/n in [1/4,1/2]` plus the degenerate and fixed-d pieces.
For the compact saddle, solve the analogue of the Bulk inequality.
For `d=o(n)`, use

`Delta = 1/d + 1/n + O(C_E[d^-2+d/n^2])`.

Choose a fixed `D_0` so that `C_E/D_0 <= 1/4`, then solve the remaining
finite inequalities.  Fixed `d<D_0` is polynomial in `n` and can be checked
symbolically or exactly.

## Final formula

After extracting these constants,

`h0 = max(H_A,H_B,H_C2,H_Q,H_C3,H_D,H_bulk,H_E)`.

The exact computation already proves strict interior log-concavity for
`h <= 16` (`code/verify_h13_16_flint.py`).  If the first numerical `h0` is <= 17,
this immediately yields an all-heights theorem.  If it is larger, the exact audit can be extended and/or
the analytic constants optimized.

## Priority order for constant extraction

1. C2 fixed compact;
2. C3 polylog window;
3. D numerical K_D and Z_0;
4. Bulk fixed compact;
5. B and Q constants (easy once explicit bounds are copied out);
6. E; 7. A.
