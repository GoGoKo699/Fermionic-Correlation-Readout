# From Bravyi to local fermionic correlation readout

This technical supplement to the [Watrous bridge](WATROUS_BRIDGE.md) uses Sergey Bravyi, *Lagrangian representation for fermionic linear optics*, arXiv:quant-ph/0404180v2, 20 September 2004. It gives the Gaussian algebra used to compile the circuit and analyze the measurement effects. This guide develops how that algebra leads to exact path readout and to the copy bound for a line. The [30-milestone map](MILESTONES.md) connects each step to its place in the argument.

## Targeted reading

| Anchor location | Read for | Connection to this project |
|---|---|---|
| [Section II, PDF page 2](https://arxiv.org/pdf/quant-ph/0404180v2#page=2), especially Eqs. (2)–(5) | Two Majoranas per mode, even quadratic Hamiltonians and their real orthogonal action | Compile disjoint local Majorana pairs to occupations and track how an occupation effect propagates across a circuit |
| [Section IV, PDF page 4](https://arxiv.org/pdf/quant-ph/0404180v2#page=4), especially Eqs. (16)–(19) | Correlation matrix, its norm bound and the pure-state criterion | Bound the response budget at an endpoint and identify what information a normalized Gaussian effect can carry |
| [Section VIII, PDF pages 11–12](https://arxiv.org/pdf/quant-ph/0404180v2#page=11), starting with Eq. (50) | Occupied and empty projections as Gaussian maps | Compress a backward-propagated occupation state to auxiliary vacuum and still obtain a Gaussian effect |

## Translate the operators

Bravyi's $`\hat c_a`$ is a Majorana operator written $`\gamma_a`$ here. The signs of individual Majoranas depend on the convention for the second generator of each mode. Fix the convention for the entire run and translate the corresponding bilinear signs in the measurement and the classical estimator. The algebra shared by both conventions is

```math
\{\gamma_a,\gamma_b\}=2\delta_{ab}I,\qquad
P_{ab}=i\gamma_a\gamma_b,\qquad P_{ab}^2=I\quad(a\ne b).
```

The ordered bilinear $`P_{ab}`$ has eigenvalues $`\pm1`$, and reversing the order exchanges them. For two Majoranas of one mode its measurement is an occupation readout with a convention-dependent sign. In the general input, $`\mathrm{tr}(\rho P_{ab})`$ is one requested scalar. Bravyi's matrix $`M`$ corresponds, with the same generator and ordering convention, to the project covariance matrix $`\Gamma`$ whose off-diagonal entries are these scalars. A Gaussian state's matrix has operator norm at most one. A pure Gaussian state's matrix is orthogonal as well.

Bravyi writes the adjoint action in terms of a rotation of the operator basis. Forward gates take Gaussian input states to Gaussian output states, and their adjoints are also quadratic gates. To implement a terminal measurement, choose the appropriate adjoint rotation so that a measured occupation represents its desired local bilinear. To analyze a measurement outcome, apply the circuit adjoint to the corresponding occupation basis state. These two uses of the same algebra connect [M06](MILESTONES.md#m06-quadratic-gates-and-rotations), [M15](MILESTONES.md#m15-terminal-local-basis-compilation) and [M20](MILESTONES.md#m20-mapping-an-outcome-back-to-the-input).

## Follow one outcome along two links

Consider sites 1, 2 and 3 with data Majoranas $`u`$ at site 1 and $`v`$ at site 3. The two links have auxiliary Majoranas $`l_1,r_1`$ on sites 1–2 and $`l_2,r_2`$ on sites 2–3. Each link begins in an even Gaussian Bell state prepared locally from two vacuum modes. Fix the known eigenvalues $`k_j\in\{\pm1\}`$ of the two link bilinears $`K_j=il_jr_j`$.

| Site | Local bilinear measured | Meaning of its reported sign |
|---|---|---|
| 1 | $`M_0=iul_1`$ | Couples the first data Majorana to the first link |
| 2 | $`M_1=ir_1l_2`$ | Connects the two link halves through a local occupation measurement |
| 3 | $`M_2=ir_2v`$ | Couples the second link to the other data Majorana |

The local bilinears use disjoint Majoranas and commute. Their product with the two link stabilizers is exactly

```math
M_0M_1M_2K_1K_2=iuv.
```

For one copy, if the three measured signs are $`m_0,m_1,m_2`$, the sample is $`m_0m_1m_2k_1k_2`$. Since the known link stabilizers act as those scalars on the initial auxiliary state, the sample mean is the target expectation $`\mathrm{tr}(\rho\,iuv)`$. This argument works with an arbitrary physical data state. The circuit uses four vacuum auxiliary modes, two link-pair preparations, local Gaussian basis changes and terminal occupations. It uses all shots, and the product is computed classically after measurement.

For a longer path, repeat the same local rule at each interior site. For a batch, the [construction](../science/protocol.md) organizes intervals into colors to share link modes between spatially disjoint requests. It then samples colors and discards endpoint conflicts before compiling the circuit. Distinct selected requests use disjoint data Majoranas. By construction, the probability that any fixed target is sampled accounts for both endpoint competition and the number of requests crossing the busiest cut.

## Read a terminal effect backwards

For a complete occupation record $`z`$ and an allowed readout circuit $`U`$, the input measurement effect is $`|\phi_z\rangle\langle\phi_z|`$, with

```math
|\phi_z\rangle=(I_{\mathrm{data}}\otimes\langle0|_{\mathrm{aux}})U^\dagger|z\rangle
```

in a mode ordering that keeps the occupied site blocks fixed and uses the corresponding local vacuum contraction. The same formula follows by evaluating the amplitude for the circuit with auxiliary vacuum; an effect can vanish. The state $`U^\dagger|z\rangle`$ is Gaussian. Bravyi's occupation-projection rule implies the normalized data factor remains pure Gaussian when the contraction is nonzero. Consequently, each normalized effect responds to bilinear perturbations through one covariance matrix. The unknown physical data state need never enter the Gaussian state family.

There are two restrictions on this covariance. At a shared endpoint, the relevant entries lie in one row, whose squared Euclidean norm is at most one. Across a cut, each crossing two-mode gate multiplies the Schmidt rank of the backward-propagated state by at most four. Local vacuum contractions preserve the resulting upper bound. The pure Gaussian mode-pair decomposition then limits the number of cross-covariance singular directions. This last step uses a research theorem credited in the [converse](../science/converse.md). It turns the gate count across a link into a bound on the summed squared responses to target bilinears crossing that link.

Finally, a small perturbation of the maximally mixed input along an individual bilinear changes that target's mean in proportion to the perturbation size. The transcript must distinguish that alternative from the baseline. The project combines the response budgets with a conditional relative-entropy argument to obtain a lower bound, even when the next one-copy readout circuit depends on the preceding records.

## Interpret the resource tradeoff

With $`\Delta`$ the largest target degree at a Majorana and $`F`$ the maximum number of target intervals crossing a link, the construction and the converse identify a copy cost proportional, up to logarithmic factors, to

```math
\frac{1}{\varepsilon^2}\max\left\{\Delta,\frac{F}{wD}\right\}.
```

Here $`w`$ limits link gates per layer and $`D`$ is the depth parameter, with constant overhead for local compilation. A single remote target can use one rail and many local occupation bits. A list of remote targets crossing the same link can exhaust even a wide circuit's link budget. This distinction is why target distance alone gives a different picture of readout cost.

The [optimal noisy readout](../science/noisy-readout.md) starts with a mixed Gaussian occupation effect whose covariance is scaled by $`1-2p`$. Bravyi's projection rule gives the covariance of the normalized data effect after conditioning on auxiliary vacuum. Follow the proof's expansion through local ancillary blocks. Each additional power of the report contrast can connect at most one more step of the doubled circuit light cone. The routed circuit attains the resulting bound for one bilinear.
