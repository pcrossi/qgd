# 04 — Five readings of a single wave

Uniform individual readings allow the chart of [Note 03](03_chamber_and_measure.md). Independence would additionally require the common state to transmit no correlations. A free model lets us calculate that transmission without experimental data.

## From the Hopf circle to the modes

On the round $S^3\subset\mathbb C^2$, set $a_j=2\pi j/5$ and $z_j=(e^{ia_j},1)/\sqrt2$ for $j=0,\dots,4$. The Hopf map $(2z_1\bar z_2,|z_1|^2-|z_2|^2)$, where the indices now refer to components, projects these points onto the equator. Choose the holomorphic quadratic harmonic with its induced inner product:

$$
b(z)=(z_1^2,\sqrt2 z_1z_2,z_2^2),\qquad
b(z_i)b(z_j)^\dagger=(z_i z_j^\dagger)^2.
\tag{12}
$$

The monomials are harmonic in four real dimensions because the complex Laplacian contains an antiholomorphic derivative. Normalization follows by expanding the square. The sector and equal spacing are assumptions; geometry allows other harmonics. Assigning one reading per cycle is part of the preparation, without identifying the five-cycle lattice with the five points on the sphere.

Take two independent complex output planes. For each, let $U,V$ be independent vectors of three independent proper complex Gaussian variables with zero mean and unit complex variance. The readings share free carrier quadratures:

$$
Y_j=b(z_j)(U\cos a_j+V\sin a_j).
\tag{13}
$$

The two planes use twelve complex amplitudes. Normalizing the entire vector to the uniform sphere leaves the contrasts unchanged because the common scale cancels. Define $X_j=|Y_{j,1}|^2/(|Y_{j,1}|^2+|Y_{j,2}|^2)$. At each point the intensities are independent unit-mean exponentials. The sum $s$ and fraction $X$ have joint density $s e^{-s}$ on $s>0$, $0<X<1$. Each $X$ is therefore uniform. Sorting $|2X_j-1|$ in descending order gives the five magnitudes $|x_i|/L$ in (10). We retain the original fractions for the phase readout.

## What a pair transmits

For $\Delta=a_i-a_j$ the inner product in (12) is $e^{i\Delta}\cos^2(\Delta/2)$. The quadratures in (13) supply $\cos\Delta$. Removing local phase leaves intensities unchanged. Replacing $Y_j$ by $e^{-ia_j}Y_j$ gives

$$
K_{ij}=\cos\Delta\,\frac{1+\cos\Delta}{2},\qquad
K_1=\frac{1+\sqrt5}{16},\quad K_2=\frac{1-\sqrt5}{16}.
\tag{14}
$$

Here 1 and 2 denote cyclic distance. For a primitive fifth root $\zeta$, dividing the sum of the five roots by $\zeta^2$ shows that $u=\zeta+\zeta^{-1}$ satisfies $u^2+u-1=0$. The sign of $\cos(2\pi/5)$ distinguishes the roots.

In real coordinates of unit variance each plane has cross block $K_{ij}I_2$ after the local rotation. Before rotation the block carries an additional rotation of determinant one. Together the planes give

$$
\det M_{ij}=K_{ij}^4,\qquad
\sum_{i<j}\det M_{ij}=5(K_1^4+K_2^4)=\frac{35}{4096}.
\tag{15}
$$

The fourth power comes from an amplitude correlation determinant. The ratio in (6) concerns a force-to-deformation map. Their matching dimensions motivate testing the identification, but the matrices act on different spaces. We next calculate the readout volume with and without the correlations in (14).
