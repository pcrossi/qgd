# 12 — Residual cosmological response: elongation and torsion

How strongly must the exterior resist deformation to explain the difference between the full fourth-degree reading and [Note 09](09_comparison.md)? At the interface we impose an effective Robin condition: the exterior reaction is linear in fiber displacement and adds to the interior conormal. At fixed load a positive reaction reduces deformation. We hold the angular projector fixed and assume the determinant interpretation of [Note 02](02_projection_and_work.md).

Let $\xi$ denote four deformations, $F$ the applied load and $\Pi_n=\mathsf K\xi$ the internal reaction with positive stiffness $\mathsf K$. Measure exterior stiffness $\mathsf R_{\rm cos}$ in internal units. For one elongation and three equivalent torsions we assume

$$
\Pi_n+\mathsf R_{\rm cos}\xi=F,\qquad
\mathsf D=\mathsf K^{-1/2}\mathsf R_{\rm cos}\mathsf K^{-1/2}
=R\,\mathrm{diag}\left(f,\frac{1-f}{3},\frac{1-f}{3},\frac{1-f}{3}\right).
\tag{1}
$$

Here $R=\mathrm{tr}\,\mathsf D\ge0$ is the total relative reaction and $0\le f\le1$ the elongation fraction. This specifies stiffness allocation; work allocation also depends on deformations. As geometric susceptibility changes from $\mathsf K^{-1}$ to $(\mathsf K+\mathsf R_{\rm cos})^{-1}$, the determinant ratio is $1/\det(I+\mathsf D)$. Taking its fourth root gives

$$
\frac{\alpha_{\rm eff}}{\alpha_{(4)}}=
\left[(1+fR)\left(1+\frac{1-f}{3}R\right)^3\right]^{-1/4}.
\tag{2}
$$

Expanding the logarithm of (2) and returning to the ratio gives

$$
\frac{\alpha_{\rm eff}}{\alpha_{(4)}}=
1-\frac R4+
\left[\frac1{32}+\frac18\left(f^2+\frac{(1-f)^2}{3}\right)\right]R^2
+O(R^3).
\tag{3}
$$

To first order the electric reading detects only the trace. The distribution enters at second order. Exactly, the four factors of $\det(I+\mathsf D)$ average to $1+R/4$. By the arithmetic–geometric mean inequality, at fixed $R>0$ their product is largest only for $f=1/4$. Since it increases strictly with $R$ for fixed $f$, equal sharing requires the smallest total reaction for a given correction.

For inverse calibration take $a=\alpha_{(4)}^{-1}=137.035993887$ and $b=\alpha_{\rm ref}^{-1}=137.035999177$. Equating the product in (2) to $(b/a)^4$ gives the exact interval

$$
4(b/a-1)\le R\le (b/a)^4-1.
\tag{4}
$$

The lower bound corresponds to four equal shares. The upper bound follows from $\det(I+\mathsf D)\ge1+R$ and occurs for pure elongation. Relative stiffnesses are in parts per billion. Extra digits in the last column compare solutions at fixed central values.

| Elongation fraction | Elongation | Each torsion | Total |
|---:|---:|---:|---:|
| 0% | 0.000 | 51.471 | 154.411987 |
| 10% | 15.441 | 46.324 | 154.411987 |
| 25% | 38.603 | 38.603 | 154.411986 |
| 50% | 77.206 | 25.735 | 154.411987 |
| 75% | 115.809 | 12.868 | 154.411990 |
| 90% | 138.971 | 5.147 | 154.411993 |
| 100% | 154.412 | 0.000 | 154.411995 |

[Bisection](scripts/robin.py) reproduces the table at 36 and 60 digits. The range is below $10^{-5}$ ppb, whereas linear propagation of [Note 09](09_comparison.md) integration and reference uncertainties gives about $27.5$ ppb in $R$. Calibration estimates the required reaction but leaves $f$ undetermined. The minimum in (4) is a determinant property. A physical preference for isotropic sharing would require an exterior response independent of the reference.
