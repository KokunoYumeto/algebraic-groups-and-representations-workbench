# Audit of Hexagon 2611.00937v2

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime. These are targeted checks after reading the public note and its proofs, not blind re-proofs. The main worker's separate independent check retains its own provenance. No computer algebra, finite-series program, or formal proof assistant was used for the checks recorded here.

## Outcome and changes required

The eight numbered mathematical statements, their complete arguments, and the two explicit examples check in their stated scope. Together with the abbreviated board claim, these account for all nine existing Hexagon ledger entries. The two examples have no individual example IDs among those nine entries. Subsequent full-ledger comparison located a combined Polish witness proposition with an identical residue-extension clause and a lower-power cusp clause; that combined identity is preserved separately, as recorded below.

The following stronger formulation is proved by the same argument:

> Let \(D\) be a one-dimensional Noetherian local domain. If its normalization in its fraction field is finite as a \(D\)-module and is local, then \(\operatorname{Int}(D)\) is a free \(D\)-module of countably infinite rank.

The finite-residue case is the conductor theorem; the infinite-residue case is Lagrange interpolation. Analytic irreducibility supplies a corollary. The proof does not classify rings with several normalization branches.

Required corrections:

1. Preserve the finite-residue hypothesis in the conductor theorem. The board item s20 omits it in shorthand. Record the qualification before identifying its content with the theorem.
2. Remove assertions that branch count decides flatness or biring existence. A finite local normalization gives freeness; the particular two-branch ring of Ma and Jiang et al. fails flatness and has no compatible biring.
3. Credit the Newton basis to Bhargava (1997, Theorem 14 and Corollary 3, p. 118), the free-to-tensor implication to Elliott, and the biring consequence to Elliott (2010, Theorem 4, p. 54; Corollary 5, p. 55).
4. Credit Elliott's 26 December 2013 MathOverflow update for the earlier announcement of cusp-ring freeness. It does not contain a proof of the general conductor theorem.
5. Do not mark Elliott (2007) as source-opened. His own explicit restatement in arXiv:1109.3921v1, p. 15, was opened and matched; another occurrence is on p. 16.
6. Use the full biring definition. Jiang et al.'s introductory equivalence with all tensor maps being isomorphisms is stronger than the opened Elliott criterion. Their actual nonexistence proof uses only the valid necessary weak-compositeness condition.
7. No priority assertion follows from the finite search.

## Source and notation

The complete 492-line public source was read: work/fetched/hexagon_2611_00937v2.tex, from <https://hexagonmath.org/2611.00937v2>. The page states that v2 adds the Elliott announcement credit without changing the mathematics.

Let \(V\) be a DVR with uniformizer \(\pi\), fraction field \(K\), and finite residue field of size \(Q\). Let \(R\subseteq V\) be a unital subring containing \(J=\pi^mV\), \(m\geq1\). Write
\[
\bar D=V/J,\quad R_0=R/J,\quad
B=\operatorname{Int}(R,V),\quad A=\operatorname{Int}(R).
\]
The notation \(\operatorname{Fn}(R,T)\) means functions factoring through one of the finite sets \(E_N=\operatorname{im}(R\to V/\pi^NV)\). It does not mean arbitrary pointwise locally constant functions on the possibly noncomplete set \(R\).

## 1. Ring structure: Lemma 4

Statement lines 199–202; proof 204–220.

The full claim is that \(R\) is a one-dimensional Noetherian local domain, \(\operatorname{Frac}(R)=K\), and \(V\) is its finite normalization.

Every \(v\in V\) is \((\pi^mv)/\pi^m\), so the fraction fields agree. If \(x\in R\) has valuation zero, multiplication by its image on the finite ring \(R_0\subseteq\bar D\) is injective and hence surjective. Thus \(xy=1+j\) for \(y\in R\), \(j\in J\). Since \((1+j)^{-1}-1\in J\subset R\), the inverse of \(x\) lies in \(R\). Positive-valuation elements therefore form its unique maximal ideal.

Representatives for \(V/J\), together with 1, generate \(V\) over \(R\). For a nonzero ideal \(H\subset R\), choose \(h\in H\) with least valuation. Then \(hJ\subseteq H\subseteq hV\). The first module is finite, and \(hV/hJ\cong V/J\) is a finite set. Thus \(H\) is finite. A nonzero prime contains such an \(hJ\), so its quotient is finite and it is maximal. Since \(\pi^m\) is a nonzero nonunit, the dimension is one. Finiteness makes \(V/R\) integral, and integral closedness of \(V\) proves the normalization assertion.

All steps check. The whole compound statement is not a single opened Stacks unit. Finiteness of the residue field is used in the finite-ring and finite-quotient arguments; no arbitrary-residue subring theorem is certified.

## 2. Newton basis: Lemma 5

Statement 222–225; proof 227–233.

Choose distinct \(a_n\in R\) recursively minimizing \(v(\prod_{i<n}(a-a_i))\). The minimum exists because \(R\) is infinite and valuations are nonnegative integers. Set
\[
d_n=\prod_{i<n}(a_n-a_i),\qquad
b_n(X)=\frac{\prod_{i<n}(X-a_i)}{d_n}.
\]
Minimality gives \(b_n(R)\subseteq V\); triangular evaluations give \(b_n(a_n)=1\), \(b_n(a_i)=0\) for \(i<n\). The \(b_n\) form a \(K\)-basis of \(K[X]\). Successive evaluations of a finite basis expansion show that \(f\in B\) has every coefficient in \(V\). Hence \(B=\bigoplus_{n\geq0}Vb_n\).

This is known in a stronger scope: any infinite subset of any DVR, with no finite-residue assumption. Bhargava's ordering definition is on p. 103. His Theorem 14 and Corollary 3, p. 118, together with Theorem 11's construction on pp. 116–117, specialize to the displayed formula. The DVR has only one nonzero prime, and its factorial ideal \(\nu_n(R)\) is generated by \(d_n\). Cite this exact result; do not present a new basis theorem or retain a wholesale reproof where the citation suffices.

## 3. Congruence functions: Lemma 6

Statement 243–249; proof 251–290.

Evaluation gives
\[
B/JB\simeq\operatorname{Fn}(R,\bar D),\qquad
A/JB\simeq\operatorname{Fn}(R,R_0),
\]
with \(A\) the inverse image of the second subring.

For a polynomial \(f\in B\), its finitely many coefficient denominators give a level \(N\) on which reduction modulo \(\pi^m\) depends. The kernel is exactly \(f=\pi^mg\), \(g\in B\). This also proves \(JB=\pi^mB\subset A\).

For surjectivity, \(\delta(X)=(X^Q-X)/\pi\) maps \(V\) into \(V\). If \(v(x-y)=r\geq1\), then \(v(\delta(x)-\delta(y))=r-1\): the quotient of \(x^Q-y^Q\) by \(x-y\) reduces to \(Q\bar x^{Q-1}=0\), and subtracting 1 leaves a unit. The residues of \(x,\delta x,\ldots,\delta^{N-1}x\) therefore distinguish classes modulo \(\pi^N\).

For a class represented by \(c\), the product
\[
H_c(X)=\prod_{j=0}^{N-1}
\left(1-(\delta^j(X)-\delta^j(c))^{Q-1}\right)
\]
is its indicator modulo \(\pi\). Its \(Q^m\)-th power is an indicator modulo \(\pi^m\). The zero case multiplies valuation by \(Q^m\); in the one case the binomial theorem and \(Q\in(\pi)\) increase the valuation of the difference from 1 at every iteration. This is valid in mixed characteristic; it is not an application of a false mixed-characteristic Frobenius identity.

Linear combinations of these indicators lift every finite congruence function. If its values are in \(R_0\), the lift has values in \(R\), since \(R\) is the inverse image of \(R_0\) in \(V\). Completeness, compactness, and an extension theorem for continuous functions are not needed. No newness claim is made.

## 4. Free function modules: Lemma 7

Statement 292–295; proof 297–303.

Pullback along \(E_{N+1}\to E_N\) embeds \(T^{E_N}\) in \(T^{E_{N+1}}\). Choose one child of each parent. Restriction to these choices splits the map, and its kernel is free on the remaining child coordinates. The union is consequently a countable direct sum of finite free modules.

The rank is infinite because \(R\supseteq\pi^mV\), so \(|E_N|\geq Q^{N-m}\) for \(N\geq m\). The choices work for both coefficient rings. Tensor product commutes with the directed union, yielding
\[
\operatorname{Fn}(R,R_0)\otimes_{R_0}\bar D
\simeq\operatorname{Fn}(R,\bar D).
\]
The same argument works for any sequence of nested finite partitions of unbounded cardinalities and any nonzero coefficient ring. Only the displayed conductor form is needed. No exact whole-statement Stacks match was found.

## 5. Arbitrary direct-sum patching: Lemma 8

Statement 307–314; proof 316–331.

Let \(V\to\bar D\leftarrow R_0\) be ring maps with \(V\to\bar D\) surjective, and \(R=V\times_{\bar D}R_0\). For any set \(I\) and automorphism \(\alpha\) of \(\bar D^{(I)}\), put
\[
M_\alpha=\{(b,c)\in V^{(I)}\oplus R_0^{(I)}:\bar b=\alpha(\bar c)\}.
\]
Then \(M_\alpha\oplus M_{\alpha^{-1}}\simeq R^{(I\sqcup I)}\).

The source's four-factor block identity and signs are correct. Matrices acting on direct sums are column finite. Lift the entries of \(\alpha\) and \(\alpha^{-1}\) to \(V\), lifting zero to zero. The lifts need not be inverse or invertible; the triangular block factors remain invertible. Their product \(\Gamma\) reduces to \(\operatorname{diag}(\alpha,\alpha^{-1})\). Applying \(\Gamma^{-1}\) to the \(V\)-coordinates trivializes the gluing.

This proves projectivity for arbitrary \(I\). It does not permit unrestricted products. Stacks 0D2J gives finite projective gluing with possibly nonfree inputs. The finite-\(I\) projectivity clause here is a special case. The full arbitrary-\(I\) stable-isomorphism statement is neither the same as 0D2J nor a generalization of its whole equivalence. Retain the short proof for this precise infinite-rank form.

## 6. Main conductor theorem

Statement 77–82; proof 333–349.

The square is \(R=V\times_{\bar D}R_0\). The two modules \(B\) and \(C=A/JB\) are free on countably infinite sets over \(V\) and \(R_0\); their reductions are isomorphic. Choose bases indexed by the same countable set \(I\). The reduction isomorphism is an automorphism \(\alpha\) of \(\bar D^{(I)}\), and the preimage description identifies \(A\) with \(M_\alpha\). Lemma 8 gives projectivity. Locality of \(R\) and Kaplansky's theorem, also Stacks 0593, give freeness without a finite-generation assumption.

The rank is countable because patching makes \(A\) a summand of a countably generated free module, and it is infinite because \(K\otimes_R A=K[X]\). Each arrow checks. Nothing proves a regular basis for \(A\): the chosen bases need not respect polynomial degree.

## 7. Stronger finite-normalization theorem and analytic corollary

Let \(V\) be the finite local normalization of a one-dimensional Noetherian local domain \(D\). It is a one-dimensional normal Noetherian local domain, hence a DVR. Clearing the denominators of finite \(D\)-module generators gives a nonzero conductor, hence \(\pi^mV\subseteq D\) for some \(m\geq1\).

If \(D\)'s residue field is finite, \(V\)'s is a finite extension and the conductor theorem applies. If it is infinite, any degree-\(n\) polynomial in \(\operatorname{Int}(D)\) can be interpolated at \(n+1\) elements having distinct residues. Pairwise differences are units, so Lagrange interpolation puts the polynomial in \(D[X]\). Thus \(\operatorname{Int}(D)=D[X]\), independently of normalization.

The published analytic corollary is 84–88, with proof 353–383. If \(\widehat D\) is a domain, Stacks 032Y(4) supplies finite normalization. Tensoring \(V\subseteq K\) with the faithfully flat completion embeds \(V\otimes_D\widehat D\) into a localization of the domain \(\widehat D\). A finite algebra over a complete local ring is a product of complete local factors, so it can have only one factor here; \(V\) is local. The exact EGA finite-algebra decomposition citation is handled by the EGA worker.

This does not settle infinite normalization or zero conductor. A claim that these cases are currently open would require its own current literature evidence; the proof only warrants saying that this paper does not settle them.

## 8. Tensor products and biring

Corollary statement 90–94. Elliott arXiv:1109.3921v1, p. 15, before Proposition 5.4, states that free \(\operatorname{Int}(D)\) makes every canonical tensor map to \(\operatorname{Int}(D^X)\) an isomorphism, for any variable set. The source explicitly credits his 2007 Propositions 6.8(a), 6.10(d). The 2007 full text was not accessed.

An internal check is short. A \(D\)-basis \(b_i\) becomes a \(K\)-basis of \(K[X]\). Expand \(f(X,Y)\) as a finite sum \(\sum_i b_i(X)g_i(Y)\). If \(f\) is integer valued on \(D^2\), specializing \(Y=y\) and uniqueness of basis coefficients give \(g_i(y)\in D\). Thus \(g_i\in\operatorname{Int}(D)\); independence after extension to \(K\) gives injectivity. Induction and finite variable support prove the general case. This verifies the implication, without falsely recording an opened 2007 proof.

Elliott (2010), Theorem 4 and Corollary 5, then give the unique compatible biring. The full relevant proof was also read in arXiv:1109.3848v1, Theorem 3.1, pp. 9–10, and Corollary 3.2, p. 10, and matched to its TeX. Tensor powers through four variables are required torsion-free for checking the co-operation diagrams inside polynomial rings over \(K\); freeness supplies this.

The optional plethory consequence is already Elliott (2010), Proposition 13, p. 57, and arXiv:1109.3848v1, Proposition 4.1, p. 12. It is not a new result of this work. The review of that latter proposition is source inspection, not an independent check of all omitted co-operation computations.

## 9. Two explicit examples

### Residue-field extension ring

Source 390–407. Let \(V=\mathbf F_4[[t]]\), \(D=\mathbf F_2+tV\), \(\omega^2+\omega+1=0\), and
\[
q=(X^2+X)/t,\qquad h_2=q+q^2,\qquad h_1=q+\omega h_2.
\]
For \(x=a+tv\), \(q(x)=v+tv^2\). If its constant term is \(\alpha+\beta\omega\), then those of \(h_2(x)\), \(h_1(x)\) are \(\beta,\alpha\in\mathbf F_2\). Hence \(h_i\in\operatorname{Int}(D)\), and
\[
X^2+X=t h_1+\omega t h_2\in M\operatorname{Int}(D).
\]
Meanwhile \(q(\omega t)=\omega+\omega^2t\notin D\). Identity, membership, and nonmembership are checked exactly.

### Cusp ring

Source 409–425. Let \(V=\mathbf F_2[[t]]\), \(D=\mathbf F_2+t^2V\), and
\[
q=(X^2+X)/t^2,\quad h_2=((q+q^2)/t)^4,\quad h_1=q+t h_2.
\]
For \(x=a+t^2v\), \(q(x)=v+t^2v^2=v_0+v_1t+O(t^2)\). Therefore \((q(x)+q(x)^2)/t\in V\) has constant term \(v_1\); its fourth power lies in \(\mathbf F_2+t^4V\). Adding \(t h_2(x)\) cancels the degree-one term, so both \(h_i\) take values in \(D\). The exact identity
\[
X^2+X=t^2h_1+t^3h_2\in M\operatorname{Int}(D)
\]
holds, while \(q(t^3)=t+t^4\notin D\).

These arguments prove the full power-series statements. No finite truncation is treated as a proof, and no unperformed source-program rerun is claimed. The identities refute Elliott's proposed witnesses in Conjectures 2.15 and 2.17; freeness also refutes their nonflatness conclusions and Conjecture 2.10.

## 10. Recent negative examples

Ma (2026), arXiv:2604.05922v2, Theorem 1.1 and Proposition 4.1, uses \(D=\mathbf F_2+t(t+1)T\), where \(T\) is \(\mathbf F_2[t]\) localized away from \((t)\cup(t+1)\). The complete TeX proof was read. Its two-branch obstruction and the application of Elliott's Proposition 2.13 check.

Jiang et al. (2026), arXiv:2605.25259v2, Theorem 3.4, pp. 7–8, uses the same ring. The entire §3.4 TeX proof was read. Its polynomial \(g=q^2+q\), \(q=(X^2+X)/(t(t+1))\), satisfies \(g(XY)\notin\operatorname{im}\theta_2\); the rectangular-difference obstruction checks. Only the necessary weak-compositeness implication is used.

These are preprints at the versions inspected; no journal-publication claim is made. Their conclusions concern a particular two-branch ring, not a classification. The broader statement that branch count alone decides flatness is false without a residue-field restriction: over any infinite field, the analogous two-point pullback has infinite residue field and hence \(\operatorname{Int}(D)=D[X]\).

## 11. Exact Stacks decisions

Complete statements and indicated proofs were read in the attached snapshot a04446e:

| Tag | Role and locator | Decision |
|---|---|---|
| 0593 | Projective over local is free; algebra.tex 20682–20693. | Known dependency, not the whole conductor theorem. |
| 032Y | Analytically unramified local rings, clause (4); algebra.tex 45807–45887. | Analytic-domain normalization finiteness is a special case of this clause. |
| 07RU | Module pullbacks and recovery of base changes; more-algebra.tex 643–715. | General setup; not projectivity. |
| 0D2I | Flat-module gluing; more-algebra.tex 806–889. | Gives flatness for the free inputs; not projectivity by itself. |
| 0D2J | Finite projective gluing equivalence; more-algebra.tex 891–940. | Finite-\(I\) projectivity clause is a special case; not the whole infinite stable-isomorphism lemma. |

Relevant searches for integer-valued polynomials, birings, plethories, and P-orderings found no attached algebra-chapter unit asserting the conductor theorem or its function-space lemmas. Their full-statement relation is recorded as none, with algebra or more-algebra proposed as the chapter. This is a comparison with the snapshot, not a novelty claim.

## Check boundary

The positive proof is complete after the exact Newton-basis and projective-over-local inputs. The biring corollary uses the specified opened Elliott statements. The examples were checked algebraically by hand. No inherited model check is relabeled as a current check; no source inspection is relabeled as a blind proof.

## Subsequent exact cross-run comparison

The complete indexed statement E:POLISH_TOPOLOGY_PERIODS:prop:elliott-explicit-witnesses was read in the supplied ledger, S08_sweep_3_Grothendieck_s_questions_Polish_runs.tex, lines 38443–38484. It combines both rings in one proposition. Its residue pair agrees with the Hexagon pair after alpha=omega. Its cusp pair uses the second rather than fourth power of (q+q^2)/t. Both are valid: if y has coefficients in F2[[t]] and constant u1, then y^e belongs to F2+t^e V and has constant u1 for e=2,4. Their degrees in X are respectively 8 and 16. The final Paper III states and proves both choices.

The indexed E:POLISH_TOPOLOGY_PERIODS:thm:int-analytic-free contains additional rank, tensor, plethory, flatness and infinite-residue clauses. It is not the same whole statement as Hexagon cor:ai. The final paper covers these clauses across its separate results, while preserving the combined historical identity and checks. Neither absent original Polish proof file is claimed to have been read.

The plethory conclusion is the direct known application of Elliott (2010), Proposition 13, page 57, to the compatible biring already established. The full-source counterpart is arXiv:1109.3848v1, Proposition 4.1, page 12, TeX lines 404–418. Both exact statements were reopened. No new flatness hypothesis is needed after compatibility of the biring is known.
