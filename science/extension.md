# Simultaneous readout with independent report errors

Keep the [line model](model.md) with one data mode per site, local vacuum workspace, ideal Gaussian gates, at most D positive link layers and width w ≥ 1. On each fresh copy, every terminal occupation report flips independently with probability p, known and fixed in [0,1/2). The circuit may depend on previous copies. Define η = 1−2p. For each of the M requested pairs j, let R_j count links between its endpoints and define

    k_j = max{1, ceil(R_j/(2D))},        q_j = η^(−2k_j).

Let Δ_q be the largest sum of q_j incident on one data Majorana and F_q the largest sum of q_j crossing one link, zero if all pairs are on-site. Write H = max{Δ_q, F_q/(wD)}. For simultaneous additive accuracy ε in (0,1/6] and failure probability δ in (0,1/4], the optimum copy count N satisfies

    c H log(1/δ)/ε² ≤ N ≤ C η^(−2) H log(2M/δ)/ε².

Here c and C are absolute. The fixed-rate qualification matters near complete report randomization. For one target the [exact binary experiment](noisy-readout.md) avoids the extra factor η^(−2). For a general set the new ingredient is preserving a shared squared-response budget after dividing each entry by its own attenuation.

## A cut rank bound that survives vacuum compression

Fix a circuit, one complete reported word and a link with g crossing gates, g ≤ wD. Use the [analytic covariance](noisy-readout.md#use-the-spatial-bandwidth-in-the-complex-disk) of the normalized data effect. The orthogonal block matrix U acts on data and auxiliary coordinates and satisfies, for complex z of modulus below one,

    U(x,zs) = (T(z)x,s),         S(z)=z T(z).

In this expression s is solved linearly from the second output equation. The norm identity there gives operator norm of T(z) at most one. Each S_ab has a zero of order at least k_ab at the origin by physical bandwidth. At z=η, for positive p, S_ab is the response to the bilinear on a,b.

Partition all coordinates by side of the chosen link, including the local auxiliaries. The rank of a right-from-left block of a product is at most the sum of those ranks for the factors, by block multiplication. A crossing two-mode rotation has only two right output Majoranas involved and contributes at most two. Thus the circuit orthogonal matrix and its transpose contribute at most 2g each. All occupation and vacuum covariance factors are site local. Consequently U, which includes the circuit and its transpose, has right-from-left rank at most 4g.

This rank persists in the data response even though the inverse in the auxiliary equation can be dense. For data input supported on the left, let r denote the right output of U applied only to the left inputs (x_L,zs_L). This r lies in a fixed space of dimension at most 4g. Split r into data and auxiliary parts r_d,r_a. Writing B_R and D_R for the right-to-right blocks from right auxiliary input into right data and right auxiliary output, respectively,

    s_R = (I−z D_R)⁻¹ r_a,       (T(z)x)_R = r_d + z B_R s_R.

The inverse exists since D_R is a contraction. Thus the entire opposite-side data response factors through r. The same reasoning holds in reverse. In particular the squared Frobenius norm of the cross block of S(z) is at most 4g, using its operator norm. Every single row has squared norm at most one.

## Different powers, one bound

Form a vector V(z) out of the entries S_ab(z)/z^k_ab for any requested subset of one row, or of one cross block with all pairs oriented the same way across the cut. The singularities are removable. On a circle of radius r below one its Euclidean norm is at most r^(−k_max) times one or √(4g), respectively. Apply the scalar maximum principle to each constant unit-vector inner product with V, take the supremum and let r increase to one. At z=η this bounds the sum of q_j times the squared responses by one for incident pairs and 4g for crossing pairs. Orientation reversal only changes a sign. At p=0 the original [ideal bounds](converse.md) suffice without evaluating an inverse at the boundary.

Use the maximally mixed baseline and one alternative (I+3ε P_j)/2^n for each target bilinear P_j. The baseline-to-alternative one-shot relative entropy is at most 9ε² times the baseline mean squared response, by expanding the likelihood ratio 1+3ε S_ab(η) and using zero baseline mean. Each successful estimate implies a test at threshold 3ε/2, so the full divergence is at least c log(1/δ) for every j. Multiply these inequalities by q_j and sum over the incident set or the cut. By the chain rule all conditional one-shot bounds are averaged under the same baseline histories even for adaptive circuits. The two weighted response budgets give the asserted lower bound.

## Assign repeated pairs to shots

Request r_j = ceil(2 η^(−2) q_j log(2M/δ)/ε²) repetitions. Denote the largest incident and link loads in these integer multiplicities by Δ_r,F_r. Process the repeated intervals in nondecreasing order of left endpoint. Within one shot forbid repeated use of a data **site**, and permit up to wD intervals crossing a link.

At most 4Δ_r earlier shots are excluded by the two endpoint sites, since each site has two data Majoranas. For a positive-length interval every earlier interval crossing any link of this interval also crosses its first link. Thus at most F_r/(wD) shots are excluded by a full link. A zero-length interval has no link constraint. Greedy assignment therefore uses at most 1+4Δ_r+⌈F_r/(wD)⌉ shots, of the claimed order. Interior sites can host unrelated endpoint operations in separate modes.

Within a shot color the nonempty link intervals by a left-to-right sweep into wD lanes, reusing a lane whenever link sets are disjoint. At the first link of the new interval at most wD−1 lanes are already needed. Group the lanes into w rails of D lanes.

## Route without an extra report per segment

On each rail use the D even offsets a=0,2,…,2D−2, one per lane. At site x set h(x) equal to the distance from x−a to the nearest multiple of 2D. Restrict this triangular profile to the requested interval. Direct every link uphill, traversing it in the layer equal to the higher endpoint height. At the link from x to x+1 in layer t, a rightward move requires offset x−t+1 modulo 2D and a leftward move requires x+t. Their difference is odd, so at most one of the even offsets can use this link in this layer. Intervals in one lane have disjoint links.

An interior minimum launches the two halves of a locally prepared even Bell pair in opposite directions. Each monotone run transports one mode by successive fermionic SWAPs into vacuum buffers. An endpoint with an outgoing edge launches the data mode, waiting until its first scheduled layer. At an incoming endpoint the data stay there. At every interior maximum two incoming modes meet. Use distinct vacuum ports for concurrent operations and local swaps to access a fixed physical rail between layers as necessary. A passing mode arrives in one link layer and departs in the next. No disjointness condition on physical modes is violated. Each link contributes one swap per interval using it, and O(wD) local modes per site suffice. On-site targets use their own data occupation.

If there are b interior minima, the interval has b+1 meeting sites counting incoming endpoints. Indeed each minimum supplies two halves and the endpoints supply two data modes. The [station identity](noisy-readout.md#route-the-measured-majoranas) gives one occupation per meeting site, with the product corrected by known Bell and compiler signs. Interior minima are spaced by 2D, so b ≤ ceil(R_j/(2D)). The total number l_j of reports is at most k_j+1 and is known for each repetition. For the on-site case l_j=1. This additive overhead limits the loss to a single extra factor η in contrast, independent of distance.

Divide the corrected product by η^l_j. Its mean is the requested correlation for arbitrary input states and its absolute value is at most √q_j/η. Shots for a fixed pair are distinct. Hoeffding’s inequality and a union bound prove the guarantee without assuming independence of different pairs within a shot. The proof uses independent report errors only. Correlated detector faults or noise during the encoding gates fall outside it.

[Overview](../README.md) · [Ideal schedule](protocol.md) · [One noisy pair](noisy-readout.md)
