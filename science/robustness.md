# Visibility and readout errors

## Ancilla-free occupation readout

An ancilla-free Gaussian circuit on one fermionic mode per site acts on the Majoranas by a real orthogonal matrix $`O`$. With $`D`$ layers containing link gates, a row of $`O`$ can connect only sites within $`D`$ links of its output site. The covariance of a measured Fock basis state $`|z\rangle`$ is a direct sum of on-site two-by-two blocks. Consequently its retrodicted covariance $`O^\top\Gamma_zO`$ has zero entries between data sites more than $`2D`$ links apart.

For such a target $`P_j`$, the states $`(I+aP_j)/2^n`$ and $`I/2^n`$ have identical full outcome distributions for every allowed ancilla-free circuit. The obstruction holds under any classical processing of the raw occupation strings or circuit selection based on previous shots. The ancillary protocol changes this visibility property by preparing Bell pairs across links inside the charged circuit.

## Terminal report noise

An individual path of length $`m`$ uses $`m+1`$ separate occupation signs. If the reported signs have independent flip probability $`p\lt 1/2`$, the recovered sign's mean is attenuated by $`(1-2p)^{m+1}`$. Dividing by this contrast with known $`p`$ is unbiased and increases the second moment by $`(1-2p)^{-2(m+1)}`$. This is the behavior of the direct product estimator. The [optimal noisy readout](noisy-readout.md) transports modes to shorten the report parity and proves the best possible depth and copy law for one target. The [simultaneous-target copy law](model.md) uses ideal occupation readout.
