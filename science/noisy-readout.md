# Optimal readout of one correlation with noisy occupation reports

## The depth and copy law

Let $`P=i\gamma_a\gamma_b`$ be an oriented data bilinear with $`a\lt b`$. Its endpoint sites are $`R`$ links apart. The goal is to estimate $`\theta=\mathrm{tr}(\rho P)`$ from independent copies of an unknown physical state. Use the [Gaussian circuit model](model.md) with $`D\ge1`$ nearest-neighbor link layers and ideal gates. Each terminal occupation report flips independently with known probability $`0\le p\lt1/2`$. Define

```math
\eta=1-2p,\qquad k=\max\{1,\lceil R/(2D)\rceil\},\qquad t=\eta^k.
```

**Theorem.** For any number of copies, the minimax experiment for estimating $`\theta`$ is equivalent to receiving one independent binary sign of mean $`t\theta`$ per copy. A routed terminal measurement supplies this sign on every input. The converse permits arbitrary amounts of site-local vacuum, the full terminal record, and adaptive choices of circuits between copies. The construction uses at most one gate across each link in each layer, a constant number of vacuum modes per site, and $`O(R+1)`$ gates per shot.

In particular, for $`0<\varepsilon\le1/6`$ and $`0<\delta\le1/4`$, the optimal copy count for additive error $`\varepsilon`$ and failure probability at most $`\delta`$ is

```math
\Theta\!\left(\frac{\log(1/\delta)}{\varepsilon^2\eta^{2k}}\right).
```

A single link layer gives a constant copy bound at ideal readout. At any fixed $`0\lt p\lt1/2`$, keeping the copy bound constant as $`R`$ grows requires link depth linear in $`R`$. For $`D=0`$, an on-site pair still uses one noisy occupation, while an off-site pair admits no information about $`\theta`$ in the worst case. At $`p=1/2`$, every complete reported word is independent of the state. The theorem concerns a single target, with independent report errors and ideal Gaussian gates. [The simultaneous-target law](model.md) assumes ideal occupation readout.

## Route the measured Majoranas

Use a fermionic SWAP to exchange two modes. Its adjoint exchanges both pairs of Majorana generators without changing their signs. When one mode is a vacuum buffer, the gate moves the other mode into that buffer and leaves vacuum behind. All moves below are within the supplied circuit. Their initial and intermediate vacuum modes are local to their sites.

If $`R\le 2D`$, move the two endpoint modes into distinct modes at one common site, at most $`D`$ links from either endpoint. For an on-site target, the original data occupation is enough. Otherwise a local Gaussian rotation maps the transported bilinear to one signed occupation.

If $`R>2D`$, move each endpoint mode inward by $`D`$ links. Divide the remaining interval of length $`R-2D`$ into $`k-1`$ consecutive segments of length at most $`2D`$. At a midpoint of each segment, prepare a two-mode even Bell state in vacuum using the [active pairing gate](protocol.md#one-target). Move its left and right modes to the two ends using at most $`D`$ link layers. Moving halves of different Bell pairs and the two data modes uses disjoint link intervals. When two routes meet at a site, use distinct modes for the two arrivals. One Bell source can prepare its pair locally before the link layers. Allocate distinct vacuum ports for the traversals at each shared site. At most two intervals meet at a site and each contributes at most two ports, in addition to the original data mode. If two routes use separate modes at a shared station in the same layer, their gates remain disjoint. These moves use one fermionic SWAP per traversed link.

After routing, the transported Bell pairs connect consecutive stations. Write $`u,v`$ for the transported target Majoranas. In segment $`j`$, let $`l_j,r_j`$ be the first Majorana of the left mode and the second of the right mode. The transported Bell state has known eigenvalue $`-1`$ for $`K_j=i l_j r_j`$. The measured bilinears in station order are

```math
\begin{aligned}
M_0&=i u l_1,\\
M_j&=i r_j l_{j+1}\quad(1\le j\lt k-1),\\
M_{k-1}&=i r_{k-1}v.
\end{aligned}
```

Choose one disjoint output occupation per station. The local signed Majorana rotation and any compiler sign are the same as in the [one-path construction](protocol.md#one-target). The ordered products obey

```math
\left(\prod_{j=0}^{k-1}M_j\right)\left(\prod_{j=1}^{k-1}K_j\right)=iuv.
```

Thus the known product of link eigenvalues $`(-1)^{k-1}`$ times the product of the $`k`$ ideal station outcomes is a sign of mean $`\theta`$. This identity is in the fermionic algebra and remains valid when the data are correlated with other input modes. After independent report flips, multiply the same reports and known signs. The resulting sign has mean $`\eta^k\theta`$. It uses every shot. Dividing the empirical mean by $`t`$ gives an unbiased estimator and Hoeffding's inequality gives the upper copy bound.

## Bound every reported outcome

Fix the circuit used for one shot and a full observed terminal word $`y`$. If a circuit uses only some occupations, include all as an extension of its record and then forget the unused bits. On all output modes the noisy effect for the full word is a trace-one Gaussian product operator. On each mode its covariance block is $`\eta`$ times the pure Fock covariance block for the corresponding bit. Write $`\Gamma_y`$ for the pure covariance before this scaling. For the convention $`\Gamma_{ab}=\mathrm{tr}(\rho i\gamma_a\gamma_b)`$ at distinct indices, the vacuum block has upper-right entry $`-1`$.

Let $`O`$ be the real orthogonal Majorana action of the circuit. The full effect pulled back before the gates has covariance $`\eta\Gamma_0`$, where $`\Gamma_0=O^{\mathsf T}\Gamma_y O`$ is orthogonal and antisymmetric. Its entries vanish at site distances greater than $`2D`$. Indeed, a row of $`O`$ only reaches sites within $`D`$ links of that output Majorana and $`\Gamma_y`$ pairs only indices on the same site. This bandwidth bound is independent of the number of modes at a site. Ancilla compression preserves the need for a bandwidth estimate even though the resulting data covariance may be dense.

Order the data indices before the ancillary indices for the following block calculation. Write

```math
\Gamma_0=\begin{pmatrix}A&B\\-B^{\mathsf T}&C\end{pmatrix},\qquad J^2=-I,
```

where $`J`$ is the on-site block-diagonal covariance of the known auxiliary vacuum. For $`0\lt p\lt1/2`$ the full operator is positive definite and its compression to that vacuum is nonzero. The normalized data effect has covariance

```math
S(\eta)=\eta A+\eta^2 B(\eta C+J)^{-1}B^{\mathsf T}.
```

This is the Gaussian occupation-projection rule of [Bravyi, Eq. (45) and Section VIII](https://arxiv.org/abs/quant-ph/0404180). To fix the sign, consider one auxiliary mode with Majoranas $`s_1,s_2`$. Inserting its vacuum effect $`(I-i\gamma_{s_1}\gamma_{s_2})/2`$ and using Wick's identity gives the data covariance entry

```math
\Gamma_{ab}+\frac{\Gamma_{a s_1}\Gamma_{b s_2}-\Gamma_{a s_2}\Gamma_{b s_1}}{1-\Gamma_{s_1s_2}}.
```

The multi-mode expression follows by eliminating the vacuum blocks in succession using the Schur complement. Invertibility follows from $`\|\eta C\|<1`$ and orthogonality of $`J`$. This also applies to each principal ancillary block used in the successive elimination.

### Use the spatial bandwidth in the complex disk

Extend the covariance expression to complex $`z`$ with $`|z|<1`$. Define the orthogonal matrix

```math
U=\begin{pmatrix}I&0\\0&J\end{pmatrix}\Gamma_0
=\begin{pmatrix}A&B\\C'&D'\end{pmatrix},\qquad C'=-J B^{\mathsf T},\quad D'=J C.
```

Since $`\|D'\|\le1`$, the function below is analytic in the unit disk and $`S(z)=zT(z)`$.

```math
T(z)=A+zB(I-zD')^{-1}C'.
```

For a data vector $`x`$, put $`s=(I-zD')^{-1}C'x`$. Then $`U(x,zs)=(T(z)x,s)`$. Preservation of the complex Euclidean norm by $`U`$ gives

```math
\|x\|^2-\|T(z)x\|^2=(1-|z|^2)\|s\|^2\ge0.
```

It follows that every entry of $`S(z)`$ has modulus at most one throughout the disk. The coefficient of degree $`j\ge1`$ in $`S(z)`$ is a product of $`j`$ matrices from the blocks of $`\Gamma_0`$, with auxiliary $`J`$ factors only on-site. Hence this coefficient vanishes between sites farther apart than $`2Dj`$. The scalar $`S_{ab}(z)`$ has a zero at the origin of order at least $`k`$. Applying the higher-order Schwarz lemma gives

```math
|S_{ab}(\eta)|\le\eta^k.
```

For example, divide by $`z^k`$, use the maximum-modulus principle on each circle of radius $`r<1`$, and take $`r`$ to one. With no auxiliary modes the covariance is simply $`S(z)=zA`$. At $`p=0`$ the required bound is one, which follows from the operator norm of $`P`$ on every nonzero normalized effect. This case needs no inverse at $`z=1`$. When $`D=0`$ and $`R>0`$, the block expressions remain site-local and the response vanishes. At ideal reports locality holds by direct on-site factorization.

## Reduce the optimal experiment to one sign

Consider the data states $`\rho_\theta=(I+\theta P)/2^n`$ for $`-1\le\theta\le1`$. They realize all target means and are physical parity-preserving states. Let $`q_0(y)`$ denote a shot's baseline probability. On the baseline support, the measurement probabilities satisfy

```math
q_\theta(y)=q_0(y)(1+\theta r_y),\qquad |r_y|\le t,\qquad \sum_y q_0(y)r_y=0.
```

Here $`r_y`$ is the normalized data effect's expectation of $`P`$. Zero baseline probability means a zero effect and can be omitted. The second property follows from the covariance bound, and the third from completeness and tracelessness of $`P`$.

Suppose a sign $`b`$ is supplied with mean $`t\theta`$. Conditional on that sign, sample a terminal word using the stochastic rule

```math
K(y\mid b)=q_0(y)(1+b r_y/t).
```

The inequality for $`r_y`$ gives nonnegativity, and the zero baseline mean gives normalization. Averaging over the supplied sign reproduces $`q_\theta(y)`$. This rule is independent of $`\theta`$. For an adaptive protocol, feed independent signs through this rule sequentially, choosing its circuit-specific kernel from the simulated previous record. This simulates the entire protocol for the states $`\rho_\theta`$. Hence the worst-case risk for any loss on $`\theta`$ over all input states is at least the optimal risk of the binary experiment. The routed circuit attains the binary experiment for arbitrary inputs, proving equality at every copy count. The case $`t=0`$ gives no information on the same state family.

For the lower sample bound take $`\theta=0`$ and $`\theta=3\varepsilon`$. An estimator with the stated guarantee distinguishes them by thresholding at $`3\varepsilon/2`$. For one sign the KL divergence from the first law to the second is at most $`9\varepsilon^2t^2`$, by $`-\log(1+x)\le -x+x^2`$ for $`|x|\le1/2`$. Binary data processing for the test requires total divergence at least a constant times $`\log(1/\delta)`$. The independent-sign reduction applies this bound also to protocols using the full adaptive record.

## Simultaneous measurements

The [weighted load theorem](extension.md) uses the analytic response above as a vector across the target set. This bounds the information available at shared endpoints and across a hardware cut in the presence of independent report errors.
