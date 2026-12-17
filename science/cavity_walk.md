# Upper bound: a grouped resonant cavity walk

The algorithm finds the unique address whose phase is nontrivial, or returns none if all addresses have the same phase. It uses the unknown fixed oracle in [the model](model.md). The construction below uses controlled calls as notation; an ordinary-query implementation follows in Section 5.

## 1. One walk step

First take $`d=Gm`$ with $`G,m`$ powers of two. Divide the addresses into $`G`$ groups of $`m`$ slots. Use three disjoint kinds of logical states: a baseline $`|b_g\rangle`$ for group $`g`$, a witness $`|w_{g,t}\rangle`$ for address $`(g,t)`$, and an auxiliary state (cavity) $`|v_{g,t}\rangle`$ for that address. Start in

```math
|s\rangle=G^{-1/2}\sum_g |b_g\rangle.
```

One walk step comprises four operations.

1. **Forward sweep.** For each $`t=1,\ldots,m`$, apply a known two-level Hadamard between $`|b_g\rangle`$ and $`|w_{g,t}\rangle`$, simultaneously over the group label. Make one controlled forward query at address $`(g,t)`$ on the witness branch; other logical states bypass the call. Undo the Hadamard. Choose its signs so the queried witness basis vector maps to $`(|b_g\rangle+|w_{g,t}\rangle)/\sqrt2`$.
2. **Inverse cavity query.** Make one inverse query on the cavity branches $`|v_{g,t}\rangle`$, routing their addresses to the query port and bypassing other logical states. This is one physical inverse call, not $`Gm`$ calls.
3. **Known mixing.** Apply $`-1`$ on baselines and the following fixed mixer on each witness/cavity pair:

```math
C_0=\begin{pmatrix}1/3&2\sqrt2/3\\2\sqrt2/3&-1/3\end{pmatrix}.
```

4. **Uniform reflection.** Apply $`R_s=I-2|s\rangle\langle s|`$.

Write $`A`$ for the forward sweep, $`M`$ for the composition of the first three operations, and $`W=R_s M`$ for the complete step. It uses exactly $`m`$ forward calls and one inverse call.

Under the null $`A=I`$, baselines acquire phase $`-1`$ in $`M`$, and $`W|s\rangle=|s\rangle`$. Witnesses and cavities are never populated. Under the alternative, precisely one factor of the sweep is nontrivial. All unmarked witness/cavity pairs remain disjoint from the reachable sector.

## 2. Exact resonance without estimating the phase

Let $`z=e^{i\theta}`$ be the marked phase and write $`b,w,v`$ for the baseline, witness and cavity of the marked group and slot. The sweep in the marked plane is

```math
A_z=\begin{pmatrix}a&\beta\\\beta&a\end{pmatrix},
\qquad a=(1+z)/2,\quad \beta=(z-1)/2.
```

It has eigenvalues $`1,z`$; its active vector is $`(|b\rangle+|w\rangle)/\sqrt2`$. The inverse query applies $`z^{-1}`$ only to $`v`$. The marked triple evolves under the exact matrix

```math
M_z=
\begin{pmatrix}
-a&-\beta&0\\
\beta/3&a/3&(2\sqrt2/3)z^{-1}\\
(2\sqrt2/3)\beta&(2\sqrt2/3)a&-z^{-1}/3
\end{pmatrix}.
```

There is an eigenvector of eigenvalue $`+1`$ for every marked phase. To see this, let $`(b',w')=A_z(b,w)`$ denote the coordinates after the sweep. Impose stationarity of the cavity coordinate at eigenvalue $`1`$:

```math
v=(2\sqrt2/3)w'-(z^{-1}/3)v.
```

Eliminating it gives the effective witness update $`w=B(z)w'`$, where

```math
B(z)=\frac{z^{-1}+1/3}{1+z^{-1}/3}
    =\frac{3+z}{1+3z}.
```

The denominator never vanishes on the unit circle, and $`|B(z)|=1`$. The reduced eigenvalue equation is that of $`\mathrm{diag}(-1,B(z))A_z`$ at eigenvalue $`1`$. Its determinant after subtracting identity vanishes, because $`a^2-\beta^2=z`$ and $`B(z)=(a+1)/(a+z)`$.

The rational phase is a Schur complement at the stationary eigenvalue of a larger unitary. It is not a synthesized phase gate, fractional access, postselection or an infinite sequence of queries. The single stored cavity coordinate realizes the resonance.

Let $`|f\rangle`$ be the normalized eigenvector at $`+1`$. Its eigenvalue equation gives

```math
\frac{f_b}{f_w}=-\frac{z-1}{3+z},
\qquad
\frac{|f_v|}{|f_w|}
 =\frac{2\sqrt2/3}{|1+z^{-1}/3|}.
```

On normalization,

```math
q^2=|f_b|^2=\frac{1-\cos\theta}{10+2\cos\theta}
        \in[1/22,1/4]\quad(\theta\in[\pi/3,5\pi/3]).
```

The witness/cavity probability of $`f`$ is at least $`3/4`$, and its overlap with the baseline is bounded away from zero. The other eigenvalues are uniformly isolated: $`\det M_z=1`$ and $`\mathrm{Tr}M_z=-(1+2\cos\theta)/3`$, so the other two eigenvalues form a conjugate pair with

```math
\mathrm{Re}\lambda=-\frac{2+\cos\theta}{3}\le-1/3,
\qquad |1-\lambda|\ge\sqrt{8/3}.
```

This proves simplicity of the marked-sector $`+1`$ eigenvalue.

## 3. Uniform walk amplification

For $`G\ge2`$ let $`|u\rangle`$ be the uniform superposition of the unmarked group baselines. The reachable subspace is contained in $`\mathrm{span}\{u,b,w,v\}`$; unmarked cavities never become populated. We have $`M|u\rangle=-|u\rangle`$ and

```math
t=G^{-1/2},\qquad |s(t)\rangle=\sqrt{1-t^2}|u\rangle+t|b\rangle.
```

Choose the phase of $`f`$ so $`\langle f|b\rangle=q\gt0`$. In the eigenbasis of $`M`$ consisting of $`u,f`$ and the remaining two marked eigenvectors,

```math
W_0=W(0)=I_E\oplus V,\qquad E=\mathrm{span}\{u,f\},
```

where $`V`$ has the two eigenvalues uniformly gapped from $`1`$. Expanding $`W(t)=W_0+tW_1+O(t^2)`$,

```math
W_1=-2(|u\rangle\langle b|+|b\rangle\langle u|)M,
\qquad
L=(W_1)_{EE}=\begin{pmatrix}0&-2q\\2q&0\end{pmatrix}.
```

To control leakage to the other eigenvectors, define an off-diagonal skew-Hermitian matrix $`S`$ with respect to $`E\oplus H`$ ($`H=E^\perp`$ in the reachable subspace):

```math
S_{EH}=-(W_1)_{EH}(I-V)^{-1},\qquad
S_{HE}=-S_{EH}^\dagger,\quad S_{EE}=S_{HH}=0.
```

The gap gives $`\|S\|\le2/\sqrt{8/3}\lt2`$. Differentiating unitarity yields $`(W_1)_{HE}=-V(W_1)_{EH}^\dagger`$. Hence the first-order off-diagonal blocks of $`W_1+[W_0,S]`$ vanish, and its $`E`$ compression remains $`L`$.

The conjugated walk $`\widetilde W(t)=e^{-tS}W(t)e^{tS}`$ therefore acts on $`y\in E`$ as $`e^{tL}y+O(t^2\|y\|)`$. All constants are uniform over the phase promise. Explicit loose estimates follow directly: $`\|W(t)-W_0-tW_1\|\le4t^2`$, $`\|W_1\|\le2`$, $`\|S\|\le2`$ for $`0\le t\le1`$. Integrate the first and second derivatives of conjugation by $`e^{tS}`$ to bound the remainder of $`\widetilde W`$ by $`20t^2`$. Since $`\|L\|\le1`$, the one-step error against $`e^{tL}`$ on $`E`$ is at most $`22t^2`$. A telescoping product of unitaries accumulates at most $`22jt^2`$ after $`j`$ steps starting from $`u`$. Initial-state and basis changes add at most $`6t`$. In particular,

```math
\left\|W(t)^j|s(t)\rangle-
 \big(\cos(2qjt)|u\rangle+\sin(2qjt)|f\rangle\big)\right\|
 \le6t+22jt^2.
```

For $`j=O(\sqrt G)`$ the right side tends uniformly to zero: the phase-independent resonance amplifies the marked triple without calibrating its phase.

Choose $`j`$ uniformly from $`\{0,\ldots,J\}`$, with $`J=\lceil12\sqrt G\rceil`$. Summing the finite geometric series of cosines and using $`\sin(2qt)\ge qt`$ gives

```math
\frac{1}{J+1}\sum_{j=0}^{J}\sin^2(2qjt)
 \ge\frac12-\frac{1}{2(J+1)|\sin(2qt)|}
 \ge\frac12-\frac{\sqrt{22}}{24}.
```

The ideal rotation has witness/cavity probability at least $`3/4`$ times this expression. The walk norm approximation reduces it by at most its stated error. For example, the loose analytical error bound is less than $`1/12`$ for $`t\le1/4096`$ and $`j\le J`$, giving per-trial success greater than $`1/8`$. Fixed repetitions amplify success. A witness/cavity outcome gives the address; if none occurs, output none.

For the finitely bounded range of smaller $`G`$ use a direct $`O(d)`$ scan: since $`G`$ is bounded by a universal constant, this fits $`O(m\sqrt G)`$ with an adjusted universal factor and no inverses. The analytical constants are deliberately loose, and the [finite checks](../verification/README.md) test much smaller as well as large group counts.

## 4. Choosing the budgets

One search trial uses at most $`m\lceil12\sqrt G\rceil`$ forward calls and $`\lceil12\sqrt G\rceil`$ inverse calls. Fixed repetitions preserve their orders:

```math
F=O(m\sqrt G)=O(d/\sqrt G),\qquad K=O(\sqrt G).
```

A power-of-two choice of $`G`$ approximates any desired scale $`1\le\sqrt G\le\sqrt d`$ to a constant factor. The small-inverse endpoint uses direct scanning. Exchanging query directions attains the opposite half of the frontier; the phase promise is unchanged. Thus the [product lower bound](lower_bound.md) is attained up to universal factors in the two budgets.

To translate these orders into hard-cap feasibility, assume the forward cap is the larger one and let a universal constant absorb fixed repetitions and the small-group cutoff. For a sufficiently small inverse cap, the promised product bound forces a sufficiently large forward cap for a scan. Otherwise choose the largest power-of-two group count whose square root (within the available dimension) times that constant fits the inverse cap. If the available dimension is not the limiting factor, the forward cost is at most a constant times the dimension divided by the inverse cap; the product condition supplies this cost. If the dimension is the limiting factor, the forward cap is at least the inverse cap, hence also suffices for the balanced walk. Enlarging the universal product constant handles rounding and bounded dimensions. This establishes the quantified sufficiency statement in the model, not merely an attainable family with independently chosen budget scales.

For non-power-of-two dimensions, pad the layout to the next power of two and mark dummy positions as known invalid. Bypass on invalid positions and charge all sweep slots, including padding. This adds less than a factor two in the layout dimension. No marked amplitude can reach a dummy witness.

If an inverse call costs $`r\ge1`$ in forward-call units, choose the inverse scale $`k\sim\sqrt{d/r}`$ when $`1\le r\le d`$, or use the forward scan when $`r\gt d`$. The optimal oracle cost is

```math
\Theta\!\left(\min\{d,\sqrt{rd}\}\right).
```

For the lower bound, if total cost is below $`r`$, no inverse call is afforded and the product lower bound forces linear forward cost. Otherwise $`F+rK=C\ge r`$ implies $`(F+1)(K+1)\le4C^2/r`$.

## 5. Ordinary calls and circuit resources

The controlled notation is unnecessary for a supplied diagonal phase oracle if an unmarked reference is available. Compute the desired address in a query register on active branches and the reference on bypassed branches, invoke the ordinary oracle, then uncompute the address register. If the null phases are all equal, the result is a global phase; if the reference is unmarked, each active query has exactly the needed phase relative to it. The same holds for inverse calls.

Without a guaranteed unmarked address, select a uniformly random reference afresh in each trial. With a unique mark it is unmarked with probability $`1-1/d`$. Verify any candidate against two distinct other addresses for $`d\ge3`$: prepare the equal superposition of candidate and comparator, apply one ordinary query, and test for the minus outcome. The candidate is accepted only if each comparison has registered a minus at least once in a constant number of repetitions. False positives are impossible: an unmarked candidate has at least one unmarked comparator. A marked candidate differs in phase from both comparators, and each test detects a minus with probability at least $`1/4`$. The verification uses a constant number of additional calls per trial; fixed repetitions complete the ordinary-query guarantee, including the bad-reference event. The ordinary direct scan uses the same comparisons at each address, in the cheaper supplied direction. With controlled access one may instead test a fixed address against a bypass branch directly by one controlled phase query and an ancilla Ramsey measurement, including at dimension two. For $`d=2`$ an ordinary phase oracle certifies nontrivial relative phase but cannot identify a designated mark of unknown phase sign: exchanging the labels and inverting the phase gives a globally equivalent oracle. The controlled-query form does not have that ambiguity.

For the power-of-two layout use $`\log_2 G`$ group bits, $`\log_2 m`$ slot bits and a constant-size state-kind tag. The baseline has zeroed slot bits; at a fixed slot the controlled two-level gate mixes that baseline with its matching witness, leaving other witnesses unchanged. Known bit flips, controls on tag/slot and reversible routing implement this. The physical query register takes $`n=\log_2d`$ qubits. The uniform reflection is implemented with group-bit Hadamards, a multi-controlled phase on the baseline-zero state, and undoing the Hadamards.

Logical state, query register and reusable clean scratch require $`O(n)`$ qubits. A basic Toffoli-style implementation has $`O(n)`$ known controlled Boolean gates per query and reflection (plus a fixed mixer), giving $`O((m+1)n)`$ known gates per step for ideal known rotations. For padded dimensions use known arithmetic and validity controls, with polynomial-logarithmic known-gate overhead. No data-loading oracle or QRAM is used.

The fixed mixer uses a non-Clifford angle in general. In a finite elementary gate set, choose the synthesis error per known operation so the sum of those errors over the full run is below a fixed portion of the success margin. Oracle invocation costs are separate; the query bound assumes exact supplied queries and is not a hardware noise threshold or an end-to-end speedup claim.

[Model](model.md) · [Lower bound](lower_bound.md) · [Related work](../references/RELATED_WORK.md)
