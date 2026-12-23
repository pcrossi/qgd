# 13 — Sensitivity to electric normalization

Replace only $a=\alpha_{\rm geom}$ by $b=\alpha_{(4)}$, holding masses, scales, thresholds and background parameters fixed. The [program](scripts/sensibilidade.py) evaluates dimensionless ratios in parts per million using the rounded central inverse from Note 09. This algebraic sensitivity check does not solve the chapters anew.

| Expression | Relative change (ppm) |
|---|---:|
| Leading term $\alpha/(2\pi)$ | +0.646262 |
| Coulomb scale proportional to $\alpha^2$ | +1.292525 |
| Contribution proportional to $\alpha^4$ | +2.585051 |
| Newton group in the reduced formula of Chapter 20 | +46.871410 |

Powers give the ratio $(b/a)^p$. In the [gravitational reduction](<../../20_gravity_cosmology/20.2 - Newton's dimensionless group.md>), the exponential amplifies the change:

$$
\frac{\Pi_G(b)}{\Pi_G(a)}
=\left(\frac ba\right)^4\frac{1+b}{1+a}
\exp\left(\frac{1/a-1/b}{2}\right).
$$

The historical [magnetic check](../scripts/gminus2_leading_term.py) and Chapter 20 distinguish geometric and metrological inputs. Checks using laboratory constants, such as the [hydrogen spectrum](../../22_hydrogen_atom/scripts/gdq_dirac_operational_comparison.py), start from another baseline. The table neither corrects these results nor implies that the entire spectrum follows a single power.
