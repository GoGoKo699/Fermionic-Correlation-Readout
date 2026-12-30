# A terminal record with phase sensitivity and zero cross-cut gates

The [cut bound](converse.md) forces the normalized effect of every separated terminal occupation record to have zero cross-cut covariance. This prevents recovery of a general unknown bilinear across that cut. A known family of Gaussian states can nevertheless carry a phase in products of even observables. Here a common reference for the two local pairing drives is essential. There is no shared state supplied to the receivers.

## Local circuit and observable

Take two length-L windows of the infinite half-filled hopping ground state, separated by R discarded sites with $`R\ge1`$. Imprint $`e^{i\theta N_A}`$ near zero. Each side may use arbitrary parity-preserving Gaussian circuits within its own window and report ideal terminal occupations. Internal depths are unrestricted.

Keep one site parity in A and the opposite in B, maximizing retained squared cross-correlation weight. The ground-state kernel vanishes on distinct sites of equal parity because it equals $`\sin(\pi(i-j)/2)/(\pi(i-j))`$. Each local marginal on the chosen modes therefore has correlation matrix equal to half the identity. Separate passive rotations diagonalize the cross block, giving $`\langle b_i^\dagger a_j\rangle=\delta_{ij}s_i e^{i\theta}`$ for ordered singular values. Anomalous contractions vanish. Wick factorization now holds across distinct two-mode blocks for products of even observables on disjoint groups of blocks, including the group measurements below.

For i and j consecutive in the sorted list let $`p_A=a_j a_i`$ and $`p_B=b_j b_i`$. On A measure $`p_A+p_A^\dagger`$, on B measure $`(p_B^\dagger-p_B)/i`$. On vacuum and double occupation each is an equatorial Pauli observable. A quadratic pairing pulse rotates the required quadrature to $`1-n_i-n_j`$, read by occupation detection. The odd subspace gives score zero. Use disjoint pairs and multiply the two reported scores within each pair.

The product has mean $`2s_i s_j\sin(2\theta)`$ by the contraction $`\langle p_A p_B^\dagger\rangle=s_i s_j e^{2i\theta}`$. Its square is the projector onto even occupation on both sides. Local pair parities have zero mean and the joint parity of block i has mean $`-4s_i^2`$, giving variance at zero

```math
\frac{1+16s_i^2s_j^2}{4}\le1 .
```

## From a fourth moment to Fisher information

The [sublattice and rank estimate](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/834a37ba090f5473d6afa889a4e22cfaf021b2cb/science/local-pairing.md) selects J consecutive pairs with $`J=\ln(L/R)/\ln2+O(1)`$. Their total squared singular weight is at least $`4W/9`$, where $`W=\ln(L/R)/(2\pi^2)+O(1)`$ is the full cross-block weight. Sorted order ensures the sum of squared differences inside the pairs is at most $`s_1^2\le1/4`$. Hence the sum of product scores has slope at least $`8W/9-1/2`$ at zero and variance at most J by the actual block factorization. Squared slope over variance gives a positive constant fraction of the [quantum benchmark](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/d7a5cb7ceb328119f28674edad441ba4c1647622/science/result.md) $`4W+O(1)`$ as $`L/R\to\infty`$.

This is a one-preparation local information statement with no gap gates. A π shift remains invisible to all these even local effects. If both circuits conserve local particle number, every imprint commutes with their effects and the information vanishes identically.

[Return to the project](../README.md)

[Companion analysis in Fermi-Sea-Phase-Readout](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/834a37ba090f5473d6afa889a4e22cfaf021b2cb/science/local-pairing.md). Restrict the covariance to opposite sublattices. Check why a singular value decomposition now yields independent mixed blocks.
