# Model and principal result

## Promise and target

Let $`d\ge2`$ be the number of address labels, with known orthonormal basis $`\{|0\rangle,\ldots,|d-1\rangle\}`$. The supplied unitary oracle is either the identity or a single fixed phase defect:

```math
O_{x,z}=I+(z-1)|x\rangle\langle x|,
\qquad z=e^{i\theta},\qquad
\theta\in[\pi/3,5\pi/3].
```

The address $`x`$ and phase $`\theta`$ are both unknown but fixed for the entire run. In particular the phase is separated from zero modulo $`2\pi`$ by a constant. There is exactly one marked basis address in the nonidentity case. The task is to output either `none` or an address: return `none` on the identity and return $`x`$ on the marked case, each with probability at least $`2/3`$ for every promised oracle. Distinguishing whether there is a mark, without recovering its address, is the weaker decision task. The [lower bound](lower_bound.md) already applies to decision.

## Oracle access and accounting

A forward call supplies $`O`$, and an inverse call supplies $`O^\dagger`$. Initially admit the controlled versions of both, with exactly one physical call charged in the corresponding direction for each controlled use. In particular a coherent skip, in which the query port is active in superposition with inactivity, does not reduce that charge. A classical branch may instead choose not to call the oracle.

The algorithm has hard caps of $`F`$ forward calls and $`K`$ inverse calls on every classical history. It can use arbitrary oracle-independent operations, finite ancillas, intermediate measurements, and classical adaptive decisions about which direction to query next or when to halt. The caps are worst-case counts, not expectations or costs of only successful branches. A coherently controlled sequence that physically invokes both directions is charged for both; no separate quantum switch is supplied that would discount the direction not selected in a superposition. No fractional powers of the unknown oracle, access to its generator, fresh independent phases, calibration of the phase, known marked direction, or free inverse synthesis are assumed.

The query theorem does not charge known gates as oracle calls. The constructive basis-address algorithm uses reversible index arithmetic, known pair rotations and a reflection on a known state. It does not need QRAM. Known gates, qubit width, precision and routing costs are separate resources, not evidence for an end-to-end speedup when implementing the oracle itself is expensive.

## Directional query frontier

There are absolute constants $`c,C>0`$ such that, for the promise above:

- Every bounded-error decision algorithm with hard caps $`F,K`$ satisfies

```math
(F+1)(K+1)\ge c d.
```

- Conversely, whenever nonnegative integer caps $`F,K`$ satisfy $`(F+1)(K+1)\ge C d`$, a bounded-error address-recovery algorithm exists within those caps.

Thus the optimal boundary of attainable budgets has product $`\Theta(d)`$; increasing either budget beyond that boundary is allowed. In particular, on the half where forward calls are at least as numerous as inverse calls, for a scale $`1\le k\le\sqrt d`$ the construction uses $`O(d/k)`$ forward and $`O(k)`$ inverse uses. One-direction scanning costs $`O(d)`$ with no calls in the other direction. The balanced regime costs $`O(\sqrt d)`$ of each direction. Replacing the oracle by its inverse exchanges the two halves: the phase interval is invariant under $`z\mapsto z^{-1}`$.

The [upper bound](cavity_walk.md) in the ideal known-gate query model can be arranged to have no false positives on the identity. Constant repetitions provide the required marked-case success. With small implementation errors, the usual telescoping bound accounts for their contribution to the final output error; exact zero false-positive probability is asserted only in the ideal model.

### Cost when inverses are more expensive

Give each forward call unit price and each inverse call price $`r\ge1`$. The optimal weighted query cost is

```math
\min_{\text{valid algorithms}} (F+rK)
=\Theta\!\left(\min\{d,\sqrt{rd}\}\right).
```

For the upper bound, use one-direction scanning or choose the mixed-budget scale of order $`\sqrt{d/r}`$ (when that exceeds a fixed constant). For the lower bound, the symmetry permits considering $`F\ge K`$ without increasing the weighted cost. If $`K=0`$, the product bound forces order $`d`$ forward calls. If $`K\ge1`$, then $`FK=\Omega(d)`$ and $`F+rK\ge2\sqrt{rFK}`$. The minimum of the two regimes gives the result. This is the weighted cost of discrete supplied calls, not a model of Hamiltonian interaction time or total physical runtime.

## Scope of ordinary access and spectral certification

Controlled access is used for the principal statement. For ordinary forward and inverse phase-oracle calls, reversible routing uses a uniformly random reference address on bypassed branches. The reference is unmarked with probability $`1-1/d`$ per trial. Verify a candidate against two distinct other addresses using a constant number of relative-phase interference tests; at least one comparator is unmarked if the candidate is unmarked, so false positives are impossible in the ideal circuit. A true candidate differs in phase from both comparators. This gives the same hard-budget orders for $`d\ge3`$, including the bad-reference event, as proved in [the circuit account](cavity_walk.md#5-ordinary-calls-and-circuit-resources). A supplied global phase is immaterial; no free controlled unknown gate is assumed. For $`d=2`$, ordinary access still certifies nontrivial relative phase but cannot identify the designated mark because interchanging labels and inverting their relative phase gives a globally equivalent oracle.

A [separate ordinary-oracle certification extension](resources.md) treats an unknown eigenbasis and the promise of a scalar unitary or a scalar times a single rank-one phase defect. Coherent routing through a prepared full exterior state implements a permutation of the logical diagonal oracle exactly. The decision is permutation- and global-phase-invariant, so its promised error and directional query costs transfer. That extension inherits substantial $`O(d\log d)`$ data width, deterministic $`O(d^2\log d)`$ known preparation gates, and $`O(d\log d)`$ known routing gates per query from the exterior reduction. It is a certification statement, not a claim to recover a classical eigenbasis label or handle arbitrary spectra.

## Extension: ordinary response-bit search with static quadratic nuisance

Use $`N=2^n`$ address labels and a response bit, with supplied oracle

```math
U|a,b\rangle=e^{ih(a)}z^{b[a=x]}|a,b\rangle,
\qquad \theta=\arg z\in[\pi/3,5\pi/3].
```

The null omits the marking factor. The unknown real function $`h`$ has Walsh degree at most two and is fixed throughout the run; the full inverse reverses both phases. Ordinary calls may route a branch to any physical address with response zero, but such calls are charged. No calibration oracle, fractional query, free skip or extra supplied resource is assumed. The extension uses ordinary charged response-zero queries to learn the nuisance approximately. The original clean theorem neither requires nor uses estimation of its unknown marking phase.

The [random-regrouping proof](random_regrouping.md) gives the same necessary and sufficient universal-constant hard-cap conditions, with product frontier $`(F+1)(K+1)=\Theta(N)`$, including $`F=O(\sqrt N\,n^{1/4})`$ and $`K=O(\sqrt N/n^{1/4})`$ together. The lower bound follows from the zero-nuisance subclass. Exact signed orthogonal-array sweeps cover large groups; coarse charged calibration, exact transport of the cavity eigenvector into local states, and independent random grouping cover the smaller groups. The proof uses first-order cancellation of errors on the averaged resonant subspace, not deterministic exact cleaning of every query. Reversible 2-transitive affine routing suffices.

This response-bit interface distinguishes a mark from an unmarked address even in dimension two. It does not alter the preceding limitation for the bare ordinary diagonal oracle or imply a quadratic-nuisance exterior lift.

## Outside the present theorem

The phase interval has fixed nonzero width and fixed separation from the identity. A narrower phase uncertainty interval, multiple marks, arbitrary phases across multiple marked labels, oracle-dependent gate errors, and fresh temporal noise define different promises. The optimal frontier in those generalizations is not established here.
