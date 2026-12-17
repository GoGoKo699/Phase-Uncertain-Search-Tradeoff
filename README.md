# Phase-Uncertain Search Tradeoff

A quantum algorithm can spend many forward queries but have only a few inverse queries. How much does the second direction buy when the marked phase is fixed but unknown?

## Result

Suppose the oracle on a known basis of $`d`$ addresses is either identity or
```math
O_{x,z}=I+(z-1)|x\rangle\langle x|,
\qquad z=e^{i\theta},\quad \theta\in[\pi/3,5\pi/3],
```
with one unknown marked address and a query-consistent unknown phase. Charge each physical forward and inverse call separately, including controlled calls. Hard worst-case budgets are $`F`$ and $`K`$.

The optimal bounded-error directional budget frontier is
```math
(F+1)(K+1)=\Theta(d).
```
More precisely, the product is at least a universal constant times the dimension for any decision algorithm, and a sufficiently large constant times the dimension suffices even for returning the address.

| Regime | Forward uses | Inverse uses |
| --- | ---: | ---: |
| No inverse access | $`O(d)`$ | 0 |
| Scarce inverse access | $`O(d/k)`$ | $`O(k)`$ |
| Balanced access | $`O(\sqrt d)`$ | $`O(\sqrt d)`$ |

The middle row uses $`1\le k\le\sqrt d`$; exchange the two directions for the other half. When an inverse costs $`r\ge1`$ times a forward call, the optimal weighted query cost is
```math
\Theta\!\left(\min\{d,\sqrt{rd}\}\right).
```

The upper bound is a grouped resonant cavity walk: one inverse query per step stabilizes an exact eigenphase for an entire group of forward probes despite the unknown phase. The lower bound purifies the unknown phase into a Fourier counter and bounds progress in single-direction blocks, including classical adaptive query schedules. These are supplied-oracle query bounds, not an end-to-end runtime or arbitrary-spectrum theorem.

## Read the argument

- [Model, theorem and scope](science/model.md)
- [Constructive grouped cavity walk](science/cavity_walk.md)
- [Directional lower bound](science/lower_bound.md)
- [Ordinary-call reduction and resource extension](science/resources.md)
- [Related work and boundaries](references/RELATED_WORK.md)
- [Reproducible verification](verification/README.md)
- [Learning route](learning/README.md)

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
