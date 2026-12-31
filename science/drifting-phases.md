# When the marked phase changes between calls

[Overview](../README.md) · [Starting result](lower_bound.md) · [Finite check](../verification/check_drifting_phases.py)

## A temporal promise

Use the [controlled single-mark problem](model.md). Before any random choices the adversary fixes a sequence ξₜ with |ξₜ| ≤ w ≤ 1. At query t the marked phase is π+ξₜ. A reverse call gives its inverse at that same time. The address is fixed or absent. The cost is a hard cap on total calls, with success at least 2/3 on every sequence. No marked-phase measurement is supplied.

Forward access alone costs Θ(√d + dw). Allowing both directions costs Θ(√d + dw²). In particular an uncertainty between d^(−1/2) and d^(−1/4) can leave quadratic speedup intact with direction control while ruling it out for one direction. This does not specify the entire frontier with unequal directional caps.

## Why short searches work

Start uniformly and run L ordinary Grover steps, then measure a candidate. Use a controlled call on that basis address in an interferometer. Under the null or a wrong candidate the minus outcome is impossible. On the marked address it occurs with probability at least cos²(1/2).

For forward calls compare with the ideal trajectory. Just before step t starting from t=1, its marked amplitude is at most (2t−1)/√d. A hybrid expansion using the ideal prefix and the actual suffix bounds the final vector error by wL²/√d. For L at most a small constant times √d the ideal final marked amplitude is at least L/√d. Thus a sufficiently small constant times min(√d,1/w) steps succeeds with probability Ω(L²/d).

For two directions toss an independent fair coin at each step. Averaging over this coin multiplies the marked-to-unmarked coherences by −cos ξₜ. This is exactly a mixture of the ideal phase flip and identity with failure probability (1−cos ξₜ)/2 ≤ w²/4, also on entangled inputs. Since the schedule is oblivious the averaged trajectory contains the entirely ideal trajectory with weight bounded below for L up to a small constant times min(√d,1/w²). The same Ω(L²/d) success follows. In each case use O(d/L²) fresh trials with verification. If rounding leaves fewer than one step, directly verify random addresses in O(d) calls. Interpret inverse widths as infinite at zero.

## Matching obstructions

The ideal oracle forces Ω(√d). For forward access, the subclass with a constant phase gives Ω(dw) by the [full-circle inequality](lower_bound.md) with no inverse calls. With both directions choose independent fixed-in-advance errors uniformly from {−w,w}. Conditional on the past, either direction gives the same faulty oracle, with failure probability p=(1−cos w)/2. This uses a classical choice of direction per call, as in the original model. Coherent superpositions of the two directions in a single call are excluded.

For completeness the [Regev–Schiff progress argument](https://arxiv.org/abs/1202.1027) also covers the controlled interface. Purify known operations and represent each marked state as a pure subnormalized branch plus a positive remainder. For active-mark projector Pₓ, the faulty channel maps a vector v to the projector on v−2(1−p)Pₓv plus the positive term 4p(1−p) times the projector on Pₓv, using unnormalized projectors. Retain the first vector. The null vector u remains normalized. One call increases squared distance between these vectors by at most

```math
4(1-p)\,\mathrm{Re}\langle P_xu,P_xv\rangle-4p(1-p)\|P_xv\|^2
\le \frac{1-p}{p}\|P_xu\|^2.
```

Sum over x using orthogonal active projectors. At the end the decision gap forces a constant distance for every x, since fidelity to the null is at least |⟨u,v⟩|². Thus Ω(dp/(1−p)) calls are necessary. The averaged noisy experiment is a lower bound for worst-sequence success. The directional distinction arises from converting a coherent offset to a stochastic error. For related random phase noise see [Shenvi, Brown and Whaley](https://arxiv.org/abs/quant-ph/0304138).
