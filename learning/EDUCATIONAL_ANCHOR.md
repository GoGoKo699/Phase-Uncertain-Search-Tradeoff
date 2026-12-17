# Educational anchor and bridge

## Selected source

Andrew M. Childs, *Lecture Notes on Quantum Algorithms*, University of Maryland, version dated **17 April 2025**. [Author's PDF](https://www.cs.umd.edu/~amchilds/qa/qa.pdf) · [Author's index](https://www.cs.umd.edu/~amchilds/qa/).

The notes are a particularly direct route from quantum data and reversible circuits through interference, discrete-time walks, unstructured search, and black-box query lower bounds. These ideas are shared by the constructive and converse halves of the project. The bridge below identifies the additional research arguments; the notes do not establish the two-direction frontier.

## Relevant sections

Page numbers refer to the printed pagination of the specified PDF version. Linked page numbers point to the corresponding page in the author-hosted PDF.

| Section (printed page) | What it supplies | Where it enters the project |
|---|---|---|
| [§§1.1–1.4 (pp. 1–2)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=9) | State vectors, unitary circuits, gates and reversible computation | Address/tag/workspace encoding and oracle-independent arithmetic |
| [§2.1 (p. 7)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=15) | Accumulation of circuit errors | Telescoping known-gate approximation error and walk perturbation |
| [§4.1 (p. 17)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=25), [§4.3 (p. 19)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=27) | Fourier phase encoding and eigenphase estimation | Background for phase-dependent amplitudes, not a prescription to estimate the oracle phase |
| [§16.1 (p. 67)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=75) | Controlled-unitary interference and phase detection | One-call Hadamard test and the endpoint with no inverse access |
| [§§18.1–18.3 (pp. 81–83)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=89) | Discrete-time walks, reflections and spectral reasoning | Constructing a unitary step, then analysing its invariant subspace |
| [§§19.1–19.3 (pp. 87–88)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=95) | Unstructured search and amplitude amplification through walks | Quadratic search scale and rotating toward marked states |
| [§§21.1–21.3 (pp. 97–98)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=105) | Black-box model, phase queries and polynomial dependence | Resource accounting and Fourier-counter construction |
| [§21.6 (p. 100)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=108) and [§23.3 (p. 113)](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=121) | Lower bounds for standard unstructured search | Baseline for what a stronger, imbalance-sensitive converse must explain |

## Translate the model

| Object in the notes | Project convention |
|---|---|
| Search space of size $`N`$ | $`d`$ known address basis vectors |
| Marked set | Either empty or a single address $`x`$ |
| Standard bit oracle or corresponding phase query (§21.2) | $`O_{x,z}=I+(z-1)\lvert x\rangle\langle x\rvert`$, with one fixed unknown $`z=e^{i\theta}`$ away from 1 |
| One query count | Two caps $`F,K`$, charging each controlled or ordinary physical call by direction |
| Uniform superposition over the search space | A uniform superposition $`s`$ over group baselines |
| Search walk/reflection | $`W=(I-2\lvert s\rangle\langle s\rvert)M`$, where $`M`$ is a grouped cavity operation |

In conventional binary search the phase flip is known and its inverse equals itself. Here, the oracle's marked eigenvalue is unchanged between calls but unknown to the algorithm. Since its phase may depend on an adversarial choice, a known phase-matching rule or a free inverse cannot be assumed. The promises and the charged interface are specified in [model](../science/model.md).

## From the source to the constructive result

Standard search amplifies a small marked overlap into a large observed probability. The new difficulty is to obtain the right resonance without knowing the marked phase and without spending an inverse for every forward call.

1. **Local interference.** Apply a Hadamard, one controlled phase query, and an inverse Hadamard on baseline/witness pairs. In the marked block this gives
   ```math
   A_z=\begin{pmatrix}
   (1+z)/2 & (z-1)/2 \\
   (z-1)/2 & (1+z)/2
   \end{pmatrix}.
   ```
   This is a coherent counterpart of the Hadamard test from §16.1.
2. **Group arithmetic.** Query one slot across all groups at a time, sharing a physical port. A forward sweep costs one forward call per slot; the inverse port acts only on cavity-tagged addresses and costs one inverse call for the entire sweep.
3. **New resonance lemma.** The fixed cavity beam splitter and the inverse-tagged phase give the marked three-state unitary an eigenvalue exactly $`1`$ regardless of $`z`$. Eliminating a cavity coordinate in the eigenvector equation yields a rational function of $`z`$; there is no rational oracle being synthesized.
4. **New uniform perturbation argument.** Isolate that mode spectrally and couple it to the uniform unmarked baseline via reflection. For $`G`$ groups the coupling is of order $`1/\sqrt G`$. The phase gap bounds its coefficient away from zero, making a random number of order $`\sqrt G`$ steps suffice at all promised phases.

The exact statements and derivation are in [cavity walk](../science/cavity_walk.md). The [resource account](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources) explains why group arithmetic, beam splitting and reflection do not hide additional oracle calls. This differs from phase estimation in §4.3: there is no supplied marked eigenvector and no oracle power charged as a single unit.

## From the source to the converse

Standard query lower bounds give a square-root lower bound on the total number of queries; they do not distinguish forward and inverse charges. The phase-dependent amplitudes of §21.3 suggest a different representation: expand in the powers of an unknown complex phase on the unit circle. A forward marked call shifts the corresponding Fourier label up one; an inverse shifts it down one. Known gates do neither.

For a one-direction block starting on the null state, the zero-Fourier component is a chain of orthogonal complement projections. Its deviation has squared norm bounded by four times the total marked active weight on the null trajectory. This project-specific inequality is the key missing step beyond the notes. Reverse calls divide forward calls into blocks; telescoping the block bounds and exchanging directions gives the lower bound on the product of charged caps. The phase is integrated over the whole circle only in the analysis: the fixed promise interval has constant measure, and uniform success there forces constant separation in that integral.

See [lower bound](../science/lower_bound.md) for the proof including purified classical adaptation and hard per-history budgets. [Related work](../references/RELATED_WORK.md) identifies the external research context and separates the standard methods from the new claims.

## What this bridge does not imply

Ordinary binary search, unknown but consistent phase search, phase estimation with a known eigenstate, and search under fresh phase noise are different tasks. This work concerns the exact zero-or-one marked address with a fixed phase gap and separately charged calls; it does not establish a general noisy-oracle law, a multiple-mark search law, or a gate-level advantage when implementing the supplied physical oracle itself is expensive.
