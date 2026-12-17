# Understanding map — 30 milestones

The first 12 milestones build the language of the problem: states, interference, spectral walks, query costs and indistinguishability, culminating in the imbalance question. The next 18 follow the contribution: the grouped local mechanism forms a resonant walk; the converse builds a block inequality and assembles a hard-budget proof; the final synthesis extends both sides to static quadratic address phases.

The targets are about the project itself. The [educational anchor](EDUCATIONAL_ANCHOR.md) provides the standard foundations and section-level links. The scientific pointers below identify the authoritative derivations and qualifications.

## Phase I — Background/preliminaries (M01–M12)

### M01 — Quantum amplitudes and orthogonal labels
- **Central question:** What does a superposition over addresses actually encode?
- **Understanding target:** Distinguish a normalized vector's complex amplitudes from the probabilities of computational-basis outcomes; identify distinct basis labels as orthogonal states.
- **Dependencies and story role:** None; establishes the individual address and register as mathematical objects.
- **Conceptual connection:** A marked amplitude can change phase without changing the probability of observing its address immediately.
- **Source pointers:** Anchor §1.1, quantum states; [model](../science/model.md#promise-and-target), address basis and oracle.

### M02 — Unitaries, inverses and coherent control
- **Central question:** What are an oracle call and its reverse?
- **Understanding target:** Explain unitary norm preservation, the conjugate transpose as the inverse, and the distinction between controlled operation and measuring its control first.
- **Dependencies and story role:** M01; introduces operations on the states.
- **Conceptual connection:** On a marked component, the two directions multiply by reciprocal unit-circle phases; on bypassed components nothing happens.
- **Source pointers:** Anchor §§1.2–1.3; [model](../science/model.md#oracle-access-and-accounting), allowed oracle calls.

### M03 — Interference makes phase observable
- **Central question:** How can an unobserved relative phase influence a measured bit?
- **Understanding target:** Explain how a Hadamard pair recombines phase-shifted paths, producing outcome probability proportional to one minus the cosine of their phase difference.
- **Dependencies and story role:** M01–M02; supplies a one-call primitive.
- **Conceptual connection:** A promised phase separation makes a direct address test succeed with constant probability while the null never announces a mark.
- **Source pointers:** Anchor §16.1 (Eqs. 16.1–16.3); [tutorial](TUTORIAL.md#the-search-problem), local test; [model](../science/model.md#promise-and-target).

### M04 — Reversible address routing
- **Central question:** Can a physical oracle port operate on a coherently selected address without a large lookup memory?
- **Understanding target:** Distinguish the logical address/tag label from the temporary physical oracle register; explain reversible routing, query, and uncomputation.
- **Dependencies and story role:** M01–M02; introduces the cost-aware circuit view rather than treating every logical address as a separate port.
- **Conceptual connection:** Known index arithmetic permits disjoint logical paths to share one controlled physical query.
- **Source pointers:** Anchor §1.4; [resources](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources), register and routing account.

### M05 — Reflections and uniformly prepared states
- **Central question:** Why does reflection about a superposition couple components?
- **Understanding target:** Derive the sign flip on the direction parallel to a reference vector and identity action on its orthogonal complement; identify how preparing/unpreparing the reference implements the reflection.
- **Dependencies and story role:** M01–M04; provides the known mixing operation for search.
- **Conceptual connection:** The global baseline reflection is inexpensive and later couples an unmarked uniform mode to the marked resonant mode.
- **Source pointers:** Anchor §§18.2–18.3; [cavity walk](../science/cavity_walk.md#1-one-walk-step), walk reflection.

### M06 — Eigenmodes of a discrete-time walk
- **Central question:** What governs the effect of repeating a unitary step?
- **Understanding target:** Decompose a state into orthogonal eigenmodes and explain phase accumulation, invariant subspaces and the relevance of eigenvalue separation.
- **Dependencies and story role:** M01–M02, M05; moves from one-step operations to many-step dynamics.
- **Conceptual connection:** A marked mode isolated from other eigenvalues can interact with a nearly degenerate unmarked mode without substantial mixing into off-resonant states.
- **Source pointers:** Anchor §§18.1–18.3; [cavity walk](../science/cavity_walk.md#2-exact-resonance-without-estimating-the-phase), spectral analysis.

### M07 — Ordinary search and amplitude amplification
- **Central question:** Why does binary marked search need only order square-root time in the number of addresses?
- **Understanding target:** Explain how repeated coherent steps rotate between a broadly distributed state and a marked direction with initially small overlap; distinguish this from independent sampling.
- **Dependencies and story role:** M03, M05–M06; establishes the conventional search mechanism and benchmark.
- **Conceptual connection:** The later grouped walk must recover a rotation despite the unknown oracle phase.
- **Source pointers:** Anchor §§19.1–19.3; [model](../science/model.md#directional-query-frontier), frontier endpoints.

### M08 — Fixed unknown phase versus uncertain independent noise
- **Central question:** Why is standard phase-flip search not automatically the right model here?
- **Understanding target:** Contrast a known binary phase, a single adversarial but coherent phase, and fresh stochastic changes; explain the constant phase gap and the null alternative.
- **Dependencies and story role:** M02–M03, M07; specifies the new information obstacle.
- **Conceptual connection:** All calls involve the same unknown phase, so coherent inverse cancellation is meaningful, but arbitrary phase matching cannot be assumed.
- **Source pointers:** Anchor §§4.3, 21.2 (standard phase access); [model](../science/model.md#promise-and-target), promise and exclusions; [related work](../references/RELATED_WORK.md).

### M09 — Count queries by physical direction
- **Central question:** What does an algorithm have to pay for?
- **Understanding target:** Define separate hard forward and inverse caps; distinguish a controlled but coherently skipped query from a classically omitted query; track known gates separately.
- **Dependencies and story role:** M02, M04, M08; turns the promise into a resource problem.
- **Conceptual connection:** A cheap inverse cannot be inserted for every forward call without changing the budget being studied.
- **Source pointers:** Anchor §§21.1–21.2; [model](../science/model.md#oracle-access-and-accounting), charged interface; [resources](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources).

### M10 — Fourier descriptions of phase-dependent amplitudes
- **Central question:** How can powers of a common unknown phase be tracked coherently?
- **Understanding target:** Recognize that each history contributes a power of the phase and orthogonal Fourier modes separate different net powers when integrated around the circle.
- **Dependencies and story role:** M01–M03, M08–M09; establishes the language for a direction-sensitive converse.
- **Conceptual connection:** A physical forward/inverse call increments/decrements an auxiliary integer in the proof; known gates leave that label unchanged.
- **Source pointers:** Anchor §4.1 and §21.3 (Fourier and polynomial ideas); [lower bound](../science/lower_bound.md#1-disturbance-in-a-forward-segment), Fourier counter.

### M11 — Distinguishability and hybrid comparison
- **Central question:** Why does a successful decision require the marked and null output states to differ?
- **Understanding target:** Relate a gap in measurement probabilities to a nonvanishing state distance; reason about telescoping a sequence of changes and applying a triangle inequality.
- **Dependencies and story role:** M01–M02, M09–M10; establishes the fundamental converse technique.
- **Conceptual connection:** Compare algorithms on the null trajectory rather than trying to anticipate unknown marked-state trajectories; the latter would depend on the very oracle being learned.
- **Source pointers:** Anchor §2.1, §§21.1, 21.6 and 23.3 (query lower-bound benchmarks); [lower bound](../science/lower_bound.md#3-from-the-phase-average-to-the-promise), discrimination and hybrid argument.

### M12 — The global resource question
- **Central question:** What changes when one direction is scarce?
- **Understanding target:** Explain why a direct scan is linear, why conventional binary search suggests a square-root scale, and why neither benchmark settles an unequal pair of charged budgets for a fixed unknown phase.
- **Dependencies and story role:** M01–M11; integrates the background to define the precise frontier problem.
- **Conceptual connection:** A valid solution must construct uniform search for unknown phase and exclude any bounded-error algorithm below the corresponding mixed-budget threshold.
- **Source pointers:** Anchor §§19.1–19.3, 21.1, 21.6; [model](../science/model.md#directional-query-frontier), theorem; [related work](../references/RELATED_WORK.md), neighboring oracle models.

## Phase II — Narrative/innovation (M13–M30)

### M13 — Baselines, witnesses and cavities
- **Central question:** How does grouping trade oracle directions for each other?
- **Understanding target:** Explain the group/slot partition, the functions of its three logical state types, and why initially only the uniform group baselines are occupied.
- **Dependencies and story role:** M04, M07, M09, M12; introduces the construct's local state space.
- **Conceptual connection:** The number of groups sets the amplification timescale, while the number of slots controls the cost of visiting every candidate coherently.
- **Source pointers:** Anchor §§18.1–18.2; [cavity walk](../science/cavity_walk.md#1-one-walk-step), register layout; [tutorial](TUTORIAL.md#four-addresses-one-marked-block), four-address example.

### M14 — The forward sweep
- **Central question:** How can many forward calls expose only the marked group/slot component?
- **Understanding target:** Derive the two-by-two marked matrix from a Hadamard-conjugated phase oracle; recognize why all factors on unmarked pairs cancel exactly.
- **Dependencies and story role:** M03–M04, M13; builds the first local dynamical operation.
- **Conceptual connection:** With exactly one mark, the complete forward sweep is identity off the marked baseline/witness pair despite using a shared baseline for each group's slots.
- **Source pointers:** Anchor §16.1; [cavity walk](../science/cavity_walk.md#1-one-walk-step), forward sweep.

### M15 — The inverse-tagged cavity
- **Central question:** Why introduce a second labeled path rather than undo every forward query?
- **Understanding target:** Describe one inverse call on all cavity-tagged addresses, then a known witness/cavity beam splitter; verify that the resulting local block is unitary.
- **Dependencies and story role:** M02, M04, M14; adds the rare inverse action.
- **Conceptual connection:** The cavity causes the phase-dependent return condition that a bare unknown phase flip would lack.
- **Source pointers:** Anchor §§1.2, 18.1; [cavity walk](../science/cavity_walk.md#1-one-walk-step), cavity operation; [resources](../science/cavity_walk.md#5-ordinary-calls-and-circuit-resources), inverse query.

### M16 — Exact resonance without phase estimation
- **Central question:** How can the marked block have exactly the same resonant eigenvalue for every promised phase?
- **Understanding target:** Eliminate the cavity coordinate from the eigenvalue-one equation and show how the resulting rational expression yields a consistent eigenvector; distinguish this algebra from an implemented oracle.
- **Dependencies and story role:** M06, M14–M15; locates the key new local spectral mechanism.
- **Conceptual connection:** One inverse creates a phase-independent eigenvalue without estimating the phase or implementing a rational function of the oracle.
- **Source pointers:** Anchor §18.3 (spectral reasoning); [cavity walk](../science/cavity_walk.md#2-exact-resonance-without-estimating-the-phase), marked-block eigenvalue-one calculation.

### M17 — Uniform overlap and spectral isolation
- **Central question:** Why does the resonant mode remain useful across the entire promise interval?
- **Understanding target:** Interpret the exact baseline weight $`q^2=(1-\cos\theta)/(10+2\cos\theta)`$; explain its lower bound, the substantial witness/cavity weight, and the gap to the other local eigenvalues.
- **Dependencies and story role:** M06, M08, M16; establishes both strength of coupling and stability of spectral separation.
- **Conceptual connection:** Exact resonance alone would be insufficient if the initial overlap vanished or nearby modes spoiled selective amplification.
- **Source pointers:** [cavity walk](../science/cavity_walk.md#2-exact-resonance-without-estimating-the-phase), marked eigenvector and gap; Anchor §18.3.

### M18 — Reduce the many-address walk
- **Central question:** Why can the full search dynamics be analysed in four dimensions?
- **Understanding target:** Identify the uniform unmarked baseline, marked baseline, witness and cavity directions; explain invariance and why unmarked witness/cavity outputs cannot arise from the intended initial state.
- **Dependencies and story role:** M13–M17; joins local spectral structure to the global baseline reflection.
- **Conceptual connection:** Symmetry and a unique mark reduce the relevant state space while retaining the physical query costs.
- **Source pointers:** Anchor §§18.2–18.3; [cavity walk](../science/cavity_walk.md#3-uniform-walk-amplification), reachable subspace.

### M19 — Coupling near the resonant eigenspace
- **Central question:** Why is the mixing rate proportional to the inverse square root of the group count?
- **Understanding target:** Identify the two-dimensional eigenvalue-one cluster at zero coupling, then explain how baseline overlap and reflection produce its first-order rotation with strength $`2q/\sqrt G`$.
- **Dependencies and story role:** M05–M06, M17–M18; gives the global amplification mechanism.
- **Conceptual connection:** The small coupling between a uniform initial mode and a localized marked mode replaces the usual binary-oracle rotation.
- **Source pointers:** Anchor §§18.3, 19.3; [cavity walk](../science/cavity_walk.md#3-uniform-walk-amplification), isolated-cluster perturbation.

### M20 — Uniform amplification despite unknown rotation speed
- **Central question:** How can an algorithm use the resonance without knowing when to stop exactly?
- **Understanding target:** Explain how the first-order approximation accumulates only small error over the useful number of steps, and how choosing a random iteration count obtains constant average witness probability uniformly.
- **Dependencies and story role:** M07, M17, M19; connects approximate dynamics to an implementable success guarantee.
- **Conceptual connection:** The phase gap gives a speed interval bounded away from zero; random timing avoids the unknown optimal measurement instant.
- **Source pointers:** Anchor §§2.1, 19.3; [cavity walk](../science/cavity_walk.md#3-uniform-walk-amplification), rotation estimate and random-time success.

### M21 — Readout and resource optimization by group count
- **Central question:** How does the clean walk become a two-direction search algorithm?
- **Understanding target:** Decode local witness/cavity labels, prove null invariance, use constant repetitions and combine the per-step charge with order square-root-of-groups steps; explain tuning both directions via group count and direct scanning.
- **Dependencies and story role:** M09, M13–M20; completes the clean upper bound.
- **Conceptual connection:** A clean walk certifies the correct address, not just an eigenphase, with a tunable forward-to-inverse ratio.
- **Source pointers:** [Cavity walk](../science/cavity_walk.md#4-choosing-the-budgets), [model](../science/model.md#directional-query-frontier), and [tutorial](TUTORIAL.md).

### M22 — Fourier counter and one-direction histories
- **Central question:** How can the converse compare all fixed phases in a single vector?
- **Understanding target:** Represent powers of the unknown phase by an integer counter, show that the zero mode of a forward-only block is a product of complement projections, and distinguish this proof register from a supplied oracle.
- **Dependencies and story role:** M09–M10; opens the asymmetric converse.
- **Conceptual connection:** A departure from zero cannot be reversed without an inverse query.
- **Source pointers:** Anchor §§4.1, 21.3; [lower bound](../science/lower_bound.md#1-disturbance-in-a-forward-segment).

### M23 — Projection-loss disturbance bound
- **Central question:** Why can a long forward block have linear rather than squared disturbance?
- **Understanding target:** Use the projection loss telescope, overlap geometry and Cauchy–Schwarz; derive the squared-distance upper bound by four times the null marked active weight.
- **Dependencies and story role:** M11, M22; establishes the quantitative local converse.
- **Conceptual connection:** Averaging the weight over the hidden mark divides total active-query cost by the dimension.
- **Source pointers:** [One-direction block lemma](../science/lower_bound.md#1-disturbance-in-a-forward-segment).

### M24 — Assemble the adaptive hard-cap hybrid
- **Central question:** Can measurements or adaptive direction choices evade the block argument?
- **Understanding target:** Preserve classical records, pad only for analysis, segment by inverse calls and telescope, using the null expected counts bounded by original hard per-history caps.
- **Dependencies and story role:** M09, M11, M22–M23; gives the general lower bound.
- **Conceptual connection:** Direction changes allow counter returns, but limit the number of independent one-direction blocks. Uniform success on a constant-measure phase interval gives nonzero average separation.
- **Source pointers:** [Adaptive segmentation and hybrid](../science/lower_bound.md#2-hard-caps-and-adaptive-directions), Anchor §§1.2, 21.2.

### M25 — Clean directional frontier and scope
- **Central question:** Why do the clean upper and lower bounds meet as a product?
- **Understanding target:** Exchange directions, combine the two cap inequalities and interpret the weighted optimum, one-direction and balanced endpoints. Distinguish the ordinary bare diagonal interface, response-bit interface, and exterior certification.
- **Dependencies and story role:** M21, M24; concludes the original theorem.
- **Conceptual connection:** The product frontier for a single unknown fixed-phase mark is not a noisy-channel or generic-spectrum theorem.
- **Source pointers:** [Model](../science/model.md), [converse](../science/lower_bound.md#3-from-the-phase-average-to-the-promise), [resource extension](../science/resources.md).

### M26 — The exact signed sweep and its limitation
- **Central question:** Can forward and inverse address-nuisance contributions cancel simultaneously?
- **Understanding target:** Count the signed singleton and pair moments of the five-offset four-bit example; verify its active group cover and extend to a strength-two orthogonal array. Explain why a rank obstruction for the deterministic translation template is not a search converse.
- **Dependencies and story role:** M02, M09, M13–M16, M25; connects the sister mechanism to the clean cavity walk.
- **Conceptual connection:** The common global phase across all routes permits exact grouped search without cleaning each probe individually.
- **Source pointers:** [Signed sweep and frontier](../science/random_regrouping.md#8-full-frontier-and-affine-grouping); [sister project](https://github.com/GoGoKo699/Forward-Only-Oracle-Phase-Cleaning/blob/main/science/signed-search.md).

### M27 — Charged coarse phase calibration
- **Central question:** How can the fixed low-degree nuisance be learned cheaply without knowing the marked phase?
- **Understanding target:** Rewrite Walsh degree two in Boolean monomials, estimate relative phases at unit and pair addresses with response zero, bound all circular residuals and charge all physical powers.
- **Dependencies and story role:** M03–M04, M09–M10, M26; provides the controlled-precision starting point for smaller groups.
- **Conceptual connection:** Only coarse fixed-nuisance learning is needed; it does not supply an inverse or independently estimate the unknown marking phase.
- **Source pointers:** Anchor §4.3; [coarse forward-only calibration](../science/random_regrouping.md#1-coarse-forward-only-calibration).

### M28 — Detach and reattach the marked resonance
- **Central question:** How can the same resonant mode follow changing groupings?
- **Understanding target:** Verify the known rank-one projection removes the baseline component of the exact marked eigenvector, and that a local inverse plus the forward complementary sweep reattaches it.
- **Dependencies and story role:** M13–M20, M27; supplies exact transport independent of the marking phase.
- **Conceptual connection:** Persistent local labels let random regrouping preserve a mean two-dimensional cavity rotation rather than lose the marked mode.
- **Source pointers:** [Compressed resonance](../science/random_regrouping.md#3-exact-compressed-resonance-and-regrouping) and [mean walk](../science/random_regrouping.md#4-coherent-amplification-despite-independent-regrouping).

### M29 — Mean-vector nuisance cancellation
- **Central question:** Why does coarse calibration suffice after random regrouping?
- **Understanding target:** Describe full-triple routing, exact matched local-inverse cleanup, and the three local nuisance-only inverses. Condition on the marked slot and bound the unmarked first-order mean; explain the marked first-order cancellation and quadratic remainder. Apply a contraction telescope and Jensen's inequality.
- **Dependencies and story role:** M19–M20, M27–M28; establishes the noisy search guarantee.
- **Conceptual connection:** No false marks are created. A mean-vector error bound replaces per-trajectory exact cleaning.
- **Source pointers:** [Physical noisy cycle](../science/random_regrouping.md#5-physically-realizable-noisy-cycle), [random residual errors](../science/random_regrouping.md#6-random-residual-errors-accumulate-quadratically), Anchor §2.1.

### M30 — Full frontier despite static quadratic nuisance
- **Central question:** How do the two constructions and inherited lower bound yield the unrestricted resource statement?
- **Understanding target:** Account for all charged calibration, sweep, inverse and dummy calls; derive the simultaneous $`O(\sqrt N n^{1/4})`$ and $`O(\sqrt N/n^{1/4})`$ budgets and full cap frontier. Explain 2-transitive affine routing, direction exchange, and the limitations of the query model.
- **Dependencies and story role:** M25–M29; synthesizes the clean and nuisance theorems.
- **Conceptual connection:** Exact common-moment sweeps address larger groups; the movable resonance and averaged perturbation bound repair small groups. Restricting to zero nuisance preserves the product converse.
- **Source pointers:** [Full frontier and affine grouping](../science/random_regrouping.md#8-full-frontier-and-affine-grouping), [model](../science/model.md), [verification](../verification/README.md).
