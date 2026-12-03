# Attempt 102 — Ancestor-gap path-frontier continuation

Date: 2026-12-03

This is a non-overwriting continuation/addendum to the Attempt 102 priority. An earlier archive with the same number already exists and concerns raw nested-residue defect factorization; this package isolates the path-length-dependent ancestor/descendant frontier issue.

## Result
For an F3 accumulator path of ell gates, the endpoint product expands modulo the stated gate and one-hot ideal into exactly 3^(ell-1) distinct frontier monomials, each of degree ell+1. An explicit legal ordinary-PC schedule derives the frontier from the quadratic gate equations, Boolean axioms and pairwise at-most-one axioms, multiplying each context one variable at a time. The schedule degree is at most ell+2.

For D=2 and ell=3, the frontier has degree 4=2D while this canonical schedule reaches degree 5=2D+1. For ell>=4, the frontier polynomial itself has degree >2D. This obstructs the canonical frontier-normalization route, not all possible qPC derivations.

## Verification
- Independent assignment checks: 9,828 across path lengths 1–6.
- Coefficient-wise raw-polynomial telescoping checks: 90 across all residues and gate positions for paths up to length 4.
- Unit tests: 5 passed.
- Frontier counts and degrees checked through path length 8.

The exact theorem, proof, scripts, tests and finite outputs are in this directory. The downloadable ZIP accompanying this conversation has SHA-256:
`685f7e75f46b40e828b6b65c1d771822bb642f13f9ae0f904479c50b81f20f1d`.

No global qPC lower bound, global 2D counterexample, Braun separated-space theorem, Lean proof, P=NP or P!=NP claim is made.
