# 01 — From the action to the electric channel

When two charges are separated in a linear medium, the interaction energy coefficient depends both on the charge unit and on the medium. A geometric comparison must first specify which current represents unit charge. Rescaling the potential alone would change the inferred constant.

## What varies

We start from the action of quantum geometrodynamics with $n=4$:

$$
\begin{aligned}
\mathcal S&=\int_\gamma\left[\int_{\mathcal M_{\mathbb C}}
\frac{\hbar}{\Lambda_C^2}
\left\{\tau\left(R_B+g^{\mu\bar\nu}\partial_\mu f
\partial_{\bar\nu}\bar f\right)+\frac{f+\bar f}{2}-n\right\}
\mathcal U\sqrt{\det g}\,d^{2n}z\right]\frac{d\tau}{\tau},\\
R_B&=R_{\rm LC}-\tfrac14 H_{ABC}H^{ABC},\qquad
H=d_J^c\omega,\qquad \omega(X,Y)=g(JX,Y).
\end{aligned}
\tag{1}
$$

Here $g$ is the Hermitian metric, $J$ the complex structure and $R_{\rm LC}$ the Levi-Civita scalar. The contraction of $H$ sums all indices without a factorial divisor. The constant $\Lambda_C$ sets the action scale. We write $f=-\ln\rho+iS_R/\hbar$, with $\rho>0$ on the real slice, and $\mathcal U=\rho/(4\pi z_\tau)^4$. The parameter $\tau$ runs along the oriented contour $\gamma$; $z_\tau$ is the complex contour variable. We take probability averages on a positive slice. The weight, metric and induced torsion all vary in (1).

The local domain is $\mathbb R^4\times T^4$. Our compact cosmological representative $S^3\times T^5$ has no boundary and has one clock cycle and four internal cycles in this chart. The angular average describes a stationary population. Propagation would also require temporal data and a causal contour for the mode. Here we examine static normalization without pulse initial conditions.

## From response to measurement

Choose a primitive generator $\xi_Q$ of period $2\pi$ and define unit current by the winding-one character. Horizontal displacement $dy^m+\xi_Q^m A_a dx^a$ replaces the external derivative by $\partial_a-A_a\xi_Q^m\partial_m$. On this character $\xi_Q^m\partial_m$ acts as $i$. This fixes the scale of $A$. We assume transport to the local current without leakage and with the same source–response pairing.

On an admissible stationary background take the constrained second variation at fixed periods. Write the electric perturbation as $va$ with normalized direction $v$ and amplitude $a$. Let $y$ denote the responding channels and $Z$ the blocks of the quadratic form. Solving the internal stationarity equation and substituting gives

$$
Z_{\perp\perp}y=-Z_{\perp Q}va,\qquad
Z_Q^E=v^T(Z_{QQ}-Z_{Q\perp}Z_{\perp\perp}^{-1}Z_{\perp Q})v .
\tag{2}
$$

The inverse requires common domains and boundary conditions, a source compatible with the null modes and invertibility on the chosen complement. Stationarity in $y$ suffices even at a saddle. The result depends on the background and the identification of the electric coefficient. A static Hessian alone does not determine temporal propagation.

In rationalized units $\hbar=c=1$, assume local electrostatics with constant $Z_Q^E>0$ and zero potential at infinity. For a unit source the flux through a sphere of radius $r$ satisfies $-4\pi r^2 Z_Q^E\partial_r\Phi=1$, giving $\Phi=1/(4\pi Z_Q^E r)$. The dimensionless interaction coefficient is

$$
\alpha_E=\frac{1}{4\pi Z_Q^E}.
\tag{3}
$$

The sphere and infinity belong to the idealized local limit. This fixes the readout convention. The cosmological calculation must still supply the strength, as discussed in §16.1.

[02 — How a four-component response enters this coefficient](02_projection_and_work.md)
