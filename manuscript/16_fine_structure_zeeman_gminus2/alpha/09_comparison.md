# 09 — Metrological comparison and scope

The coefficient in (3) describes the long-range electric interaction. Our reference is the inverse fine-structure constant at low energy. We assume transport to the laboratory preserves the current unit of [Note 01](01_action_and_channel.md).

## Inputs and computational independence

The [NIST CODATA 2022 table](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), entry “inverse fine-structure constant”, gives $A_{\rm ref}=137.035999177$ with standard uncertainty $u_{\rm ref}=0.000000021$. This is a recommended value from a metrological adjustment rather than an individual measurement. The [comparison program](scripts/comparar.py) fixes the edition and values.

The [integrator](scripts/reproduzir.py) computes volumes and inverses without importing the comparison program. The latter reconstructs inverses from volumes and checks rounding. As [Note 07](07_selection.md) explains, the fourth-degree pair selection was exploratory. Separate programs prevent numerical dependence on the recommended value without making the selection a blind prediction.

## Dimensionless results

For each positive response $C$, define

$$
A=\alpha^{-1}=\frac{8\pi^4}{9C},\qquad
d_{\rm ppb}=10^9\frac{A-A_{\rm ref}}{A_{\rm ref}},\qquad
u_{\rm num}(A)\simeq A\,\frac{\mathrm{EP}(C)}{C}.
\tag{31}
$$

A negative deviation means stronger coupling than recommended. The last column gives parts per billion of the inverse, not of $\alpha$.

| Construction | C | Inverse A | Deviation (ppb) |
|---|---:|---:|---:|
| Independent | 0.631816895705 | 137.042645243 | +48 498.7 |
| Geometric | 0.631847154049 | 137.036082448 | +607.7 |
| Fourth-degree pairs, even term only | 0.631847453929 | 137.036017410 | +133.1 |
| Fourth-degree pairs, both terms | 0.631847562387 | 137.035993887 | −38.6 |
| Pairs through degree eight | 0.631860304316 | 137.033230455 | −20 204.3 |
| All supports through degree eight | 0.631860290818 | 137.033233383 | −20 183.0 |

[Comparison output](results/comparison.md). Extra digits facilitate checking. For both parities at degree four the propagated SE of the inverse is $9.43\times10^{-7}$. The difference $-5.29\times10^{-6}$ equals −5.61 times $\sqrt{u_{\rm num}^2+u_{\rm ref}^2}$ assuming independent errors. The estimates are close but disagree within those errors. This diagnostic excludes physical reduction error, sector selection uncertainty, truncation of alternatives and a global quadrature bound. It is not a statistical test of the full theory.

## What readers can verify

Lattice counting, uniformization, angular projection and pair coefficients have explicit derivations under the stated assumptions. The integrals are computed independently of the metrological datum. The [geometric approximation](08_geometric_approximation.md) quantifies the proximity of two expressions on the same scale.

The main physical distinction is between measuring an oriented correlation of four amplitudes and reading normalized intensities. Restoring other degrees changes the result by much more than the SE. A predictive derivation must show why the electric channel selects (26), including its independent baseline, over (24). Metrology cannot decide which operation the action implements.
