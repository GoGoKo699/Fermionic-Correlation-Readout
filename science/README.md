# Scientific notes

The task is to estimate a supplied set of Majorana bilinears from independent copies of an unknown fermionic state on a line. A known pair can be read across any distance in constant quantum depth. For a list of pairs, the copy cost depends on how many targets share a Majorana and how many cross the same hardware link.

- [Model and copy complexity](model.md) states the circuit model, charged resources, and banded covariance corollary.
- [Measurement protocol](protocol.md) gives the signed measurement circuit, target schedule, and estimator.
- [Copy lower bound](converse.md) proves the degree and cut bounds for adaptive choices of single-copy measurement circuits.
- [Signed matching fidelity](dimer-fidelity.md) uses one Gaussian link layer to estimate the overlap with a known Majorana matching under ideal readout.
- [Optimal noisy readout](noisy-readout.md) proves the single-target depth and copy law with independent report flips.
- [Visibility and readout errors](robustness.md) gives the ancilla-free obstruction and the attenuation of the original Bell path.

## Related results

- [Zhao, Rubin and Miyake](https://doi.org/10.1103/PhysRevLett.127.110504) develop sample-efficient global fermionic shadows using linear-depth circuits. [Wan et al.](https://doi.org/10.1007/s00220-023-04844-0) extend matchgate shadow methods, and [Heyraud, Chomet and Tilly](https://doi.org/10.1038/s41534-025-01015-y) optimize gate count within families of equivalent global measurement circuits.
- [Bonet-Monroig, Babbush and O’Brien](https://doi.org/10.1103/PhysRevX.10.031064) give near-optimal global measurement schedules for fermionic reduced density matrices, using linearly connected circuits of linear depth. [Majsak, McNulty and Oszmaniec](https://doi.org/10.1038/s41534-025-00957-7) attain a global quadratic sample law with square-root-depth circuits on a rectangular layout and use few terminal reports per estimate. [McNulty, Calegari and Oszmaniec](https://doi.org/10.22331/q-2025-11-17-1914) characterize compatibility of globally specified Majorana measurements.
- [Clinton et al.](https://doi.org/10.1038/s41467-023-43479-6) develop constant-depth non-crossing measurement routines with different connectivity and measurement primitives. [Sung et al.](https://arxiv.org/abs/2206.00563) measure distant correlations by recompiling the known state preparation in permuted coordinates. Here the state is supplied at fixed physical sites.
- The circuit uses familiar Bell-pair and parity-measurement primitives. [O’Brien, Rożek and Akhmerov](https://doi.org/10.1103/PhysRevLett.120.220504) use Majorana parity measurements and entangled ancillary resources for simulation, and [Jones](https://arxiv.org/abs/1310.7290) uses qubit teleportation to shorten Jordan–Wigner circuits. The result here concerns the copy cost across each hardware cut for an arbitrary supplied target list.

## Many correlations with noisy reports

The [weighted copy bounds](extension.md) cover any requested set with independent occupation-report errors at a fixed known rate p below one half. For each pair at distance R, charge (1−2p)^(−2k) at its two Majoranas and every link it crosses, with k = max{1, ⌈R/(2D)⌉}. Replacing the ideal loads by these weighted sums gives the optimal copy count up to logarithmic factors. A schedule of staggered transfers achieves it with at most one extra noisy report per pair.
