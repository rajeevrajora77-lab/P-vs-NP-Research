# Research status and limitations

## Current frontier

The programme studies mod-3 Tseitin encodings, accumulator projections, multilinear quotient-PC, residual-block degree bounds, local ancestor/descendant bridges, and proof-DAG transfer. The work distinguishes Boolean-function identities, raw polynomial identities, quotient-ring identities, and actual legal PC derivations.

## Established local results in the recent archive sequence

- Attempts 186 and 191: local ancestor/descendant bridge constructions and degree analysis.
- Attempts 187–188: prefix and balanced residue convolution representations.
- Attempt 189: degree collapse of residue indicators in the Boolean quotient.
- Attempts 190 and 192: context-conditioned residual/frontier degree formulas.
- Attempt 193: nested-residue factorization.
- Attempt 194: exact ANF sparsity counts.
- Attempt 195: nested-chain shell factorization.
- Attempt 102: raw nested-residue defect factorization.
- Attempt 103: explicit Boolean-ideal annihilator certificate.
- Attempt 104: Frobenius-based degree-three annihilator certificate.

Refer to each ZIP for its own exact theorem, assumptions, verification code, and manifest. This index does not replace those certificates.

## Open obligations

1. Derive the relevant frontier/annihilator transformations from the existing accumulator gate and one-hot axioms without circular predecessor assumptions.
2. Track every multiplication as a legal single-variable PC inference.
3. Establish or refute global proof-DAG closure at degree `2D`.
4. Keep ordinary total-degree PC separate from multilinear quotient-PC.
5. Produce a genuine bounded-width base CNF, a proved base qPC degree lower bound, and an explicit bare-accumulator refutation before describing any global counterexample.
6. Keep Braun-style separated-space claims conditional on every construction, density, and intersection hypothesis being verified.

The inherited AR/LPS lower-bound input remains conditional. Attempts 039, 043, and 045 remain unavailable. No Lean verification is claimed unless a pinned Lean 4.34.0-rc2 environment and passing checks are supplied. Nothing in this repository establishes `P = NP` or `P != NP`.

## Attempt 102 ancestor-gap continuation (2026-12-03)

A separate non-overwriting continuation package is stored under `attempts/Attempt_102_Ancestor_Gap_Continuation/`. It proves a path-frontier identity for an explicitly stated F3 one-hot accumulator gate system, with frontier size 3^(ell-1), frontier degree ell+1, and a legal single-variable ordinary-PC schedule of degree at most ell+2. For D=2, the canonical schedule reaches 2D+1 at ell=3. This is a limitation of the displayed normalization route, not a qPC lower bound or global counterexample. See the directory's report, source, independent verifiers, tests, finite data and checksum for the companion ZIP.
