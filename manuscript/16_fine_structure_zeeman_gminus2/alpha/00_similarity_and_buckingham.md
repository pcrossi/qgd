# 00 — The electromagnetic similarity parameter

In the local electromagnetic regime the dimensions of $(e,\hbar,c,\epsilon_0)$ in mass, length, time and charge are

$$
[e]=Q,\qquad
[\hbar]=ML^2T^{-1},\qquad
[c]=LT^{-1},\qquad
[\epsilon_0]=M^{-1}L^{-3}T^2Q^2.
$$

The dimensional matrix has rank three. By [Buckingham’s](https://doi.org/10.1103/PhysRev.4.345) $\Pi$ theorem the four quantities form one independent dimensionless group, which we may take as $e^2/(\epsilon_0\hbar c)$. Any numerical multiple is also dimensionless. Which normalization describes the interaction of two charges?

In SI units Gauss’s law supplies the normalization. Spherical symmetry distributes the electric flux $e/\epsilon_0$ of a point charge in vacuum uniformly over an area $4\pi r^2$. This gives the factor $1/(4\pi)$ in Coulomb’s law and hence in the fine-structure constant:

$$
\alpha=\frac{e^2}{4\pi\epsilon_0\hbar c}.
$$

Thus $\alpha$ compares two energy scales. For elementary charges a distance $r$ apart, the magnitude of the Coulomb interaction energy is $E_C(r)=e^2/(4\pi\epsilon_0r)$. Comparing it with the propagation scale $E_g(r)=\hbar c/r$ gives

$$
\frac{E_C(r)}{E_g(r)}=\alpha.
$$

Distance cancels because both energies scale alike in this limit. A related interpretation appears in [Sommerfeld’s analysis of hydrogen fine structure](https://physics.nist.gov/cuu/Constants/alpha.html). In the Bohr model with a stationary nucleus, the same constant compares the electron speed on the first circular orbit with the speed of light: $\alpha=v_1/c$.

## Rank and normalization

With columns $(e,\hbar,c,\epsilon_0)$ and rows $(M,L,T,Q)$ the dimensional matrix is

$$
D=
\begin{pmatrix}
0&1&0&-1\\
0&2&1&-3\\
0&-1&-1&2\\
1&0&0&2
\end{pmatrix}.
$$

The kernel contains $(2,-1,-1,-1)^T$, so the rank is at most three. The minor with rows $(M,L,Q)$ and columns $(e,\hbar,c)$ has determinant $1$. Thus the rank is three and the kernel is one-dimensional. All dimensionless monomials are powers of $e^2/(\epsilon_0\hbar c)$.

## The Reynolds analogy

The Reynolds number compares competing mechanisms. In QGD we ask how charge-induced deformation compares with the response of the medium. The [torsion–Reynolds check in Chapter 4](../../04_action_consistency/scripts/verify_reynolds_torsion_closure.py) considers identifying an elastic–torsional ratio with $\alpha$ as a radial equilibrium hypothesis. Using it to determine $\alpha$ again would be circular. Here dimensional analysis identifies the ratio to investigate; the [electric channel](01_action_and_channel.md) supplies its physical normalization.
