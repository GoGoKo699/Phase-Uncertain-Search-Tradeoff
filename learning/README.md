# Learning the phase-uncertain search tradeoff

The project asks how much a scarce ability to reverse an oracle improves unstructured quantum search when the marked address announces itself through an unknown but fixed phase, even with a static quadratic address-phase nuisance in the response-bit interface.

## Reading routes

- **First encounter:** [Tutorial](TUTORIAL.md) — a concrete four-address walk, its measured output and its resource bill, followed by the ideas behind the clean proofs and nuisance extension.
- **Foundation to research:** [Educational anchor and bridge](EDUCATIONAL_ANCHOR.md) — selected sections of Andrew M. Childs's *Lecture Notes on Quantum Algorithms* (17 April 2025), and the mathematical steps needed to reach this project's model.
- **Complete conceptual map:** [30 milestones](MILESTONES.md) — 12 background/preliminaries and 18 narrative/innovation milestones, relating the local components to the global resource frontier, including randomized regrouping.
- **Exact account:** [model and theorem](../science/model.md), [cavity walk](../science/cavity_walk.md), [lower bound](../science/lower_bound.md), [static quadratic nuisance](../science/random_regrouping.md), [resource accounting](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources), and [related work](../references/RELATED_WORK.md).

The educational source supplies standard query complexity, interference and quantum walk foundations. The project's exact marked-block resonance and mixed-direction Fourier-counter bound are derived in the scientific account. The tutorial introduces their mechanisms; the full proofs carry the uniformity, resource and promise qualifications.

The [sister project](https://github.com/GoGoKo699/Forward-Only-Oracle-Phase-Cleaning) supplies Walsh-moment cleaning; here the marked resonance is transported across random groupings, making approximate charged phase learning sufficient for search.

## When the marked phase changes between calls

Why must the sign of each phase error be fixed before the algorithm draws a fresh direction coin?

[Starting result](../science/lower_bound.md) · [Solution](../science/drifting-phases.md) · [Finite example](../verification/check_drifting_phases.py)
