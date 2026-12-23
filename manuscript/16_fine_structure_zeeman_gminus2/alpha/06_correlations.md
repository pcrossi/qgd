# 06 — How two channels change the integral

The [readout](05_independent_volume.md) depends on all five fractions. Even when only two channels correlate, the other three still enter the ordering and the minors. We expand the joint density while holding the work function fixed.

## From amplitude to intensity

For a unit-variance proper complex Gaussian, intensity $I$ has density $e^{-I}$ on $I>0$. Ordinary Laguerre polynomials are orthonormal for this weight. Their generating function is $(1-t)^{-1}\exp[-It/(1-t)]$. For two amplitudes with covariance $K$, the Gaussian integral of the product of generators reduces to

$$
E\left[\sum_{a,b\ge0} L_a(I_i)L_b(I_j)t^a u^b\right]
=\frac{1}{1-|K|^2tu}.
\tag{21}
$$

Indeed, the intensity Laplace transform is $1/\det(I+\Sigma D)$, where $\Sigma$ is the amplitude covariance and $D=\operatorname{diag}(t/(1-t),u/(1-u))$. The generator prefactors cancel the denominators in $D$. Only equal endpoint degrees survive, even for negative $K$.

Each channel has two independent planes. Conditional on $X=x$, the intensity sum $s$ has weight $se^{-s}$. Projection onto the contrast gives

$$
\begin{aligned}
P_{ab}(x)&=\int_0^\infty L_a(sx)L_b(s(1-x))se^{-s}\,ds\\
&=\sum_{j=0}^a\sum_{k=0}^b(-1)^{j+k}
\binom aj\binom bk\binom{j+k}j(1+j+k)x^j(1-x)^k .
\end{aligned}
\tag{22}
$$

The combinatorial factor comes from integrating $s^{j+k+1}$. For positive $m=a+b$, define

$$
B_m=E_{\rm ind}\left[\mathcal W(X)\frac1{10}
\sum_{i<j}\sum_{a+b=m}P_{ab}(X_i)P_{ab}(X_j)\right].
\tag{23}
$$

The symmetry of (18) makes all ten pair integrals equal. There are five sides and five diagonals. By (21), retaining only contributions supported on two channels and summing all degrees gives

$$
V_{\rm pares}=V_{\rm ind}+5\sum_{m\ge1}
(K_1^{2m}+K_2^{2m})B_m .
\tag{24}
$$

Support on two channels means exactly two nonzero local degrees. The total degree is $2m$. Products involving three or more channels belong to other sectors even at the same total degree.

## Both parities at degree four

With $t=2x-1$ and $p=(3t^2-1)/2$, (22) gives $P_{20}=(p-t)/2$, $P_{02}=(p+t)/2$ and $P_{11}=-p$. Summing the three products of local degree two gives

$$
\mathcal K_4(i,j)=\tfrac32 p_i p_j+\tfrac12 t_i t_j .
\tag{25}
$$

The second term is odd in each contrast but even under simultaneous reversal. The readout at $d=1/5$ depends only on magnitudes and removes it. The second successor involves relative phases and can preserve it. With (15) our candidate is

$$
\begin{aligned}
V_{(4)}&=V_{\rm ind}+\frac{35}{4096}B_2\\
&=\int_{[0,1]^5}\mathcal W(X)
\left[1+\frac7{8192}\sum_{i<j}\mathcal K_4(i,j)\right]d^5X,\\
C_{(4)}&=V_{(4)}^{1/4},\qquad
\alpha_{(4)}=\frac9{8\pi^4}C_{(4)} .
\end{aligned}
\tag{26}
$$

## Checking the integral

The [block calculation](scripts/correlacoes.py) integrates the $d=1/5$ contribution by monomials. For powers $e_i$ of ordered magnitudes, independence of the fractions gives $\prod_l[1+N_l/5+\sum_{i\ge l}e_i/p_l]^{-1}$ per omission. Average over omissions, signs and power positions. For the remainder write $k_o=\sum_{i\ne o}(\ell_i-m_i)$ and $v=k_o(d-1/5)$. The linear term has zero conditional mean. Multiply the minor at $d=1/5$ by $\exp(v)-1-v$ and integrate using Sobol replicates.

Disk symmetry permits the first quadrant and an equiprobable sign. For uniform squared radius $U$ and uniform angle $\phi$ in $[0,\pi/2]$, rotating to the projection bisector in (18) gives $25d=(1\pm4\sqrt{U(1+r)/2}\cos\phi)^2+8U(1-r)\sin^2\phi$.

For the all-support check, the five-channel version of (21) has generator $1/\det[I+(K-I)\operatorname{diag}(t_i)]$. Expand the denominator in principal minors and multiply the inverse series by it to obtain coefficients recursively. Convolve the two planes through degree eight. [Note 07](07_selection.md) compares this check with (26).
