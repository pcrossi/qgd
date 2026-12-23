# 07 — Does the determinant select degree four?

In [Note 04](04_five_readings.md) a cross-covariance determinant gave exactly the fourth power. In [Note 06](06_correlations.md) that power was one term in an expansion. Can we identify the two operations?

## A case of exact selection

Let $A,B$ be real four-by-four matrices. Each column pair $(A_j,B_j)$ is centered with the same cross moment $M$. Assume independent pairs with finite second moments. Expansion over permutations gives

$$
E[\det A\det B]=
\sum_{\sigma,\tau}\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)
\prod_{j=1}^4 M_{\sigma(j),\tau(j)}=4!\det M .
\tag{27}
$$

For each fixed permutation of the first matrix, reindexing columns leaves a determinant expansion. Thus an oriented-volume readout with four independent realizations selects exactly $K_d^4$ when $M$ is the block in (15).

The intensity readout measures all four components in one shared realization. Products in (17) use positive scales, and (22) divides by total intensity. These operations do not automatically meet the four-column assumption in (27). Mechanically, cross-covariance alone does not give the derivative of deformation with respect to force in (6).

## Discriminating test

Fix the circuit and work function. Change only the density terms retained. The [reproduced results](results/reproduction.md) use 12 replicates of $2^{16}$ points, propagating the standard error (SE) across replicates to $C$:

| Readout | C | SE of C | Inverse from projector |
|---|---:|---:|---:|
| Independent, deterministic | 0.631816895705 | — | 137.042645243 |
| Fourth-degree pairs, even term only | 0.631847453929 | 3.29 × 10⁻⁹ | 137.036017410 |
| Fourth-degree pairs, both terms | 0.631847562387 | 4.35 × 10⁻⁹ | 137.035993887 |
| Pairs through degree eight | 0.631860304316 | 2.10 × 10⁻⁷ | 137.033230455 |
| All supports through degree eight | 0.631860290818 | 2.11 × 10⁻⁷ | 137.033233383 |

The odd term changes $C$ by about $1.08\times10^{-7}$. Restoring the remaining pair degrees changes it by about $1.27\times10^{-5}$. Thus selection in (26) matters numerically. The sum through degree eight has no certified bound on the full remainder here.

The last two deterministic grids differ in volume by about $2\times10^{-14}$. The series bound in (20) is below $2.64\times10^{-13}$. Independent angular-remainder quadrature gives $C=0.63181919\pm0.00000167$. The SE excludes common reference error and does not certify the physical model.

## Scope

These calculations are direct evaluations and convergence and consistency checks. No coefficient in (26) was fitted to experiment. We highlighted degree four after inspecting alternatives with the geometric expression already known. The choice is exploratory rather than a blind prediction.

If the electric reduction retains the baseline and only the pair term in (26), with normalizations (3) and (5), the table gives the resulting coupling. Derivation from the action would require an operation on the conjugate response that reproduces (25) and removes the other terms of (24) and the other supports. Lemma (27) alone does not supply it.
