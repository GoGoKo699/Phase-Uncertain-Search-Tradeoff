# Unrestricted asymmetric search with quadratic nuisance phases

## Model and proposition

Let $`N=2^n`$, with address bits in the Boolean cube. The supplied ordinary oracle on address $`a`$ and response bit $`b`$ is
```math
U|a,b\rangle=e^{ih(a)} z^{b[a=x]}|a,b\rangle,
```
or the null without a mark, with an arbitrary fixed real polynomial $`h(a)`$ of Walsh degree at most two, and fixed $`z=e^{i\theta}, \theta\in[\pi/3,5\pi/3]`$. Its inverse reverses both phases. Write $`K`$ for the inverse budget, as in the [clean model](model.md). There is a worst-case bounded-error search algorithm returning x or none, with hard caps and success probability at least 2/3
```math
F=O(\sqrt N\,n^{1/4}),\qquad K=O(\sqrt N/n^{1/4}).
```
All physical calls, including dummy calls and calibration, are charged. Known gates, workspace, classical computation and randomness are unrestricted; this is a query-complexity theorem, not an efficient classical grouping or gate-count result. The construction uses no controlled unknown oracle, supplied calibration, free bypass, or postselection. More generally Section 8 proves necessary and sufficient universal-constant conditions for the full product frontier $`(F+1)(K+1)=\Theta(N)`$. Restricting to $`h=0`$ gives the [inherited converse](lower_bound.md) with constant 1/216. The lower bound concerns the stated hard-cap and classical-adaptive direction model, not a discounted coherent direction switch.

### 1. Coarse forward-only calibration

Every real Walsh-degree-two polynomial is also degree two in Boolean bits:
```math
h(a)-h(0)=\sum_i \ell_i a_i+\sum_{i<j}q_{ij} a_i a_j.
```
Let $`\phi_i=h(e_i)-h(0)`$ and $`\phi_{ij}=h(e_i+e_j)-h(0)`$, modulo $`2\pi`$, where $`e_i`$ is the i-th unit bit vector. Then $`\ell_i=\phi_i`$, $`q_{ij}=\phi_{ij}-\phi_i-\phi_j`$, modulo $`2\pi`$.

A controlled relative phase $`e^{i(h(a)-h(0))}`$ on a known ancilla is implemented by one physical forward call: route address a when control one and 0 when zero, $`b=0`$ always, and unroute. The nuisance phase at 0 is global. Standard phase estimation with integer powers implemented by repeated such calls estimates the circular phase with precision $`\eta`$ and fixed success probability arbitrarily close to one using $`O(1/\eta)`$ forward calls. Repeating $`O(\log(n+1))`$ times and taking a majority circular cluster (with constant-factor adjustment to precision) makes the probability of any bad estimate over $`O(n^2)`$ anchors at most 0.01. Choosing $`\eta=\varepsilon/(4n^2)`$ gives, on the good event, known $`\widehat h`$ such that
```math
e^{i(h(a)-h(0)-\widehat h(a))}=e^{ir_a},\quad |r_a|\le\varepsilon
```
simultaneously for all a. Indeed the errors of the estimated linear and quadratic coefficients add at most $`n\eta+3\binom n2\eta`$. Modular representatives do not change any address phase.

Set $`\varepsilon=N^{-1/4}n^{-2}`$. The hard calibration cap is $`O(n^4\log(n+1)/\varepsilon)=N^{1/4}\operatorname{poly}(n)=o(\sqrt N)`$, with no inverse. Apply known diagonal corrections $`\exp(\mp i\widehat h(a))`$ after corresponding forward/inverse calls thereafter. We condition the search analysis on any fixed calibration outcome with all $`|r_a|\le\varepsilon`$; the null property below does not need this condition.

### 2. Registers and clean elementary walk

Initially choose $`m`$ a power of two within a constant factor of $`\sqrt n`$, $`G=N/m`$, $`t=1/\sqrt G`$; Section 8 extends the same argument to other group sizes. There are G baseline states $`b_g`$, and persistent local states $`w_a,v_a`$ for every physical address a, all orthonormal. Start with $`s=G^{-1/2}\sum_g b_g`$. Independently each cycle choose a uniform random bijection between addresses a and slots $`(g,j)`$, $`j=1,\ldots,m`$. This is known classical control, not side information about x. Let $`T_{g,j}=\operatorname{span}(b_g,w_a,v_a)`$ for a in this slot. At fixed $`j`$ these triples are disjoint.

First discuss ideal clean phases. A forward sweep of a projection P on a triple means that for each slot $`j`$, simultaneously across groups, apply a phase $`z^{[a=x]}`$ on the designated subspace P of $`T_{g,j}`$, and identity on its complement and on states outside the triples. This costs $`m`$ ordinary forward calls (implementation with residual nuisance is specified below). Each sweep is nontrivial only at the marked slot, in its marked triple $`b,w,v`$.

Use the inherited [grouped cavity walk](cavity_walk.md), with a forward sweep A on the projection onto $`(b+w)/\sqrt2`$; one inverse phase $`z^{-1}`$ on v; and the known mixer -1 on b and the block $`\begin{smallmatrix}1/3&2\sqrt2/3\\2\sqrt2/3&-1/3\end{smallmatrix}`$ on w,v. At a mark, the resulting triple matrix is
```math
M_z=\begin{pmatrix}
-a&-\beta&0\\
\beta/3&a/3&2\sqrt2 z^{-1}/3\\
2\sqrt2\beta/3&2\sqrt2 a/3&-z^{-1}/3
\end{pmatrix},\qquad a=(1+z)/2,\quad \beta=(z-1)/2.
```
The other baselines get -1. The local pairs at unmarked addresses do not receive amplitude. Direct multiplication gives the stationary normalized marked eigenvector
```math
f_z=\frac{(1-z,3+z,2\sqrt2 z)^T}{\sqrt{20+4\cos\theta}},\qquad M_z f_z=f_z.
```
It has $`q^2=|f_b|^2=(1-\cos\theta)/(10+2\cos\theta)\in[1/22,1/4]`$. Also $`\det M_z=1`$, $`\operatorname{Tr} M_z=-(1+2\cos\theta)/3`$, so the two other eigenvalues are conjugates with real part $`-(2+\cos\theta)/3\le-1/3`$. In particular the Hermitian part of $`M_z`$ restricted to $`f_z^\perp`$ is the scalar $`-(2+\cos\theta)/3`$.

### 3. Exact compressed resonance and regrouping

Let $`p=(1,3,0)^T`$, $`q_0=(-1,1,2\sqrt2)^T`$, and $`\nu=\sqrt{20+4\cos\theta}`$, so $`f_z=(p+zq_0)/\nu`$. Set
```math
r_b=\sqrt{(4-\sqrt{10})/8},\quad
r_w=\frac{1-r_b^2}{3r_b},\quad
r_v=\frac{4r_b^2-1}{6\sqrt2 r_b}.
```
These obey $`r^Tr=1`$, $`r^Tq_0=0`$, $`r_b r^Tp=1`$. A forward sweep on projection $`rr^T`$ thus implements at the marked triple
```math
C_z=I+(z-1)rr^T.
```
Its action $`g_z=C_z f_z`$ has exactly zero baseline coordinate, because $`f_b=(1-z)/\nu`$ and the added baseline coordinate is $`(z-1)r_b r^T(p+zq_0)/\nu=(z-1)/\nu`$. Thus $`g_z`$ lives only in the persistent local pair w_x,v_x; it is independent of how x is grouped.

Define the preparatory operation D by one local inverse query $`z^{-1}`$ on both w,v (all baselines route to a dummy with response zero), then a forward sweep on projection $`I_3-rr^T`$ in each triple. At the marked triple this is
```math
D_z=[zC_z^\dagger]\operatorname{diag}(1,z^{-1},z^{-1})
=C_z^\dagger E_z,\qquad E_z=\operatorname{diag}(z,1,1).
```
As $`g_z`$ is local, $`E_z g_z=g_z`$ and $`D_z g_z=f_z`$. Under null both D and C are identity. It is important that D is not asserted to equal  $`C_z^\dagger`$ on the entire triple.

The clean cycle is D, M, R_s, C, where $`R_s=I-2|s\rangle\langle s|`$. In the marked case its action $`V=C R_s M D`$ preserves the span of the baselines and the marked local pair, and all unmarked locals remain zero. Under null it maps s to s.

### 4. Coherent amplification despite independent regrouping

For a fixed mark group let u be the normalized uniform superposition of the unmarked baselines. Then $`s(t)=\sqrt{1-t^2}u+tb`$. In the invariant four-dimensional space $`\operatorname{span}(u,b,w_x,v_x)`$, $`M u=-u`$ and $`C u=D u=u`$. Write $`g=g_z`$ and select a normalized local vector d orthogonal to g; both independent of grouping.

The uniform average $`\overline V`$ over groupings maps the three-dimensional $`S=\operatorname{span}(s,w_x,v_x)`$ into itself. Indeed, its action on this space has no unmarked locals, and it is invariant under all permutations of the baseline labels. Its matrix $`A(t)`$ in basis $`(s(t),g,d)`$ is the corresponding compression of the four-dimensional $`V(t)`$ and is a contraction. At $`t=0`$, $`V(0)`$ fixes $`u,g`$. Its remaining compressed entry is
```math
A(0)=\operatorname{diag}(1,1,\lambda),\qquad
\lambda=\langle C^\dagger d|M_z|C^\dagger d\rangle.
```
Here $`E_z d=d`$, and $`R_s(0)`$ acts trivially on the marked triple. Since $`C^\dagger d\perp f_z`$, $`\operatorname{Re} \lambda=-(2+\cos\theta)/3`$, so $`|1-\lambda|\ge4/3`$ uniformly.

For $`E=\operatorname{span}(s,g)`$, the first order E-compression is
```math
A(t)_{EE}=I+tL+O(t^2),\qquad
L=\begin{pmatrix}0&-2 f_b\\2\overline{f_b}&0\end{pmatrix}.
```
To see this, the derivative of $`V(t)`$ at zero is $`C[-2(ub^\dagger+bu^\dagger)]MD`$. As $`MDg=f_z`$ and $`MDu=-u`$, this takes g to $`-2 f_b u`$ and u to $`2 C b`$. The terms from differentiating the moving s(t) basis vanish in the E entries because $`s'(0)=b\perp u,g`$ and $`V(0)`$ fixes $`u,g`$. All second-order error bounds are uniform over the phase promise by the explicit matrices and the fixed r vector.

For clarity, standard finite-dimensional contraction perturbation suffices. Write $`A(t)=A_0+tA_1+O(t^2)`$, $`A_0=I_E\oplus\lambda`$. Choose a bounded off-diagonal X so the off-diagonal part of $`A_1+[A_0,X]`$ vanishes, using $`|1-\lambda|\ge4/3`$. Then $`B=e^{-tX}A(t)e^{tX}`$ acts on E as $`e^{tL}+O(t^2)`$ in norm, and all its powers are uniformly bounded by the similarity condition number since A is a contraction. Telescoping gives
```math
\|A(t)^j s-e^{jtL}s\|=O(t+jt^2).
```
For $`j\le J=\lceil12/t\rceil`$ this is $`O(t)`$. Since groupings are independently random, the average *state vector* at $`j`$ is $`\overline V^j s`$. The arbitrary physical global phase of each query has been consistently removed in defining V; probabilities are unchanged. Jensen's inequality gives that the average local detection probability is at least $`|\langle g|A(t)^j s\rangle|^2`$. Choose $`j`$ uniformly from $`\{0,\ldots,J\}`$. The ideal squared overlap is $`\sin^2(2qjt)`$; exactly the inherited finite geometric-series bound yields mean at least $`1/2-\sqrt{22}/24`$. The $`O(t)`$ norm error vanishes uniformly. This establishes constant success for sufficiently large n in the clean model.

### 5. Physically realizable noisy cycle

Fix the coarse calibration residuals r_a and choose one uniform dummy reference address $`p_*`$ independently every cycle. Every dummy query uses $`b=0`$, so the reference is safe even if marked. Write $`\delta_a=r_a-r_{p_*}`$, $`|\delta_a|\le2\varepsilon`$. Factor the common global residual phase of the dummy reference out of every physical call.

**Crucial full-triple routing**. At each of the three forward sweeps (D complement, M active vector, C), in slot $`j`$ route the *entire* triple $`T_{g,j}`$ to the physical address a in this slot. Set $`b=1`$ only on the chosen projection P in that triple and $`b=0`$ on its complement (known basis changes implement this routing reversibly). Outside these triples route $`p_*`$ and $`b=0`$. Thus each physical query acts as
```math
\bigoplus_g e^{i\delta_{a(g,j)}}[I_{T_{g,j}}+(z^{[a(g,j)=x]}-1)P_{g,j}]\oplus I.
```
This makes all nuisance-only actions on unmarked triples scalar, so they cannot produce fake marked witness transitions.

Both local inverse operations used by D and M are made exactly nuisance-clean by first making a matching *forward nuisance-only* call with $`b=0`$ on the same routing: locals $`w_a,v_a`$ route a, baselines $`p_*`$. On the inverse call, in D set $`b=1`$ on both locals, and in M only on v_a; all other $`b=0`$. This costs one additional forward per inverse, and leaves exactly the desired local inverse mark phases.

At the end of the cycle (after detachment), append three inverse nuisance-only calls, $`b=0`$ throughout, locals $`w_a,v_a`$ route a, baselines $`p_*`$. Their joint relative action is $`\exp(-3i\delta_a)`$ on each persistent local pair. These are charged inverses with no mark action.

The whole cycle costs $`3m+2`$ forwards and 5 inverses, including all dummy routing. It is unitary. Even at arbitrary erroneous calibration, unmarked locals remain zero, since every unmarked triple is acted on only by a scalar, locals are mixed only within their own pairs, and the global reflection acts only on baselines. The null remains entirely within baselines. Consequently every observed local address is the true mark, and null never falsely reports a mark.

### 6. Random residual errors accumulate quadratically

Let $`\widetilde V`$ denote the physical noisy cycle with global dummy phases removed. For the fixed residual vector, average over the random grouping and reference, writing $`\widetilde A=\mathbb E\widetilde V`$ and $`\overline V=\mathbb E V`$; these are contractions on the entire logical space. We show
```math
\| (\widetilde A-\overline V)|_E\|
\le C[\varepsilon(t+m/N)+m^2\varepsilon^2],
\qquad
\|\widetilde A-\overline V\|\le Cm\varepsilon.
```
The second estimate is the ordinary product telescope. For the first, expand the 3m residual forward phases and three correction inverses to first order about the clean product. Each generator has norm at most $`2\varepsilon`$, and the operator-norm remainder is $`O(m^2\varepsilon^2)`$, uniformly once $`m\varepsilon`$ is small. The exact nuisance-clean pairs need no expansion.

Condition on the mark position $`(g,j)`$ in the random grouping. Every clean prefix and suffix in the expansion depends on the regrouping only through this position: all unmarked mark action is identity, and the known mixer and uniform reflection are independent of unmarked assignment. On E inputs each clean prefix gives a vector in the baselines plus the marked pair, so any nuisance generator for an unmarked triple only acts on its baseline coordinate. At each slot, any assigned address other than x is conditionally uniform among $`N-1`$ unmarked addresses. Reference $`p_*`$ is independent uniform on all $`N`$. Thus its expected relative residual is
```math
\mathbb E[\delta_a\mid a\ne x]=(\bar r-r_x)/(N-1),\quad \bar r=N^{-1}\sum_a r_a,
```
of magnitude $`O(\varepsilon/N)`$. The generator expectation on the clean input consequently has norm at most $`2\varepsilon/(N-1)`$ at each slot; its clean suffix is independent of the unmarked assignments. The three correction inverse generators on unmarked local pairs annihilate all clean prefixes from E. Summing unmarked insertions gives $`O(m\varepsilon/N)`$.

There are exactly three marked-address scalar-phase insertions on the full marked triple, one per forward sweep, and three opposite inverse insertions on the local marked pair at the cycle end. At $`t=0`$, on $`g_z`$ the clean trajectory is entirely in the marked triple throughout and ends local, so these six terms cancel exactly. On u the six terms all vanish. The mark generators' first-order action on $`E(t)=\operatorname{span}(s(t),g)`$ therefore has norm $`O(t\varepsilon)`$ at finite t: only $`R_s(t)`$ differs from $`R_s(0)`$ by $`O(t)`$ in the clean cycle, $`s(t)-u`$ has norm $`O(t)`$, and there are six terms with bounded clean prefixes/suffixes. This estimate holds for each conditioned mark position and reference. Combining the first-order and product remainder estimates proves the displayed bounds.

By independence of all cycle groupings and references, the average noisy vector after $`j`$ cycles is $`\widetilde A^j s`$. Telescope against the clean average. The clean $`A(t)^k s`$ is within $`O(t)`$ of its E rotation for $`k\le J`$, so for $`j\le J`$,
```math
\begin{aligned}
\|\widetilde A^j s-\overline V^j s\|
&\le \sum_{k=0}^{j-1}\|(\widetilde A-\overline V)\overline V^k s\|\\
&\le O\big(j[\varepsilon(t+m/N)+m^2\varepsilon^2+m\varepsilon t]\big)\\
&=O(\varepsilon+m\varepsilon/(Nt)+m^2\varepsilon^2/t+m\varepsilon).
\end{aligned}
```
For $`m=\Theta(\sqrt n)`$, $`t=\sqrt{m/N}`$, $`\varepsilon=N^{-1/4}n^{-2}`$, this tends to zero; specifically $`m^2\varepsilon^2/t=m^{3/2}n^{-4}`$. This proof controls the mean vector, not each noisy unitary path. Jensen's inequality now recovers the same constant averaged marked detection probability (with vanishing error) as the clean analysis. Uniformity holds over fixed h and all allowed z, conditional on good calibration. Random cycle count bounded by J and fixed repetitions yield success at least 2/3 including the calibration failure event. No conditioning on measurement outcomes is used to charge or improve the success metric; every trial is counted.

### 7. Resource accounting and conclusion

The query count after calibration and fixed repetitions is
```math
F=O(mJ)=O(\sqrt{Nm}),\qquad K=O(J)=O(\sqrt{N/m}).
```
With $`m=\Theta(\sqrt n)`$, and the smaller asymptotic calibration budget, this is the proposition. For finitely bounded small n, use the exact balanced clean-mark primitive (same-address inverse $`b=0`$ and forward $`b=1`$) and inherited clean search, increasing the universal constants; alternatively a direct scan uses one forward Ramsey comparison on b per address and bounded repetitions, no inverse. The asymptotic result is unaffected. The nuisance lower bound for reference-entangled clean-channel implementation and the fixed-sweep moment obstruction do not transfer to this algorithm: it uses approximate charged classical calibration, independently randomized groupings, exact compression of a mark-dependent resonance, and nuisance cancellation only in the first-order mean on the relevant two-dimensional subspace. Under the inherited separately charged forward/inverse model with classical adaptive direction selection, the directional clean-oracle product converse survives by restricting to $`h=0`$; the resulting target saturates that product-law scale $`FK=\Theta(N)`$. The constructive theorem does not require a coherent superposition of directions, and makes no further lower-bound claim for models that discount counterfactual branches of such a supplied primitive.

Known resources: direct uniform-permutation implementations can have exponential routing overhead, but Section 8 removes the need for permutation tables. Known phase corrections, routing and gate-synthesis precision remain separate from oracle-call cost. No gate-optimality claim is made.

### 8. Full frontier and affine grouping

The estimates hold uniformly for power-of-two group sizes $`1\le m\le 2(n+1)`$ with $`m\le N`$: $`m^{3/2}n^{-4}=O(n^{-5/2})`$, the other error terms vanish uniformly, and calibration is $`o(\sqrt N)`$.

For the remaining larger sizes use the exact signed sweep of [the sister project](https://github.com/GoGoKo699/Forward-Only-Oracle-Phase-Cleaning/blob/main/science/signed-search.md). On four address bits, the offsets $`S=\{1,2,4,8,15\}`$ have character sum one for each nonconstant Walsh character of weight one or two: exactly two of the five signs are negative. Thus
```math
\sum_{s\in S}h(y\oplus s)-h(y)=4h_\varnothing .
```
The anchors $`Y=\{0,4,8,12\}`$ and active offsets $`\{1,2,8,15\}`$ partition the addresses into four groups; offset 4 is dummy. Route each baseline/witness group anchor y through $`y\oplus s`$ in all five forwards (response one only on the mixed active witness), and route every cavity of candidate x through $`x\oplus s`$, response zero always. The inverse query at the corresponding anchor uses response one only on cavity states. The signed nuisance phase is identical on every branch, and the mark action is exactly the inherited grouped walk. One step succeeds with $`|z-1|^2/16\ge1/16`$ and null zero; eighteen trials give probability at least $`1-(15/16)^{18}>2/3`$.

For arbitrary n and $`m=2^k`$ with $`\lceil\log_2(n+1)\rceil\le k\le n`$, take a binary linear strength-two orthogonal array L of size $`m`$ with n distinct nonzero spanning columns of length k. Every nonconstant degree-one or degree-two Walsh character sums to zero on L. With complementary-subspace coset anchors, use all L offsets as active slots, a duplicate zero as a dummy, and one inverse at the anchor, with the same routing convention as above. Every branch then gets the common factor $`e^{imh_\varnothing}`$. The exact grouped walk costs $`m+1`$ forwards and one inverse per step, and $`O(\sqrt{N/m})`$ steps. This realizes
```math
F=O(\sqrt{Nm}),\qquad K=O(\sqrt{N/m})
```
for the remaining powers of two. A fixed translation sweep of $`q>1`$ forwards and one inverse satisfying the signed moments has forward Gram $`(q-1)I+J`$ (J all-ones), hence rank $`n+1`$ and $`q\ge n+1`$. This is an obstruction only to that exact translation template, not to the randomized search construction. The sister's arbitrary-input cleaning lower bound likewise does not constrain this search in the same way.

For cap pairs with more forwards, choose the largest power-of-two group count whose square root times a sufficiently large fixed constant fits the inverse cap, capped by $`N`$. A bounded inverse cap is covered by the forward-only $`O(N)`$ scan; bounded group counts are covered by the same scan with a universal constant overhead. Otherwise the costs fit $`O(N/(K+1))`$ forwards and $`K`$ inverses, or the balanced construction when the group count is $`N`$. Rounding and fixed repetitions are absorbed into a universal sufficiency constant. Exchange directions for the opposite half since $`-h`$ and $`z^{-1}`$ satisfy the promises. Restriction to $`h=0`$ gives $`(F+1)(K+1)\ge N/216`$. Thus the full ideal hard-cap frontier is
```math
(F+1)(K+1)=\Theta(N)
```
in the sense that $`(F+1)(K+1)\ge CN`$ suffices, whereas a product below cN is impossible. The same weighted query optimum as the [clean model](model.md#cost-when-inverses-are-more-expensive) follows: for inverse price $`\rho\ge1`$, it is $`\Theta(\min\{N,\sqrt{\rho N}\})`$.

Independent uniformly random invertible affine maps of $`\mathbb F_2^n`$ suffice instead of arbitrary permutations. The affine group is 2-transitive: the marked position is uniform and conditional on it every other slot receives a uniform unmarked address. These are exactly the distributions used in the clean mean and first-order error analysis; the remainder needs no higher independence. Known reversible affine routing is polynomial in n, and no exponential permutation table is necessary. Indeed the invertible linear part sends a fixed nonzero difference uniformly to all nonzero vectors, and uniform translation fixes the first image. No gate-optimality claim is made. Charged learning of h is permitted using ordinary calls only; a model forbidding even such learning would be a different restricted problem.


[Model](model.md) · [Clean cavity walk](cavity_walk.md) · [Directional lower bound](lower_bound.md) · [Verification](../verification/README.md)
