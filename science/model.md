# Model and copy complexity

Consider $`n`$ sites of a line with one data fermionic mode per site. Write $`\gamma_1,\ldots,\gamma_{2n}`$ for the data Majoranas in site order, satisfying $`\{\gamma_a,\gamma_b\}=2\delta_{ab}I`$. The data are independent copies of an unknown state with fixed physical site labels. The state may be mixed and may contain either parity sector. The supplied nonempty target set $`S`$ consists of distinct unordered pairs of data Majoranas, with each target observable oriented as $`P_{ab}=i\gamma_a\gamma_b`$ for $`a\lt b`$. Write $`M=|S|`$.

For each copy, initialize site-local ancillary modes in vacuum, apply one- or two-mode parity-preserving Gaussian gates, then measure mode occupations. Gates in a layer act on disjoint physical modes. Each gate acts within a site or across neighboring sites. There are at most $`D`$ layers containing gates across links and at most $`w`$ two-mode gates across any link in one layer. The upper bound uses $`w`$ independent port connections on each link and local access between data, port and storage modes within a site. Gaussian gates may change particle number by an even amount. Arbitrary classical processing can use the full outcome string, and a circuit can depend on previous shots. Each shot measures just one copy. The bounds here use ideal occupation reports. For one target with independent report flips, see the [optimal noisy readout](noisy-readout.md).

Let $`\Delta`$ be the maximum number of targets incident on a single data Majorana, and let $`F`$ be the maximum number of target intervals crossing any link. An on-site target crosses no link, so $`F=0`$ when all targets are on-site. Let $`N_*`$ be the minimum number of copies needed for simultaneous additive error $`\epsilon`$ with failure probability at most $`\delta`$ on every allowed state. There are absolute constants $`c,C>0`$ such that for $`0\lt \epsilon\le1/6`$, $`0\lt \delta\le1/4`$, and positive integers $`w,D`$,

```math
c\,\frac{\log(1/\delta)}{\epsilon^2}
\max\left\{\Delta,\frac{F}{wD}\right\}
\;\le\; N_*
\;\le\;
C\,\frac{\log(2M/\delta)}{\epsilon^2}
\max\left\{\Delta,\frac{F}{wD}\right\}.
```

The lower bound permits any number of unentangled site-local vacuum modes. The upper bound uses $`O(s)`$ vacuum port and storage modes per site for $`s\le wD`$ selected color classes, with $`\lceil s/w\rceil`$ layers containing link gates and $`O(\lceil s/w\rceil+1)`$ Gaussian gate layers in total. The circuit uses $`O(ns)`$ two-mode gates and occupation reports per shot. The occupation measurement round and classical parity computation are outside the gate-layer count.

The two resource terms distinguish measurement requests with the same Majorana degree. A list of disjoint local pairs and a list of disjoint pairs all routed across one link both have degree one. With one rail and constant depth, the first admits logarithmically many copies at fixed precision and confidence, while the second needs copies linear in the number of crossing targets. A single distant pair has degree and cut congestion one.

## Banded covariance

For all bilinears between sites at distance at most $`R`$, where $`1\le R\lt n`$, the maximum target degree is $`\Theta(R)`$ and the maximum cut congestion is $`\Theta(R^2)`$. The latter follows by taking $`\lfloor (R+1)/2\rfloor`$ sites on either side of an interior cut and counting the four Majorana pairs per site pair. Thus

```math
\Omega\!\left(
\frac{R^2\log(1/\delta)}
     {\min\{R,wD\}\epsilon^2}
\right)
\;\le\;N_*\;\le\;
O\!\left(
\frac{R^2\log(2nR/\delta)}
     {\min\{R,wD\}\epsilon^2}
\right).
```
