# Integer-valued polynomials over a conductor subring of a DVR

## Independence, scope, and result

Date: 29 November 2026. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; a separate effort setting is not exposed.

This is a statement-only re-proof. Before developing this argument I had not read Hexagon2611.00937, its fetched proof, or the earlier SA23 integer-valued-polynomial proof. The supplied input was exactly the theorem below. The proof route was reported to the coordinating worker before the only background lookup. That lookup concerned Kaplansky's theorem on arbitrary projective modules over local rings, not integer-valued polynomials. No original proof of the supplied theorem was encountered. This is a same-model mathematical check, not evidence of novelty or priority.

**Outcome: the supplied theorem is proved.** No principal characteristic ideals, degree-compatible R-basis, completeness of V, or integrally closedness of R is assumed. The final R-basis is obtained from projectivity over a local ring; the argument does not assert that one can choose one basis element of each polynomial degree.

## The theorem received

Let V be a discrete valuation ring, let pi be a uniformizer, and suppose its residue field has finite cardinality q. Let R be a unital subring of V for which

\[
C=\pi^mV\subseteq R
\qquad (m\geq1).
\]

Then R is a one-dimensional Noetherian local domain, its fraction field is K = Frac(V), and

\[
\operatorname{Int}(R)=\{f\in K[X]:f(R)\subseteq R\}
\]

is a free R-module of countably infinite rank.

## 1. The elementary structure of R

Put T = V/C and S = R/C, so S is a unital subring of the finite ring T. As rings,

\[
R=V\times_T S.
\tag{1}
\]

There are only finitely many cosets of C in V. Choose representatives and include 1 among a finite set of R-module generators. Every element of V is one of these representatives plus an element of C, and C is contained in R. Thus V is a finite R-module. Multiplication by pi^m identifies V with C as R-modules, so C is finite as well.

If r is in R and has valuation zero, multiplication by its residue is injective on S, because that residue is a unit of T. Finiteness of S makes this multiplication surjective. Consequently there is s in R with 1-rs in C. Since r^{-1} belongs to V,

\[
r^{-1}=s+(1-rs)r^{-1}\in R.
\]

An element of positive valuation cannot be a unit in R. Hence R is local, with maximal ideal R intersect pi V. This ideal is nonzero because it contains pi^m.

For Noetherianity, let J be a nonzero ideal and choose nonzero a in J. Then aC is a finite R-module contained in J. The ring R/aC is finite: if v(a)=d, then aC=pi^{m+d}V and R/aC embeds in V/pi^{m+d}V. Therefore J/aC is finite, and finitely many lifts of its elements, together with generators of aC, generate J. The zero ideal is also finitely generated. Thus every ideal of R is finitely generated.

Every nonzero prime of R contains some nonzero a and hence aC. Its quotient is a domain which is a quotient of the finite ring R/aC, so it is a field. Every nonzero prime is therefore the unique maximal ideal. As R is a domain and its maximal ideal is nonzero, its dimension is one.

Finally, for v in V,

\[
v=\frac{\pi^m v}{\pi^m}\in\operatorname{Frac}(R).
\]

Thus Frac(R)=Frac(V)=K.

## 2. A free V-module of V-valued polynomials

Set

\[
F=\operatorname{Int}(R,V)=\{f\in K[X]:f(R)\subseteq V\}.
\]

The set R is infinite, since it contains C. Choose a_0 in R. Having chosen distinct a_0,...,a_{n-1}, choose a_n in R minimizing the nonnegative integer

\[
v\left(\prod_{i<n}(a-a_i)\right)
\]

among a not equal to an earlier point. A finite minimum exists: some such a exists and gives finite valuation, and the values are nonnegative integers. Define

\[
B_0=1,\qquad
B_n(X)=\frac{\prod_{i<n}(X-a_i)}{\prod_{i<n}(a_n-a_i)}.
\tag{2}
\]

The minimizing property gives B_n(R) contained in V. Also B_n(a_j)=0 for j<n and B_n(a_n)=1. For any f in F, subtract successively f(a_0)B_0 and then the value at a_1 times B_1, and so on. At every stage the remaining polynomial is V-valued on R, so each coefficient obtained this way is in V. When the polynomial degree is exhausted the remainder is zero. Since B_n has degree n, uniqueness also follows. Consequently

\[
F=\bigoplus_{n\geq0}VB_n.
\tag{3}
\]

This is a basis over V only. Nothing here claims that the B_n are R-valued.

## 3. Reduction of F is the full module of locally constant functions

Let V-hat be the pi-adic completion of V. It is compact because all quotients V/pi^nV are finite. Let

\[
\Omega=\{x\in\widehat V:x\bmod C\in S\}.
\]

Here C in the completed ring means pi^m V-hat; the quotient is canonically T. The set Omega is a nonempty clopen subset of V-hat. It is the closure of R: every allowed class modulo pi^m has a representative in R, and R contains pi^mV. We use this concrete closure and do not need to identify a separate adic completion of R.

Every f in F extends continuously as a polynomial to Omega, with values in V-hat, since its values on the dense subset R are in V and V-hat is closed in its fraction field. Reduction defines a V-linear map

\[
\rho:F\longrightarrow C_{\mathrm{lc}}(\Omega,T),
\tag{4}
\]

where the target consists of locally constant functions, and V acts through T. Its kernel is exactly pi^mF: the condition that all values on R lie in pi^mV is equivalent to pi^{-m}f belonging to F.

We prove surjectivity by explicit polynomials. For n at least one, choose a complete set A_n in V of representatives modulo pi^n. For each a in A_n define

\[
L_a(X)=\prod_{b\in A_n\setminus\{a\}}\frac{X-b}{a-b}.
\tag{5}
\]

The denominator valuation is independent of a. Indeed, the number of b different from a with v(a-b) at least j is q^{n-j}-1 for 1 <= j < n. Denote the resulting total valuation by D_n.

For x in V-hat choose the representative c in A_n with x congruent to c modulo pi^n. If c=a, each factor in (5) is congruent to 1 modulo pi, so L_a(x) is congruent to 1 modulo pi. If c differs from a, the numerator valuation is at least

\[
n+D_n-v(c-a)\geq D_n+1.
\]

Thus L_a(x) is in pi V-hat. In particular every L_a is integer-valued on all of V and, modulo pi, is the indicator of the residue class of a modulo pi^n.

Choose an integer N at least m and divisible by the order of the finite group T^times. Then L_a(x)^N is congruent to 1 modulo pi^m on the class of a, and to zero elsewhere. The first assertion uses the unit group of T; the second uses N >= m.

Any locally constant T-valued function on Omega extends by zero to V-hat because Omega is clopen. Compactness implies that this extension is constant on cosets modulo pi^n for some n. Take the sum of L_a^N with coefficients in V lifting its finitely many values in T. This polynomial is integer-valued on V and reduces to the chosen function. Therefore (4) is surjective, and

\[
F/\pi^mF\simeq C_{\mathrm{lc}}(\Omega,T).
\tag{6}
\]

The original R-valued module is exactly

\[
\operatorname{Int}(R)
 =\rho^{-1}\bigl(C_{\mathrm{lc}}(\Omega,S)\bigr).
\tag{7}
\]

Indeed, R is precisely the inverse image of S in V. Values in S on the dense subset R force values in S on Omega, since S is a closed subset of the finite discrete ring T. The converse follows by evaluating on R.

## 4. A simultaneous basis for the function modules

Partition Omega by its nonempty residue classes modulo pi^n, starting with the one-cell partition at level zero. Each finite partition refines its predecessor. When a cell splits into d nonempty children, retain the indicator of the parent and adjoin the indicators of d-1 of its children. The indicator of the omitted child is the parent indicator minus the sum of the newly adjoined indicators.

Starting from the constant function 1, this procedure produces a countable family H of indicator functions. For every commutative coefficient ring E, the same family is an E-basis of C_lc(Omega,E). At a finite stage this follows from the displayed integral change of basis between parent-and-children indicators and all child indicators. Every locally constant function occurs at a finite stage by compactness. Linear independence of a finite subset is checked at a stage containing it.

The family is infinite because Omega contains a complete residue ball modulo pi^m, which has arbitrarily fine nontrivial finite partitions. Hence H can be indexed by the nonnegative integers. In particular,

\[
C_{\mathrm{lc}}(\Omega,S)\simeq S^{(\mathbb N)},
\qquad
C_{\mathrm{lc}}(\Omega,T)\simeq T^{(\mathbb N)},
\tag{8}
\]

and these identifications are compatible with the inclusion S into T. Parentheses denote an algebraic direct sum, so each vector has finite support.

## 5. An explicit patching argument gives projectivity

Use the basis B_n to identify F with V^(N). Its reduction, followed by (6), and the indicator basis H give two bases of C_lc(Omega,T). Their change of coordinates is an automorphism

\[
P:T^{(\mathbb N)}\longrightarrow T^{(\mathbb N)}.
\]

Both P and P^{-1} have column-finite matrices because they are endomorphisms of an algebraic direct sum. With a consistent choice of direction, (7) becomes the R-module

\[
M(P)=\{(v,s)\in V^{(\mathbb N)}\oplus S^{(\mathbb N)}:
\overline v=P\overline s\}.
\tag{9}
\]

The projection onto F identifies M(P) with Int(R); injectivity uses that S embeds in T.

For completeness, we establish the required projectivity without invoking an infinite-rank patching theorem. Let E_{12}(A) and E_{21}(B) denote the upper and lower unipotent two-by-two block automorphisms with off-diagonal blocks A and B. For any automorphism P,

\[
\begin{pmatrix}P&0\\0&P^{-1}\end{pmatrix}
=
E_{12}(P)E_{21}(-P^{-1})E_{12}(P)
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{10}
\]

This is checked by block multiplication. Lift the entries of the column-finite matrices P and P^{-1} arbitrarily from T to V, preserving their finite supports in each column. Each lifted unipotent block remains invertible, irrespective of whether its off-diagonal block is invertible. The constant final block is invertible as well. Their product is therefore an automorphism U of V^(N) direct-sum V^(N) reducing to diag(P,P^{-1}). This argument uses only finitely many block multiplications; no infinite product is used.

Now

\[
M(P)\oplus M(P^{-1})\simeq M\bigl(\operatorname{diag}(P,P^{-1})\bigr).
\]

Changing the V-coordinate by U^{-1} identifies the latter with M(1). By (1), coordinate by coordinate,

\[
M(1)\simeq R^{(\mathbb N\sqcup\mathbb N)}.
\tag{11}
\]

Finite support is preserved in all these maps. Therefore Int(R) is a direct summand of a countably generated free R-module. It is projective and countably generated.

## 6. Freeness and the rank

Kaplansky's theorem, in the form of the Stacks Project, Tag 0593, states that a projective module over a local ring is free without a finite-generation hypothesis. Section 1 proved that R is local, and Section 5 proved projectivity. Hence Int(R) is R-free.

Its rank is countably infinite. Indeed, R[X] is contained in Int(R), which is contained in K[X], and localization gives

\[
K\otimes_R\operatorname{Int}(R)=K[X].
\]

The right side has countably infinite K-dimension. This completes the proof.

## Background-use and contamination log

The proof through projectivity was developed before the lookup. The sole background search was the literal query `site.stacks.math.columbia.edu projective module local ring free Kaplansky`, made on 29 November 2026 at approximately 16:07 UTC. It returned general projective-module sources. No integer-valued-polynomial source or proof of the supplied theorem appeared in the material used.

The complete statement and proof of Stacks Tag 0593 were read, together with its countable-generation ingredients Tags 0591 and 0592. The local pinned source read was `source/stacks/source/algebra.tex`, the entire section `section-projective-local-ring`. The online pages opened were:

- https://stacks.math.columbia.edu/tag/0593
- https://stacks.math.columbia.edu/tag/0591
- https://stacks.math.columbia.edu/tag/0592

The proof only needs the countably generated case, so the uncountable decomposition theorem behind Tag 0590 is not used. Tags 0591 and 0592 give the needed case directly. These known results are cited, not presented as new or independently re-proved here.

**Reference.** The Stacks Project Authors. (2026). *The Stacks Project*, Tags 0591–0593. https://stacks.math.columbia.edu/tag/0593

## Limitations of the check

The proof establishes the supplied statement and does not determine its historical novelty, compare it with the unread Hexagon note, or identify an R-basis compatible with degrees. It leaves no mathematical blocking gate for the supplied statement. Independent source attribution and comparison remain separate tasks.
