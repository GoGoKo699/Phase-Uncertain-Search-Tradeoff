# Why one inverse can help many forward queries

[Learning route](README.md) · [Milestone map](MILESTONES.md)

## The search problem

Imagine a register that can hold any of four address labels, 0 through 3. A black box changes no address labels. Instead, if one special address is present, it multiplies the amplitude of that address by a complex number of magnitude one. It may also be the identity, with no special address at all.

For an address $`x`$ marked by phase $`z=e^{i\theta}`$,

```math
O_{x,z}=I+(z-1)|x\rangle\langle x|.
```

The inverse uses $`z^{-1}`$ instead. The phase is unknown but fixed throughout the computation, and $`\theta\in[\pi/3,5\pi/3]`$ keeps it separated from zero. Neither additional marked labels nor random fluctuations from one call to the next are permitted. Forward and inverse calls have their own budgets.

By preparing a control qubit in a uniform superposition, making one controlled query at a chosen address, and applying a Hadamard, we get a probability of a 1 outcome equal to

```math
p_1=\left|\frac{z-1}{2}\right|^2=\frac{1-\cos\theta}{2}\ge\frac14
```

at the marked address, and exactly zero at an unmarked address. Repeating a constant number of times for each address gives a valid linear-call scan with no inverses. This does not exploit simultaneous interference among many candidate addresses. Ordinary Grover search does, but its known phase flip is a different promise.

## Four addresses, one marked block

Split the four addresses into two groups: group 0 contains addresses 0 and 1, group 1 contains addresses 2 and 3. Each group has two slots (numbered 0 and 1 in this example).

Besides group baselines $`|b_0\rangle,|b_1\rangle`$, assign each address two path labels: witness and cavity. These are orthogonal basis states of a logical register, not four separate oracle devices. Start in

```math
|s\rangle=\frac{|b_0\rangle+|b_1\rangle}{\sqrt2}.
```

Assume for this calculation address 3 is marked with $`z=-1`$. The algorithm is not given that knowledge. Write $`u=b_0`$, $`b=b_1`$, $`w=w_{1,1}`$, $`v=v_{1,1}`$ for the four relevant directions.

### 1. Forward pass: visit each slot

At slot 0, mix each group's baseline and slot-0 witness by a Hadamard, make one controlled forward call using the witness address, then undo the Hadamard. Do the same at slot 1. Each slot uses one physical query, even when several groups have superposed amplitudes. Slot 0 contains no mark, so its complete action is identity. Slot 1 acts nontrivially only on the marked pair:

```math
A_z=
\begin{pmatrix}
a&\beta\\
\beta&a
\end{pmatrix},\qquad
a=\frac{1+z}{2},\quad\beta=\frac{z-1}{2}.
```

For this example, $`a=0`$ and $`\beta=-1`$. The amplitude initially in $`b`$ moves to $`-w`$; the other baseline stays unchanged. The forward pass has cost **two forward calls**.

### 2. Cavity pass: one inverse

Apply a negative sign to the baselines. Route one controlled inverse phase query through cavity-tagged addresses. Then mix witness and cavity using the fixed beam splitter

```math
C_z=
\begin{pmatrix}
1/3&(2\sqrt2/3)z^{-1}\\
2\sqrt2/3&-z^{-1}/3
\end{pmatrix}.
```

The phase in the second column is produced by the single inverse port. The real mixing that follows it is independent of the oracle. The combined operation $`M`$ on the marked triple is

```math
M_z=
\begin{pmatrix}
-a&-\beta&0\\
\beta/3&a/3&(2\sqrt2/3)z^{-1}\\
(2\sqrt2/3)\beta&(2\sqrt2/3)a&-z^{-1}/3
\end{pmatrix}.
```

The unmarked baseline undergoes just a sign flip. With the sample phase, applying $`M`$ to the initial state gives

```math
M|s\rangle=-\frac{|u\rangle}{\sqrt2}
-\frac{|w\rangle}{3\sqrt2}-\frac{2|v\rangle}{3}.
```

This stage has cost **one inverse call**, independently of the number of address labels in the superposition.

### 3. Reflection and measurement

Reflect around the prepared baseline direction using the unitary $`I-2|s\rangle\langle s|`$. In the two-group example it sends $`-|u\rangle`$ to $`|b\rangle`$ and leaves both witness and cavity paths unchanged. After the complete walk step,

```math
W|s\rangle=\frac{|b\rangle}{\sqrt2}
-\frac{|w\rangle}{3\sqrt2}-\frac{2|v\rangle}{3}.
```

Measurement in the logical basis has these exact probabilities:

| Outcome | Probability | Meaning |
|---|---:|---|
| Marked group baseline | $`1/2`$ | No address yet certified |
| Marked witness | $`1/18`$ | Return address 3 |
| Marked cavity | $`4/9`$ | Return address 3 |

The witness and cavity probabilities sum to $`1/2`$. No unmarked witness or cavity is reached. If the oracle is the identity, the forward pass is identity and the baseline sign is canceled by the reflection on the prepared state, so there is no witness or cavity outcome at all.

Thus this sample trial performs a task — distinguish or return the unique address on a successful measurement — with two forward calls and one inverse call. Its probability is phase-dependent and is not the full asymptotic algorithm. Over the promised phase range even one step in the two-group example has marked-readout probability $`|\beta|^2/2`$, at least $`1/8`$. In large groups one step need not suffice: amplification supplies constant success.

## Why the cavity solves the unknown-phase problem

The preceding four-address calculation used an easy phase to make the amplitudes visible. The same circuit at all promised phases has a remarkable property: the marked triple always has an eigenvector $`f`$ with eigenvalue exactly one. At the sample phase this eigenvector is

```math
f=\frac{|b\rangle+|w\rangle-\sqrt2|v\rangle}{2}.
```

The baseline probability is one quarter, and the witness/cavity probability is three quarters. For arbitrary promised phase the exact baseline weight is

```math
q^2=|\langle b|f\rangle|^2
=\frac{1-\cos\theta}{10+2\cos\theta}
\in[1/22,1/4].
```

It remains significantly coupled to the starting state and still largely identifies the mark if measured. The other two eigenvalues stay separated from eigenvalue one by a constant distance. These facts are obtained by solving the three-coordinate eigenvector equations, not by measuring or estimating the phase. In particular, eliminating the cavity coordinate is a mathematical simplification of an implemented unitary, not a separate rational-function oracle.

With $`G`$ groups, the marked baseline starts at amplitude $`1/\sqrt G`$. The reflection couples it to the uniform unmarked baseline. Inside the isolated resonant pair, the first-order walk becomes a rotation of angle approximately $`2q/\sqrt G`$ per step. The rotation progressively moves amplitude toward $`f`$. Although $`q`$ is unknown, its positive uniform lower bound lets random timing over order $`\sqrt G`$ iterations achieve constant witness/cavity probability at every promised phase. The spectral gap and uniform approximation are justified in [cavity walk](../science/cavity_walk.md).

## How sparse inversion determines the upper cost

Each step has $`m`$ forward calls for $`m`$ slots and one inverse call. With $`m`$ of order $`d/G`$, the repeated-walk costs are

```math
F=O(m\sqrt G),\qquad K=O(\sqrt G).
```

Larger group count means fewer slots to scan per step but more steps and therefore more inverses. Setting the group count on the scale of $`k^2`$ for $`1\le k\le\sqrt d`$ gives order $`d/k`$ forward and $`k`$ inverse queries. At the limiting case of no inverses, use the direct scan. Exchanging forward and inverse works under the same phase promise. The full [resource account](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources) explains padding, reference/control conditions and known-gate costs.

## Why no algorithm can do parametrically better

There is also a different way of describing every algorithm's phase dependence. Introduce a mathematical Fourier label initially zero. A forward marked query shifts it up one and an inverse marked query shifts it down one. The label is not available to the algorithm. Fourier orthogonality converts integration over the phase into overlaps between these label components.

For instance, start uniformly over four addresses with a unique mark. Query twice in succession without any other operations. The marked component moves from counter zero to counter two; all three unmarked components stay at zero. In contrast, a null oracle leaves all four components at zero. Both vectors are normalized, and their squared distance in the counter representation is

```math
2\cdot\frac14=\frac12.
```

The amount comes solely from the marked component, whose original magnitude was one half. An inverse immediately after a forward call would instead move the marked component back to zero. Thus changing direction can undo a counter shift whereas additional same-direction queries cannot. The full proof must also accommodate interference, workspace, known gates and adaptive query choices.

For an entire one-direction block, consider the chain of complement projections that determines the surviving zero-mode vector. Its phase-averaged squared deviation is at most four times the sum of marked active weight on the corresponding null trajectory. Averaging over the unknown mark bounds that sum by the null active-call count divided by $`d`$.

If there are at most $`K`$ inverse calls, they separate forward calls into at most $`K+1`$ blocks. A hybrid argument and Cauchy–Schwarz then give a lower bound of the form

```math
F(K+1)+K^2=\Omega(d).
```

This exploits the requirement of correct decision throughout a constant-measure phase interval. Exchanging the two directions gives the complementary estimate. For example, when $`F\ge K`$, the term $`K^2`$ is no greater than $`F(K+1)`$, so the product of the shifted budgets must be of order at least $`d`$. The proof of the projection inequality, hard-budget adaptive segmentation, and uniform discrimination reduction is in [lower bound](../science/lower_bound.md).

## The result

The constructive costs and converse meet up to constants: the optimal frontier is

```math
(F+1)(K+1)=\Theta(d).
```

A one-direction algorithm needs linear queries. Balanced access recovers the familiar square-root scale in both directions. Between them, each extra inverse increases the group count that can be searched coherently without matching every forward call individually.

The theorem concerns a unique marked address with a fixed unknown phase bounded away from zero, separately charged coherent queries, and bounded error. It does not promise the same tradeoff for arbitrary spectra, changing phases, or uncharged access to a different oracle. For the rigorous statements and qualifications, start with [model](../science/model.md).


## A harder interface: static address phases

Now suppose every call also multiplies a physical address by an unknown quadratic Walsh phase. The response bit lets us test a fixed address using relative phase rather than an external controlled oracle, but it does not automatically clean a coherent search.

For four address bits a signed sweep visits offsets 1, 2, 4, 8 and 15, and inverts at offset zero. Every singleton or pair character has two negative signs in the forward list, so the nonconstant signed nuisance vanishes. Use four group anchors 0, 4, 8 and 12, with active offsets 1, 2, 8 and 15 and the remaining offset 4 as a dummy. Five forwards and one inverse reproduce the clean grouped walk up to a global phase. Each marked trial succeeds with probability at least 1/16; eighteen independent trials attain bounded error.

For much smaller groups, exact signed translation cancellation is generally impossible. This does not obstruct unrestricted search. We instead spend forward calls to learn the fixed nuisance coarsely, and change groups each cycle. A known projection detaches the marked cavity mode into its persistent address-labelled local pair; a complementary sweep reattaches it. Full-triple routing ensures nuisance cannot activate an unmarked witness. Local compensation cancels the marked first-order error, while random grouping makes the other first-order terms nearly mean zero. The clean mean still rotates into the marked local pair.

Consequently on $`N=2^n`$ addresses the product frontier survives, and one simultaneous resource point is

```math
F=O(\sqrt N\,n^{1/4}),\qquad K=O(\sqrt N/n^{1/4}).
```

The [full extension](../science/random_regrouping.md) proves the statement, all physical charges, calibration precision and hard-cap sufficiency. The [sister project](https://github.com/GoGoKo699/Forward-Only-Oracle-Phase-Cleaning) explains the phase moments and why an arbitrary-input clean-channel lower bound does not transfer directly to search.
