# Lower bound: a finite inverse budget

Consider the zero-or-one-mark promise in [the model](model.md). The marked oracle is

```math
O_{x,\theta}=I+(e^{i\theta}-1)|x\rangle\langle x|,
\qquad \theta\in[\pi/3,5\pi/3].
```

The null is identity. The same unknown phase and marked address are used throughout. We strengthen the access model to allow controlled calls in either direction, arbitrary known quantum processing and workspace, and classical adaptive direction selection. Every history obeys the hard forward and inverse caps $`F,K`$. A converse for distinguishing null from marked also applies to returning the address.

## 1. Disturbance in a forward segment

For the analysis only, average the phase uniformly over the full circle. Extend the algorithm's state by a Fourier counter, initially $`|0\rangle`$, in $`\ell^2(\mathbb Z)`$. A forward query increments the counter on the active marked address; an inverse query decrements it there. Known operations act trivially on the counter. In the phase representation the sector labelled by $`\theta`$ undergoes the original circuit with that phase; Parseval's identity equates squared norm in the counter representation to average squared norm in the phase representation.

Consider an all-forward segment run on a fixed pure null-history input $`|\psi\rangle`$ with counter zero. In the interaction picture of the null interleavings, let $`P_t`$ be the marked-and-active projection at slot $`t`$, and $`Q_t=I-P_t`$.

Since forward encounters can only increase the count, the zero-counter component is exactly

```math
|\phi_\ell\rangle=Q_\ell Q_{\ell-1}\cdots Q_1|\psi\rangle.
```

Let $`|\phi_0\rangle=|\psi\rangle`$ and $`|\phi_t\rangle=Q_t|\phi_{t-1}\rangle`$. Define

```math
r=1-\|\phi_\ell\|^2
 =\sum_{t=1}^{\ell}\|P_t\phi_{t-1}\|^2,
\qquad
S=\sum_{t=1}^{\ell}\|P_t\psi\|^2.
```

The equality for $`r`$ follows from the orthogonal projections. Telescoping the amplitude overlap and applying Cauchy–Schwarz gives

```math
a=1-\langle\psi|\phi_\ell\rangle
  =\sum_{t=1}^{\ell}\langle P_t\psi|P_t\phi_{t-1}\rangle,
\qquad |a|\le\sqrt{Sr}.
```

Nonnegativity of $`\|\psi-\phi_\ell\|^2=2\mathrm{Re}a-r`$ implies $`r\le2\mathrm{Re}a`$. Therefore $`r\le4S`$ and $`|a|\le2S`$, including the case $`r=0`$. The full counter-extended output $`|\Psi_x\rangle`$ and the null output $`|\psi\rangle|0\rangle`$ are normalized; their overlap is precisely $`\langle\psi|\phi_\ell\rangle`$. Hence

```math
\big\||\Psi_x\rangle-|\psi\rangle|0\rangle\big\|^2
=2\mathrm{Re}a\le4S .
```

The same estimate applies to a single inverse slot, whose zero-counter component is also the no-encounter projection.

Average over a uniformly random marked address $`x`$. At a given slot the different marked-address projections are orthogonal, and their sum over $`x`$ is the active-slot projector conjugated by the null interleavings. Thus the average of $`S`$ is at most the expected number of physical calls in this segment under the null divided by $`d`$. A scheduled controlled call is charged even when its quantum control skips the oracle; using the possibly smaller active probability in this estimate can only strengthen the bound.

## 2. Hard caps and adaptive directions

Purify intermediate measurements with permanent orthogonal classical-history labels. Regroup the query tree into $`K+1`$ forward segments separated by $`K`$ single-inverse slots. On each history a segment begins after the preceding inverse (or at the start) and ends before the next inverse (or after termination). Pad each segment to at most $`F`$ potential slots with controlled skips and pad missing inverse slots with skips.

This is a scheduling device for the converse, not an algorithm claiming free padding. On each history execute the original recorded-history decisions until the designated inverse slot is reached or the history terminates; keep inactive branches frozen at padding slots. Known isometries implement the processing conditioned on history; these may be extended to unitaries on additional scratch so that the interaction-picture projectors of Section 1 are well-defined. A permanent copy of each classical record ensures that histories that selected different directions do not interfere. Parallel physical ports may be serialized because their uses were charged separately. Coherently switching between forward and inverse with separately discounted counterfactual costs is not assumed.

Let $`f_i`$ be the expected number of original forward calls in segment $`i`$ under the null. Then $`\sum_i f_i\le F`$, even though the artificial padded schedule might have many more potential slots. The root-mean-square vector distance of each alternate segment from its null action on a null input is at most $`2\sqrt{f_i/d}`$. The corresponding bound for an inverse slot is $`2/\sqrt d`$ (inactive histories contribute zero).

Telescope the difference between the complete alternate and null circuits, replacing one segment at a time with preceding operations from the null circuit and following operations from the actual circuit. The following operations are isometries and preserve vector distances. Minkowski's inequality in the root-mean-square norm over marked addresses, followed by Cauchy–Schwarz, yields

```math
\begin{aligned}
\sqrt{\mathbb E_x
 \big\||\Psi_x^{\mathrm{final}}\rangle-|\Psi_{\mathrm{null}}^{\mathrm{final}}\rangle\big\|^2}
 &\le\frac{2}{\sqrt d}\left(\sum_{i=1}^{K+1}\sqrt{f_i}+K\right)\\
 &\le\frac{2}{\sqrt d}
      \left(\sqrt{F(K+1)}+K\right).
\end{aligned}
```

This permits arbitrary memory, interleavings, and classical adaptive directions. The expectation under the null was bounded by the original hard caps; this is not a theorem for an expected-budget alternative model.

## 3. From the phase average to the promise

For every allowed phase and address, a success probability of at least $`2/3`$ implies a difference of at least $`1/3`$ in the probability of the event “a mark is present” between the alternative and the null. The trace distance of the final purified states is at least that difference and is bounded above by their vector norm difference. Therefore the squared vector distance averaged over the full circle is at least

```math
\frac{2}{3}\left(\frac13\right)^2=\frac{2}{27},
```

since the allowed interval occupies two thirds of the circle. Phases outside the promise enter only the mathematical average; no success requirement is imposed there. The segment bound gives

```math
F(K+1)+K^2\ge d/108.
```

The promise is invariant under $`\theta\mapsto2\pi-\theta`$; exchanging forward and inverse directions gives

```math
K(F+1)+F^2\ge d/108.
```

If $`F\ge K`$, the first left side is at most $`2F(K+1)`$; if $`K\ge F`$, use the second. In particular every successful algorithm satisfies

```math
\boxed{(F+1)(K+1)\ge d/216.}
```

The [cavity walk](cavity_walk.md) attains the same product order. Inverse-only access does not suffice for robust quadratic search any more than forward-only access does; a fixed budget in one direction forces linear cost in the other.

For a narrower nonzero symmetric interval $`[\pi-\Delta,\pi+\Delta]`$, the same full-circle average gives the necessary product order $`\Omega(d\Delta)`$, alongside the ordinary Grover lower bound on total queries. A matching full two-parameter frontier as $`\Delta`$ shrinks is not claimed.

## 4. Physical interpretation

This is one fixed coherent noiseless oracle; no phase refresh, dephasing or stochastic error history enters the model. The Fourier counter records net marked encounters. An all-forward segment cannot send a positive encounter count back to zero, whereas an inverse slot permits amplitudes from distinct segments to interfere. The asymmetry is one of supplied query directions, not quantum noise.

[Model](model.md) · [Construction](cavity_walk.md) · [Related work](../references/RELATED_WORK.md)

## When the marked phase changes between calls

With an oblivious phase error bounded by w around π on each query, forward-only search costs order √d + dw calls while access to both directions reduces the cost to order √d + dw². See the [derivation and assumptions](drifting-phases.md).
