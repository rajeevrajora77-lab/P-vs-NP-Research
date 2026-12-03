# Attempt 102 — Ancestor-gap path-frontier theorem

Work over F3. Let v0,...,v_ell be a path, with side node s_i at gate i. For every node w and residue a let z_(w,a) be its one-hot indicator. Assume the actual quadratic gate axiom in this encoding:
G_(i,c) = z_(v_(i-1),c) - sum_(b in F3) z_(v_i,b) z_(s_i,c-b) = 0.
Also assume Boolean idempotence and pairwise at-most-one axioms at each one-hot node.

For fixed c,d, set a0=c and a_ell=d. Define
F_(ell,c,d) = sum_(a1,...,a_(ell-1) in F3) z_(v_ell,d) product_(i=1)^ell z_(s_i,a_(i-1)-a_i).

THEOREM A. Modulo the gate, Boolean and one-hot ideal,
z_(v0,c) z_(v_ell,d) = F_(ell,c,d).

Proof. Let
P_i = sum_(a1,...,a_i) z_(v_i,a_i) z_(v_ell,d) product_(j=1)^i z_(s_j,a_(j-1)-a_j),
with P_0=z_(v0,c)z_(v_ell,d).
For every prefix (a1,...,a_(i-1)), multiply G_(i,a_(i-1)) by
M_(i,a)=z_(v_ell,d) product_(j=1)^(i-1) z_(s_j,a_(j-1)-a_j).
Summing these multiplied equations gives the exact raw-polynomial identity
P_(i-1)-P_i = sum_prefix M_(i,a) G_(i,a_(i-1)).
Summing i telescopes. In P_ell, pairwise at-most-one kills z_(v_ell,a_ell)z_(v_ell,d) for a_ell!=d, and Boolean idempotence reduces the a_ell=d square to z_(v_ell,d). The surviving terms are exactly F. QED.

THEOREM B. There are exactly 3^(ell-1) distinct monomials in F. The edge residue differences recover the internal residues successively from a0=c, so distinct internal tuples give distinct side-label tuples. Each monomial has one endpoint indicator and one indicator at each of ell distinct side nodes; it is squarefree of degree ell+1, with coefficient +1 in F3.

THEOREM C. The displayed derivation has ordinary-PC degree at most ell+2. Each context M has i variables. Multiply the quadratic gate axiom by those variables one at a time; the final multiplied line has degree i+2. The largest is ell+2. The endpoint one-hot reductions multiply degree-two at-most-one or Boolean axioms by ell side variables, also one at a time, with degree at most ell+2.

The linear one-hot equation follows from the positive clause polynomial
C=(z0+z1+z2)-(z0z1+z0z2+z1z2)+z0z1z2-1
and pairwise at-most-one axioms A_ab=z_a z_b=0: multiply A_01 by z_2 to derive T=z0z1z2=0 at degree 3, then
C+A_01+A_02+A_12-T=z0+z1+z2-1.
Thus the one-hot linear equation is a legal degree-3 consequence.

## Interpretation
For D=2:
- ell=2: frontier degree 3, schedule degree 4.
- ell=3: frontier degree 4=2D, schedule degree 5=2D+1.
- ell>=4: frontier degree ell+1>4=2D.

The path residual partition has ell singleton side blocks; each independently labelled block contributes one side indicator. This canonical frontier therefore retains degree ell+1. The proof-DAG augmentation is non-circular if the G_(i,c) are genuine gate axioms (or independently proved gate lemmas), but it does not lie in an already-existing degree-2D workspace whenever the displayed schedule exceeds 2D.

This is not a qPC lower bound: no impossibility result against alternative qPC derivations is proved. In particular, no proof is given that the ell=3 case requires degree 5. No bounded-width base CNF, base qPC lower bound, or explicit bare-accumulator refutation is supplied. Attempt 092's claimed unrestricted quotient-PC transfer bound <=2D+1 remains the best claimed general bound. The inherited bipartite LPS mod-3 Tseitin input remains conditional. No Braun separated-space claim is made; density and intersection hypotheses are not addressed. No Lean verification and no P=NP/P!=NP claim.
