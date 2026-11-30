# Copy lower bound

Fix a circuit and retain its full occupation string. If the initialized ancillas are in site-local vacuum and the Gaussian circuit is $`U`$, the data effect associated with full outcome $`z`$ is $`E_z=|v_z\rangle\langle v_z|`$, where

```math
|v_z\rangle=(I\otimes\langle0_{\mathrm{anc}}|)U^\dagger|z\rangle.
```

A nonzero effect normalized by its trace is a pure fermionic Gaussian state $`\sigma_z`$. This follows from closure of Gaussian states under occupation projections and reduction to the unprojected modes. The full outcome has this form even when the protocol later discards some bits or applies nonlinear processing. [Bravyi, Lagrangian representation for fermionic linear optics](https://arxiv.org/abs/quant-ph/0404180).

Write $`\Gamma_{ab}(\sigma)=\operatorname{tr}(\sigma i\gamma_a\gamma_b)`$ for $`a\ne b`$, with zero diagonal. The real antisymmetric covariance matrix has operator norm at most one for every state. For orthogonal real unit vectors $`u,v`$, the linear Majoranas $`\gamma(u),\gamma(v)`$ anticommute and square to identity, so $`|u^\top\Gamma v|\le1`$. Antisymmetry gives the norm bound since the maximizing left and right directions can be chosen orthogonal. It follows that, for the $`\Delta`$ targets incident on a particular maximum-degree Majorana, the sum of squared responses in each outcome is at most one.

## Bound across a hardware cut

Fix a link and use the prefix and suffix mode ordering to define the bipartition. Starting from the product Fock outcome, each crossing two-mode gate in $`U^\dagger`$ can multiply the Schmidt rank by at most four. In the operator expansion of an even two-mode gate, group terms by the four right-mode Majorana monomials. The Jordan–Wigner prefix parity factors for odd right-mode monomials are absorbed into the corresponding left factors, so each of the four groups is a product across the cut. Gates wholly in either partition and contraction against the local vacuum ancillas do not increase the Schmidt rank.

Let $`g\le wD`$ be the number of crossing gates in this shot. The Schmidt rank $`r_z`$ of $`\sigma_z`$ is at most $`4^g`$. The modewise decomposition of a pure fermionic Gaussian state reduces a bipartite state, by transformations within each part, to a product of two-mode entangled pairs and uncoupled local modes. Each entangled pair contributes one bit to $`\log_2 r_z`$ and at most two squared singular values to the cross covariance $`\Gamma_{AB}`$. Therefore

```math
\sum_{a\in A,\ b\in B}|\Gamma_{ab}(\sigma_z)|^2
=\|\Gamma_{AB}(\sigma_z)\|_{\mathrm F}^2
\le 2\log_2 r_z
\le 4g.
```

The covariance bound therefore holds for all targets crossing the link, allowing arbitrary local vacuum ancillas and keeping the entire occupation transcript. [Botero and Reznik, BCS-like Modewise Entanglement of Fermion Gaussian States](https://arxiv.org/abs/quant-ph/0404176).

## From response to copies

Use the baseline $`\rho_0=I/2^n`$ and one alternative per tested target,

```math
\rho_j=\frac{I+aP_j}{2^n},\qquad a=3\epsilon\le\frac12.
```

These are parity-preserving density operators. They are also mixed Gaussian states, since the alternative is proportional to $`\exp(\operatorname{arctanh}(a)P_j)`$. Under the alternative, the expectation of target $`j`$ is $`3\epsilon`$, compared to zero under the baseline. A successful estimator yields a test using threshold $`3\epsilon/2`$ with error at most $`\delta`$ in either model. By data processing, the KL divergence of the baseline transcript distribution relative to the alternative is at least

```math
d_{\rm bin}(\delta\|1-\delta)
=(1-2\delta)\log\frac{1-\delta}{\delta}
\ge c\log(1/\delta)
```

for an absolute constant $`c>0`$ and $`0<\delta\le1/4`$.

For a given circuit the shot probabilities obey $`p_j(z)=p_0(z)(1+a\,r_j(z))`$ where $`r_j(z)=\operatorname{tr}(\sigma_zP_j)`$. They are positive on the baseline support; the baseline mean of $`r_j`$ is zero by POVM normalization. The inequality $`-\log(1+x)\le -x+x^2`$ for $`|x|\le1/2`$ gives

```math
D_{\rm KL}(p_0\|p_j)\le a^2\sum_z p_0(z)r_j(z)^2.
```

For an adaptive strategy, condition on the past and on the private classical choices used to select the current circuit. The conditional circuit is the same function of this history in both models. Sum the divergence inequality over the tested targets and apply the KL chain rule under baseline histories. Each copy contributes at most $`a^2`$ for the targets incident on one Majorana, and at most $`4a^2wD`$ for the targets crossing one link. Combining with the respective numbers of alternatives gives

```math
N\ge c'\frac{\log(1/\delta)}{\epsilon^2}
\max\left\{\Delta,\frac{F}{wD}\right\}.
```

This argument permits any classical postprocessing, including adaptive between-copy circuit selection. The hypotheses concerning a single data copy and Gaussian gates enter through the covariance of its retrodicted effect.
