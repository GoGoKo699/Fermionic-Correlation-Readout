# From Watrous to local fermionic readout

The educational anchor is John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018). Read the [author's manuscript](https://johnwatrous.com/wp-content/uploads/TQI.pdf) alongside the [30-milestone map](MILESTONES.md). The [Bravyi supplement](BRAVYI_BRIDGE.md) develops the fermionic linear optics and occupation projections used in the proofs.

| Section | Read for | Use here |
| --- | --- | --- |
| §2.3.1, pp. 100–104 | Measurement operators and their outcome probabilities | Pull a terminal occupation effect back through a Gaussian circuit. Sum effects over the occupation records with the same parity score. |
| §3.2.1, pp. 140–144 | Fidelity to a pure target | Relate Watrous's fidelity convention to the squared fidelity $`\mathrm{tr}(\rho\Pi_E)`$ for a rank-one target. For a partial matching the same quantity is a subspace overlap. |
| §6.3.1, pp. 359–367 | Bell pairs, Bell outcomes and teleportation | Track how known link correlations and locally measured outcomes recover information across a path. Compare the qubit Bell syndrome with the fermionic signed product of local bilinears. |

## From outcome effects to a parity score

Let $`E_z`$ be the effect of a complete terminal occupation record, and assign its score $`y_z\in\{-1,1\}`$ according to the signed path product. Watrous's measurement rule gives the mean as

```math
\sum_z y_z\,\mathrm{tr}(\rho E_z)
=\mathrm{tr}\!\left(\rho\sum_z y_z E_z\right).
```

The [one-path calculation](../science/protocol.md#one-target) identifies the operator on the right with $`i\gamma_a\gamma_b`$. It uses the prescribed signs of the Gaussian Bell links. At the same time, the [copy converse](../science/converse.md) tracks the entire family of occupation effects through the circuit. Their Gaussian covariances quantify how much of a list of bilinears a single shot reveals.

## From a full noisy record to one sign

In [optimal noisy readout](../science/noisy-readout.md), the full terminal word still indexes one probability per measurement effect. On inputs $`\rho_\theta=(I+\theta P)/2^n`$, each probability is affine in $`\theta`$. The covariance proof bounds each slope relative to its baseline probability. Use those normalized slopes to construct a stochastic postprocessing rule from one biased binary sign to the full word. Check that the rule is independent of $`\theta`$ and remains valid when the circuit is chosen from the previous words.

## From a signed matching to a fidelity

For the projector $`\Pi_E=\prod_{e\in E}(I+G_e)/2`$, select a random subset of the matching and estimate its product. That product has the same Majorana support after re-pairing the selected indices in order. Exchanging the indices contributes a known sign. For example, on a line with at least four modes, compare the product of the pairs $`(1,5),(3,7)`$ with the product of $`(1,3),(5,7)`$. There is one transposition, so the second product with a minus sign estimates the first. The original pairs both cross the link after site two. The new pairs use separate links.

Use the [fidelity protocol](../science/dimer-fidelity.md) to check the sign and link count for any chosen subset. The target projector is a uniform sum of these signed products, so a bounded score for each term gives an overlap estimate after averaging over fresh copies.

[Quantum-Magic-Batch-Fidelity](https://github.com/GoGoKo699/Quantum-Magic-Batch-Fidelity) expands a product magic-state projector and orders the selected sites to use link-disjoint path segments. Its qubit protocol uses Bell paths to read commuting line syndromes and combines two fixed terminal settings into an unbiased estimate of the selected magic-axis product. Here the local records are fermion occupations and the sign is fixed by the Majorana algebra.
