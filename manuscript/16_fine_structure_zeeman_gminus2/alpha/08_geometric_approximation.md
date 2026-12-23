# 08 — What is lost by replacing work with chamber volume?

[Note 03](03_chamber_and_measure.md) integrated an angular measure. [Note 06](06_correlations.md) integrated a work function with correlations. To compare them we fix the half-phase chart, unit of generalized force and projector of [Note 02](02_projection_and_work.md). Rescaling the chart alone would change the raw chamber volume.

## The observed compensation

Define the independent baseline deficit and the fourth-degree pair increment by

$$
D_0=V_{\rm cam}-V_{\rm ind},\qquad
D_4=\frac{35}{4096}B_2,\qquad
\delta V=D_4-D_0 .
\tag{28}
$$

The first difference uses $V_{\rm cam}=\pi^5/1920$. The second contribution follows from (22)–(26) without that input. The [reference run](results/reproduction.md) gives the following values in millionths of a volume unit:

| Quantity | Value |
|---|---:|
| Deficit $D_0$ | 30.5288224 |
| Increment $D_4$ | 30.9408403 |
| Excess $\delta V$ | 0.4120179 |

The increment exceeds the deficit by about 1.35% of the deficit. Both are small relative to chamber volume, so the excess is only 2.585 parts per million of that volume.

## Taking the fourth root

In the same response units let $C_{\rm geom}=V_{\rm cam}^{1/4}$, $x=\delta V/V_{\rm cam}$ and $y=C_{(4)}/C_{\rm geom}-1$. For $x>-1$, taking the positive root gives

$$
\frac{\alpha_{(4)}}{\alpha_{\rm geom}}
=\frac{C_{(4)}}{C_{\rm geom}}=(1+x)^{1/4},\qquad
\alpha_{\rm geom}=\frac9{8\pi^4}\left(\frac{\pi^5}{1920}\right)^{1/4}.
\tag{29}
$$

The common projection factor cancels. After substitution for $x$, [Lean](lean/FineStructurePairs.lean) verifies $x-4y=y^2(6+4y+y^2)$ in theorem fourthRootResidual. For the observed sign $x\ge0$, the second derivative of $(1+x)^{1/4}$ is $-3(1+x)^{-7/4}/16$. The Taylor remainder gives

$$
0\le \frac{x}{4}-y\le\frac{3x^2}{32}.
\tag{30}
$$

The central values give $x=2.58504387\times10^{-6}$ and $y=6.46260342\times10^{-7}$. The geometric formula omits 0.6463 ppm in $C$ relative to $C_{\rm geom}$. Keeping the linear term leaves a relative error below $6.27\times10^{-13}$ on the same scale. For the inverse coupling the exact factor is $1/(1+y)$.

The bound controls the expansion **once the residual is known**. A homogenization law would require a dynamical family of states in which $D_4-D_0$ becomes controllably small. This comparison quantifies the approximation for the chosen ensemble. [Note 09](09_comparison.md) compares both expressions with an external reference.
