# 03 — The chamber, the integrated fiber and relative volumes

The [mechanical volume ratio](02_projection_and_work.md) involves four directions. The cosmological domain has five cycles. We retain the measure of the fifth cycle throughout integration.

## Which configurations are equivalent?

Assume a toroidal lattice with Gram matrix $c_T^2 I_5$, $c_T>0$, and uniform angular measure. Each $\theta_i$ has period $2\pi$. Centered half-phases $x_i=\theta_i/2$ lie in $[-L,L)$, $L=\pi/2$. The unnormalized angular volume is $\pi^5$. The angular chart removes the dimensional Gram factor; physical volume carries an additional $(2c_T)^5$.

An integral linear lattice automorphism preserving the Gram matrix has orthonormal integer columns. Each has exactly one nonzero entry, ±1. For the chamber average we use $\Gamma=W(D_5)$: all permutations are allowed and the product of the five signs must be positive. Four signs determine the fifth:

$$
|\Gamma|=2^4\,5!=1920.
\tag{7}
$$

The ensemble transports the labels of the complex structure, clock and source together. Fixing the oriented clock as a vector leaves only $2^3\,4!=192$ transformations before further constraints. Thus (7) requires specifying what moves with the frame. Alternatively, fixing the total orientation and that of $S^3$ requires positive determinant on the torus. The sign product then equals the permutation parity. This earlier convention gives the same group order and volume, but the two realizations share only the 960 transformations with even permutations.

Away from ties and zeros, sorting magnitudes fixes the permutation. Making the first four entries positive fixes four signs; the last ensures even reversal parity. The stabilizer is trivial and the exceptional faces have measure zero. The unique representative satisfies

$$
\mathcal C=\{L\ge x_1\ge x_2\ge x_3\ge x_4\ge |x_5|\}.
\tag{8}
$$

## Integrating out the fiber

Given the first four coordinates, the fifth spans length $2x_4$. The projected measure is $2x_4\,d^4x$. Successive integration over $x_4,x_3,x_2,x_1$ gives $x_3^2,x_2^3/3,x_1^4/12,L^5/60$. Hence

$$
V_{\rm cam}=\frac{L^5}{60}=\frac{\pi^5}{1920},
\qquad \Pr(\mathcal C)=\frac1{1920}.
\tag{9}
$$

The first number uses the stated chart. The second is invariant under reparametrization with the transported measure.

## Four uniform variables

Given $x_{i-1}$, the fraction of remaining volume below $x_i$ is a power because all free coordinates scale with the same bound. With $x_0=L$:

$$
F_i=(x_i/x_{i-1})^{6-i},\quad i=1,\ldots,4,\qquad
F_5=|x_5|/x_4 .
\tag{10}
$$

The triangular Jacobian of the first four variables is the product of the diagonal entries $(6-i)x_i^{5-i}/x_{i-1}^{6-i}$, namely $120x_4/L^5$. Thus

$$
2x_4\,d^4x=V_{\rm cam}\,d^4F .
\tag{11}
$$

Conditionally, $F_5$ is uniform and both signs of $x_5$ are equally likely. Independence of all five fractions holds for the uniform chamber reference. For readings of a common wave, ordering magnitudes still defines (10), but the resulting law must be recomputed.

The exact transformation to uniform coordinates in (11) lets us compare measures. Equating (9) with (6) further requires the physical response to transport the force cell to this measure on the same scale. [Note 04](04_five_readings.md) investigates this step using correlated readings.
