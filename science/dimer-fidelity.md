# Fidelity to a signed Majorana matching

Fix a known set $`E`$ of disjoint pairs of data Majoranas on the line. For an oriented pair $`e=(a,b)`$ with $`a\lt b`$, choose a known sign $`s_e\in\{-1,1\}`$ and put $`G_e=s_e i\gamma_a\gamma_b`$. The $`G_e`$ commute and square to the identity. Their joint positive eigenspace has projector

```math
\Pi_E=\prod_{e\in E}\frac{I+G_e}{2}.
```

For a perfect matching on $`2n`$ Majoranas, this projector is a pure fermionic Gaussian state of definite parity. Indeed, all nonempty products of the disjoint generators are traceless and the normalized expansion gives $`\mathrm{tr}(\Pi_E)=1`$. A partial matching gives a subspace projector. The estimation target is the overlap $`f_E=\mathrm{tr}(\rho\Pi_E)`$ for independently supplied copies of any physical state $`\rho`$.

**Ideal readout theorem.** The overlap admits an unbiased score in $`\{-1,1\}`$ per copy using site-local vacuum modes, at most one Gaussian gate across each link in one link layer, at most two on-site gate layers, and one terminal occupation round. At most two vacuum modes per site are needed. For tolerance $`a\gt 0`$ and failure probability $`0\lt \delta\lt 1`$, $`\lceil 2a^{-2}\log(2/\delta)\rceil`$ copies suffice.

## Choose a product and pair its support

Choose a subset $`S\subseteq E`$ by including each generator independently with probability one-half. If $`S`$ is empty, return $`+1`$. Otherwise, let $`v_1\lt \cdots\lt v_{2k}`$ be the indices of its $`2k`$ Majoranas, where $`k=|S|`$. List the selected original pairs in any order and keep the chosen orientation within each pair. Write $`\pi`$ for the permutation obtained by replacing each index in that list with its rank among the selected indices. The canonical anticommutation relations give

```math
\prod_{e\in S}G_e=\sigma_S\prod_{r=1}^{k}i\gamma_{v_{2r-1}}\gamma_{v_{2r}},
\qquad \sigma_S=\operatorname{sgn}(\pi)\prod_{e\in S}s_e.
```

Both products carry the same phase $`i^k`$. Exchanging two distinct Majoranas introduces a minus sign, giving the permutation sign. Exchanging whole pairs is even, so $`\sigma_S`$ is independent of the order used to list the original pairs. The right-hand pairing always joins consecutive selected Majoranas. Since a hardware cut separates a prefix of Majorana order from its suffix, at most one of these new pairs crosses any link.

## Measure the product on the line

Measure each pair on the right-hand side by the [Bell-path readout](protocol.md#one-target), and multiply the outcomes by $`\sigma_S`$. A pair on one site uses its data occupation. For each other pair, generate one Bell pair of vacuum ports on each link of its interval and use the signed on-site Majorana exchanges from the construction. Distinct pairs have disjoint Majorana supports. The Bell paths use separate ports and do not share links.

An interior site contains no selected Majorana for any other pair. A site can be the right endpoint of one path and the left endpoint of the next when its two Majoranas are separately selected. In that case the two endpoint exchanges use different Majoranas of the same data mode and different port modes. The exchanges act on disjoint Majorana planes and can be scheduled in two on-site layers to respect the physical mode constraint. Each exchange fixes the data Majorana used by the other and leaves the other port's measurement unchanged. Every local pair on a data mode uses both Majoranas on that site, so it has no other path endpoint there.

Write $`Y_r`$ for the signed product of occupation outcomes along path $`r`$. The link stabilizers have known signs and the measured site bilinears have disjoint Majorana supports. Applying the [one-path parity identity](protocol.md#one-target) on each path and multiplying therefore gives

```math
\mathbb E\!\left[\sigma_S\prod_{r=1}^{k}Y_r\mid S\right]
=\mathrm{tr}\!\left(\rho\prod_{e\in S}G_e\right).
```

This identity is an equality of expectations for arbitrary joint input states, including states with correlations between the paths. It follows from the product of the measured operators and their Bell stabilizers. Averaging over the uniform generator subsets gives $`f_E`$ by expanding $`\Pi_E`$. The mean of $`N`$ independent scores deviates by more than $`a`$ with probability at most $`2\exp(-Na^2/2)`$ by Hoeffding's inequality. Clipping the mean to $`[0,1]`$ preserves the error bound.

## Charge gates and reports

Let $`d_r`$ be the number of links in rematched pair $`r`$. The intervals give $`\sum_r d_r\le n-1`$. A nonlocal path needs $`d_r`$ Bell-preparation gates across links and $`d_r+1`$ on-site exchanges. A local pair needs no gate. Thus the total two-mode gate count is at most $`2(n-1)+|S|`$ per shot. With one port per used link at each endpoint, a site holds at most two vacuum modes. Classical processing takes $`O(n)`$ work. In particular, a scan assigns selected ranks and the cycle decomposition of $`\pi`$ gives its sign in linear time.

If every used occupation report flips independently with a known probability $`p\lt 1/2`$, the score for a chosen subset has contrast $`(1-2p)^{B_S}`$, where $`B_S=\sum_r(d_r+1)\le 2n-1`$ counts the distinct reports in its parity. Dividing by that contrast preserves unbiasedness and bounds the score magnitude by $`(1-2p)^{-(2n-1)}`$. For $`p=O(1/n)`$, the resulting additive copy bound retains its ideal order up to a constant. This is an upper bound for this calibrated estimator. The [terminal noise account](robustness.md#terminal-report-noise) describes attenuation for an individual path.

## Compare the readout tasks

The overlap is one scalar, computed from products of generators. For example, a matching that pairs every Majorana in the left half with one in the right half has $`n`$ original generators crossing the central link. The [copy bound for simultaneous bilinear estimation](model.md) grows with that cut congestion at fixed link capacity. A single overlap shot estimates one randomly selected product. Its ordered pairing may discard all the original pairs in a product while preserving the full supported Majorana monomial and its sign.

[Quantum-Magic-Batch-Fidelity](https://github.com/GoGoKo699/Quantum-Magic-Batch-Fidelity) uses the same approach of sampling a term in a target projector and pairing its ordered support. Its product-magic observable factorizes into single-qubit axes, so regrouping its factors needs no fermionic permutation sign. In this repository the regrouping gives a new low-congestion measurement for products of signed Majorana generators. The sister repository uses Bell paths to read commuting line syndromes. It combines two fixed terminal settings into an unbiased estimate of the selected magic-axis product. The [original projector expansion and pair circuit](https://github.com/GoGoKo699/Quantum-Magic-Batch-Fidelity/blob/819ad048a20b81c72586d21fcb1887ef1a8e52f5/science/circuit.md#estimate-the-global-overlap) give the starting point for that construction.

The uniform stabilizer-product expansion for a perfect matching is a case of [Flammia and Liu's direct fidelity estimation](https://arxiv.org/abs/1104.4695), since Majorana monomials map to signed Pauli strings under Jordan–Wigner. Here the protocol implements the same sampled observable with one Gaussian link layer and terminal occupations. [Wan, Huggins, Lee and Babbush](https://arxiv.org/abs/2207.13723) treat overlaps with general fermionic Gaussian targets using matchgate shadows. The support pairing here uses a target specified by a signed matching of the physical Majoranas.


[Clinton et al., Measurement schemes and Supplementary Note 4D](https://doi.org/10.1038/s41467-023-43479-6) give prior constant-depth non-crossing measurement routines for Jordan–Wigner encoded qubits. A single encoded Majorana monomial can also be read by measuring its Pauli factors in parallel. The circuit here uses native fermionic modes with parity-preserving Gaussian gates and occupation reports at fixed input positions.
