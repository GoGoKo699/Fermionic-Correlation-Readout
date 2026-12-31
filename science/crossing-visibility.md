# Saving modes or measuring across a cut

With g early crossing gates and q modes retained per lab, the best uniform visibility for a later crossing question has order min{1, (√g + q)/n}.

## What survives a delayed choice of correlation?

There is one specimen of an arbitrary even state, with n fermion modes in each laboratory. Each crossing question asks for the product of one Majorana from each side, multiplied by i. Its identity becomes known only after the Gaussian circuit and occupation readout. A common visibility means that the mean returned sign equals that visibility times the true expectation for every state and every pair.

### One mode or one gate

With one stored mode per lab and no early crossing, independently rotate each lab and save two real Majorana axes. When the question arrives, project each requested axis onto the saved plane, normalize, then measure the crossing product jointly. If Z is the squared projection length, rotational symmetry gives visibility (E√Z)². Spherical moments give E Z = 1/n and E Z² = 2/[n(n+1)]. Hölder’s inequality bounds visibility below by (n+1)/(2n²).

For one crossing gate and no storage, measure the crossing product of two random unit axes. Multiply the observed sign by the two signs of the overlaps with the requested axes. Reflection symmetry cancels the other bilinears. The visibility is the square of the expected absolute first coordinate on the real unit sphere in dimension 2n. At n = 2 the two visibilities are 4/9 and 16/(9π²), respectively.

### Where the cut argument changes

Resolving every stored mode into an occupation would discard possible responses to the later question. Instead use that refinement solely to bound the ordinary cross covariance of the normalized branch effect. The covariance bound survives averaging over the refined outcomes.

The additional quantum response lies on the mixed canonical modes of that effect. Its rank is limited by the joint memory dimension, so at most 2q modes can have uncertain occupations. Bounding the projections of both requested axes onto these directions controls the entire sum of squared distinguishabilities, even when a different joint decoder is chosen for every pair. The gate count applies only before this choice.

## Proof and checks

The [full derivation in Majorana-Readout-Compression](https://github.com/GoGoKo699/Majorana-Readout-Compression/blob/365339a8d15ef5f1501984475d67d24f5797632d/science/crossing-visibility.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/tree/e2c9c49194b8deca0d805f6a1cefe88ef561fd04/science) supplies the starting model here.

Run `python3 verification/check_crossing_visibility.py` from the repository root to [check the finite example](../verification/check_crossing_visibility.py). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
