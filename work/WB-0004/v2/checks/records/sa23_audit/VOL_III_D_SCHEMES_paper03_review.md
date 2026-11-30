# Paper III: expert and newcomer readings

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime. Date: 29 November 2026. Worker: sa23_audit.

Paper: papers/03_integer_valued/VOL_III_D_SCHEMES_03_integer_valued.tex.

Final reviewed TeX SHA-256: a312c96ae4b9ce6ad8f37a6ddd6a9de6cf91427ba8c5ea8607ccdd06122f8174.

## Review events and limits

Two complete readings were performed, first for mathematical errors and exact scope, then for explanation and definitions. They cover the full text, all thirteen labeled results, all proofs, credit, remaining scope, methods, and references. The first complete draft had 727 lines. The small final changes listed below were then checked against the final source and its SHA-256. These readings are targeted same-model checks after seeing the proofs; they are not statement-only re-proofs.

The separate worker's statement-only conductor proof has its own record. The root worker's exact computation is likewise separate. Its first run reported two universal symbolic identities, 4,096 finite-series evaluations and two non-integrality witnesses; that program/output are preserved with the suffix v1. The expanded final run reports three symbolic identities, 6,144 finite-series evaluations and two non-integrality witnesses. This reviewer did not run either computation. The present review relies on the universal algebraic arguments.

No mathematical gap was found in the arguments inspected. This is an outcome of the recorded checks, not a formal-verification or human-review claim.

## Expert reading

### Theorem A and its dependencies

The conductor-ring lemma is valid. Every element of V is a fraction of elements of R because pi^m V is contained in R. Finite residue makes V/J finite, and representatives together with 1 generate V over R. If r has valuation zero, multiplication by its class on the finite subring S is bijective; an approximate inverse modulo J becomes an exact inverse in R because J is an ideal of V. Thus R is local.

For any nonzero ideal H, choosing any nonzero a in H gives a finite submodule aJ, while H/aJ is a subset of the finite ring V/aJ. This proves Noetherianity without an unjustified descent assertion. A nonzero prime has finite domain quotient and is maximal. The maximal ideal is nonzero, and finite integral V/R together with integral closedness of V proves the normalization assertion.

The normalized Newton basis is a known result. The stated specialization is justified by Bhargava's primary printed ordering definition, Theorem 11 construction, and Theorem 14/Corollary 3 on page 118. A DVR has one nonzero prime, and the ordering product generates the factorial ideal. The basis is over V and belongs to Int(R,V); no degree-compatible R-basis of Int(R) is claimed.

The reduction lemma's kernel is exactly pi^m B. Polynomial denominators bound the congruence level on which reduction depends. The delta-digit argument is valid in equal and mixed characteristic: when v(x-y)=r>=1, the bracket in the difference formula is a unit and the valuation drops by one. The product indicators distinguish all residue classes. Powering an element congruent to 1 by successive residue-characteristic powers increases the valuation of its difference from 1; this uses the binomial theorem, not a false mixed-characteristic Frobenius formula. Finite sums lift every congruence function. The R-valued condition is precisely the inverse image of S in T.

The common-basis lemma uses genuine algebraic direct limits of finite function modules. Keeping the parent indicator and all but one child indicator gives an invertible integral basis change. Finite relations occur at a finite stage, so the union is independent. The lower bound q^(N-m) on class counts proves infinite rank. The same indicator family works over S and T and identifies the natural tensor map.

The arbitrary-index patching proof is valid. All matrices are column finite. Each entry lift preserves zero entries, so it defines an endomorphism of the same algebraic direct sum. The lifted off-diagonal blocks need not be invertible or mutual inverses: their triangular matrices are nevertheless invertible. The four-factor Whitehead identity has the right signs, and its lift trivializes the diagonal gluing. Therefore M_alpha has a free complement for every set I.

The patching identification of Int(R) uses the injectivity S->T and the exact preimage condition, not a mistaken exactness assertion for arbitrary tensor products. Kaplansky's theorem applies to arbitrary projective modules over a local ring. Finally, K tensor Int(R)=K[X] proves countably infinite rank directly.

### Complete-residue interpolation alternative

The additional proposition was checked independently of the delta construction. For a complete residue set modulo pi^N, each a has the same denominator valuation d_N, obtained by counting representatives at every valuation depth. If x lies in the a-class, each factor is 1 modulo pi. Otherwise, for the representative c of x, the numerator includes x-c with valuation at least N, while the other terms have the valuations at c. Its total valuation is at least N+d_N-v(c-a), which exceeds d_N because v(c-a)<N. Thus the Lagrange polynomial is integer valued and has the required zero-one residues. An exponent at least m and divisible by the finite unit-group order gives the required indicator modulo pi^m.

The argument needs no completeness of V and no coefficient field. It is an explicit second method, not an assertion that arbitrary continuous functions on R are polynomial reductions.

### Finite local normalization and analytic irreducibility

A finite local normalization of a one-dimensional Noetherian local domain is a Noetherian normal local domain of dimension one, hence a DVR by Stacks 00PD. Clearing denominators of a finite generating set gives a nonzero conductor. A finite residue field downstairs gives a finite residue field upstairs. Theorem A then applies.

If the residue field is infinite, the opened Elliott source explicitly recalls Int(D)=D[X]. Its Lagrange-interpolation content was also checked: n+1 elements with distinct residues have pairwise unit differences, so a degree-n integer-valued polynomial has coefficients in D. This case does not require any normalization hypothesis.

For domain completion, Stacks 032Y(4) gives finite normalization; EGA III4.3.6 gives its locality, with the correction handled in Paper II. The earlier source's alternative proof by a finite algebra over a complete local ring was also followed. The two explicit Elliott rings are complete because their power-series coefficient conditions are closed and the indicated maximal-ideal powers agree with the restricted valuation topology.

### Biring consequence

The hypotheses of Elliott's cited biring theorem are satisfied. Freeness gives the canonical tensor isomorphisms by the opened author restatement on page 15 before Proposition 5.4 of arXiv:1109.3921v1. These also follow by the finite basis-expansion argument recorded in the subject audit. Free tensor powers are torsion free, including the powers through four variables used by the full co-operation proof. Elliott 2010, Theorem 4 and Corollary 5, consequently apply.

The full relevant proof in arXiv:1109.3848v1, Theorem 3.1 and Corollary 3.2, was read. The current statement correctly asks for compatibility with D[X]. It does not adopt the overly broad tensor-isomorphism equivalence stated in the introduction of Jiang et al.'s preprint.

### Two original witnesses

In the residue-extension ring, writing the constant coefficient of q_0(x) as alpha+beta omega gives the constants beta and alpha for h_2(x) and h_1(x), respectively. Both therefore lie in D, and the characteristic-two identity has the displayed coefficients. Evaluation at omega t gives the non-integrality of q_0.

In the cusp, q_0(x)=u+t^2u^2 has linear coefficient u_1. The quotient (q_0+q_0^2)/t is integral with constant coefficient u_1. For either e=2 or e=4, its e-th power lies in F2+t^e V and has the same constant coefficient. Adding t h_2 cancels the forbidden linear coefficient. The two t^3h_2 terms cancel in the polynomial identity, and q_0(t^3)=t+t^4 proves non-integrality. These arguments apply to all power series.

### Two branches over an infinite field

The new proposition is valid over every infinite field k. The quotient U/J is k x k, and D/J is its diagonal copy. Every element of U can be adjusted by a+bt to land in J, so U=D+Dt. This proof does not require the false assertion that every denominator has equal residues at 0 and 1 over an arbitrary k.

Elements with nonzero diagonal residue have inverse with the inverse diagonal residue, so D is local with maximal ideal J. For 0!=a in a nonzero ideal H, the module aJ is finite and U/aJ is finite dimensional over k. The subspace H/aJ is therefore finite dimensional, proving that every H is finitely generated. The same quotient argument makes every nonzero prime maximal. Finite integral U/D, equal fraction fields and normality of U prove that U is the normalization, with exactly two maximal ideals.

Its residue field is k, hence Int(D)=D[X]. This refutes a branch-count classification without asserting a classification in the finite-residue case. The relation with Ma's construction is correctly described as the same two-point pullback over a different residue field.

## Newcomer reading

The first page explains the conjectures before stating the theorem, names the two rings, and tells the reader what freeness changes. The current theorem order is effective: conductor theorem, finite local normalization, analytic consequence, then operations. The proof overview accurately anticipates every substantial step.

The distinction between an abstract free module and a regular basis is made before the technical proof and repeated where the Newton basis is used. Definitions of the congruence functions, algebraic direct sums and column-finite matrices prevent the common completion and infinite-matrix ambiguities.

The main missing definition was Int(R,V), which initially appeared before it was explicitly explained. An explicit set-theoretic definition was requested and added to the final source. The finite-function-ring sentence in the scope discussion was also narrowed to the finite-residue-field case, matching the preceding proof.

The biring explanation is appropriate for the intended commutative-algebra audience: it describes the represented functor and the roles of f(X+Y) and f(XY), while exact existence and uniqueness remain attributed to Elliott. The two examples provide direct consequences without making the reader extract them from patching.

The explanatory reading found no need to reorder the proof or introduce a further result.

## Final corrections and verification

The following corrections were sent to the main worker and verified in the final source:

1. Define Int(R,V) explicitly.
2. Qualify finite function rings by the finite-residue-field case.
3. Cite Hexagon 2611.00937v2 with its exact version URL and year; omit the ambiguous day because the page header and version history differ.
4. Remove the self-certifying no-remaining-gap sentence. The final scope section now states only what the proof does and does not establish.

The method section accurately separates historical Claude checks, the current same-model statement-only proof, targeted readings, and computation. Historical effort settings come from the public record; the present GPT effort setting is explicitly unavailable rather than guessed.

The finalized 13-label integration preserves scope distinctions. In particular, the old analytic biring result is a proper special case of the new finite-normalization result, which additionally states the known plethory extension; the common-basis conclusion is an explicit strengthening of the older function-module statement; the source examples have no existing IDs among the nine Hexagon ledger entries; and the finite-I projectivity clause alone is a special case of Stacks 0D2J.

## Targeted final additions and cross-run comparison

After the first final candidate, with hash d33f537d721f1593d71e9e9a80458dd97bcf52766bed24869fb21a9ad6999c7e, exact ledger lookup identified the combined proposition E:POLISH_TOPOLOGY_PERIODS:prop:elliott-explicit-witnesses. Its whole indexed statement was read. The residue-extension formulas are identical after alpha=omega and 1+omega=omega^2. Its cusp formula is the e=2 instance: expanding it gives (f^4+t^4 f^2)/t^10, where f=X^2+X. The final paper now includes both e=2 and the Hexagon e=4 case. Their degrees in X are respectively 8 and 16. The complete revised statement and proof were read and checked.

The full indexed theorem E:POLISH_TOPOLOGY_PERIODS:thm:int-analytic-free was also read. It contains tensor, plethory, rank and infinite-residue clauses beyond the original Hexagon analytic corollary. The inherited whole-statement same link is therefore not adopted. The final paper's separate results and proofs cover these clauses, with the existing combined identity preserved.

The final operations corollary adds Elliott's known unique plethory extension. Proposition 13 of Elliott (2010), printed page 57, assumes a domain and an already compatible biring; it imposes no new flatness assumption at that stage. The exact statement and the full-source counterpart, arXiv:1109.3848v1 Proposition 4.1, page 12, TeX lines 404–418, were re-opened and matched. Its application in the revised paper is correct. The source's omitted routine co-operation computation is not represented as independently or formally verified here.

These additions were reviewed as targeted follow-ups to the two complete readings, not relabeled as another blind proof. The final source hash above was recomputed locally. All thirteen converted units were then read in full, with standing hypotheses and notation made explicit; their separate conversion record is records/VOL_III_D_SCHEMES_03_units_and_mappings.md.
