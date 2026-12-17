# Ordinary access, resources, and exterior lift

## 1. Ordinary basis-phase access

A supplied ordinary diagonal oracle need not admit controlled unknown operations. For each desired relative-phase call, let the logical branch label choose either its active address or a selected reference address $`r`$ when inactive. Compute that address reversibly into the physical query register, make exactly one ordinary call, and uncompute the register. In a diagonal assignment with eigenphases $`\lambda_j`$, this multiplies the active branch by $`\lambda_j`$ and the bypassed branch by $`\lambda_r`$. The common factor $`\lambda_r`$ is unobservable, and the active branch sees the relative phase $`\lambda_j/\lambda_r`$. For an inverse call the corresponding phases and common factor are inverted. Each lifted call consumes exactly one call in the original direction, including when all branches bypass. No extra call to synthesize a controlled unknown gate is used.

For the single-mark promise a uniform random reference is unmarked with probability $`1-1/d`$. The verified-candidate version of [the walk](cavity_walk.md) works for $`d\ge3`$ and can use a fresh independently selected reference in each trial. Given a candidate $`j`$, choose two distinct comparator addresses other than $`j`$. For each comparator $`h`$, prepare $`(|j\rangle+|h\rangle)/\sqrt 2`$, apply one ordinary query and measure in the relative plus/minus basis. The minus probability is

```math
\frac14|\lambda_j-\lambda_h|^2.
```

It vanishes when the phases agree and is at least $`1/4`$ otherwise under the promised phase interval. Accept the candidate only when each comparator test has given a minus outcome within a fixed number of repetitions. An unmarked candidate has at least one unmarked comparator and hence cannot be accepted. A marked candidate passes both tests with constant probability bounded away from zero. Taking the comparator calls in the more plentiful direction adds only a constant number of calls per trial in that direction. Under a good reference, the walk proposes the marked address with constant probability, so repeating the entire verified trial a fixed number of times attains bounded error, even though a bad reference may destroy walk resonance. The same comparison rule gives a one-direction direct scan. These are ideal-gate zero-false-positive statements; gate-synthesis error is separately bounded.

At $`d=2`$, a globally equivalent description can interchange the two address labels and invert the relative phase, so ordinary queries cannot identify the designated marked label from the stated promise. They still certify whether the two eigenphases are distinct by repeating the single plus/minus comparison. This distinction matters because the exterior extension below asks for certification, not label recovery.

## 2. Unknown-eigenbasis certification promise

Consider a separate, permutation- and global-phase-invariant decision problem. The supplied $`d`$-dimensional ordinary unitary is promised to be either

```math
U=e^{i\gamma}I
\qquad\text{or}\qquad
U=e^{i\gamma}\big[I+(e^{i\theta}-1)|v\rangle\langle v|\big],
\quad \theta\in[\pi/3,5\pi/3],
```

with arbitrary unknown normalized eigenvector $`v`$ and global phase $`\gamma`$. The goal is only to distinguish scalar from nonscalar. There is no supplied eigenbasis, controlled unknown unitary, or convention making the global phase observable. The exact diagonal reduction and preparation circuit used here are inherited from [Forward-Only-Trace-Estimation at commit 21c0bd1643bba662f6200ead80e7a5245707fcb1](https://github.com/GoGoKo699/Forward-Only-Trace-Estimation/tree/21c0bd1643bba662f6200ead80e7a5245707fcb1), specifically its [diagonal reduction](https://github.com/GoGoKo699/Forward-Only-Trace-Estimation/blob/21c0bd1643bba662f6200ead80e7a5245707fcb1/science/DIAGONAL_REDUCTION.md) and [resource account](https://github.com/GoGoKo699/Forward-Only-Trace-Estimation/blob/21c0bd1643bba662f6200ead80e7a5245707fcb1/science/RESOURCE_ACCOUNT.md). The new use is to transfer the separate forward/inverse search-budget law to this restricted spectral certification promise, not to reassert the reduction as a new discovery.

## 3. Exact exterior reduction in both directions

Prepare $`d`$ distinguishable data slots in the full exterior state in a known basis,

```math
|A_d\rangle=\frac1{\sqrt{d!}}\sum_{\pi\in S_d}\mathrm{sgn}(\pi)
  |\pi(0)\rangle\cdots|\pi(d-1)\rangle.
```

Here $`S_d`$ denotes the permutation group. The full exterior power is one-dimensional, and for every unitary basis change $`V`$,

```math
V^{\otimes d}|A_d\rangle=(\det V)|A_d\rangle.
```

Consequently the same state, up to one global phase, is the signed uniform superposition of all product assignments of any orthonormal eigenbasis $`\{|v_i\rangle\}`$ of $`U`$ to the data slots. The product assignments are orthogonal even when eigenvalues coincide. No procedure for learning that basis is required.

Let $`\lambda_i`$ be the eigenvalue on $`v_i`$. For a logical query label $`j`$, apply the known swap of slots 0 and $`j`$ conditioned on $`j`$, invoke the ordinary unknown unitary on physical slot 0, then undo the swap. With the lower sign denoting inverse access, for a particular ordered eigenbasis assignment $`|v_\pi\rangle=\bigotimes_{l=0}^{d-1}|v_{\pi(l)}\rangle`$ this acts as

```math
|j\rangle|v_\pi\rangle\longmapsto
 \lambda_{\pi(j)}^{\pm1}|j\rangle|v_\pi\rangle.
```

Thus the work register on this orthogonal assignment experiences precisely an ordinary diagonal oracle, or its inverse. Bypassed branches route instead to the reference slot as in Section 1; every physical slot-zero invocation of $`U`$ costs one forward call, and every invocation of $`U^\dagger`$ costs one inverse call. All other operations are known swaps, work-register gates or measurements. No fractional call, controlled unknown gate or extra calibration query is implicit in the transfer.

For any sequence of diagonal-algorithm operations with fixed classical history, each exterior assignment is unchanged as a data vector while its work-register vector evolves under the corresponding diagonal instance. Including its signed amplitude, the final state for a fully coherent history has the form

```math
\frac1{\sqrt{d!}}\sum_{\pi\in S_d}\mathrm{sgn}(\pi)
 |v_\pi\rangle\otimes|\psi_{D_\pi}\rangle,
\qquad D_\pi=\mathrm{diag}(\lambda_{\pi(0)},\ldots,\lambda_{\pi(d-1)}).
```

Tracing out the exterior data removes every cross term between different assignments. For intermediate measurements, the same expansion holds for each unnormalized outcome branch using the corresponding work-register Kraus operators. The probabilities of complete classical histories, including adaptive direction choices, are exactly averages of the diagonal-algorithm probabilities. The mathematical permutation variable is not an observed label or supplied side information. If the algorithm repeats trials while keeping the same exterior state, success can be bounded on each fixed assignment with fresh logical references and trial randomness. Alternatively, reinitializing the exterior state per trial only multiplies the preparation cost by a constant at fixed error.

Under the scalar promise, every diagonal instance is scalar. Under the rank-one defect promise, every instance has one marked slot, and the defect phase relative to the other slots satisfies exactly the promised interval. Apply the ordinary diagonal verified search of Section 1 for $`d\ge3`$ and output `nonscalar` precisely on verified label recovery. Success bounds hold in every assignment, so they also hold for their average. For $`d=2`$, the one-comparison certification test suffices. Because every physical call retains its direction, the upper bounds on hard caps are exactly those of the ordinary diagonal algorithm; fixed verification overhead is already charged. The lower bound applies by restricting any spectral certification algorithm to the known-basis diagonal subclass, even allowing it stronger controlled access and arbitrary ancillas. The same asymptotic directional product frontier therefore holds for this restricted ordinary spectral certification task.

## 4. Known resources and precision

Write $`n=\lceil\log_2d\rceil`$. The inherited exterior-state preparation uses only known inputs and gates: insert the next known basis label into the signed uniform exterior state on the current slots by coherently swapping it with each possible slot, applying the sign of the transposition, and erasing the index by reversibly locating that unique new label. The conditional index preparation and slot scans cost $`O(kn)`$ elementary known operations for insertion step $`k`$, giving $`O(d^2n)`$ known gates total. There are $`dn`$ data qubits plus $`O(n)`$ reusable clean scratch. This is a conservative known-circuit count, not an optimal antisymmetric-state preparation theorem.

For a general logical address selected in superposition, find its slot via a reversible scan over $`d`$ possible indices, implement the controlled slot swap of $`n`$ qubits, and uncompute the selector. This costs $`O(dn)`$ known elementary gates per physical call, including the reverse routing. The grouped walk adds polynomial-logarithmic overhead per call for reversible known address logic and its known mixing and reflection. For powers of two, its basis-address live width and known gate bounds follow directly from [the walk resource account](cavity_walk.md); the exterior data dominates peak width in the unknown-eigenbasis variant.

| Resource | Known-basis implementation, powers of two | Exterior certification implementation, powers of two |
| --- | --- | --- |
| Forward/inverse oracle uses | $`F,K`$ | $`F,K`$ |
| Peak quantum width | $`O(n)`$ | $`O(dn)`$ |
| Known initialization gates | $`O(n)`$ | $`O(d^2n)`$ |
| Known gates over the run, ideal known rotations | $`O((F+K+1)n)`$ | $`O(d^2n+(F+K)dn)`$ |

The table counts the actual queries made by the chosen search algorithm, including candidate verification and any padding. It uses a fixed-error constant repetition count. Known preparation and swaps do not consume either unknown-oracle direction. For non-power-of-two dimensions, reversible validity controls keep every physical selected label in the legal range, and known arithmetic has at most polynomial-logarithmic overhead per call.

A finite universal elementary gate set approximates nonexact known rotations. If $`G_{\mathrm{known}}`$ is a bound on the number of ideal known gates, allocate operator-norm error at most $`\delta/G_{\mathrm{known}}`$ to each nonexact gate with a fixed total $`\delta`$ below the success margin. Telescoping over the complete circuit, including measurement instruments and adaptive records, bounds the final output-distribution error by $`\delta`$. This gives at most polylogarithmic precision overhead in the known gate count with standard finite-gate synthesis. In a padded encoding, keep validity predicates exact and synthesize controlled rotations on the permitted support as in the inherited resource account, avoiding any assumption about oracle action on unused encodings. These estimates concern known-control precision only, not noise in the supplied oracle.

The exterior lift certifies a scalar versus a single rank-one phase defect. It does not establish an unrestricted spectrum-testing theorem, recover a classical label for an unknown eigenvector, or claim an end-to-end time or gate advantage for a large physical system. The width and deterministic preparation cost can be exponential in $`n`$ and are genuine additional resources.

[Model](model.md) · [Upper bound](cavity_walk.md) · [Lower bound](lower_bound.md) · [Related work](../references/RELATED_WORK.md)
