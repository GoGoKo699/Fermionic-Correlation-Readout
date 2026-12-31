# Project understanding map

The 30 milestones give a common route from the algebra of a single fermionic mode to the full circuit and copy tradeoff. Twelve background milestones connect the input model, Gaussian operations and measurement statistics. Eighteen research milestones follow the exact path measurement, scheduling, lower bound and the implications for different target families. The [Watrous bridge](WATROUS_BRIDGE.md) identifies the educational anchor. The [Bravyi supplement](BRAVYI_BRIDGE.md) supplies the Gaussian algebra.

| Phase | Milestones | Focus |
|---|---|---|
| Background and preliminaries | [M01](#m01-modes-and-occupations)–[M04](#m04-parity-and-physical-inputs) | Input states, Majorana operators and parity |
| Background and preliminaries | [M05](#m05-commuting-majorana-matchings)–[M09](#m09-occupation-projections) | Joint measurability, Gaussian rotations and occupation effects |
| Background and preliminaries | [M10](#m10-cuts-and-cross-link-gates)–[M12](#m12-the-complete-resource-model) | Geometry, repeatability and the measurement model |
| Research and innovation | [M13](#m13-two-link-parity-transport)–[M19](#m19-the-simultaneous-estimator) | Exact path readout, parallel routing and estimation |
| Research and innovation | [M20](#m20-mapping-an-outcome-back-to-the-input)–[M26](#m26-the-link-and-endpoint-copy-law) | Outcome covariance, resource-dependent converses and the copy law |
| Research and innovation | [M27](#m27-all-correlations-within-a-radius)–[M30](#m30-the-complete-scientific-story) | Radius, visibility, robustness and matching fidelity |

## Phase I — Background and preliminaries

### M01 Modes and occupations

**Central question.** What does one site supply for a readout shot?

**Understanding target.** Identify a data mode by its two occupation states and distinguish it from a fresh vacuum auxiliary mode. A shot consumes one supplied copy while the local auxiliary modes are initialized for that shot.

**Prerequisites.** None within this map.

**Conceptual connection.** The spatial label is part of the input. A preparation circuit that could relabel the input would be a different interface.

**Canonical sources.** [Input, target and resource model](../science/model.md).

### M02 Majorana generators

**Central question.** How can one fermionic mode be described with two Hermitian operators?

**Understanding target.** Use the canonical anticommutators to recover the two Majoranas of a mode and to determine the sign accrued when ordered Majoranas are exchanged.

**Prerequisites.** [M01](#m01-modes-and-occupations).

**Conceptual connection.** The ordering convention fixes the signs of the link stabilizers and terminal parity estimator.

**Canonical sources.** [Input, target and resource model](../science/model.md), [Bravyi, Section II](https://arxiv.org/pdf/quant-ph/0404180v2#page=2).

### M03 The bilinear as an observable

**Central question.** Why can a Majorana bilinear give a binary readout?

**Understanding target.** Show that $`i\gamma_a\gamma_b`$ for distinct labels is Hermitian and squares to the identity. Identify the corresponding local occupation parity when its endpoints form one mode.

**Prerequisites.** [M02](#m02-majorana-generators).

**Conceptual connection.** A long-range estimator succeeds when its signed product has the expectation of this bounded observable.

**Canonical sources.** [Input, target and resource model](../science/model.md), [Bravyi, Section II](https://arxiv.org/pdf/quant-ph/0404180v2#page=2).

### M04 Parity and physical inputs

**Central question.** Which state and control assumptions does fermion parity impose?

**Understanding target.** Explain why even observable probabilities can be defined on arbitrary states commuting with total parity, including states with classical weight in both parity sectors.

**Prerequisites.** [M01](#m01-modes-and-occupations), [M03](#m03-the-bilinear-as-an-observable).

**Conceptual connection.** Active pairing changes the particle number by two and preserves fermion parity. The input state itself may be non-Gaussian.

**Canonical sources.** [Input, target and resource model](../science/model.md), [Bravyi, Section II](https://arxiv.org/pdf/quant-ph/0404180v2#page=2).

### M05 Commuting Majorana matchings

**Central question.** When can several requested bilinears be read from the same copy?

**Understanding target.** Compare two pairs with no shared Majorana and two pairs sharing exactly one Majorana. Derive the commutation rule directly by reordering the factors.

**Prerequisites.** [M02](#m02-majorana-generators), [M03](#m03-the-bilinear-as-an-observable).

**Conceptual connection.** A Majorana matching is a sufficient condition for the exact joint circuit. The variable $`\Delta`$ counts how much target competition can concentrate at one Majorana.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M06 Quadratic gates and rotations

**Central question.** How do allowed unitaries act on a Majorana basis?

**Understanding target.** Read the adjoint action of an even quadratic gate as a real special-orthogonal rotation. Recognize a signed interchange of two Majoranas as a plane rotation.

**Prerequisites.** [M02](#m02-majorana-generators), [M04](#m04-parity-and-physical-inputs).

**Conceptual connection.** This action supports both the forward measurement compiler and the backward analysis of the complete terminal record.

**Canonical sources.** [Input, target and resource model](../science/model.md), [Bravyi, Section II](https://arxiv.org/pdf/quant-ph/0404180v2#page=2).

### M07 Vacuum, links, and ancilla preparation

**Central question.** How can a circuit create a local pair of correlated signs?

**Understanding target.** Identify the even two-mode Gaussian state $`(|00\rangle+|11\rangle)/\sqrt{2}`$ as a pairing rotation of vacuum and as a common eigenstate of commuting link bilinears.

**Prerequisites.** [M03](#m03-the-bilinear-as-an-observable), [M04](#m04-parity-and-physical-inputs), [M06](#m06-quadratic-gates-and-rotations).

**Conceptual connection.** A predetermined link stabilizer sign later removes the auxiliary factor in a product of measured signs.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M08 The two-point matrix

**Central question.** What part of an outcome state's description enters the copy lower bound?

**Understanding target.** Read a two-point matrix entry as the expectation of an ordered Majorana bilinear. Explain how the operator norm bound limits the sum of squared entries in a given row.

**Prerequisites.** [M03](#m03-the-bilinear-as-an-observable), [M06](#m06-quadratic-gates-and-rotations).

**Conceptual connection.** A resource bound on the measurement can be turned into a budget on the response to many possible perturbations.

**Canonical sources.** [Copy lower bound](../science/converse.md), [Bravyi, Section IV](https://arxiv.org/pdf/quant-ph/0404180v2#page=4).

### M09 Occupation projections

**Central question.** Why can terminal occupations be analyzed one bit at a time?

**Understanding target.** Identify empty and occupied single-mode projections as Gaussian filters. Understand why backward quadratic evolution followed by vacuum projection yields either a pure Gaussian input effect or zero.

**Prerequisites.** [M06](#m06-quadratic-gates-and-rotations), [M08](#m08-the-two-point-matrix).

**Conceptual connection.** This gives a covariance description of each nonzero effect even if the unknown state producing the outcome is non-Gaussian.

**Canonical sources.** [Copy lower bound](../science/converse.md), [Bravyi, Section VIII](https://arxiv.org/pdf/quant-ph/0404180v2#page=11).

### M10 Cuts and cross-link gates

**Central question.** What do the two sides of a cut share during a readout?

**Understanding target.** Use a cut between neighboring sites to partition the physical modes. Count how often a two-mode gate crosses it and distinguish this from the number of specified target intervals that cross it.

**Prerequisites.** [M01](#m01-modes-and-occupations), [M06](#m06-quadratic-gates-and-rotations).

**Conceptual connection.** The budget $`wD`$ caps physical transfers per cut. The target load $`F`$ records what the readout must learn across a congested cut.

**Canonical sources.** [Input, target and resource model](../science/model.md).

### M11 Copies and simultaneous accuracy

**Central question.** What is the statistical output of the experiment?

**Understanding target.** Explain why repeatable sample means require fresh copies and describe the event that all requested means are within $`\varepsilon`$ with confidence $`1-\delta`$.

**Prerequisites.** [M01](#m01-modes-and-occupations), [M03](#m03-the-bilinear-as-an-observable).

**Conceptual connection.** The same terminal record can contribute to several means. The success condition quantifies them together.

**Canonical sources.** [Input, target and resource model](../science/model.md).

### M12 The complete resource model

**Central question.** Which resources distinguish a circuit that fits one schedule from another?

**Understanding target.** State the unknown-input promise, allowed on-site and link gates, terminal measurements and retained records, then price copy count, depth, crossing operations and initialized auxiliary modes.

**Prerequisites.** [M05](#m05-commuting-majorana-matchings), [M06](#m06-quadratic-gates-and-rotations), [M09](#m09-occupation-projections), [M10](#m10-cuts-and-cross-link-gates), [M11](#m11-copies-and-simultaneous-accuracy).

**Conceptual connection.** This closes the background phase by specifying a single experiment under which upper and lower bounds can be compared.

**Canonical sources.** [Input, target and resource model](../science/model.md).

## Phase II — Research and innovation

### M13 Two-link parity transport

**Central question.** How does a two-link readout determine the sign of a distant bilinear?

**Understanding target.** Multiply the three local measured bilinears and the two known stabilizers, using Majorana anticommutation to show that the sole data factor is the target bilinear.

**Prerequisites.** [M03](#m03-the-bilinear-as-an-observable), [M05](#m05-commuting-majorana-matchings), [M07](#m07-vacuum-links-and-ancilla-preparation).

**Conceptual connection.** The calculation isolates the mechanism that extends to a path of any length.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M14 Exact marginals along a path

**Central question.** Why does the path estimator apply to an arbitrary data state?

**Understanding target.** Pass from the operator identity to outcome expectations by using the auxiliary stabilizer eigenvalues. Explain why no classification or tomography of the input state is needed.

**Prerequisites.** [M09](#m09-occupation-projections), [M12](#m12-the-complete-resource-model), [M13](#m13-two-link-parity-transport).

**Conceptual connection.** The proof concerns measurement of one operator on the supplied state. It can be reused for unions of disjoint Majorana pairs.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M15 Terminal local basis compilation

**Central question.** How do local bilinears become occupation bits?

**Understanding target.** Complete each site's disjoint requested Majorana pairs to a signed basis permutation with determinant one. Track any chosen sign through the classical product.

**Prerequisites.** [M05](#m05-commuting-majorana-matchings), [M06](#m06-quadratic-gates-and-rotations), [M14](#m14-exact-marginals-along-a-path).

**Conceptual connection.** Local compilation makes the whole route fit one terminal occupation shot.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M16 Parallel link rails

**Central question.** How does a depth budget permit more than one interval to use a link?

**Understanding target.** Describe how to create link pairs in batches of at most $`w`$ per link and store them in fresh local modes to form more rails.

**Prerequisites.** [M07](#m07-vacuum-links-and-ancilla-preparation), [M10](#m10-cuts-and-cross-link-gates), [M15](#m15-terminal-local-basis-compilation).

**Conceptual connection.** The slot count is proportional to $`wD`$ when local storage is charged. On-site basis changes can then act on all used rails.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M17 Interval colors and link load

**Central question.** How can a target family be organized before a shot?

**Understanding target.** View each request as a closed interval on the site line. Explain why intervals with the same proper interval color occupy disjoint sites, and why the maximum overlap is at most $`2F+1`$.

**Prerequisites.** [M10](#m10-cuts-and-cross-link-gates), [M12](#m12-the-complete-resource-model), [M16](#m16-parallel-link-rails).

**Conceptual connection.** A color occupies one rail even if it serves many disjoint requests.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M18 Sampling colors without endpoint conflicts

**Central question.** How much of the target list can one shot reveal?

**Understanding target.** Choose a random subset of the interval colors, then discard requests sharing a data Majorana. Bound the probability of a conflict conditional on a target color being drawn.

**Prerequisites.** [M05](#m05-commuting-majorana-matchings), [M17](#m17-interval-colors-and-link-load).

**Conceptual connection.** This is the step where endpoint degree and link congestion jointly set the inclusion probability.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M19 The simultaneous estimator

**Central question.** How do randomly selected requests give estimates for the full list?

**Understanding target.** Use inverse inclusion weighting, or aggregate signed outcomes over the shots in which each request is included. Relate its variance to the inverse inclusion probability.

**Prerequisites.** [M11](#m11-copies-and-simultaneous-accuracy), [M14](#m14-exact-marginals-along-a-path), [M18](#m18-sampling-colors-without-endpoint-conflicts).

**Conceptual connection.** Concentration for each request and a union bound give the simultaneous copy upper bound.

**Canonical sources.** [Readout construction](../science/protocol.md).

### M20 Mapping an outcome back to the input

**Central question.** What measurement object constrains any circuit in the model?

**Understanding target.** Write the effect as the backward-propagated occupation vector compressed to auxiliary vacuum. Normalize nonzero effects and associate their bilinear responses with covariance entries.

**Prerequisites.** [M08](#m08-the-two-point-matrix), [M09](#m09-occupation-projections), [M12](#m12-the-complete-resource-model).

**Conceptual connection.** The argument lets the converse treat the whole occupation string as a single outcome.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M21 The shared-endpoint response budget

**Central question.** Why are many targets sharing one Majorana costly?

**Understanding target.** Apply the row norm bound to all target bilinears incident on a common Majorana. Interpret the result as a uniform budget on their summed squared responses.

**Prerequisites.** [M05](#m05-commuting-majorana-matchings), [M08](#m08-the-two-point-matrix), [M20](#m20-mapping-an-outcome-back-to-the-input).

**Conceptual connection.** The maximum endpoint degree yields a copy lower bound even when a cut admits many gates.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M22 Rank budget from circuit gates

**Central question.** How does a crossing gate enlarge the possibilities for a single outcome?

**Understanding target.** Bound the operator Schmidt rank of a two-mode crossing gate by four. Propagate the resulting Schmidt rank bound backward and explain why local vacuum projection cannot increase that rank.

**Prerequisites.** [M09](#m09-occupation-projections), [M10](#m10-cuts-and-cross-link-gates), [M20](#m20-mapping-an-outcome-back-to-the-input).

**Conceptual connection.** The crossing-gate budget constrains the effect regardless of how many local vacuum modes are available.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M23 From Gaussian entanglement to covariance

**Central question.** Why does the rank budget bound the signal across a cut?

**Understanding target.** Use the pure Gaussian bipartite mode-pair form to count the nonzero cross-covariance singular directions. Relate the total squared cross response to the log of the effect's Schmidt rank.

**Prerequisites.** [M08](#m08-the-two-point-matrix), [M20](#m20-mapping-an-outcome-back-to-the-input), [M22](#m22-rank-budget-from-circuit-gates).

**Conceptual connection.** The logarithm converts the multiplicative rank bound into a response budget proportional to the count of crossing gates.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M24 Hard input alternatives

**Central question.** Which physical inputs reveal a weakly measured target?

**Understanding target.** Compare the maximally mixed input to a small Hermitian perturbation along one target bilinear. Use trace orthogonality to see how the alternative changes that target mean while keeping the others unchanged.

**Prerequisites.** [M03](#m03-the-bilinear-as-an-observable), [M11](#m11-copies-and-simultaneous-accuracy), [M20](#m20-mapping-an-outcome-back-to-the-input).

**Conceptual connection.** The probability ratio between those inputs is controlled by the target's response for each output string.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M25 Adaptation and transcript distance

**Central question.** Why does feedback between copies preserve the lower bound?

**Understanding target.** Apply the relative-entropy chain rule to the full history, averaging conditional distinguishability under the same baseline histories. Use a binary test induced by an accurate estimate to require transcript separation.

**Prerequisites.** [M11](#m11-copies-and-simultaneous-accuracy), [M21](#m21-the-shared-endpoint-response-budget), [M23](#m23-from-gaussian-entanglement-to-covariance), [M24](#m24-hard-input-alternatives).

**Conceptual connection.** The proof compares adaptive strategies at the actual distribution of earlier outcomes and continues to allow arbitrary classical processing.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M26 The link and endpoint copy law

**Central question.** What is the shortest explanation for the matching bounds?

**Understanding target.** Combine the converse's endpoint and cut budgets with the construction's inclusion guarantee to obtain the maximum of the two resource terms, up to logarithmic factors.

**Prerequisites.** [M19](#m19-the-simultaneous-estimator), [M21](#m21-the-shared-endpoint-response-budget), [M23](#m23-from-gaussian-entanglement-to-covariance), [M25](#m25-adaptation-and-transcript-distance).

**Conceptual connection.** An endpoint with many targets and a cut with many crossing requests are operationally different obstructions. Either one can set the cost.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M27 All correlations within a radius

**Central question.** What does the general law predict for a dense range of targets?

**Understanding target.** Count the targets touching a Majorana and the pairs crossing a central cut for site separation at most $`R`$. Recover the $`R^2/\min(R,wD)`$ dependence when the line has enough sites.

**Prerequisites.** [M10](#m10-cuts-and-cross-link-gates), [M26](#m26-the-link-and-endpoint-copy-law).

**Conceptual connection.** This links a familiar correlation profile directly to depth, link count and copies.

**Canonical sources.** [Input, target and resource model](../science/model.md).

### M28 The unassisted visibility boundary

**Central question.** When is a distant target invisible to a depth-limited register without link ancillas?

**Understanding target.** Propagate the two basis columns through the circuit and identify when their data-only light cones cannot overlap in any occupation effect.

**Prerequisites.** [M06](#m06-quadratic-gates-and-rotations), [M08](#m08-the-two-point-matrix), [M20](#m20-mapping-an-outcome-back-to-the-input).

**Conceptual connection.** This boundary explains how freshly prepared link correlations change the measurement interface.

**Canonical sources.** [Copy lower bound](../science/converse.md).

### M29 Readout error on a long path

**Central question.** How many noisy reports are necessary to read an isolated bilinear at fixed link depth?

**Understanding target.** Multiply the expected error signs in the routed circuit. For a separation of seven links and depth two, identify two stations and show why the score has contrast $`(1-2p)^2`$. Then use the bandwidth of the pulled-back Gaussian covariance to identify the first possible power of $`1-2p`$ in the response. Explain how the outcome-by-outcome bound produces a classical simulation from one biased sign.

**Prerequisites.** [M13](#m13-two-link-parity-transport), [M14](#m14-exact-marginals-along-a-path), [M20](#m20-mapping-an-outcome-back-to-the-input), [M25](#m25-adaptation-and-transcript-distance).

**Conceptual connection.** The light cones set the first order at which a distant pair can affect the noisy record. Mode transport attains that response bound with a station parity.

**Canonical sources.** [Optimal noisy readout](../science/noisy-readout.md), [Bravyi supplement](BRAVYI_BRIDGE.md).

### M30 The complete scientific story

**Application.** Rotate the even sector of each local mode pair. Compute the product score and explain how it evades the obstruction for bilinears. [Check the argument](../science/local-pairing.md).

**Central question.** Why can estimating the overlap with a heavily congested matching require fewer copies than estimating all its individual generator means?

**Understanding target.** Expand the signed matching projector into products of generators. For one sampled product, derive the sign from reordering its Majoranas and prove that pairing consecutive ones gives at most one path per link. Explain the two on-site layers at a site shared by two paths, and identify where ideal occupation readout enters the bounded score.

**Prerequisites.** [M12](#m12-the-complete-resource-model), [M16](#m16-parallel-link-rails), [M26](#m26-the-link-and-endpoint-copy-law), [M27](#m27-all-correlations-within-a-radius), [M28](#m28-the-unassisted-visibility-boundary), [M29](#m29-readout-error-on-a-long-path).

**Conceptual connection.** The simultaneous copy law charges each original bilinear as a separate target. A fidelity shot only needs the full product. This freedom to pair the support also appears in the sister project’s terminal readout of magic-axis products.

**Canonical sources.** [Signed matching fidelity](../science/dimer-fidelity.md), [Copy lower bound](../science/converse.md), [Watrous bridge](WATROUS_BRIDGE.md).

## Apply the final milestone

**Why stagger the transfers?** At D=2 and w=1, two long paths can use the same link in a shot. Give them offsets 0 and 2 modulo 4. The first uses link 0 in layer one and the second uses it in layer two. Offsets 0 and 1 would both need that link in layer one. The alternating offsets preserve congestion and avoid accumulating extra noisy reports along a path.

[Full derivation](../science/extension.md) · [Overview](../README.md)

## Applying the final milestone to [saving modes or measuring across a cut](../science/crossing-visibility.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Refine an occupation record just for the scalar covariance bound. Check why refining it in the joint decoder could lose information. Compare your calculation with the [finite check](../verification/check_crossing_visibility.py).
