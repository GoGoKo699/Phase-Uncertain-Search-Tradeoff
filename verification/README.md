# Reproducible finite checks

These checks accompany the analytical proofs in [science](../science/). They
use finite matrices, small explicit logical circuits and seeded test instances.
They are not a proof of the asymptotic or uniformly adversarial guarantees.

## Run

From the repository root, with Python 3.10 or later:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_signed_walk.py
python verification/verify_random_regrouping.py
```

No quantum SDK, hardware, data download or oracle-provider account is
needed. The script exits nonzero on a failed assertion. It uses a numerical
absolute error tolerance of 2e-10 for the identities tested, with deterministic
random seeds where samples are generated. Last tested with Python 3.12.16 and
NumPy 2.3.5; small differences in floating-point output on other systems are
expected.

## What is checked

| Check | Included | What is not certified |
| --- | --- | --- |
| Global grouped circuit | Build all known pair mixers, routed phase diagonals and the cavity rotation on the full logical baseline/witness/cavity space. Compare with the predicted marked block and unmarked blocks, for both direction assignments. Include the null, non-power-of-two address counts, bypassed padding, and absence of returned wrong addresses during ideal walk evolution. | Compiled hardware gate errors or every possible dimension. |
| Ordinary reference and validation | Route bypasses to an explicitly unmarked reference and compare complete walk matrices up to a scalar phase. Test ordinary candidate validation against two distinct other addresses in dimensions 3, 4 and 7, with both directions and a scalar phase on the physical oracle. | Walk success conditional on choosing a *marked* reference; the candidate validation prevents an incorrect ideal output regardless of choice. |
| Resonance and amplification | Normalize the explicit marked eigenvector and check eigenvalue, determinant, trace, baseline overlap and remaining eigenvalue gap. Average witness-plus-cavity output over all integer times from zero to the prescribed maximum, using a spectral finite sum and direct recurrence cross-checks. | Uniform success for every phase between sampled points, every dimension or arbitrarily many iterations. |
| Hard caps | Evaluate the worst-case cost of a concrete five-trial scan or finite walk budget, including each query, with either direction as the majority. Count only candidates whose two maxima fit the requested caps. | A fitted sharp finite constant or a proof that every admissible mixed-regime cap pair succeeds. |
| Fourier counter | Explicitly shift an integer-indexed coefficient array at a projected active address, never wrapping the counter. Check the zero-mode product, loss telescope, block disturbance inequality and summed null activity. Include a padded schedule controlled by two immutable records with independently verified per-record caps. | All arbitrary adaptive instruments or schedules. The general hard-cap argument is analytical. |
| Exterior lift | Prepare the complete signed permutation state on two, three or four physical slots. Apply known controlled slot swaps, an actual dense ordinary unitary (in a seeded unknown basis), its inverse, and intervening work-register unitaries. Compare the reduced work state to the exact permutation mixture. | The full exterior preparation circuit's elementary gate counts, large-dimensional simulation, or unknown eigenvector recovery. |

The global circuit checks represent reversible address routing by its exact
action on the logical basis with clean scratch returned. The explanatory
[model](../science/model.md) supplies its physical query accounting.

## Observed check output

```text
global grouped + padding: 490 cases; ordinary-reference equivalence: 490 cases
ordinary candidate validation: 5456 cases; min true accept with 5 tests per comparator=0.581704140
local resonance: 633 phases; min q=0.213200716; min spectral gap=1.632993162
random-time mean: 7596 instances; min=0.386996478; at G=2, theta=1.333431549
hard cap candidates (both orderings): 5228; ideal scan bound=0.762695312
Fourier blocks: 1080 cases; padded records active F=1.700000, K=1.650000 under hard caps (3,2)
exterior ordinary routing / permutation mixture: 6 cases
All finite numerical checks passed.
```

The random-time computation uses 601 equally spaced phases, including both
endpoints, plus 32 pseudorandom phases in the promised interval. Tested group
counts range from 2 to 1,000,000; each time average includes both endpoints of
the integer iteration interval. The reported minimum is a minimum **only over
these instances**. The proof of the fixed-error query frontier, including its
finite-size scan fallback, does not rely on this empirical minimum.

## Quadratic nuisance extension

Run the two additional scripts above for the [signed-sweep and randomized-regrouping proof](../science/random_regrouping.md).

- `verify_signed_walk.py` checks signed Walsh identities, active-slot coverage, linear arrays on 2–32 bits, and the full 36-dimensional physical reduction for all sixteen marks plus null and six phases, with seeded real nuisance coefficients.
- `verify_random_regrouping.py` checks exact local transport, spectral gap and first derivative at 201 phases; rotation and mean residual derivative estimates for shrinking group coupling; affine 2-transitivity in two and three bits; and modular coarse calibration residuals on up to eight bits.

Observed results: maximum signed physical-versus-ideal matrix error 2.71e-15; minimum one-step success 0.0625; eighteen-trial lower bound 0.687044221282604. For the smallest tested group coupling 0.00012207, the clean rotation error was 0.00017157 and the normalized residual derivative bound was 3.5198. The 24 and 1344 invertible affine maps in two and three bits respectively gave uniform ordered-distinct image pairs. Modular calibration propagation passed on 2–8 bits.

These finite supporting tests do not prove a continuum of phases, an asymptotic bound or a hardware implementation. The analytical proof controls the independent-cycle mean-vector error and hard caps.

## Drifting phases

[Proof](../science/drifting-phases.md) · [Script](check_drifting_phases.py)

Compares complex amplitudes for the two possible directions with the exact averaged channel, and verifies that one direction does not produce the same density matrix.

Run with Python 3.11 or later with NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_drifting_phases.py
```

Expected output follows.

```text
Signed oracle mixture agrees at three nonzero widths
```
